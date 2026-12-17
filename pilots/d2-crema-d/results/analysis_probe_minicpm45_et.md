# Probing: MiniCPM-o-4.5, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.61 [-0.68, -0.53] |
| zero-shot answer | -2.36 [-2.64, -2.08] | -0.64 [-0.86, -0.42] |
| zero-shot + calibration | -1.72 [-1.82, -1.62] | — |
| probe: audio encoder | -1.83 [-1.92, -1.74] | -0.11 [-0.17, -0.04] |
| probe: language model, layer 9 (answer position) | -1.98 [-2.06, -1.90] | -0.26 [-0.34, -0.18] |
| probe: language model, layer 18 (answer position) | -1.89 [-1.98, -1.79] | -0.17 [-0.27, -0.07] |
| probe: language model, layer 27 (answer position) | -1.76 [-1.86, -1.68] | -0.04 [-0.12, 0.03] |
| probe: language model, layer 36 (answer position) | -1.75 [-1.86, -1.63] | -0.02 [-0.12, 0.07] |

L2 strength chosen on validation: speaker 02 0.01, speaker 13 0.01, speaker 20 0.01, speaker 21 0.01

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.80 [-0.90, -0.70] |
| zero-shot answer | -3.06 [-3.41, -2.72] | -1.33 [-1.63, -1.08] |
| zero-shot + calibration | -1.72 [-1.85, -1.59] | — |
| probe: vision encoder | -2.32 [-2.42, -2.22] | -0.60 [-0.69, -0.51] |
| probe: language model, layer 9 (answer position) | -2.17 [-2.29, -2.05] | -0.44 [-0.51, -0.38] |
| probe: language model, layer 18 (answer position) | -2.03 [-2.15, -1.92] | -0.31 [-0.37, -0.25] |
| probe: language model, layer 27 (answer position) | -2.02 [-2.17, -1.87] | -0.30 [-0.38, -0.22] |
| probe: language model, layer 36 (answer position) | -2.08 [-2.25, -1.91] | -0.35 [-0.46, -0.26] |

L2 strength chosen on validation: speaker 02 0.1, speaker 13 0.1, speaker 20 0.1, speaker 21 0.1

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -1.05 [-1.15, -0.95] |
| zero-shot answer | -1.97 [-2.18, -1.75] | -0.41 [-0.52, -0.31] |
| zero-shot + calibration | -1.56 [-1.68, -1.42] | — |
| probe: audio encoder | -2.09 [-2.18, -2.00] | -0.53 [-0.63, -0.44] |
| probe: vision encoder | -2.71 [-2.85, -2.58] | -1.15 [-1.30, -1.02] |
| probe: language model, layer 9 (answer position) | -2.22 [-2.32, -2.11] | -0.66 [-0.76, -0.57] |
| probe: language model, layer 18 (answer position) | -2.00 [-2.13, -1.87] | -0.44 [-0.54, -0.34] |
| probe: language model, layer 27 (answer position) | -1.76 [-1.88, -1.62] | -0.20 [-0.26, -0.15] |
| probe: language model, layer 36 (answer position) | -1.78 [-1.92, -1.63] | -0.22 [-0.28, -0.17] |

L2 strength chosen on validation: speaker 02 0.01, speaker 13 0.01, speaker 20 0.01, speaker 21 0.01

