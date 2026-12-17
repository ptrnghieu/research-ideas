# Probing: Baichuan-Omni-1.5, RAVDESS

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.98 [-3.01, -2.95] | -0.01 [-0.02, -0.00] |
| zero-shot answer | -4.89 [-5.05, -4.72] | -1.93 [-2.08, -1.74] |
| zero-shot + calibration | -2.97 [-2.99, -2.95] | — |
| probe: language model, layer 7 (answer position) | -2.99 [-3.02, -2.97] | -0.02 [-0.03, -0.01] |
| probe: language model, layer 14 (answer position) | -2.99 [-3.02, -2.96] | -0.02 [-0.03, -0.01] |
| probe: language model, layer 21 (answer position) | -2.99 [-3.02, -2.97] | -0.02 [-0.03, -0.02] |
| probe: language model, layer 28 (answer position) | -2.99 [-3.01, -2.97] | -0.02 [-0.03, -0.02] |

L2 strength chosen on validation: h7 1.0, h14 1.0, h21 1.0, h28 1.0

## V (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -3.00 [-3.06, -2.95] | -0.01 [-0.01, -0.01] |
| zero-shot answer | -3.36 [-3.67, -3.07] | -0.37 [-0.62, -0.13] |
| zero-shot + calibration | -2.99 [-3.05, -2.94] | — |
| probe: language model, layer 7 (answer position) | -3.00 [-3.06, -2.95] | -0.01 [-0.03, 0.00] |
| probe: language model, layer 14 (answer position) | -3.02 [-3.08, -2.96] | -0.03 [-0.04, -0.01] |
| probe: language model, layer 21 (answer position) | -3.01 [-3.06, -2.96] | -0.02 [-0.03, -0.01] |
| probe: language model, layer 28 (answer position) | -3.02 [-3.06, -2.98] | -0.03 [-0.04, -0.01] |

L2 strength chosen on validation: h7 1.0, h14 1.0, h21 1.0, h28 1.0

## AV (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.99 [-3.00, -2.97] | -0.00 [-0.00, -0.00] |
| zero-shot answer | -3.99 [-4.30, -3.74] | -1.01 [-1.31, -0.76] |
| zero-shot + calibration | -2.98 [-3.00, -2.97] | — |
| probe: language model, layer 7 (answer position) | -2.99 [-3.01, -2.98] | -0.01 [-0.02, 0.00] |
| probe: language model, layer 14 (answer position) | -2.97 [-2.99, -2.96] | 0.01 [-0.00, 0.03] |
| probe: language model, layer 21 (answer position) | -2.98 [-2.99, -2.97] | 0.00 [-0.01, 0.01] |
| probe: language model, layer 28 (answer position) | -2.99 [-3.00, -2.98] | -0.01 [-0.02, 0.01] |

L2 strength chosen on validation: h7 1.0, h14 1.0, h21 1.0, h28 1.0

