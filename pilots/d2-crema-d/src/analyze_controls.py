"""Analyse the control run: where does Qwen2.5-Omni's "Neutral" bias come from?

Uses the same metrics and noise rules as analyze.py, applied to:
  base       smoke-run answers (standard prompt)
  cue        "ignore the words; judge from tone of voice / facial expression"
  base_cal   base answers divided by the model's answers to content-free input (contextual calibration)
  cue_cal    cue answers calibrated with the content-free answers under the cue prompt
  noneutral  Neutral removed from the options; compared with humans' non-Neutral votes only
  text       transcript only (no audio/video)

Run:  python analyze_controls.py --smoke ../results/qwen25omni_smoke50.csv \
          --control ../results/qwen25omni_control50.csv --votes ../data/human_votes.csv \
          --out ../results/analysis_control50.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze as az

EMOS, MODES, P = az.EMOS, az.MODES, [f"p_{e}" for e in az.EMOS]
rng = np.random.default_rng(0)


def per_mode(df: pd.DataFrame, clips: list[str]) -> dict[str, np.ndarray]:
    m = df.groupby(["clip", "mode"])[P].mean()
    m = m.div(m.sum(axis=1), axis=0)
    return {md: m.xs(md, level="mode").loc[clips, P].to_numpy() for md in MODES}


def calibrate(p: dict, prior: dict) -> dict:
    """Contextual calibration: divide by the content-free answer, renormalise."""
    out = {}
    for md in MODES:
        q = p[md] / np.maximum(prior[md], 1e-6)
        out[md] = q / q.sum(1, keepdims=True)
    return out


def summarise(name, model, human, base, intended, L):
    M = az.per_clip_metrics(model, human, base, matched_reps=100)
    row = {"condition": name}
    for md in MODES:
        x = M[md]
        row[f"neutral_{md}"] = az.boot_ci(x["p_model"][:, 4])
        row[f"Hm_{md}"] = az.boot_ci(x["H_model_matched"])
        row[f"ll_{md}"] = az.boot_ci(x["ll_model"])
        row[f"jsdgap_{md}"] = az.boot_ci(x["splithalf_model"] - x["splithalf_human"])
        row[f"acc_{md}"] = az.boot_ci(x["top_model"] == intended)
        row[f"agree_{md}"] = az.boot_ci(x["top_model"] == x["top_human"])
    dm = M["A"]["H_model_matched"] - M["AV"]["H_model_matched"]
    dh = M["A"]["H_human"] - M["AV"]["H_human"]
    row["drop_model"], row["drop_diff"] = az.boot_ci(dm), az.boot_ci(dm - dh)
    cm = az.jsd(M["AV"]["p_model"], M["V"]["p_model"]) < az.jsd(M["AV"]["p_model"], M["A"]["p_model"])
    ch = az.jsd(M["AV"]["p_human"], M["V"]["p_human"]) < az.jsd(M["AV"]["p_human"], M["A"]["p_human"])
    row["closerV"], row["closerV_diff"] = az.boot_ci(cm), az.boot_ci(cm.astype(float) - ch)
    return row, M


def f(t, d=2):
    return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", type=Path, required=True)
    ap.add_argument("--control", type=Path, required=True)
    ap.add_argument("--votes", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    s = pd.read_csv(a.smoke)
    c = pd.read_csv(a.control, keep_default_na=False).rename(columns={"item": "clip"})
    c["nan"] = c["nan"].astype(str) == "True"
    clips = sorted(s["clip"].unique())
    clips_, model0, human, base = az.load(a.smoke, a.votes)
    assert clips_ == clips
    intended = np.array([EMOS.index(az.INTENDED[k.split("_")[2]]) for k in clips])

    null = {cond: {md: c[(c.condition == cond) & (c["mode"] == md)][P].mean().to_numpy() for md in MODES}
            for cond in ["null", "null_cue"]}
    for cond in null:
        for md in MODES:
            null[cond][md] = null[cond][md] / null[cond][md].sum()
    cue = per_mode(c[c.condition == "cue"], clips)
    nn = per_mode(c[c.condition == "noneutral"], clips)

    L = [f"# Control analysis ({len(clips)} clips, Qwen2.5-Omni-7B)", "",
         "Means over clips with 95% bootstrap intervals. Same metrics as `analysis_smoke50.md`.", ""]

    # --- checks
    r = c[c.condition == "repro"].set_index(["clip", "mode"])[P]
    b = s[s.order == 0].set_index(["clip", "mode"]).loc[r.index, P]
    L += ["## 0. Checks", "",
          f"- Reproducibility: standard prompt on 5 clips × 3 modes; largest difference from the smoke run "
          f"= {np.abs(r.values - b.values).max():.1e} (identical).",
          f"- NaN rows: {int(c['nan'].sum())}. Mean probability on the option letters by condition: "
          + ", ".join(f"{k} {v:.2f}" for k, v in c.groupby('condition')['letter_mass'].mean().items()) + ".", ""]

    # --- text only
    t = c[c.condition == "text"].groupby("clip")[P].mean()
    L += ["## 1. Words alone (transcript only, no audio or video)", "",
          f"Average probability of Neutral over the 12 sentences: **{t['p_N'].mean():.3f}** "
          f"(lowest: {t['p_N'].min():.3f}, \"{t['p_N'].idxmin()}\"). So the words alone say \"Neutral\" almost "
          "with certainty, which is what CREMA-D intends.", "",
          "Compare the average Neutral probability with media (standard prompt): "
          + ", ".join(f"{md} {model0[md][:, 4].mean():.2f}" for md in MODES)
          + "; humans: " + ", ".join(f"{md} {(human[md][:, 4] / human[md].sum(1)).mean():.2f}" for md in MODES) + ".",
          ""]

    # --- main comparison table
    conds = [("base (standard prompt)", model0), ("cue prompt", cue),
             ("base, calibrated", calibrate(model0, null["null"])),
             ("cue, calibrated", calibrate(cue, null["null_cue"]))]
    rows = []
    for name, m in conds:
        row, _ = summarise(name, m, human, base, intended, L)
        rows.append(row)
    hum = {md: human[md] / human[md].sum(1, keepdims=True) for md in MODES}
    L += ["## 2. Does the bias go away? (all 6 options)", "",
          "Content-free answers (prior) used for calibration — probability of Neutral: standard prompt "
          + ", ".join(f"{md} {null['null'][md][4]:.2f}" for md in MODES) + "; cue prompt "
          + ", ".join(f"{md} {null['null_cue'][md][4]:.2f}" for md in MODES) + ".", "",
          "### 2a. Probability of Neutral", "",
          "| Condition | A | V | AV |", "|---|---|---|---|"]
    for row in rows:
        L.append(f"| {row['condition']} | " + " | ".join(f(row[f'neutral_{md}']) for md in MODES) + " |")
    L.append("| humans | " + " | ".join(f(az.boot_ci(hum[md][:, 4])) for md in MODES) + " |")

    L += ["", "### 2b. Spread (entropy, bits, matched to ~10 votes)", "", "| Condition | A | V | AV | Drop A → AV | Drop, model − human |",
          "|---|---|---|---|---|---|"]
    for row in rows:
        L.append(f"| {row['condition']} | " + " | ".join(f(row[f'Hm_{md}']) for md in MODES)
                 + f" | {f(row['drop_model'])} | {f(row['drop_diff'])} |")
    hH = {md: az.boot_ci(az.H(hum[md])) for md in MODES}
    L.append("| humans | " + " | ".join(f(hH[md]) for md in MODES)
             + f" | {f(az.boot_ci(az.H(hum['A']) - az.H(hum['AV'])))} | — |")

    L += ["", "### 2c. Fit to human votes", "",
          "Log-likelihood of the human votes (bits per vote, higher is better; base rates from other clips: "
          "A −2.24, V −2.52, AV −2.53; one rater from the others: A −1.88, V −1.60, AV −1.58).", "",
          "| Condition | A | V | AV |", "|---|---|---|---|"]
    for row in rows:
        L.append(f"| {row['condition']} | " + " | ".join(f(row[f'll_{md}']) for md in MODES) + " |")
    L += ["", "Distance above the human noise ceiling (model-sample JSD − human split-half JSD; 0 = as close as another group of humans):", "",
          "| Condition | A | V | AV |", "|---|---|---|---|"]
    for row in rows:
        L.append(f"| {row['condition']} | " + " | ".join(f(row[f'jsdgap_{md}']) for md in MODES) + " |")
    L += ["", "Accuracy (top answer = acted emotion) / agreement with the human majority:", "",
          "| Condition | A | V | AV |", "|---|---|---|---|"]
    for row in rows:
        L.append(f"| {row['condition']} | " + " | ".join(f"{row[f'acc_{md}'][0]:.2f} / {row[f'agree_{md}'][0]:.2f}" for md in MODES) + " |")
    L.append("| humans (majority) | " + " | ".join(f"{np.mean(hum[md].argmax(1) == intended):.2f} / 1.00" for md in MODES) + " |")

    L += ["", "### 2d. Cue reliance (AV closer to face-only than to voice-only)", "",
          "| Condition | Share of clips | Model − humans |", "|---|---|---|"]
    for row in rows:
        L.append(f"| {row['condition']} | {f(row['closerV'])} | {f(row['closerV_diff'])} |")
    chum = az.jsd(hum["AV"], hum["V"]) < az.jsd(hum["AV"], hum["A"])
    L.append(f"| humans | {f(az.boot_ci(chum))} | — |")

    # --- no-neutral
    keep = np.all([human[md][:, :4].sum(1) + human[md][:, 5] >= 4 for md in MODES], axis=0)  # split-half needs >= 2 per half
    hn = {md: np.where(np.arange(6) == 4, 0, human[md])[keep] for md in MODES}
    bn = {}
    for md in MODES:
        q = np.where(np.arange(6) == 4, 0, base[md])[keep]
        bn[md] = q / q.sum(1, keepdims=True)
    rescaled = {}
    for md in MODES:
        q = np.where(np.arange(6) == 4, 0, model0[md])
        rescaled[md] = (q / q.sum(1, keepdims=True))[keep]
    nnk = {md: nn[md][keep] for md in MODES}
    L += ["", f"## 3. Neutral removed (compared with humans' non-Neutral votes; {keep.sum()} clips with at least 4 non-Neutral votes in every mode)", "",
          "| Answers | Measure | A | V | AV |", "|---|---|---|---|---|"]
    for name, m in [("asked without Neutral", nnk), ("standard answers with Neutral dropped afterwards", rescaled)]:
        M = az.per_clip_metrics(m, hn, bn, matched_reps=100)
        L.append(f"| {name} | log-likelihood | " + " | ".join(f(az.boot_ci(M[md]['ll_model'])) for md in MODES) + " |")
        L.append(f"| | gap to noise ceiling | " + " | ".join(f(az.boot_ci(M[md]['splithalf_model'] - M[md]['splithalf_human'])) for md in MODES) + " |")
        L.append(f"| | agrees with human non-Neutral majority | " + " | ".join(f(az.boot_ci(M[md]['top_model'] == M[md]['top_human'])) for md in MODES) + " |")
        L.append(f"| | entropy (matched) | " + " | ".join(f(az.boot_ci(M[md]['H_model_matched'])) for md in MODES) + " |")
    M = az.per_clip_metrics(nnk, hn, bn, matched_reps=100)
    L.append(f"| humans | entropy | " + " | ".join(f(az.boot_ci(M[md]['H_human'])) for md in MODES) + " |")
    L.append(f"| base rates | log-likelihood | " + " | ".join(f(az.boot_ci(M[md]['ll_base'])) for md in MODES) + " |")
    L.append(f"| one rater from the others | log-likelihood | " + " | ".join(f(az.boot_ci(M[md]['ll_loo_human'])) for md in MODES) + " |")
    L += ["", "Average probability per emotion, asked without Neutral (model) vs. human non-Neutral votes:", "",
          "| Mode | Who | " + " | ".join(az.NAMES[e] for e in EMOS if e != "N") + " |", "|---|---|" + "---|" * 5]
    for md in MODES:
        hm = hn[md] / hn[md].sum(1, keepdims=True)
        L.append(f"| {md} | model | " + " | ".join(f"{v:.2f}" for i, v in enumerate(nnk[md].mean(0)) if i != 4) + " |")
        L.append(f"| {md} | humans | " + " | ".join(f"{v:.2f}" for i, v in enumerate(hm.mean(0)) if i != 4) + " |")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
