# Probing: Qwen2.5-Omni-7B, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | -0.17 [-0.21, -0.13] |
| zero-shot answer | -3.48 [-3.66, -3.31] | -1.44 [-1.57, -1.31] |
| zero-shot + calibration | -2.04 [-2.10, -1.99] | — |
| perception-only fine-tuned answer | -1.66 [-1.70, -1.62] | 0.38 [0.35, 0.41] |
| probe: audio encoder | -1.69 [-1.73, -1.65] | 0.35 [0.32, 0.38] |
| probe: language model, layer 7 (answer position) | -1.71 [-1.74, -1.67] | 0.33 [0.30, 0.37] |
| probe: language model, layer 14 (answer position) | -1.71 [-1.75, -1.67] | 0.33 [0.30, 0.36] |
| probe: language model, layer 21 (answer position) | -1.72 [-1.76, -1.68] | 0.32 [0.29, 0.35] |
| probe: language model, layer 28 (answer position) | -1.72 [-1.76, -1.68] | 0.32 [0.28, 0.35] |

L2 strength chosen on validation: audio 0.001, h7 0.001, h14 0.001, h21 0.001, h28 0.001

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.51 [-0.57, -0.45] |
| zero-shot answer | -3.37 [-3.58, -3.17] | -1.36 [-1.54, -1.18] |
| zero-shot + calibration | -2.01 [-2.06, -1.95] | — |
| perception-only fine-tuned answer | -1.82 [-1.89, -1.76] | 0.18 [0.14, 0.23] |
| probe: vision encoder | -2.13 [-2.20, -2.05] | -0.12 [-0.19, -0.05] |
| probe: language model, layer 7 (answer position) | -2.05 [-2.12, -1.98] | -0.04 [-0.10, 0.01] |
| probe: language model, layer 14 (answer position) | -1.93 [-2.00, -1.87] | 0.07 [0.02, 0.12] |
| probe: language model, layer 21 (answer position) | -1.87 [-1.93, -1.81] | 0.14 [0.10, 0.17] |
| probe: language model, layer 28 (answer position) | -1.89 [-1.95, -1.82] | 0.12 [0.09, 0.15] |

L2 strength chosen on validation: visual 0.1, h7 0.01, h14 0.01, h21 0.01, h28 0.01

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.52 [-0.60, -0.43] |
| zero-shot answer | -3.28 [-3.44, -3.13] | -1.28 [-1.42, -1.16] |
| zero-shot + calibration | -2.00 [-2.06, -1.93] | — |
| perception-only fine-tuned answer | -1.63 [-1.69, -1.56] | 0.37 [0.33, 0.40] |
| probe: audio encoder | -1.69 [-1.78, -1.59] | 0.31 [0.25, 0.37] |
| probe: vision encoder | -2.12 [-2.20, -2.05] | -0.13 [-0.20, -0.05] |
| probe: language model, layer 7 (answer position) | -1.59 [-1.67, -1.50] | 0.41 [0.37, 0.46] |
| probe: language model, layer 14 (answer position) | -1.58 [-1.66, -1.50] | 0.41 [0.37, 0.46] |
| probe: language model, layer 21 (answer position) | -1.58 [-1.65, -1.50] | 0.42 [0.39, 0.46] |
| probe: language model, layer 28 (answer position) | -1.56 [-1.65, -1.48] | 0.43 [0.39, 0.47] |

L2 strength chosen on validation: audio 0.001, visual 0.1, h7 0.001, h14 0.001, h21 0.001, h28 0.001

