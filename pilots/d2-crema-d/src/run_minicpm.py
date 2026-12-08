"""MiniCPM-o 4.5 probe as a plain script (rented GPU), for RAVDESS speech. Same loop, prompts and output columns as
the Kaggle MiniCPM notebooks (kaggle/build_minicpm_notebooks.py), on one GPU.

MiniCPM-o 4.5 needs transformers 4.51.0, so it runs in its own environment (see vastai/README.md §6):
  python -m venv --system-site-packages /workspace/venv_mcpm && /workspace/venv_mcpm/bin/pip install "transformers==4.51.0"
  /workspace/venv_mcpm/bin/python run_minicpm.py --media /workspace/data/ravdess_media --out /workspace/out/minicpm_ravdess.csv
  (first: --smoke 3 prints free-text answers and checks for NaN, saves nothing)
"""

from __future__ import annotations

import argparse
import os
import random
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

import minicpm_probe as mp
import omni_probe as op

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-path", default="openbmb/MiniCPM-o-4_5")
    ap.add_argument("--media", type=Path, required=True, help="RAVDESS media folder from ravdess_prep.py")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--clips", type=Path, default=None)
    ap.add_argument("--conditions", nargs="+", default=["standard", "cue"])
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--smoke", type=int, default=0)
    a = ap.parse_args()

    import transformers
    from transformers import AutoModel, AutoProcessor

    assert transformers.__version__ == "4.51.0", f"MiniCPM-o 4.5 needs transformers 4.51.0, found {transformers.__version__}"
    dtype = getattr(torch, a.dtype)
    names, orders, codes, intro, modes = op.RAV_NAMES, op.RAV_ORDERS, op.RAV_CODES, op.INTRO, ["A", "V", "AV"]
    clips = sorted(pd.read_csv(HERE.parent / "data" / "ravdess_votes.csv")["clip"].unique())
    if a.clips:
        keep = set(pd.read_csv(a.clips)["clip"])
        clips = [c for c in clips if c in keep]
    order_run = clips[:]
    random.Random(0).shuffle(order_run)
    media_for = lambda c: {"A": a.media / f"{c}_A.wav", "V": a.media / f"{c}_V.mp4",
                           "AV": a.media / f"{c}_AV.mp4", "AV_wav": a.media / f"{c}_AV.wav"}

    model = AutoModel.from_pretrained(a.model_path, trust_remote_code=True, torch_dtype=dtype, attn_implementation="sdpa",
                                      init_vision=True, init_audio=True, init_tts=False, device_map="cuda:0").eval()
    processor = AutoProcessor.from_pretrained(a.model_path, trust_remote_code=True)
    ids = mp.letter_token_ids(processor.tokenizer, len(names))
    dev = "cuda:0"
    print("model loaded | GPU memory %.1f GiB" % (torch.cuda.memory_allocated() / 2 ** 30), flush=True)

    if a.smoke:
        for c in order_run[:a.smoke]:
            m = media_for(c)
            for mode in modes:
                x, _ = mp.make_inputs(processor, mode, m, mp.prompt_text(mode, orders[0], names=names, intro=intro))
                p, mass = mp.letter_probs(model, x, ids, dev)
                print(c, mode, f"letter mass {mass:.2f} | top {names[orders[0][int(np.nanargmax(p))]]} | nan {np.isnan(p).any()}")
            content, omni = mp.content_for("AV", m, intro["AV"] + "\nWhat emotion does the person express, and what cues tell you?")
            print("   AV ->", model.chat(msgs=[{"role": "user", "content": content}], processor=processor, max_new_tokens=60,
                                     do_sample=False, use_tts_template=True, enable_thinking=False, omni_mode=omni, max_slice_nums=1))
        return

    rows, errors = [], []
    if a.out.exists():
        rows = pd.read_csv(a.out, keep_default_na=False).to_dict("records")
        print("resuming:", len(rows), "rows")
    done = {(r["condition"], r["item"], r["mode"], int(r["order"])) for r in rows}

    def run(cond, item, mode, k, media, instruction=""):
        if (cond, item, mode, k) in done:
            return
        t = time.time()
        try:
            x, _ = mp.make_inputs(processor, mode, media, mp.prompt_text(mode, orders[k], instruction, "", names, intro))
            p, mass = mp.letter_probs(model, x, ids, dev)
        except Exception as e:
            errors.append((cond, item, mode, k, repr(e)[:300])); torch.cuda.empty_cache(); return
        pe = op.to_emotions(p, orders[k], len(names))
        rows.append({"condition": cond, "item": item, "mode": mode, "order": k, "n_options": len(names),
                     "n_tokens": int(x["input_ids"].shape[1]), "letter_mass": mass, "nan": bool(np.isnan(pe).any()),
                     "sec": time.time() - t, "dtype": a.dtype, "model": "minicpm",
                     **{f"p_{e}": float(v) for e, v in zip(codes, pe)}})

    def save():
        a.out.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(a.out, index=False)
        if errors:
            pd.DataFrame(errors, columns=["condition", "item", "mode", "order", "error"]).to_csv(
                a.out.with_name(a.out.stem + "_errors.csv"), index=False)

    null = op.make_null_media(a.out.parent / "tmp_prep", seconds=3.5, size="640x360", rate="30", tag="NULLRAV")
    for mode in modes:
        for k in range(3):
            for cond in a.conditions:
                run("null" if cond == "standard" else "null_cue", "NULL", mode, k, null,
                    op.CUE_INSTRUCTION[mode] if cond == "cue" else "")
    t0 = time.time()
    for n, c in enumerate(order_run):
        m = media_for(c)
        for cond in a.conditions:
            for mode in modes:
                run(cond, c, mode, 0, m, op.CUE_INSTRUCTION[mode] if cond == "cue" else "")
        if (n + 1) % 50 == 0:
            save(); el = time.time() - t0
            print(f"{n + 1}/{len(order_run)} | {el / 3600:.2f} h | ~{el / (n + 1) * (len(order_run) - n - 1) / 3600:.2f} h left | errors {len(errors)}", flush=True)
    save()
    print("saved", a.out, len(rows), "rows | errors:", len(errors))


if __name__ == "__main__":
    main()
