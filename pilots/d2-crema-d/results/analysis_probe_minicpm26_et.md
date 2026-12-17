# Probing: MiniCPM-o-2.6, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.73 [-0.82, -0.64] |
| zero-shot answer | -1.76 [-1.88, -1.64] | -0.17 [-0.22, -0.12] |
| zero-shot + calibration | -1.60 [-1.69, -1.50] | — |
| probe: audio encoder | -1.96 [-2.07, -1.85] | -0.36 [-0.44, -0.29] |
| probe: language model, layer 7 (answer position) | -1.87 [-1.97, -1.79] | -0.28 [-0.34, -0.22] |
| probe: language model, layer 14 (answer position) | -1.80 [-1.90, -1.71] | -0.20 [-0.27, -0.13] |
| probe: language model, layer 21 (answer position) | -1.58 [-1.69, -1.48] | 0.01 [-0.04, 0.07] |
| probe: language model, layer 28 (answer position) | -1.63 [-1.72, -1.54] | -0.03 [-0.11, 0.03] |

L2 strength chosen on validation: speaker 02 0.01, speaker 13 0.01, speaker 20 0.01, speaker 21 0.01

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.44 [-0.51, -0.37] |
| zero-shot answer | -4.59 [-5.03, -4.16] | -2.51 [-2.92, -2.15] |
| zero-shot + calibration | -2.08 [-2.18, -1.98] | — |
| probe: vision encoder | -2.61 [-2.74, -2.48] | -0.53 [-0.62, -0.43] |
| probe: language model, layer 7 (answer position) | -2.39 [-2.50, -2.29] | -0.31 [-0.38, -0.25] |
| probe: language model, layer 14 (answer position) | -2.48 [-2.57, -2.39] | -0.40 [-0.48, -0.31] |
| probe: language model, layer 21 (answer position) | -2.28 [-2.39, -2.18] | -0.20 [-0.26, -0.14] |
| probe: language model, layer 28 (answer position) | -2.31 [-2.41, -2.21] | -0.23 [-0.30, -0.17] |

L2 strength chosen on validation: speaker 02 0.1, speaker 13 0.1, speaker 20 1.0, speaker 21 0.1

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -0.74 [-0.85, -0.64] |
| zero-shot answer | -3.00 [-3.28, -2.70] | -1.13 [-1.38, -0.90] |
| zero-shot + calibration | -1.86 [-1.97, -1.74] | — |
| probe: audio encoder | -2.15 [-2.24, -2.06] | -0.29 [-0.38, -0.20] |
| probe: vision encoder | -2.69 [-2.78, -2.60] | -0.83 [-0.93, -0.73] |
| probe: language model, layer 7 (answer position) | -2.17 [-2.28, -2.06] | -0.31 [-0.40, -0.23] |
| probe: language model, layer 14 (answer position) | -2.20 [-2.32, -2.08] | -0.34 [-0.43, -0.26] |
| probe: language model, layer 21 (answer position) | -1.99 [-2.09, -1.87] | -0.12 [-0.19, -0.06] |
| probe: language model, layer 28 (answer position) | -2.03 [-2.15, -1.91] | -0.17 [-0.24, -0.10] |

L2 strength chosen on validation: speaker 02 0.01, speaker 13 0.1, speaker 20 0.1, speaker 21 0.01

