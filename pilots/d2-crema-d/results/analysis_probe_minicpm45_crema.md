# Probing: MiniCPM-o-4.5, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | -0.14 [-0.17, -0.10] |
| zero-shot answer | -4.32 [-4.55, -4.10] | -2.25 [-2.43, -2.08] |
| zero-shot + calibration | -2.07 [-2.13, -2.01] | — |
| probe: audio encoder | -1.71 [-1.75, -1.67] | 0.36 [0.33, 0.40] |
| probe: language model, layer 9 (answer position) | -1.70 [-1.74, -1.66] | 0.37 [0.33, 0.40] |
| probe: language model, layer 18 (answer position) | -1.71 [-1.75, -1.67] | 0.36 [0.33, 0.40] |
| probe: language model, layer 27 (answer position) | -1.71 [-1.75, -1.68] | 0.36 [0.33, 0.40] |
| probe: language model, layer 36 (answer position) | -1.71 [-1.75, -1.68] | 0.36 [0.33, 0.39] |

L2 strength chosen on validation: audio 0.001, h9 0.001, h18 0.001, h27 0.001, h36 0.001

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.50 [-0.57, -0.45] |
| zero-shot answer | -3.85 [-4.12, -3.58] | -1.84 [-2.08, -1.59] |
| zero-shot + calibration | -2.02 [-2.07, -1.95] | — |
| probe: vision encoder | -2.07 [-2.15, -2.00] | -0.06 [-0.11, -0.01] |
| probe: language model, layer 9 (answer position) | -1.93 [-2.02, -1.85] | 0.09 [0.01, 0.16] |
| probe: language model, layer 18 (answer position) | -1.87 [-1.94, -1.80] | 0.14 [0.08, 0.20] |
| probe: language model, layer 27 (answer position) | -1.85 [-1.92, -1.78] | 0.17 [0.12, 0.23] |
| probe: language model, layer 36 (answer position) | -1.84 [-1.91, -1.78] | 0.17 [0.12, 0.23] |

L2 strength chosen on validation: visual 0.1, h9 0.01, h18 0.01, h27 0.01, h36 0.01

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.51 [-0.59, -0.43] |
| zero-shot answer | -3.97 [-4.26, -3.67] | -1.96 [-2.22, -1.70] |
| zero-shot + calibration | -2.01 [-2.07, -1.94] | — |
| probe: audio encoder | -1.72 [-1.80, -1.64] | 0.29 [0.23, 0.35] |
| probe: vision encoder | -2.08 [-2.15, -2.02] | -0.07 [-0.12, -0.02] |
| probe: language model, layer 9 (answer position) | -1.61 [-1.70, -1.53] | 0.40 [0.36, 0.44] |
| probe: language model, layer 18 (answer position) | -1.53 [-1.62, -1.45] | 0.48 [0.43, 0.52] |
| probe: language model, layer 27 (answer position) | -1.54 [-1.62, -1.47] | 0.47 [0.42, 0.51] |
| probe: language model, layer 36 (answer position) | -1.56 [-1.63, -1.49] | 0.45 [0.41, 0.49] |

L2 strength chosen on validation: audio 0.001, visual 0.1, h9 0.001, h18 0.001, h27 0.001, h36 0.001

