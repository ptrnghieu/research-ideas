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
    "ravdess": dict(codes=["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"],
                    names=["Neutral", "Calm", "Happy", "Sad", "Anger", "Fear", "Surprise", "Disgust"], exclude=set()),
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


def pool_predict(pA, pV, x):
    """Apply a fitted pooling rule (x = optimiser output: w_A, w_V, b[1:]) to single-cue distributions."""
    b = np.concatenate([[0.0], x[2:]])
    z = x[0] * np.log(pA) + x[1] * np.log(pV) + b
    z -= z.max(1, keepdims=True)
    q = np.exp(z)
    return q / q.sum(1, keepdims=True)


def jsd(p, q):
    m = (p + q) / 2
    kl = lambda a, b: np.where(a > 0, a * np.log2(np.where(a > 0, a, 1) / np.where(b > 0, b, 1)), 0).sum(-1)
    return (kl(p, m) + kl(q, m)) / 2


def crossfit(groups, folds, fit_on, apply_to):
    """5-fold cross-fitting over clusters: fit a rule on the other folds' clips, apply it to this fold's clips.
    fit_on = (pA, pV, target) used for fitting; apply_to = (pA, pV) the rule is applied to. Returns predictions."""
    pA_f, pV_f, t_f = fit_on
    pA_a, pV_a = apply_to
    pred = np.zeros_like(pA_a)
    for k in range(folds.max() + 1):
        test = folds[groups] == k
        _, _, res = fit_pool(pA_f[~test], pV_f[~test], t_f[~test])
        pred[test] = pool_predict(pA_a[test], pV_a[test], res.x)
    return pred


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
    model = {md: x.astype(np.float64) / x.astype(np.float64).sum(1, keepdims=True) for md, x in model.items()}
    human = {md: v[v["mode"] == md].set_index("clip").loc[clips, codes].to_numpy().astype(float) for md in MODES}
    meta = v.drop_duplicates("clip").set_index("clip").loc[clips]
    if dataset == "ravdess":
        groups = meta["actor"].astype(str).to_numpy()
        label = meta["emotion"].map({c: i for i, c in enumerate(codes)}).to_numpy()
    elif dataset == "crema":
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
         "95% intervals: cluster bootstrap over " + ("dialogues" if a.dataset == "et" else "actors") + ".", ""]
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

        L += [f"## Prompt: {condition} ({len(clips)} clips, {B.G} " + ("dialogues" if a.dataset == "et" else "actors") + ")", ""]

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
        L += ["### 4. Exploratory: cue weights by " + ("final AV label" if a.dataset == "et" else "acted emotion"), "",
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

        # 5. integration discrepancy (decomposed), noise-matched and cross-fitted
        L += ["### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?", "",
              "Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same "
              "judge's A and V distributions, averaged over clips. Rules are fitted on other " + ("dialogues" if a.dataset == "et" else "actors")
              + " (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), "
              "so both sides carry the same sampling noise. Lower = closer to the rule.", "",
              "- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)",
              "- **human rule on the model** = the integration discrepancy",
              "- **model's own best rule on the model** = what is left after the best possible re-weighting", "",
              "Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule "
              "(on the model); **not integrating** = own rule on the model − human rule on humans.", ""]
        gcodes, guniq = pd.factorize(groups)
        folds = np.random.default_rng(1).permutation(len(guniq)) % 5
        hA, hV = smooth(human["A"]), smooth(human["V"])
        d_hh = jsd(hp["AV"], crossfit(gcodes, folds, (hA, hV, hp["AV"]), (hA, hV)))
        d_hm, d_mm = np.zeros(len(clips)), np.zeros(len(clips))
        draws = 5
        for r in range(draws):
            cA, cV, cAV = (matched_counts(model[md], n[md]) for md in MODES)
            mA, mV, mAV = smooth(cA), smooth(cV), cAV / n["AV"][:, None]
            d_hm += jsd(mAV, crossfit(gcodes, folds, (hA, hV, hp["AV"]), (mA, mV))) / draws
            d_mm += jsd(mAV, crossfit(gcodes, folds, (mA, mV, mAV), (mA, mV))) / draws
        L += ["| Quantity | JSD (bits) |", "|---|---|",
              f"| human rule on humans (reference) | {f(B.ci_mean(d_hh), 3)} |",
              f"| human rule on the model (**integration discrepancy**) | {f(B.ci_mean(d_hm), 3)} |",
              f"| model's own best rule on the model | {f(B.ci_mean(d_mm), 3)} |",
              f"| discrepancy − human reference (total excess) | {f(B.ci_mean(d_hm - d_hh), 3)} |",
              f"| … of which **wrong weights** (human rule − own rule, on the model) | {f(B.ci_mean(d_hm - d_mm), 3)} |",
              f"| … of which **not integrating** (own rule on model − human rule on humans) | {f(B.ci_mean(d_mm - d_hh), 3)} |", ""]

        # noise-free view of the model (not comparable with humans, but shows the model's own structure)
        eA, eV = np.clip(model["A"], 1e-4, 1), np.clip(model["V"], 1e-4, 1)
        e_h = jsd(model["AV"], crossfit(gcodes, folds, (hA, hV, hp["AV"]), (eA, eV)))
        e_o = jsd(model["AV"], crossfit(gcodes, folds, (eA, eV, model["AV"]), (eA, eV)))
        L += [f"Noise-free view (model's exact probabilities): JSD to the human-rule prediction {f(B.ci_mean(e_h), 3)}; "
              f"to its own best rule {f(B.ci_mean(e_o), 3)}.", ""]

        # 6. is a missing AV gain due to the combination or to the single-cue answers?
        def gshare(A_, V_, AV_):
            return np.minimum(H(A_), H(V_)) - H(AV_) > 0
        predh = crossfit(gcodes, folds, (hA, hV, hp["AV"]), (hA, hV))
        g_h_rule = gshare(hp["A"], hp["V"], matched_counts(predh, n["AV"]) / n["AV"][:, None])
        g_m_act, g_m_rule = np.zeros(len(clips)), np.zeros(len(clips))
        for r in range(draws):
            cA, cV, cAV = (matched_counts(model[md], n[md]) for md in MODES)
            pm = crossfit(gcodes, folds, (hA, hV, hp["AV"]), (smooth(cA), smooth(cV)))
            A_, V_ = cA / n["A"][:, None], cV / n["V"][:, None]
            g_m_act += gshare(A_, V_, cAV / n["AV"][:, None]) / draws
            g_m_rule += gshare(A_, V_, matched_counts(pm, n["AV"]) / n["AV"][:, None]) / draws
        L += ["### 6. Is a missing AV gain due to the combination or to the single-cue answers?", "",
              "AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied "
              "to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, "
              "not from how they are combined.", "",
              "| | Share of clips |", "|---|---|",
              f"| humans, actual | {f(B.ci_mean(gshare(hp['A'], hp['V'], hp['AV'])))} |",
              f"| human rule applied to humans' A and V | {f(B.ci_mean(g_h_rule))} |",
              f"| model, actual | {f(B.ci_mean(g_m_act))} |",
              f"| human rule applied to the model's A and V | {f(B.ci_mean(g_m_rule))} |", ""]

    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
