# Probing: MiniCPM-o-2.6, RAVDESS

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.98 [-3.01, -2.95] | -0.02 [-0.03, -0.02] |
| zero-shot answer | -4.62 [-4.87, -4.37] | -1.67 [-1.92, -1.41] |
| zero-shot + calibration | -2.95 [-2.98, -2.93] | — |
| probe: audio encoder | -2.99 [-3.03, -2.95] | -0.03 [-0.05, -0.02] |
| probe: language model, layer 7 (answer position) | -2.98 [-3.00, -2.96] | -0.02 [-0.03, -0.02] |
| probe: language model, layer 14 (answer position) | -2.98 [-3.00, -2.96] | -0.03 [-0.04, -0.02] |
| probe: language model, layer 21 (answer position) | -2.98 [-3.01, -2.95] | -0.03 [-0.03, -0.01] |
| probe: language model, layer 28 (answer position) | -2.98 [-3.01, -2.95] | -0.02 [-0.03, -0.02] |

L2 strength chosen on validation: audio 1.0, h7 1.0, h14 1.0, h21 1.0, h28 1.0

## V (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -3.00 [-3.06, -2.95] | -0.01 [-0.02, -0.01] |
| zero-shot answer | -5.57 [-6.29, -4.87] | -2.58 [-3.25, -1.93] |
| zero-shot + calibration | -2.99 [-3.05, -2.93] | — |
| probe: vision encoder | -3.02 [-3.06, -2.98] | -0.03 [-0.06, 0.01] |
| probe: language model, layer 7 (answer position) | -3.00 [-3.05, -2.97] | -0.01 [-0.04, 0.01] |
| probe: language model, layer 14 (answer position) | -3.01 [-3.06, -2.96] | -0.02 [-0.03, 0.00] |
| probe: language model, layer 21 (answer position) | -3.02 [-3.08, -2.97] | -0.03 [-0.06, -0.01] |
| probe: language model, layer 28 (answer position) | -3.02 [-3.07, -2.97] | -0.03 [-0.03, -0.02] |

L2 strength chosen on validation: visual 1.0, h7 1.0, h14 1.0, h21 1.0, h28 1.0

## AV (960 train / 120 val / 360 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.99 [-3.00, -2.97] | -0.01 [-0.01, -0.00] |
| zero-shot answer | -5.32 [-6.11, -4.62] | -2.34 [-3.13, -1.65] |
| zero-shot + calibration | -2.98 [-2.99, -2.97] | — |
| probe: audio encoder | -2.98 [-3.00, -2.96] | 0.00 [-0.02, 0.02] |
| probe: vision encoder | -3.01 [-3.03, -3.00] | -0.04 [-0.06, -0.01] |
| probe: language model, layer 7 (answer position) | -2.98 [-3.00, -2.96] | 0.00 [-0.01, 0.01] |
| probe: language model, layer 14 (answer position) | -2.99 [-3.01, -2.97] | -0.01 [-0.02, 0.00] |
| probe: language model, layer 21 (answer position) | -3.00 [-3.01, -2.98] | -0.02 [-0.03, -0.00] |
| probe: language model, layer 28 (answer position) | -2.99 [-3.00, -2.98] | -0.01 [-0.03, 0.01] |

L2 strength chosen on validation: audio 1.0, visual 1.0, h7 1.0, h14 1.0, h21 1.0, h28 1.0

