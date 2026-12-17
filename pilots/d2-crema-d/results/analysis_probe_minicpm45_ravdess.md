# Probing: MiniCPM-o-4.5, RAVDESS

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.98 [-3.01, -2.95] | -0.23 [-0.34, -0.13] |
| zero-shot answer | -5.10 [-5.76, -4.51] | -2.35 [-2.95, -1.82] |
| zero-shot + calibration | -2.74 [-2.82, -2.67] | — |
| probe: audio encoder | -1.92 [-2.06, -1.79] | 0.82 [0.63, 1.00] |
| probe: language model, layer 9 (answer position) | -1.92 [-2.00, -1.83] | 0.83 [0.72, 0.95] |
| probe: language model, layer 18 (answer position) | -1.86 [-1.95, -1.78] | 0.88 [0.77, 1.00] |
| probe: language model, layer 27 (answer position) | -1.90 [-1.99, -1.80] | 0.85 [0.73, 0.98] |
| probe: language model, layer 36 (answer position) | -1.90 [-2.00, -1.80] | 0.84 [0.69, 1.00] |

L2 strength chosen on validation: audio 0.01, h9 0.01, h18 0.01, h27 0.01, h36 0.01

## V (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -3.00 [-3.06, -2.95] | -0.48 [-0.55, -0.39] |
| zero-shot answer | -4.15 [-4.58, -3.72] | -1.62 [-1.95, -1.30] |
| zero-shot + calibration | -2.53 [-2.67, -2.41] | — |
| probe: vision encoder | -2.85 [-2.93, -2.77] | -0.32 [-0.40, -0.25] |
| probe: language model, layer 9 (answer position) | -2.61 [-2.93, -2.32] | -0.08 [-0.35, 0.11] |
| probe: language model, layer 18 (answer position) | -2.67 [-3.34, -2.09] | -0.14 [-0.68, 0.33] |
| probe: language model, layer 27 (answer position) | -2.19 [-2.43, -1.97] | 0.34 [0.12, 0.48] |
| probe: language model, layer 36 (answer position) | -2.16 [-2.32, -2.00] | 0.37 [0.21, 0.52] |

L2 strength chosen on validation: visual 1.0, h9 0.1, h18 0.01, h27 0.01, h36 0.01

## AV (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.99 [-3.00, -2.97] | -0.40 [-0.49, -0.31] |
| zero-shot answer | -4.80 [-5.44, -4.18] | -2.21 [-2.76, -1.70] |
| zero-shot + calibration | -2.58 [-2.69, -2.48] | — |
| probe: audio encoder | -1.80 [-1.87, -1.73] | 0.78 [0.64, 0.92] |
| probe: vision encoder | -2.84 [-2.88, -2.79] | -0.25 [-0.31, -0.19] |
| probe: language model, layer 9 (answer position) | -1.83 [-1.96, -1.72] | 0.76 [0.66, 0.85] |
| probe: language model, layer 18 (answer position) | -1.75 [-1.88, -1.63] | 0.83 [0.75, 0.91] |
| probe: language model, layer 27 (answer position) | -1.74 [-1.94, -1.56] | 0.85 [0.71, 0.98] |
| probe: language model, layer 36 (answer position) | -1.83 [-2.05, -1.61] | 0.76 [0.61, 0.93] |

L2 strength chosen on validation: audio 0.01, visual 1.0, h9 0.01, h18 0.01, h27 0.01, h36 0.01

