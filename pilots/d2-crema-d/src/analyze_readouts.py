"""Read-out robustness (Qwen2.5-Omni-7B, CREMA-D 600-clip subset).

Do the main findings depend on reading the answer out as option-letter probabilities? Three read-outs:
  letter   probabilities of the option letters at the first answer token (main read-out; full run)
  word     ask for one emotion word, sample 20 answers at temperature 1, count them
  verbal   ask for stated percentages per emotion (greedy), parse them
For each read-out, on the clips where it gave a usable answer in all three versions (A, V, AV), and for the letter
read-out on the same clips: log-likelihood of human votes vs base rates, JSD gap above the human noise ceiling,
the uncertainty pattern (vote-matched entropy per version), the AV-gain share, cue weights and the integration
discrepancy (human rule fitted on the clips outside the subset). 95% intervals: cluster bootstrap over actors.

Run:
  python analyze_readouts.py --letter ../results/qwen25omni_full_part1.csv ../results/qwen25omni_full_part2.csv \
      --word ../results/qwen25_word600.csv --verbal ../results/qwen25_verbal600.csv --out ../results/analysis_readouts.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_full import matched_entropy, split_half
from training_free import ll

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
MODES = ["A", "V", "AV"]
CODES = list("ADFHNS")
P = [f"p_{c}" for c in CODES]
rng = np.random.default_rng(0)


def load(paths):
    d = pd.concat([pd.read_csv(p, keep_default_na=False) for p in paths])
    d = d[(d["condition"] == "standard") & (d["item"] != "NULL")].copy()
    for c in P:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d = d[d[P].notna().all(axis=1) & (d[P].sum(axis=1) > 0)]
    m = d.groupby(["item", "mode"])[P].mean()
    return m.div(m.sum(axis=1), axis=0)


def norm(p):
    p = np.asarray(p, np.float64)
    return p / p.sum(1, keepdims=True)


def usable(m, clips):
    return [c for c in clips if all((c, md) in m.index for md in MODES)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--letter", nargs="+", type=Path, required=True)
    ap.add_argument("--word", type=Path, required=True)
    ap.add_argument("--verbal", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    votes = pd.read_csv(DATA / "human_votes.csv")
    sub = sorted(set(pd.read_csv(DATA / "subset600.csv")["clip"]))
    hv = votes.set_index(["clip", "mode"])[CODES]
    actor = votes.drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    hum = lambda clips, md: hv.xs(md, level="mode").loc[clips].to_numpy().astype(float)

    # human pooling rule and base rates from the clips outside the subset
    rest = sorted(set(votes["clip"]) - set(sub) - {"1064_IEO_DIS_MD"})
    hr = {md: hum(rest, md) for md in MODES}
    _, _, rule = ai.fit_pool(ai.smooth(hr["A"]), ai.smooth(hr["V"]), hr["AV"] / hr["AV"].sum(1, keepdims=True))
    base = {md: hr[md].sum(0) / hr[md].sum() for md in MODES}

    raw = {"letter": load(a.letter), "word": load([a.word]), "verbal": load([a.verbal])}
    # how often each read-out gave a usable answer
    W = pd.read_csv(a.word, keep_default_na=False)
    V = pd.read_csv(a.verbal, keep_default_na=False)
    L = ["# Read-out robustness: Qwen2.5-Omni-7B, CREMA-D 600-clip subset", "",
         "Letter = option-letter probabilities (main read-out); word = one emotion word, 20 samples at temperature 1; "
         "verbal = stated percentages (greedy). Bits per vote; 95% intervals: cluster bootstrap over actors.", "",
         "## Usable answers", "", "| Read-out | A | V | AV |", "|---|---|---|---|",
         "| word: samples naming one of the 6 emotions | " + " | ".join(
             f"{W.loc[W['mode'] == md, 'valid'].astype(float).mean():.0%}" for md in MODES) + " |",
         "| verbal: answers with parseable percentages | " + " | ".join(
             f"{V.loc[V['mode'] == md, 'valid'].astype(float).mean():.0%}" for md in MODES) + " |", ""]
    bad = V[V["valid"].astype(float) == 0]["raw_text"].str.lower()
    refuse = bad.str.contains("can't see|cannot see|can't hear|not sure what|unable|sorry|can't determine|cannot determine").mean()
    L += [f"Unusable verbal answers are mostly refusals or requests for a description ({refuse:.0%} contain phrases such as "
          "\"I can't see the video\" or \"I'm not sure what the audio clip says\").", ""]

    for name in ["word", "verbal"]:
        clips = usable(raw[name], usable(raw["letter"], sub))
        B = ai.Boot(actor.loc[clips].to_numpy(), 2000)
        H = {md: hum(clips, md) for md in MODES}
        n = {md: H[md].sum(1).astype(int) for md in MODES}
        hp = {md: H[md] / n[md][:, None] for md in MODES}
        preds = {"letter": {md: raw["letter"].xs(md, level="mode").loc[clips].to_numpy() for md in MODES},
                 name: {md: raw[name].xs(md, level="mode").loc[clips].to_numpy() for md in MODES}}
        if name == "word":  # 20 samples leave many zeros; a smoothed version shows how much of the gap that explains
            preds["word, +0.5 per option"] = {md: (preds[name][md] * 20 + 0.5) / 23 for md in MODES}
        L += [f"## Letter vs {name} ({len(clips)} clips usable in all three versions, {B.G} actors)", "",
              "| Predictor | LL A | LL V | LL AV | JSD gap above ceiling A | V | AV |", "|---|---|---|---|---|---|---|"]
        L.append("| base rates (human votes outside the subset) | " + " | ".join(
            ai.f(B.ci_mean(ll(H[md], np.tile(base[md], (len(clips), 1))))) for md in MODES) + " | — | — | — |")
        for k, p in preds.items():
            gaps = []
            for md in MODES:
                sh_h, sh_m, _, _ = split_half(norm(np.clip(p[md], 1e-9, 1)), H[md].astype(int), reps=10)
                gaps.append(ai.f(B.ci_mean(sh_m - sh_h), 3))
            L.append(f"| {k} | " + " | ".join(ai.f(B.ci_mean(ll(H[md], p[md]))) for md in MODES) + " | " + " | ".join(gaps) + " |")
        L += ["", "| Predictor | entropy A | entropy V | entropy AV | A→AV drop | AV-gain share | w_V / w_A | JSD(AV, human rule on own A, V) | top choice = human majority (AV) |",
              "|---|---|---|---|---|---|---|---|---|"]
        rows = [("humans", hp, True)] + [(k, p, False) for k, p in preds.items()]
        for k, p, is_h in rows:
            e = {md: ai.H(p[md]) if is_h else matched_entropy(norm(np.clip(p[md], 0, 1)), n[md], reps=20) for md in MODES}
            if is_h:
                g = np.minimum(ai.H(hp["A"]), ai.H(hp["V"])) - ai.H(hp["AV"]) > 0
                wa, wv, _ = ai.fit_pool(ai.smooth(H["A"]), ai.smooth(H["V"]), hp["AV"])
                disc = ai.jsd(hp["AV"], ai.pool_predict(ai.smooth(H["A"]), ai.smooth(H["V"]), rule.x))
                agree = "—"
            else:
                g = np.zeros(len(clips))
                for _ in range(5):
                    c = {md: rng.multinomial(n[md], norm(p[md])) / n[md][:, None] for md in MODES}
                    g += (np.minimum(ai.H(c["A"]), ai.H(c["V"])) - ai.H(c["AV"]) > 0) / 5
                cl = {md: np.clip(p[md], 1e-3, 1) for md in MODES}
                cl = {md: cl[md] / cl[md].sum(1, keepdims=True) for md in MODES}
                wa, wv, _ = ai.fit_pool(cl["A"], cl["V"], p["AV"])
                disc = ai.jsd(p["AV"], ai.pool_predict(cl["A"], cl["V"], rule.x))
                maj = H["AV"] == H["AV"].max(1, keepdims=True)
                agree = ai.f(B.ci_mean(maj[np.arange(len(clips)), p["AV"].argmax(1)]))
            L.append(f"| {k} | " + " | ".join(ai.f(B.ci_mean(e[md])) for md in MODES)
                     + f" | {ai.f(B.ci_mean(e['A'] - e['AV']))} | {ai.f(B.ci_mean(g))} | {wv / wa:.2f} | {ai.f(B.ci_mean(disc), 3)} | {agree} |")
        d = {md: ai.jsd(preds["letter"][md], preds[name][md]) for md in MODES}
        L += ["", f"JSD between the letter and {name} read-outs of the same clip (bits): "
              + ", ".join(f"{md} {ai.f(B.ci_mean(d[md]), 3)}" for md in MODES), ""]
    L += ["Entropies of model read-outs are vote-matched (the model's distribution sampled with each clip's number of "
          "human votes), so they are comparable with the humans' plug-in entropies. Top-choice agreement counts ties in "
          "the human majority as matches. The integration discrepancy is not noise-matched here; compare read-outs "
          "with each other rather than with the human row."]
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
