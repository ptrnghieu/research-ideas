# Probing: MiniCPM-o-2.6, RAVDESS

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.98 [-3.01, -2.95] | -0.23 [-0.30, -0.15] |
| zero-shot answer | -4.62 [-4.87, -4.37] | -1.87 [-2.08, -1.65] |
| zero-shot + calibration | -2.75 [-2.81, -2.70] | — |
| probe: audio encoder | -1.94 [-2.07, -1.81] | 0.82 [0.66, 0.96] |
| probe: language model, layer 7 (answer position) | -2.04 [-2.15, -1.93] | 0.72 [0.59, 0.83] |
| probe: language model, layer 14 (answer position) | -2.07 [-2.16, -1.99] | 0.68 [0.56, 0.79] |
| probe: language model, layer 21 (answer position) | -2.07 [-2.18, -1.96] | 0.68 [0.54, 0.83] |
| probe: language model, layer 28 (answer position) | -2.08 [-2.17, -2.01] | 0.67 [0.56, 0.79] |

L2 strength chosen on validation: audio 0.01, h7 0.01, h14 0.01, h21 0.01, h28 0.01

## V (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -3.00 [-3.06, -2.95] | -0.41 [-0.52, -0.24] |
| zero-shot answer | -5.57 [-6.29, -4.87] | -2.98 [-3.57, -2.44] |
| zero-shot + calibration | -2.59 [-2.81, -2.42] | — |
| probe: vision encoder | -2.99 [-3.45, -2.62] | -0.40 [-0.95, 0.07] |
| probe: language model, layer 7 (answer position) | -2.59 [-2.82, -2.38] | 0.00 [-0.22, 0.22] |
| probe: language model, layer 14 (answer position) | -2.80 [-3.37, -2.36] | -0.21 [-0.71, 0.17] |
| probe: language model, layer 21 (answer position) | -2.58 [-2.92, -2.21] | 0.01 [-0.25, 0.30] |
| probe: language model, layer 28 (answer position) | -2.42 [-2.60, -2.24] | 0.18 [0.04, 0.31] |

L2 strength chosen on validation: visual 0.1, h7 0.1, h14 0.01, h21 0.01, h28 0.1

## AV (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.99 [-3.00, -2.97] | -0.40 [-0.50, -0.28] |
| zero-shot answer | -5.32 [-6.11, -4.62] | -2.74 [-3.51, -2.12] |
| zero-shot + calibration | -2.58 [-2.71, -2.48] | — |
| probe: audio encoder | -1.99 [-2.20, -1.80] | 0.59 [0.34, 0.80] |
| probe: vision encoder | -2.85 [-2.89, -2.81] | -0.27 [-0.35, -0.16] |
| probe: language model, layer 7 (answer position) | -2.09 [-2.47, -1.81] | 0.49 [0.24, 0.69] |
| probe: language model, layer 14 (answer position) | -2.00 [-2.25, -1.82] | 0.58 [0.44, 0.73] |
| probe: language model, layer 21 (answer position) | -1.99 [-2.21, -1.82] | 0.59 [0.46, 0.72] |
| probe: language model, layer 28 (answer position) | -2.02 [-2.20, -1.85] | 0.56 [0.42, 0.72] |

L2 strength chosen on validation: audio 0.01, visual 1.0, h7 0.01, h14 0.01, h21 0.01, h28 0.01

