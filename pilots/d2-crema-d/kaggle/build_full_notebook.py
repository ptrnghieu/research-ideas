"""Build the full-run notebooks for the D2 pilot (all 7,442 CREMA-D clips, Qwen2.5-Omni-7B).

Per clip: 3 modes (A, V, AV) x 2 prompts (standard, cue) x the chosen option orders.
Also, once per notebook: content-free inputs (silence, grey video) with both prompts and all
3 orders, for calibration.

Media are read from the Kaggle dataset `orvile/crema-d-emotional-multimodal-dataset`
(checked: file sizes match the official CREMA-D repository, including the 8 videos re-issued in
2020). Missing files fall back to the official GitHub storage.

Examples:
  # two halves (seeded random split; the notebooks in full_part1/2 were built with an older,
  # name-alternating split that unbalanced emotions per half)
  python build_full_notebook.py --clips ../data/human_votes.csv --part 1 --of 2 --orders 0 --name full_part1
  python build_full_notebook.py --clips ../data/human_votes.csv --part 2 --of 2 --orders 0 --name full_part2
  # optional: the other two option orders on the 600-clip subset
  python build_full_notebook.py --clips ../data/subset600.csv --orders 1 2 --name subset600_orders12
"""

import argparse
import json

import pandas as pd

from build_notebook import HERE, as_notebook, code, md, setup_cells, write

DATASET = "orvile/crema-d-emotional-multimodal-dataset"


