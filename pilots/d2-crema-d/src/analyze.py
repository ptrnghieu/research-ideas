"""Compare model emotion spreads with CREMA-D human vote spreads, per modality condition.

Follows the noise rules in the pilot plan:
  - only averages over clips, never single-clip claims;
  - matched sampling: draw as many "votes" from the model as the clip has human raters;
  - a proper scoring rule (log-likelihood of the real human votes under the model);
  - human noise ceilings (split-half);
  - 95% intervals from a bootstrap over clips (and over raters for human-side numbers).

Run:  python analyze.py --model ../results/qwen25omni_smoke50.csv --votes ../data/human_votes.csv \
                        --out ../results/analysis_smoke50.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

EMOS = list("ADFHNS")
NAMES = dict(zip(EMOS, ["Anger", "Disgust", "Fear", "Happy", "Neutral", "Sad"]))
INTENDED = dict(zip(["ANG", "DIS", "FEA", "HAP", "NEU", "SAD"], EMOS))
MODES = ["A", "V", "AV"]
FLOOR = 1e-3  # probability floor for log-likelihood (model probabilities can be ~0)
rng = np.random.default_rng(0)


def H(p, axis=-1):
    p = np.asarray(p, float)
    return -(np.where(p > 0, p * np.log2(np.where(p > 0, p, 1)), 0)).sum(axis)


def jsd(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    m = (p + q) / 2
    kl = lambda a, b: np.where(a > 0, a * np.log2(np.where(a > 0, a, 1) / np.where(b > 0, b, 1)), 0).sum(-1)
    return (kl(p, m) + kl(q, m)) / 2


def miller_madow(counts):
    n = counts.sum()
    return H(counts / n) + ((counts > 0).sum() - 1) / (2 * n * np.log(2))


def load(model_csv, votes_csv):
    m = pd.read_csv(model_csv)
    P = [f"p_{e}" for e in EMOS]
    m = m.groupby(["clip", "mode"])[P].mean()  # average over option orders
    m = m.div(m.sum(axis=1), axis=0)
    v = pd.read_csv(votes_csv).set_index(["clip", "mode"])
    clips = sorted(m.index.get_level_values(0).unique())
    model = {md: m.xs(md, level="mode").loc[clips, P].to_numpy() for md in MODES}
    human = {md: v.xs(md, level="mode").loc[clips, EMOS].to_numpy() for md in MODES}
    # Per-mode average human spread over all *other* CREMA-D clips: a "knows the base rates" baseline.
    base = {}
    for md in MODES:
        allc = v.xs(md, level="mode")[EMOS]
        tot = allc.sum()
        base[md] = np.stack([(tot - allc.loc[c]) / (tot - allc.loc[c]).sum() for c in clips])
    return clips, model, human, base


def per_clip_metrics(model, human, base, matched_reps=200):
    """Return dict of per-clip arrays, per mode."""
    out = {}
    for md in MODES:
        pm, c = model[md], human[md]
        n = c.sum(1)
        ph = c / n[:, None]
        # matched sampling: model entropy as if we had n votes from it
        Hm_matched = np.array([np.mean([H(rng.multinomial(k, p) / k) for _ in range(matched_reps)])
                               for p, k in zip(pm, n)])
        # log-likelihood per vote, bits
        ll = lambda p: (c * np.log2(np.maximum(p, FLOOR))).sum(1) / n
        # leave-one-rater-out human predictor (add-0.5 smoothing)
        loo = np.array([sum(c_i[k] * np.log2((c_i[k] - 1 + 0.5) / (c_i.sum() - 1 + 3)) for k in range(6) if c_i[k])
                        / c_i.sum() for c_i in c])
        # split-half: human half vs other half, and model sample of the same size vs the same half
        sh_h, sh_m = [], []
        for p, ci in zip(pm, c):
            votes = np.repeat(np.arange(6), ci)
            a, b = [], []
            for _ in range(50):
                r = rng.permutation(votes); k = len(r) // 2
                h1 = np.bincount(r[:k], minlength=6) / k
                h2 = np.bincount(r[k:2 * k], minlength=6) / k
                ms = rng.multinomial(k, p) / k
                a.append(jsd(h1, h2)); b.append(jsd(ms, h2))
            sh_h.append(np.mean(a)); sh_m.append(np.mean(b))
        out[md] = dict(
            H_model=H(pm), H_model_matched=Hm_matched, H_human=H(ph),
            H_human_mm=np.array([miller_madow(ci) for ci in c]),
            jsd_full=jsd(pm, ph), splithalf_human=np.array(sh_h), splithalf_model=np.array(sh_m),
            ll_model=ll(pm), ll_base=ll(base[md]), ll_loo_human=loo, ll_uniform=np.full(len(c), -np.log2(6)),
            top_model=pm.argmax(1), top_human=ph.argmax(1), p_model=pm, p_human=ph,
        )
    return out


def boot_ci(x, reps=2000):
    x = np.asarray(x, float)
    idx = rng.integers(0, len(x), (reps, len(x)))
    b = x[idx].mean(1)
    return x.mean(), np.percentile(b, 2.5), np.percentile(b, 97.5)


def fmt(t):
    m, lo, hi = t
    return f"{m:.3f} [{lo:.3f}, {hi:.3f}]"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", type=Path, required=True)
    ap.add_argument("--votes", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    clips, model, human, base = load(a.model, a.votes)
    M = per_clip_metrics(model, human, base)
    intended = np.array([EMOS.index(INTENDED[c.split("_")[2]]) for c in clips])
    L = [f"# Analysis: {a.model.name} ({len(clips)} clips)", "",
         "All numbers are means over clips with 95% bootstrap intervals over clips. "
         "Entropy in bits (max 2.585 for 6 emotions).", ""]

    L += ["## 1. How spread out are the answers? (entropy)", "",
          "| Mode | Model (its own spread) | Model, matched to ~10 votes | Humans (10 votes) | Humans, Miller–Madow corrected |",
          "|---|---|---|---|---|"]
    for md in MODES:
        x = M[md]
        L.append(f"| {md} | {fmt(boot_ci(x['H_model']))} | {fmt(boot_ci(x['H_model_matched']))} | "
                 f"{fmt(boot_ci(x['H_human']))} | {fmt(boot_ci(x['H_human_mm']))} |")
    dm = M["A"]["H_model_matched"] - M["AV"]["H_model_matched"]
    dh = M["A"]["H_human"] - M["AV"]["H_human"]
    L += ["", "**Entropy drop when the face is added (A → AV), matched sampling:**", "",
          f"- Humans: {fmt(boot_ci(dh))}", f"- Model: {fmt(boot_ci(dm))}",
          f"- Difference (model − human): {fmt(boot_ci(dm - dh))}", ""]

    L += ["## 2. How well does the model predict the real human votes? (log-likelihood, bits per vote; higher is better)", "",
          "| Mode | Model | Base rates from other clips | One rater predicted from the others (human) | Uniform guess |",
          "|---|---|---|---|---|"]
    for md in MODES:
        x = M[md]
        L.append(f"| {md} | {fmt(boot_ci(x['ll_model']))} | {fmt(boot_ci(x['ll_base']))} | "
                 f"{fmt(boot_ci(x['ll_loo_human']))} | {x['ll_uniform'][0]:.3f} |")
    L += ["", f"Model probabilities are floored at {FLOOR} before taking logs.", ""]

    L += ["## 3. Distance to the human spread (JSD, 0 = identical, 1 = no overlap)", "",
          "Noise-matched: the model's sample of k votes vs. half of the raters, compared with one half "
          "of the raters vs. the other half (k = half the raters).", "",
          "| Mode | Human half vs. other half (ceiling) | Model sample vs. human half | Model spread vs. all raters |",
          "|---|---|---|---|"]
    for md in MODES:
        x = M[md]
        L.append(f"| {md} | {fmt(boot_ci(x['splithalf_human']))} | {fmt(boot_ci(x['splithalf_model']))} | "
                 f"{fmt(boot_ci(x['jsd_full']))} |")
    L.append("")

    L += ["## 4. Accuracy and agreement", "",
          "| Mode | Model top = acted emotion | Human majority = acted emotion | Model top = human majority |",
          "|---|---|---|---|"]
    for md in MODES:
        x = M[md]
        L.append(f"| {md} | {fmt(boot_ci(x['top_model'] == intended))} | {fmt(boot_ci(x['top_human'] == intended))} | "
                 f"{fmt(boot_ci(x['top_model'] == x['top_human']))} |")
    L += ["", "**Which emotion gets the most probability? (count of clips)**", "",
          "| Mode | Who | " + " | ".join(NAMES[e] for e in EMOS) + " |", "|---|---|" + "---|" * 6]
    for md in MODES:
        for who, k in [("Model", "top_model"), ("Humans", "top_human")]:
            cnt = np.bincount(M[md][k], minlength=6)
            L.append(f"| {md} | {who} | " + " | ".join(str(v) for v in cnt) + " |")
    L += ["", "**Average probability per emotion**", "",
          "| Mode | Who | " + " | ".join(NAMES[e] for e in EMOS) + " |", "|---|---|" + "---|" * 6]
    for md in MODES:
        for who, k in [("Model", "p_model"), ("Humans", "p_human")]:
            L.append(f"| {md} | {who} | " + " | ".join(f"{v:.2f}" for v in M[md][k].mean(0)) + " |")
    L.append("")

    L += ["## 5. Cue reliance: is the AV spread closer to face-only (V) than to voice-only (A)?", ""]
    for who, k in [("Model", "p_model"), ("Humans", "p_human")]:
        closer_v = jsd(M["AV"][k], M["V"][k]) < jsd(M["AV"][k], M["A"][k])
        L.append(f"- {who}: {fmt(boot_ci(closer_v))} of clips closer to V")
    L.append("")

    L += ["## 6. Same clips hard for both? (Spearman correlation of model vs. human entropy)", ""]
    from scipy.stats import spearmanr
    for md in MODES:
        r = spearmanr(M[md]["H_model"], M[md]["H_human"])
        bs = []
        for _ in range(1000):
            i = rng.integers(0, len(clips), len(clips))
            bs.append(spearmanr(M[md]["H_model"][i], M[md]["H_human"][i])[0])
        L.append(f"- {md}: rho = {r[0]:.2f} [{np.nanpercentile(bs, 2.5):.2f}, {np.nanpercentile(bs, 97.5):.2f}]")
    L.append("")
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
