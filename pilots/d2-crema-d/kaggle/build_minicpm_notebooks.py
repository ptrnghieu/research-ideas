"""Build the MiniCPM-o 4.5 notebooks for the D2 study (second model).

  mcpm_crema_part1/2   CREMA-D, all clips split in two halves (seeded random split), modes A/V/AV,
                       prompts standard + cue, option order 1, plus content-free inputs
  mcpm_et_test         EmotionTalk test split, modes T/A/V/AV (needs the et_prep_test output)

Same questions, option orders and output columns as the Qwen2.5-Omni runs, so the analysis
scripts work on both.

Run:  python build_minicpm_notebooks.py
"""

import json

import pandas as pd

from build_notebook import HERE, as_notebook, code, md, write

DATA = HERE.parent / "data"
SRC = HERE.parent / "src"
CREMA_DS = "orvile/crema-d-emotional-multimodal-dataset"
ET_LICENCE = "EmotionTalk: Sun et al. (2025), arXiv:2505.23018, CC BY-NC-SA 4.0 (non-commercial use only)."


def setup(name: str, clips: list[str], title: str) -> list:
    return [
        md(title),
        code("""
%%capture pipout
!pip install -q "transformers==4.51.0" accelerate decord soundfile
"""),
        code("""
import os, sys, time, json, glob, random, subprocess
from pathlib import Path
import numpy as np, pandas as pd, torch, transformers
print("python", sys.version.split()[0], "| torch", torch.__version__, "| transformers", transformers.__version__)
assert transformers.__version__ == "4.51.0", "MiniCPM-o 4.5 requires transformers 4.51.0"
print("GPUs:", [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())])
"""),
        md("## Settings"),
        code(f"""
RUN_NAME = "{name}"
CLIPS = {json.dumps(clips)}
OUT = f"/kaggle/working/minicpmo45_{{RUN_NAME}}.csv"
MAX_HOURS = 11.0          # stop and save before Kaggle's 12-hour limit (model download takes a few minutes)
SAVE_EVERY = 50
ORDER_IDX = [0]
RAW, PREP = Path("/kaggle/tmp/raw"), Path("/kaggle/tmp/prep")
print("clips:", len(CLIPS))
"""),
        md("## Probe code (copied from `pilots/d2-crema-d/src/`)"),
        code("%%writefile omni_probe.py\n" + (SRC / "omni_probe.py").read_text()),
        code("%%writefile minicpm_probe.py\n" + (SRC / "minicpm_probe.py").read_text()),
        code("""
import importlib, omni_probe as op, minicpm_probe as mp
importlib.reload(op); importlib.reload(mp)
"""),
        md("## Download and load MiniCPM-o 4.5 (vision + audio; speech output not loaded)"),
        code("""
from huggingface_hub import snapshot_download
t0 = time.time()
MODEL_DIR = snapshot_download("openbmb/MiniCPM-o-4_5", local_dir="/kaggle/tmp/minicpmo45",
                              allow_patterns=["*.json", "*.py", "*.txt", "*.safetensors"])
print(f"downloaded in {time.time()-t0:.0f}s:", MODEL_DIR)

from transformers import AutoModel, AutoProcessor
cfg = json.load(open(f"{MODEL_DIR}/config.json"))
L = cfg["num_hidden_layers"]
SPLIT = 16  # LLM layers [0, SPLIT) on GPU 0 with the encoders; the rest on GPU 1
DEVICE_MAP = {"vpm": 0, "resampler": 0, "apm": 0, "audio_avg_pooler": 0, "audio_projection_layer": 0,
              "llm.model.embed_tokens": 0, "llm.model.rotary_emb": 0, "llm.model.norm": 1, "llm.lm_head": 1,
              **{f"llm.model.layers.{i}": (0 if i < SPLIT else 1) for i in range(L)}}

def load(dtype):
    m = AutoModel.from_pretrained(MODEL_DIR, trust_remote_code=True, torch_dtype=dtype, attn_implementation="sdpa",
                                  init_vision=True, init_audio=True, init_tts=False, device_map=DEVICE_MAP)
    return m.eval()

DTYPE = torch.float16
model = load(DTYPE)
processor = AutoProcessor.from_pretrained(MODEL_DIR, trust_remote_code=True)
DEV = "cuda:0"
for i in range(torch.cuda.device_count()):
    print(i, f"{torch.cuda.memory_allocated(i)/2**30:.1f} GiB")
"""),
    ]


