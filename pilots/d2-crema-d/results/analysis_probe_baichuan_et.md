# Probing: Baichuan-Omni-1.5, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.36 [-0.42, -0.31] |
| zero-shot answer | -2.10 [-2.20, -1.98] | -0.13 [-0.18, -0.08] |
| zero-shot + calibration | -1.97 [-2.07, -1.86] | — |
| probe: language model, layer 7 (answer position) | -1.99 [-2.08, -1.89] | -0.02 [-0.08, 0.04] |
| probe: language model, layer 14 (answer position) | -1.94 [-2.04, -1.85] | 0.03 [-0.03, 0.08] |
| probe: language model, layer 21 (answer position) | -1.92 [-2.02, -1.82] | 0.05 [0.01, 0.09] |
| probe: language model, layer 28 (answer position) | -1.94 [-2.03, -1.85] | 0.03 [-0.01, 0.07] |

L2 strength chosen on validation: speaker 02 0.1, speaker 13 0.1, speaker 20 0.1, speaker 21 0.1

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.72 [-0.82, -0.64] |
| zero-shot answer | -1.95 [-2.12, -1.78] | -0.15 [-0.29, -0.04] |
| zero-shot + calibration | -1.80 [-1.92, -1.68] | — |
| probe: language model, layer 7 (answer position) | -2.48 [-2.57, -2.40] | -0.69 [-0.80, -0.57] |
| probe: language model, layer 14 (answer position) | -2.31 [-2.39, -2.23] | -0.51 [-0.61, -0.42] |
| probe: language model, layer 21 (answer position) | -2.02 [-2.12, -1.92] | -0.22 [-0.28, -0.16] |
| probe: language model, layer 28 (answer position) | -2.05 [-2.15, -1.95] | -0.25 [-0.32, -0.19] |

L2 strength chosen on validation: speaker 02 0.1, speaker 13 0.1, speaker 20 0.1, speaker 21 0.1

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -0.72 [-0.80, -0.64] |
| zero-shot answer | -1.89 [-2.03, -1.75] | -0.01 [-0.07, 0.05] |
| zero-shot + calibration | -1.89 [-2.01, -1.76] | — |
| probe: language model, layer 7 (answer position) | -2.36 [-2.46, -2.27] | -0.48 [-0.56, -0.38] |
| probe: language model, layer 14 (answer position) | -2.27 [-2.37, -2.18] | -0.39 [-0.46, -0.31] |
| probe: language model, layer 21 (answer position) | -2.07 [-2.20, -1.93] | -0.18 [-0.28, -0.10] |
| probe: language model, layer 28 (answer position) | -2.03 [-2.15, -1.92] | -0.15 [-0.21, -0.09] |

L2 strength chosen on validation: speaker 02 0.01, speaker 13 0.1, speaker 20 0.1, speaker 21 0.1

