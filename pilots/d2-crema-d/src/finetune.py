"""Perception-only fine-tuning test for the D2 diagnosis (Qwen2.5-Omni-7B, CREMA-D).

Diagnosis: the model combines voice and face roughly like people given its own single-cue answers; the gap is in
the single-cue answers. Test: train LoRA adapters on human vote distributions for the voice-only (A) and face-only (V)
versions ONLY, then check whether the voice + face (AV) answer improves without ever training on AV.

  --versions A V      perception-only (the test)
  --versions A V AV   plain fine-tuning on all versions (baseline B4)
  --hard              majority-vote labels instead of vote distributions (baseline B5)

Training signal: the model's probabilities over the 6 option letters at the first answer token (the read-out used in
all analyses), matched to the raw human vote proportions of that clip and version (soft cross-entropy). No smoothing:
cross-entropy is linear in the target, so noisy ~10-vote proportions are unbiased on average, whereas add-k smoothing
would flatten every target (3 pseudo-votes on ~10 real ones) and teach the model to be less certain than people.
The option order is shuffled per example (all 720 orders), so the model can't learn letter positions.

Split: the fixed actor split in ../data/actor_split.csv (train 62 / val 10 / test 19 actors). Validation runs every
--eval-every steps on val actors (A, V and AV); the adapter with the best validation log-likelihood summed over the
versions the run trains on is kept (perception-only: A+V, so AV stays untouched; all versions: A+V+AV, so the
baseline is selected as fairly as the method).
Evaluation of the kept adapter on test actors and on EmotionTalk is done with run_probe.py --lora (same read-out as
every other result), so all numbers come from one code path.

Run (rented GPU, bf16):
  python finetune.py --media /workspace/data/crema --out /workspace/ft/percep_s0 --versions A V --seed 0
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import random
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

import omni_probe as op

HERE = Path(__file__).parent
EXCLUDE = {"1064_IEO_DIS_MD"}
ALL_ORDERS = [list(p) for p in itertools.permutations(range(6))]
LORA_TARGET = r"^model\.language_model\.layers\.\d+\.(self_attn\.(q|k|v|o)_proj|mlp\.(gate|up|down)_proj)$"  # text layers only (not the audio/vision encoders)


def load_thinker(path, dtype, device_map="auto"):
    from transformers import Qwen2_5OmniForConditionalGeneration, Qwen2_5OmniProcessor

    m = Qwen2_5OmniForConditionalGeneration.from_pretrained(path, enable_audio_output=False, dtype=dtype,
                                                            device_map=device_map, attn_implementation="sdpa")
    return m.thinker, Qwen2_5OmniProcessor.from_pretrained(path)


def add_lora(thinker, r, alpha, dropout):
    from peft import LoraConfig, get_peft_model

    cfg = LoraConfig(r=r, lora_alpha=alpha, lora_dropout=dropout, target_modules=LORA_TARGET, bias="none")
    return get_peft_model(thinker, cfg)


def to_dev(x, net, dtype):
    dev = next(p.device for p in net.parameters())
    return {k: (v.to(dev, dtype) if torch.is_floating_point(v) else v.to(dev)) if torch.is_tensor(v) else v
            for k, v in x.items()}


def letter_logprobs(net, x, ids, mode):
    out = net(**x, use_audio_in_video=(mode == "AV"), return_dict=True)
    return torch.log_softmax(out.logits[0, -1][ids].float(), dim=-1)  # over the 6 option letters


def target_for(counts, order, hard):
    """Human vote proportions (no smoothing) mapped to letter positions of this option order.
    hard=True: the majority label; ties (common with ~10 votes) share the mass equally."""
    counts = np.asarray(counts, float)
    if hard:
        t = (counts == counts.max()).astype(float)
    else:
        t = counts.copy()
    t = t / t.sum()
    return np.array([t[e] for e in order])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-path", default="Qwen/Qwen2.5-Omni-7B")
    ap.add_argument("--media", type=Path, required=True, help="folder containing CREMA-D VideoFlash/ and AudioMP3/")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--versions", nargs="+", default=["A", "V"])
    ap.add_argument("--hard", action="store_true")
    ap.add_argument("--epochs", type=float, default=2.0)
    ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--accum", type=int, default=16)
    ap.add_argument("--lora-r", type=int, default=16)
    ap.add_argument("--lora-alpha", type=int, default=32)
    ap.add_argument("--lora-dropout", type=float, default=0.05)
    ap.add_argument("--eval-every", type=int, default=150, help="optimizer steps")
    ap.add_argument("--val-clips", type=int, default=300, help="val clips per evaluation (fixed sample)")
    ap.add_argument("--max-train", type=int, default=0, help="debug: cap number of training examples")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--dtype", default="bfloat16")
    a = ap.parse_args()

    os.environ.setdefault("FORCE_QWENVL_VIDEO_READER", "decord")
    random.seed(a.seed); np.random.seed(a.seed); torch.manual_seed(a.seed)
    dtype = getattr(torch, a.dtype)
    a.out.mkdir(parents=True, exist_ok=True)
    data = HERE.parent / "data"

    votes = pd.read_csv(data / "human_votes.csv")
    votes = votes[~votes["clip"].isin(EXCLUDE)]
    split = pd.read_csv(data / "actor_split.csv").set_index("actor")["split"]
    votes["split"] = votes["actor"].map(split)
    counts = {(r.clip, r.mode): np.array([r.A, r.D, r.F, r.H, r.N, r.S], float) for r in votes.itertuples()}
    clips = {s: sorted(votes.loc[votes["split"] == s, "clip"].unique()) for s in ["train", "val", "test"]}
    train = [(c, m) for c in clips["train"] for m in a.versions]
    random.shuffle(train)
    if a.max_train:
        train = train[:a.max_train]
    val = random.Random(123).sample(clips["val"], min(a.val_clips, len(clips["val"])))
    print({k: len(v) for k, v in clips.items()}, "| training examples per epoch:", len(train))

    flv_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.flv")})
    mp3_dirs = sorted({p.parent for p in a.media.rglob("1001_DFA_ANG_XX.mp3")})
    raw, prep = a.out / "tmp_raw", a.out / "tmp_prep"
    media_cache = {}

    def media(c):
        if c not in media_cache:
            flv, mp3 = op.fetch(c, raw, flv_dirs, mp3_dirs)
            media_cache[c] = op.prepare_media(c, flv, mp3, prep)
        return media_cache[c]

    thinker, processor = load_thinker(a.model_path, dtype)
    net = add_lora(thinker, a.lora_r, a.lora_alpha, a.lora_dropout)
    net.print_trainable_parameters()
    if hasattr(net, "gradient_checkpointing_enable"):
        net.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        net.enable_input_require_grads()
    ids = op.letter_token_ids(processor.tokenizer, 6)
    params = [p for p in net.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=a.lr, weight_decay=0.0)
    total_steps = math.ceil(len(train) * a.epochs / a.accum)
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: min(1.0, (s + 1) / max(1, int(0.05 * total_steps))) * max(0.0, 1 - s / max(1, total_steps)))

    def evaluate():
        net.eval()
        res = {m: [] for m in ["A", "V", "AV"]}
        with torch.no_grad():
            for c in val:
                for m in res:
                    x = op.make_inputs(processor, op.conversation(m, media(c), op.ORDERS[0], 2.0), m, media(c))
                    lq = letter_logprobs(net, to_dev(x, net, dtype), ids, m).cpu().numpy()
                    pe = op.to_emotions(np.exp(lq), op.ORDERS[0])
                    cnt = counts[(c, m)]
                    res[m].append((cnt * np.log2(np.clip(pe, 1e-3, 1))).sum() / cnt.sum())
        net.train()
        return {m: float(np.mean(v)) for m, v in res.items()}

    log = []
    best, step, seen, t0 = -1e9, 0, 0, time.time()
    ev = evaluate(); ev.update(step=0, loss=None); log.append(ev); print("val before training:", ev, flush=True)
    net.train()
    n_examples = int(len(train) * a.epochs)
    run_loss = []
    for i in range(n_examples):
        c, m = train[i % len(train)]
        order = random.choice(ALL_ORDERS)
        x = op.make_inputs(processor, op.conversation(m, media(c), order, 2.0), m, media(c))
        tgt = torch.tensor(target_for(counts[(c, m)], order, a.hard), dtype=torch.float32)
        lq = letter_logprobs(net, to_dev(x, net, dtype), ids, m)
        loss = -(tgt.to(lq.device) * lq).sum() / a.accum
        loss.backward()
        run_loss.append(loss.item() * a.accum)
        seen += 1
        if seen % a.accum == 0:
            torch.nn.utils.clip_grad_norm_(params, 1.0)
            opt.step(); sched.step(); opt.zero_grad(set_to_none=True); step += 1
            if step % 20 == 0:
                print(f"step {step}/{total_steps} | loss {np.mean(run_loss[-a.accum * 20:]):.4f} | "
                      f"{(time.time() - t0) / 3600:.2f} h", flush=True)
            if step % a.eval_every == 0:
                ev = evaluate(); ev.update(step=step, loss=float(np.mean(run_loss[-a.accum * a.eval_every:])))
                log.append(ev); print("val:", ev, flush=True)
                score = sum(ev[m] for m in a.versions)  # only the versions this run trains on
                if score > best:
                    best = score
                    net.save_pretrained(a.out / "best_adapter")
                    print("  saved best adapter", flush=True)
                pd.DataFrame(log).to_csv(a.out / "val_log.csv", index=False)
    if step % a.eval_every != 0:  # final validation after the last step (the step count rarely hits a multiple)
        ev = evaluate(); ev.update(step=step, loss=float(np.mean(run_loss[-a.accum * a.eval_every:])))
        log.append(ev); print("val (final):", ev, flush=True)
        score = sum(ev[m] for m in a.versions)
        if score > best:
            best = score
            net.save_pretrained(a.out / "best_adapter")
            print("  saved best adapter", flush=True)
    pd.DataFrame(log).to_csv(a.out / "val_log.csv", index=False)
    json.dump(vars(a) | {"media": str(a.media), "out": str(a.out), "total_steps": total_steps},
              open(a.out / "config.json", "w"), indent=2)
    print(f"done; best validation log-likelihood summed over {'+'.join(a.versions)}:", best)


if __name__ == "__main__":
    main()
