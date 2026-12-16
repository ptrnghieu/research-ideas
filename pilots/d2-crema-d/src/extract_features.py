"""Save frozen internal representations for the probing experiment (C). GPU.

Question: is the emotion information people use in the voice-only and face-only clips present inside the model
(audio / vision encoders, language-model layers) even though the zero-shot answer doesn't reflect it?

For every clip and version (A, V, AV), one forward pass with the standard prompt (option order 0), saving
  audio      audio-encoder output, mean over time       (A, AV)
  visual     vision-encoder output, mean over tokens    (V, AV)
  h<k>       language-model hidden state at the last prompt position (where the answer letter is read) for layers
             at 1/4, 1/2, 3/4 and the end of the stack
as float16 arrays in <out>/feats_<mode>.npz (with the clip ids). Resumable: partial files are kept every 200 clips.
analyze_probe.py fits the probes (CPU).

Run:
  python extract_features.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --dataset crema \
      --media /workspace/data/crema --out /workspace/feats/qwen25_crema
"""

from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

import omni_models as om
import omni_probe as op

HERE = Path(__file__).parent
EXCLUDE = {"1064_IEO_DIS_MD"}


def first_tensor(o):
    if torch.is_tensor(o):
        return o
    if hasattr(o, "last_hidden_state") and o.last_hidden_state is not None:
        return o.last_hidden_state
    if isinstance(o, (tuple, list)):
        return first_tensor(o[0])
    raise TypeError(type(o))


def pooled(t):
    t = t.float()
    return t.reshape(-1, t.shape[-1]).mean(0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=["qwen25", "qwen3"], required=True)
    ap.add_argument("--model-path", required=True)
    ap.add_argument("--dataset", choices=["crema", "et", "ravdess"], required=True)
    ap.add_argument("--media", type=Path, required=True)
    ap.add_argument("--clips", type=Path, default=None, help="CSV with a 'clip' column (default: all CREMA-D / ET test)")
    ap.add_argument("--splits", nargs="+", default=["test"], help="EmotionTalk splits to include (default: test)")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--dtype", default="bfloat16")
    a = ap.parse_args()

    os.environ.setdefault("FORCE_QWENVL_VIDEO_READER", "decord")
    data = HERE.parent / "data"
    a.out.mkdir(parents=True, exist_ok=True)
    if a.dataset == "et":
        v = pd.read_csv(data / "emotiontalk_votes.csv")
        clips = sorted(v[v["split"].isin(a.splits)]["clip"].unique())
        names, intro, order = op.ET_NAMES, op.INTRO_ET, op.ET_ORDERS[0]
        media_for = lambda c: {"A": a.media / f"{c}_A.wav", "V": a.media / f"{c}_V.mp4",
                               "AV": a.media / f"{c}_AV.mp4", "AV_wav": a.media / f"{c}_AV.wav"}
    elif a.dataset == "ravdess":  # media prepared by ravdess_prep.py
        clips = sorted(pd.read_csv(data / "ravdess_votes.csv")["clip"].unique())
        names, intro, order = op.RAV_NAMES, op.INTRO, op.RAV_ORDERS[0]
        media_for = lambda c: {"A": a.media / f"{c}_A.wav", "V": a.media / f"{c}_V.mp4",
                               "AV": a.media / f"{c}_AV.mp4", "AV_wav": a.media / f"{c}_AV.wav"}
    else:
        clips = sorted(set(pd.read_csv(data / "human_votes.csv")["clip"]) - EXCLUDE)
        names, intro, order = op.EMO_NAMES, op.INTRO, op.ORDERS[0]
        flv_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.flv")})
        mp3_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.mp3")})
        raw, prep = a.out / "tmp_raw", a.out / "tmp_prep"

        def media_for(c):
            flv, mp3 = op.fetch(c, raw, flv_dirs, mp3_dirs)
            return op.prepare_media(c, flv, mp3, prep)
    if a.clips:
        keep = set(pd.read_csv(a.clips)["clip"])
        clips = [c for c in clips if c in keep]

    ad = om.make_adapter(a.model, a.model_path, getattr(torch, a.dtype))
    net = ad.net
    inner = net.model
    n_layers = len(inner.language_model.layers)
    layers = sorted({n_layers // 4, n_layers // 2, 3 * n_layers // 4, n_layers})
    print("model loaded | language-model layers:", n_layers, "| saving hidden states of layers", layers, flush=True)

    grab = {}
    inner.audio_tower.register_forward_hook(lambda m, i, o: grab.__setitem__("audio", pooled(first_tensor(o))))
    inner.visual.register_forward_hook(lambda m, i, o: grab.__setitem__("visual", pooled(first_tensor(o))))

    store = {}
    for md in ["A", "V", "AV"]:
        f = a.out / f"feats_{md}.npz"
        if f.exists():
            z = np.load(f, allow_pickle=True)
            store[md] = {k: list(z[k]) for k in z.files}
        else:
            store[md] = {"clip": []}
    done = {md: set(store[md]["clip"]) for md in store}

    def save():
        for md, s in store.items():
            np.savez(a.out / f"feats_{md}.npz", **{k: np.array(v) for k, v in s.items()})

    t0, errors = time.time(), []
    for i, c in enumerate(clips):
        try:
            media = media_for(c)
        except Exception as e:
            errors.append((c, repr(e)[:200])); continue
        for md in ["A", "V", "AV"]:
            if c in done[md]:
                continue
            grab.clear()
            try:
                x, _ = ad.build(md, media, order, names=names, intro=intro)
                with torch.no_grad():
                    out = net(**ad._dev(x), use_audio_in_video=(md == "AV"), output_hidden_states=True, return_dict=True)
            except Exception as e:  # e.g. out of memory on an unusually long clip
                errors.append((f"{c}/{md}", repr(e)[:200])); torch.cuda.empty_cache(); continue
            row = {f"h{k}": out.hidden_states[k][0, -1].float() for k in layers}
            row.update(grab)
            s = store[md]
            s["clip"].append(c)
            for k, t in row.items():
                s.setdefault(k, []).append(t.cpu().numpy().astype(np.float16))
        if (i + 1) % 200 == 0:
            save(); el = time.time() - t0
            print(f"{i + 1}/{len(clips)} | {el / 3600:.2f} h | ~{el / (i + 1) * (len(clips) - i - 1) / 3600:.2f} h left | errors {len(errors)}", flush=True)
    save()
    if errors:
        pd.DataFrame(errors, columns=["item", "error"]).to_csv(a.out / "errors.csv", index=False)
    print("saved", a.out, {md: len(s["clip"]) for md, s in store.items()}, "| errors:", len(errors))


if __name__ == "__main__":
    main()
