"""Round 5 (experiments requested by the PDF-only review of v16.3). CPU; reads the outputs of vastai/chain_round5.sh.

E1  AV-only adapter, seeds 0-2 (Qwen2.5-Omni, 19 CREMA-D test actors): calibrated gains over calibrated zero-shot in
    A, V, AV and the ratio to the single-cue adapters' mean gains (one seed -> three seeds).
E2  Cross-dataset test: CREMA-D adapters (zero-shot, single-cue s0, AV-only s1/s2) asked about RAVDESS clips with
    CREMA-D's six labels (1,056 clips portraying neutral, happiness, sadness, anger, fear, disgust). People's RAVDESS
    votes for the same six labels (calm / surprise / none votes dropped). Calibration cross-fitted over RAVDESS actors.
E3  Frame rate: Qwen2.5-Omni face-only and AV answers at 6 frames per second vs the main run's 2 (600 CREMA-D clips):
    face-only score and the face share of the single-cue gap on the same clips.
E4  Option order: MiniCPM-o 2.6 and Baichuan-Omni-1.5 (the models that answer "Neutral" most) asked with the two other
    fixed option orders (600 CREMA-D clips): share of top answers "Neutral" and scores per order.

Run:  python analyze_round5.py --out ../results/analysis_round5.md     (missing inputs are reported and skipped)
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_decomposition import calibrate_crossfit
from analyze_extra import RES, VOTES
from analyze_finetune import model_probs
from analyze_finetune_decomp import test_zero_shot
from training_free import calib_apply, calib_fit, ll

DATA = RES.parent / "data"
FT = RES / "finetune"
R5 = RES / "round5"  # outputs of vastai/chain_round5.sh
CR6 = list("ADFHNS")
RAV2CR = {"angry": "A", "disgust": "D", "fearful": "F", "happy": "H", "neutral": "N", "sad": "S"}
clip4 = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)


def calibrated(files, ds="crema"):
    clips, model, human, groups, _, _ = ai.load(ds, files, VOTES[ds], "standard")
    g, u = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(u)) % 5
    cal = calibrate_crossfit(g, folds, model, human)
    return {m: ll(human[m], cal[m]) for m in ai.MODES}, groups


# ---------------------------------------------------------------- E1
def e1(L):
    L += ["## E1. AV-only adapter, three seeds (calibrated gain over calibrated zero-shot, bits per vote)", "",
          "| Adapter | A | V | AV |", "|---|---|---|---|"]
    z, groups = calibrated([test_zero_shot()])
    B = ai.Boot(groups, 1000)
    sc = [calibrated([FT / f"ft_percep_s{s}_crema_test.csv"])[0] for s in range(3)]
    sc_gain = {m: np.mean([(x[m] - z[m]).mean() for x in sc]) for m in ai.MODES}
    gains = []
    for s in range(3):
        f = FT / f"ft_av_s{s}_crema_test.csv" if s == 0 else R5 / f"ft_av_s{s}_crema_test.csv"
        if not f.exists():
            L.append(f"| AV-only s{s} | missing ({f.name}) | | |"); continue
        c, _ = calibrated([f])
        gains.append({m: (c[m] - z[m]).mean() for m in ai.MODES})
        L.append(f"| AV-only s{s} | " + " | ".join(ai.f(B.ci_mean(c[m] - z[m])) for m in ai.MODES) + " |")
    L.append("| single-cue adapters (mean of 3 seeds) | " + " | ".join(f"{sc_gain[m]:.2f}" for m in ai.MODES) + " |")
    rp = R5 / "ft_percep_s0_crema_test.csv"
    if rp.exists():
        c, _ = calibrated([rp])
        L.append("| single-cue s0, retrained (reproduction) | " + " | ".join(ai.f(B.ci_mean(c[m] - z[m])) for m in ai.MODES) + " |")
    if gains:
        mg = {m: np.mean([g[m] for g in gains]) for m in ai.MODES}
        L += ["", f"AV-only mean over {len(gains)} seed(s) as a share of the single-cue adapters' gain: "
              f"A {mg['A'] / sc_gain['A']:.0%}, V {mg['V'] / sc_gain['V']:.0%}; seed range A "
              f"{min(g['A'] for g in gains):.2f}–{max(g['A'] for g in gains):.2f}, V {min(g['V'] for g in gains):.2f}–"
              f"{max(g['V'] for g in gains):.2f}."]
    L.append("")


# ---------------------------------------------------------------- E2
def rav6_votes():
    v = pd.read_csv(DATA / "ravdess_votes.csv")
    v = v[v["emotion"].isin(RAV2CR)].copy()
    for r, c in RAV2CR.items():
        v[c] = v[r]
    return v.set_index(["clip", "mode"])[CR6], v.drop_duplicates("clip").set_index("clip")["actor"]


def e2(L):
    L += ["## E2. CREMA-D adapters on RAVDESS (six shared emotions, CREMA-D labels; calibrated, cross-fitted over actors)", ""]
    runs = {"zero-shot": "rav6_zs.csv", "single-cue s0": "rav6_percep_s0.csv", "AV-only s1": "rav6_av_s1.csv",
            "AV-only s2": "rav6_av_s2.csv"}
    have = {k: R5 / f for k, f in runs.items() if (R5 / f).exists()}
    if "zero-shot" not in have:
        L += ["missing: rav6_zs.csv — skipped", ""]; return
    hv, actor = rav6_votes()
    base = model_probs([have["zero-shot"]], CR6)
    clips = sorted({c for c, m in base.index if all((c, x) in base.index and (c, x) in hv.index for x in ai.MODES)})
    H = {m: hv.xs(m, level="mode").loc[clips].to_numpy(float) for m in ai.MODES}
    ok = np.all([H[m].sum(1) > 0 for m in ai.MODES], axis=0)
    clips = [c for c, o in zip(clips, ok) if o]
    H = {m: H[m][ok] for m in ai.MODES}
    groups = actor.loc[clips].astype(str).to_numpy()
    g, u = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(u)) % 5
    B = ai.Boot(groups, 1000)
    hp = H["AV"] / H["AV"].sum(1, keepdims=True)
    hA, hV = ai.smooth(H["A"]), ai.smooth(H["V"])
    Hs = ll(H["AV"], ai.crossfit(g, folds, (hA, hV, hp), (hA, hV)))
    out = {}
    for k, f in have.items():
        P = model_probs([f], CR6)
        mdl = {m: P.xs(m, level="mode").reindex(clips).to_numpy() for m in ai.MODES}
        cal = calibrate_crossfit(g, folds, mdl, H)
        sc = {m: ll(H[m], cal[m]) for m in ai.MODES}
        R = ll(H["AV"], ai.crossfit(g, folds, (hA, hV, hp), (clip4(cal["A"]), clip4(cal["V"]))))
        Hp = ll(H["AV"], ai.crossfit(g, folds, (clip4(cal["A"]), clip4(cal["V"]), cal["AV"]), (hA, hV)))
        shap = 0.5 * ((Hs - R) + (Hp - sc["AV"]))
        out[k] = (sc, shap, Hs - sc["AV"])
    L += [f"{len(clips)} clips, {len(u)} actors.", "",
          "| Model | A | V | AV | gain over zero-shot A / V / AV | single-cue gap (Shapley) | total gap |",
          "|---|---|---|---|---|---|---|"]
    z = out["zero-shot"][0]
    for k, (sc, shap, gap) in out.items():
        gn = "—" if k == "zero-shot" else " / ".join(ai.f(B.ci_mean(sc[m] - z[m])) for m in ai.MODES)
        L.append(f"| {k} | " + " | ".join(f"{sc[m].mean():.2f}" for m in ai.MODES) + f" | {gn} | {ai.f(B.ci_mean(shap))} | "
                 f"{ai.f(B.ci_mean(gap))} |")
    L.append("")


# ---------------------------------------------------------------- E3
def e3(L):
    f6 = R5 / "qwen25_fps6.csv"
    L += ["## E3. Frame rate (Qwen2.5-Omni, 600 CREMA-D clips): 2 vs 6 frames per second", ""]
    if not f6.exists():
        L += [f"missing: {f6.name} — skipped", ""]; return
    base_files = [RES / "qwen25omni_full_part1.csv", RES / "qwen25omni_full_part2.csv"]
    clips, model, human, groups, _, _ = ai.load("crema", base_files, VOTES["crema"], "standard")
    sub = set(pd.read_csv(DATA / "subset600.csv")["clip"])
    keep = np.array([c in sub for c in clips])
    six = model_probs([f6], CR6)
    rows = {}
    for label, use6 in [("2 fps (main run)", False), ("6 fps", True)]:
        mdl = {m: model[m][keep].copy() for m in ai.MODES}
        cl = [c for c, k in zip(clips, keep) if k]
        if use6:
            for m in ["V", "AV"]:
                mdl[m] = six.xs(m, level="mode").reindex(cl).to_numpy()
        hm = {m: human[m][keep] for m in ai.MODES}
        gr = groups[keep]
        g, u = pd.factorize(gr)
        folds = np.random.default_rng(1).permutation(len(u)) % 5
        cal = calibrate_crossfit(g, folds, mdl, hm)
        hp = hm["AV"] / hm["AV"].sum(1, keepdims=True)
        hA, hV = ai.smooth(hm["A"]), ai.smooth(hm["V"])
        rule = lambda a, v: ll(hm["AV"], ai.crossfit(g, folds, (hA, hV, hp), (a, v)))
        mA, mV = clip4(cal["A"]), clip4(cal["V"])
        H_, R, RA, RV = rule(hA, hV), rule(mA, mV), rule(mA, hV), rule(hA, mV)
        voice, face = 0.5 * ((H_ - RA) + (RV - R)), 0.5 * ((H_ - RV) + (RA - R))
        B = ai.Boot(gr, 1000)
        rows[label] = (ll(hm["V"], cal["V"]), ll(hm["AV"], cal["AV"]), face.mean() / (voice.mean() + face.mean()), B)
    L += ["| Frames | V score (calibrated) | AV score (calibrated) | face share of the single-cue gap |", "|---|---|---|---|"]
    for k, (v, av, fs, B) in rows.items():
        L.append(f"| {k} | {ai.f(B.ci_mean(v))} | {ai.f(B.ci_mean(av))} | {fs:.0%} |")
    d = rows["6 fps"][0] - rows["2 fps (main run)"][0]
    L += ["", f"V score change at 6 fps: {ai.f(rows['6 fps'][3].ci_mean(d))}", ""]


# ---------------------------------------------------------------- E4
def e4(L):
    L += ["## E4. Option order (600 CREMA-D clips; orders 1 and 2 vs the main run's order 0)", "",
          "| Model | order | top = Neutral (A / V / AV) | raw score A / V / AV |", "|---|---|---|---|"]
    sub = sorted(set(pd.read_csv(DATA / "subset600.csv")["clip"]) - {"1064_IEO_DIS_MD"})
    hv = pd.read_csv(VOTES["crema"]).set_index(["clip", "mode"])[CR6]
    for name, base, f in [("MiniCPM-o 2.6", "minicpm26_crema_std.csv", "minicpm26_orders.csv"),
                          ("Baichuan-Omni-1.5", "baichuan_crema_std.csv", "baichuan_orders.csv")]:
        fo = R5 / f
        if not fo.exists():
            L.append(f"| {name} | missing ({f}) | | |"); continue
        d = pd.concat([pd.read_csv(RES / base, keep_default_na=False), pd.read_csv(fo, keep_default_na=False)])
        d = d[(d["condition"] == "standard") & d["item"].isin(sub)]
        for k, g in d.groupby("order"):
            g = g.groupby(["item", "mode"])[[f"p_{c}" for c in CR6]].mean()
            cells_n, cells_s = [], []
            for m in ai.MODES:
                P = g.xs(m, level="mode").reindex(sub).to_numpy(float)
                P = P / P.sum(1, keepdims=True)
                Hm = hv.xs(m, level="mode").loc[sub].to_numpy(float)
                cells_n.append(f"{np.mean(P.argmax(1) == CR6.index('N')):.2f}")
                cells_s.append(f"{ll(Hm, P).mean():.2f}")
            L.append(f"| {name} | {k} | {' / '.join(cells_n)} | {' / '.join(cells_s)} |")
    L.append("")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_round5.md")
    a = ap.parse_args()
    L = ["# Round 5 experiments (requested by the PDF-only review of v16.3)", ""]
    for fn in (e1, e2, e3, e4):
        try:
            fn(L)
        except Exception as e:  # keep the other parts
            L += [f"{fn.__name__}: failed: {e!r}", ""]
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
