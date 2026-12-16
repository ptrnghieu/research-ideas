"""Robustness of the perception/combination decomposition (review 2026-12-16, items A and B). CPU, existing outputs.

All on calibrated model answers (temperature + per-emotion bias per condition, cross-fitted), as in the paper.
  H  = human rule (fitted on people's smoothed votes) applied to people's A, V        -> people's AV votes
  R  = human rule applied to the model's A, V
  M  = the model's AV answer
  H' = the MODEL's own rule (fitted on the model's A, V -> its AV, cross-fitted) applied to people's A, V
Path 1 (paper): perception = H - R,  combination = R - M
Path 2:         perception = H' - M, combination = H - H'
Shapley:        average of the two paths (perception + combination = H - M exactly)
Vote-matched R: the model's A and V are turned into vote counts with each clip's number of human votes (multinomial
                draws, 5 repetitions) and smoothed like people's votes before the human rule is applied, so that the
                rule sees the same kind of input as for H.
EmotionTalk: folds and intervals by dialogue (as in the paper) and, in addition, leave-one-speaker-out cross-fitting
(4 speakers; no interval is reported for that variant).

Run:  python analyze_decomposition_robust.py --out ../results/analysis_decomposition_robust.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_decomposition import calibrate_crossfit
from analyze_extra import NAME, RES, RUNS, VOTES
from training_free import ll

DRAWS = 5


def components(ds, files, by_speaker=False):
    clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in files], VOTES[ds], "standard")
    if by_speaker:
        v = pd.read_csv(VOTES[ds], dtype={"speaker": str}).drop_duplicates("clip").set_index("clip")
        groups = v.loc[clips, "speaker"].to_numpy()
    gcodes, guniq = pd.factorize(groups)
    folds = (np.arange(len(guniq)) if by_speaker else np.random.default_rng(1).permutation(len(guniq)) % 5)
    model = calibrate_crossfit(gcodes, folds, model, human)
    clip = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)
    mA, mV, mAV = clip(model["A"]), clip(model["V"]), model["AV"]
    hp = {m: human[m] / human[m].sum(1, keepdims=True) for m in ai.MODES}
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    rule_h = lambda a, v: ai.crossfit(gcodes, folds, (hA, hV, hp["AV"]), (a, v))
    H = ll(human["AV"], rule_h(hA, hV))
    R = ll(human["AV"], rule_h(mA, mV))
    M = ll(human["AV"], mAV)
    Hp = ll(human["AV"], ai.crossfit(gcodes, folds, (mA, mV, mAV), (hA, hV)))
    r = np.random.default_rng(7)
    nA, nV = human["A"].sum(1).astype(int), human["V"].sum(1).astype(int)
    Rm = np.mean([ll(human["AV"], rule_h(ai.smooth(r.multinomial(nA, mA)), ai.smooth(r.multinomial(nV, mV))))
                  for _ in range(DRAWS)], axis=0)
    return dict(groups=groups, H=H, R=R, M=M, Hp=Hp, Rm=Rm)


def summarise(c):
    H, R, M, Hp, Rm = c["H"], c["R"], c["M"], c["Hp"], c["Rm"]
    gap = H - M
    p1, p2 = H - R, Hp - M
    shap_p = 0.5 * (p1 + p2)
    out = dict(gap=gap, p1=p1, c1=R - M, p2=p2, c2=H - Hp, shap_p=shap_p, shap_c=gap - shap_p,
               pm=H - Rm, cm=Rm - M, shap_pm=0.5 * ((H - Rm) + p2))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_decomposition_robust.md")
    a = ap.parse_args()
    L = ["# Robustness of the perception/combination decomposition (calibrated answers, bits per AV vote)", "",
         "Shares = perception component / total gap H − M. Path 1 = paper (H−R, R−M); path 2 = model's own rule on people's "
         "cues (H'−M, H−H'); Shapley = mean of both paths; vote-matched = R computed from the model's answers turned into "
         "smoothed vote counts (same n as people). 95% intervals: cluster bootstrap (actors; dialogues for EmotionTalk).", "",
         "| Model | Dataset | folds | gap H−M | perception (path 1) | combination (path 1) | perception (path 2) | combination (path 2) | "
         "Shapley perception | Shapley combination | Shapley share | vote-matched perception (path 1) | vote-matched combination | "
         "vote-matched Shapley share |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    rows = []
    for (m, ds), files in RUNS.items():
        variants = [("actor" if ds != "et" else "dialogue", False)] + ([("speaker (LOSO)", True)] if ds == "et" else [])
        for label, by_sp in variants:
            c = components(ds, files, by_speaker=by_sp)
            s = summarise(c)
            B = ai.Boot(c["groups"], 1000)
            fmt = (lambda x: ai.f(B.ci_mean(x))) if not by_sp else (lambda x: f"{np.mean(x):.2f}")
            share = s["shap_p"].mean() / s["gap"].mean()
            share_m = s["shap_pm"].mean() / s["gap"].mean()
            L.append(f"| {m} | {NAME[ds]} | {label} | {fmt(s['gap'])} | {fmt(s['p1'])} | {fmt(s['c1'])} | {fmt(s['p2'])} | "
                     f"{fmt(s['c2'])} | {fmt(s['shap_p'])} | {fmt(s['shap_c'])} | {share:.0%} | {fmt(s['pm'])} | {fmt(s['cm'])} | "
                     f"{share_m:.0%} |")
            rows.append(dict(model=m, dataset=NAME[ds], folds=label, gap=s["gap"].mean(),
                             perc_p1=s["p1"].mean(), comb_p1=s["c1"].mean(), perc_p2=s["p2"].mean(), comb_p2=s["c2"].mean(),
                             shap_perc=s["shap_p"].mean(), shap_comb=s["shap_c"].mean(), shap_share=share,
                             vm_perc=s["pm"].mean(), vm_comb=s["cm"].mean(), vm_shap_share=share_m,
                             shap_perc_ci=list(B.ci_mean(s["shap_p"])[1:]) if not by_sp else None,
                             shap_comb_ci=list(B.ci_mean(s["shap_c"])[1:]) if not by_sp else None,
                             gap_ci=list(B.ci_mean(s["gap"])[1:]) if not by_sp else None,
                             H=c["H"].mean(), R=c["R"].mean(), M=c["M"].mean(), Hp=c["Hp"].mean(), Rm=c["Rm"].mean()))
            print(L[-1], flush=True)
    a.out.write_text("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(a.out.with_suffix(".csv"), index=False)


if __name__ == "__main__":
    main()
