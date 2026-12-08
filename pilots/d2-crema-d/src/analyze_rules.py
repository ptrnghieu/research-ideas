"""Do the cue-combination conclusions depend on the combination rule? (robustness check E)

The main analysis uses one rule, log-linear pooling (log p_AV = w_A log p_A + w_V log p_V + b). Here the two key
tests are repeated with other rules:
  log-linear (fitted)     the main rule
  product (ideal)         p_AV ∝ p_A · p_V (independent cues, flat prior; nothing fitted)
  averaging (fitted)      p_AV = α p_A + (1 − α) p_V
  more confident cue      p_AV = whichever of p_A, p_V has lower entropy (nothing fitted)
  voice only / face only  p_AV = p_A / p_AV = p_V (baselines)

Test 1, integration discrepancy (as in analyze_integration.py §5): JSD(AV, rule applied to the same judge's A and V),
rule parameters fitted on humans (5-fold cross-fitting over actors / dialogues), model with vote-matched samples
(5 draws). Excess = model − humans. If the excess is near 0 under every reasonable rule, "the model combines like people
given its own cues" doesn't hinge on the rule.
Test 2, AV-gain share if each rule is applied to the model's own A and V (as in §6), vs the model's actual share and
humans. If the gain stays low under every rule, the missing gain comes from the single-cue answers.

Run:
  python analyze_rules.py --run "Qwen2.5-Omni|crema|../results/qwen25omni_full_part1.csv,../results/qwen25omni_full_part2.csv" \
      --run "MiniCPM-o 4.5|crema|../results/minicpmo45_crema_part1.csv,../results/minicpmo45_crema_part2.csv" \
      --run "Qwen2.5-Omni|et|../results/qwen25omni_et_test.csv" --run "MiniCPM-o 4.5|et|../results/minicpmo45_et_test.csv" \
      --out ../results/analysis_rules.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
VOTES = {"crema": DATA / "human_votes.csv", "et": DATA / "emotiontalk_votes.csv", "ravdess": DATA / "ravdess_votes.csv"}
rng = np.random.default_rng(0)


def norm(p):
    return p / p.sum(1, keepdims=True)


def ce(target, pred):
    return -(target * np.log(np.clip(pred, 1e-9, 1))).sum(1).mean()


# each rule: fit(pA, pV, target) -> params; predict(pA, pV, params) -> p_AV
RULES = {
    "log-linear (fitted; main)": (lambda A, V, T: ai.fit_pool(A, V, T)[2].x, lambda A, V, x: ai.pool_predict(A, V, x)),
    "product (ideal observer)": (lambda A, V, T: None, lambda A, V, x: norm(A * V)),
    "averaging (fitted)": (
        lambda A, V, T: min(np.linspace(0, 1, 101), key=lambda al: ce(T, al * A + (1 - al) * V)),
        lambda A, V, al: al * A + (1 - al) * V),
    "more confident cue": (lambda A, V, T: None,
                           lambda A, V, x: np.where((ai.H(A) <= ai.H(V))[:, None], A, V)),
    "voice only": (lambda A, V, T: None, lambda A, V, x: A),
    "face only": (lambda A, V, T: None, lambda A, V, x: V),
}


def crossfit(rule, groups, folds, fit_on, apply_to):
    fit, pred = RULES[rule]
    out = np.zeros_like(apply_to[0])
    for k in range(folds.max() + 1):
        te = folds[groups] == k
        x = fit(fit_on[0][~te], fit_on[1][~te], fit_on[2][~te])
        out[te] = pred(apply_to[0][te], apply_to[1][te], x)
    return out


def gshare(A, V, AV):
    return np.minimum(ai.H(A), ai.H(V)) - ai.H(AV) > 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True, help='"model name|dataset|path1,path2"')
    ap.add_argument("--draws", type=int, default=5)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    L = ["# Does the combination analysis depend on the rule? (standard prompt)", "",
         "JSD in bits; rule parameters fitted on human votes with 5-fold cross-fitting over actors (CREMA-D) or dialogues "
         "(EmotionTalk); model side uses vote-matched samples (5 draws). 95% intervals: cluster bootstrap.", ""]
    summary = []
    for spec in a.run:
        name, ds, paths = spec.split("|")
        clips, model, human, groups, _, cfg = ai.load(ds, [Path(p) for p in paths.split(",")], VOTES[ds], "standard")
        B = ai.Boot(groups, 1000)
        n = {md: human[md].sum(1).astype(int) for md in ai.MODES}
        hp = {md: human[md] / n[md][:, None] for md in ai.MODES}
        hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
        gcodes, guniq = pd.factorize(groups)
        folds = np.random.default_rng(1).permutation(len(guniq)) % 5
        draws = [{md: rng.multinomial(n[md], model[md]) for md in ai.MODES} for _ in range(a.draws)]
        g_h = gshare(hp["A"], hp["V"], hp["AV"])
        g_m = np.mean([gshare(d["A"] / n["A"][:, None], d["V"] / n["V"][:, None], d["AV"] / n["AV"][:, None]) for d in draws], 0)
        L += [f"## {name}, {dict(crema='CREMA-D', et='EmotionTalk', ravdess='RAVDESS')[ds]} ({len(clips)} clips, {B.G} "
              f"{'dialogues' if ds == 'et' else 'actors'})", "",
              f"AV-gain share: humans {ai.f(B.ci_mean(g_h))}; model actual {ai.f(B.ci_mean(g_m))}.", "",
              "| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |",
              "|---|---|---|---|---|"]
        for rule in RULES:
            d_hh = ai.jsd(hp["AV"], crossfit(rule, gcodes, folds, (hA, hV, hp["AV"]), (hA, hV)))
            d_hm, g_r = np.zeros(len(clips)), np.zeros(len(clips))
            for d in draws:
                mA, mV, mAV = ai.smooth(d["A"]), ai.smooth(d["V"]), d["AV"] / n["AV"][:, None]
                pr = crossfit(rule, gcodes, folds, (hA, hV, hp["AV"]), (mA, mV))
                d_hm += ai.jsd(mAV, pr) / len(draws)
                g_r += gshare(d["A"] / n["A"][:, None], d["V"] / n["V"][:, None],
                              rng.multinomial(n["AV"], norm(pr)) / n["AV"][:, None]) / len(draws)
            ex = B.ci_mean(d_hm - d_hh)
            L.append(f"| {rule} | {ai.f(B.ci_mean(d_hh), 3)} | {ai.f(B.ci_mean(d_hm), 3)} | {ai.f(ex, 3)} | {ai.f(B.ci_mean(g_r))} |")
            summary.append((name, ds, rule, d_hh.mean(), ex[0], g_r.mean()))
        L.append("")
    s = pd.DataFrame(summary, columns=["model", "dataset", "rule", "humans", "excess", "gain"])
    L += ["## Which rule describes people best? (lower = better; humans: JSD to rule)", "",
          "| Rule | CREMA-D | EmotionTalk |", "|---|---|---|"]
    pv = s.drop_duplicates(["dataset", "rule"]).pivot(index="rule", columns="dataset", values="humans")
    L += [f"| {r} | " + " | ".join(f"{pv.loc[r, d]:.3f}" if d in pv else "—" for d in ["crema", "et"]) + " |" for r in RULES]
    L.append("")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
