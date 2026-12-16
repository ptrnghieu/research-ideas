# Tier 0: combination on natural clips (standard prompt)

| Model | Dataset | rule-fit excess (JSD bits) | AV-gain share: people | model | human rule on model's cues | |diff| |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.008 [0.002, 0.014] | 0.36 | 0.09 | 0.05 | 0.04 |
| MiniCPM-o 4.5 | CREMA-D | 0.017 [0.005, 0.027] | 0.36 | 0.06 | 0.03 | 0.03 |
| MiniCPM-o 2.6 | CREMA-D | -0.072 [-0.076, -0.068] | 0.36 | 0.02 | 0.01 | 0.01 |
| Baichuan-Omni-1.5 | CREMA-D | 0.011 [0.006, 0.016] | 0.36 | 0.22 | 0.15 | 0.07 |
| Qwen2.5-Omni | RAVDESS | 0.110 [0.096, 0.123] | 0.39 | 0.12 | 0.12 | 0.00 |
| MiniCPM-o 4.5 | RAVDESS | 0.101 [0.081, 0.118] | 0.39 | 0.21 | 0.11 | 0.10 |
| MiniCPM-o 2.6 | RAVDESS | 0.123 [0.110, 0.135] | 0.39 | 0.20 | 0.08 | 0.12 |
| Baichuan-Omni-1.5 | RAVDESS | 0.095 [0.082, 0.108] | 0.39 | 0.17 | 0.13 | 0.04 |
| Qwen2.5-Omni | EmotionTalk | 0.019 [0.003, 0.039] | 0.08 | 0.08 | 0.04 | 0.04 |
| MiniCPM-o 4.5 | EmotionTalk | 0.132 [0.103, 0.163] | 0.08 | 0.14 | 0.06 | 0.08 |
| MiniCPM-o 2.6 | EmotionTalk | -0.040 [-0.055, -0.022] | 0.08 | 0.04 | 0.02 | 0.02 |
| Baichuan-Omni-1.5 | EmotionTalk | 0.030 [0.016, 0.047] | 0.08 | 0.22 | 0.17 | 0.05 |

P0a (|diff| <= 0.07 in >= 9 of 12 cells): 9/12 -> MET
P0b (excess <= 0.03 on CREMA-D for informative models; > 0.05 on RAVDESS for every model): see table.
