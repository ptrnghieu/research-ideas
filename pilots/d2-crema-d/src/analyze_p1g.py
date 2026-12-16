"""Round 4, P1g (pre-registered direction test): does AV-only fine-tuning improve the single-cue judgements as much as
single-cue fine-tuning improves the AV judgement? CPU, Qwen2.5-Omni-7B, CREMA-D, 19 test actors.

Gains are log-likelihood of human votes (bits per vote) over zero-shot + calibration (calibration fitted on the 62
training actors), with 95% cluster-bootstrap intervals over test actors.
Decision (pilots/2026-12-16-d2-round4-preregistration.md):
  A and V gains of the AV-only adapter each >= 0.30 bits -> symmetric transfer (single-cue training is not specifically
  about perception);  each < 0.15 bits -> directional (supports the perception account);  otherwise partial.
Reference: the single-cue (perception-only) adapters improve AV by +0.34 to +0.37 bits over calibration.

  python analyze_p1g.py --av ../results/finetune/ft_av_s0_crema_test.csv --out ../results/finetune/analysis_p1g.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_finetune import CODES6, MODES, get, model_probs
from training_free import calib_apply, calib_fit, ll

HERE = Path(__file__).parent
DATA, RES = HERE.parent / "data", HERE.parent / "results"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--av", type=Path, required=True, help="run_probe output of the AV-only adapter on the test clips")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    votes = pd.read_csv(DATA / "human_votes.csv")
    votes["split"] = votes["actor"].map(pd.read_csv(DATA / "actor_split.csv").set_index("actor")["split"])
    runs = {"AV-only (seed 0)": a.av}
    runs.update({f"perception-only s{s}": RES / "finetune" / f"ft_percep_s{s}_crema_test.csv" for s in range(3)})
    runs.update({f"all conditions s{s}": RES / "finetune" / f"ft_all_s{s}_crema_test.csv" for s in range(3)})
    ft = {k: model_probs([v], CODES6) for k, v in runs.items()}
    test = sorted(set(votes.loc[votes["split"] == "test", "clip"]) - {"1064_IEO_DIS_MD"})
    for m in ft.values():
        test = [c for c in test if all((c, md) in m.index for md in MODES)]
    train = sorted(set(votes.loc[votes["split"] == "train", "clip"]) - {"1064_IEO_DIS_MD"})
    hv = votes.set_index(["clip", "mode"])[CODES6]
    H = {s: {md: hv.xs(md, level="mode").loc[cl].to_numpy().astype(float) for md in MODES}
         for s, cl in [("train", train), ("test", test)]}
    zs = model_probs([RES / "qwen25omni_full_part1.csv", RES / "qwen25omni_full_part2.csv"], CODES6)
    cal = {md: calib_apply(get(zs, test, md), calib_fit(get(zs, train, md), H["train"][md])) for md in MODES}
    B = ai.Boot(votes.drop_duplicates("clip").set_index("clip").loc[test, "actor"].astype(str).to_numpy(), 2000)
    ref = {md: ll(H["test"][md], cal[md]) for md in MODES}
    L = [f"# P1g: direction of transfer (Qwen2.5-Omni-7B, CREMA-D, {len(test)} test clips, {B.G} actors)", "",
         "Gain over zero-shot + calibration (bits per vote); 95% intervals: cluster bootstrap over test actors.", "",
         "| Adapter (trained on) | A | V | AV |", "|---|---|---|---|"]
    gains = {}
    for name, m in ft.items():
        g = {md: B.ci_mean(ll(H["test"][md], get(m, test, md)) - ref[md]) for md in MODES}
        gains[name] = g
        L.append(f"| {name} | " + " | ".join(ai.f(g[md]) for md in MODES) + " |")
    gA, gV = gains["AV-only (seed 0)"]["A"][0], gains["AV-only (seed 0)"]["V"][0]
    verdict = ("SYMMETRIC (single-cue training is not specifically about perception)" if gA >= 0.30 and gV >= 0.30 else
               "DIRECTIONAL (supports the perception account)" if gA < 0.15 and gV < 0.15 else "PARTIAL")
    L += ["", f"P1g: AV-only adapter gains on A = {gA:+.2f}, on V = {gV:+.2f} bits -> **{verdict}**"]
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
