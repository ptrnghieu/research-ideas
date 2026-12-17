# Probing: MiniCPM-o-2.6, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.03 [-0.04, -0.03] |
| zero-shot answer | -1.76 [-1.88, -1.64] | 0.53 [0.41, 0.65] |
| zero-shot + calibration | -2.30 [-2.40, -2.19] | — |
| probe: audio encoder | -2.34 [-2.45, -2.23] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 7 (answer position) | -2.34 [-2.44, -2.23] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 14 (answer position) | -2.33 [-2.44, -2.23] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 21 (answer position) | -2.34 [-2.45, -2.23] | -0.04 [-0.05, -0.04] |
| probe: language model, layer 28 (answer position) | -2.34 [-2.44, -2.23] | -0.04 [-0.05, -0.03] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.01 [-0.02, -0.01] |
| zero-shot answer | -4.59 [-5.03, -4.16] | -2.08 [-2.50, -1.70] |
| zero-shot + calibration | -2.51 [-2.60, -2.42] | — |
| probe: vision encoder | -2.56 [-2.64, -2.47] | -0.05 [-0.08, -0.02] |
| probe: language model, layer 7 (answer position) | -2.56 [-2.65, -2.48] | -0.05 [-0.07, -0.03] |
| probe: language model, layer 14 (answer position) | -2.55 [-2.64, -2.47] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 21 (answer position) | -2.50 [-2.59, -2.41] | 0.01 [-0.00, 0.02] |
| probe: language model, layer 28 (answer position) | -2.52 [-2.60, -2.43] | -0.01 [-0.02, 0.00] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -0.04 [-0.04, -0.03] |
| zero-shot answer | -3.00 [-3.28, -2.70] | -0.43 [-0.70, -0.16] |
| zero-shot + calibration | -2.57 [-2.66, -2.48] | — |
| probe: audio encoder | -2.61 [-2.71, -2.52] | -0.04 [-0.06, -0.03] |
| probe: vision encoder | -2.66 [-2.75, -2.58] | -0.10 [-0.12, -0.07] |
| probe: language model, layer 7 (answer position) | -2.66 [-2.75, -2.58] | -0.09 [-0.12, -0.06] |
| probe: language model, layer 14 (answer position) | -2.61 [-2.70, -2.52] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 21 (answer position) | -2.61 [-2.70, -2.52] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 28 (answer position) | -2.62 [-2.71, -2.53] | -0.05 [-0.06, -0.04] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

