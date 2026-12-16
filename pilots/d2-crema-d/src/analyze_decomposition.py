"""Split the model-human gap on AV judgements into perception and combination, in ONE unit (CPU).

Unit: log-likelihood of people's AV votes (bits per vote, higher is better). Three predictors of people's AV votes:
  H = human rule applied to people's own A and V votes          (human perception + human combination)
  R = human rule applied to the model's own A and V answers      (model perception + human combination)
  M = the model's actual AV answer                               (model perception + model combination)
The human rule (log-linear pooling) is fitted on people's votes with 5-fold cross-fitting over actors / dialogues, so H
is a held-out human reference. Then
  total gap        H − M
  perception part  H − R    what is lost by replacing people's single-cue judgements with the model's
  combination part R − M    what is lost by the model's own combination instead of the human rule (can be negative:
                            the model's combination may do better than the human rule applied to its own cues)
95% intervals: cluster bootstrap over actors / dialogues.

Run:
  python analyze_decomposition.py --run "Qwen2.5-Omni|crema|../results/qwen25omni_full_part1.csv,../results/qwen25omni_full_part2.csv" ... \
      --out ../results/analysis_decomposition.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from training_free import calib_apply, calib_fit, ll

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
VOTES = {"crema": DATA / "human_votes.csv", "et": DATA / "emotiontalk_votes.csv", "ravdess": DATA / "ravdess_votes.csv"}
NAME = {"crema": "CREMA-D", "et": "EmotionTalk", "ravdess": "RAVDESS"}


def calibrate_crossfit(gcodes, folds, model, human):
    """Temperature + per-emotion bias for each condition, fitted on the other folds' clips (training_free.calib_fit)."""
    out = {m: np.zeros_like(model[m]) for m in ai.MODES}
    for k in range(folds.max() + 1):
        test = folds[gcodes] == k
        for m in ai.MODES:
            th = calib_fit(model[m][~test], human[m][~test])
            out[m][test] = calib_apply(model[m][test], th)
    return out


def decompose(dataset, paths, calibrated=False, floor=None):
    clips, model, human, groups, _, _ = ai.load(dataset, [Path(p) for p in paths], VOTES[dataset], "standard")
    hp = {m: human[m] / human[m].sum(1, keepdims=True) for m in ai.MODES}
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    gcodes, guniq = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(guniq)) % 5
    clip = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)
    if calibrated:
        model = calibrate_crossfit(gcodes, folds, model, human)
    H = ll(human["AV"], ai.crossfit(gcodes, folds, (hA, hV, hp["AV"]), (hA, hV)))
    R = ll(human["AV"], ai.crossfit(gcodes, folds, (hA, hV, hp["AV"]), (clip(model["A"]), clip(model["V"]))))
    M = ll(human["AV"], model["AV"])
    return ai.Boot(groups, 1000), H, R, M, len(clips)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True, help='"model name|dataset|path1,path2"')
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--calibrated", action="store_true",
                    help="calibrate the model's A, V and AV answers (temperature + per-emotion bias, cross-fitted) first")
    a = ap.parse_args()
    L = ["# Perception vs combination, in one unit: log-likelihood of people's AV votes (bits per vote)"
         + (" — calibrated model answers" if a.calibrated else ""), "",
         "H = human rule on people's A and V votes; R = human rule on the model's A and V answers; M = the model's AV answer. "
         "Perception part = H − R; combination part = R − M (negative = the model's own combination beats the human rule "
         "applied to its cues). Human rule cross-fitted (5 folds). 95% intervals: cluster bootstrap.", "",
         "| Model | Dataset | clips | H | R | M | total gap H − M | perception H − R | combination R − M | perception share |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    rows = []
    for spec in a.run:
        name, ds, paths = spec.split("|")
        B, H, R, M, n = decompose(ds, paths.split(","), calibrated=a.calibrated)
        share = (H - R).mean() / (H - M).mean()
        L.append(f"| {name} | {NAME[ds]} | {n} | {ai.f(B.ci_mean(H))} | {ai.f(B.ci_mean(R))} | {ai.f(B.ci_mean(M))} | "
                 f"{ai.f(B.ci_mean(H - M))} | {ai.f(B.ci_mean(H - R))} | {ai.f(B.ci_mean(R - M))} | {share:.0%} |")
        rows.append(dict(model=name, dataset=NAME[ds], total=(H - M).mean(), perception=(H - R).mean(), combination=(R - M).mean(),
                         perc_ci=B.ci_mean(H - R)[1:], comb_ci=B.ci_mean(R - M)[1:]))
    a.out.write_text("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(a.out.with_suffix(".csv"), index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
