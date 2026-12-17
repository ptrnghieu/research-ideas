"""Round-4 probe summary: pre-registered P1d / P1e / P1f over 4 models x 3 datasets (CPU, reads analyze_probe outputs).

P1d: final-layer probe (answer position) beats the calibrated zero-shot AV answer on people's AV votes (interval of the
     difference excludes 0). Decision: stated generally if it holds in >= 6 of the 8 CREMA-D + RAVDESS cells.
P1e: the shuffled-target probe stays within 0.05 bits of the base rates.
P1f (exploratory): on face-only clips, the final-layer probe beats the mean-pooled vision-encoder probe.

Run: python analyze_round4_probes.py --out ../results/analysis_round4_probes.md
"""
import argparse
import re
from pathlib import Path

import pandas as pd

R = Path(__file__).parent.parent / "results"
MODELS = [("qwen25", "Qwen2.5-Omni-7B"), ("minicpm45", "MiniCPM-o 4.5"), ("minicpm26", "MiniCPM-o 2.6"),
          ("baichuan", "Baichuan-Omni-1.5")]
DATASETS = [("crema", "CREMA-D"), ("ravdess", "RAVDESS"), ("et", "EmotionTalk")]


def section_rows(md_path, mode):
    """{predictor: (estimate, text)} for the '## <mode>' table of an analyze_probe report."""
    out, on = {}, False
    for line in Path(md_path).read_text().splitlines():
        if line.startswith("## "):
            on = line.split()[1] == mode
        elif on and line.startswith("| ") and not line.startswith("| Predictor") and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            out[cells[0]] = (float(re.match(r"-?\d+\.\d+", cells[1]).group()), cells[1])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    L = ["# Round 4: probes for 4 models x 3 datasets (pre-registered P1d-P1f)", "",
         "Final-layer probe = softmax regression on the last saved language-model layer at the answer position, trained on "
         "people's vote distributions of training actors (CREMA-D, RAVDESS) or by leave-one-speaker-out (EmotionTalk). "
         "Log-likelihood of held-out people's votes, bits per vote; 95% intervals: cluster bootstrap over actors / dialogues.", "",
         "| Model | Dataset | AV: calibrated answer | AV: probe | Δ [95% CI] | P1d | shuffled − base | P1e | V: vision encoder | V: final layer | P1f |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    met = {}
    for key, name in MODELS:
        for ds, dname in DATASETS:
            f = R / f"analysis_probe_{key}_{ds}.csv"
            if not f.exists():
                L.append(f"| {name} | {dname} | missing |||||||||")
                continue
            s = pd.read_csv(f).set_index("mode")
            r = s.loc["AV"]
            ok = r["diff_lo"] > 0
            met[(key, ds)] = ok
            sh = R / f"analysis_probe_{key}_{ds}_shuffled.csv"
            if sh.exists():
                t = pd.read_csv(sh).set_index("mode")
                gap = (t["probe_ll"] - t["base_ll"]).abs().max()
                e = f"{gap:.3f}", "met" if gap <= 0.05 else "**not met**"
            elif sh.with_suffix(".md").exists():  # older report without the csv summary: read the tables
                gaps = []
                for md in ["A", "V", "AV"]:
                    t = section_rows(sh.with_suffix(".md"), md)
                    last = [k for k in t if k.startswith("probe: language model")][-1]
                    gaps.append(abs(t[last][0] - t["base rates (training clips)"][0]))
                e = f"{max(gaps):.2f}", "met" if max(gaps) <= 0.05 else "**not met**"
            else:
                e = "—", "—"
            v = section_rows(R / f"analysis_probe_{key}_{ds}.md", "V")
            enc = v.get("probe: vision encoder")
            last = [k for k in v if k.startswith("probe: language model")][-1]
            pf = ("yes" if v[last][0] > enc[0] else "no") if enc else "no encoder features"
            L.append(f"| {name} | {dname} | {r['calibrated_ll']:.2f} | {r['probe_ll']:.2f} | {r['diff']:+.2f} "
                     f"[{r['diff_lo']:+.2f}, {r['diff_hi']:+.2f}] | {'met' if ok else '**not met**'} | {e[0]} | {e[1]} | "
                     f"{enc[1] if enc else '—'} | {v[last][1]} | {pf} |")
    n8 = sum(v for (k, d), v in met.items() if d != "et")
    L += ["", f"P1d decision (pre-registered): holds in {n8} of {sum(d != 'et' for _, d in met)} CREMA-D + RAVDESS cells "
          f"-> {'stated generally' if n8 >= 6 else 'stated per model'}; EmotionTalk: "
          f"{sum(v for (k, d), v in met.items() if d == 'et')} of {sum(d == 'et' for _, d in met)} cells."]
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
