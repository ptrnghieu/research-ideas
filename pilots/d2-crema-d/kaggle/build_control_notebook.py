"""Build the control notebook: where does Qwen2.5-Omni's "Neutral" bias come from?

Same 50 clips as the smoke run. Conditions (each with the 3 option orders):
  cue        same question + "ignore the words; judge only from tone of voice / facial expression"
  noneutral  same question, Neutral removed from the options (5 options)
  text       transcript only, no audio or video: the 12 CREMA-D sentences
  null       content-free inputs (silence, grey video): the model's answer prior,
             with the standard prompt and with the cue prompt
  repro      standard prompt on 5 clips, first option order: must match the smoke run

Run:  python build_control_notebook.py --clips ../data/smoke50.csv --name control50
"""

import argparse

import pandas as pd

from build_notebook import as_notebook, code, md, setup_cells, write


def build(clips: list[str], name: str):
    cells = setup_cells(clips, name, f"""
# D2 pilot controls: where does the "Neutral" bias come from? ({name})

The smoke run found Qwen2.5-Omni-7B answers "Neutral" far more often than humans, most of all
with voice only. CREMA-D sentences are emotionally neutral on purpose, so the model may be
judging the **words** rather than the voice or face. This notebook tests that on the same
{len(clips)} clips:

| Condition | What changes | If the bias comes from the words... |
|---|---|---|
| `cue` | Prompt adds "ignore the meaning of the words; judge only from tone of voice / facial expression" | ...Neutral should drop |
| `noneutral` | Neutral removed from the options | ...does the rest of the spread match humans' non-Neutral votes? |
| `text` | Transcript only, no audio or video | ...text-only answers should look like the voice-only answers |
| `null` | Silence / grey video | Gives the model's prior, for calibration |
| `repro` | Standard prompt, 5 clips, 1 order | Must reproduce the smoke run |
""") + [
        md("## Sanity check: free-text answers with the cue prompt for 2 clips"),
        code("""
for clip in CLIPS[:2]:
    flv, mp3 = op.fetch(clip, RAW)
    media = op.prepare_media(clip, flv, mp3, PREP)
    for mode in ["A", "V", "AV"]:
        conv = op.conversation(mode, media, op.ORDERS[0], FPS)
        conv[1]["content"][1]["text"] = (op.INTRO[mode] + "\\n" + op.CUE_INSTRUCTION[mode]
                                          + "\\nWhat emotion does the person express, and what cues tell you?")
        x = to_dev(op.make_inputs(processor, conv, mode, media))
        with torch.no_grad():
            ids = thinker.generate(**x, use_audio_in_video=(mode == "AV"), max_new_tokens=60, do_sample=False)
        print(clip, mode, "->", processor.batch_decode(ids[:, x["input_ids"].shape[1]:], skip_special_tokens=True)[0])
"""),
        md("## Run all conditions"),
        code("""
rows, t_start = [], time.time()
done = set()
if os.path.exists(OUT):
    prev = pd.read_csv(OUT); rows = prev.to_dict("records")
    done = set(zip(prev["condition"], prev["item"], prev["mode"], prev["order"]))

def run(condition, item, mode, k, order, media=None, instruction="", sentence=""):
    if (condition, item, mode, k) in done:
        return
    t = time.time()
    conv = op.conversation(mode, media, order, FPS, instruction=instruction, sentence=sentence)
    x = op.make_inputs(processor, conv, mode, media)
    p, mass = op.letter_probs(thinker, to_dev(x), LETTER_IDS[:len(order)], use_audio_in_video=(mode == "AV"))
    pe = op.to_emotions(p, order)
    rows.append({"condition": condition, "item": item, "mode": mode, "order": k, "n_options": len(order),
                 "n_tokens": int(x["input_ids"].shape[1]), "letter_mass": mass,
                 "nan": bool(np.isnan(pe).any()), "sec": time.time() - t,
                 **{f"p_{e}": float(v) for e, v in zip(op.EMO_CODES, pe)}})

# 1) text only: the 12 sentences
for code_, sent in op.SENTENCES.items():
    for k, order in enumerate(op.ORDERS):
        run("text", code_, "T", k, order, sentence=sent)
# 2) content-free inputs, standard and cue prompt
null = op.make_null_media(PREP)
for mode in ["A", "V", "AV"]:
    for k, order in enumerate(op.ORDERS):
        run("null", "NULL", mode, k, order, media=null)
        run("null_cue", "NULL", mode, k, order, media=null, instruction=op.CUE_INSTRUCTION[mode])
print(f"text + null done, {time.time()-t_start:.0f}s")
# 3) clips: repro (5 clips), cue, noneutral
for n, clip in enumerate(CLIPS):
    try:
        flv, mp3 = op.fetch(clip, RAW)
        media = op.prepare_media(clip, flv, mp3, PREP)
    except Exception as e:
        print("media error", clip, e); continue
    for mode in ["A", "V", "AV"]:
        if n < 5:
            run("repro", clip, mode, 0, op.ORDERS[0], media=media)
        for k, order in enumerate(op.ORDERS):
            run("cue", clip, mode, k, order, media=media, instruction=op.CUE_INSTRUCTION[mode])
            run("noneutral", clip, mode, k, op.ORDERS_NO_NEUTRAL[k], media=media)
    if (n + 1) % 10 == 0 or n + 1 == len(CLIPS):
        pd.DataFrame(rows).to_csv(OUT, index=False)
        print(f"{n+1}/{len(CLIPS)} clips, {time.time()-t_start:.0f}s")
df = pd.DataFrame(rows); df.to_csv(OUT, index=False)
print("saved", OUT, df.shape)
"""),
        md("## Quick summary (full analysis happens outside Kaggle)"),
        code("""
P = [f"p_{e}" for e in op.EMO_CODES]
avg = df.groupby(["condition", "item", "mode"])[P].mean().reset_index()
pa = avg[P].to_numpy()
avg["entropy_bits"] = -(pa * np.log2(np.clip(pa, 1e-12, 1))).sum(1)
avg["top"] = np.array(op.EMO_CODES)[pa.argmax(1)]
summary = avg.groupby(["condition", "mode"]).agg(items=("item", "nunique"), entropy=("entropy_bits", "mean"),
                                                 **{f"mean_{c}": (c, "mean") for c in P})
summary = summary.join(df.groupby(["condition", "mode"]).agg(letter_mass=("letter_mass", "mean"),
                                                            nan_rows=("nan", "sum")))
pd.set_option("display.width", 200)
print(summary.round(3).to_string())
print("\\nTop answer counts:")
print(pd.crosstab([avg["condition"], avg["mode"]], avg["top"]))
summary.to_csv(f"/kaggle/working/summary_{RUN_NAME}.csv")
"""),
    ]
    return as_notebook(cells)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True)
    ap.add_argument("--name", required=True)
    a = ap.parse_args()
    write(build(pd.read_csv(a.clips)["clip"].tolist(), a.name), a.name)


if __name__ == "__main__":
    main()
