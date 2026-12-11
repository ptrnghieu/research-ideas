"""Does the model-human gap depend on who is expressing? (CREMA-D actor race / ethnicity / sex / age; CPU)

Same clips, same protocol, same pool of (US crowd-sourced) raters; only the expresser differs. Per expresser group and
version (A, V, AV): how often people's votes and the model's top answer match the intended emotion, the model's
log-likelihood of the human votes, and its gap to one human predicted from the others (leave-one-rater-out).
Group differences vs the largest group: two-sample cluster bootstrap over actors.
Caveat: race/ethnicity of US actors is not culture; this is a within-culture, same-protocol pilot.

Run:
  python analyze_expresser.py --run "Qwen2.5-Omni|../results/qwen25omni_full_part1.csv,../results/qwen25omni_full_part2.csv" \
      --run "MiniCPM-o 4.5|../results/minicpmo45_crema_part1.csv,../results/minicpmo45_crema_part2.csv" \
      --out ../results/analysis_expresser.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_finetune import model_probs
from training_free import ll

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
MODES = ["A", "V", "AV"]
CODES = list("ADFHNS")
rng = np.random.default_rng(0)


def boot_mean(x, g, reps=2000):
    codes, uniq = pd.factorize(g)
    s = np.bincount(codes, weights=x, minlength=len(uniq)); c = np.bincount(codes, minlength=len(uniq))
    W = rng.multinomial(len(uniq), np.full(len(uniq), 1 / len(uniq)), size=reps)
    return (W @ s) / (W @ c)


def f(est, b):
    return f"{est:.2f} [{np.percentile(b, 2.5):.2f}, {np.percentile(b, 97.5):.2f}]"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True, help='"name|path1,path2"')
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    votes = pd.read_csv(DATA / "human_votes.csv")
    votes = votes[votes["clip"] != "1064_IEO_DIS_MD"]
    demo = pd.read_csv(DATA / "VideoDemographics.csv").set_index("ActorID")
    demo["Age group"] = pd.cut(demo["Age"], [0, 30, 45, 100], labels=["20-30", "31-45", "46-74"]).astype(str)
    runs = {n: model_probs(p.split(","), CODES) for n, p in (r.split("|", 1) for r in a.run)}
    clips = sorted(votes["clip"].unique())
    for m in runs.values():
        clips = [c for c in clips if all((c, md) in m.index for md in MODES)]
    meta = votes.drop_duplicates("clip").set_index("clip").loc[clips]
    actor = meta["actor"].to_numpy()
    intended = meta["emotion"].map({e: i for i, e in enumerate(["ANG", "DIS", "FEA", "HAP", "NEU", "SAD"])}).to_numpy()
    hv = votes.set_index(["clip", "mode"])[CODES]

    L = [f"# Model-human gap by expresser group (CREMA-D, {len(clips)} clips, {len(set(actor))} actors)", "",
         "Same protocol and rater pool for every expresser; groups from VideoDemographics.csv. Bits per vote; "
         "95% intervals: cluster bootstrap over actors (within group; differences: two-sample).", "",
         "Columns: **human hit** = share of human votes on the intended emotion; **model hit** = model's top answer is the "
         "intended emotion; **gap** = model log-likelihood of the votes − one human predicted from the others "
         "(more negative = further from people); **Δ gap** = gap minus the reference group's gap.", ""]
    for col in ["Race", "Ethnicity", "Sex", "Age group"]:
        grp = demo.loc[actor, col].to_numpy()
        levels = [g for g in pd.Series(grp).value_counts().index if g != "Unknown"]
        ref = levels[0]
        L += [f"## {col} (reference: {ref})", ""]
        for md in MODES:
            H = hv.xs(md, level="mode").loc[clips].to_numpy().astype(float)
            n = H.sum(1)
            loo = (H * np.log2(np.maximum(H - 1 + 0.5, 1e-9) / (n[:, None] - 1 + 3))).sum(1) / n
            hhit = H[np.arange(len(clips)), intended] / n
            L += [f"### {md}", "", "| Group | actors | human hit | " + " | ".join(f"{k}: model hit | {k}: gap | {k}: Δ gap" for k in runs) + " |",
                  "|---|---|---|" + "---|---|---|" * len(runs)]
            gaps = {k: ll(H, runs[k].xs(md, level="mode").loc[clips].to_numpy()) - loo for k in runs}
            hits = {k: (runs[k].xs(md, level="mode").loc[clips].to_numpy().argmax(1) == intended).astype(float) for k in runs}
            sel_ref = grp == ref
            for g in levels:
                sel = grp == g
                row = [g, str(len(set(actor[sel]))), f(hhit[sel].mean(), boot_mean(hhit[sel], actor[sel]))]
                for k in runs:
                    bg = boot_mean(gaps[k][sel], actor[sel])
                    row += [f(hits[k][sel].mean(), boot_mean(hits[k][sel], actor[sel])), f(gaps[k][sel].mean(), bg)]
                    if g == ref:
                        row.append("—")
                    else:
                        d = bg - boot_mean(gaps[k][sel_ref], actor[sel_ref])
                        row.append(f(gaps[k][sel].mean() - gaps[k][sel_ref].mean(), d))
                L.append("| " + " | ".join(row) + " |")
            L.append("")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