def quick_check(media_expr: str, nopt: int, names: str, intro: str, sentence_expr: str) -> list:
    """Free-text answers + NaN check on 3 items; switch to bfloat16 if float16 gives NaN."""
    return [
        md("## Quick check: free-text answers, and a NaN check (switches to bfloat16 if float16 fails)"),
        code(f"""
LETTER_IDS = mp.letter_token_ids(processor.tokenizer, {nopt})
def check(items):
    bad = 0
    for c in items:
        media = {media_expr}
        for mode in MODES:
            text = mp.prompt_text(mode, ORDERS[0], sentence={sentence_expr}, names={names}, intro={intro})
            x, _ = mp.make_inputs(processor, mode, media, text)
            p, mass = mp.letter_probs(model, x, LETTER_IDS, DEV)
            bad += int(np.isnan(p).any())
            print(c, mode, "letter mass %.2f" % mass, "| top", {names}[ORDERS[0][int(np.nanargmax(p))]] if not np.isnan(p).all() else "NaN")
    return bad
bad = check(CHECK_ITEMS)
if bad:
    print(f"{{bad}} NaN results with float16 -> reloading in bfloat16 (slower on T4, but stable)")
    del model; torch.cuda.empty_cache()
    DTYPE = torch.bfloat16; model = load(DTYPE)
    assert check(CHECK_ITEMS[:1]) == 0, "NaN even in bfloat16"
print("dtype:", DTYPE)
c = CHECK_ITEMS[0]
q = {intro}["AV"] + "\\nWhat emotion does the person express, and what cues tell you?"
content, omni = mp.content_for("AV", {media_expr}, q)
msgs = [{{"role": "user", "content": content}}]
print(c, "AV ->", model.chat(msgs=msgs, processor=processor, max_new_tokens=60, do_sample=False,
                             use_tts_template=True, enable_thinking=False, omni_mode=omni, max_slice_nums=1))
"""),
    ]


