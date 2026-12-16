# Choice vs certainty in the models' combination (raw answers; exploratory)

| Model | Dataset | top-choice agreement with the rule on own cues | JSD | JSD after one temperature | share removed | entropy model / rule (bits) |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.87 [0.85, 0.88] | 0.058 | 0.038 | 35% | 0.88 / 0.53 |
| MiniCPM-o 4.5 | CREMA-D | 0.76 [0.74, 0.79] | 0.133 | 0.091 | 32% | 0.62 / 0.28 |
| MiniCPM-o 2.6 | CREMA-D | 0.99 [0.98, 0.99] | 0.013 | 0.008 | 41% | 0.14 / 0.03 |
| Baichuan-Omni-1.5 | CREMA-D | 0.86 [0.84, 0.87] | 0.035 | 0.020 | 42% | 1.38 / 1.04 |
| Qwen2.5-Omni | RAVDESS | 0.77 [0.74, 0.80] | 0.148 | 0.081 | 45% | 1.56 / 0.83 |
| MiniCPM-o 4.5 | RAVDESS | 0.73 [0.69, 0.77] | 0.148 | 0.119 | 20% | 0.89 / 0.62 |
| MiniCPM-o 2.6 | RAVDESS | 0.69 [0.65, 0.73] | 0.162 | 0.134 | 18% | 0.83 / 0.58 |
| Baichuan-Omni-1.5 | RAVDESS | 0.73 [0.70, 0.76] | 0.096 | 0.062 | 35% | 1.54 / 1.08 |
| Qwen2.5-Omni | EmotionTalk | 0.62 [0.59, 0.66] | 0.193 | 0.124 | 36% | 1.02 / 0.56 |
| MiniCPM-o 4.5 | EmotionTalk | 0.55 [0.50, 0.60] | 0.343 | 0.262 | 24% | 0.82 / 0.39 |
| MiniCPM-o 2.6 | EmotionTalk | 0.92 [0.91, 0.94] | 0.063 | 0.037 | 41% | 0.68 / 0.25 |
| Baichuan-Omni-1.5 | EmotionTalk | 0.79 [0.76, 0.82] | 0.081 | 0.045 | 45% | 1.69 / 1.15 |

## Verdict (written after running)
NOT supported. On RAVDESS the top-choice agreement (0.69-0.77) is lower than on CREMA-D for the informative models (0.86-0.87 for Qwen2.5-Omni and Baichuan-Omni-1.5), and one temperature removes only 18-45% of the divergence (criterion: >= 50%). The RAVDESS departure is in the chosen emotion as well as in certainty. Consistent across all cells: the models AV answers are less certain than the rule predicts from their own cues (entropy model > rule). Note: the conflict test compares aggregate shares of face wins, which can match even when per-clip choices differ.
