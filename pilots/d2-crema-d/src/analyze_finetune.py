"""Analyse the perception-only fine-tuning test (Qwen2.5-Omni-7B).

CREMA-D, 19 test actors (fixed split): log-likelihood of human votes per version, for
  zero-shot                      the original model (from the full run)
  zero-shot + calibration        temperature + per-emotion bias per version, fitted on the 62 training actors
  training-free method           calibrated A and V combined with the human rule (fitted on training actors)
  fine-tuned runs                one or more run_probe outputs made with --lora (e.g. perception-only, all versions, hard)
Pre-registered criterion (fine-tuning plan, 2026-12-06): the perception-only adapter improves the AV log-likelihood
over zero-shot AND over zero-shot + calibration, with the 95% interval (cluster bootstrap over test actors) excluding 0.

EmotionTalk (optional, 6 shared emotions, Surprise votes removed): zero-shot (--drop-surprise run) vs fine-tuned runs,
log-likelihood per mode (T, A, V, AV), cluster bootstrap over dialogues.

Run:
  python analyze_finetune.py --zs ../results/qwen25omni_full_part1.csv ../results/qwen25omni_full_part2.csv \
      --ft percep=../results/ft_percep_s0_crema_test.csv all=../results/ft_all_s0_crema_test.csv \
      --et-zs ../results/zs_qwen25_et6.csv --et-ft percep=../results/ft_percep_s0_et6.csv \
      --out ../results/analysis_finetune.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_full import split_half
from training_free import calib_apply, calib_fit, ll

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
MODES = ["A", "V", "AV"]
CODES6 = list("ADFHNS")
ET6 = ["angry", "disgusted", "fearful", "happy", "neutral", "sad"]


def model_probs(paths, codes, condition="standard"):
    d = pd.concat([pd.read_csv(p, keep_default_na=False) for p in paths])
    d = d[(d["condition"] == condition) & (d["item"] != "NULL")]
    P = [f"p_{c}" for c in codes]
    for c in P:
        d[c] = d[c].astype(float)
    m = d.groupby(["item", "mode"])[P].mean()
    return m.div(m.sum(axis=1), axis=0)


def get(m, clips, mode):
    return m.xs(mode, level="mode").loc[clips].to_numpy()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zs", nargs="+", type=Path, required=True)
    ap.add_argument("--ft", nargs="+", required=True, help="name=path pairs (run_probe outputs with --lora, CREMA-D test clips)")
    ap.add_argument("--et-zs", type=Path)
    ap.add_argument("--et-ft", nargs="*", default=[])
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    votes = pd.read_csv(DATA / "human_votes.csv")
    split = pd.read_csv(DATA / "actor_split.csv").set_index("actor")["split"]
    votes["split"] = votes["actor"].map(split)
    ft = {k: model_probs([v], CODES6) for k, v in (s.split("=", 1) for s in a.ft)}
    test = sorted(set(votes.loc[votes["split"] == "test", "clip"]) - {"1064_IEO_DIS_MD"})
    for k, m in ft.items():  # restrict to clips present in every run
        test = [c for c in test if all((c, md) in m.index for md in MODES)]
    train = sorted(set(votes.loc[votes["split"] == "train", "clip"]) - {"1064_IEO_DIS_MD"})
    hv = votes.set_index(["clip", "mode"])[CODES6]
    H = {s: {md: hv.xs(md, level="mode").loc[cl].to_numpy().astype(float) for md in MODES}
         for s, cl in [("train", train), ("test", test)]}
    zs = model_probs(a.zs, CODES6)
    Z = {s: {md: get(zs, cl, md) for md in MODES} for s, cl in [("train", train), ("test", test)]}
    groups = votes.drop_duplicates("clip").set_index("clip").loc[test, "actor"].astype(str).to_numpy()
    B = ai.Boot(groups, 2000)

    # baselines fitted on training actors
    preds = {"zero-shot": {md: Z["test"][md] for md in MODES}}
    th = {md: calib_fit(Z["train"][md], H["train"][md]) for md in MODES}
    preds["zero-shot + calibration"] = {md: calib_apply(Z["test"][md], th[md]) for md in MODES}
    hp_tr = {md: H["train"][md] / H["train"][md].sum(1, keepdims=True) for md in MODES}
    _, _, rule = ai.fit_pool(ai.smooth(H["train"]["A"]), ai.smooth(H["train"]["V"]), hp_tr["AV"])
    cA, cV = preds["zero-shot + calibration"]["A"], preds["zero-shot + calibration"]["V"]
    preds["training-free (cal A, cal V → human rule)"] = {
        "A": cA, "V": cV, "AV": ai.pool_predict(np.clip(cA, 1e-4, 1), np.clip(cV, 1e-4, 1), rule.x)}
    for k, m in ft.items():
        preds[f"fine-tuned: {k}"] = {md: get(m, test, md) for md in MODES}

    L = [f"# Fine-tuning test: Qwen2.5-Omni-7B, CREMA-D test actors ({len(test)} clips, {B.G} actors)", "",
         "Log-likelihood of human votes (bits per vote, higher is better); 95% intervals: cluster bootstrap over test actors. "
         "Calibration and the human rule are fitted on the 62 training actors only.", "",
         "| Predictor | A | V | AV | JSD gap above noise ceiling (AV) |", "|---|---|---|---|---|"]
    LL = {}
    for name, p in preds.items():
        LL[name] = {md: ll(H["test"][md], p[md]) for md in MODES}
        sh_h, sh_m, _, _ = split_half(p["AV"], H["test"]["AV"].astype(int), reps=10)
        L.append(f"| {name} | " + " | ".join(ai.f(B.ci_mean(LL[name][md])) for md in MODES)
                 + f" | {ai.f(B.ci_mean(sh_m - sh_h), 3)} |")
    nAV = H["test"]["AV"].sum(1)
    loo = (H["test"]["AV"] * np.log2(np.maximum(H["test"]["AV"] - 1 + 0.5, 1e-9) / (nAV[:, None] - 1 + 3))).sum(1) / nAV
    L.append(f"| one human rater predicted from the others | — | — | {ai.f(B.ci_mean(loo))} | — |")

    L += ["", "## Pre-registered criterion (AV log-likelihood differences, perception-only run)", ""]
    pk = [k for k in ft if k.startswith("percep")]
    for k in (pk or list(ft)):
        name = f"fine-tuned: {k}"
        d_zs = B.ci_mean(LL[name]["AV"] - LL["zero-shot"]["AV"])
        d_cal = B.ci_mean(LL[name]["AV"] - LL["zero-shot + calibration"]["AV"])
        d_tf = B.ci_mean(LL[name]["AV"] - LL["training-free (cal A, cal V → human rule)"]["AV"])
        met = d_zs[1] > 0 and d_cal[1] > 0
        L += [f"- **{k}** − zero-shot: {ai.f(d_zs)}; − zero-shot + calibration: {ai.f(d_cal)}; "
              f"− training-free method: {ai.f(d_tf)} → criterion **{'met' if met else 'not met'}**"]
    for k in ft:
        if k.startswith("all"):
            for kp in pk:
                L.append(f"- {kp} − {k} (AV; how much of the all-versions gain perception-only captures): "
                         f"{ai.f(B.ci_mean(LL[f'fine-tuned: {kp}']['AV'] - LL[f'fine-tuned: {k}']['AV']))}")
    L.append("")

    # combination after fine-tuning: AV gain and integration discrepancy (human rule fitted on training actors)
    L += ["## Combination after fine-tuning (test actors)", "",
          "| Predictor | AV-gain share (matched votes) | JSD(AV, human rule on own A, V) |", "|---|---|---|"]
    hp = {md: H["test"][md] / H["test"][md].sum(1, keepdims=True) for md in MODES}
    n = {md: H["test"][md].sum(1).astype(int) for md in MODES}
    rng = np.random.default_rng(0)
    def gshare(p):
        out = np.zeros(len(test))
        for _ in range(5):
            c = {md: rng.multinomial(n[md], np.clip(p[md], 0, 1) / np.clip(p[md], 0, 1).sum(1, keepdims=True)) / n[md][:, None] for md in MODES}
            out += (np.minimum(ai.H(c["A"]), ai.H(c["V"])) - ai.H(c["AV"]) > 0) / 5
        return out
    L.append(f"| humans | {ai.f(B.ci_mean(np.minimum(ai.H(hp['A']), ai.H(hp['V'])) - ai.H(hp['AV']) > 0))} | "
             f"{ai.f(B.ci_mean(ai.jsd(hp['AV'], ai.pool_predict(ai.smooth(H['test']['A']), ai.smooth(H['test']['V']), rule.x))), 3)} |")
    for name in ["zero-shot"] + [f"fine-tuned: {k}" for k in ft]:
        p = preds[name]
        disc = ai.jsd(p["AV"], ai.pool_predict(np.clip(p["A"], 1e-4, 1), np.clip(p["V"], 1e-4, 1), rule.x))
        L.append(f"| {name} | {ai.f(B.ci_mean(gshare(p)))} | {ai.f(B.ci_mean(disc), 3)} |")
    L.append("")

    # EmotionTalk transfer (6 shared emotions)
    if a.et_zs:
        ev = pd.read_csv(DATA / "emotiontalk_votes.csv")
        ezs = model_probs([a.et_zs], ET6)
        eft = {k: model_probs([v], ET6) for k, v in (s.split("=", 1) for s in a.et_ft)}
        clips = sorted(set(ezs.index.get_level_values(0)))
        for m in eft.values():
            clips = [c for c in clips if c in set(m.index.get_level_values(0))]
        ev = ev.set_index(["clip", "mode"])
        groups_et = np.array(["_".join(c.split("_")[:2]) for c in clips])
        Be = ai.Boot(groups_et, 2000)
        L += [f"## EmotionTalk zero-shot transfer (6 shared emotions; Surprise votes removed; {len(clips)} clips, {Be.G} dialogues)", "",
              "| Model | T | A | V | AV |", "|---|---|---|---|---|"]
        res = {}
        for name, m in [("zero-shot", ezs)] + [(f"fine-tuned: {k}", v) for k, v in eft.items()]:
            res[name] = {}
            for md in ["T", "A", "V", "AV"]:
                c = ev.xs(md, level="mode").loc[clips, ET6].to_numpy().astype(float)
                keep = c.sum(1) > 0
                v = np.full(len(clips), np.nan)
                v[keep] = ll(c[keep], get(m, clips, md)[keep])
                res[name][md] = v
            L.append(f"| {name} | " + " | ".join(ai.f(Be.ci_mean(np.nan_to_num(res[name][md], nan=np.nanmean(res[name][md])))) for md in ["T", "A", "V", "AV"]) + " |")
        for name in res:
            if name != "zero-shot":
                L.append(f"\n{name} − zero-shot, AV: {ai.f(Be.ci_mean(np.nan_to_num(res[name]['AV'] - res['zero-shot']['AV'])))}")
        L.append("\nClips whose only votes were Surprise are left out of that mode's average.")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