def build(clips: list[str], name: str, orders: list[int], note: str):
    cells = setup_cells(clips, name, f"""
# D2 pilot, full run: {name}

{note}

Per clip: modes **A** (voice only), **V** (face only), **AV** (voice + face) × prompts
**standard** and **cue** ("ignore the words; judge only from tone of voice / facial expression")
× option orders {orders}. Content-free inputs (silence, grey video) are also scored once, for calibration.

**How to run:** use **Save Version → Save & Run All (Commit)** so it runs in the background
(Kaggle allows up to 12 hours). The notebook stops itself cleanly after `MAX_HOURS` and saves.
If a run stops early, add its output as an input to a new run of this notebook: it picks up
where it left off.

Inputs needed: model `qwen-lm/qwen2.5-omni` (Transformers, 7b) and dataset `{DATASET}`.
""") + [
        md("## Run settings and media folders"),
        code(f"""
ORDER_IDX = {json.dumps(orders)}
MAX_HOURS = 11.3          # stop and save before Kaggle's 12-hour limit
SAVE_EVERY = 50           # clips
def find_dir(fname):
    hits = glob.glob(f"/kaggle/input/**/{{fname}}", recursive=True)
    return [Path(os.path.dirname(h)) for h in hits]
FLV_DIRS, MP3_DIRS = find_dir("1001_DFA_ANG_XX.flv"), find_dir("1001_DFA_ANG_XX.mp3")
print("video folders:", FLV_DIRS, "| mp3 folders:", MP3_DIRS)
for d in FLV_DIRS + MP3_DIRS:
    print(d, len(os.listdir(d)), "files")
if not FLV_DIRS or not MP3_DIRS:
    print("WARNING: CREMA-D dataset not attached; media will be downloaded from GitHub (slower).")
"""),
        md("## Quick check: free-text answer for 1 clip"),
        code("""
flv, mp3 = op.fetch(CLIPS[0], RAW, FLV_DIRS, MP3_DIRS)
media = op.prepare_media(CLIPS[0], flv, mp3, PREP)
conv = op.conversation("AV", media, op.ORDERS[0], FPS)
conv[1]["content"][1]["text"] = op.INTRO["AV"] + "\\nWhat emotion does the person express, and what cues tell you?"
x = to_dev(op.make_inputs(processor, conv, "AV", media))
with torch.no_grad():
    ids = thinker.generate(**x, use_audio_in_video=True, max_new_tokens=60, do_sample=False)
print(CLIPS[0], "AV ->", processor.batch_decode(ids[:, x["input_ids"].shape[1]:], skip_special_tokens=True)[0])
"""),
        md("## Main loop (resumable)"),
        code("""
rows, errors, t_start = [], [], time.time()
# resume from this session's file, or from a previous run's output attached as an input
prev_files = ([OUT] if os.path.exists(OUT) else []) + glob.glob(f"/kaggle/input/**/{os.path.basename(OUT)}", recursive=True)
if prev_files:
    prev = pd.concat([pd.read_csv(f, keep_default_na=False) for f in prev_files]).drop_duplicates(
        ["condition", "item", "mode", "order"])
    rows = prev.to_dict("records")
    print("resuming from", prev_files, "rows:", len(rows))
done = {(r["condition"], r["item"], r["mode"], int(r["order"])) for r in rows}

def run(condition, item, mode, k, media, instruction=""):
    if (condition, item, mode, k) in done:
        return
    t = time.time()
    order = op.ORDERS[k]
    try:
        x = op.make_inputs(processor, op.conversation(mode, media, order, FPS, instruction=instruction), mode, media)
        p, mass = op.letter_probs(thinker, to_dev(x), LETTER_IDS[:len(order)], use_audio_in_video=(mode == "AV"))
    except Exception as e:  # e.g. out of memory on an unusually long clip
        errors.append((condition, item, mode, k, repr(e)[:200])); torch.cuda.empty_cache(); return
    pe = op.to_emotions(p, order)
    rows.append({"condition": condition, "item": item, "mode": mode, "order": k, "n_options": len(order),
                 "n_tokens": int(x["input_ids"].shape[1]), "letter_mass": mass,
                 "nan": bool(np.isnan(pe).any()), "sec": time.time() - t,
                 **{f"p_{e}": float(v) for e, v in zip(op.EMO_CODES, pe)}})

def save():
    pd.DataFrame(rows).to_csv(OUT, index=False)
    if errors:
        pd.DataFrame(errors, columns=["condition", "item", "mode", "order", "error"]).to_csv(
            OUT.replace(".csv", "_errors.csv"), index=False)

null = op.make_null_media(PREP)
for mode in ["A", "V", "AV"]:
    for k in range(3):
        run("null", "NULL", mode, k, null)
        run("null_cue", "NULL", mode, k, null, instruction=op.CUE_INSTRUCTION[mode])

stopped_early = False
for n, clip in enumerate(CLIPS):
    if (time.time() - t_start) / 3600 > MAX_HOURS:
        stopped_early = True; print("time limit reached; stopping at clip", n); break
    if all((c, clip, m, k) in done for c in ("standard", "cue") for m in ("A", "V", "AV") for k in ORDER_IDX):
        continue
    try:
        flv, mp3 = op.fetch(clip, RAW, FLV_DIRS, MP3_DIRS)
        media = op.prepare_media(clip, flv, mp3, PREP)
    except Exception as e:
        errors.append(("media", clip, "", -1, repr(e)[:200])); continue
    for mode in ["A", "V", "AV"]:
        for k in ORDER_IDX:
            run("standard", clip, mode, k, media)
            run("cue", clip, mode, k, media, instruction=op.CUE_INSTRUCTION[mode])
    for f in PREP.glob(f"{clip}_*"):   # keep disk use small
        f.unlink()
    if (n + 1) % SAVE_EVERY == 0:
        save()
        el = time.time() - t_start
        print(f"{n+1}/{len(CLIPS)} clips | {el/3600:.2f} h | ~{el/(n+1)*(len(CLIPS)-n-1)/3600:.2f} h left | errors {len(errors)}")
save()
df = pd.DataFrame(rows)
print("saved", OUT, df.shape, "| errors:", len(errors), "| stopped early:", stopped_early)
"""),
        md("## Summary"),
        code("""
P = [f"p_{e}" for e in op.EMO_CODES]
clips_done = df[df["item"] != "NULL"]["item"].nunique()
print(f"clips with results: {clips_done} of {len(CLIPS)}")
avg = df.groupby(["condition", "item", "mode"])[P].mean().reset_index()
pa = avg[P].to_numpy()
avg["entropy_bits"] = -(pa * np.log2(np.clip(pa, 1e-12, 1))).sum(1)
summary = avg.groupby(["condition", "mode"]).agg(items=("item", "nunique"), entropy=("entropy_bits", "mean"),
                                                 **{f"mean_{c}": (c, "mean") for c in P})
summary = summary.join(df.groupby(["condition", "mode"]).agg(letter_mass=("letter_mass", "mean"),
                                                            nan_rows=("nan", "sum"), sec=("sec", "mean")))
pd.set_option("display.width", 200)
print(summary.round(3).to_string())
summary.to_csv(f"/kaggle/working/summary_{RUN_NAME}.csv")
"""),
    ]
    return as_notebook(cells)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--orders", type=int, nargs="+", default=[0])
    ap.add_argument("--part", type=int, default=1)
    ap.add_argument("--of", type=int, default=1)
    a = ap.parse_args()
    clips = sorted(pd.read_csv(a.clips)["clip"].unique())
    if a.of > 1:
        # Shuffle with a fixed seed before splitting. (Splitting the sorted names directly, as the
        # first full run did, alternates emotions, because names sort as actor_sentence_EMOTION.)
        clips = list(pd.Series(clips).sample(frac=1, random_state=0))
        clips = sorted(clips[a.part - 1::a.of])
    note = (f"Part {a.part} of {a.of} of a seeded random split ({len(clips)} clips)." if a.of > 1
            else f"{len(clips)} clips.")
    write(build(clips, a.name, a.orders, note), a.name)
    meta_path = HERE / a.name / "kernel-metadata.json"
    meta = json.load(open(meta_path))
    meta["dataset_sources"] = [DATASET]
    json.dump(meta, open(meta_path, "w"), indent=2)
    print(a.name, len(clips), "clips, orders", a.orders)


if __name__ == "__main__":
    main()
