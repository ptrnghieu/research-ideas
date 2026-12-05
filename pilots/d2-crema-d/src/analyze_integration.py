"""Do omni models combine voice and face like people do? (cue-combination analysis)

For humans and for a model, on the same clips, using each one's answers under voice only (A),
face only (V) and voice + face (AV):

1. Audio-visual gain: how often AV is *less uncertain* than the more certain single cue, and by how
   much (bits). Humans: plug-in entropy of their votes. Model: entropy of the same number of votes
   drawn from its answer distribution (matched sampling), so both carry the same sampling noise.
2. Cue-combination fit: AV is modelled as a weighted log-linear pooling of the single-cue answers,
       log p_AV(e) = w_A * log p_A(e) + w_V * log p_V(e) + b(e) + const,
   the standard cue-combination model (with independent cues and a flat prior, the ideal observer
   has w_A = w_V = 1). The fitted weights say how much each cue counts in the combined judgement;
   w_A + w_V says how far combination falls short of (or exceeds) adding the evidence up.
   Humans are fitted on their vote distributions (add-0.5 smoothing); the model is fitted on matched-
   sample vote distributions with the same smoothing, so measurement noise affects both equally.
   The model is also fitted on its exact probabilities (no sampling noise) for reference.
3. Conflict clips: when the A and V answers point to different emotions, which one does AV follow.
4. Exploratory: weights by acted emotion (CREMA-D) / final label (EmotionTalk).

95% intervals: cluster bootstrap over actors (CREMA-D) or speakers (EmotionTalk).

Run:  python analyze_integration.py --dataset crema --runs ../results/qwen25omni_full_part1.csv \
          ../results/qwen25omni_full_part2.csv --votes ../data/human_votes.csv \
          --model-name "Qwen2.5-Omni-7B" --out ../results/integration_qwen_crema.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

rng = np.random.default_rng(0)
SETS = {
    "crema": dict(codes=list("ADFHNS"), names=["Anger", "Disgust", "Fear", "Happy", "Neutral", "Sad"],
                  exclude={"1064_IEO_DIS_MD"}),
    "et": dict(codes=["angry", "disgusted", "fearful", "happy", "neutral", "sad", "surprised"],
               names=["Anger", "Disgust", "Fear", "Happy", "Neutral", "Sad", "Surprise"], exclude=set()),
}
MODES = ["A", "V", "AV"]


def H(p):
    p = np.asarray(p, float)
    return -np.where(p > 0, p * np.log2(np.where(p > 0, p, 1)), 0).sum(-1)


def smooth(counts, a=0.5):
    q = counts + a
    return q / q.sum(-1, keepdims=True)


def matched_counts(p, n):
    return rng.multinomial(n, p)  # p: (N,K), n: (N,)


# ---------------------------------------------------------------- cue-combination fit
def fit_pool(pA, pV, target, w=None):
    """Weighted log-linear pooling; target = distributions (rows sum to 1), w = row weights.
    Returns (w_A, w_V, b) minimising cross-entropy of target under the pooled prediction."""
    K = pA.shape[1]
    lA, lV = np.log(pA), np.log(pV)
    w = np.ones(len(target)) if w is None else w

    def loss(theta):
        a, v, b = theta[0], theta[1], np.concatenate([[0.0], theta[2:]])
        z = a * lA + v * lV + b
        z -= z.max(1, keepdims=True)
        logq = z - np.log(np.exp(z).sum(1, keepdims=True))
        q = np.exp(logq)
        L = -(w[:, None] * target * logq).sum() / w.sum()
        g_z = (w[:, None] * (q - target)) / w.sum()  # dL/dz
        grad = np.concatenate([[(g_z * lA).sum(), (g_z * lV).sum()], g_z.sum(0)[1:]])
        return L, grad

    res = minimize(loss, np.concatenate([[1.0, 1.0], np.zeros(K - 1)]), jac=True, method="L-BFGS-B")
    return res.x[0], res.x[1], res


class Boot:
    def __init__(self, groups, reps):
        self.codes, uniq = pd.factorize(groups)
        self.G = len(uniq)
        self.W = rng.multinomial(self.G, np.full(self.G, 1 / self.G), size=reps)  # (reps, G)

    def clip_weights(self, r):
        return self.W[r][self.codes].astype(float)

    def ci_mean(self, x):
        x = np.asarray(x, float)
        s = np.bincount(self.codes, weights=x, minlength=self.G)
        c = np.bincount(self.codes, minlength=self.G)
        b = (self.W @ s) / (self.W @ c)
        return x.mean(), np.percentile(b, 2.5), np.percentile(b, 97.5)


def f(t, d=2):
    return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"


def load(dataset, runs, votes_path, condition):
    cfg = SETS[dataset]
    codes = cfg["codes"]
    P = [f"p_{c}" for c in codes]
    d = pd.concat([pd.read_csv(r, keep_default_na=False) for r in runs])
    d = d[(d["condition"] == condition) & (d["item"] != "NULL") & d["mode"].isin(MODES)]
    for c in P:
        d[c] = d[c].astype(float)
    m = d.groupby(["item", "mode"])[P].mean()
    v = pd.read_csv(votes_path)
    if dataset == "et":
        v = v[v["mode"].isin(MODES)]
    clips = sorted(set(m.index.get_level_values(0)) & set(v["clip"]) - cfg["exclude"])
    clips = [c for c in clips if all((c, md) in m.index for md in MODES)]
    model = {md: m.xs(md, level="mode").loc[clips, P].to_numpy() for md in MODES}
    model = {md: x / x.sum(1, keepdims=True) for md, x in model.items()}
    human = {md: v[v["mode"] == md].set_index("clip").loc[clips, codes].to_numpy().astype(float) for md in MODES}
    meta = v.drop_duplicates("clip").set_index("clip").loc[clips]
    if dataset == "crema":
        groups = meta["actor"].astype(str).to_numpy()
        label = meta["emotion"].map(dict(zip(["ANG", "DIS", "FEA", "HAP", "NEU", "SAD"], range(6)))).to_numpy()
    else:
        groups = np.array(["_".join(c.split("_")[:2]) for c in clips])  # dialogues (only 4 speakers in the test split)
        av_final = v[v["mode"] == "AV"].set_index("clip").loc[clips, "final"]
        label = av_final.map({c: i for i, c in enumerate(codes)}).to_numpy()
    return clips, model, human, groups, label, cfg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=list(SETS), required=True)
    ap.add_argument("--runs", nargs="+", type=Path, required=True)
    ap.add_argument("--votes", type=Path, required=True)
    ap.add_argument("--model-name", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--boot", type=int, default=200)
    a = ap.parse_args()

    L = [f"# Cue combination: {a.model_name} vs. humans ({a.dataset})", "",
         "Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? "
         "95% intervals: cluster bootstrap over " + ("actors" if a.dataset == "crema" else "dialogues") + ".", ""]
    for condition in ["standard", "cue"]:
        try:
            clips, model, human, groups, label, cfg = load(a.dataset, a.runs, a.votes, condition)
        except (KeyError, ValueError):
            continue
        if not clips:
            continue
        K, names = len(cfg["codes"]), cfg["names"]
        B = Boot(groups, a.boot)
        n = {md: human[md].sum(1).astype(int) for md in MODES}
        hp = {md: human[md] / n[md][:, None] for md in MODES}
        # matched-sample model "votes" (one draw, fixed seed) for the noise-matched comparisons
        mc = {md: matched_counts(model[md], n[md]) for md in MODES}
        mp_ = {md: mc[md] / n[md][:, None] for md in MODES}

        L += [f"## Prompt: {condition} ({len(clips)} clips, {B.G} " + ("actors" if a.dataset == "crema" else "dialogues") + ")", ""]

        # 1. AV gain
        L += ["### 1. Audio-visual gain", "",
              "| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |",
              "|---|---|---|---|---|---|"]
        gains = {}
        for who, X in [("humans", hp), (f"model, matched to {np.median(n['AV']):.0f} votes", mp_), ("model, exact probabilities", model)]:
            ha, hv, hav = H(X["A"]), H(X["V"]), H(X["AV"])
            g = np.minimum(ha, hv) - hav
            gains[who] = g
            L.append(f"| {who} | {f(B.ci_mean(g > 0))} | {f(B.ci_mean(g))} | {ha.mean():.2f} | {hv.mean():.2f} | {hav.mean():.2f} |")
        gk = [k for k in gains if k.startswith("model, matched")][0]
        L += ["", f"Model − humans, share with a gain: {f(B.ci_mean((gains[gk] > 0).astype(float) - (gains['humans'] > 0)))}; "
              f"mean gain: {f(B.ci_mean(gains[gk] - gains['humans']))} bits.", ""]

        # 2. cue-combination fit
        fits = {"humans": (smooth(human["A"]), smooth(human["V"]), hp["AV"]),
                "model, matched sampling (same noise as humans)": (smooth(mc["A"]), smooth(mc["V"]), mp_["AV"]),
                "model, exact probabilities": (np.clip(model["A"], 1e-4, 1), np.clip(model["V"], 1e-4, 1), model["AV"])}
        L += ["### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b", "",
              "Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.", "",
              "| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |", "|---|---|---|---|---|"]
        est = {}
        for who, (pA, pV, tgt) in fits.items():
            wa, wv, _ = fit_pool(pA, pV, tgt)
            bs = np.array([fit_pool(pA, pV, tgt, B.clip_weights(r))[:2] for r in range(a.boot)])
            est[who] = (wa, wv, bs)
            ci = lambda x, v: (v, np.percentile(x, 2.5), np.percentile(x, 97.5))
            L.append(f"| {who} | {f(ci(bs[:, 0], wa))} | {f(ci(bs[:, 1], wv))} | {f(ci(bs[:, 1] / bs[:, 0], wv / wa))} | "
                     f"{f(ci(bs.sum(1), wa + wv))} |")
        h_bs, m_bs = est["humans"][2], est["model, matched sampling (same noise as humans)"][2]
        dr = m_bs[:, 1] / m_bs[:, 0] - h_bs[:, 1] / h_bs[:, 0]
        ds = m_bs.sum(1) - h_bs.sum(1)
        L += ["", f"Model (matched) − humans: face/voice weight ratio {np.mean(dr):.2f} [{np.percentile(dr, 2.5):.2f}, {np.percentile(dr, 97.5):.2f}]; "
              f"total weight {np.mean(ds):.2f} [{np.percentile(ds, 2.5):.2f}, {np.percentile(ds, 97.5):.2f}] "
              "(bootstrap draws are paired by resampled actor set).", "",
              "Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); "
              "the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.", ""]

        # 3. conflicts
        L += ["### 3. When voice and face disagree, which one wins in AV?", "",
              "| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |", "|---|---|---|---|---|"]
        for who, X in [("humans", hp), ("model, exact probabilities", model)]:
            ta, tv, tav = X["A"].argmax(1), X["V"].argmax(1), X["AV"].argmax(1)
            c = ta != tv
            L.append(f"| {who} | {c.sum()} ({c.mean():.0%}) | {np.mean(tav[c] == tv[c]):.2f} | "
                     f"{np.mean(tav[c] == ta[c]):.2f} | {np.mean((tav[c] != ta[c]) & (tav[c] != tv[c])):.2f} |")
        L.append("")

        # 4. exploratory: weights by label
        L += ["### 4. Exploratory: cue weights by " + ("acted emotion" if a.dataset == "crema" else "final AV label"), "",
              "| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |", "|---|---|---|---|"]
        for k in range(K):
            sel = label == k
            if sel.sum() < 100:
                continue
            row = [names[k], str(sel.sum())]
            for who in ["humans", "model, matched sampling (same noise as humans)"]:
                pA, pV, tgt = fits[who]
                wa, wv, _ = fit_pool(pA[sel], pV[sel], tgt[sel])
                row.append(f"{wa:.2f} / {wv:.2f}")
            L.append("| " + " | ".join(row) + " |")
        L.append("")

    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
