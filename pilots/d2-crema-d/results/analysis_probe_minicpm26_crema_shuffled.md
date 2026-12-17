# Probing: MiniCPM-o-2.6, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| zero-shot answer | -3.98 [-4.16, -3.80] | -1.77 [-1.90, -1.66] |
| zero-shot + calibration | -2.21 [-2.28, -2.14] | — |
| probe: audio encoder | -2.21 [-2.28, -2.14] | -0.00 [-0.00, 0.00] |
| probe: language model, layer 7 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, 0.00] |
| probe: language model, layer 14 (answer position) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |
| probe: language model, layer 21 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| probe: language model, layer 28 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |

L2 strength chosen on validation: audio 1.0, h7 1.0, h14 1.0, h21 1.0, h28 1.0

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| zero-shot answer | -6.19 [-6.52, -5.89] | -3.69 [-3.99, -3.41] |
| zero-shot + calibration | -2.50 [-2.54, -2.47] | — |
| probe: vision encoder | -2.52 [-2.55, -2.48] | -0.02 [-0.02, -0.01] |
| probe: language model, layer 7 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 14 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 21 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 28 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |

L2 strength chosen on validation: visual 1.0, h7 1.0, h14 1.0, h21 1.0, h28 1.0

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.00 [-0.01, -0.00] |
| zero-shot answer | -6.02 [-6.33, -5.77] | -3.51 [-3.80, -3.27] |
| zero-shot + calibration | -2.51 [-2.54, -2.48] | — |
| probe: audio encoder | -2.51 [-2.54, -2.48] | -0.00 [-0.00, -0.00] |
| probe: vision encoder | -2.52 [-2.54, -2.49] | -0.01 [-0.01, -0.00] |
| probe: language model, layer 7 (answer position) | -2.51 [-2.54, -2.48] | -0.00 [-0.00, -0.00] |
| probe: language model, layer 14 (answer position) | -2.51 [-2.54, -2.48] | -0.00 [-0.01, -0.00] |
| probe: language model, layer 21 (answer position) | -2.51 [-2.54, -2.49] | -0.00 [-0.01, -0.00] |
| probe: language model, layer 28 (answer position) | -2.51 [-2.54, -2.49] | -0.01 [-0.01, -0.00] |

L2 strength chosen on validation: audio 1.0, visual 1.0, h7 1.0, h14 1.0, h21 1.0, h28 1.0

