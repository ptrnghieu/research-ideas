"""Probing features for MiniCPM-o 4.5 (claim map C5; GPU, run in /workspace/venv_minicpm45).

Same output format as extract_features.py (feats_<mode>.npz with 'clip', 'audio', 'visual', 'h<k>'), so
analyze_probe.py reads it unchanged:
  audio    audio-encoder output after the model's projection, mean over the audio positions of the prompt  (A, AV)
  visual   vision-encoder output after the resampler, mean over the image positions of the prompt          (V, AV)
  h<k>     language-model hidden state at the answer position for layers at 1/4, 1/2, 3/4 and the end of the stack
The input is built exactly as in run_legacy.py / minicpm_probe.py (standard prompt, option order 0).

Pre-check first (prints shapes, saves nothing):
  /workspace/venv_minicpm45/bin/python extract_features_minicpm.py --media /workspace/data/crema --out /tmp/x --smoke 3
Run (all CREMA-D clips, resumable):
  /workspace/venv_minicpm45/bin/python extract_features_minicpm.py --media /workspace/data/crema \
      --out /workspace/feats/minicpm45_crema
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

import minicpm_probe as mp
import omni_probe as op

HERE = Path(__file__).parent
EXCLUDE = {"1064_IEO_DIS_MD"}


def positions(bounds, n):
    """Token positions covered by a list of [start, end) bounds (tensor or list), clipped to the sequence length."""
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
    ap.add_argument("--model-path", default="openbmb/MiniCPM-o-4_5")
    ap.add_argument("--media", type=Path, required=True)
    ap.add_argument("--clips", type=Path, default=None)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--smoke", type=int, default=0)
    a = ap.parse_args()

    from transformers import AutoModel, AutoProcessor
    model = AutoModel.from_pretrained(a.model_path, trust_remote_code=True, torch_dtype=torch.bfloat16,
                                      attn_implementation="sdpa", init_vision=True, init_audio=True,
                                      init_tts=False).eval().cuda()
    processor = AutoProcessor.from_pretrained(a.model_path, trust_remote_code=True)
    n_layers = model.llm.config.num_hidden_layers
    layers = sorted({n_layers // 4, n_layers // 2, 3 * n_layers // 4, n_layers})
    print("model loaded | language-model layers:", n_layers, "| saving", layers, flush=True)

    data = HERE.parent / "data"
    clips = sorted(set(pd.read_csv(data / "human_votes.csv")["clip"]) - EXCLUDE)
    if a.clips:
        keep = set(pd.read_csv(a.clips)["clip"])
        clips = [c for c in clips if c in keep]
    flv_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.flv")})
    mp3_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.mp3")})
    a.out.mkdir(parents=True, exist_ok=True)
    raw, prep = a.out / "tmp_raw", a.out / "tmp_prep"
    media_for = lambda c: op.prepare_media(c, *op.fetch(c, raw, flv_dirs, mp3_dirs), prep)
    text = {md: op.INTRO[md] + "\n" + op.question(op.ORDERS[0], "", op.EMO_NAMES) for md in ["A", "V", "AV"]}

    def features(md, media):
        x, _ = mp.make_inputs(processor, md, media, text[md], version="4.5")
        x = x.to("cuda")
        data_ = {k: x[k] for k in ("input_ids", "audio_features", "audio_feature_lens", "image_bound", "audio_bounds",
                                   "spk_bounds", "pixel_values", "tgt_sizes") if k in x}
        with torch.inference_mode():
            emb, _ = model.get_vllm_embedding(data_)
            emb = model.get_omni_embedding(data_, input_embeddings=emb, chunk_length=model.config.audio_chunk_length)
            out = model.llm(inputs_embeds=emb, attention_mask=x["attention_mask"], use_cache=False,
                            output_hidden_states=True, return_dict=True)
        n = emb.shape[1]
        row = {f"h{k}": out.hidden_states[k][0, -1].float().cpu().numpy() for k in layers}
        ia = positions(x.get("audio_bounds", [None])[0] if x.get("audio_bounds") is not None else None, n)
        iv = positions(x.get("image_bound", [None])[0] if x.get("image_bound") is not None else None, n)
        if not a.smoke and ((md in ("A", "AV") and not ia) or (md in ("V", "AV") and not iv)):
            raise ValueError(f"no {'audio' if md != 'V' and not ia else 'image'} positions found")  # keeps arrays aligned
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
        print("smoke OK: check that A has audio positions > 0, V has image positions > 0, AV has both")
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
