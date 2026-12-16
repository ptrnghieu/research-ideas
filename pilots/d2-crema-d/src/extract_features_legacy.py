"""Probing features for the models that run in their own environments (round 4, claim C5; GPU):
  minicpm45 / minicpm26   (run in /workspace/venv_minicpm45 or venv_minicpm26)
  baichuan                (run in /workspace/venv_baichuan)

Same output format as extract_features.py (<out>/feats_<mode>.npz with 'clip', 'h<k>' and, where available, 'audio',
'visual'), so analyze_probe.py reads it unchanged. Inputs are built exactly as in run_legacy.py (standard prompt,
option order 0), using its model classes.
  h<k>     language-model hidden state at the answer position, layers at 1/4, 1/2, 3/4 and the end of the stack (all models)
  audio    MiniCPM-o only: projected audio embeddings, mean over the prompt's audio positions   (A, AV)
  visual   MiniCPM-o only: resampled image embeddings, mean over the prompt's image positions   (V, AV)
For Baichuan-Omni-1.5 only the language-model states are saved (the encoder-level comparison is exploratory, P1f).

Pre-check first (prints shapes, saves nothing):
  $W/venv_minicpm45/bin/python extract_features_legacy.py --model minicpm45 --dataset crema --media $W/data/crema --out /tmp/x --smoke 2
Run (resumable):
  $W/venv_minicpm45/bin/python extract_features_legacy.py --model minicpm45 --dataset crema --media $W/data/crema \
      --out $W/feats/minicpm45_crema
Datasets: crema (all clips), ravdess (all clips), et (test split; probes are cross-validated by speaker).
"""

from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

import omni_probe as op
from run_legacy import PATHS, VERSIONS, Baichuan, MiniCPM

HERE = Path(__file__).parent
EXCLUDE = {"1064_IEO_DIS_MD"}


