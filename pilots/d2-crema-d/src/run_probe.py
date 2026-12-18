"""Run the D2 probe on a rented GPU (plain script; resumable; same output columns as the Kaggle runs).

Examples (see ../vastai/README.md for setup):
  # letter read-out, CREMA-D, all clips, standard + cue prompt
  python run_probe.py --model qwen3 --model-path Qwen/Qwen3-Omni-30B-A3B-Instruct --dataset crema \
      --media /workspace/data/crema --out /workspace/out/qwen3_crema.csv
  # EmotionTalk test split (media prepared by et_prep.py)
  python run_probe.py --model nemotron --model-path nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 \
      --dataset et --media /workspace/data/et_media --out /workspace/out/nemotron_et.csv
  # robustness read-outs on the 600-clip subset
  python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --dataset crema --clips ../data/subset600.csv \
      --readout word --samples 20 --conditions standard --media ... --out .../qwen25_word600.csv
  # always first: a smoke test (3 clips, free-text answers printed, nothing saved)
  python run_probe.py ... --smoke 3

Read-outs:
  letter   probabilities of the option letters at the first answer token (main read-out)
  word     ask for one emotion word (no letters), sample N answers at temperature 1, count
  verbal   ask for stated percentages per emotion (greedy), parse them
"""

from __future__ import annotations

import argparse
import os
import random
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

import omni_models as om
import omni_probe as op
import stimuli as st

HERE = Path(__file__).parent
EXCLUDE = {"1064_IEO_DIS_MD"}  # 62-s CREMA-D clip


STEMS = {"anger": ("ang",), "disgust": ("disg",), "fear": ("fear",), "happiness": ("happ",),
         "neutral": ("neut",), "sadness": ("sad",), "surprise": ("surp",)}


def parse_word(text, names):
    """Index of the emotion named first in the answer (anger/angry, sadness/sad, ...), or -1."""
    t = text.strip().lower()
    best, pos = -1, 10 ** 9
    for i, n in enumerate(names):
        for stem in STEMS[n.lower()]:
            m = re.search(rf"\b{stem}", t)
            if m and m.start() < pos:
                best, pos = i, m.start()
    return best


