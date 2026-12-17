"""P1c (round-4 pre-registration): does face blur push MiniCPM-o 4.5's face-only answers to Neutral? (CPU)

Share of face-only (V) answers whose top choice is Neutral, and mean probability on Neutral, for the unblurred main
run and blur sigma 2 / 4 / 8, on the same clips. 95% intervals: cluster bootstrap over actors (1000 draws).
P1c holds if the interval of (sigma 8 - no blur) for the Neutral share excludes 0.

Run: python analyze_p1c.py --prefix ../results/persp/minicpm45 \
       --base ../results/minicpmo45_crema_part1.csv ../results/minicpmo45_crema_part2.csv --out ../results/analysis_p1c.md
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_finetune import model_probs

CODES = list("ADFHNS")


def load(paths):
    """Standard prompt, face-only answers, averaged over option orders (as in every other analysis)."""
    return model_probs(paths, CODES).xs("V", level="mode")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--base", nargs="+", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    runs = {"no blur": load(a.base)}
    for s in [2, 4, 8]:
        runs[f"sigma {s}"] = load([f"{a.prefix}_blur{s}.csv"])
    clips = sorted(set.intersection(*[set(r.index) for r in runs.values()]))
    actor = np.array([c.split("_")[0] for c in clips])
    acts = np.unique(actor)
    stats = {}
    for k, r in runs.items():
        P = r.loc[clips].to_numpy()
        P = P / P.sum(1, keepdims=True)
        stats[k] = {"top": (P.argmax(1) == CODES.index("N")).astype(float), "p": P[:, CODES.index("N")]}
    rng = np.random.default_rng(0)
    groups = [np.where(actor == g)[0] for g in acts]
    draws = [np.concatenate([groups[j] for j in rng.integers(0, len(acts), len(acts))]) for _ in range(1000)]

    def ci(v):
        b = [v[i].mean() for i in draws]
        return f"{v.mean():.2f} [{np.percentile(b, 2.5):.2f}, {np.percentile(b, 97.5):.2f}]"

    L = ["# P1c: face blur and Neutral answers, MiniCPM-o 4.5, CREMA-D", "",
         f"{len(clips)} clips with all four runs; face-only (V) answers; 95% intervals: cluster bootstrap over {len(acts)} actors.", "",
         "| Face | Top answer = Neutral | Mean p(Neutral) | Δ top-Neutral share vs no blur |", "|---|---|---|---|"]
    for k, s in stats.items():
        d = "—" if k == "no blur" else ci(s["top"] - stats["no blur"]["top"])
        L.append(f"| {k} | {ci(s['top'])} | {ci(s['p'])} | {d} |")
    d8 = stats["sigma 8"]["top"] - stats["no blur"]["top"]
    lo = np.percentile([d8[i].mean() for i in draws], 2.5)
    L += ["", f"**P1c {'MET' if lo > 0 else 'NOT MET'}**: share rise at sigma 8 = {ci(d8)}."]
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
