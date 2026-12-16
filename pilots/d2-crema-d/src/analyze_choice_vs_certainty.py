"""Is the models' departure from the human pooling rule about WHICH emotion they choose, or about HOW CERTAIN they are?
(Exploratory, posed after the round-4 conflict results; criteria written before running: on RAVDESS, top-choice
agreement close to CREMA-D's, and a single temperature removing >= 50% of the divergence.)

For each model and dataset (raw answers, as in the combination tests):
  P  = human pooling rule (log-linear, fitted on people, 5-fold cross-fitting over actors/dialogues) applied to the
       model's own A and V answers;  M = the model's AV answer.
  top agreement  share of clips where argmax M == argmax P
  JSD(M, P)      divergence, and JSD(M, P_T) after sharpening/flattening P with one temperature T (fitted on the
                 other folds): the share of the divergence removed by T is the part due to certainty alone
  mean entropy of M and of P (bits)
Run:  python analyze_choice_vs_certainty.py -> ../results/analysis_choice_vs_certainty.md
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

import sys

import analyze_integration as ai
from analyze_decomposition import calibrate_crossfit
from analyze_extra import NAME, RES, RUNS, VOTES

MODELS = ["Qwen2.5-Omni", "MiniCPM-o 4.5", "MiniCPM-o 2.6", "Baichuan-Omni-1.5"]
tempered = lambda p, t: (lambda z: z / z.sum(1, keepdims=True))(np.exp(np.log(np.clip(p, 1e-9, 1)) / t))

CAL = "--calibrated" in sys.argv
rows = []
for ds in ["crema", "ravdess", "et"]:
    for m in MODELS:
        clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in RUNS[(m, ds)]], VOTES[ds], "standard")
        gcodes, guniq = pd.factorize(groups)
        folds = np.random.default_rng(1).permutation(len(guniq)) % 5
        if CAL:
            model = calibrate_crossfit(gcodes, folds, model, human)
        hp = {md: human[md] / human[md].sum(1, keepdims=True) for md in ai.MODES}
        cl = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)
        P = ai.crossfit(gcodes, folds, (ai.smooth(human["A"]), ai.smooth(human["V"]), hp["AV"]), (cl(model["A"]), cl(model["V"])))
        M = model["AV"]
        PT = np.zeros_like(P)
        for k in range(5):
            te = folds[gcodes] == k
            t = minimize_scalar(lambda t: ai.jsd(M[~te], tempered(P[~te], t)).mean(), bounds=(0.05, 20), method="bounded").x
            PT[te] = tempered(P[te], t)
        B = ai.Boot(groups, 1000)
        top = M.argmax(1) == P.argmax(1)
        j0, j1 = ai.jsd(M, P), ai.jsd(M, PT)
        rows.append(dict(model=m, dataset=NAME[ds], top=B.ci_mean(top), jsd=j0.mean(), jsd_T=j1.mean(),
                         removed=1 - j1.mean() / j0.mean(), H_model=ai.H(M).mean(), H_rule=ai.H(P).mean(),
                         dH=B.ci_mean(ai.H(M) - ai.H(P))))
d = pd.DataFrame(rows)
tag = "_calibrated" if CAL else ""
L = [f"# Choice vs certainty in the models' combination ({'calibrated' if CAL else 'raw'} answers; exploratory)", "",
     "| Model | Dataset | top-choice agreement with the rule on own cues | JSD | JSD after one temperature | share removed | entropy model / rule (bits) | entropy model − rule [95% CI] |",
     "|---|---|---|---|---|---|---|---|"]
for r in d.itertuples():
    L.append(f"| {r.model} | {r.dataset} | {ai.f(r.top)} | {r.jsd:.3f} | {r.jsd_T:.3f} | {r.removed:.0%} | {r.H_model:.2f} / {r.H_rule:.2f} | {ai.f(r.dH)} |")
n_under = sum(1 for r in d.itertuples() if r.dH[1] > 0)
L += ["", f"Under-integration (model AV less certain than the rule predicts from its own cues, CI > 0): {n_under}/12 cells"]
(RES / f"analysis_choice_vs_certainty{tag}.md").write_text("\n".join(L) + "\n")
d.drop(columns=["top", "dH"]).assign(top=[t[0] for t in d["top"]], dH=[t[0] for t in d["dH"]]).to_csv(
    RES / f"analysis_choice_vs_certainty{tag}.csv", index=False)
print("\n".join(L))
