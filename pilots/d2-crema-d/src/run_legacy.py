"""Probe runner for the omni models that need older library versions (plain script, rented GPU):

  minicpm45   MiniCPM-o 4.5        transformers 4.51.0              (minicpm_probe.py)
  minicpm26   MiniCPM-o 2.6        transformers 4.44.2              (minicpm_probe.py, version "2.6")
  baichuan    Baichuan-Omni-1.5    transformers 4.45.0, torch 2.4, flash-attn   (baichuan_probe.py)

Each model runs in its own environment (vastai/setup_legacy.sh makes them). Same datasets, prompts, option orders,
content-free inputs and output columns as run_probe.py, so every analysis script reads the results unchanged.
On GPUs older than the RTX 50 series (these pinned versions predate it): RTX 4090 / A6000 / L40S / A100 / H100.

  /workspace/venv_minicpm26/bin/python run_legacy.py --model minicpm26 --dataset crema --media /workspace/data/crema \
      --out /workspace/out/minicpm26_crema.csv
  (first: --smoke 3 prints free-text answers and letter checks, saves nothing)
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

import omni_probe as op
import stimuli as st

HERE = Path(__file__).parent
EXCLUDE = {"1064_IEO_DIS_MD"}
PATHS = {"minicpm45": "openbmb/MiniCPM-o-4_5", "minicpm26": "openbmb/MiniCPM-o-2_6", "baichuan": "baichuan-inc/Baichuan-Omni-1d5"}
VERSIONS = {"minicpm45": "4.51.0", "minicpm26": "4.44.2", "baichuan": "4.45.0"}


class MiniCPM:
    def __init__(self, name, path, dtype):
        from transformers import AutoModel, AutoProcessor

        import minicpm_probe as mp

        self.mp, self.version = mp, ("2.6" if name == "minicpm26" else "4.5")
        self.model = AutoModel.from_pretrained(path, trust_remote_code=True, torch_dtype=dtype, attn_implementation="sdpa",
                                               init_vision=True, init_audio=True, init_tts=False).eval().cuda()
        self.processor = AutoProcessor.from_pretrained(path, trust_remote_code=True)
        self.tok = self.processor.tokenizer

    def letter_probs(self, mode, media, text, ids):
        x, _ = self.mp.make_inputs(self.processor, mode, media, text, version=self.version)
        p, mass = self.mp.letter_probs(self.model, x, ids, "cuda")
        return p, mass, int(x["input_ids"].shape[1])

    def chat(self, mode, media, text):
        content, omni = self.mp.content_for(mode, media, text, self.version)
        kw = dict(msgs=[{"role": "user", "content": content}], processor=self.processor, max_new_tokens=60, use_tts_template=True,
                  max_slice_nums=1)
        if self.version == "2.6":
            if omni:
                kw["msgs"] = [{"role": "user", "content": [self.mp.OMNI_SYS_26]}] + kw["msgs"]
            return self.model.chat(**kw, tokenizer=self.tok, sampling=False, omni_input=omni, use_image_id=False)
        return self.model.chat(**kw, do_sample=False, enable_thinking=False, omni_mode=omni)


class Baichuan:
    def __init__(self, name, path, dtype, cache):
        from transformers import AutoModelForCausalLM, AutoTokenizer

        import baichuan_probe as bp

        self.bp = bp
        # The model's code imports helper files that ship inside the model folder (vector_quantize.py,
        # generation_utils.py, ...) as if they were installed packages: put that folder on the import path.
        import sys

        from huggingface_hub import snapshot_download

        local = path if Path(path).is_dir() else snapshot_download(path)
        sys.path.insert(0, local)
        self.model = AutoModelForCausalLM.from_pretrained(local, trust_remote_code=True, torch_dtype=dtype).cuda().eval()
        self.tok = AutoTokenizer.from_pretrained(local, trust_remote_code=True)
        self.model.training = False
        cache.mkdir(parents=True, exist_ok=True)
        self.model.bind_processor(self.tok, training=False, relative_path=str(cache))

    def letter_probs(self, mode, media, text, ids):
        kw = self.bp.make_inputs(self.model, mode, media, text)
        p, mass = self.bp.letter_probs(self.model, kw, ids)
        return p, mass, int(kw["input_ids"].shape[1])

    def chat(self, mode, media, text):
        return self.bp.chat(self.model, self.tok, mode, media, text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=list(PATHS), required=True)
    ap.add_argument("--model-path", default=None, help="default: the official Hugging Face repository")
    ap.add_argument("--dataset", choices=["crema", "et", "ravdess"], required=True)
    ap.add_argument("--media", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--clips", type=Path, default=None)
    ap.add_argument("--conditions", nargs="+", default=["standard", "cue"])
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--max-hours", type=float, default=1e9)
    ap.add_argument("--smoke", type=int, default=0)
    ap.add_argument("--variant", default=None, help="noise:<snr_db> | blur:<sigma> | trunc:<seconds> (stimuli.py)")
    ap.add_argument("--pairs", type=Path, default=None, help="conflicting cues: CSV with pair, voice_clip, face_clip (CREMA-D)")
    ap.add_argument("--modes", nargs="+", default=None)
    ap.add_argument("--lang", choices=["en", "zh"], default="en")
    ap.add_argument("--orders", nargs="+", type=int, default=[0],
                    help="option orders to ask (indices into the dataset's orders; default: the first only)")
    a = ap.parse_args()

    import transformers

    assert transformers.__version__ == VERSIONS[a.model], \
        f"{a.model} needs transformers {VERSIONS[a.model]}, found {transformers.__version__} (use its own environment)"
    os.environ.setdefault("FORCE_QWENVL_VIDEO_READER", "decord")
    dtype = getattr(torch, a.dtype)
    data = HERE.parent / "data"
    folder = lambda c: {"A": a.media / f"{c}_A.wav", "V": a.media / f"{c}_V.mp4",
                        "AV": a.media / f"{c}_AV.mp4", "AV_wav": a.media / f"{c}_AV.wav"}
    if a.dataset == "et":
        names, orders, codes, intro, modes = op.ET_NAMES, op.ET_ORDERS, op.ET_CODES, op.INTRO_ET, ["T", "A", "V", "AV"]
        votes = pd.read_csv(data / "emotiontalk_votes.csv")
        clips = sorted(votes["clip"].unique()) if a.clips else sorted(votes[votes["split"] == "test"]["clip"].unique())
        tr = pd.read_csv(data / "emotiontalk_transcripts.csv", keep_default_na=False).set_index("clip")["transcript"].to_dict()
        media_for, null_kw = folder, dict(seconds=4.0, size="360x640", rate="30", tag="NULLET")
    elif a.dataset == "ravdess":
        names, orders, codes, intro, modes = op.RAV_NAMES, op.RAV_ORDERS, op.RAV_CODES, op.INTRO, ["A", "V", "AV"]
        clips, tr = sorted(pd.read_csv(data / "ravdess_votes.csv")["clip"].unique()), {}
        media_for, null_kw = folder, dict(seconds=3.5, size="640x360", rate="30", tag="NULLRAV")
    else:
        names, orders, codes, intro, modes = op.EMO_NAMES, op.ORDERS, op.EMO_CODES, op.INTRO, ["A", "V", "AV"]
        clips = sorted(set(pd.read_csv(data / "human_votes.csv")["clip"]) - EXCLUDE)
        tr = {c: op.SENTENCES[c.split("_")[1]] for c in clips}
        flv_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.flv")})
        mp3_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.mp3")})
        raw, prep = a.out.parent / "tmp_raw", a.out.parent / f"tmp_prep_{a.model}"

        def media_for(c):
            flv, mp3 = op.fetch(c, raw, flv_dirs, mp3_dirs)
            return op.prepare_media(c, flv, mp3, prep)
        null_kw = {}
    if a.clips:
        keep = set(pd.read_csv(a.clips)["clip"])
        clips = [c for c in clips if c in keep]
    nopt = len(names)
    if a.lang == "zh":
        assert a.conditions == ["standard"], "--lang zh: standard prompt only"
        names = op.ET_NAMES_ZH if a.dataset == "et" else op.EMO_NAMES_ZH
        intro = op.INTRO_ET_ZH if a.dataset == "et" else op.INTRO_ZH
        assert a.dataset != "ravdess", "no Chinese option names for RAVDESS"
    pair_of = {}
    if a.pairs:
        pr = pd.read_csv(a.pairs)
        pair_of = {r.pair: (r.voice_clip, r.face_clip) for r in pr.itertuples()}
        clips = sorted(pair_of)
        base_media = media_for

        def media_for(p):
            v, f = pair_of[p]
            return st.dub(base_media(f), base_media(v), p, a.out.parent / f"tmp_pairs_{a.model}")
        modes = a.modes or ["AV"]
    elif a.modes:
        modes = [m for m in modes if m in a.modes]
    if a.variant:
        raw_media = media_for
        media_for = lambda c: st.apply_variant(raw_media(c), c, a.variant, a.out.parent / f"tmp_variants_{a.model}")
    order_run = clips[:]
    random.Random(0).shuffle(order_run)

    path = a.model_path or PATHS[a.model]
    m = Baichuan(a.model, path, dtype, a.out.parent / "baichuan_cache") if a.model == "baichuan" else MiniCPM(a.model, path, dtype)
    if a.lang == "zh":  # the models' own Chinese default system prompts
        if a.model == "baichuan":
            m.bp.SYSTEM = "你是一个AI助手。"
        else:
            m.mp.OMNI_SYS_26 = "你是一个AI助手。你能接受视频，音频和文本输入并输出语音和文本。"
    ids = op.letter_token_ids(m.tok, nopt)
    print("model loaded:", a.model, "| GPU memory %.1f GiB" % (torch.cuda.memory_allocated() / 2 ** 30), flush=True)
    text_for = lambda mode, k, instr, sent: (intro["T"].format(sentence=sent) if mode == "T" else intro[mode]) + "\n" + (
        op.question_zh(orders[k], names) if a.lang == "zh" else op.question(orders[k], instr, names))

    if a.smoke:
        for c in order_run[:a.smoke]:
            md = media_for(c)
            for mode in modes:
                p, mass, n = m.letter_probs(mode, md, text_for(mode, 0, "", tr.get(c, "")), ids)
                print(f"{c} {mode} tokens={n} letter_mass={mass:.2f} top={names[orders[0][int(np.nanargmax(p))]]} nan={np.isnan(p).any()}")
            print("   AV ->", repr(m.chat("AV", md, intro["AV"] + "\nWhat emotion does the person express, and what cues tell you?")))
        return

    rows, errors = [], []
    if a.out.exists():
        rows = pd.read_csv(a.out, keep_default_na=False).to_dict("records")
        print("resuming:", len(rows), "rows")
    done = {(r["condition"], r["item"], r["mode"], int(r["order"])) for r in rows}

    def run(cond, item, mode, k, media, sentence=""):
        if (cond, item, mode, k) in done:
            return
        instr = op.CUE_INSTRUCTION[mode] if (cond.endswith("cue") and mode != "T") else ""
        t = time.time()
        try:
            p, mass, n = m.letter_probs(mode, media, text_for(mode, k, instr, sentence), ids)
        except Exception as e:  # e.g. out of memory on an unusually long clip
            errors.append((cond, item, mode, k, repr(e)[:300])); torch.cuda.empty_cache(); return
        pe = op.to_emotions(p, orders[k], nopt)
        rows.append({"condition": cond, "item": item, "mode": mode, "order": k, "n_options": nopt, "n_tokens": n,
                     "readout": "letter", "letter_mass": mass, "nan": bool(np.isnan(pe).any()), "sec": time.time() - t,
                     "model": a.model, "dtype": a.dtype, "variant": a.variant or ("pairs" if a.pairs else ""), "lang": a.lang,
                     **{f"p_{e}": float(v) for e, v in zip(codes, pe)}})

    def save():
        a.out.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(a.out, index=False)
        if errors:
            pd.DataFrame(errors, columns=["condition", "item", "mode", "order", "error"]).to_csv(
                a.out.with_name(a.out.stem + "_errors.csv"), index=False)

    null = op.make_null_media(a.out.parent / f"tmp_null_{a.model}", **null_kw)
    for mode in ([] if (a.variant or a.pairs or a.lang != "en") else [md for md in modes if md != "T"]):
        for k in range(3):
            for cond in a.conditions:
                run("null" if cond == "standard" else "null_cue", "NULL", mode, k, null)
    t0 = time.time()
    for n_done, c in enumerate(order_run):
        if (time.time() - t0) / 3600 > a.max_hours:
            print("time limit reached"); break
        try:
            md = media_for(c)
        except Exception as e:
            errors.append(("media", c, "", -1, repr(e)[:300])); continue
        for k in a.orders:
            for cond in a.conditions:
                for mode in modes:
                    if mode == "T" and cond != "standard":
                        continue
                    run(cond, c, mode, k, md, sentence=tr.get(c, ""))
        if (n_done + 1) % 50 == 0:
            save(); el = time.time() - t0
            print(f"{n_done + 1}/{len(order_run)} | {el / 3600:.2f} h | ~{el / (n_done + 1) * (len(order_run) - n_done - 1) / 3600:.2f} h left | errors {len(errors)}", flush=True)
    save()
    print("saved", a.out, len(rows), "rows | errors:", len(errors))


if __name__ == "__main__":
    main()
