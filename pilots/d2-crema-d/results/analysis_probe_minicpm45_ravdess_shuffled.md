# Probing: MiniCPM-o-4.5, RAVDESS

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.98 [-3.01, -2.95] | -0.03 [-0.03, -0.02] |
| zero-shot answer | -5.10 [-5.76, -4.51] | -2.14 [-2.82, -1.54] |
| zero-shot + calibration | -2.95 [-2.98, -2.93] | — |
| probe: audio encoder | -2.98 [-3.02, -2.95] | -0.03 [-0.04, -0.02] |
| probe: language model, layer 9 (answer position) | -2.98 [-3.01, -2.96] | -0.03 [-0.04, -0.02] |
| probe: language model, layer 18 (answer position) | -3.00 [-3.02, -2.97] | -0.04 [-0.05, -0.03] |
| probe: language model, layer 27 (answer position) | -2.98 [-3.01, -2.95] | -0.03 [-0.04, -0.02] |
| probe: language model, layer 36 (answer position) | -2.98 [-3.01, -2.95] | -0.03 [-0.04, -0.02] |

L2 strength chosen on validation: audio 1.0, h9 1.0, h18 1.0, h27 1.0, h36 1.0

## V (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -3.00 [-3.06, -2.95] | -0.01 [-0.01, -0.01] |
| zero-shot answer | -4.15 [-4.58, -3.72] | -1.15 [-1.52, -0.76] |
| zero-shot + calibration | -3.00 [-3.05, -2.94] | — |
| probe: vision encoder | -3.03 [-3.07, -2.99] | -0.03 [-0.05, -0.01] |
| probe: language model, layer 9 (answer position) | -3.00 [-3.05, -2.95] | -0.00 [-0.01, 0.01] |
| probe: language model, layer 18 (answer position) | -3.00 [-3.06, -2.95] | -0.00 [-0.01, 0.00] |
| probe: language model, layer 27 (answer position) | -3.01 [-3.07, -2.96] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 36 (answer position) | -3.01 [-3.06, -2.96] | -0.01 [-0.02, -0.00] |

L2 strength chosen on validation: visual 1.0, h9 1.0, h18 1.0, h27 1.0, h36 1.0

## AV (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.99 [-3.00, -2.97] | -0.02 [-0.02, -0.01] |
| zero-shot answer | -4.80 [-5.44, -4.18] | -1.83 [-2.46, -1.23] |
| zero-shot + calibration | -2.97 [-2.98, -2.95] | — |
| probe: audio encoder | -2.99 [-3.01, -2.97] | -0.02 [-0.03, -0.01] |
| probe: vision encoder | -3.03 [-3.05, -3.01] | -0.06 [-0.07, -0.05] |
| probe: language model, layer 9 (answer position) | -2.99 [-3.00, -2.98] | -0.02 [-0.03, -0.01] |
| probe: language model, layer 18 (answer position) | -2.99 [-3.01, -2.98] | -0.03 [-0.03, -0.02] |
| probe: language model, layer 27 (answer position) | -2.98 [-2.99, -2.97] | -0.01 [-0.02, -0.00] |
| probe: language model, layer 36 (answer position) | -2.98 [-3.00, -2.96] | -0.01 [-0.02, -0.00] |

L2 strength chosen on validation: audio 1.0, visual 1.0, h9 1.0, h18 1.0, h27 1.0, h36 1.0

