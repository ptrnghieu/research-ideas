"""Review 2026-12-16, item D (CPU, existing outputs).

1. Perception/combination decomposition of the fine-tuned models on the 19 CREMA-D test actors (1,557 clips):
   zero-shot, perception-only (3 seeds), all conditions (3 seeds). Human rule cross-fitted over the test actors
   (5 folds); raw and calibrated answers; path 1 (H-R, R-M) and the Shapley average with path 2 (see
   analyze_decomposition_robust.py).
2. EmotionTalk zero-shot transfer (6 shared emotions) against CALIBRATED zero-shot: the zero-shot AV answer is
   calibrated (temperature + per-emotion bias) with cross-fitting over dialogues and, separately, leave-one-speaker-out.

Run:  python analyze_finetune_decomp.py --out ../results/finetune/analysis_finetune_decomp.md
"""

import argparse
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_decomposition_robust import components, summarise
from analyze_finetune import model_probs
from training_free import calib_apply, calib_fit, ll

HERE = Path(__file__).parent
RES, DATA = HERE.parent / "results", HERE.parent / "data"
FT = RES / "finetune"


def test_zero_shot():
    """Zero-shot rows restricted to the test clips (a temp file, so components() can load it)."""
    items = set(pd.read_csv(FT / "ft_percep_s0_crema_test.csv")["item"])
    d = pd.concat([pd.read_csv(RES / f, keep_default_na=False) for f in ["qwen25omni_full_part1.csv", "qwen25omni_full_part2.csv"]])
    f = Path(tempfile.mkdtemp()) / "zs_test.csv"
    d[d["item"].isin(items)].to_csv(f, index=False)
    return f


def decomp_rows(files, calibrated):
    import analyze_decomposition_robust as adr
    if not calibrated:  # temporarily switch off calibration inside components()
        orig = adr.calibrate_crossfit
        adr.calibrate_crossfit = lambda g, f, model, human: model
    try:
        c = components("crema", files)
    finally:
        if not calibrated:
            adr.calibrate_crossfit = orig
    return c, summarise(c)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=FT / "analysis_finetune_decomp.md")
    a = ap.parse_args()
    zs = test_zero_shot()
    runs = {"zero-shot": [str(zs)]}
    for s in range(3):
        runs[f"perception-only s{s}"] = [f"finetune/ft_percep_s{s}_crema_test.csv"]
    for s in range(3):
        runs[f"all conditions s{s}"] = [f"finetune/ft_all_s{s}_crema_test.csv"]
    L = ["# Decomposition of the fine-tuned models (CREMA-D, 19 test actors; bits per AV vote)", "",
         "Human rule cross-fitted over the test actors (5 folds). Path 1: perception H−R, combination R−M. Shapley: mean of "
         "path 1 and path 2 (model's own rule on people's cues). 95% intervals: cluster bootstrap over test actors.", ""]
    rows = []
    for cal in (False, True):
        L += [f"## {'Calibrated' if cal else 'Raw'} answers", "",
              "| Model | H | R | M | gap H−M | perception H−R | combination R−M | Shapley perception | Shapley combination |",
              "|---|---|---|---|---|---|---|---|---|"]
        for name, files in runs.items():
            c, s = decomp_rows(files, cal)
            B = ai.Boot(c["groups"], 1000)
            g = lambda x: ai.f(B.ci_mean(x))
            L.append(f"| {name} | {c['H'].mean():.2f} | {c['R'].mean():.2f} | {c['M'].mean():.2f} | {g(s['gap'])} | {g(s['p1'])} | "
                     f"{g(s['c1'])} | {g(s['shap_p'])} | {g(s['shap_c'])} |")
            rows.append(dict(calibrated=cal, model=name, H=c["H"].mean(), R=c["R"].mean(), M=c["M"].mean(), gap=s["gap"].mean(),
                             perc=s["p1"].mean(), comb=s["c1"].mean(), shap_perc=s["shap_p"].mean(), shap_comb=s["shap_c"].mean()))
            print(L[-1], flush=True)
        L.append("")

    # ---- EmotionTalk transfer vs calibrated zero-shot (6 shared emotions)
    codes = ["angry", "disgusted", "fearful", "happy", "neutral", "sad"]
    v = pd.read_csv(DATA / "emotiontalk_votes.csv", dtype={"speaker": str})
    v = v[v["mode"] == "AV"].set_index("clip")
    zsp = model_probs([FT / "zs_qwen25_et6.csv"], codes).xs("AV", level="mode")
    clips = [c for c in zsp.index if c in v.index and v.loc[c, codes].sum() > 0]
    Hc = v.loc[clips, codes].to_numpy().astype(float)
    Z = zsp.loc[clips].to_numpy()
    dial = np.array(["_".join(c.split("_")[:2]) for c in clips])
    spk = v.loc[clips, "speaker"].to_numpy()
    B = ai.Boot(dial, 1000)
    L += ["## EmotionTalk transfer (AV, 6 shared emotions) against calibrated zero-shot", "",
          "| Comparison | folds for calibration | perception-only − calibrated zero-shot (AV) |", "|---|---|---|"]
    for label, groups, nf in [("dialogues, 5 folds", dial, 5), ("leave-one-speaker-out", spk, None)]:
        codes_g, uniq = pd.factorize(groups)
        folds = (np.random.default_rng(1).permutation(len(uniq)) % nf) if nf else np.arange(len(uniq))
        cal = np.zeros_like(Z)
        for k in range(folds.max() + 1):
            te = folds[codes_g] == k
            cal[te] = calib_apply(Z[te], calib_fit(Z[~te], Hc[~te]))
        L.append(f"| calibrated zero-shot vs raw zero-shot | {label} | {ai.f(B.ci_mean(ll(Hc, cal) - ll(Hc, Z)))} (calibration gain) |")
        for s in range(3):
            fp = model_probs([FT / f"ft_percep_s{s}_et6.csv"], codes).xs("AV", level="mode").reindex(clips).to_numpy()
            L.append(f"| perception-only s{s} − calibrated zero-shot | {label} | {ai.f(B.ci_mean(ll(Hc, fp) - ll(Hc, cal)))} |")
    a.out.write_text("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(a.out.with_suffix(".csv"), index=False)
    print("\n".join(L[-10:]))


if __name__ == "__main__":
    main()
