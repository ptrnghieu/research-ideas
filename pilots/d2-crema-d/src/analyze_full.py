"""Full-run analysis: Qwen2.5-Omni-7B vs. CREMA-D human vote spreads, all clips.

Same metrics as analyze.py, written with whole-array maths so it runs on ~7,400 clips.
95% intervals use a **cluster bootstrap over actors** (91 actors; each actor appears in ~80
clips, and clips by the same actor are not independent).

Conditions: standard prompt, cue prompt ("ignore the words..."), and each of them calibrated
with the model's answers to content-free input (silence / grey video).

Run:  python analyze_full.py --runs ../results/qwen25omni_full_part1.csv ../results/qwen25omni_full_part2.csv \
          --votes ../data/human_votes.csv --out ../results/analysis_full.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

EMOS = list("ADFHNS")
NAMES = ["Anger", "Disgust", "Fear", "Happy", "Neutral", "Sad"]
INTENDED = dict(zip(["ANG", "DIS", "FEA", "HAP", "NEU", "SAD"], range(6)))
MODES = ["A", "V", "AV"]
P = [f"p_{e}" for e in EMOS]
FLOOR = 1e-3
EXCLUDE = {"1064_IEO_DIS_MD": "61.8 s long (typical clips are 2-3 s); ran out of GPU memory in V and AV"}
rng = np.random.default_rng(0)


# ------------------------------------------------------------------ basic maths
def H(p):
    p = np.asarray(p, float)
    return -np.where(p > 0, p * np.log2(np.where(p > 0, p, 1)), 0).sum(-1)


def jsd(p, q):
    m = (p + q) / 2
    kl = lambda a, b: np.where(a > 0, a * np.log2(np.where(a > 0, a, 1) / np.where(b > 0, b, 1)), 0).sum(-1)
    return (kl(p, m) + kl(q, m)) / 2


def matched_entropy(pm, n, reps=100):
    """Mean plug-in entropy of n votes drawn from the model's spread (same noise as humans)."""
    draws = rng.multinomial(n[None, :], pm[None, :, :], size=(reps, len(n)))
    return H(draws / n[None, :, None]).mean(0)


def split_half(pm, counts, reps=20):
    """Per clip: mean JSD between two random halves of the raters (ceiling), mean JSD between a
    model sample of the same size and one half, and the two half-entropies (for a reliability check)."""
    N, K = counts.shape
    n = counts.sum(1)
    sh_h, sh_m = np.zeros(N), np.zeros(N)
    h1_all, h2_all = np.zeros((reps, N)), np.zeros((reps, N))
    for nv in np.unique(n):
        idx = np.where(n == nv)[0]
        votes = np.stack([np.repeat(np.arange(K), c) for c in counts[idx]])  # (G, nv)
        k = nv // 2
        for r in range(reps):
            perm = np.argsort(rng.random(votes.shape), axis=1)
            v = np.take_along_axis(votes, perm, 1)
            h1 = np.eye(K)[v[:, :k]].sum(1) / k
            h2 = np.eye(K)[v[:, k:2 * k]].sum(1) / k
            ms = rng.multinomial(k, pm[idx]) / k
            sh_h[idx] += jsd(h1, h2) / reps
            sh_m[idx] += jsd(ms, h2) / reps
            h1_all[r, idx], h2_all[r, idx] = H(h1), H(h2)
    return sh_h, sh_m, h1_all, h2_all


# ------------------------------------------------------------------ cluster bootstrap
class Boot:
    def __init__(self, actors, reps=2000):
        self.codes, uniq = pd.factorize(actors)
        self.A = len(uniq)
        self.w = rng.multinomial(self.A, np.full(self.A, 1 / self.A), size=reps)  # (reps, A)

    def ci(self, x):
        x = np.asarray(x, float)
        s = np.bincount(self.codes, weights=x, minlength=self.A)
        c = np.bincount(self.codes, minlength=self.A)
        b = (self.w @ s) / (self.w @ c)
        return x.mean(), np.percentile(b, 2.5), np.percentile(b, 97.5)


def f(t, d=2):
    return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"


