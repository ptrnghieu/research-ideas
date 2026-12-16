"""Read-out sensitivity checks for the paper (CPU, existing result files).

1. Probability floor: fit to people (Table I) with a 1e-2 floor instead of 1e-3, and whether the ordering of models
   within each dataset and condition is unchanged.
2. Letter mass: the perception/combination decomposition (raw and calibrated) on the clips whose letter mass (averaged
   over the three conditions) is in the model's upper half, against all clips.

Run:  python analyze_sensitivity.py --out ../results/analysis_sensitivity.md
"""

import argparse
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_decomposition import decompose
from analyze_extra import NAME, RES, RUNS, VOTES

MODELS = ["Qwen2.5-Omni", "MiniCPM-o 4.5", "MiniCPM-o 2.6", "Baichuan-Omni-1.5"]


def ll_floor(counts, p, floor):
    return (counts * np.log2(np.clip(p, floor, 1))).sum(1) / counts.sum(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_sensitivity.md")
    ap.add_argument("--mass", type=float, default=0.9)
    a = ap.parse_args()
    L = ["# Read-out sensitivity", "", "## 1. Probability floor (log-likelihood of human votes, bits per vote)", "",
         "| Dataset | Model | A (1e-3 → 1e-2) | V | AV |", "|---|---|---|---|---|"]
    order_same = []
    for ds in ["crema", "ravdess", "et"]:
        scores = {}
        for m in MODELS:
            clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in RUNS[(m, ds)]], VOTES[ds], "standard")
            s = {md: (ll_floor(human[md], model[md], 1e-3).mean(), ll_floor(human[md], model[md], 1e-2).mean()) for md in ai.MODES}
            scores[m] = s
            L.append(f"| {NAME[ds]} | {m} | " + " | ".join(f"{s[md][0]:.2f} → {s[md][1]:.2f}" for md in ai.MODES) + " |")
        for md in ai.MODES:
            r3 = sorted(MODELS, key=lambda m: scores[m][md][0]); r2 = sorted(MODELS, key=lambda m: scores[m][md][1])
            order_same.append((NAME[ds], md, r3 == r2))
    L += ["", "Ordering of models unchanged: " + ", ".join(f"{d} {md}: {'yes' if ok else 'NO'}" for d, md, ok in order_same), ""]

    L += ["## 2. Decomposition on the upper half of clips by letter mass (per model)", "",
          "| Model | Dataset | mean letter mass | clips kept | perception share (all clips, raw) | (mass-filtered, raw) | (all, calibrated) | (mass-filtered, calibrated) |",
          "|---|---|---|---|---|---|---|---|"]
    tmp = Path(tempfile.mkdtemp())
    for (m, ds), files in RUNS.items():
        d = pd.concat([pd.read_csv(RES / f, keep_default_na=False) for f in files])
        d = d[d["condition"] == "standard"]
        mass = d.assign(letter_mass=d["letter_mass"].astype(float)).groupby(["item", "mode"])["letter_mass"].mean().unstack()
        mm = mass[ai.MODES].mean(1)
        keep = mm[mm >= mm.median()].index
        L_mass = f"{mm.mean():.2f} (upper half ≥ {mm.median():.2f})"
        f = tmp / f"{abs(hash((m, ds)))}.csv"
        d[d["item"].isin(keep)].to_csv(f, index=False)
        shares = []
        for paths in ([RES / x for x in files], [f]):
            for cal in (False, True):
                _, H, R, M, n = decompose(ds, [str(p) for p in paths], calibrated=cal)
                shares.append(((H - R).mean() / (H - M).mean(), n))
        all_raw, filt_raw, all_cal, filt_cal = shares[0], shares[2], shares[1], shares[3]
        L.append(f"| {m} | {NAME[ds]} | {L_mass} | {filt_raw[1]} / {all_raw[1]} | {all_raw[0]:.0%} | {filt_raw[0]:.0%} | "
                 f"{all_cal[0]:.0%} | {filt_cal[0]:.0%} |")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
