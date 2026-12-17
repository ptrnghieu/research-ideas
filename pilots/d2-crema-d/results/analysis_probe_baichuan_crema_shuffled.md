# Probing: Baichuan-Omni-1.5, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |
| zero-shot answer | -3.05 [-3.24, -2.86] | -0.84 [-0.96, -0.73] |
| zero-shot + calibration | -2.21 [-2.28, -2.14] | — |
| probe: language model, layer 7 (answer position) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |
| probe: language model, layer 14 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, 0.00] |
| probe: language model, layer 21 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, 0.00] |
| probe: language model, layer 28 (answer position) | -2.21 [-2.28, -2.14] | 0.00 [-0.00, 0.00] |

L2 strength chosen on validation: h7 1.0, h14 1.0, h21 1.0, h28 1.0

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| zero-shot answer | -2.45 [-2.57, -2.36] | 0.05 [-0.06, 0.15] |
| zero-shot + calibration | -2.50 [-2.54, -2.47] | — |
| probe: language model, layer 7 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 14 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 21 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 28 (answer position) | -2.51 [-2.55, -2.48] | -0.01 [-0.01, -0.01] |

L2 strength chosen on validation: h7 1.0, h14 1.0, h21 1.0, h28 1.0

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.01 [-0.01, -0.01] |
| zero-shot answer | -2.68 [-2.83, -2.55] | -0.18 [-0.32, -0.05] |
| zero-shot + calibration | -2.50 [-2.53, -2.48] | — |
| probe: language model, layer 7 (answer position) | -2.51 [-2.54, -2.49] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 14 (answer position) | -2.51 [-2.54, -2.49] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 21 (answer position) | -2.52 [-2.54, -2.49] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 28 (answer position) | -2.51 [-2.54, -2.49] | -0.01 [-0.01, -0.01] |

L2 strength chosen on validation: h7 1.0, h14 1.0, h21 1.0, h28 1.0

