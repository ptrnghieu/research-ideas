"""Build the EmotionTalk notebooks for the D2 study.

1. et_prep_<split>/  CPU-only: streams EmotionTalk from Hugging Face (needs the Kaggle secret
                     HF_TOKEN) and saves shrunk media for the chosen split as notebook output.
2. et_qwen_<split>/  GPU: Qwen2.5-Omni-7B on that media. Modes T (transcript), A, V, AV;
                     prompts standard and cue (cue not used for T); option order 1; plus
                     content-free inputs for calibration.

Run:  python build_et_notebooks.py --split test
"""

import argparse
import json

import pandas as pd

from build_notebook import HERE, as_notebook, code, md, setup_cells, write

DATA = HERE.parent / "data"
ET_LICENCE = ("EmotionTalk: Sun et al. (2025), arXiv:2505.23018, released under CC BY-NC-SA 4.0 "
              "(non-commercial use only).")


def prep_notebook(clips: list[str], split: str):
    src = (HERE.parent / "src" / "et_prep.py").read_text()
    cells = [
        md(f"""
# EmotionTalk media preparation ({split} split, {len(clips)} clips) — CPU only

Streams the EmotionTalk archives from Hugging Face and keeps only the {len(clips)} clips of the
**{split}** split, shrunk to fit 640 px on the long side. Output: `/kaggle/working/et_media/`
(about 1 GB). The GPU notebook reads this output.

**Before running:**
1. On Hugging Face, accept the access terms of `BAAI/Emotiontalk` with your account.
2. Here on Kaggle: **Add-ons → Secrets → Add secret**, label `HF_TOKEN`, value = your Hugging Face
   read token, and tick it for this notebook.
3. Settings: **Accelerator: None** (CPU is enough), **Internet: on**.
4. **Save Version → Save & Run All (Commit)**. It reads ~36 GB from Hugging Face; expect 30–90 minutes.

{ET_LICENCE}
"""),
        code("""
import os, time, subprocess
from pathlib import Path
from kaggle_secrets import UserSecretsClient
TOKEN = UserSecretsClient().get_secret("HF_TOKEN")
print("token found:", bool(TOKEN))
print(subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.splitlines()[0])
"""),
        code("%%writefile et_prep.py\n" + src),
        code(f"""
import importlib, et_prep
importlib.reload(et_prep)
CLIPS = {json.dumps(clips)}
OUT = Path("/kaggle/working/et_media")
counts = et_prep.prepare(CLIPS, OUT, TOKEN, Path("/kaggle/tmp/et_raw"))
print(counts)
"""),
        code("""
missing = {k: [c for c in CLIPS if not (OUT / f"{c}_{k}").exists()] for k in ["A.wav", "V.mp4", "AV.mp4", "AV.wav"]}
for k, v in missing.items():
    print(k, "missing:", len(v), v[:5])
(Path("/kaggle/working") / "missing.json").write_text(__import__("json").dumps(missing))
total = sum(f.stat().st_size for f in OUT.iterdir())
print(f"{len(list(OUT.iterdir()))} files, {total/2**30:.2f} GiB")
"""),
    ]
    return as_notebook(cells)