def positions(bounds, n):
    """Token positions covered by [start, end) bounds (nested lists or tensors), clipped to the sequence length."""
    idx = []
    if bounds is None:
        return idx
    if torch.is_tensor(bounds):
        bounds = bounds.tolist()
    for b in bounds:
        if torch.is_tensor(b):
            b = b.tolist()
        if isinstance(b, (list, tuple)) and len(b) == 2 and all(isinstance(v, (int, float)) for v in b):
            idx.extend(range(int(b[0]), min(int(b[1]), n)))
        elif isinstance(b, (list, tuple)):
            idx.extend(positions(b, n))
    return sorted(set(i for i in idx if 0 <= i < n))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=list(PATHS), required=True)
    ap.add_argument("--model-path", default=None)
    ap.add_argument("--dataset", choices=["crema", "ravdess", "et"], required=True)
    ap.add_argument("--media", type=Path, required=True)
    ap.add_argument("--clips", type=Path, default=None)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--smoke", type=int, default=0)
    a = ap.parse_args()
    import transformers
    assert transformers.__version__ == VERSIONS[a.model], \
        f"{a.model} needs transformers {VERSIONS[a.model]}, found {transformers.__version__} (use its own environment)"
    os.environ.setdefault("FORCE_QWENVL_VIDEO_READER", "decord")

    data = HERE.parent / "data"
    a.out.mkdir(parents=True, exist_ok=True)
    folder = lambda c: {"A": a.media / f"{c}_A.wav", "V": a.media / f"{c}_V.mp4",
                        "AV": a.media / f"{c}_AV.mp4", "AV_wav": a.media / f"{c}_AV.wav"}
    if a.dataset == "et":
        v = pd.read_csv(data / "emotiontalk_votes.csv")
        clips = sorted(v[v["split"] == "test"]["clip"].unique())
        names, order, intro, media_for = op.ET_NAMES, op.ET_ORDERS[0], op.INTRO_ET, folder
    elif a.dataset == "ravdess":
        clips = sorted(pd.read_csv(data / "ravdess_votes.csv")["clip"].unique())
        names, order, intro, media_for = op.RAV_NAMES, op.RAV_ORDERS[0], op.INTRO, folder
    else:
        clips = sorted(set(pd.read_csv(data / "human_votes.csv")["clip"]) - EXCLUDE)
        names, order, intro = op.EMO_NAMES, op.ORDERS[0], op.INTRO
        flv_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.flv")})
        mp3_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.mp3")})
        raw, prep = a.out / "tmp_raw", a.out / "tmp_prep"
        media_for = lambda c: op.prepare_media(c, *op.fetch(c, raw, flv_dirs, mp3_dirs), prep)
    if a.clips:
        keep = set(pd.read_csv(a.clips)["clip"])
        clips = [c for c in clips if c in keep]
    text = {md: intro[md] + "\n" + op.question(order, "", names) for md in ["A", "V", "AV"]}

    path = a.model_path or PATHS[a.model]
    m = Baichuan(a.model, path, torch.bfloat16, a.out / "baichuan_cache") if a.model == "baichuan" \
        else MiniCPM(a.model, path, torch.bfloat16)
    net = m.model
    n_layers = (net.config.num_hidden_layers if a.model == "baichuan" else net.llm.config.num_hidden_layers)
    layers = sorted({n_layers // 4, n_layers // 2, 3 * n_layers // 4, n_layers})
    print("model loaded:", a.model, "| language-model layers:", n_layers, "| saving", layers, flush=True)

    def features(md, media):
        if a.model == "baichuan":
            kw = m.bp.make_inputs(net, md, media, text[md])
            with torch.inference_mode():
                out = net(**kw, use_cache=False, output_hidden_states=True, return_dict=True)
            hs = out.hidden_states
            return {f"h{k}": hs[k][0, -1].float().cpu().numpy() for k in layers}, -1, -1, int(kw["input_ids"].shape[1])
        x, _ = m.mp.make_inputs(m.processor, md, media, text[md], version=m.version)
        x = x.to("cuda")
        d = {k: x[k] for k in ("input_ids", "audio_features", "audio_feature_lens", "image_bound", "audio_bounds",
                               "spk_bounds", "pixel_values", "tgt_sizes") if k in x}
        with torch.inference_mode():
            emb, _ = net.get_vllm_embedding(d)
            emb = net.get_omni_embedding(d, input_embeddings=emb, chunk_length=net.config.audio_chunk_length)
            out = net.llm(inputs_embeds=emb, attention_mask=x["attention_mask"], use_cache=False,
                          output_hidden_states=True, return_dict=True)
        n = emb.shape[1]
        row = {f"h{k}": out.hidden_states[k][0, -1].float().cpu().numpy() for k in layers}
        ia = positions(x["audio_bounds"][0] if "audio_bounds" in x else None, n)
        iv = positions(x["image_bound"][0] if "image_bound" in x else None, n)
        if not a.smoke and ((md in ("A", "AV") and not ia) or (md in ("V", "AV") and not iv)):
            raise ValueError("no audio or image positions found")  # keeps the saved arrays aligned
        if md in ("A", "AV") and ia:
            row["audio"] = emb[0, ia].float().mean(0).cpu().numpy()
        if md in ("V", "AV") and iv:
            row["visual"] = emb[0, iv].float().mean(0).cpu().numpy()
        return row, len(ia), len(iv), n

    if a.smoke:
        for c in clips[:a.smoke]:
            media = media_for(c)
            for md in ["A", "V", "AV"]:
                row, na, nv, n = features(md, media)
                print(c, md, "tokens", n, "audio positions", na, "image positions", nv,
                      {k: v.shape for k, v in row.items()}, flush=True)
        print("smoke OK (MiniCPM-o: A and AV need audio positions > 0, V and AV image positions > 0; Baichuan: -1 = not used)")
        return

    store, done = {}, {}
    for md in ["A", "V", "AV"]:
        f = a.out / f"feats_{md}.npz"
        store[md] = {k: list(v) for k, v in np.load(f, allow_pickle=True).items()} if f.exists() else {"clip": []}
        done[md] = set(store[md]["clip"])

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
            try:
                row, *_ = features(md, media)
            except Exception as e:
                errors.append((f"{c}/{md}", repr(e)[:200])); torch.cuda.empty_cache(); continue
            s = store[md]
            s["clip"].append(c)
            for k, v in row.items():
                s.setdefault(k, []).append(v.astype(np.float16))
        if (i + 1) % 200 == 0:
            save(); el = time.time() - t0
            print(f"{i + 1}/{len(clips)} | {el / 3600:.2f} h | ~{el / (i + 1) * (len(clips) - i - 1) / 3600:.2f} h left | "
                  f"errors {len(errors)}", flush=True)
    save()
    if errors:
        pd.DataFrame(errors, columns=["item", "error"]).to_csv(a.out / "errors.csv", index=False)
    print("saved", a.out, {md: len(s["clip"]) for md, s in store.items()}, "| errors:", len(errors))


if __name__ == "__main__":
    main()
