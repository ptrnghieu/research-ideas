"""Build the Kaggle notebook for the D2 pilot (Qwen2.5-Omni-7B on CREMA-D).

The notebook embeds ../src/omni_probe.py and a clip list, so it runs on Kaggle with no access
to this repository.

Run:  python build_notebook.py --clips ../data/smoke50.csv --name smoke50
Out:  ./<name>/notebook.ipynb and ./<name>/kernel-metadata.json (push with `kaggle kernels push -p <name>`)
"""

import argparse
import json
from pathlib import Path

import nbformat as nbf

HERE = Path(__file__).parent
KAGGLE_USER = "hieuot60"
MODEL_SOURCE = "qwen-lm/qwen2.5-omni/transformers/7b/1"


def md(s):
    return nbf.v4.new_markdown_cell(s.strip())


def code(s):
    return nbf.v4.new_code_cell(s.strip())


def setup_cells(clips: list[str], name: str, title_md: str) -> list:
    """Shared cells: install, versions, settings, probe code, model loading."""
    probe_src = (HERE.parent / "src" / "omni_probe.py").read_text()
    return [
        md(title_md),
        code("""
%%capture pipout
!pip install -q "transformers==5.26.0" "qwen-omni-utils==0.0.9" decord soundfile
"""),
        code("""
import os, sys, time, json, glob, subprocess
os.environ["FORCE_QWENVL_VIDEO_READER"] = "decord"
import numpy as np, pandas as pd, torch, transformers
print("python", sys.version.split()[0], "| torch", torch.__version__, "| transformers", transformers.__version__)
assert transformers.__version__ == "5.26.0", "notebook was tested with transformers 5.26.0"
print("GPUs:", [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())])
print(subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.splitlines()[0])
"""),
        md("## Settings"),
        code(f"""
RUN_NAME = "{name}"
CLIPS = {json.dumps(clips)}
FPS = 2.0                 # video frames per second given to the model (model default)
DTYPE = torch.float16     # T4 has no bfloat16
OUT = f"/kaggle/working/qwen25omni_{{RUN_NAME}}.csv"
cfgs = [p for p in glob.glob("/kaggle/input/**/config.json", recursive=True) if "omni" in p.lower()]
MODEL_DIR = os.path.dirname(sorted(cfgs, key=len)[0])
print("model dir:", MODEL_DIR, "| clips:", len(CLIPS))
"""),
        md("## Probe code (copied from `pilots/d2-crema-d/src/omni_probe.py`)"),
        code("%%writefile omni_probe.py\n" + probe_src),
        code("""
import importlib, omni_probe as op
importlib.reload(op)
from pathlib import Path
RAW, PREP = Path("/kaggle/tmp/raw"), Path("/kaggle/tmp/prep")
"""),
        md("## Load the model (thinker only; speech output disabled)"),
        code("""
from transformers import Qwen2_5OmniForConditionalGeneration, Qwen2_5OmniProcessor
t0 = time.time()
model = Qwen2_5OmniForConditionalGeneration.from_pretrained(
    MODEL_DIR, enable_audio_output=False, dtype=DTYPE, device_map="auto", attn_implementation="sdpa")
model.eval()
thinker = model.thinker
processor = Qwen2_5OmniProcessor.from_pretrained(MODEL_DIR)
LETTER_IDS = op.letter_token_ids(processor.tokenizer)
DEV = next(thinker.parameters()).device
print(f"loaded in {time.time()-t0:.0f}s on", DEV)
for i in range(torch.cuda.device_count()):
    print(i, f"{torch.cuda.memory_allocated(i)/2**30:.1f} GiB")

def to_dev(x):
    return {k: (v.to(DEV, DTYPE) if torch.is_floating_point(v) else v.to(DEV)) if torch.is_tensor(v) else v
            for k, v in x.items()}
"""),
    ]


