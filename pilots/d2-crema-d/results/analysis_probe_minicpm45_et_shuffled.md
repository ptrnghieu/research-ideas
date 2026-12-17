# Probing: MiniCPM-o-4.5, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.01 [-0.01, -0.01] |
| zero-shot answer | -2.36 [-2.64, -2.08] | -0.04 [-0.26, 0.18] |
| zero-shot + calibration | -2.32 [-2.43, -2.21] | — |
| probe: audio encoder | -2.33 [-2.44, -2.22] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 9 (answer position) | -2.36 [-2.46, -2.25] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 18 (answer position) | -2.33 [-2.43, -2.22] | -0.01 [-0.02, -0.00] |
| probe: language model, layer 27 (answer position) | -2.33 [-2.44, -2.22] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 36 (answer position) | -2.33 [-2.44, -2.23] | -0.02 [-0.02, -0.01] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.01 [-0.02, -0.01] |
| zero-shot answer | -3.06 [-3.41, -2.72] | -0.55 [-0.89, -0.25] |
| zero-shot + calibration | -2.51 [-2.60, -2.42] | — |
| probe: vision encoder | -2.59 [-2.70, -2.48] | -0.08 [-0.12, -0.05] |
| probe: language model, layer 9 (answer position) | -2.58 [-2.67, -2.50] | -0.08 [-0.09, -0.06] |
| probe: language model, layer 18 (answer position) | -2.55 [-2.64, -2.46] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 27 (answer position) | -2.54 [-2.64, -2.44] | -0.03 [-0.05, -0.02] |
| probe: language model, layer 36 (answer position) | -2.55 [-2.65, -2.46] | -0.04 [-0.05, -0.03] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -0.02 [-0.02, -0.02] |
| zero-shot answer | -1.97 [-2.18, -1.75] | 0.61 [0.44, 0.79] |
| zero-shot + calibration | -2.58 [-2.68, -2.49] | — |
| probe: audio encoder | -2.67 [-2.76, -2.59] | -0.09 [-0.12, -0.06] |
| probe: vision encoder | -2.61 [-2.70, -2.52] | -0.02 [-0.04, -0.00] |
| probe: language model, layer 9 (answer position) | -2.65 [-2.75, -2.56] | -0.07 [-0.09, -0.04] |
| probe: language model, layer 18 (answer position) | -2.60 [-2.70, -2.52] | -0.02 [-0.03, -0.01] |
| probe: language model, layer 27 (answer position) | -2.60 [-2.70, -2.51] | -0.02 [-0.03, -0.01] |
| probe: language model, layer 36 (answer position) | -2.61 [-2.71, -2.52] | -0.03 [-0.04, -0.02] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

