# Perception/combination split under three combiner families (calibrated answers, Shapley; bits per AV vote)

H score = how well the human combiner predicts people's AV votes from their A and V votes (higher = better description of people; human reference in Table 1). Share = Shapley perception gap / total gap.

| Model | Dataset | combiner | H | total gap | perception gap | combination gap | perception share |
|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | loglinear | -1.42 | 0.56 [0.53, 0.58] | 0.49 [0.46, 0.51] | 0.07 [0.06, 0.07] | 88% |
| Qwen2.5-Omni | CREMA-D | peremotion | -1.39 | 0.59 [0.57, 0.62] | 0.48 [0.45, 0.50] | 0.12 [0.11, 0.13] | 80% |
| Qwen2.5-Omni | CREMA-D | mlp | -1.35 | 0.63 [0.61, 0.65] | 0.47 [0.44, 0.49] | 0.16 [0.15, 0.17] | 74% |
| MiniCPM-o 4.5 | CREMA-D | loglinear | -1.42 | 0.57 [0.55, 0.60] | 0.55 [0.53, 0.57] | 0.02 [0.02, 0.03] | 96% |
| MiniCPM-o 4.5 | CREMA-D | peremotion | -1.39 | 0.61 [0.59, 0.63] | 0.54 [0.51, 0.56] | 0.07 [0.06, 0.08] | 88% |
| MiniCPM-o 4.5 | CREMA-D | mlp | -1.35 | 0.65 [0.63, 0.67] | 0.54 [0.52, 0.57] | 0.11 [0.10, 0.12] | 84% |
| MiniCPM-o 2.6 | CREMA-D | loglinear | -1.42 | 0.69 [0.65, 0.72] | 0.63 [0.60, 0.67] | 0.05 [0.05, 0.06] | 92% |
| MiniCPM-o 2.6 | CREMA-D | peremotion | -1.39 | 0.72 [0.69, 0.76] | 0.64 [0.60, 0.67] | 0.09 [0.08, 0.10] | 88% |
| MiniCPM-o 2.6 | CREMA-D | mlp | -1.35 | 0.76 [0.73, 0.80] | 0.64 [0.60, 0.68] | 0.12 [0.11, 0.13] | 84% |
| Baichuan-Omni-1.5 | CREMA-D | loglinear | -1.42 | 0.65 [0.62, 0.68] | 0.54 [0.51, 0.57] | 0.11 [0.10, 0.12] | 83% |
| Baichuan-Omni-1.5 | CREMA-D | peremotion | -1.39 | 0.69 [0.66, 0.72] | 0.55 [0.52, 0.58] | 0.14 [0.13, 0.14] | 80% |
| Baichuan-Omni-1.5 | CREMA-D | mlp | -1.35 | 0.72 [0.69, 0.75] | 0.58 [0.54, 0.61] | 0.15 [0.14, 0.16] | 79% |
| Qwen2.5-Omni | RAVDESS | loglinear | -1.05 | 1.38 [1.29, 1.46] | 1.25 [1.17, 1.33] | 0.12 [0.10, 0.15] | 91% |
| Qwen2.5-Omni | RAVDESS | peremotion | -1.04 | 1.39 [1.31, 1.47] | 1.28 [1.20, 1.36] | 0.11 [0.08, 0.13] | 92% |
| Qwen2.5-Omni | RAVDESS | mlp | -1.00 | 1.43 [1.34, 1.51] | 1.03 [0.95, 1.11] | 0.40 [0.37, 0.44] | 72% |
| MiniCPM-o 4.5 | RAVDESS | loglinear | -1.05 | 1.44 [1.38, 1.50] | 1.44 [1.38, 1.50] | 0.00 [-0.01, 0.01] | 100% |
| MiniCPM-o 4.5 | RAVDESS | peremotion | -1.04 | 1.45 [1.39, 1.51] | 1.44 [1.38, 1.50] | 0.01 [-0.01, 0.03] | 99% |
| MiniCPM-o 4.5 | RAVDESS | mlp | -1.00 | 1.49 [1.43, 1.55] | 1.14 [1.09, 1.19] | 0.35 [0.32, 0.37] | 77% |
| MiniCPM-o 2.6 | RAVDESS | loglinear | -1.05 | 1.42 [1.33, 1.49] | 1.37 [1.28, 1.44] | 0.05 [0.04, 0.06] | 96% |
| MiniCPM-o 2.6 | RAVDESS | peremotion | -1.04 | 1.43 [1.35, 1.50] | 1.36 [1.28, 1.43] | 0.07 [0.05, 0.08] | 95% |
| MiniCPM-o 2.6 | RAVDESS | mlp | -1.00 | 1.47 [1.39, 1.54] | 1.07 [0.99, 1.14] | 0.40 [0.37, 0.43] | 73% |
| Baichuan-Omni-1.5 | RAVDESS | loglinear | -1.05 | 1.70 [1.62, 1.78] | 1.48 [1.40, 1.56] | 0.22 [0.21, 0.24] | 87% |
| Baichuan-Omni-1.5 | RAVDESS | peremotion | -1.04 | 1.71 [1.64, 1.79] | 1.47 [1.40, 1.55] | 0.24 [0.23, 0.25] | 86% |
| Baichuan-Omni-1.5 | RAVDESS | mlp | -1.00 | 1.75 [1.68, 1.83] | 1.21 [1.14, 1.28] | 0.55 [0.52, 0.58] | 69% |
| Qwen2.5-Omni | EmotionTalk | loglinear | -1.33 | 0.26 [0.19, 0.34] | 0.28 [0.17, 0.39] | -0.01 [-0.09, 0.06] | 105% |
| Qwen2.5-Omni | EmotionTalk | peremotion | -1.28 | 0.31 [0.24, 0.38] | 0.27 [0.16, 0.39] | 0.04 [-0.04, 0.12] | 87% |
| Qwen2.5-Omni | EmotionTalk | mlp | -1.23 | 0.36 [0.29, 0.44] | 0.32 [0.22, 0.44] | 0.04 [-0.03, 0.10] | 90% |
| MiniCPM-o 4.5 | EmotionTalk | loglinear | -1.33 | 0.21 [0.13, 0.29] | 0.29 [0.18, 0.42] | -0.08 [-0.16, -0.02] | 141% |
| MiniCPM-o 4.5 | EmotionTalk | peremotion | -1.28 | 0.25 [0.18, 0.34] | 0.29 [0.17, 0.43] | -0.04 [-0.12, 0.04] | 115% |
| MiniCPM-o 4.5 | EmotionTalk | mlp | -1.23 | 0.30 [0.22, 0.39] | 0.31 [0.20, 0.44] | -0.01 [-0.09, 0.05] | 103% |
| MiniCPM-o 2.6 | EmotionTalk | loglinear | -1.33 | 0.48 [0.40, 0.56] | 0.43 [0.33, 0.54] | 0.04 [-0.02, 0.11] | 91% |
| MiniCPM-o 2.6 | EmotionTalk | peremotion | -1.28 | 0.52 [0.45, 0.59] | 0.43 [0.33, 0.55] | 0.09 [0.02, 0.16] | 83% |
| MiniCPM-o 2.6 | EmotionTalk | mlp | -1.23 | 0.57 [0.50, 0.65] | 0.40 [0.29, 0.51] | 0.17 [0.10, 0.24] | 70% |
| Baichuan-Omni-1.5 | EmotionTalk | loglinear | -1.33 | 0.51 [0.42, 0.60] | 0.52 [0.40, 0.64] | -0.01 [-0.09, 0.06] | 103% |
| Baichuan-Omni-1.5 | EmotionTalk | peremotion | -1.28 | 0.55 [0.47, 0.64] | 0.53 [0.41, 0.64] | 0.02 [-0.06, 0.10] | 96% |
| Baichuan-Omni-1.5 | EmotionTalk | mlp | -1.23 | 0.60 [0.52, 0.69] | 0.58 [0.47, 0.70] | 0.02 [-0.04, 0.08] | 96% |
