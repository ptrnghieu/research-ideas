"""Three follow-up analyses of the one-unit decomposition (CPU only, existing result files).

1. Voice vs face: which cue's perception carries the perception part H - R?
   R_A = human rule on (model A, people V), R_V = human rule on (people A, model V). The perception part is split with
   the symmetric (Shapley) rule, so the two shares add up exactly to H - R:
       voice part = 1/2 [(H - R_A) + (R_V - R)],   face part = 1/2 [(H - R_V) + (R_A - R)]
2. Per emotion: H - R and R - M averaged within each emotion (intended emotion for the acted sets, people's final AV
   label for EmotionTalk).
3. Speaker demographics (CREMA-D only): perception part by actor sex, age group and race, with the difference between
   groups; intervals: cluster bootstrap over actors (stratified resampling within each group).

Run:  python analyze_extra.py --out ../results/analysis_extra   (writes .md and *_voiceface.csv, *_emotion.csv, *_demo.csv)
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from training_free import ll

HERE = Path(__file__).parent
DATA, RES = HERE.parent / "data", HERE.parent / "results"
VOTES = {"crema": DATA / "human_votes.csv", "et": DATA / "emotiontalk_votes.csv", "ravdess": DATA / "ravdess_votes.csv"}
NAME = {"crema": "CREMA-D", "ravdess": "RAVDESS", "et": "EmotionTalk"}
RUNS = {
    ("Qwen2.5-Omni", "crema"): ["qwen25omni_full_part1.csv", "qwen25omni_full_part2.csv"],
    ("MiniCPM-o 4.5", "crema"): ["minicpmo45_crema_part1.csv", "minicpmo45_crema_part2.csv"],
    ("MiniCPM-o 2.6", "crema"): ["minicpm26_crema_std.csv"],
    ("Baichuan-Omni-1.5", "crema"): ["baichuan_crema_std.csv"],
    ("Qwen2.5-Omni", "ravdess"): ["qwen25_ravdess.csv"],
    ("MiniCPM-o 4.5", "ravdess"): ["minicpm45_ravdess.csv"],
    ("MiniCPM-o 2.6", "ravdess"): ["minicpm26_ravdess.csv"],
    ("Baichuan-Omni-1.5", "ravdess"): ["baichuan_ravdess.csv"],
    ("Qwen2.5-Omni", "et"): ["qwen25omni_et_test.csv"],
    ("MiniCPM-o 4.5", "et"): ["minicpmo45_et_test.csv"],
    ("MiniCPM-o 2.6", "et"): ["minicpm26_et.csv"],
    ("Baichuan-Omni-1.5", "et"): ["baichuan_et.csv"],
}
EMO_CREMA = ["Anger", "Disgust", "Fear", "Happy", "Neutral", "Sad"]


CALIBRATED = False


def components(dataset, files):
    clips, model, human, groups, label, cfg = ai.load(dataset, [RES / f for f in files], VOTES[dataset], "standard")
    hp = {m: human[m] / human[m].sum(1, keepdims=True) for m in ai.MODES}
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    gcodes, guniq = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(guniq)) % 5
    clip = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)
    if CALIBRATED:
        from analyze_decomposition import calibrate_crossfit
        model = calibrate_crossfit(gcodes, folds, model, human)
    mA, mV = clip(model["A"]), clip(model["V"])
    fit = (hA, hV, hp["AV"])
    rule = lambda a, v: ll(human["AV"], ai.crossfit(gcodes, folds, fit, (a, v)))
    H, R, RA, RV = rule(hA, hV), rule(mA, mV), rule(mA, hV), rule(hA, mV)
    M = ll(human["AV"], model["AV"])
    names = EMO_CREMA if dataset == "crema" else [c.capitalize() for c in cfg["codes"]]
    return dict(clips=clips, groups=groups, label=label, names=names, H=H, R=R, RA=RA, RV=RV, M=M)


def strat_ci(x, groups, mask, reps=20000, seed=0):
    """Mean of x within mask, 95% CI from resampling the actors of that subgroup."""
    r = np.random.default_rng(seed)
    g = groups[mask]; xs = x[mask]
    codes, uniq = pd.factorize(g)
    s = np.bincount(codes, weights=xs); c = np.bincount(codes)
    W = r.multinomial(len(uniq), np.full(len(uniq), 1 / len(uniq)), size=reps)
    b = (W @ s) / (W @ c)
    return xs.mean(), b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_extra")
    ap.add_argument("--calibrated", action="store_true", help="calibrate the model's answers first (cross-fitted)")
    a = ap.parse_args()
    global CALIBRATED
    CALIBRATED = a.calibrated
    vf, emo, demo = [], [], []
    L = ["# Follow-up analyses of the perception/combination decomposition (bits per AV vote)", ""]
    L += ["## 1. Voice vs face share of the perception part (symmetric split)", "",
          "| Model | Dataset | perception H − R | voice part | face part | voice share |", "|---|---|---|---|---|---|"]
    cache = {}
    for (name, ds), files in RUNS.items():
        c = components(ds, files)
        cache[(name, ds)] = c
        B = ai.Boot(c["groups"], 1000)
        voice = 0.5 * ((c["H"] - c["RA"]) + (c["RV"] - c["R"]))
        face = 0.5 * ((c["H"] - c["RV"]) + (c["RA"] - c["R"]))
        share = voice / np.where(True, 1, 1)
        sh = voice.mean() / (voice.mean() + face.mean())
        L.append(f"| {name} | {NAME[ds]} | {ai.f(B.ci_mean(c['H'] - c['R']))} | {ai.f(B.ci_mean(voice))} | "
                 f"{ai.f(B.ci_mean(face))} | {sh:.0%} |")
        vf.append(dict(model=name, dataset=NAME[ds], voice=voice.mean(), face=face.mean(),
                       voice_lo=B.ci_mean(voice)[1], voice_hi=B.ci_mean(voice)[2],
                       face_lo=B.ci_mean(face)[1], face_hi=B.ci_mean(face)[2]))

    L += ["", "## 2. Per emotion: perception part H − R (combination part R − M in parentheses)", ""]
    for ds in ["crema", "ravdess", "et"]:
        c0 = cache[("Qwen2.5-Omni", ds)]
        names = c0["names"]
        present = [k for k in range(len(names)) if (c0["label"] == k).sum() >= 20]
        L += [f"### {NAME[ds]}", "", "| Model | " + " | ".join(f"{names[k]} (n={(c0['label'] == k).sum()})" for k in present) + " |",
              "|---|" + "---|" * len(present)]
        for name in ["Qwen2.5-Omni", "MiniCPM-o 4.5", "MiniCPM-o 2.6", "Baichuan-Omni-1.5"]:
            c = cache[(name, ds)]
            cells = []
            for k in present:
                m = c["label"] == k
                p, q = (c["H"] - c["R"])[m].mean(), (c["R"] - c["M"])[m].mean()
                cells.append(f"{p:.2f} ({q:+.2f})")
                emo.append(dict(model=name, dataset=NAME[ds], emotion=names[k], n=int(m.sum()), perception=p, combination=q))
            L.append(f"| {name} | " + " | ".join(cells) + " |")
        L.append("")

    L += ["## 3. CREMA-D speaker demographics: perception part H − R by group (95% CI over actors)", "",
          "Human reference H per group in the last column, to separate a model effect from a difference in how predictable "
          "people are for that group.", "",
          "| Model | Factor | Group | actors | perception H − R | difference vs first group | H |", "|---|---|---|---|---|---|---|"]
    dm = pd.read_csv(DATA / "VideoDemographics.csv").set_index("ActorID")
    dm["AgeGroup"] = pd.cut(dm["Age"], [0, 30, 45, 120], labels=["≤30", "31–45", ">45"]).astype(str)
    pvals = []
    for name in ["Qwen2.5-Omni", "MiniCPM-o 4.5", "MiniCPM-o 2.6", "Baichuan-Omni-1.5"]:
        c = cache[(name, "crema")]
        actors = c["groups"].astype(int)
        P = c["H"] - c["R"]
        for factor in ["Sex", "AgeGroup", "Race"]:
            val = dm.loc[actors, factor].astype(str).to_numpy()
            levels = [l for l in pd.Series(val).value_counts().index if len(set(actors[val == l])) >= 5]
            base = None
            for i, l in enumerate(levels):
                m = val == l
                mean, b = strat_ci(P, c["groups"], m, seed=i)
                hm = c["H"][m].mean()
                if base is None:
                    base = (mean, b); diff = "—"
                else:
                    d = b - base[1]
                    pval = min(1.0, 2 * min((d <= 0).mean(), (d >= 0).mean()) + 1 / len(d))
                    pvals.append(pval)
                    diff = f"{mean - base[0]:+.2f} [{np.percentile(d, 2.5):+.2f}, {np.percentile(d, 97.5):+.2f}], p={pval:.4f}"
                L.append(f"| {name} | {factor} | {l} | {len(set(actors[m]))} | {mean:.2f} [{np.percentile(b, 2.5):.2f}, "
                         f"{np.percentile(b, 97.5):.2f}] | {diff} | {hm:.2f} |")
                demo.append(dict(model=name, factor=factor, group=l, actors=len(set(actors[m])), perception=mean,
                                 lo=np.percentile(b, 2.5), hi=np.percentile(b, 97.5), H=hm))
    ps = np.sort(pvals); m_ = len(ps)
    holm = [min(1.0, max((m_ - i) * ps[i] for i in range(k + 1))) for k in range(m_)]
    L += ["", f"Holm correction over the {m_} group differences: smallest adjusted p = {holm[0]:.4f}; "
          f"differences significant at 0.05 after correction: {sum(h < 0.05 for h in holm)}", ""]
    a.out.with_suffix(".md").write_text("\n".join(L) + "\n")
    pd.DataFrame(vf).to_csv(f"{a.out}_voiceface.csv", index=False)
    pd.DataFrame(emo).to_csv(f"{a.out}_emotion.csv", index=False)
    pd.DataFrame(demo).to_csv(f"{a.out}_demo.csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
