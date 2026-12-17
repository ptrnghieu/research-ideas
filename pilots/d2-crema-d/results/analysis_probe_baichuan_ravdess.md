# Probing: Baichuan-Omni-1.5, RAVDESS

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.98 [-3.01, -2.95] | -0.04 [-0.10, 0.00] |
| zero-shot answer | -4.89 [-5.05, -4.72] | -1.95 [-2.10, -1.80] |
| zero-shot + calibration | -2.94 [-2.97, -2.90] | — |
| probe: language model, layer 7 (answer position) | -2.28 [-2.31, -2.25] | 0.66 [0.59, 0.71] |
| probe: language model, layer 14 (answer position) | -2.33 [-2.38, -2.26] | 0.61 [0.55, 0.68] |
| probe: language model, layer 21 (answer position) | -2.54 [-2.64, -2.42] | 0.39 [0.29, 0.51] |
| probe: language model, layer 28 (answer position) | -2.56 [-2.69, -2.44] | 0.37 [0.24, 0.50] |

L2 strength chosen on validation: h7 0.01, h14 0.01, h21 0.01, h28 0.01

## V (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -3.00 [-3.06, -2.95] | -0.40 [-0.49, -0.30] |
| zero-shot answer | -3.36 [-3.67, -3.07] | -0.76 [-0.92, -0.60] |
| zero-shot + calibration | -2.60 [-2.75, -2.46] | — |
| probe: language model, layer 7 (answer position) | -2.54 [-2.76, -2.35] | 0.06 [-0.11, 0.19] |
| probe: language model, layer 14 (answer position) | -2.54 [-2.73, -2.35] | 0.06 [-0.03, 0.16] |
| probe: language model, layer 21 (answer position) | -2.28 [-2.56, -2.01] | 0.32 [0.09, 0.53] |
| probe: language model, layer 28 (answer position) | -2.21 [-2.42, -1.99] | 0.39 [0.21, 0.54] |

L2 strength chosen on validation: h7 0.1, h14 0.1, h21 0.01, h28 0.01

## AV (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.99 [-3.00, -2.97] | -0.19 [-0.26, -0.11] |
| zero-shot answer | -3.99 [-4.30, -3.74] | -1.20 [-1.45, -1.01] |
| zero-shot + calibration | -2.80 [-2.88, -2.71] | — |
| probe: language model, layer 7 (answer position) | -2.24 [-2.37, -2.12] | 0.56 [0.48, 0.64] |
| probe: language model, layer 14 (answer position) | -2.16 [-2.40, -1.97] | 0.64 [0.44, 0.78] |
| probe: language model, layer 21 (answer position) | -1.96 [-2.08, -1.86] | 0.84 [0.79, 0.89] |
| probe: language model, layer 28 (answer position) | -1.98 [-2.10, -1.86] | 0.81 [0.77, 0.87] |

L2 strength chosen on validation: h7 0.1, h14 0.01, h21 0.01, h28 0.01

