# Probing: Qwen2.5-Omni-7B, EmotionTalk (cross-validated by speaker)

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over dialogues. Zero-shot + calibration is fitted on the same training clips.

## A (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.33 [-2.43, -2.22] | -0.80 [-0.89, -0.72] |
| zero-shot answer | -1.88 [-2.00, -1.76] | -0.36 [-0.43, -0.29] |
| zero-shot + calibration | -1.52 [-1.61, -1.43] | — |
| probe: audio encoder | -1.79 [-1.90, -1.68] | -0.27 [-0.34, -0.20] |
| probe: language model, layer 7 (answer position) | -1.85 [-1.96, -1.73] | -0.32 [-0.40, -0.25] |
| probe: language model, layer 14 (answer position) | -1.69 [-1.79, -1.59] | -0.16 [-0.23, -0.10] |
| probe: language model, layer 21 (answer position) | -1.62 [-1.72, -1.53] | -0.10 [-0.15, -0.05] |
| probe: language model, layer 28 (answer position) | -1.61 [-1.72, -1.51] | -0.09 [-0.14, -0.04] |

L2 strength chosen on validation: speaker 02 0.01, speaker 13 0.01, speaker 20 0.01, speaker 21 0.01

## V (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.61, -2.43] | -0.55 [-0.64, -0.45] |
| zero-shot answer | -3.04 [-3.40, -2.69] | -1.07 [-1.36, -0.81] |
| zero-shot + calibration | -1.98 [-2.11, -1.84] | — |
| probe: vision encoder | -2.60 [-2.71, -2.48] | -0.62 [-0.73, -0.51] |
| probe: language model, layer 7 (answer position) | -2.33 [-2.44, -2.21] | -0.35 [-0.43, -0.26] |
| probe: language model, layer 14 (answer position) | -2.55 [-2.74, -2.37] | -0.57 [-0.73, -0.43] |
| probe: language model, layer 21 (answer position) | -2.26 [-2.39, -2.14] | -0.29 [-0.37, -0.21] |
| probe: language model, layer 28 (answer position) | -2.47 [-2.65, -2.30] | -0.49 [-0.60, -0.38] |

L2 strength chosen on validation: speaker 02 1.0, speaker 13 0.1, speaker 20 0.01, speaker 21 0.1

## AV (1929 clips, speaker folds)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.61 [-2.70, -2.51] | -0.94 [-1.04, -0.84] |
| zero-shot answer | -1.87 [-2.05, -1.68] | -0.20 [-0.28, -0.11] |
| zero-shot + calibration | -1.67 [-1.77, -1.55] | — |
| probe: audio encoder | -2.14 [-2.23, -2.05] | -0.47 [-0.56, -0.39] |
| probe: vision encoder | -2.65 [-2.75, -2.55] | -0.98 [-1.08, -0.88] |
| probe: language model, layer 7 (answer position) | -2.22 [-2.35, -2.09] | -0.56 [-0.66, -0.47] |
| probe: language model, layer 14 (answer position) | -2.08 [-2.22, -1.95] | -0.42 [-0.50, -0.33] |
| probe: language model, layer 21 (answer position) | -1.85 [-1.95, -1.74] | -0.18 [-0.24, -0.12] |
| probe: language model, layer 28 (answer position) | -1.84 [-1.95, -1.71] | -0.17 [-0.23, -0.11] |

L2 strength chosen on validation: speaker 02 0.01, speaker 13 0.01, speaker 20 0.01, speaker 21 0.01

