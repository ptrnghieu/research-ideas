# Probing: MiniCPM-o-4.5, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |
| zero-shot answer | -4.32 [-4.55, -4.10] | -2.11 [-2.29, -1.95] |
| zero-shot + calibration | -2.21 [-2.28, -2.14] | — |
| probe: audio encoder | -2.21 [-2.28, -2.14] | 0.00 [0.00, 0.00] |
| probe: language model, layer 9 (answer position) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |
| probe: language model, layer 18 (answer position) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |
| probe: language model, layer 27 (answer position) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |
| probe: language model, layer 36 (answer position) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |

L2 strength chosen on validation: audio 1.0, h9 1.0, h18 1.0, h27 1.0, h36 1.0

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.02 [-0.02, -0.01] |
| zero-shot answer | -3.85 [-4.12, -3.58] | -1.35 [-1.63, -1.07] |
| zero-shot + calibration | -2.50 [-2.54, -2.47] | — |
| probe: vision encoder | -2.52 [-2.55, -2.48] | -0.02 [-0.02, -0.01] |
| probe: language model, layer 9 (answer position) | -2.52 [-2.55, -2.48] | -0.02 [-0.02, -0.01] |
| probe: language model, layer 18 (answer position) | -2.52 [-2.55, -2.48] | -0.02 [-0.02, -0.01] |
| probe: language model, layer 27 (answer position) | -2.51 [-2.55, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 36 (answer position) | -2.51 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |

L2 strength chosen on validation: visual 1.0, h9 1.0, h18 1.0, h27 1.0, h36 1.0

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.02 [-0.02, -0.01] |
| zero-shot answer | -3.97 [-4.26, -3.67] | -1.47 [-1.78, -1.16] |
| zero-shot + calibration | -2.50 [-2.52, -2.47] | — |
| probe: audio encoder | -2.51 [-2.54, -2.48] | -0.01 [-0.02, -0.01] |
| probe: vision encoder | -2.51 [-2.54, -2.49] | -0.02 [-0.02, -0.01] |
| probe: language model, layer 9 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 18 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 27 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 36 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.02, -0.01] |

L2 strength chosen on validation: audio 1.0, visual 1.0, h9 1.0, h18 1.0, h27 1.0, h36 1.0

