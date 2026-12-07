"""Is the single-cue gap just CREMA-D's weak cues? Two checks (no GPU; existing zero-shot runs).

Reviewer objection: CREMA-D's voice-only and face-only clips carry little emotion (neutral sentences, weak acting), so
models fail there for that reason, not because of a general perception gap.

Check 1, human agreement. For each clip and version, the raters are split at random into two halves. Half 1 decides how
clear the clip is (share of half-1 votes on the top emotion: low < 0.5, medium 0.5-0.8, high >= 0.8); half 2 is
predicted. Splitting avoids selecting clips on the same votes we score (otherwise noise alone would flatter "clear"
clips). Predictors of half 2: the model, base rates, and the other human half (add-0.5 smoothed; a human reference).
10 random splits, pooled. If the gap is about weak cues, it should close on clips where people nearly agree.

Check 2, acting intensity. Sentence IEO ("It's eleven o'clock") was recorded at low, medium and high intensity for the
five non-neutral emotions. Per level: model, base rates and one human rater predicted from the others
(leave-one-rater-out); also how often the model's / the human majority's top choice is the intended emotion.

Log-likelihood of human votes in bits per vote (floor 1e-3 for model probabilities, as everywhere).
95% intervals: cluster bootstrap over actors.

Run:
  python analyze_cue_strength.py --run qwen25=../results/qwen25omni_full_part1.csv,../results/qwen25omni_full_part2.csv \
      --run minicpm=../results/minicpmo45_crema_part1.csv,../results/minicpmo45_crema_part2.csv \
      --out ../results/analysis_cue_strength.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_finetune import model_probs
from training_free import ll

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
MODES = ["A", "V", "AV"]
CODES = list("ADFHNS")
BINS = [("low (< 0.5)", 0, 0.5), ("medium (0.5-0.8)", 0.5, 0.8), ("high (>= 0.8)", 0.8, 1.01)]


def halves(counts, rng):
    """Split each clip's votes at random into two halves (sizes floor(n/2) and the rest)."""
    h1 = np.zeros_like(counts)
    for i, c in enumerate(counts):
        votes = rng.permutation(np.repeat(np.arange(len(c)), c))
        h1[i] = np.bincount(votes[: len(votes) // 2], minlength=len(c))
    return h1, counts - h1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True, help="name=path1,path2 (zero-shot CREMA-D runs)")
    ap.add_argument("--splits", type=int, default=10)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    votes = pd.read_csv(DATA / "human_votes.csv")
    votes = votes[votes["clip"] != "1064_IEO_DIS_MD"]
    info = votes.drop_duplicates("clip").set_index("clip")
    hv = votes.set_index(["clip", "mode"])[CODES]
    runs = {k: model_probs(v.split(","), CODES) for k, v in (s.split("=", 1) for s in a.run)}
    clips = sorted(info.index)
    for m in runs.values():
        clips = [c for c in clips if all((c, md) in m.index for md in MODES)]
    hum = {md: hv.xs(md, level="mode").loc[clips].to_numpy().astype(int) for md in MODES}
    base = {md: hum[md].sum(0) / hum[md].sum() for md in MODES}
    actor = info.loc[clips, "actor"].astype(str).to_numpy()
    intended = np.array([CODES.index(e[0]) for e in info.loc[clips, "emotion"]])
    P = {k: {md: m.xs(md, level="mode").loc[clips].to_numpy() for md in MODES} for k, m in runs.items()}

    L = ["# Is the single-cue gap just weak cues? (CREMA-D, zero-shot, standard prompt)", "",
         f"{len(clips)} clips, {len(set(actor))} actors. Log-likelihood of human votes, bits per vote (higher is better); "
         "95% intervals: cluster bootstrap over actors.", "",
         "## Check 1: clips grouped by how much people agree", "",
         "Agreement is measured on a random half of the raters; the other half is predicted (10 random splits, pooled). "
         "'Other human half' = the agreement half's votes (+0.5 smoothing) used as a prediction: a human reference. "
         "Gap = model − other human half.", ""]
    rng = np.random.default_rng(0)
    for md in MODES:
        rows = []
        for _ in range(a.splits):
            h1, h2 = halves(hum[md], rng)
            agree = h1.max(1) / np.maximum(h1.sum(1), 1)
            rows.append(pd.DataFrame({"actor": actor, "agree": agree, "base": ll(h2, np.tile(base[md], (len(clips), 1))),
                                      "human": ll(h2, ai.smooth(h1)),
                                      **{k: ll(h2, P[k][md]) for k in P}}))
        d = pd.concat(rows, ignore_index=True)
        L += [f"### {md}", "", "| Agreement in half 1 | share of clips | base rates | other human half | "
              + " | ".join(f"{k} | {k} − human half" for k in P) + " |",
              "|---|---|---|---|" + "---|---|" * len(P)]
        for lab, lo, hi in BINS:
            s = d[(d["agree"] >= lo) & (d["agree"] < hi)]
            B = ai.Boot(s["actor"].to_numpy(), 1000)
            cells = [ai.f(B.ci_mean(s[c])) for c in ["base", "human"]]
            for k in P:
                cells += [ai.f(B.ci_mean(s[k])), ai.f(B.ci_mean(s[k] - s["human"]))]
            L.append(f"| {lab} | {len(s) / len(d):.0%} | " + " | ".join(cells) + " |")
        L.append("")

    # check 2: acting intensity (IEO, five non-neutral emotions)
    lev = info.loc[clips, "level"].to_numpy()
    L += ["## Check 2: acting intensity (sentence IEO, 5 non-neutral emotions)", "",
          "Human reference = one rater predicted from the other raters of the same clip (leave-one-rater-out). "
          "'Top = intended' = the model's top choice / the human majority equals the emotion the actor was asked to show "
          "(ties in the human majority count as half).", ""]
    for md in MODES:
        c = hum[md]
        n = c.sum(1)
        loo = (c * np.log2(np.maximum(c - 1 + 0.5, 1e-9) / (n[:, None] - 1 + 3))).sum(1) / n
        maj = c == c.max(1, keepdims=True)
        h_top = maj[np.arange(len(clips)), intended] / maj.sum(1)
        L += [f"### {md}", "", "| Intensity | clips | base rates | one human from the others | humans: top = intended | "
              + " | ".join(f"{k} | {k} − human | {k}: top = intended" for k in P) + " |",
              "|---|---|---|---|---|" + "---|---|---|" * len(P)]
        for level in ["LO", "MD", "HI"]:
            idx = np.where(lev == level)[0]
            B = ai.Boot(actor[idx], 1000)
            cells = [str(len(idx)), ai.f(B.ci_mean(ll(c[idx], np.tile(base[md], (len(idx), 1))))),
                     ai.f(B.ci_mean(loo[idx])), ai.f(B.ci_mean(h_top[idx]))]
            for k in P:
                lm = ll(c[idx], P[k][md][idx])
                cells += [ai.f(B.ci_mean(lm)), ai.f(B.ci_mean(lm - loo[idx])),
                          ai.f(B.ci_mean(P[k][md][idx].argmax(1) == intended[idx]))]
            L.append(f"| {level} | " + " | ".join(cells) + " |")
        L.append("")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
