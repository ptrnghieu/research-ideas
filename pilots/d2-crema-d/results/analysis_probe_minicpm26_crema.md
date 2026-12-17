# Probing: MiniCPM-o-2.6, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | -0.13 [-0.16, -0.10] |
| zero-shot answer | -3.98 [-4.16, -3.80] | -1.90 [-2.04, -1.77] |
| zero-shot + calibration | -2.08 [-2.13, -2.03] | — |
| probe: audio encoder | -1.71 [-1.74, -1.67] | 0.37 [0.34, 0.41] |
| probe: language model, layer 7 (answer position) | -1.77 [-1.80, -1.73] | 0.31 [0.29, 0.34] |
| probe: language model, layer 14 (answer position) | -1.79 [-1.83, -1.74] | 0.29 [0.27, 0.32] |
| probe: language model, layer 21 (answer position) | -1.78 [-1.83, -1.74] | 0.30 [0.28, 0.32] |
| probe: language model, layer 28 (answer position) | -1.79 [-1.83, -1.75] | 0.29 [0.27, 0.31] |

L2 strength chosen on validation: audio 0.001, h7 0.01, h14 0.01, h21 0.01, h28 0.01

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.37 [-0.45, -0.30] |
| zero-shot answer | -6.19 [-6.52, -5.89] | -4.05 [-4.34, -3.76] |
| zero-shot + calibration | -2.15 [-2.21, -2.08] | — |
| probe: vision encoder | -2.12 [-2.19, -2.04] | 0.02 [-0.04, 0.09] |
| probe: language model, layer 7 (answer position) | -2.08 [-2.18, -1.97] | 0.06 [-0.04, 0.17] |
| probe: language model, layer 14 (answer position) | -1.97 [-2.05, -1.89] | 0.17 [0.10, 0.24] |
| probe: language model, layer 21 (answer position) | -1.88 [-1.96, -1.82] | 0.26 [0.21, 0.31] |
| probe: language model, layer 28 (answer position) | -1.89 [-1.96, -1.83] | 0.25 [0.22, 0.29] |

L2 strength chosen on validation: visual 0.1, h7 0.01, h14 0.01, h21 0.01, h28 0.01

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.37 [-0.45, -0.29] |
| zero-shot answer | -6.02 [-6.33, -5.77] | -3.88 [-4.17, -3.65] |
| zero-shot + calibration | -2.14 [-2.21, -2.07] | — |
| probe: audio encoder | -1.78 [-1.87, -1.70] | 0.36 [0.27, 0.45] |
| probe: vision encoder | -2.10 [-2.18, -2.03] | 0.04 [-0.02, 0.10] |
| probe: language model, layer 7 (answer position) | -1.70 [-1.79, -1.61] | 0.44 [0.38, 0.50] |
| probe: language model, layer 14 (answer position) | -1.71 [-1.77, -1.64] | 0.43 [0.38, 0.49] |
| probe: language model, layer 21 (answer position) | -1.68 [-1.75, -1.61] | 0.46 [0.42, 0.51] |
| probe: language model, layer 28 (answer position) | -1.68 [-1.76, -1.61] | 0.46 [0.41, 0.51] |

L2 strength chosen on validation: audio 0.001, visual 0.1, h7 0.001, h14 0.01, h21 0.001, h28 0.001