def parse_verbal(text, names):
    """Percentages stated per emotion ('anger: 20', 'Sadness - 35%', ...); missing ones count as 0."""
    p = np.zeros(len(names))
    for i, n in enumerate(names):
        for stem in STEMS[n.lower()]:
            m = re.search(rf"\b{stem}\w*\W{{0,4}}(\d+(?:\.\d+)?)", text.lower())
            if m:
                p[i] = float(m.group(1))
                break
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=["qwen25", "qwen3", "nemotron"], required=True)
    ap.add_argument("--model-path", required=True)
    ap.add_argument("--dataset", choices=["crema", "et", "ravdess"], required=True)
    ap.add_argument("--media", type=Path, required=True,
                    help="crema: folder containing VideoFlash/ and AudioMP3/ (any depth); et / ravdess: the prepared media folder")
    ap.add_argument("--clips", type=Path, default=None, help="CSV with a 'clip' column (default: all CREMA-D / ET test split)")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--conditions", nargs="+", default=["standard", "cue"])
    ap.add_argument("--orders", nargs="+", type=int, default=[0])
    ap.add_argument("--readout", choices=["letter", "word", "verbal"], default="letter")
    ap.add_argument("--samples", type=int, default=20)
    ap.add_argument("--dtype", default="bfloat16")
    ap.add_argument("--max-hours", type=float, default=1e9)
    ap.add_argument("--smoke", type=int, default=0, help="run N items, print free-text answers, save nothing")
    ap.add_argument("--lora", type=Path, default=None, help="LoRA adapter folder from finetune.py (Qwen models)")
    ap.add_argument("--thinking", action="store_true", help="Nemotron only: reasoning on (greedy), letter read-out after </think>")
    ap.add_argument("--variant", default=None, help="stimulus manipulation: noise:<snr_db> | blur:<sigma> | trunc:<seconds> (stimuli.py)")
    ap.add_argument("--pairs", type=Path, default=None, help="conflicting cues: CSV with pair, voice_clip, face_clip (CREMA-D)")
    ap.add_argument("--modes", nargs="+", default=None, help="only these versions (default: all; with --pairs: AV)")
    ap.add_argument("--lang", choices=["en", "zh"], default="en", help="prompt language (zh: standard prompt only)")
    ap.add_argument("--fps", type=float, default=2.0, help="video frames per second given to the model (Qwen/Nemotron; default 2)")
    ap.add_argument("--label-set", choices=["native", "crema"], default="native",
                    help="RAVDESS only: 'crema' asks with CREMA-D's six labels and keeps only clips portraying one of them "
                         "(cross-dataset test of CREMA-D adapters)")
    ap.add_argument("--drop-surprise", action="store_true",
                    help="EmotionTalk with CREMA-D's 6 emotions (no Surprise option), e.g. for fine-tuned models")
    a = ap.parse_args()

    os.environ.setdefault("FORCE_QWENVL_VIDEO_READER", "decord")
    dtype = getattr(torch, a.dtype)
    data = HERE.parent / "data"
    ET = a.dataset == "et"
    if a.dataset == "ravdess":  # 8 emotions; media prepared by ravdess_prep.py; no text-only mode (2 sentences only)
        names, orders, codes, intro, nopt = op.RAV_NAMES, op.RAV_ORDERS, op.RAV_CODES, op.INTRO, 8
        rv = pd.read_csv(data / "ravdess_votes.csv")
        clips = sorted(rv["clip"].unique())
        if a.label_set == "crema":  # CREMA-D's six labels; RAVDESS clips portraying calm or surprise are left out
            names, orders, codes, nopt = op.EMO_NAMES, op.ORDERS, op.EMO_CODES, 6
            keep = {"neutral", "happy", "sad", "angry", "fearful", "disgust"}
            clips = sorted(rv[rv["emotion"].isin(keep)]["clip"].unique())
        tr = {}
        modes = ["A", "V", "AV"]
        media_for = lambda c: {"A": a.media / f"{c}_A.wav", "V": a.media / f"{c}_V.mp4",
                               "AV": a.media / f"{c}_AV.mp4", "AV_wav": a.media / f"{c}_AV.wav"}
        null_kw = dict(seconds=3.5, size="640x360", rate="30", tag="NULLRAV")
    elif ET:
        names, orders, codes, intro, nopt = op.ET_NAMES, op.ET_ORDERS, op.ET_CODES, op.INTRO_ET, 7
        votes = pd.read_csv(data / "emotiontalk_votes.csv")
        # default: the test split; --clips can select any EmotionTalk clips
        clips = sorted(votes["clip"].unique()) if a.clips else sorted(votes[votes["split"] == "test"]["clip"].unique())
        tr = pd.read_csv(data / "emotiontalk_transcripts.csv", keep_default_na=False).set_index("clip")["transcript"].to_dict()
        if a.drop_surprise:
            names, orders, codes, nopt = op.ET_NAMES[:6], op.ORDERS, op.ET_CODES[:6], 6
        modes = ["T", "A", "V", "AV"]
        media_for = lambda c: {"A": a.media / f"{c}_A.wav", "V": a.media / f"{c}_V.mp4",
                               "AV": a.media / f"{c}_AV.mp4", "AV_wav": a.media / f"{c}_AV.wav"}
        null_kw = dict(seconds=4.0, size="360x640", rate="30", tag="NULLET")
    else:
        names, orders, codes, intro, nopt = op.EMO_NAMES, op.ORDERS, op.EMO_CODES, op.INTRO, 6
        clips = sorted(set(pd.read_csv(data / "human_votes.csv")["clip"]) - EXCLUDE)
        tr = {c: op.SENTENCES[c.split("_")[1]] for c in clips}
        modes = ["A", "V", "AV"]
        flv_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.flv")})
        mp3_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.mp3")})
        print("CREMA-D video folders:", flv_dirs, "| mp3 folders:", mp3_dirs)
        raw, prep = a.out.parent / "tmp_raw", a.out.parent / "tmp_prep"

        def media_for(c):
            flv, mp3 = op.fetch(c, raw, flv_dirs, mp3_dirs)
            return op.prepare_media(c, flv, mp3, prep)
        null_kw = {}
    if a.clips:
        keep = set(pd.read_csv(a.clips)["clip"])
        clips = [c for c in clips if c in keep]
    if a.lang == "zh":
        assert a.readout == "letter" and a.conditions == ["standard"], "--lang zh: letter read-out, standard prompt only"
        names = (op.ET_NAMES_ZH[:nopt] if ET else op.EMO_NAMES_ZH)
        intro = op.INTRO_ET_ZH if ET else op.INTRO_ZH
    pair_of = {}
    if a.pairs:  # items are pairs: the face of one clip with the voice of another
        pr = pd.read_csv(a.pairs)
        pair_of = {r.pair: (r.voice_clip, r.face_clip) for r in pr.itertuples()}
        clips = sorted(pair_of)
        base_media = media_for

        def media_for(p):
            v, f = pair_of[p]
            return st.dub(base_media(f), base_media(v), p, a.out.parent / "tmp_pairs")
        modes = a.modes or ["AV"]
    elif a.modes:
        modes = [m for m in modes if m in a.modes]
    if a.variant:
        raw_media = media_for
        media_for = lambda c: st.apply_variant(raw_media(c), c, a.variant, a.out.parent / "tmp_variants")
    order_run = clips[:]
    random.Random(0).shuffle(order_run)  # fixed random order: a run that stops early is still representative

    if a.thinking and a.model != "nemotron":
        raise SystemExit("--thinking is only implemented for nemotron")
    ad = om.make_adapter(a.model, a.model_path, dtype, thinking=a.thinking) if a.thinking else om.make_adapter(a.model, a.model_path, dtype)
    if a.lora:
        from peft import PeftModel

        ad.set_net(PeftModel.from_pretrained(ad.net, str(a.lora)))
        print("LoRA adapter loaded:", a.lora)
    print("model loaded:", a.model, "| GPUs:", [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())])

    if a.smoke:
        for c in order_run[:a.smoke]:
            m = media_for(c)
            for mode in modes:
                x, n = ad.build(mode, m, orders[0], sentence=tr.get(c, ""), names=names, intro=intro,
                                qtext=f"What emotion does the person express, and what cues tell you?")
                ans = ad.generate(x, mode, 1, temperature=1e-5, max_new_tokens=60)[0]
                x, n = ad.build(mode, m, orders[0], sentence=tr.get(c, ""), names=names, intro=intro,
                                qtext=op.question_zh(orders[0], names) if a.lang == "zh" else None)
                p, mass = ad.letter_probs(x, mode, nopt)
                print(f"{c} {mode} tokens={n} letter_mass={mass:.2f} top={names[orders[0][int(p.argmax())]]} nan={np.isnan(p).any()}\n   -> {ans!r}")
        return

    rows, errors = [], []
    if a.out.exists():
        rows = pd.read_csv(a.out, keep_default_na=False).to_dict("records")
        print("resuming:", len(rows), "rows")
    done = {(r["condition"], r["item"], r["mode"], int(r["order"])) for r in rows}
    t0 = time.time()

    def run(cond, item, mode, k, media, sentence=""):
        if (cond, item, mode, k) in done:
            return
        instr = op.CUE_INSTRUCTION[mode] if (cond.endswith("cue") and mode != "T") else ""
        t = time.time()
        try:
            if a.readout == "letter":
                qz = op.question_zh(orders[k], names) if a.lang == "zh" else None
                x, ntok = ad.build(mode, media, orders[k], instruction=instr, sentence=sentence, names=names, intro=intro, qtext=qz,
                                   fps=a.fps)
                p_l, mass = ad.letter_probs(x, mode, nopt)
                pe, extra = op.to_emotions(p_l, orders[k], nopt), {"letter_mass": mass}
                if a.thinking:
                    extra["think_tokens"] = ad.last_think_len  # -1 = no answer within the token budget
            elif a.readout == "word":
                x, ntok = ad.build(mode, media, orders[k], sentence=sentence, names=names, intro=intro,
                                   qtext=op.word_question(names, instr))
                idx = [parse_word(s, names) for s in ad.generate(x, mode, a.samples, 1.0, max_new_tokens=4)]
                cnt = np.bincount([i for i in idx if i >= 0], minlength=nopt).astype(float)
                pe = cnt / cnt.sum() if cnt.sum() else np.full(nopt, np.nan)
                extra = {"valid": float(np.mean(np.array(idx) >= 0)), "n_samples": a.samples}
            else:
                x, ntok = ad.build(mode, media, orders[k], sentence=sentence, names=names, intro=intro,
                                   qtext=op.verbal_question(names, instr))
                txt = ad.generate(x, mode, 1, temperature=1e-5, max_new_tokens=80)[0]
                raw_p = parse_verbal(txt, names)
                pe = raw_p / raw_p.sum() if raw_p.sum() else np.full(nopt, np.nan)
                extra = {"valid": float(raw_p.sum() > 0), "raw_text": txt.replace("\n", " | ")[:200]}
        except Exception as e:  # e.g. out of memory on an unusually long clip
            errors.append((cond, item, mode, k, repr(e)[:300])); torch.cuda.empty_cache(); return
        rows.append({"condition": cond, "item": item, "mode": mode, "order": k, "n_options": nopt, "n_tokens": ntok,
                     "variant": a.variant or ("pairs" if a.pairs else ""), "lang": a.lang,
                     "readout": a.readout, "nan": bool(np.isnan(pe).any()), "sec": time.time() - t, "model": a.model,
                     **extra, **{f"p_{c}": float(v) for c, v in zip(codes, pe)}})

    def save():
        a.out.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(a.out, index=False)
        if errors:
            pd.DataFrame(errors, columns=["condition", "item", "mode", "order", "error"]).to_csv(
                a.out.with_name(a.out.stem + "_errors.csv"), index=False)

    if a.readout == "letter" and not (a.variant or a.pairs or a.lang != "en"):  # content-free inputs for calibration
        null = op.make_null_media(a.out.parent / "tmp_prep", **null_kw)
        for mode in [m for m in modes if m != "T"]:
            for k in range(3):
                for cond in a.conditions:
                    run("null" if cond == "standard" else "null_cue", "NULL", mode, k, null)

    for n_done, c in enumerate(order_run):
        if (time.time() - t0) / 3600 > a.max_hours:
            print("time limit reached"); break
        try:
            m = media_for(c)
        except Exception as e:
            errors.append(("media", c, "", -1, repr(e)[:300])); continue
        for k in a.orders:
            for cond in a.conditions:
                for mode in modes:
                    if mode == "T" and cond != "standard":
                        continue
                    run(cond, c, mode, k, m, sentence=tr.get(c, ""))
        if (n_done + 1) % 50 == 0:
            save(); el = time.time() - t0
            print(f"{n_done + 1}/{len(order_run)} | {el / 3600:.2f} h | ~{el / (n_done + 1) * (len(order_run) - n_done - 1) / 3600:.2f} h left | errors {len(errors)}", flush=True)
    save()
    print("saved", a.out, len(rows), "rows | errors:", len(errors))


if __name__ == "__main__":
    main()