def main_loop(per_item: str, conditions_desc: str, item_list: str) -> list:
    return [
        md(f"## Main loop (resumable): {conditions_desc}"),
        code("""
rows, errors, t_start = [], [], time.time()
prev_files = ([OUT] if os.path.exists(OUT) else []) + glob.glob(f"/kaggle/input/**/{os.path.basename(OUT)}", recursive=True)
if prev_files:
    prev = pd.concat([pd.read_csv(f, keep_default_na=False) for f in prev_files]).drop_duplicates(["condition", "item", "mode", "order"])
    rows = prev.to_dict("records"); print("resuming from", prev_files, "rows:", len(rows))
done = {(r["condition"], r["item"], r["mode"], int(r["order"])) for r in rows}

def run(condition, item, mode, k, media, instruction="", sentence=""):
    if (condition, item, mode, k) in done:
        return
    t = time.time()
    try:
        text = mp.prompt_text(mode, ORDERS[k], instruction, sentence, NAMES, INTRO_)
        x, _ = mp.make_inputs(processor, mode, media, text)
        p, mass = mp.letter_probs(model, x, LETTER_IDS, DEV)
    except Exception as e:
        errors.append((condition, item, mode, k, repr(e)[:200])); torch.cuda.empty_cache(); return
    pe = op.to_emotions(p, ORDERS[k], len(NAMES))
    rows.append({"condition": condition, "item": item, "mode": mode, "order": k, "n_options": len(NAMES),
                 "n_tokens": int(x["input_ids"].shape[1]), "letter_mass": mass, "nan": bool(np.isnan(pe).any()),
                 "sec": time.time() - t, "dtype": str(DTYPE).split(".")[-1],
                 **{f"p_{e}": float(v) for e, v in zip(CODES, pe)}})

def save():
    pd.DataFrame(rows).to_csv(OUT, index=False)
    if errors:
        pd.DataFrame(errors, columns=["condition", "item", "mode", "order", "error"]).to_csv(OUT.replace(".csv", "_errors.csv"), index=False)

null = op.make_null_media(PREP, **NULL_KW)
for mode in [m for m in MODES if m != "T"]:
    for k in range(3):
        run("null", "NULL", mode, k, null)
        run("null_cue", "NULL", mode, k, null, instruction=op.CUE_INSTRUCTION[mode])
"""),
        code(f"""
stopped_early = False
ITEMS = {item_list}
for n, c in enumerate(ITEMS):
    if (time.time() - t_start) / 3600 > MAX_HOURS:
        stopped_early = True; print("time limit reached at item", n); break
{per_item}
    if (n + 1) % SAVE_EVERY == 0:
        save(); el = time.time() - t_start
        print(f"{{n+1}}/{{len(ITEMS)}} | {{el/3600:.2f}} h | ~{{el/(n+1)*(len(ITEMS)-n-1)/3600:.2f}} h left | errors {{len(errors)}}")
save()
df = pd.DataFrame(rows)
print("saved", OUT, df.shape, "| errors:", len(errors), "| stopped early:", stopped_early)
"""),
        md("## Summary"),
        code("""
P = [f"p_{e}" for e in CODES]
print("items with results:", df[df["item"] != "NULL"]["item"].nunique(), "of", len(ITEMS))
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


def crema_notebook(clips, name, note):
    title = f"""
# D2 study, second model: MiniCPM-o 4.5 on CREMA-D ({name})

{note} Modes **A** (voice only), **V** (face only), **AV** (voice + face) × prompts **standard**
and **cue** × option order 1, plus content-free inputs. Same questions as the Qwen2.5-Omni run.

**Inputs:** dataset `{CREMA_DS}`. **GPU T4 ×2**, **Internet on** (the model is downloaded from
Hugging Face, ~19 GB). **Save Version → Save & Run All (Commit).** After ~10 minutes, open the log:
the quick check should show sensible top answers and no NaN.
"""
    cells = setup(name, clips, title) + [
        code(f"""
NAMES, ORDERS, CODES, INTRO_ = op.EMO_NAMES, op.ORDERS, op.EMO_CODES, op.INTRO
MODES = ["A", "V", "AV"]
NULL_KW = {{}}
def find_dir(fname):
    return [Path(os.path.dirname(h)) for h in glob.glob(f"/kaggle/input/**/{{fname}}", recursive=True)]
FLV_DIRS, MP3_DIRS = find_dir("1001_DFA_ANG_XX.flv"), find_dir("1001_DFA_ANG_XX.mp3")
print("video folders:", FLV_DIRS, "| mp3 folders:", MP3_DIRS)
def crema_media(c):
    flv, mp3 = op.fetch(c, RAW, FLV_DIRS, MP3_DIRS)
    return op.prepare_media(c, flv, mp3, PREP)
CHECK_ITEMS = CLIPS[:3]
"""),
    ] + quick_check("crema_media(c)", 6, "NAMES", "INTRO_", '""') + main_loop(
        per_item="""    if all((cd, c, m, k) in done for cd in ("standard", "cue") for m in MODES for k in ORDER_IDX):
        continue
    try:
        media = crema_media(c)
    except Exception as e:
        errors.append(("media", c, "", -1, repr(e)[:200])); continue
    for mode in MODES:
        for k in ORDER_IDX:
            run("standard", c, mode, k, media)
            run("cue", c, mode, k, media, instruction=op.CUE_INSTRUCTION[mode])
    for f in PREP.glob(f"{c}_*"):
        f.unlink()""",
        conditions_desc="3 modes × standard + cue", item_list="CLIPS")
    return as_notebook(cells)


def et_notebook(clips, transcripts):
    title = f"""
# D2 study, second model: MiniCPM-o 4.5 on EmotionTalk (test split, {len(clips)} clips)

Modes **T** (transcript), **A**, **V**, **AV** × prompts **standard** and **cue** (not for T) ×
option order 1; 7 emotions; plus content-free inputs. Same questions as the Qwen2.5-Omni run.

**Inputs:** the **output of the EmotionTalk preparation notebook** (`et_media`). **GPU T4 ×2**,
**Internet on**. **Save Version → Save & Run All (Commit).** Clips run in a fixed random order.

{ET_LICENCE}
"""
    cells = setup("et_test", clips, title) + [
        code(f"""
TRANSCRIPTS = {json.dumps(transcripts, ensure_ascii=False)}
NAMES, ORDERS, CODES, INTRO_ = op.ET_NAMES, op.ET_ORDERS, op.ET_CODES, op.INTRO_ET
MODES = ["T", "A", "V", "AV"]
NULL_KW = dict(seconds=4.0, size="360x640", rate="30", tag="NULLET")
hits = glob.glob("/kaggle/input/**/et_media", recursive=True)
MEDIA = Path(sorted(hits, key=len)[0]) if hits else None
assert MEDIA, "attach the output of the EmotionTalk preparation notebook"
print("media folder:", MEDIA, len(os.listdir(MEDIA)), "files")
def et_media(c):
    return {{"A": MEDIA / f"{{c}}_A.wav", "V": MEDIA / f"{{c}}_V.mp4", "AV": MEDIA / f"{{c}}_AV.mp4", "AV_wav": MEDIA / f"{{c}}_AV.wav"}}
RUN_ORDER = CLIPS[:]
random.Random(0).shuffle(RUN_ORDER)
CHECK_ITEMS = RUN_ORDER[:3]
"""),
    ] + quick_check("et_media(c)", 7, "NAMES", "INTRO_", "TRANSCRIPTS[c]") + main_loop(
        per_item="""    media = et_media(c)
    if not all(Path(v).exists() for v in media.values()):
        errors.append(("media", c, "", -1, "missing media file")); continue
    for k in ORDER_IDX:
        run("standard", c, "T", k, None, sentence=TRANSCRIPTS[c])
        for mode in ["A", "V", "AV"]:
            run("standard", c, mode, k, media)
            run("cue", c, mode, k, media, instruction=op.CUE_INSTRUCTION[mode])""",
        conditions_desc="T + 3 modes × standard + cue", item_list="RUN_ORDER")
    return as_notebook(cells)


def main():
    crema = sorted(pd.read_csv(DATA / "human_votes.csv")["clip"].unique())
    crema = [c for c in crema if c != "1064_IEO_DIS_MD"]  # 62-s clip, excluded from the analysis
    shuffled = list(pd.Series(crema).sample(frac=1, random_state=0))
    for part in (1, 2):
        half = sorted(shuffled[part - 1::2])
        name = f"mcpm_crema_part{part}"
        write(crema_notebook(half, name, f"Part {part} of 2 of a seeded random split ({len(half)} clips)."), name)
        meta_p = HERE / name / "kernel-metadata.json"
        m = json.load(open(meta_p)); m.update(dataset_sources=[CREMA_DS], model_sources=[], id=m["id"].replace("qwen25omni", "minicpmo45"),
                                               title=m["title"].replace("qwen25omni", "minicpmo45"))
        json.dump(m, open(meta_p, "w"), indent=2)
    votes = pd.read_csv(DATA / "emotiontalk_votes.csv")
    et = sorted(votes[votes["split"] == "test"]["clip"].unique())
    tr = pd.read_csv(DATA / "emotiontalk_transcripts.csv", keep_default_na=False).set_index("clip")["transcript"]
    write(et_notebook(et, {c: tr[c] for c in et}), "mcpm_et_test")
    meta_p = HERE / "mcpm_et_test" / "kernel-metadata.json"
    m = json.load(open(meta_p)); m.update(model_sources=[], id=m["id"].replace("qwen25omni", "minicpmo45"),
                                           title=m["title"].replace("qwen25omni", "minicpmo45"))
    json.dump(m, open(meta_p, "w"), indent=2)
    print("CREMA-D halves:", len(crema) // 2, "| EmotionTalk test:", len(et))


if __name__ == "__main__":
    main()
