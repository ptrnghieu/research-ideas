"""Training-free fix: recalibrate the model's single-cue answers, then combine them with the human rule.

The diagnosis says the model combines voice and face roughly like people *given its own single-cue
answers*, and that the gap to humans sits in the single-cue answers. If so, correcting the single-cue
answers (A, V) and combining them with the human rule should predict human AV votes better than the
model's own AV answer — without looking at any AV output of the model.

Predictors of the human AV votes, all fitted on training folds only and evaluated on held-out folds
(5-fold cross-fitting over actors / dialogues), or on the fixed CREMA-D actor split:
  native AV                 the model's own AV answer (zero-shot)
  calibrated AV             the model's AV answer with post-hoc calibration (temperature + per-emotion bias),
                            fitted on training clips (baseline B3 in the fine-tuning plan)
  rule(raw A, raw V)        human combination rule applied to the model's uncalibrated A and V answers
  rule(cal A, cal V)        **training-free method**: calibrate A and V first, then the human rule
  rule(human A, human V)    the human rule on human single-cue votes (reference: how far the rule goes
                            with perfect single-cue input)

Metrics on held-out clips: log-likelihood of human AV votes (bits per vote) and the JSD gap above the
human noise ceiling. Single-cue log-likelihood before and after calibration is reported too. 95% intervals: cluster bootstrap over held-out actors / dialogues.

Run:  python training_free.py --dataset crema --runs ../results/qwen25omni_full_part1.csv \
          ../results/qwen25omni_full_part2.csv --votes ../data/human_votes.csv \
          --model-name Qwen2.5-Omni-7B --out ../results/training_free_qwen_crema.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

import analyze_integration as ai
from analyze_full import split_half

rng = np.random.default_rng(0)
MODES = ["A", "V", "AV"]


def calib_fit(p, counts):
    """Temperature + per-emotion bias on log p, maximising the log-likelihood of human votes."""
    K = p.shape[1]
    lp = np.log(np.clip(p, 1e-6, 1))
    tgt = counts / counts.sum(1, keepdims=True)

    def loss(th):
        inv_t, b = np.exp(th[0]), np.concatenate([[0.0], th[1:]])
        z = inv_t * lp + b
        z -= z.max(1, keepdims=True)
        logq = z - np.log(np.exp(z).sum(1, keepdims=True))
        q = np.exp(logq)
        L = -(tgt * logq).sum(1).mean()
        g = (q - tgt) / len(tgt)
        return L, np.concatenate([[(g * lp).sum() * inv_t], g.sum(0)[1:]])

    return minimize(loss, np.zeros(K), jac=True, method="L-BFGS-B").x


def calib_apply(p, th):
    lp = np.log(np.clip(p, 1e-6, 1))
    z = np.exp(th[0]) * lp + np.concatenate([[0.0], th[1:]])
    z -= z.max(1, keepdims=True)
    q = np.exp(z)
    return q / q.sum(1, keepdims=True)


def ll(counts, p):
    return (counts * np.log2(np.clip(p, 1e-3, 1))).sum(1) / counts.sum(1)


def gain_share(hA, hV, pav, n, draws=5):
    """Share of clips where (vote-noise-matched) AV is more certain than the better human single cue."""
    out = np.zeros(len(n))
    for _ in range(draws):
        c = rng.multinomial(n, pav) / n[:, None]
        out += (np.minimum(ai.H(hA), ai.H(hV)) - ai.H(c) > 0) / draws
    return out


def evaluate(train, test, model, human, hp):
    """Fit everything on `train` clips, return per-clip predictions of human AV votes on `test` clips."""
    th = {m: calib_fit(model[m][train], human[m][train]) for m in MODES}
    cal = {m: calib_apply(model[m][test], th[m]) for m in MODES}
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    _, _, rule = ai.fit_pool(hA[train], hV[train], hp["AV"][train])
    # the rule is learnt on human single-cue *distributions*; feed model inputs on the same scale
    preds = {
        "native AV": model["AV"][test],
        "calibrated AV": cal["AV"],
        "rule(raw A, raw V)": ai.pool_predict(np.clip(model["A"][test], 1e-4, 1), np.clip(model["V"][test], 1e-4, 1), rule.x),
        "rule(cal A, cal V)  ← training-free method": ai.pool_predict(np.clip(cal["A"], 1e-4, 1), np.clip(cal["V"], 1e-4, 1), rule.x),
        "rule(human A, human V)  (reference)": ai.pool_predict(hA[test], hV[test], rule.x),
    }
    singles = {m: (model[m][test], cal[m]) for m in ["A", "V"]}
    return preds, singles


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=["crema", "et", "ravdess"], required=True)
    ap.add_argument("--runs", nargs="+", type=Path, required=True)
    ap.add_argument("--votes", type=Path, required=True)
    ap.add_argument("--model-name", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--condition", default="standard")
    a = ap.parse_args()

    clips, model, human, groups, label, cfg = ai.load(a.dataset, a.runs, a.votes, a.condition)
    n = {m: human[m].sum(1).astype(int) for m in MODES}
    hp = {m: human[m] / n[m][:, None] for m in MODES}
    unit = "dialogues" if a.dataset == "et" else "actors"
    L = [f"# Training-free method: {a.model_name}, {a.dataset}, {a.condition} prompt ({len(clips)} clips)", "",
         "Predicting **human voice + face (AV) votes** without using human AV labels of the evaluated clips. "
         "All calibrations and the human combination rule are fitted on training folds only. Higher log-likelihood "
         "is better; lower JSD gap is better (0 = as close as another group of humans).", ""]

    splits = []
    gcodes, guniq = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(guniq)) % 5
    splits.append(("5-fold cross-fitting over " + unit, [(folds[gcodes] != k, folds[gcodes] == k) for k in range(5)]))
    if a.dataset == "crema":
        sp = pd.read_csv(Path(a.votes).parent / "actor_split.csv").set_index("actor")["split"]
        s = np.array([sp[int(g)] for g in groups])
        splits.append(("fixed actor split (train 62 → test 19 actors; same split as the fine-tuning test)",
                       [(s == "train", s == "test")]))

    for title, parts in splits:
        idx = np.concatenate([np.where(te)[0] for _, te in parts])
        P, S = {}, {}
        for tr, te in parts:
            preds, singles = evaluate(tr, te, model, human, hp)
            for k, v in preds.items():
                P.setdefault(k, []).append(v)
            for m, v in singles.items():
                S.setdefault(m, []).append(v)
        P = {k: np.concatenate(v) for k, v in P.items()}
        B = ai.Boot(groups[idx], 1000)
        cAV, nAV = human["AV"][idx], n["AV"][idx]
        hA_, hV_ = hp["A"][idx], hp["V"][idx]
        L += [f"## {title} ({len(idx)} held-out clips)", "",
              "| Predictor of human AV votes | Log-likelihood (bits/vote) | JSD gap above noise ceiling |",
              "|---|---|---|"]
        base_ll = ll(cAV, P["native AV"])
        for k, p in P.items():
            sh_h, sh_m, _, _ = split_half(p, cAV.astype(int), reps=10)
            L.append(f"| {k} | {ai.f(B.ci_mean(ll(cAV, p)))} | {ai.f(B.ci_mean(sh_m - sh_h), 3)} |")
        loo = (cAV * np.log2(np.maximum(cAV - 1 + 0.5, 1e-9) / (nAV[:, None] - 1 + 0.5 * cAV.shape[1]))).sum(1) / nAV
        tot = human["AV"].sum(0)
        L.append(f"| one human rater predicted from the others | {ai.f(B.ci_mean(loo))} | — |")
        tf = [k for k in P if "training-free" in k][0]
        L += ["", f"Training-free method − native AV, log-likelihood: {ai.f(B.ci_mean(ll(cAV, P[tf]) - base_ll))}; "
              f"− calibrated AV: {ai.f(B.ci_mean(ll(cAV, P[tf]) - ll(cAV, P['calibrated AV'])))}.", "",
              "Single-cue answers, log-likelihood of the matching human votes (before → after calibration):", ""]
        for m in ["A", "V"]:
            raw = np.concatenate([x[0] for x in S[m]]); cal = np.concatenate([x[1] for x in S[m]])
            L.append(f"- {m}: {ai.f(B.ci_mean(ll(human[m][idx], raw)))} → {ai.f(B.ci_mean(ll(human[m][idx], cal)))}")
        L.append("")

    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
