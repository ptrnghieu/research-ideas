"""Review round 4 (PDF-only panel on v16.3, 2026-12-18): CPU checks on existing outputs, CREMA-D and RAVDESS.

A. Split of every fine-tuned row of Table 3 (calibrated answers, 19 CREMA-D test actors): cue-first, rule-first and
   Shapley, so that all rows are reported in one order.
B. Conflicting cues: simple baselines that ignore any pooling rule, applied to the model's own A (voice clip) and V
   (face clip) answers: follow the voice, follow the face, follow the more confident cue (lower entropy). Face-win
   share and per-pair agreement with the model's AV top emotion (raw answers, as in the paper).
C. Symmetric calibration budget: R recalibrated after pooling (temperature + per-emotion bias fitted on people's AV
   votes, cross-fitted), so that R and M receive the same post-hoc correction. Shares, cue-first and Shapley.
D. Table 1 after calibration: calibrated single-cue and AV scores of each model against the base rates (cross-fitted).

Run:  python analyze_review4.py --out ../results/analysis_review4.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_decomposition_robust as adr
import analyze_integration as ai
from analyze_extra import NAME, RES, VOTES
from analyze_finetune import model_probs
from analyze_finetune_decomp import decomp_rows, test_zero_shot
from analyze_review3 import ACTED, CONF, KEY, ai_codes, clip4, setup
from training_free import calib_apply, calib_fit, ll

DATA = RES.parent / "data"


def entropy(p):
    return -(p * np.log2(np.clip(p, 1e-12, 1))).sum(1)


# ---------------------------------------------------------------- B
def conflict_baselines(ds, name, files):
    c = CONF[ds]
    clips, model, human, groups, gcodes, folds = setup(ds, files, calibrated=False)
    mA, mV = clip4(model["A"]), clip4(model["V"])
    idx = {cl: i for i, cl in enumerate(clips)}
    run = model_probs([RES / "persp" / c["persp"].format(m=KEY[name])], ai_codes(ds)).xs("AV", level="mode")
    pr = pd.read_csv(DATA / c["pairs"])
    pr = pr[(pr["kind"] == "conflict") & pr["pair"].isin(run.index) & pr["voice_clip"].isin(idx) & pr["face_clip"].isin(idx)]
    vi, fi = pr["voice_clip"].map(idx).to_numpy(), pr["face_clip"].map(idx).to_numpy()
    tm = run.loc[pr["pair"]].to_numpy().argmax(1)
    fe = pr["face_emotion"].map({e: i for i, e in enumerate(c["emo"])}).to_numpy()
    B = ai.Boot(pr["actor"].astype(str).to_numpy(), 1000)
    tA, tV = mA[vi].argmax(1), mV[fi].argmax(1)
    conf = np.where(entropy(mA[vi]) <= entropy(mV[fi]), tA, tV)
    out = [("model's AV answer", tm)] + [("follow the voice", tA), ("follow the face", tV), ("follow the more confident cue", conf)]
    rows = []
    for rn, t in out:
        rows.append(dict(rule=rn, face=B.ci_mean(t == fe), agree=None if rn.startswith("model") else B.ci_mean(t == tm)))
    return rows


# ---------------------------------------------------------------- C
def symmetric(ds, files):
    clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in files], VOTES[ds], "standard")
    gcodes, guniq = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(guniq)) % 5
    model = adr.calibrate_crossfit(gcodes, folds, model, human)
    mA, mV, mAV = clip4(model["A"]), clip4(model["V"]), model["AV"]
    hp = {m: human[m] / human[m].sum(1, keepdims=True) for m in ai.MODES}
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    rule_h = lambda a, v: ai.crossfit(gcodes, folds, (hA, hV, hp["AV"]), (a, v))
    pooled = rule_h(mA, mV)
    recal = np.zeros_like(pooled)  # same post-hoc AV calibration as M receives
    for k in range(folds.max() + 1):
        te = folds[gcodes] == k
        recal[te] = calib_apply(pooled[te], calib_fit(pooled[~te], human["AV"][~te]))
    H = ll(human["AV"], rule_h(hA, hV))
    R, Rc, M = ll(human["AV"], pooled), ll(human["AV"], recal), ll(human["AV"], mAV)
    Hp = ll(human["AV"], ai.crossfit(gcodes, folds, (mA, mV, mAV), (hA, hV)))
    gap = H - M
    sh = lambda r: 0.5 * ((H - r) + (Hp - M))
    B = ai.Boot(groups, 1000)
    return dict(gap=B.ci_mean(gap), R=R.mean(), Rc=Rc.mean(),
                share=sh(R).mean() / gap.mean(), share_c=sh(Rc).mean() / gap.mean(),
                cf=(H - R).mean() / gap.mean(), cf_c=(H - Rc).mean() / gap.mean(),
                comb_c=B.ci_mean(Rc - M))


# ---------------------------------------------------------------- D
def calibrated_table(ds, files):
    clips, model, human, groups, gcodes, folds = setup(ds, files, calibrated=True)
    out = {}
    for m in ai.MODES:
        base = np.zeros_like(model[m])
        for k in range(folds.max() + 1):
            te = folds[gcodes] == k
            base[te] = human[m][~te].sum(0) / human[m][~te].sum()
        out[m] = (ll(human[m], model[m]).mean(), ll(human[m], base).mean())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_review4.md")
    a = ap.parse_args()
    L = ["# Review round 4 checks (CREMA-D, RAVDESS; bits per AV vote)", ""]

    # A
    L += ["## A. Split of every fine-tuned row (calibrated; 19 CREMA-D test actors)", "",
          "| Model | gap H−M | cue-first: single-cue / combination | rule-first: single-cue / combination | Shapley: single-cue / combination |",
          "|---|---|---|---|---|"]
    rows = {"zero-shot": [[str(test_zero_shot())]], "shuffled targets (s0)": [["finetune/ft_shuf_s0_crema_test.csv"]],
            "majority labels (s0)": [["finetune/ft_hard_s0_crema_test.csv"]],
            "single-cue votes (3 seeds)": [[f"finetune/ft_percep_s{s}_crema_test.csv"] for s in range(3)],
            "AV only (s0)": [["finetune/ft_av_s0_crema_test.csv"]],
            "A, V and AV (3 seeds)": [[f"finetune/ft_all_s{s}_crema_test.csv"] for s in range(3)]}
    for nm, runs in rows.items():
        acc = {k: [] for k in ["gap", "p1", "c1", "p2", "c2", "shap_p", "shap_c"]}
        for files in runs:
            _, s = decomp_rows(files, True)
            for k in acc:
                acc[k].append(s[k].mean())
        m = {k: np.mean(v) for k, v in acc.items()}
        L.append(f"| {nm} | {m['gap']:.2f} | {m['p1']:.2f} / {m['c1']:.2f} | {m['p2']:.2f} / {m['c2']:.2f} | "
                 f"{m['shap_p']:.2f} / {m['shap_c']:.2f} |")
        print(L[-1], flush=True)
    L.append("")

    # B
    L += ["## B. Conflicting cues: rule-free baselines on the model's own A and V (raw answers)", "",
          "| Model | Dataset | rule | face wins | same top emotion as the model |", "|---|---|---|---|---|"]
    for (m, ds), files in ACTED.items():
        for r in conflict_baselines(ds, m, files):
            L.append(f"| {m} | {NAME[ds]} | {r['rule']} | {ai.f(r['face'])} | {'—' if r['agree'] is None else ai.f(r['agree'])} |")
        print("\n".join(L[-4:]), flush=True)
    L.append("")

    # C
    L += ["## C. R recalibrated after pooling (same AV calibration budget as M)", "",
          "| Model | Dataset | gap H−M | R / R recalibrated | combination R′−M | cue-first share: R / R′ | Shapley share: R / R′ |",
          "|---|---|---|---|---|---|---|"]
    for (m, ds), files in ACTED.items():
        r = symmetric(ds, files)
        L.append(f"| {m} | {NAME[ds]} | {ai.f(r['gap'])} | {r['R']:.2f} / {r['Rc']:.2f} | {ai.f(r['comb_c'])} | "
                 f"{r['cf']:.0%} / {r['cf_c']:.0%} | {r['share']:.0%} / {r['share_c']:.0%} |")
        print(L[-1], flush=True)
    L.append("")

    # D
    L += ["## D. Table 1 after calibration (cross-fitted): model / base rates", "",
          "| Model | Dataset | A | V | AV |", "|---|---|---|---|---|"]
    for (m, ds), files in ACTED.items():
        t = calibrated_table(ds, files)
        L.append(f"| {m} | {NAME[ds]} | " + " | ".join(f"{t[x][0]:.2f} / {t[x][1]:.2f}" for x in ai.MODES) + " |")
        print(L[-1], flush=True)
    a.out.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
