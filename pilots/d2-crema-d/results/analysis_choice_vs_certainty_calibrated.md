# Choice vs certainty in the models' combination (calibrated answers; exploratory)

| Model | Dataset | top-choice agreement with the rule on own cues | JSD | JSD after one temperature | share removed | entropy model / rule (bits) | entropy model − rule [95% CI] |
|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.77 [0.76, 0.79] | 0.037 | 0.031 | 16% | 1.98 / 1.86 | 0.11 [0.10, 0.13] |
| MiniCPM-o 4.5 | CREMA-D | 0.80 [0.79, 0.82] | 0.031 | 0.026 | 17% | 1.99 / 1.88 | 0.12 [0.10, 0.14] |
| MiniCPM-o 2.6 | CREMA-D | 0.81 [0.80, 0.83] | 0.022 | 0.018 | 18% | 2.11 / 2.01 | 0.10 [0.09, 0.11] |
| Baichuan-Omni-1.5 | CREMA-D | 0.84 [0.82, 0.85] | 0.014 | 0.012 | 18% | 2.07 / 1.97 | 0.10 [0.08, 0.11] |
| Qwen2.5-Omni | RAVDESS | 0.72 [0.69, 0.75] | 0.046 | 0.024 | 48% | 2.42 / 2.05 | 0.36 [0.32, 0.40] |
| MiniCPM-o 4.5 | RAVDESS | 0.69 [0.67, 0.72] | 0.029 | 0.019 | 36% | 2.48 / 2.27 | 0.21 [0.19, 0.23] |
| MiniCPM-o 2.6 | RAVDESS | 0.74 [0.71, 0.76] | 0.023 | 0.014 | 38% | 2.46 / 2.26 | 0.20 [0.18, 0.21] |
| Baichuan-Omni-1.5 | RAVDESS | 0.76 [0.74, 0.78] | 0.025 | 0.007 | 73% | 2.73 / 2.43 | 0.30 [0.28, 0.32] |
| Qwen2.5-Omni | EmotionTalk | 0.75 [0.72, 0.78] | 0.103 | 0.056 | 46% | 1.57 / 0.96 | 0.62 [0.57, 0.66] |
| MiniCPM-o 4.5 | EmotionTalk | 0.76 [0.73, 0.80] | 0.109 | 0.074 | 32% | 1.52 / 1.02 | 0.50 [0.45, 0.55] |
| MiniCPM-o 2.6 | EmotionTalk | 0.77 [0.74, 0.80] | 0.114 | 0.051 | 56% | 1.78 / 1.04 | 0.75 [0.72, 0.78] |
| Baichuan-Omni-1.5 | EmotionTalk | 0.77 [0.74, 0.80] | 0.093 | 0.041 | 56% | 1.81 / 1.14 | 0.67 [0.64, 0.70] |

Under-integration (model AV less certain than the rule predicts from its own cues, CI > 0): 12/12 cells
