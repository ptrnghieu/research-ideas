# Probing: Baichuan-Omni-1.5, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.02 [-0.03, -0.02] |
| zero-shot answer | -2.10 [-2.20, -1.98] | 0.21 [0.11, 0.31] |
| zero-shot + calibration | -2.30 [-2.41, -2.20] | — |
| probe: language model, layer 7 (answer position) | -2.33 [-2.44, -2.23] | -0.03 [-0.03, -0.02] |
| probe: language model, layer 14 (answer position) | -2.33 [-2.44, -2.23] | -0.03 [-0.04, -0.02] |
| probe: language model, layer 21 (answer position) | -2.33 [-2.43, -2.22] | -0.02 [-0.03, -0.02] |
| probe: language model, layer 28 (answer position) | -2.33 [-2.43, -2.22] | -0.02 [-0.03, -0.02] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.02 [-0.03, -0.02] |
| zero-shot answer | -1.95 [-2.12, -1.78] | 0.55 [0.38, 0.69] |
| zero-shot + calibration | -2.50 [-2.59, -2.41] | — |
| probe: language model, layer 7 (answer position) | -2.52 [-2.61, -2.44] | -0.03 [-0.04, -0.01] |
| probe: language model, layer 14 (answer position) | -2.50 [-2.59, -2.41] | 0.00 [-0.01, 0.01] |
| probe: language model, layer 21 (answer position) | -2.55 [-2.64, -2.46] | -0.05 [-0.06, -0.04] |
| probe: language model, layer 28 (answer position) | -2.51 [-2.61, -2.42] | -0.01 [-0.02, -0.00] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -0.02 [-0.03, -0.02] |
| zero-shot answer | -1.89 [-2.03, -1.75] | 0.69 [0.57, 0.80] |
| zero-shot + calibration | -2.58 [-2.67, -2.49] | — |
| probe: language model, layer 7 (answer position) | -2.61 [-2.72, -2.52] | -0.03 [-0.05, -0.01] |
| probe: language model, layer 14 (answer position) | -2.64 [-2.74, -2.55] | -0.06 [-0.08, -0.04] |
| probe: language model, layer 21 (answer position) | -2.61 [-2.70, -2.51] | -0.03 [-0.03, -0.02] |
| probe: language model, layer 28 (answer position) | -2.60 [-2.69, -2.50] | -0.02 [-0.02, -0.01] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

