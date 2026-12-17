# Probing: Qwen2.5-Omni-7B, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.03 [-0.03, -0.02] |
| zero-shot answer | -1.88 [-2.00, -1.76] | 0.42 [0.28, 0.56] |
| zero-shot + calibration | -2.30 [-2.41, -2.19] | — |
| probe: audio encoder | -2.33 [-2.44, -2.22] | -0.03 [-0.04, -0.03] |
| probe: language model, layer 7 (answer position) | -2.34 [-2.45, -2.23] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 14 (answer position) | -2.34 [-2.44, -2.23] | -0.04 [-0.04, -0.03] |
| probe: language model, layer 21 (answer position) | -2.33 [-2.44, -2.23] | -0.03 [-0.04, -0.02] |
| probe: language model, layer 28 (answer position) | -2.33 [-2.44, -2.23] | -0.03 [-0.04, -0.03] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.00 [-0.00, -0.00] |
| zero-shot answer | -3.04 [-3.40, -2.69] | -0.52 [-0.84, -0.21] |
| zero-shot + calibration | -2.52 [-2.61, -2.43] | — |
| probe: vision encoder | -2.46 [-2.56, -2.38] | 0.05 [-0.00, 0.11] |
| probe: language model, layer 7 (answer position) | -2.52 [-2.63, -2.42] | -0.00 [-0.04, 0.03] |
| probe: language model, layer 14 (answer position) | -2.54 [-2.62, -2.45] | -0.02 [-0.02, -0.01] |
| probe: language model, layer 21 (answer position) | -2.67 [-2.76, -2.57] | -0.15 [-0.19, -0.10] |
| probe: language model, layer 28 (answer position) | -2.65 [-2.74, -2.55] | -0.13 [-0.17, -0.09] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 0.1, speaker 21 1.0

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -0.02 [-0.03, -0.02] |
| zero-shot answer | -1.87 [-2.05, -1.68] | 0.72 [0.56, 0.88] |
| zero-shot + calibration | -2.58 [-2.67, -2.49] | — |
| probe: audio encoder | -2.62 [-2.72, -2.53] | -0.04 [-0.05, -0.03] |
| probe: vision encoder | -2.60 [-2.70, -2.50] | -0.02 [-0.07, 0.02] |
| probe: language model, layer 7 (answer position) | -2.67 [-2.76, -2.58] | -0.09 [-0.11, -0.06] |
| probe: language model, layer 14 (answer position) | -2.60 [-2.69, -2.51] | -0.02 [-0.03, -0.01] |
| probe: language model, layer 21 (answer position) | -2.62 [-2.72, -2.53] | -0.04 [-0.05, -0.04] |
| probe: language model, layer 28 (answer position) | -2.62 [-2.72, -2.53] | -0.04 [-0.05, -0.04] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 1.0, speaker 20 1.0, speaker 21 1.0

