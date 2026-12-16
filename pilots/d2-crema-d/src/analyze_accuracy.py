"""Accuracy as agreement with a random rater (Table 1 companion; CPU): for each clip, the share of raters who chose the
model's top answer, averaged over clips. The same yardstick for every reference: base rates (always the emotion most
often chosen in that condition across the dataset) and the human reference (each rater predicted by the plurality of
the other raters of the clip, ties split evenly).
Run:  python analyze_accuracy.py  -> ../results/analysis_accuracy.md / .csv"""
import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_extra import NAME, RES, RUNS, VOTES

MODELS = ["Qwen2.5-Omni", "MiniCPM-o 4.5", "MiniCPM-o 2.6", "Baichuan-Omni-1.5"]


def hit(counts, choice):
    top = counts.max(1, keepdims=True)
    return (counts[np.arange(len(counts)), choice] == top[:, 0]) & (top[:, 0] > 0)


def human_loo(counts):
    """Expected accuracy of predicting one held-out rater by the plurality of the others (ties split evenly)."""
    acc = np.zeros(len(counts))
    for i, c in enumerate(counts.astype(int)):
        n, tot = c.sum(), 0.0
        for k in np.nonzero(c)[0]:
            rest = c.copy(); rest[k] -= 1
            winners = np.flatnonzero(rest == rest.max())
            tot += c[k] * (k in winners) / len(winners)
        acc[i] = tot / n if n else np.nan
    return acc


rows = []
for ds in ["crema", "ravdess", "et"]:
    for m in MODELS:
        clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in RUNS[(m, ds)]], VOTES[ds], "standard")
        for md in ai.MODES:
            H = human[md]
            keep = H.sum(1) > 0
            Hk = H[keep]; n = Hk.sum(1)
            agree = lambda choice: (Hk[np.arange(len(Hk)), choice] / n).mean()
            acc = agree(model[md][keep].argmax(1))
            plural = Hk.sum(0).argmax()
            rows.append(dict(dataset=NAME[ds], model=m, mode=md, acc=acc,
                             base=agree(np.full(len(Hk), plural)),
                             human=np.nanmean(human_loo(H[keep]))))
d = pd.DataFrame(rows)
d.to_csv(RES / "analysis_accuracy.csv", index=False)
t = d.pivot_table(index="model", columns=["dataset", "mode"], values="acc")
L = ["# Accuracy = agreement with a random rater", "", t.round(3).to_string(), "",
     "Base rates and human reference:", d.groupby(["dataset", "mode"])[["base", "human"]].first().round(3).to_string()]
(RES / "analysis_accuracy.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
