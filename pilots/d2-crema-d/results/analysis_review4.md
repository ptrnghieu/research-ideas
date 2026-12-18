# Review round 4 checks (CREMA-D, RAVDESS; bits per AV vote)

## A. Split of every fine-tuned row (calibrated; 19 CREMA-D test actors)

| Model | gap H−M | cue-first: single-cue / combination | rule-first: single-cue / combination | Shapley: single-cue / combination |
|---|---|---|---|---|
| zero-shot | 0.54 | 0.47 / 0.06 | 0.48 / 0.05 | 0.48 / 0.06 |
| shuffled targets (s0) | 0.88 | 0.93 / -0.05 | 0.72 / 0.16 | 0.82 / 0.06 |
| majority labels (s0) | 0.21 | 0.13 / 0.08 | 0.18 / 0.03 | 0.15 / 0.06 |
| single-cue votes (3 seeds) | 0.13 | 0.09 / 0.04 | 0.11 / 0.02 | 0.10 / 0.03 |
| AV only (s0) | -0.02 | 0.11 / -0.13 | -0.08 / 0.06 | 0.01 / -0.04 |
| A, V and AV (3 seeds) | -0.03 | 0.08 / -0.11 | -0.06 / 0.04 | 0.01 / -0.04 |

## B. Conflicting cues: rule-free baselines on the model's own A and V (raw answers)

| Model | Dataset | rule | face wins | same top emotion as the model |
|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | model's AV answer | 0.33 [0.30, 0.36] | — |
| Qwen2.5-Omni | CREMA-D | follow the voice | 0.16 [0.14, 0.19] | 0.69 [0.65, 0.73] |
| Qwen2.5-Omni | CREMA-D | follow the face | 0.42 [0.38, 0.45] | 0.72 [0.69, 0.76] |
| Qwen2.5-Omni | CREMA-D | follow the more confident cue | 0.30 [0.27, 0.33] | 0.81 [0.77, 0.84] |
| MiniCPM-o 4.5 | CREMA-D | model's AV answer | 0.31 [0.28, 0.35] | — |
| MiniCPM-o 4.5 | CREMA-D | follow the voice | 0.17 [0.14, 0.19] | 0.75 [0.71, 0.79] |
| MiniCPM-o 4.5 | CREMA-D | follow the face | 0.29 [0.26, 0.32] | 0.84 [0.81, 0.87] |
| MiniCPM-o 4.5 | CREMA-D | follow the more confident cue | 0.18 [0.16, 0.20] | 0.77 [0.73, 0.80] |
| MiniCPM-o 2.6 | CREMA-D | model's AV answer | 0.18 [0.16, 0.20] | — |
| MiniCPM-o 2.6 | CREMA-D | follow the voice | 0.16 [0.14, 0.18] | 0.96 [0.95, 0.98] |
| MiniCPM-o 2.6 | CREMA-D | follow the face | 0.18 [0.15, 0.20] | 0.99 [0.99, 1.00] |
| MiniCPM-o 2.6 | CREMA-D | follow the more confident cue | 0.17 [0.15, 0.19] | 0.99 [0.98, 1.00] |
| Baichuan-Omni-1.5 | CREMA-D | model's AV answer | 0.38 [0.35, 0.42] | — |
| Baichuan-Omni-1.5 | CREMA-D | follow the voice | 0.17 [0.14, 0.19] | 0.64 [0.60, 0.68] |
| Baichuan-Omni-1.5 | CREMA-D | follow the face | 0.41 [0.38, 0.45] | 0.87 [0.84, 0.90] |
| Baichuan-Omni-1.5 | CREMA-D | follow the more confident cue | 0.28 [0.25, 0.31] | 0.79 [0.75, 0.82] |
| Qwen2.5-Omni | RAVDESS | model's AV answer | 0.28 [0.25, 0.31] | — |
| Qwen2.5-Omni | RAVDESS | follow the voice | 0.11 [0.09, 0.13] | 0.49 [0.42, 0.55] |
| Qwen2.5-Omni | RAVDESS | follow the face | 0.35 [0.31, 0.39] | 0.69 [0.63, 0.74] |
| Qwen2.5-Omni | RAVDESS | follow the more confident cue | 0.29 [0.26, 0.31] | 0.71 [0.67, 0.75] |
| MiniCPM-o 4.5 | RAVDESS | model's AV answer | 0.27 [0.25, 0.30] | — |
| MiniCPM-o 4.5 | RAVDESS | follow the voice | 0.13 [0.11, 0.14] | 0.60 [0.53, 0.67] |
| MiniCPM-o 4.5 | RAVDESS | follow the face | 0.27 [0.24, 0.30] | 0.88 [0.85, 0.90] |
| MiniCPM-o 4.5 | RAVDESS | follow the more confident cue | 0.20 [0.18, 0.22] | 0.72 [0.67, 0.77] |
| MiniCPM-o 2.6 | RAVDESS | model's AV answer | 0.19 [0.17, 0.22] | — |
| MiniCPM-o 2.6 | RAVDESS | follow the voice | 0.11 [0.09, 0.12] | 0.39 [0.35, 0.44] |
| MiniCPM-o 2.6 | RAVDESS | follow the face | 0.18 [0.16, 0.21] | 0.97 [0.95, 0.98] |
| MiniCPM-o 2.6 | RAVDESS | follow the more confident cue | 0.21 [0.18, 0.23] | 0.87 [0.83, 0.90] |
| Baichuan-Omni-1.5 | RAVDESS | model's AV answer | 0.29 [0.26, 0.32] | — |
| Baichuan-Omni-1.5 | RAVDESS | follow the voice | 0.12 [0.11, 0.14] | 0.53 [0.45, 0.60] |
| Baichuan-Omni-1.5 | RAVDESS | follow the face | 0.29 [0.26, 0.32] | 0.90 [0.88, 0.93] |
| Baichuan-Omni-1.5 | RAVDESS | follow the more confident cue | 0.21 [0.19, 0.23] | 0.67 [0.61, 0.72] |