# ------------------------------------------------------------------ main
ET_CODES = ["angry", "disgusted", "fearful", "happy", "neutral", "sad", "surprised"]
ET_NAMES = ["Anger", "Disgust", "Fear", "Happy", "Neutral", "Sad", "Surprise"]
RAV_CODES = ["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"]
RAV_NAMES = ["Neutral", "Calm", "Happy", "Sad", "Anger", "Fear", "Surprise", "Disgust"]


def main():
    global EMOS, NAMES, P, EXCLUDE
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", type=Path, required=True)
    ap.add_argument("--votes", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--dataset", choices=["crema", "et", "ravdess"], default="crema")
    ap.add_argument("--model-name", default="Qwen2.5-Omni-7B")
    a = ap.parse_args()
    ET, RAV = a.dataset == "et", a.dataset == "ravdess"
    if RAV:  # RAVDESS speech: 8 emotions, labels = acted emotion, clusters = actors (24), intensity normal / strong
        EMOS, NAMES, EXCLUDE = RAV_CODES, RAV_NAMES, {}
        P = [f"p_{e}" for e in EMOS]
    if ET:  # EmotionTalk: 7 emotions, labels = final AV label, clusters = speakers, extra text-only mode
        EMOS, NAMES, EXCLUDE = ET_CODES, ET_NAMES, {}
        P = [f"p_{e}" for e in EMOS]
    K = len(EMOS)
    NEUT = NAMES.index("Neutral")
    UNIT = "dialogues" if ET else "actors"
    LABEL = "final AV label (annotators' aggregate)" if ET else "acted emotion"

    d = pd.concat([pd.read_csv(r, keep_default_na=False) for r in a.runs])
    for col in P:
        d[col] = d[col].astype(float)
    votes = pd.read_csv(a.votes)
    if ET:
        done = set(d.loc[d["item"] != "NULL", "item"])
        clips = sorted(set(votes["clip"]) & done)
        meta = votes[votes["mode"] == "AV"].set_index("clip").loc[clips]
        # resample over dialogues (84 in the test split); the split has only 4 speakers, too few to resample
        actors = np.array(["_".join(c.split("_")[:2]) for c in clips])
        intended = meta["final"].map({c: i for i, c in enumerate(EMOS)}).to_numpy()
        level = None
    else:
        clips = sorted(set(votes["clip"]) - set(EXCLUDE))
        meta = votes.drop_duplicates("clip").set_index("clip").loc[clips]
        if RAV:
            actors, intended = meta["actor"].astype(str).to_numpy(), meta["emotion"].map({c: i for i, c in enumerate(EMOS)}).to_numpy()
            level = meta["intensity"].to_numpy()
        else:
            actors, intended = meta["actor"].to_numpy(), meta["emotion"].map(INTENDED).to_numpy()
            level = meta["level"].to_numpy()
    B = Boot(actors)

    human = {m: votes[votes["mode"] == m].set_index("clip").loc[clips, EMOS].to_numpy().astype(float) for m in MODES}
    nvotes = {m: human[m].sum(1).astype(int) for m in MODES}
    hum = {m: human[m] / nvotes[m][:, None] for m in MODES}
    base = {}
    for m in MODES:  # base rates from all other clips
        tot = human[m].sum(0)
        q = tot[None, :] - human[m]
        base[m] = q / q.sum(1, keepdims=True)

    def model(cond):
        x = d[(d["condition"] == cond) & (d["item"] != "NULL")].groupby(["item", "mode"])[P].mean()
        out = {m: x.xs(m, level="mode").loc[clips, P].to_numpy().astype(np.float64) for m in MODES}
        return {m: v / v.sum(1, keepdims=True) for m, v in out.items()}  # float16 runs can sum to 1 + 1e-7

    def prior(cond):
        x = d[(d["condition"] == cond) & (d["item"] == "NULL")].groupby("mode")[P].mean()
        return {m: (x.loc[m] / x.loc[m].sum()).to_numpy() for m in MODES}

    def calibrate(pm, pr):
        out = {}
        for m in MODES:
            q = pm[m] / np.maximum(pr[m], 1e-6)
            out[m] = q / q.sum(1, keepdims=True)
        return out

    std = model("standard")
    conds = {"standard": std, "standard, calibrated": calibrate(std, prior("null"))}
    try:  # the cue prompt may cover only a subset (newer models: 600 clips); then it is analysed separately
        cue = model("cue")
        conds.update({"cue": cue, "cue, calibrated": calibrate(cue, prior("null_cue"))})
    except KeyError:
        print("cue prompt not available for all clips: analysing the standard prompt only")

    # ---------------- per-clip metrics
    R = {}
    for name, pm in conds.items():
        r = {}
        for m in MODES:
            c, n = human[m], nvotes[m]
            sh_h, sh_m, h1, h2 = split_half(pm[m], c.astype(int))
            r[m] = dict(p=pm[m], H=H(pm[m]), Hm=matched_entropy(pm[m], n),
                        ll=(c * np.log2(np.maximum(pm[m], FLOOR))).sum(1) / n,
                        sh_h=sh_h, sh_m=sh_m, h1=h1, h2=h2, top=pm[m].argmax(1))
        R[name] = r
    Hh = {m: H(hum[m]) for m in MODES}
    ll_base = {m: (human[m] * np.log2(base[m])).sum(1) / nvotes[m] for m in MODES}
    ll_loo = {m: (human[m] * np.log2(np.maximum(human[m] - 1 + 0.5, 1e-9) / (nvotes[m][:, None] - 1 + 0.5 * K))).sum(1) / nvotes[m]
              for m in MODES}
    closer_h = jsd(hum["AV"], hum["V"]) < jsd(hum["AV"], hum["A"])

    L = [f"# Full-run analysis: {a.model_name} vs. {'EmotionTalk (test split)' if ET else ('RAVDESS speech' if RAV else 'CREMA-D')} humans "
         f"({len(clips)} clips, {B.A} {UNIT})", "",
         f"Means over clips; 95% intervals from a cluster bootstrap over {UNIT}. Entropy in bits "
         f"(max {np.log2(K):.3f}). One option order per clip (order 1). "
         + ("Excluded: " + "; ".join(f"`{k}` ({v})" for k, v in EXCLUDE.items()) + "." if EXCLUDE else "")
         + (f" Humans: {int(np.median(nvotes['AV']))} annotators per clip and condition. **Caveat:** the test split has only "
            f"{len(set(meta['group'].astype(str) + '_' + meta['speaker'].astype(str)))} speakers; intervals cover clips and dialogues, "
            "not generalisation to new speakers." if ET else ""), ""]

    # ---------------- 1. pre-registered rules (standard prompt)
    s = R["standard"]
    drop_m = s["A"]["Hm"] - s["AV"]["Hm"]
    drop_h = Hh["A"] - Hh["AV"]
    closer_m = jsd(s["AV"]["p"], s["V"]["p"]) < jsd(s["AV"]["p"], s["A"]["p"])
    L += ["## 1. Pre-registered go / no-go rules (plan §4), standard prompt", "",
          "| Rule | Model | Humans | Model − humans | Met? |", "|---|---|---|---|---|"]
    order_m = " > ".join(sorted(MODES, key=lambda m: -s[m]["Hm"].mean()))
    order_h = " > ".join(sorted(MODES, key=lambda m: -Hh[m].mean()))
    L.append(f"| Entropy order across modes (matched sampling) | {order_m} | {order_h} | — | "
             f"**{'Yes' if order_m != order_h else 'No'}** |")
    dd = B.ci(drop_m - drop_h)
    L.append(f"| Entropy drop A → AV | {f(B.ci(drop_m))} | {f(B.ci(drop_h))} | {f(dd)} | **{'Yes' if dd[1] > 0 or dd[2] < 0 else 'No'}** |")
    gaps = {m: B.ci(s[m]["sh_m"] - s[m]["sh_h"]) for m in MODES}
    L.append("| JSD above the human noise ceiling | " + "; ".join(f"{m} {f(gaps[m])}" for m in MODES)
             + " | 0 by definition | — | " + ("Above in **all** modes (rule wanted some but not all)" if all(g[1] > 0 for g in gaps.values()) else "see values") + " |")
    cd = B.ci(closer_m.astype(float) - closer_h)
    L.append(f"| Cue reliance (AV closer to V than to A) | {f(B.ci(closer_m))} | {f(B.ci(closer_h))} | {f(cd)} | "
             f"**{'Yes' if cd[1] > 0 or cd[2] < 0 else 'No'}** |")
    L.append("")

    # ---------------- 2. main table by condition
    L += ["## 2. All conditions", "", "### 2a. Probability of Neutral", "", "| Condition | A | V | AV |", "|---|---|---|---|"]
    for name, r in R.items():
        L.append(f"| {name} | " + " | ".join(f(B.ci(r[m]['p'][:, NEUT])) for m in MODES) + " |")
    L.append("| humans | " + " | ".join(f(B.ci(hum[m][:, NEUT])) for m in MODES) + " |")

    L += ["", "### 2b. Spread (entropy, matched to the clip's number of raters)", "",
          "| Condition | A | V | AV | Drop A → AV | Drop, model − human |", "|---|---|---|---|---|---|"]
    for name, r in R.items():
        dm = r["A"]["Hm"] - r["AV"]["Hm"]
        L.append(f"| {name} | " + " | ".join(f(B.ci(r[m]['Hm'])) for m in MODES) + f" | {f(B.ci(dm))} | {f(B.ci(dm - drop_h))} |")
    L.append("| humans | " + " | ".join(f(B.ci(Hh[m])) for m in MODES) + f" | {f(B.ci(drop_h))} | — |")

    L += ["", "### 2c. Fit to the human votes", "", "Log-likelihood of the human votes (bits per vote; higher is better):", "",
          "| Predictor | A | V | AV |", "|---|---|---|---|"]
    for name, r in R.items():
        L.append(f"| {name} | " + " | ".join(f(B.ci(r[m]['ll'])) for m in MODES) + " |")
    L.append("| base rates from other clips | " + " | ".join(f(B.ci(ll_base[m])) for m in MODES) + " |")
    L.append("| one rater predicted from the others | " + " | ".join(f(B.ci(ll_loo[m])) for m in MODES) + " |")
    L.append(f"| uniform | {-np.log2(K):.2f} | {-np.log2(K):.2f} | {-np.log2(K):.2f} |")

    L += ["", "Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):", "",
          "| Condition | A | V | AV |", "|---|---|---|---|"]
    for name, r in R.items():
        L.append(f"| {name} | " + " | ".join(f(B.ci(r[m]['sh_m'] - r[m]['sh_h'])) for m in MODES) + " |")
    L.append("| (ceiling itself: half vs. half JSD) | " + " | ".join(f(B.ci(R['standard'][m]['sh_h'])) for m in MODES) + " |")

    L += ["", f"### 2d. Accuracy (top = {LABEL}) and agreement with the human majority", "",
          "| Condition | A | V | AV |", "|---|---|---|---|"]
    for name, r in R.items():
        L.append(f"| {name} | " + " | ".join(f"{np.mean(r[m]['top'] == intended):.2f} / {np.mean(r[m]['top'] == hum[m].argmax(1)):.2f}" for m in MODES) + " |")
    L.append("| humans (majority vote) | " + " | ".join(f"{np.mean(hum[m].argmax(1) == intended):.2f} / 1.00" for m in MODES) + " |")

    L += ["", "### 2e. Cue reliance (share of clips where AV is closer to V than to A)", "",
          "| Condition | Share | Model − humans |", "|---|---|---|"]
    for name, r in R.items():
        cm = jsd(r["AV"]["p"], r["V"]["p"]) < jsd(r["AV"]["p"], r["A"]["p"])
        L.append(f"| {name} | {f(B.ci(cm))} | {f(B.ci(cm.astype(float) - closer_h))} |")
    L.append(f"| humans | {f(B.ci(closer_h))} | — |")

    # ---------------- 3. same clips hard? (needs a reliability ceiling)
    L += ["", "## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)", "",
          "Human reliability = correlation between the entropies of two random rater halves, stepped up to the "
          "full rater count (Spearman–Brown). A model can't be expected to beat it.", "",
          "| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |", "|---|---|---|---|---|---|"]
    for m in MODES:
        h1, h2 = R["standard"][m]["h1"], R["standard"][m]["h2"]
        rel = np.mean([spearmanr(h1[i], h2[i])[0] for i in range(h1.shape[0])])
        rel = 2 * rel / (1 + rel)
        L.append(f"| {m} | {rel:.2f} | " + " | ".join(f"{spearmanr(R[c][m]['H'], Hh[m])[0]:.2f}" for c in R) + " |")

    # ---------------- 4. exploratory breakdowns
    L += ["", "## 4. Exploratory breakdowns (standard prompt)", "",
          f"### 4a. Probability given to the {LABEL}, by emotion", "",
          "| Label | Mode | Model | Humans |", "|---|---|---|---|"]
    for e in range(K):
        sel = intended == e
        for m in MODES:
            pm_e = R["standard"][m]["p"][sel, e]
            ph_e = hum[m][sel, e]
            L.append(f"| {NAMES[e]} | {m} | {pm_e.mean():.2f} | {ph_e.mean():.2f} |")
    if not ET:
        L += ["", "### 4b. By intensity level" + (" (normal / strong)" if RAV else " (sentence IEO only; other sentences are 'unspecified')"), "",
              "| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |",
              "|---|---|---|---|---|---|---|"]
    for lv in ([] if ET else (["normal", "strong"] if RAV else ["LO", "MD", "HI", "XX"])):
        sel = (level == lv) if RAV else (level == lv) & (meta["sentence"].to_numpy() == "IEO")
        for m in MODES:
            r = R["standard"][m]
            L.append(f"| {lv} | {sel.sum()} | {m} | {r['Hm'][sel].mean():.2f} | {Hh[m][sel].mean():.2f} | "
                     f"{r['p'][sel, NEUT].mean():.2f} | {hum[m][sel, NEUT].mean():.2f} |")
    L += ["", "### 4c. Average probability per emotion (all clips)", "",
          "| Mode | Who | " + " | ".join(NAMES) + " |", "|---|---|" + "---|" * K]
    for m in MODES:
        for who, p in [("model (standard)", R["standard"][m]["p"]), ("model (cue, calibrated)", R["cue, calibrated"][m]["p"] if "cue, calibrated" in R else None), ("humans", hum[m])]:
            if p is None:
                continue
            L.append(f"| {m} | {who} | " + " | ".join(f"{v:.2f}" for v in p.mean(0)) + " |")
    L.append("")

    # ---------------- 5. EmotionTalk only: the text-only condition
    if ET:
        hT = votes[votes["mode"] == "T"].set_index("clip").loc[clips, EMOS].to_numpy().astype(float)
        nT = hT.sum(1).astype(int)
        humT = hT / nT[:, None]
        xT = d[(d["condition"] == "standard") & (d["mode"] == "T")].groupby("item")[P].mean().loc[clips].to_numpy()
        xT = xT / xT.sum(1, keepdims=True)
        totT = hT.sum(0); qT = totT[None, :] - hT; baseT = qT / qT.sum(1, keepdims=True)
        L += ["## 5. Text only (transcript), standard prompt", "",
              "| Measure | Model | Humans / reference |", "|---|---|---|",
              f"| P(Neutral) | {f(B.ci(xT[:, 4]))} | {f(B.ci(humT[:, 4]))} |",
              f"| Entropy (model matched to {int(np.median(nT))} votes) | {f(B.ci(matched_entropy(xT, nT)))} | {f(B.ci(H(humT)))} |",
              f"| Log-likelihood of human votes | {f(B.ci((hT * np.log2(np.maximum(xT, FLOOR))).sum(1) / nT))} | base rates {f(B.ci((hT * np.log2(baseT)).sum(1) / nT))} |",
              f"| Agreement with human majority | {np.mean(xT.argmax(1) == humT.argmax(1)):.2f} | — |", ""]
        L += ["### 5b. Which single condition does the AV judgement resemble most? (share of clips, smallest JSD)", "",
              "| Who | closest to T (words) | closest to A (voice) | closest to V (face) |", "|---|---|---|---|"]
        for who, av, singles in [("humans", hum["AV"], [humT, hum["A"], hum["V"]]),
                                 ("model (standard)", R["standard"]["AV"]["p"], [xT, R["standard"]["A"]["p"], R["standard"]["V"]["p"]])]:
            dist = np.stack([jsd(av, s_) for s_ in singles], 1)
            near = dist.argmin(1)
            L.append(f"| {who} | " + " | ".join(f"{np.mean(near == j):.2f}" for j in range(3)) + " |")
        L.append("")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
