"""Conflicting cues for any model on CREMA-D or RAVDESS (round 4; checks pre-registered P1a/P1b). CPU.

For each dubbed pair (face of one clip, voice of another; same actor and sentence) the share of AV answers whose top
emotion is the face's emotion, for: the model; the human pooling rule (log-linear, fitted on all of the dataset's
people) applied to the model's own A answer of the voice clip and V answer of the face clip (main run); and the same
rule applied to people's A and V votes of the two source clips. 95% intervals: cluster bootstrap over actors.

  python analyze_conflict.py --dataset ravdess --pairs-run ../results/persp/qwen25_pairs_ravdess.csv \
      --base ../results/qwen25_ravdess.csv --model-name Qwen2.5-Omni --out ../results/conflict_qwen25_ravdess.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_finetune import model_probs

D = Path(__file__).parent.parent / "data"
CFG = {"crema": dict(votes="human_votes.csv", pairs="conflict_pairs.csv", codes=list("ADFHNS"),
                     emo=["ANG", "DIS", "FEA", "HAP", "NEU", "SAD"]),
       "ravdess": dict(votes="ravdess_votes.csv", pairs="conflict_pairs_ravdess.csv",
                       codes=["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"],
                       emo=["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"])}


def jsd_bits(p, q):
    p, q = np.clip(p, 1e-12, 1), np.clip(q, 1e-12, 1)
    m = (p + q) / 2
    return 0.5 * (p * np.log2(p / m)).sum(1) + 0.5 * (q * np.log2(q / m)).sum(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=list(CFG), required=True)
    ap.add_argument("--pairs-run", type=Path, required=True)
    ap.add_argument("--base", nargs="+", type=Path, required=True)
    ap.add_argument("--model-name", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    c = CFG[a.dataset]
    codes, emo = c["codes"], c["emo"]
    votes = pd.read_csv(D / c["votes"])
    votes = votes[votes["clip"] != "1064_IEO_DIS_MD"]
    hv = votes.set_index(["clip", "mode"])[codes]
    hum = lambda clips, md: hv.xs(md, level="mode").loc[clips].to_numpy(float)
    allc = sorted(set(votes["clip"]))
    H = {md: hum(allc, md) for md in ["A", "V", "AV"]}
    _, _, rule = ai.fit_pool(ai.smooth(H["A"]), ai.smooth(H["V"]), H["AV"] / H["AV"].sum(1, keepdims=True))
    base = model_probs(a.base, codes)
    run = model_probs([a.pairs_run], codes).xs("AV", level="mode")
    pr = pd.read_csv(D / c["pairs"])
    pr = pr[pr["pair"].isin(run.index)]
    L = [f"# Conflicting cues: {a.model_name}, {a.dataset}", "",
         "Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.", ""]
    rows = []
    for kind, g in pr.groupby("kind"):
        items, vc, fc = g["pair"].tolist(), g["voice_clip"].tolist(), g["face_clip"].tolist()
        B = ai.Boot(g["actor"].astype(str).to_numpy(), 1000)
        model = run.loc[items].to_numpy()
        own = ai.pool_predict(np.clip(base.xs("A", level="mode").loc[vc].to_numpy(), 1e-4, 1),
                              np.clip(base.xs("V", level="mode").loc[fc].to_numpy(), 1e-4, 1), rule.x)
        people = ai.pool_predict(ai.smooth(hum(vc, "A")), ai.smooth(hum(fc, "V")), rule.x)
        ve = g["voice_emotion"].map({e: i for i, e in enumerate(emo)}).to_numpy()
        fe = g["face_emotion"].map({e: i for i, e in enumerate(emo)}).to_numpy()
        L += [f"## {kind} ({len(items)} pairs)", "", "| Who | voice's emotion wins | face's emotion wins |", "|---|---|---|"]
        for who, p in [("model", model), ("human rule on the model's own", own), ("human rule on people's votes", people)]:
            t = p.argmax(1)
            fw, vw = B.ci_mean(t == fe), B.ci_mean(t == ve)
            L.append(f"| {who} | {ai.f(vw)} | {ai.f(fw)} |")
            rows.append(dict(model=a.model_name, dataset=a.dataset, kind=kind, who=who, face=fw[0], face_lo=fw[1],
                             face_hi=fw[2], voice=vw[0]))
        # Per-pair agreement (beyond the aggregate face share): does the model's top emotion match the rule's top
        # emotion on the same pair? Baseline: the rule's predictions shuffled across pairs of the same actor.
        tm = model.argmax(1)
        act = g["actor"].astype(str).to_numpy()
        rng = np.random.default_rng(0)
        perm = np.arange(len(tm))
        for a_ in np.unique(act):
            i_ = np.where(act == a_)[0]
            perm[i_] = rng.permutation(i_)
        L += ["", "Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon "
              "divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:", "",
              "| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |", "|---|---|---|---|"]
        for who, p in [("the model's own cues", own), ("people's votes", people)]:
            agree, base_ = B.ci_mean(tm == p.argmax(1)), B.ci_mean(tm == p[perm].argmax(1))
            jsd = B.ci_mean(ai.jsd(model, p) if hasattr(ai, "jsd") else jsd_bits(model, p))
            L.append(f"| {who} | {ai.f(agree)} | {ai.f(base_)} | {ai.f(jsd)} |")
            rows.append(dict(model=a.model_name, dataset=a.dataset, kind=kind, who=f"agree: rule on {who}", face=agree[0],
                             face_lo=agree[1], face_hi=agree[2], voice=base_[0]))
        L.append("")
    d = pd.DataFrame(rows)
    cf = d[(d["kind"] == "conflict") & ~d["who"].str.startswith("agree")].set_index("who")
    if len(cf):
        diff_own = abs(cf.loc["model", "face"] - cf.loc["human rule on the model's own", "face"])
        diff_people = cf.loc["human rule on people's votes", "face"] - cf.loc["model", "face"]
        L += [f"P1a (|model − rule on own cues| face share ≤ 0.06): {diff_own:.3f} -> {'MET' if diff_own <= 0.06 else 'NOT MET'}",
              f"P1b (rule on people − model ≥ 0.15): {diff_people:.3f} -> {'MET' if diff_people >= 0.15 else 'NOT MET'}"]
    a.out.write_text("\n".join(L) + "\n")
    d.to_csv(a.out.with_suffix(".csv"), index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
