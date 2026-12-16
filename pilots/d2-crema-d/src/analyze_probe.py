"""Probing (experiment C): is the emotion information people use present inside the model? (CPU)

Input: feats_<mode>.npz from extract_features.py. For each version (A, V, AV) and each saved representation (audio
encoder, vision encoder, language-model layers), a linear probe (softmax regression on the top 256 principal
components, trained on the raw human vote proportions, L2 strength chosen on validation clips) predicts the human
votes of held-out clips. Splits: CREMA-D = the fixed actor split (62 train / 10 val / 19 test actors); EmotionTalk =
its own train / val / test split (needs features for all three).

Compared on the same test clips with: the model's zero-shot answer, the zero-shot answer + calibration (fitted on the
training clips), base rates, and (optional) the perception-only fine-tuned model. Reading:
  probe ≫ zero-shot, probe ≈ fine-tuned  →  the information is in the representations; the zero-shot answer doesn't use it
  probe ≈ base rates                      →  the information isn't there (a perception failure in the encoders)

Run:
  python analyze_probe.py --dataset crema --feats /workspace/feats/qwen25_crema \
      --zs ../results/qwen25omni_full_part1.csv ../results/qwen25omni_full_part2.csv \
      --ft ../results/finetune/ft_percep_s0_crema_test.csv --model-name "Qwen2.5-Omni-7B" --out ../results/analysis_probe_qwen25_crema.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

import analyze_integration as ai
from analyze_finetune import model_probs
from training_free import calib_apply, calib_fit, ll

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
MODES = ["A", "V", "AV"]
LAMBDAS = [1e-4, 1e-3, 1e-2, 1e-1, 1.0]
NAMES = {"audio": "audio encoder", "visual": "vision encoder"}


def fit_softmax(X, T, lam):
    """Softmax regression with soft targets T (rows sum to 1) and L2 penalty lam on the weights."""
    N, D = X.shape
    K = T.shape[1]

    def loss(w):
        W, b = w[:D * K].reshape(D, K), w[D * K:]
        Z = X @ W + b
        Z -= Z.max(1, keepdims=True)
        logq = Z - np.log(np.exp(Z).sum(1, keepdims=True))
        G = (np.exp(logq) - T) / N
        return -(T * logq).sum() / N + lam * (W ** 2).sum(), np.concatenate([(X.T @ G + 2 * lam * W).ravel(), G.sum(0)])

    r = minimize(loss, np.zeros(D * K + K), jac=True, method="L-BFGS-B", options={"maxiter": 500})
    return r.x[:D * K].reshape(D, K), r.x[D * K:]


def predict(X, W, b):
    Z = X @ W + b
    Z -= Z.max(1, keepdims=True)
    q = np.exp(Z)
    return q / q.sum(1, keepdims=True)


class Prep:
    """Standardise, project on the top principal components (fitted on training clips), standardise again."""
    def __init__(self, X, k=256):
        self.mu, self.sd = X.mean(0), X.std(0) + 1e-6
        Z = (X - self.mu) / self.sd
        _, _, Vt = np.linalg.svd(Z - Z.mean(0), full_matrices=False)
        self.V = Vt[:min(k, Vt.shape[0])].T
        P = Z @ self.V
        self.m2, self.s2 = P.mean(0), P.std(0) + 1e-6

    def __call__(self, X):
        return ((X - self.mu) / self.sd @ self.V - self.m2) / self.s2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=["crema", "et", "ravdess"], required=True)
    ap.add_argument("--cv-speaker", action="store_true",
                    help="EmotionTalk test split only: cross-validate by speaker (test = one speaker, validation = the next, "
                         "training = the other two; predictions pooled over the four folds)")
    ap.add_argument("--feats", type=Path, required=True)
    ap.add_argument("--zs", nargs="+", type=Path, required=True, help="zero-shot run_probe outputs (letter read-out)")
    ap.add_argument("--ft", type=Path, default=None, help="optional: perception-only fine-tuned run on the test clips")
    ap.add_argument("--model-name", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--shuffle-targets", action="store_true",
                    help="control: permute the human vote targets across training (and validation) clips before fitting")
    a = ap.parse_args()

    if a.dataset == "crema":
        codes = list("ADFHNS")
        votes = pd.read_csv(DATA / "human_votes.csv")
        split = pd.read_csv(DATA / "actor_split.csv").set_index("actor")["split"]
        votes["split"] = votes["actor"].map(split)
        group_of = votes.drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    elif a.dataset == "ravdess":  # fixed actor split, balanced by sex (odd = male): 16 train / 2 val / 6 test actors
        codes = ["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"]
        votes = pd.read_csv(DATA / "ravdess_votes.csv")
        votes["split"] = np.select([votes["actor"] <= 16, votes["actor"] <= 18], ["train", "val"], "test")
        group_of = votes.drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    else:
        codes = ["angry", "disgusted", "fearful", "happy", "neutral", "sad", "surprised"]
        votes = pd.read_csv(DATA / "emotiontalk_votes.csv", dtype={"speaker": str})
        group_of = pd.Series({c: "_".join(c.split("_")[:2]) for c in votes["clip"].unique()})
        speaker_of = votes.drop_duplicates("clip").set_index("clip")["speaker"]
    split_of = votes.drop_duplicates("clip").set_index("clip")["split"]
    hv = votes.set_index(["clip", "mode"])[codes]
    zs = model_probs(a.zs, codes)
    ft = model_probs([a.ft], codes) if a.ft else None

    L = [f"# Probing: {a.model_name}, {dict(crema='CREMA-D', ravdess='RAVDESS', et='EmotionTalk')[a.dataset]}"
         + (" (cross-validated by speaker)" if a.cv_speaker else ""), "",
         "Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). "
         "Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap "
         "over " + ("dialogues" if a.dataset == "et" else "actors") + ". Zero-shot + calibration is fitted on the same training clips.", ""]
    summary = []
    for md in MODES:
        z = np.load(a.feats / f"feats_{md}.npz", allow_pickle=True)
        clips = np.array([str(c) for c in z["clip"]])
        H = hv.xs(md, level="mode").reindex(clips).to_numpy().astype(float)
        ok = (H.sum(1) > 0) & np.array([(c, md) in zs.index for c in clips])
        Zs = zs.xs(md, level="mode").reindex(clips).to_numpy()
        feats = [k for k in z.files if k != "clip"]
        feats = [k for k in ["audio", "visual"] if k in feats] + sorted([k for k in feats if k.startswith("h")], key=lambda k: int(k[1:]))
        T0 = np.where(H.sum(1, keepdims=True) > 0, H / np.maximum(H.sum(1, keepdims=True), 1), 0)

        def evaluate(idx):
            """Fit on idx['train'] (L2 chosen on idx['val']); return predictions on idx['test'] and the chosen L2."""
            Hh, T = H.copy(), T0.copy()
            te = idx["test"]
            if a.shuffle_targets:  # probe-capacity control: same features, targets detached from the clips
                r = np.random.default_rng(0)
                for s_ in ["train", "val"]:
                    i = idx[s_]; j = r.permutation(i)
                    Hh[i], T[i] = Hh[j], T[j]
            rows = {"base rates (training clips)": np.tile(Hh[idx["train"]].sum(0) / Hh[idx["train"]].sum(), (len(te), 1)),
                    "zero-shot answer": Zs[te],
                    "zero-shot + calibration": calib_apply(Zs[te], calib_fit(Zs[idx["train"]], Hh[idx["train"]]))}
            if ft is not None:
                rows["perception-only fine-tuned answer"] = ft.xs(md, level="mode").reindex(clips[te]).to_numpy()
            chosen = {}
            for k in feats:
                X = z[k].astype(np.float64)
                prep = Prep(X[idx["train"]])
                Xtr, Xva, Xte = prep(X[idx["train"]]), prep(X[idx["val"]]), prep(X[te])
                best = max(LAMBDAS, key=lambda lam: ll(Hh[idx["val"]], predict(Xva, *fit_softmax(Xtr, T[idx["train"]], lam))).mean())
                chosen[k] = best
                label = NAMES.get(k, f"language model, layer {k[1:]} (answer position)")
                rows[f"probe: {label}"] = predict(Xte, *fit_softmax(Xtr, T[idx["train"]], best))
            return rows, chosen

        if a.cv_speaker:
            spk = speaker_of.reindex(clips).to_numpy()
            sps = sorted(set(spk[ok]))
            te_all, rows, chosen = [], {}, {}
            for f_, s_ in enumerate(sps):
                v_ = sps[(f_ + 1) % len(sps)]
                idx = {"test": np.where(ok & (spk == s_))[0], "val": np.where(ok & (spk == v_))[0],
                       "train": np.where(ok & (spk != s_) & (spk != v_))[0]}
                r_, c_ = evaluate(idx)
                te_all.append(idx["test"])
                for k_, v in r_.items():
                    rows.setdefault(k_, []).append(v)
                chosen[f"speaker {s_}"] = c_.get(feats[-1])
            te = np.concatenate(te_all)
            rows = {k_: np.concatenate(v) for k_, v in rows.items()}
            idx = {"train": [], "val": [], "test": te}
        else:
            sp = split_of.reindex(clips).to_numpy()
            idx = {s: np.where(ok & (sp == s))[0] for s in ["train", "val", "test"]}
            if a.ft is not None:
                idx["test"] = np.array([i for i in idx["test"] if (clips[i], md) in ft.index])
            if min(len(v) for v in idx.values()) == 0:
                L += [f"## {md}: missing train/val/test clips in the features — skipped", ""]
                continue
            te = idx["test"]
            rows, chosen = evaluate(idx)
        B = ai.Boot(group_of.reindex(clips[te]).to_numpy(), 1000)
        L += [(f"## {md} ({len(te)} clips, speaker folds)" if a.cv_speaker else
               f"## {md} ({len(idx['train'])} train / {len(idx['val'])} val / {len(te)} test clips)"), "",
              "| Predictor | Log-likelihood | − zero-shot + calibration |", "|---|---|---|"]
        ref = ll(H[te], rows["zero-shot + calibration"])
        for name, p in rows.items():
            v = ll(H[te], p)
            L.append(f"| {name} | {ai.f(B.ci_mean(v))} | {ai.f(B.ci_mean(v - ref)) if name != 'zero-shot + calibration' else '—'} |")
        L += ["", "L2 strength chosen on validation: " + ", ".join(f"{k} {v}" for k, v in chosen.items()), ""]
        last = [k_ for k_ in rows if k_.startswith("probe: language model")][-1:]
        for k_ in last:
            d_ = B.ci_mean(ll(H[te], rows[k_]) - ref)
            summary.append(dict(model=a.model_name, dataset=a.dataset, mode=md, probe=k_, probe_ll=ll(H[te], rows[k_]).mean(),
                                calibrated_ll=ref.mean(), diff=d_[0], diff_lo=d_[1], diff_hi=d_[2],
                                base_ll=ll(H[te], rows["base rates (training clips)"]).mean(), n_test=len(te)))
    a.out.write_text("\n".join(L) + "\n")
    pd.DataFrame(summary).to_csv(a.out.with_suffix(".csv"), index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
