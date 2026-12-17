# Probing: Baichuan-Omni-1.5, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| zero-shot answer | -3.05 [-3.24, -2.86] | -0.84 [-0.97, -0.73] |
| zero-shot + calibration | -2.21 [-2.28, -2.14] | — |
| probe: language model, layer 7 (answer position) | -1.86 [-1.91, -1.81] | 0.35 [0.32, 0.38] |
| probe: language model, layer 14 (answer position) | -1.89 [-1.95, -1.83] | 0.32 [0.29, 0.35] |
| probe: language model, layer 21 (answer position) | -1.95 [-2.00, -1.90] | 0.26 [0.23, 0.28] |
| probe: language model, layer 28 (answer position) | -1.98 [-2.04, -1.93] | 0.23 [0.20, 0.25] |

L2 strength chosen on validation: h7 0.01, h14 0.01, h21 0.01, h28 0.01

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.47 [-0.54, -0.40] |
| zero-shot answer | -2.45 [-2.57, -2.36] | -0.41 [-0.49, -0.32] |
| zero-shot + calibration | -2.05 [-2.11, -1.99] | — |
| probe: language model, layer 7 (answer position) | -1.94 [-2.02, -1.87] | 0.11 [0.07, 0.16] |
| probe: language model, layer 14 (answer position) | -1.92 [-2.00, -1.84] | 0.13 [0.07, 0.19] |
| probe: language model, layer 21 (answer position) | -1.88 [-1.96, -1.81] | 0.17 [0.12, 0.21] |
| probe: language model, layer 28 (answer position) | -1.86 [-1.93, -1.79] | 0.19 [0.15, 0.24] |

L2 strength chosen on validation: h7 0.01, h14 0.01, h21 0.01, h28 0.01

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.39 [-0.45, -0.33] |
| zero-shot answer | -2.68 [-2.83, -2.55] | -0.56 [-0.68, -0.44] |
| zero-shot + calibration | -2.12 [-2.17, -2.08] | — |
| probe: language model, layer 7 (answer position) | -1.71 [-1.78, -1.64] | 0.42 [0.36, 0.47] |
| probe: language model, layer 14 (answer position) | -1.76 [-1.83, -1.69] | 0.36 [0.31, 0.41] |
| probe: language model, layer 21 (answer position) | -1.76 [-1.83, -1.69] | 0.36 [0.31, 0.42] |
| probe: language model, layer 28 (answer position) | -1.79 [-1.86, -1.73] | 0.33 [0.29, 0.38] |

L2 strength chosen on validation: h7 0.01, h14 0.01, h21 0.01, h28 0.01

