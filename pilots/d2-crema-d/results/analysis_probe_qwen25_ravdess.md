# Probing: Qwen2.5-Omni-7B, RAVDESS

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.98 [-3.01, -2.95] | -0.47 [-0.60, -0.34] |
| zero-shot answer | -3.54 [-3.68, -3.41] | -1.03 [-1.07, -1.00] |
| zero-shot + calibration | -2.50 [-2.62, -2.40] | — |
| probe: audio encoder | -1.81 [-1.92, -1.70] | 0.69 [0.56, 0.83] |
| probe: language model, layer 7 (answer position) | -1.82 [-1.91, -1.73] | 0.68 [0.56, 0.80] |
| probe: language model, layer 14 (answer position) | -1.86 [-1.96, -1.76] | 0.65 [0.53, 0.75] |
| probe: language model, layer 21 (answer position) | -1.86 [-2.00, -1.71] | 0.65 [0.49, 0.80] |
| probe: language model, layer 28 (answer position) | -1.87 [-2.04, -1.72] | 0.64 [0.51, 0.75] |

L2 strength chosen on validation: audio 0.01, h7 0.01, h14 0.01, h21 0.01, h28 0.01

## V (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -3.00 [-3.06, -2.95] | -0.49 [-0.62, -0.35] |
| zero-shot answer | -3.97 [-4.43, -3.52] | -1.46 [-1.76, -1.17] |
| zero-shot + calibration | -2.51 [-2.71, -2.35] | — |
| probe: vision encoder | -2.75 [-3.11, -2.44] | -0.24 [-0.54, -0.02] |
| probe: language model, layer 7 (answer position) | -2.94 [-3.65, -2.31] | -0.42 [-0.97, 0.09] |
| probe: language model, layer 14 (answer position) | -2.40 [-2.75, -2.09] | 0.11 [-0.07, 0.31] |
| probe: language model, layer 21 (answer position) | -2.19 [-2.41, -1.99] | 0.32 [0.08, 0.58] |
| probe: language model, layer 28 (answer position) | -2.17 [-2.42, -1.94] | 0.34 [0.11, 0.57] |

L2 strength chosen on validation: visual 0.1, h7 0.01, h14 0.01, h21 0.01, h28 0.01

## AV (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.99 [-3.00, -2.97] | -0.52 [-0.65, -0.37] |
| zero-shot answer | -3.07 [-3.39, -2.82] | -0.61 [-0.76, -0.47] |
| zero-shot + calibration | -2.46 [-2.63, -2.32] | — |
| probe: audio encoder | -1.76 [-1.87, -1.66] | 0.70 [0.46, 0.95] |
| probe: vision encoder | -2.74 [-2.98, -2.50] | -0.28 [-0.57, -0.02] |
| probe: language model, layer 7 (answer position) | -1.76 [-1.91, -1.62] | 0.71 [0.63, 0.79] |
| probe: language model, layer 14 (answer position) | -1.70 [-1.81, -1.60] | 0.77 [0.67, 0.87] |
| probe: language model, layer 21 (answer position) | -1.53 [-1.67, -1.42] | 0.93 [0.85, 1.01] |
| probe: language model, layer 28 (answer position) | -1.54 [-1.65, -1.42] | 0.92 [0.81, 1.04] |

L2 strength chosen on validation: audio 0.01, visual 0.1, h7 0.01, h14 0.01, h21 0.01, h28 0.01

