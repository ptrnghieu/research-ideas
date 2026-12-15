# Fine-tuning test: Qwen2.5-Omni-7B, CREMA-D test actors (1557 clips, 19 actors)

Log-likelihood of human votes (bits per vote, higher is better); 95% intervals: cluster bootstrap over test actors. Calibration and the human rule are fitted on the 62 training actors only.

| Predictor | A | V | AV | JSD gap above noise ceiling (AV) |
|---|---|---|---|---|
| zero-shot | -3.48 [-3.66, -3.31] | -3.37 [-3.56, -3.16] | -3.28 [-3.44, -3.11] | 0.259 [0.239, 0.278] |
| zero-shot + calibration | -2.04 [-2.10, -1.98] | -2.01 [-2.06, -1.95] | -2.00 [-2.07, -1.93] | 0.234 [0.220, 0.249] |
| training-free (cal A, cal V → human rule) | -2.04 [-2.10, -1.98] | -2.01 [-2.06, -1.95] | -1.92 [-1.98, -1.85] | 0.211 [0.195, 0.226] |
| fine-tuned: percep_s0 | -1.66 [-1.70, -1.62] | -1.82 [-1.89, -1.76] | -1.63 [-1.69, -1.56] | 0.138 [0.124, 0.152] |
| fine-tuned: percep_s1 | -1.67 [-1.71, -1.63] | -1.84 [-1.91, -1.77] | -1.64 [-1.70, -1.58] | 0.138 [0.123, 0.155] |
| fine-tuned: percep_s2 | -1.67 [-1.71, -1.63] | -1.82 [-1.89, -1.75] | -1.66 [-1.72, -1.60] | 0.148 [0.132, 0.165] |
| fine-tuned: all_s0 | -1.66 [-1.70, -1.62] | -1.82 [-1.90, -1.75] | -1.43 [-1.51, -1.34] | 0.058 [0.049, 0.065] |
| fine-tuned: hard_s0 | -1.94 [-2.00, -1.88] | -2.06 [-2.17, -1.96] | -1.72 [-1.80, -1.64] | 0.123 [0.107, 0.139] |
| fine-tuned: shuffled_s0 | -2.20 [-2.28, -2.13] | -2.51 [-2.54, -2.47] | -2.50 [-2.55, -2.45] | 0.381 [0.351, 0.410] |
| one human rater predicted from the others | — | — | -1.47 [-1.55, -1.39] | — |

## Pre-registered criterion (AV log-likelihood differences, perception-only run)

- **percep_s0** − zero-shot: 1.65 [1.52, 1.78]; − zero-shot + calibration: 0.37 [0.33, 0.40]; − training-free method: 0.29 [0.25, 0.33] → criterion **met**
- **percep_s1** − zero-shot: 1.64 [1.51, 1.77]; − zero-shot + calibration: 0.36 [0.32, 0.39]; − training-free method: 0.28 [0.24, 0.32] → criterion **met**
- **percep_s2** − zero-shot: 1.62 [1.48, 1.75]; − zero-shot + calibration: 0.34 [0.29, 0.38]; − training-free method: 0.26 [0.21, 0.30] → criterion **met**
- percep_s0 − all_s0 (AV; how much of the all-versions gain perception-only captures): -0.20 [-0.24, -0.16]
- percep_s1 − all_s0 (AV; how much of the all-versions gain perception-only captures): -0.21 [-0.26, -0.17]
- percep_s2 − all_s0 (AV; how much of the all-versions gain perception-only captures): -0.23 [-0.29, -0.18]

## Combination after fine-tuning (test actors)

| Predictor | AV-gain share (matched votes) | JSD(AV, human rule on own A, V) |
|---|---|---|
| humans | 0.36 [0.34, 0.39] | 0.130 [0.123, 0.136] |
| zero-shot | 0.10 [0.09, 0.12] | 0.055 [0.050, 0.061] |
| fine-tuned: percep_s0 | 0.21 [0.19, 0.22] | 0.039 [0.036, 0.041] |
| fine-tuned: percep_s1 | 0.22 [0.20, 0.23] | 0.040 [0.037, 0.044] |
| fine-tuned: percep_s2 | 0.23 [0.21, 0.25] | 0.034 [0.032, 0.037] |
| fine-tuned: all_s0 | 0.37 [0.35, 0.39] | 0.031 [0.026, 0.036] |
| fine-tuned: hard_s0 | 0.15 [0.13, 0.16] | 0.046 [0.042, 0.051] |
| fine-tuned: shuffled_s0 | 0.27 [0.26, 0.27] | 0.005 [0.004, 0.005] |