def build(clips: list[str], name: str) -> nbf.NotebookNode:
    cells = setup_cells(clips, name, f"""
# D2 pilot: Qwen2.5-Omni-7B vs. human vote spreads on CREMA-D ({name})

For each clip we ask the model the same 6-way emotion question in three conditions, matching
what CREMA-D raters saw: **A** = voice only, **V** = face only (silent video), **AV** = voice + face.
We read the model's probabilities for the 6 option letters, with 3 option orders
(to cancel letter bias). Analysis against the human votes is done afterwards, outside Kaggle.

Clips: {len(clips)}. Media come from the official CREMA-D repository (Open Database License).
""") + [
        md("## Sanity check: free-text answers for 2 clips"),
        code("""
for clip in CLIPS[:2]:
    flv, mp3 = op.fetch(clip, RAW)
    media = op.prepare_media(clip, flv, mp3, PREP)
    for mode in ["A", "V", "AV"]:
        conv = op.conversation(mode, media, op.ORDERS[0], FPS)
        conv[1]["content"][1]["text"] = op.INTRO[mode] + "\\nWhat emotion does the person express, and what cues tell you?"
        x = to_dev(op.make_inputs(processor, conv, mode, media))
        with torch.no_grad():
            ids = thinker.generate(**x, use_audio_in_video=(mode == "AV"), max_new_tokens=60, do_sample=False)
        print(clip, mode, "->", processor.batch_decode(ids[:, x["input_ids"].shape[1]:], skip_special_tokens=True)[0])
"""),
        md("## Main loop: letter probabilities, 3 modes x 3 option orders per clip"),
        code("""
rows, t_start = [], time.time()
done = set()
if os.path.exists(OUT):
    prev = pd.read_csv(OUT); rows = prev.to_dict("records"); done = set(prev["clip"])
for n, clip in enumerate(CLIPS):
    if clip in done:
        continue
    try:
        flv, mp3 = op.fetch(clip, RAW)
        media = op.prepare_media(clip, flv, mp3, PREP)
    except Exception as e:
        print("media error", clip, e); continue
    for mode in ["A", "V", "AV"]:
        for k, order in enumerate(op.ORDERS):
            t = time.time()
            x = op.make_inputs(processor, op.conversation(mode, media, order, FPS), mode, media)
            n_tok = int(x["input_ids"].shape[1])
            p, mass = op.letter_probs(thinker, to_dev(x), LETTER_IDS, use_audio_in_video=(mode == "AV"))
            pe = op.to_emotions(p, order)
            rows.append({"clip": clip, "mode": mode, "order": k, "n_tokens": n_tok, "letter_mass": mass,
                         "nan": bool(np.isnan(pe).any()), "sec": time.time() - t,
                         **{f"p_{e}": float(v) for e, v in zip(op.EMO_CODES, pe)}})
    if (n + 1) % 10 == 0 or n + 1 == len(CLIPS):
        pd.DataFrame(rows).to_csv(OUT, index=False)
        print(f"{n+1}/{len(CLIPS)} clips, {time.time()-t_start:.0f}s")
df = pd.DataFrame(rows); df.to_csv(OUT, index=False)
print("saved", OUT, df.shape)
"""),
        md("## Quick summary (the real analysis against human votes happens outside Kaggle)"),
        code("""
P = [f"p_{e}" for e in op.EMO_CODES]
df["intended"] = df["clip"].str.split("_").str[2].map(dict(zip(["ANG","DIS","FEA","HAP","NEU","SAD"], op.EMO_CODES)))
avg = df.groupby(["clip", "mode", "intended"])[P].mean().reset_index()  # average over option orders
pa = avg[P].to_numpy()
avg["entropy_bits"] = -(pa * np.log2(np.clip(pa, 1e-12, 1))).sum(1)
avg["top"] = np.array(op.EMO_CODES)[pa.argmax(1)]
avg["correct"] = avg["top"] == avg["intended"]

def jsd(p, q):
    m = (p + q) / 2
    kl = lambda a, b: (a * np.log2(np.clip(a, 1e-12, 1) / np.clip(b, 1e-12, 1))).sum(-1)
    return (kl(p, m) + kl(q, m)) / 2
o = df.pivot_table(index=["clip", "mode"], columns="order", values=P)
order_jsd = np.mean([jsd(o.xs(i, axis=1, level=1).to_numpy(), o.xs(j, axis=1, level=1).to_numpy())
                     for i in range(3) for j in range(i + 1, 3)], axis=0)
avg = avg.merge(pd.DataFrame({"order_jsd": order_jsd}, index=o.index).reset_index(), on=["clip", "mode"])

summary = avg.groupby("mode").agg(clips=("clip", "nunique"), acc_vs_intended=("correct", "mean"),
                                  mean_entropy_bits=("entropy_bits", "mean"), mean_order_jsd=("order_jsd", "mean"))
summary = summary.join(df.groupby("mode").agg(letter_mass=("letter_mass", "mean"), nan_rows=("nan", "sum"),
                                              sec_per_input=("sec", "mean"), tokens=("n_tokens", "mean")))
print(summary.loc[["A", "V", "AV"]].round(3).to_string())
print("\\nHuman reference (all CREMA-D clips): accuracy vs intended A 0.39, V 0.57, AV 0.63; mean vote entropy A 1.24, V 1.03, AV 0.95 bits")
print("\\nTop answer counts per mode:")
print(pd.crosstab(avg["mode"], avg["top"]).loc[["A", "V", "AV"]])
summary.to_csv(f"/kaggle/working/summary_{RUN_NAME}.csv")
"""),
    ]
    return as_notebook(cells)


def as_notebook(cells) -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook()
    nb.cells = cells
    nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                   "language_info": {"name": "python"}}
    return nb


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", type=Path, required=True)
    ap.add_argument("--name", required=True)
    a = ap.parse_args()
    import pandas as pd

    clips = pd.read_csv(a.clips)["clip"].tolist()
    write(build(clips, a.name), a.name)


def write(nb: nbf.NotebookNode, name: str) -> None:
    out = HERE / name
    out.mkdir(exist_ok=True)
    nbf.write(nb, out / "notebook.ipynb")
    slug = f"d2-crema-d-qwen25omni-{name}"
    meta = {
        "id": f"{KAGGLE_USER}/{slug}", "title": slug, "code_file": "notebook.ipynb",
        "language": "python", "kernel_type": "notebook", "is_private": True,
        "enable_gpu": True, "enable_tpu": False, "enable_internet": True,
        "machine_shape": "NvidiaTeslaT4", "dataset_sources": [], "competition_sources": [],
        "kernel_sources": [], "model_sources": [MODEL_SOURCE],
    }
    (out / "kernel-metadata.json").write_text(json.dumps(meta, indent=2))
    print("wrote", out)


if __name__ == "__main__":
    main()
