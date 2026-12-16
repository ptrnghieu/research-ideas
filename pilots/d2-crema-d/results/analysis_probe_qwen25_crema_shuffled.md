# Probing: Qwen2.5-Omni-7B, CREMA-D

Linear probes on frozen representations predict held-out human votes (bits per vote, higher is better). Probes are fitted on training clips, L2 strength chosen on validation clips; 95% intervals: cluster bootstrap over actors. Zero-shot + calibration is fitted on the same training clips.

## A (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| zero-shot answer | -3.48 [-3.66, -3.31] | -1.27 [-1.40, -1.15] |
| zero-shot + calibration | -2.21 [-2.28, -2.14] | — |
| probe: audio encoder | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| probe: language model, layer 7 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| probe: language model, layer 14 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| probe: language model, layer 21 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, -0.00] |
| probe: language model, layer 28 (answer position) | -2.21 [-2.28, -2.14] | -0.00 [-0.00, 0.00] |

L2 strength chosen on validation: audio 1, h7 1, h14 1, h21 1, h28 1

## V (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.52 [-2.55, -2.48] | -0.01 [-0.01, -0.01] |
| zero-shot answer | -3.37 [-3.58, -3.17] | -0.86 [-1.07, -0.66] |
| zero-shot + calibration | -2.51 [-2.54, -2.47] | — |
| probe: vision encoder | -2.52 [-2.56, -2.49] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 7 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 14 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 21 (answer position) | -2.51 [-2.55, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 28 (answer position) | -2.52 [-2.55, -2.48] | -0.01 [-0.01, -0.01] |

L2 strength chosen on validation: visual 1, h7 1, h14 1, h21 1, h28 1

## AV (5077 train / 807 val / 1557 test clips)

| Predictor | Log-likelihood | − zero-shot + calibration |
|---|---|---|
| base rates (training clips) | -2.51 [-2.54, -2.49] | -0.01 [-0.01, -0.01] |
| zero-shot answer | -3.28 [-3.44, -3.13] | -0.78 [-0.94, -0.61] |
| zero-shot + calibration | -2.50 [-2.53, -2.47] | — |
| probe: audio encoder | -2.51 [-2.54, -2.48] | -0.01 [-0.01, -0.01] |
| probe: vision encoder | -2.51 [-2.54, -2.48] | -0.01 [-0.02, -0.01] |
| probe: language model, layer 7 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 14 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 21 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.01, -0.01] |
| probe: language model, layer 28 (answer position) | -2.51 [-2.54, -2.48] | -0.01 [-0.01, -0.01] |

L2 strength chosen on validation: audio 1, visual 1, h7 1, h14 1, h21 1, h28 1

