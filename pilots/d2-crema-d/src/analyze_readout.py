"""Where does the single-cue judgement fail? (CPU, existing features and answers; CREMA-D and RAVDESS, 4 models)

Part 1, fusion headroom (answers the objection that a small combination gap is guaranteed when single cues are weak):
  H   = human rule on people's A, V votes                      (people's cues, people's rule)
  R   = human rule on the model's calibrated A, V answers       (model's cues, people's rule)
  R*  = the best combiner of the model's own A, V answers for people's AV votes: a 16-unit network a per-emotion
        log-linear rule and a plain log-linear rule, fitted on people's AV votes (5-fold cross-fitting over actors); the better one per cell is kept
  M   = the model's calibrated AV answer
  If H - R* is large, no way of fusing these cues reaches people: the gap is in the cues. R* - M is the fusion
  headroom left to the model, given its own cues.

Part 2, read-out (per condition A, V, AV; fixed actor splits as in analyze_probe.py):
  answer, calibrated      temperature + per-emotion bias on the model's answer (K parameters)
  answer, matrix-scaled   a full linear map from the answer's log-probabilities to people's votes (K x K + K; L2 chosen
                          on validation actors): the most a linear re-mapping of the answer can recover
  probe, final layer      softmax regression on the final-layer state at the answer position (256 PCs)
  probe, encoder          the same on mean-pooled encoder features (audio for A, vision for V)
  The model's own answer is a linear function of the final-layer state (output head + softmax over the letters). If the
  probe on that state beats even the matrix-scaled answer, the state carries information about people's votes that
  the model's mapping to its answer discards: information is lost at the read-out.
  95% intervals: cluster bootstrap over test actors (CREMA-D 19, RAVDESS 6).

Run:  python analyze_readout.py --out ../results/analysis_readout.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_decomposition import calibrate_crossfit
import analyze_decomposition_flex as fx
from analyze_extra import NAME, RES, RUNS, VOTES
from analyze_finetune import model_probs
from analyze_probe import LAMBDAS, Prep, fit_softmax, predict
from training_free import calib_apply, calib_fit, ll

SCR = Path("/tmp/claude-0/s/218829664381/scratchpad")
FEATS = {("Qwen2.5-Omni", "crema"): SCR / "rx/x/feats/qwen25_crema"}
for k, m in [("Qwen2.5-Omni", "qwen25"), ("MiniCPM-o 4.5", "minicpm45"), ("MiniCPM-o 2.6", "minicpm26"),
             ("Baichuan-Omni-1.5", "baichuan")]:
    for ds in ["crema", "ravdess"]:
        FEATS.setdefault((k, ds), SCR / f"r4dl/x/feats/{m}_{ds}")
CODES = {"crema": list("ADFHNS"), "ravdess": ["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"]}
clip4 = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)
DATA = RES.parent / "data"


# ---------------------------------------------------------------- part 1
def headroom(ds, files):
    clips, model, human, groups, _, _ = ai.load(ds, [RES / f for f in files], VOTES[ds], "standard")
    g, u = pd.factorize(groups)
    folds = np.random.default_rng(1).permutation(len(u)) % 5
    cal = calibrate_crossfit(g, folds, model, human)
    hp = human["AV"] / human["AV"].sum(1, keepdims=True)
    hA, hV = ai.smooth(human["A"]), ai.smooth(human["V"])
    mA, mV = clip4(cal["A"]), clip4(cal["V"])
    H = ll(human["AV"], ai.crossfit(g, folds, (hA, hV, hp), (hA, hV)))
    R = ll(human["AV"], ai.crossfit(g, folds, (hA, hV, hp), (mA, mV)))
    M = ll(human["AV"], cal["AV"])
    best = {}
    for name in fx.FAMILIES:  # each combiner fitted directly on the model's cues -> people's AV votes
        pred = fx.crossfit(name, g, folds, (mA, mV, hp), (mA, mV))
        best[name] = ll(human["AV"], pred)
    kb = max(best, key=lambda k: best[k].mean())
    Rs = best[kb]
    B = ai.Boot(groups, 1000)
    return dict(H=H.mean(), R=R.mean(), Rs=Rs.mean(), M=M.mean(), which=kb, gap=B.ci_mean(H - M),
                cue=B.ci_mean(H - Rs), head=B.ci_mean(Rs - M), share=(H - Rs).mean() / (H - M).mean())


# ---------------------------------------------------------------- part 2
def splits(ds, clips):
    if ds == "crema":
        votes = pd.read_csv(DATA / "human_votes.csv")
        sp = votes.drop_duplicates("clip").set_index("clip")["actor"].map(
            pd.read_csv(DATA / "actor_split.csv").set_index("actor")["split"])
        actor = votes.drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    else:
        votes = pd.read_csv(DATA / "ravdess_votes.csv")
        a = votes.drop_duplicates("clip").set_index("clip")["actor"]
        sp = pd.Series(np.select([a <= 16, a <= 18], ["train", "val"], "test"), index=a.index)
        actor = a.astype(str)
    return sp.reindex(clips).to_numpy(), actor.reindex(clips).to_numpy()


def fit_best(Xtr, Ttr, Xva, Hva):
    return max(LAMBDAS, key=lambda lam: ll(Hva, predict(Xva, *fit_softmax(Xtr, Ttr, lam))).mean())


def readout(name, ds, files):
    codes = CODES[ds]
    zs = model_probs([RES / f for f in files], codes)
    hv = pd.read_csv(VOTES[ds]).set_index(["clip", "mode"])[codes]
    out = {}
    for md in ai.MODES:
        z = np.load(FEATS[(name, ds)] / f"feats_{md}.npz", allow_pickle=True)
        clips = np.array([str(c) for c in z["clip"]])
        H = hv.xs(md, level="mode").reindex(clips).to_numpy(float)
        ok = (np.nan_to_num(H).sum(1) > 0) & np.array([(c, md) in zs.index for c in clips])
        sp, actor = splits(ds, clips)
        idx = {s: np.where(ok & (sp == s))[0] for s in ["train", "val", "test"]}
        T = H / np.maximum(np.nan_to_num(H).sum(1, keepdims=True), 1)
        P = zs.xs(md, level="mode").reindex(clips).to_numpy()
        tr, va, te = idx["train"], idx["val"], idx["test"]
        rows = {"answer, calibrated": calib_apply(P[te], calib_fit(P[tr], H[tr]))}
        L = np.log(clip4(P))
        mu, sd = L[tr].mean(0), L[tr].std(0) + 1e-6
        Ls = (L - mu) / sd
        lam = fit_best(Ls[tr], T[tr], Ls[va], H[va])
        rows["answer, matrix-scaled"] = predict(Ls[te], *fit_softmax(Ls[tr], T[tr], lam))
        last = sorted([k for k in z.files if k.startswith("h")], key=lambda k: int(k[1:]))[-1]
        enc = {"A": "audio", "V": "visual"}.get(md)
        for lab, key in [("probe, encoder", enc), ("probe, final layer", last)]:
            if key is None or key not in z.files:
                continue
            X = z[key].astype(np.float64)
            prep = Prep(X[tr])
            Xtr, Xva, Xte = prep(X[tr]), prep(X[va]), prep(X[te])
            lam = fit_best(Xtr, T[tr], Xva, H[va])
            rows[lab] = predict(Xte, *fit_softmax(Xtr, T[tr], lam))
        B = ai.Boot(actor[te], 1000)
        sc = {k: ll(H[te], v) for k, v in rows.items()}
        out[md] = dict(n=len(te), sc={k: v.mean() for k, v in sc.items()},
                       loss=B.ci_mean(sc["probe, final layer"] - sc["answer, matrix-scaled"]),
                       mat=B.ci_mean(sc["answer, matrix-scaled"] - sc["answer, calibrated"]),
                       enc=B.ci_mean(sc["probe, encoder"] - sc["answer, matrix-scaled"]) if "probe, encoder" in sc else None)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RES / "analysis_readout.md")
    ap.add_argument("--part", choices=["1", "2", "both"], default="both")
    a = ap.parse_args()
    cells = {k: v for k, v in RUNS.items() if k[1] != "et"}
    L = ["# Where the single-cue judgement fails (calibrated answers; bits per vote)", ""]
    if a.part in ("1", "both"):
        L += ["## Part 1. Fusion headroom: the best combiner of the model's own cues", "",
              "| Model | Dataset | H | R (human rule) | R* (best combiner) | M | gap H−M | cue gap H−R* | fusion headroom R*−M | cue share |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for (m, ds), files in cells.items():
            r = headroom(ds, files)
            L.append(f"| {m} | {NAME[ds]} | {r['H']:.2f} | {r['R']:.2f} | {r['Rs']:.2f} ({r['which']}) | {r['M']:.2f} | "
                     f"{ai.f(r['gap'])} | {ai.f(r['cue'])} | {ai.f(r['head'])} | {r['share']:.0%} |")
            print(L[-1], flush=True)
        L.append("")
    if a.part in ("2", "both"):
        L += ["## Part 2. Read-out: the answer vs. a probe on the state it is computed from", "",
              "| Model | Dataset | cond. | n test | answer cal. | answer matrix-scaled | probe encoder | probe final layer | "
              "final-layer probe − matrix-scaled answer | encoder probe − matrix-scaled answer |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for (m, ds), files in cells.items():
            for md, r in readout(m, ds, files).items():
                s = r["sc"]
                L.append(f"| {m} | {NAME[ds]} | {md} | {r['n']} | {s['answer, calibrated']:.2f} | {s['answer, matrix-scaled']:.2f} | "
                         f"{s.get('probe, encoder', float('nan')):.2f} | {s['probe, final layer']:.2f} | {ai.f(r['loss'])} | "
                         f"{ai.f(r['enc']) if r['enc'] is not None else '—'} |")
                print(L[-1], flush=True)
    a.out.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