## C. R recalibrated after pooling (same AV calibration budget as M)

| Model | Dataset | gap H−M | R / R recalibrated | combination R′−M | cue-first share: R / R′ | Shapley share: R / R′ |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.56 [0.53, 0.58] | -1.90 / -1.89 | 0.09 [0.08, 0.11] | 85% / 83% | 88% / 87% |
| MiniCPM-o 4.5 | CREMA-D | 0.57 [0.55, 0.60] | -1.98 / -1.97 | 0.03 [0.01, 0.04] | 97% / 95% | 96% / 95% |
| MiniCPM-o 2.6 | CREMA-D | 0.69 [0.65, 0.72] | -2.05 / -2.04 | 0.07 [0.06, 0.08] | 91% / 90% | 92% / 91% |
| Baichuan-Omni-1.5 | CREMA-D | 0.65 [0.62, 0.68] | -2.06 / -2.06 | 0.02 [0.01, 0.03] | 98% / 97% | 83% / 83% |
| Qwen2.5-Omni | RAVDESS | 1.38 [1.29, 1.46] | -2.35 / -2.32 | 0.11 [0.07, 0.15] | 94% / 92% | 91% / 90% |
| MiniCPM-o 4.5 | RAVDESS | 1.44 [1.38, 1.49] | -2.57 / -2.53 | -0.04 [-0.07, -0.01] | 105% / 103% | 100% / 99% |
| MiniCPM-o 2.6 | RAVDESS | 1.42 [1.33, 1.49] | -2.47 / -2.45 | 0.02 [0.00, 0.04] | 100% / 99% | 96% / 96% |
| Baichuan-Omni-1.5 | RAVDESS | 1.70 [1.61, 1.78] | -2.70 / -2.67 | 0.08 [0.07, 0.09] | 97% / 95% | 87% / 86% |

## D. Table 1 after calibration (cross-fitted): model / base rates

| Model | Dataset | A | V | AV |
|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | -2.07 / -2.27 | -1.98 / -2.54 | -1.98 / -2.53 |
| MiniCPM-o 4.5 | CREMA-D | -2.10 / -2.27 | -1.99 / -2.54 | -2.00 / -2.53 |
| MiniCPM-o 2.6 | CREMA-D | -2.12 / -2.27 | -2.10 / -2.54 | -2.11 / -2.53 |
| Baichuan-Omni-1.5 | CREMA-D | -2.27 / -2.27 | -1.98 / -2.54 | -2.07 / -2.53 |
| Qwen2.5-Omni | RAVDESS | -2.48 / -2.97 | -2.45 / -2.97 | -2.43 / -2.98 |
| MiniCPM-o 4.5 | RAVDESS | -2.74 / -2.97 | -2.50 / -2.97 | -2.49 / -2.98 |
| MiniCPM-o 2.6 | RAVDESS | -2.75 / -2.97 | -2.47 / -2.97 | -2.47 / -2.98 |
| Baichuan-Omni-1.5 | RAVDESS | -2.94 / -2.97 | -2.57 / -2.97 | -2.75 / -2.98 |
