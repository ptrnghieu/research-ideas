# Decomposition of the fine-tuned models (CREMA-D, 19 test actors; bits per AV vote)

Human rule cross-fitted over the test actors (5 folds). Path 1: perception H−R, combination R−M. Shapley: mean of path 1 and path 2 (model's own rule on people's cues). 95% intervals: cluster bootstrap over test actors.

## Raw answers

| Model | H | R | M | gap H−M | perception H−R | combination R−M | Shapley perception | Shapley combination |
|---|---|---|---|---|---|---|---|---|
| zero-shot | -1.47 | -4.09 | -3.28 | 1.81 [1.69, 1.94] | 2.62 [2.38, 2.86] | -0.81 [-0.93, -0.69] | 2.12 [1.94, 2.30] | -0.31 [-0.37, -0.24] |
| perception-only s0 | -1.47 | -1.57 | -1.63 | 0.16 [0.12, 0.21] | 0.11 [0.06, 0.16] | 0.05 [0.01, 0.10] | 0.07 [0.03, 0.11] | 0.09 [0.06, 0.12] |
| perception-only s1 | -1.47 | -1.60 | -1.64 | 0.17 [0.13, 0.22] | 0.13 [0.08, 0.19] | 0.04 [0.00, 0.08] | 0.09 [0.05, 0.13] | 0.09 [0.06, 0.12] |
| perception-only s2 | -1.47 | -1.56 | -1.66 | 0.19 [0.13, 0.26] | 0.09 [0.04, 0.15] | 0.10 [0.06, 0.14] | 0.08 [0.04, 0.13] | 0.11 [0.08, 0.13] |
| all conditions s0 | -1.47 | -1.58 | -1.43 | -0.04 [-0.06, -0.01] | 0.11 [0.07, 0.16] | -0.15 [-0.19, -0.12] | 0.00 [-0.03, 0.03] | -0.04 [-0.06, -0.02] |
| all conditions s1 | -1.47 | -1.59 | -1.44 | -0.02 [-0.05, 0.01] | 0.12 [0.08, 0.17] | -0.14 [-0.17, -0.11] | 0.02 [-0.01, 0.06] | -0.04 [-0.06, -0.03] |
| all conditions s2 | -1.47 | -1.60 | -1.44 | -0.03 [-0.06, 0.00] | 0.13 [0.08, 0.19] | -0.16 [-0.20, -0.13] | 0.02 [-0.02, 0.06] | -0.05 [-0.07, -0.03] |

## Calibrated answers

| Model | H | R | M | gap H−M | perception H−R | combination R−M | Shapley perception | Shapley combination |
|---|---|---|---|---|---|---|---|---|
| zero-shot | -1.47 | -1.94 | -2.00 | 0.54 [0.48, 0.59] | 0.47 [0.41, 0.54] | 0.06 [0.03, 0.10] | 0.48 [0.42, 0.53] | 0.06 [0.04, 0.07] |
| perception-only s0 | -1.47 | -1.55 | -1.59 | 0.13 [0.09, 0.17] | 0.09 [0.04, 0.14] | 0.04 [-0.00, 0.08] | 0.10 [0.06, 0.14] | 0.03 [0.01, 0.05] |
| perception-only s1 | -1.47 | -1.56 | -1.58 | 0.11 [0.07, 0.16] | 0.09 [0.04, 0.14] | 0.02 [-0.02, 0.05] | 0.09 [0.05, 0.14] | 0.02 [-0.00, 0.04] |
| perception-only s2 | -1.47 | -1.55 | -1.60 | 0.14 [0.09, 0.19] | 0.08 [0.03, 0.14] | 0.05 [0.01, 0.09] | 0.10 [0.05, 0.15] | 0.04 [0.02, 0.06] |
| all conditions s0 | -1.47 | -1.54 | -1.43 | -0.03 [-0.06, -0.01] | 0.08 [0.03, 0.13] | -0.11 [-0.15, -0.08] | 0.00 [-0.03, 0.03] | -0.03 [-0.05, -0.02] |
| all conditions s1 | -1.47 | -1.55 | -1.45 | -0.02 [-0.04, 0.01] | 0.08 [0.04, 0.13] | -0.10 [-0.14, -0.07] | 0.02 [-0.02, 0.05] | -0.04 [-0.05, -0.02] |
| all conditions s2 | -1.47 | -1.55 | -1.44 | -0.03 [-0.06, -0.00] | 0.08 [0.03, 0.13] | -0.11 [-0.14, -0.08] | 0.01 [-0.03, 0.05] | -0.04 [-0.06, -0.02] |

## EmotionTalk transfer (AV, 6 shared emotions) against calibrated zero-shot

| Comparison | folds for calibration | perception-only − calibrated zero-shot (AV) |
|---|---|---|
| calibrated zero-shot vs raw zero-shot | dialogues, 5 folds | 0.22 [0.14, 0.30] (calibration gain) |
| perception-only s0 − calibrated zero-shot | dialogues, 5 folds | 0.01 [-0.05, 0.06] |
| perception-only s1 − calibrated zero-shot | dialogues, 5 folds | -0.03 [-0.09, 0.03] |
| perception-only s2 − calibrated zero-shot | dialogues, 5 folds | -0.02 [-0.08, 0.04] |
| calibrated zero-shot vs raw zero-shot | leave-one-speaker-out | 0.18 [0.10, 0.26] (calibration gain) |
| perception-only s0 − calibrated zero-shot | leave-one-speaker-out | 0.05 [-0.00, 0.11] |
| perception-only s1 − calibrated zero-shot | leave-one-speaker-out | 0.02 [-0.04, 0.07] |
| perception-only s2 − calibrated zero-shot | leave-one-speaker-out | 0.03 [-0.03, 0.08] |
