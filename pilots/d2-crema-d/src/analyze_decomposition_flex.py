"""Does the perception/combination split depend on the log-linear pooling rule? (claim map C2; CPU, existing outputs)

The split of the paper (calibrated answers, Shapley average of both orders) is repeated with three combiner families,
each fitted with five-fold cross-fitting (as in the paper) and used both as the human rule (fitted on people) and as
the model's own rule (fitted on the model, for the reverse order):
  loglinear   log p_AV = w_A log p_A + w_V log p_V + b                       (paper)
  peremotion  log p_AV,k = a_k log p_A,k + v_k log p_V,k + b_k                (emotion-specific weights)
  mlp         p_AV = softmax(W2 tanh(W1 [log p_A, log p_V] + c1) + c2)       (non-linear, 16 hidden units, L2 1e-3)
The question is whether the perception share stays high when the human combiner is more flexible, and how well each
combiner describes people (score of H).

Run:  python analyze_decomposition_flex.py --out ../results/analysis_decomposition_flex.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

import analyze_integration as ai
from analyze_decomposition import calibrate_crossfit
from analyze_extra import NAME, RES, RUNS, VOTES
from training_free import ll

HID, L2 = 16, 1e-3


def _softmax_logq(z):
    z = z - z.max(1, keepdims=True)
    return z - np.log(np.exp(z).sum(1, keepdims=True))


def fit_peremotion(pA, pV, t):
    K = pA.shape[1]
    lA, lV = np.log(pA), np.log(pV)

    def loss(th):
        a, v, b = th[:K], th[K:2 * K], np.concatenate([[0.0], th[2 * K:]])
        logq = _softmax_logq(a * lA + v * lV + b)
        g = (np.exp(logq) - t) / len(t)
        return -(t * logq).sum() / len(t), np.concatenate([(g * lA).sum(0), (g * lV).sum(0), g.sum(0)[1:]])

    x0 = np.concatenate([np.ones(2 * K), np.zeros(K - 1)])
    return minimize(loss, x0, jac=True, method="L-BFGS-B").x


def pred_peremotion(pA, pV, th):
    K = pA.shape[1]
    a, v, b = th[:K], th[K:2 * K], np.concatenate([[0.0], th[2 * K:]])
    return np.exp(_softmax_logq(a * np.log(pA) + v * np.log(pV) + b))


def _mlp_unpack(th, D, K):
    i = 0
    W1 = th[i:i + D * HID].reshape(D, HID); i += D * HID
    c1 = th[i:i + HID]; i += HID
    W2 = th[i:i + HID * K].reshape(HID, K); i += HID * K
    c2 = th[i:i + K]
    return W1, c1, W2, c2


def fit_mlp(pA, pV, t, seed=0):
    X = np.concatenate([np.log(pA), np.log(pV)], 1)
    N, D = X.shape
    K = t.shape[1]
    r = np.random.default_rng(seed)
    th0 = np.concatenate([r.normal(0, 0.3, D * HID), np.zeros(HID), r.normal(0, 0.3, HID * K), np.zeros(K)])

    def loss(th):
        W1, c1, W2, c2 = _mlp_unpack(th, D, K)
        Hh = np.tanh(X @ W1 + c1)
        logq = _softmax_logq(Hh @ W2 + c2)
        L = -(t * logq).sum() / N + L2 * ((W1 ** 2).sum() + (W2 ** 2).sum())
        g = (np.exp(logq) - t) / N
        gW2 = Hh.T @ g + 2 * L2 * W2
        gc2 = g.sum(0)
        gH = (g @ W2.T) * (1 - Hh ** 2)
        gW1 = X.T @ gH + 2 * L2 * W1
        gc1 = gH.sum(0)
        return L, np.concatenate([gW1.ravel(), gc1, gW2.ravel(), gc2])

    return minimize(loss, th0, jac=True, method="L-BFGS-B", options={"maxiter": 500}).x


def pred_mlp(pA, pV, th):
    X = np.concatenate([np.log(pA), np.log(pV)], 1)
    K = pA.shape[1]
    W1, c1, W2, c2 = _mlp_unpack(th, X.shape[1], K)
    return np.exp(_softmax_logq(np.tanh(X @ W1 + c1) @ W2 + c2))


FAMILIES = {
    "loglinear": (lambda a, v, t: ai.fit_pool(a, v, t)[2].x, lambda a, v, th: ai.pool_predict(a, v, th)),
    "peremotion": (fit_peremotion, pred_peremotion),
    "mlp": (fit_mlp, pred_mlp),
}


def crossfit(fam, gcodes, folds, fit_on, apply_to):
    fit, pred = FAMILIES[fam]
    out = np.zeros_like(apply_to[0])
    for k in range(folds.max() + 1):
        te = folds[gcodes] == k
        th = fit(fit_on[0][~te], fit_on[1][~te], fit_on[2][~te])
        out[te] = pred(apply_to[0][te], apply_to[1][te], th)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_decomposition_flex.md")
    a = ap.parse_args()
    L = ["# Perception/combination split under three combiner families (calibrated answers, Shapley; bits per AV vote)", "",
         "H score = how well the human combiner predicts people's AV votes from their A and V votes (higher = better "
         "description of people; human reference in Table 1). Share = Shapley perception gap / total gap.", "",
         "| Model | Dataset | combiner | H | total gap | perception gap | combination gap | perception share |",
         "|---|---|---|---|---|---|---|---|"]
    rows = []
    for (m, ds), files in RUNS.items():
        clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in files], VOTES[ds], "standard")
        gcodes, guniq = pd.factorize(groups)
        folds = np.random.default_rng(1).permutation(len(guniq)) % 5
        model = calibrate_crossfit(gcodes, folds, model, human)
        clip = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)
        mA, mV, mAV = clip(model["A"]), clip(model["V"]), model["AV"]
        hp = {md: human[md] / human[md].sum(1, keepdims=True) for md in ai.MODES}
        hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
        M = ll(human["AV"], mAV)
        B = ai.Boot(groups, 1000)
        for fam in FAMILIES:
            H = ll(human["AV"], crossfit(fam, gcodes, folds, (hA, hV, hp["AV"]), (hA, hV)))
            R = ll(human["AV"], crossfit(fam, gcodes, folds, (hA, hV, hp["AV"]), (mA, mV)))
            Hp = ll(human["AV"], crossfit(fam, gcodes, folds, (mA, mV, mAV), (hA, hV)))
            perc = 0.5 * ((H - R) + (Hp - M))
            gap = H - M
            share = perc.mean() / gap.mean()
            L.append(f"| {m} | {NAME[ds]} | {fam} | {H.mean():.2f} | {ai.f(B.ci_mean(gap))} | {ai.f(B.ci_mean(perc))} | "
                     f"{ai.f(B.ci_mean(gap - perc))} | {share:.0%} |")
            rows.append(dict(model=m, dataset=NAME[ds], combiner=fam, H=H.mean(), gap=gap.mean(), perception=perc.mean(),
                             combination=(gap - perc).mean(), share=share))
            print(L[-1], flush=True)
    a.out.write_text("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(a.out.with_suffix(".csv"), index=False)


if __name__ == "__main__":
    main()
