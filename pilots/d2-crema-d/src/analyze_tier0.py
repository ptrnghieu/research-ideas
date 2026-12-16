"""Round 4, tier 0 (CPU): combination on natural clips for 4 models x 3 datasets, collected from integration_*.md
(standard prompt). Checks pre-registered P0a / P0b (pilots/2026-12-16-d2-round4-preregistration.md).
Run:  python analyze_tier0.py  -> ../results/analysis_tier0.md / .csv"""
import re
from pathlib import Path

import pandas as pd

RES = Path(__file__).parent.parent / "results"
F = {("Qwen2.5-Omni", "CREMA-D"): "integration_qwen_crema.md", ("MiniCPM-o 4.5", "CREMA-D"): "integration_minicpm_crema.md",
     ("MiniCPM-o 2.6", "CREMA-D"): "integration_minicpm26_crema.md", ("Baichuan-Omni-1.5", "CREMA-D"): "integration_baichuan_crema.md",
     ("Qwen2.5-Omni", "RAVDESS"): "integration_qwen25_ravdess.md", ("MiniCPM-o 4.5", "RAVDESS"): "integration_minicpm45_ravdess.md",
     ("MiniCPM-o 2.6", "RAVDESS"): "integration_minicpm26_ravdess.md", ("Baichuan-Omni-1.5", "RAVDESS"): "integration_baichuan_ravdess.md",
     ("Qwen2.5-Omni", "EmotionTalk"): "integration_qwen_et.md", ("MiniCPM-o 4.5", "EmotionTalk"): "integration_minicpm_et.md",
     ("MiniCPM-o 2.6", "EmotionTalk"): "integration_minicpm26_et.md", ("Baichuan-Omni-1.5", "EmotionTalk"): "integration_baichuan_et.md"}
CI = re.compile(r"(-?\d+\.\d+) \[(-?\d+\.\d+), (-?\d+\.\d+)\]")


def get(sec, label):
    for line in sec.splitlines():
        if line.startswith(f"| {label}"):
            m = CI.search(line)
            return tuple(float(x) for x in m.groups())
    return (float("nan"),) * 3


rows = []
for (m, ds), f in F.items():
    t = (RES / f).read_text()
    a = t.find("## Prompt: standard"); b = t.find("## Prompt: cue", a + 1)
    sec = t[a:b if b > 0 else None]
    rows.append(dict(model=m, dataset=ds,
                     excess=get(sec, "discrepancy − human reference")[0], excess_lo=get(sec, "discrepancy − human reference")[1],
                     excess_hi=get(sec, "discrepancy − human reference")[2],
                     gain_people=get(sec, "humans, actual")[0], gain_model=get(sec, "model, actual")[0],
                     gain_rule_on_model=get(sec, "human rule applied to the model's A and V")[0]))
d = pd.DataFrame(rows)
d["gain_diff"] = (d["gain_rule_on_model"] - d["gain_model"]).abs()
p0a = int((d["gain_diff"] <= 0.07).sum())
L = ["# Tier 0: combination on natural clips (standard prompt)", "",
     "| Model | Dataset | rule-fit excess (JSD bits) | AV-gain share: people | model | human rule on model's cues | |diff| |",
     "|---|---|---|---|---|---|---|"]
for r in rows:
    pass
for _, r in d.iterrows():
    L.append(f"| {r.model} | {r.dataset} | {r.excess:.3f} [{r.excess_lo:.3f}, {r.excess_hi:.3f}] | {r.gain_people:.2f} | "
             f"{r.gain_model:.2f} | {r.gain_rule_on_model:.2f} | {r.gain_diff:.2f} |")
L += ["", f"P0a (|diff| <= 0.07 in >= 9 of 12 cells): {p0a}/12 -> {'MET' if p0a >= 9 else 'NOT MET'}",
      "P0b (excess <= 0.03 on CREMA-D for informative models; > 0.05 on RAVDESS for every model): see table."]
(RES / "analysis_tier0.md").write_text("\n".join(L) + "\n")
d.to_csv(RES / "analysis_tier0.csv", index=False)
print("\n".join(L))