def qwen_notebook(clips: list[str], split: str, transcripts: dict[str, str], prep_slug: str):
    cells = setup_cells(clips, f"et_{split}", f"""
# D2 study: Qwen2.5-Omni-7B vs. human vote spreads on EmotionTalk ({split} split, {len(clips)} clips)

Modes match what EmotionTalk annotators saw: **T** = transcript only, **A** = audio only,
**V** = silent video, **AV** = video with sound. 7 emotions (adds Surprise). Prompts: **standard**
and **cue** ("ignore the meaning of the words; judge only from tone of voice / facial expression";
not used for T). One option order. Content-free inputs are scored for calibration.

**Inputs needed:** model `qwen-lm/qwen2.5-omni` (Transformers, 7b) and the **output of the
`{prep_slug}` notebook** (Add Input → Your Work / Notebook Output). **GPU T4 ×2**, Internet on.
**Save Version → Save & Run All (Commit).** About 7–8 hours. Clips are processed in a fixed random
order, so a run that stops early still gives a representative sample; attach its output to a new
run to continue.

{ET_LICENCE}
""") + [
        md("## Settings"),
        code(f"""
import random
TRANSCRIPTS = {json.dumps(transcripts, ensure_ascii=False)}
ORDER_IDX = [0]
MAX_HOURS = 11.3
SAVE_EVERY = 50
NAMES, ORDERS, NOPT = op.ET_NAMES, op.ET_ORDERS, 7
LETTER_IDS = op.letter_token_ids(processor.tokenizer, NOPT)
hits = glob.glob("/kaggle/input/**/et_media", recursive=True)
MEDIA = Path(sorted(hits, key=len)[0]) if hits else None
print("media folder:", MEDIA, "|", len(os.listdir(MEDIA)) if MEDIA else 0, "files")
assert MEDIA, "attach the output of the EmotionTalk preparation notebook"
RUN_ORDER = CLIPS[:]
random.Random(0).shuffle(RUN_ORDER)
def media_for(c):
    return {{"A": MEDIA / f"{{c}}_A.wav", "V": MEDIA / f"{{c}}_V.mp4", "AV": MEDIA / f"{{c}}_AV.mp4", "AV_wav": MEDIA / f"{{c}}_AV.wav"}}
"""),
        md("## Quick check: free-text answers for 1 clip"),
        code("""
c = RUN_ORDER[0]
for mode in ["T", "A", "V", "AV"]:
    conv = op.conversation(mode, media_for(c), ORDERS[0], FPS, sentence=TRANSCRIPTS[c], names=NAMES, intro=op.INTRO_ET)
    conv[1]["content"][-1]["text"] = conv[1]["content"][-1]["text"].split("\\n")[0] + "\\nWhat emotion does the person express, and what cues tell you?"
    x = to_dev(op.make_inputs(processor, conv, mode, media_for(c)))
    with torch.no_grad():
        ids = thinker.generate(**x, use_audio_in_video=(mode == "AV"), max_new_tokens=60, do_sample=False)
    print(c, mode, "->", processor.batch_decode(ids[:, x["input_ids"].shape[1]:], skip_special_tokens=True)[0])
"""),
        md("## Main loop (resumable)"),
        code("""
rows, errors, t_start = [], [], time.time()
prev_files = ([OUT] if os.path.exists(OUT) else []) + glob.glob(f"/kaggle/input/**/{os.path.basename(OUT)}", recursive=True)
if prev_files:
    prev = pd.concat([pd.read_csv(f, keep_default_na=False) for f in prev_files]).drop_duplicates(["condition", "item", "mode", "order"])
    rows = prev.to_dict("records"); print("resuming from", prev_files, "rows:", len(rows))
done = {(r["condition"], r["item"], r["mode"], int(r["order"])) for r in rows}

def score(mode, media, order, instruction, sentence, fps):
    x = op.make_inputs(processor, op.conversation(mode, media, order, fps, instruction=instruction, sentence=sentence,
                                                  names=NAMES, intro=op.INTRO_ET), mode, media)
    p, mass = op.letter_probs(thinker, to_dev(x), LETTER_IDS, use_audio_in_video=(mode == "AV"))
    return p, mass, int(x["input_ids"].shape[1])

def run(condition, item, mode, k, media, instruction="", sentence=""):
    if (condition, item, mode, k) in done:
        return
    t, fps = time.time(), FPS
    try:
        p, mass, ntok = score(mode, media, ORDERS[k], instruction, sentence, fps)
    except torch.cuda.OutOfMemoryError:
        torch.cuda.empty_cache(); fps = FPS / 2      # retry long clips with half the frames
        try:
            p, mass, ntok = score(mode, media, ORDERS[k], instruction, sentence, fps)
        except Exception as e:
            errors.append((condition, item, mode, k, repr(e)[:200])); torch.cuda.empty_cache(); return
    except Exception as e:
        errors.append((condition, item, mode, k, repr(e)[:200])); torch.cuda.empty_cache(); return
    pe = op.to_emotions(p, ORDERS[k], NOPT)
    rows.append({"condition": condition, "item": item, "mode": mode, "order": k, "n_options": NOPT, "fps": fps,
                 "n_tokens": ntok, "letter_mass": mass, "nan": bool(np.isnan(pe).any()), "sec": time.time() - t,
                 **{f"p_{e}": float(v) for e, v in zip(op.ET_CODES, pe)}})

def save():
    pd.DataFrame(rows).to_csv(OUT, index=False)
    if errors:
        pd.DataFrame(errors, columns=["condition", "item", "mode", "order", "error"]).to_csv(OUT.replace(".csv", "_errors.csv"), index=False)

null = op.make_null_media(PREP, seconds=4.0, size="360x640", rate="30", tag="NULLET")
for mode in ["A", "V", "AV"]:
    for k in range(3):
        run("null", "NULL", mode, k, null)
        run("null_cue", "NULL", mode, k, null, instruction=op.CUE_INSTRUCTION[mode])

stopped_early = False
for n, c in enumerate(RUN_ORDER):
    if (time.time() - t_start) / 3600 > MAX_HOURS:
        stopped_early = True; print("time limit reached at clip", n); break
    media = media_for(c)
    if not all(Path(v).exists() for v in media.values()):
        errors.append(("media", c, "", -1, "missing media file")); continue
    for k in ORDER_IDX:
        run("standard", c, "T", k, None, sentence=TRANSCRIPTS[c])
        for mode in ["A", "V", "AV"]:
            run("standard", c, mode, k, media)
            run("cue", c, mode, k, media, instruction=op.CUE_INSTRUCTION[mode])
    if (n + 1) % SAVE_EVERY == 0:
        save(); el = time.time() - t_start
        print(f"{n+1}/{len(CLIPS)} clips | {el/3600:.2f} h | ~{el/(n+1)*(len(CLIPS)-n-1)/3600:.2f} h left | errors {len(errors)}")
save()
df = pd.DataFrame(rows)
print("saved", OUT, df.shape, "| errors:", len(errors), "| stopped early:", stopped_early)
"""),
        md("## Summary"),
        code("""
P = [f"p_{e}" for e in op.ET_CODES]
print("clips with results:", df[df["item"] != "NULL"]["item"].nunique(), "of", len(CLIPS))
avg = df.groupby(["condition", "item", "mode"])[P].mean().reset_index()
pa = avg[P].to_numpy()
avg["entropy_bits"] = -(pa * np.log2(np.clip(pa, 1e-12, 1))).sum(1)
summary = avg.groupby(["condition", "mode"]).agg(items=("item", "nunique"), entropy=("entropy_bits", "mean"),
                                                 **{f"mean_{c}": (c, "mean") for c in P})
summary = summary.join(df.groupby(["condition", "mode"]).agg(letter_mass=("letter_mass", "mean"),
                                                            nan_rows=("nan", "sum"), sec=("sec", "mean")))
pd.set_option("display.width", 250)
print(summary.round(3).to_string())
summary.to_csv(f"/kaggle/working/summary_{RUN_NAME}.csv")
"""),
    ]
    return as_notebook(cells)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="test", choices=["test", "val", "train"])
    a = ap.parse_args()
    votes = pd.read_csv(DATA / "emotiontalk_votes.csv")
    clips = sorted(votes[votes["split"] == a.split]["clip"].unique())
    tr = pd.read_csv(DATA / "emotiontalk_transcripts.csv", keep_default_na=False).set_index("clip")["transcript"]
    prep_name, qwen_name = f"et_prep_{a.split}", f"et_qwen_{a.split}"
    write(prep_notebook(clips, a.split), prep_name)
    meta_p = HERE / prep_name / "kernel-metadata.json"
    m = json.load(open(meta_p)); m.update(enable_gpu=False, machine_shape="None", model_sources=[])
    json.dump(m, open(meta_p, "w"), indent=2)
    write(qwen_notebook(clips, a.split, {c: tr[c] for c in clips}, f"d2-crema-d-qwen25omni-{prep_name}"), qwen_name)
    print(len(clips), "clips")


if __name__ == "__main__":
    main()
