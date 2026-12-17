"""Review 3 (PDF-only panel, 2026-12-17): CPU checks on existing outputs, CREMA-D and RAVDESS.

A. Perception/combination split of the AV-only adapter (Qwen2.5-Omni, 19 CREMA-D test actors), next to zero-shot,
   single-cue (perception-only) and all-condition adapters. Does AV-only training close the gap through perception or
   through the combination term?
B. Voice/face split of the perception gap when the human rule is refitted with TIED weights (w_A = w_V). Is "mostly the
   face" produced by people's larger face weight in the rule?
C. Conflicting cues: does only the human rule reproduce the model's AV answers from its own cues? Compared rules, all
   applied to the model's own A (voice clip) and V (face clip): human rule; human rule with tied weights; product rule
   (w_A = w_V = 1, no bias); the model's own rule (fitted on the model's natural clips). Face-win share and per-pair
   agreement of the top emotion.
D. Shapley split when the model's AV answer is calibrated by temperature only (no per-emotion bias), A and V as before.

Run:  python analyze_review3.py --out ../results/analysis_review3.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

import analyze_decomposition_robust as adr
import analyze_integration as ai
from analyze_extra import NAME, RES, RUNS, VOTES
from analyze_finetune import model_probs
from analyze_finetune_decomp import decomp_rows, test_zero_shot
from training_free import calib_apply, calib_fit, ll

DATA = RES.parent / "data"
ACTED = {k: v for k, v in RUNS.items() if k[1] != "et"}
clip4 = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)


# ---------------------------------------------------------------- pooling-rule variants
def fit_tied(pA, pV, target):
    """Log-linear pool with one shared weight for both cues (w_A = w_V = w) and per-emotion bias."""
    K = pA.shape[1]
    lS = np.log(pA) + np.log(pV)

    def loss(th):
        z = th[0] * lS + np.concatenate([[0.0], th[1:]])
        z -= z.max(1, keepdims=True)
        logq = z - np.log(np.exp(z).sum(1, keepdims=True))
        g = (np.exp(logq) - target) / len(target)
        return -(target * logq).sum() / len(target), np.concatenate([[(g * lS).sum()], g.sum(0)[1:]])

    x = minimize(loss, np.concatenate([[0.5], np.zeros(K - 1)]), jac=True, method="L-BFGS-B").x
    return np.concatenate([[x[0], x[0]], x[1:]])


def fit_full(pA, pV, target):
    return ai.fit_pool(pA, pV, target)[2].x


def crossfit(fitter, gcodes, folds, fit_on, apply_to):
    pred = np.zeros_like(apply_to[0])
    for k in range(folds.max() + 1):
        te = folds[gcodes] == k
        x = fitter(fit_on[0][~te], fit_on[1][~te], fit_on[2][~te])
        pred[te] = ai.pool_predict(apply_to[0][te], apply_to[1][te], x)
    return pred


def setup(ds, files, calibrated=True):
    clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in files], VOTES[ds], "standard")
    gcodes, guniq = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(guniq)) % 5
    if calibrated:
        model = adr.calibrate_crossfit(gcodes, folds, model, human)
    return clips, model, human, groups, gcodes, folds


# ---------------------------------------------------------------- B: face share under tied weights
def face_share(ds, files, fitter):
    clips, model, human, groups, gcodes, folds = setup(ds, files)
    hp = human["AV"] / human["AV"].sum(1, keepdims=True)
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    mA, mV = clip4(model["A"]), clip4(model["V"])
    rule = lambda a, v: ll(human["AV"], crossfit(fitter, gcodes, folds, (hA, hV, hp), (a, v)))
    H, R, RA, RV = rule(hA, hV), rule(mA, mV), rule(mA, hV), rule(hA, mV)
    voice = 0.5 * ((H - RA) + (RV - R))
    face = 0.5 * ((H - RV) + (RA - R))
    B = ai.Boot(groups, 1000)
    share = face.mean() / (voice.mean() + face.mean())
    draws = [(face @ w) / ((voice + face) @ w) for w in (B.W[r][B.codes] for r in range(len(B.W)))]
    return share, np.percentile(draws, [2.5, 97.5]), (H - R).mean()


# ---------------------------------------------------------------- C: conflict rule baselines
CONF = {"crema": dict(pairs="conflict_pairs.csv", emo=["ANG", "DIS", "FEA", "HAP", "NEU", "SAD"], persp="{m}_pairs.csv"),
        "ravdess": dict(pairs="conflict_pairs_ravdess.csv",
                        emo=["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"],
                        persp="{m}_pairs_ravdess.csv")}
KEY = {"Qwen2.5-Omni": "qwen25", "MiniCPM-o 4.5": "minicpm45", "MiniCPM-o 2.6": "minicpm26", "Baichuan-Omni-1.5": "baichuan"}


def conflict(ds, name, files):
    c = CONF[ds]
    clips, model, human, groups, gcodes, folds = setup(ds, files, calibrated=False)  # raw answers, as in the paper
    hp = human["AV"] / human["AV"].sum(1, keepdims=True)
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    mA, mV, mAV = clip4(model["A"]), clip4(model["V"]), clip4(model["AV"])
    rules = {"human rule": fit_full(hA, hV, hp), "human rule, tied weights": fit_tied(hA, hV, hp),
             "product rule (w=1, no bias)": np.concatenate([[1.0, 1.0], np.zeros(hA.shape[1] - 1)]),
             "model's own rule": fit_full(mA, mV, mAV)}
    idx = {cl: i for i, cl in enumerate(clips)}
    pf = RES / "persp" / c["persp"].format(m=KEY[name])
    pr = pd.read_csv(DATA / c["pairs"])
    pr = pr[pr["kind"] == "conflict"]
    run = model_probs([pf], ai_codes(ds)).xs("AV", level="mode")
    pr = pr[pr["pair"].isin(run.index) & pr["voice_clip"].isin(idx) & pr["face_clip"].isin(idx)]
    vi = pr["voice_clip"].map(idx).to_numpy(); fi = pr["face_clip"].map(idx).to_numpy()
    Mp = run.loc[pr["pair"]].to_numpy()
    fe = pr["face_emotion"].map({e: i for i, e in enumerate(c["emo"])}).to_numpy()
    tm = Mp.argmax(1)
    B = ai.Boot(pr["actor"].astype(str).to_numpy(), 1000)
    out = [dict(rule="model's AV answer", face=B.ci_mean(tm == fe), agree=None, wA=None, wV=None)]
    for rn, x in rules.items():
        p = ai.pool_predict(mA[vi], mV[fi], x)
        t = p.argmax(1)
        out.append(dict(rule=rn, face=B.ci_mean(t == fe), agree=B.ci_mean(t == tm), wA=x[0], wV=x[1]))
    return out


def ai_codes(ds):
    return list("ADFHNS") if ds == "crema" else ["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"]


# ---------------------------------------------------------------- D: temperature-only AV calibration
def calib_fit_temp(p, counts):
    lp = np.log(np.clip(p, 1e-6, 1))
    tgt = counts / counts.sum(1, keepdims=True)

    def loss(th):
        z = np.exp(th[0]) * lp
        z -= z.max(1, keepdims=True)
        logq = z - np.log(np.exp(z).sum(1, keepdims=True))
        return -(tgt * logq).sum(1).mean()

    t = minimize(loss, [0.0], method="L-BFGS-B").x[0]
    return np.concatenate([[t], np.zeros(p.shape[1] - 1)])


def calibrate_av_temp_only(gcodes, folds, model, human):
    out = {m: np.zeros_like(model[m]) for m in ai.MODES}
    for k in range(folds.max() + 1):
        te = folds[gcodes] == k
        for m in ai.MODES:
            th = (calib_fit_temp if m == "AV" else calib_fit)(model[m][~te], human[m][~te])
            out[m][te] = calib_apply(model[m][te], th)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_review3.md")
    a = ap.parse_args()
    L = ["# Review 3 checks (CREMA-D, RAVDESS; bits per AV vote)", ""]

    # A
    hdr = ["| Model | H | R | M | gap H−M | perception H−R | combination R−M | Shapley perception | Shapley combination |",
           "|---|---|---|---|---|---|---|---|---|"]
    L += ["## A. Split of the fine-tuned models, including the AV-only adapter (calibrated answers; 19 CREMA-D test actors)", ""] + hdr
    runs = {"zero-shot": [str(test_zero_shot())], "single-cue s0": ["finetune/ft_percep_s0_crema_test.csv"],
            "all conditions s0": ["finetune/ft_all_s0_crema_test.csv"], "AV-only s0": ["finetune/ft_av_s0_crema_test.csv"]}
    for cal in (True, False):
        if not cal:
            L += ["", "Raw answers:", ""] + hdr
        for nm, files in runs.items():
            c, s = decomp_rows(files, cal)
            Bt = ai.Boot(c["groups"], 1000)
            g = lambda x: ai.f(Bt.ci_mean(x))
            L.append(f"| {nm} | {c['H'].mean():.2f} | {c['R'].mean():.2f} | {c['M'].mean():.2f} | {g(s['gap'])} | {g(s['p1'])} | "
                     f"{g(s['c1'])} | {g(s['shap_p'])} | {g(s['shap_c'])} |")
            print(L[-1], flush=True)
    L.append("")

    # B
    L += ["## B. Face share of the perception gap: human rule with free vs tied weights (calibrated answers)", "",
          "| Model | Dataset | face share, free weights | face share, tied weights | perception H−R free / tied |", "|---|---|---|---|---|"]
    for (m, ds), files in ACTED.items():
        s1, ci1, p1 = face_share(ds, files, fit_full)
        s2, ci2, p2 = face_share(ds, files, fit_tied)
        L.append(f"| {m} | {NAME[ds]} | {s1:.0%} [{ci1[0]:.0%}, {ci1[1]:.0%}] | {s2:.0%} [{ci2[0]:.0%}, {ci2[1]:.0%}] | {p1:.2f} / {p2:.2f} |")
        print(L[-1], flush=True)
    L.append("")

    # C
    L += ["## C. Conflicting cues: which rule, applied to the model's own A and V, reproduces its AV answer? (raw answers)", "",
          "| Model | Dataset | rule | w_A, w_V | face wins | same top emotion as the model |", "|---|---|---|---|---|---|"]
    for (m, ds), files in ACTED.items():
        for r in conflict(ds, m, files):
            w = "—" if r["wA"] is None else f"{r['wA']:.2f}, {r['wV']:.2f}"
            ag = "—" if r["agree"] is None else ai.f(r["agree"])
            L.append(f"| {m} | {NAME[ds]} | {r['rule']} | {w} | {ai.f(r['face'])} | {ag} |")
        print("\n".join(L[-5:]), flush=True)
    L.append("")

    # D
    L += ["## D. Shapley split with temperature-only calibration of the AV answer", "",
          "| Model | Dataset | gap H−M | Shapley perception | Shapley combination | share (temp-only AV) | share (paper) |", "|---|---|---|---|---|---|---|"]
    orig = adr.calibrate_crossfit
    for (m, ds), files in ACTED.items():
        c0 = adr.components(ds, files)
        s0 = adr.summarise(c0)
        adr.calibrate_crossfit = calibrate_av_temp_only
        try:
            c = adr.components(ds, files)
        finally:
            adr.calibrate_crossfit = orig
        s = adr.summarise(c)
        Bd = ai.Boot(c["groups"], 1000)
        L.append(f"| {m} | {NAME[ds]} | {ai.f(Bd.ci_mean(s['gap']))} | {ai.f(Bd.ci_mean(s['shap_p']))} | {ai.f(Bd.ci_mean(s['shap_c']))} | "
                 f"{s['shap_p'].mean() / s['gap'].mean():.0%} | {s0['shap_p'].mean() / s0['gap'].mean():.0%} |")
        print(L[-1], flush=True)
    a.out.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
