# Fine-tuning test: Qwen2.5-Omni-7B, CREMA-D test actors (1557 clips, 19 actors)

Log-likelihood of human votes (bits per vote, higher is better); 95% intervals: cluster bootstrap over test actors. Calibration and the human rule are fitted on the 62 training actors only.

| Predictor | A | V | AV | JSD gap above noise ceiling (AV) |
|---|---|---|---|---|
| zero-shot | -3.48 [-3.66, -3.31] | -3.37 [-3.56, -3.16] | -3.28 [-3.44, -3.11] | 0.259 [0.239, 0.278] |
| zero-shot + calibration | -2.04 [-2.10, -1.98] | -2.01 [-2.06, -1.95] | -2.00 [-2.07, -1.93] | 0.234 [0.220, 0.249] |
| training-free (cal A, cal V → human rule) | -2.04 [-2.10, -1.98] | -2.01 [-2.06, -1.95] | -1.92 [-1.98, -1.85] | 0.211 [0.195, 0.226] |
| fine-tuned: percep_s0 | -1.66 [-1.70, -1.62] | -1.82 [-1.89, -1.76] | -1.63 [-1.69, -1.56] | 0.138 [0.124, 0.152] |
| fine-tuned: shuffled_s0 | -2.20 [-2.28, -2.13] | -2.51 [-2.54, -2.47] | -2.50 [-2.55, -2.45] | 0.384 [0.354, 0.413] |
| one human rater predicted from the others | — | — | -1.47 [-1.55, -1.39] | — |

## Pre-registered criterion (AV log-likelihood differences, perception-only run)

- **percep_s0** − zero-shot: 1.65 [1.52, 1.78]; − zero-shot + calibration: 0.37 [0.33, 0.40]; − training-free method: 0.29 [0.25, 0.33] → criterion **met**

## Combination after fine-tuning (test actors)

| Predictor | AV-gain share (matched votes) | JSD(AV, human rule on own A, V) |
|---|---|---|
| humans | 0.36 [0.34, 0.39] | 0.130 [0.123, 0.136] |
| zero-shot | 0.10 [0.09, 0.12] | 0.055 [0.050, 0.061] |
| fine-tuned: percep_s0 | 0.21 [0.19, 0.22] | 0.039 [0.036, 0.041] |
| fine-tuned: shuffled_s0 | 0.27 [0.25, 0.28] | 0.005 [0.004, 0.005] |

## EmotionTalk zero-shot transfer (6 shared emotions; Surprise votes removed; 1929 clips, 84 dialogues)

| Model | T | A | V | AV |
|---|---|---|---|---|
| zero-shot | -2.55 [-2.69, -2.41] | -1.69 [-1.79, -1.57] | -2.92 [-3.28, -2.54] | -1.63 [-1.80, -1.48] |
| fine-tuned: percep_s0 | -1.71 [-1.80, -1.63] | -1.43 [-1.50, -1.35] | -1.92 [-2.05, -1.80] | -1.40 [-1.48, -1.33] |
| fine-tuned: percep_s1 | -1.73 [-1.81, -1.66] | -1.43 [-1.49, -1.36] | -2.06 [-2.19, -1.94] | -1.44 [-1.51, -1.37] |
| fine-tuned: percep_s2 | -1.73 [-1.80, -1.66] | -1.46 [-1.52, -1.38] | -1.87 [-1.99, -1.75] | -1.43 [-1.51, -1.36] |
| fine-tuned: shuffled_s0 | -2.02 [-2.09, -1.95] | -1.99 [-2.07, -1.92] | -2.36 [-2.42, -2.31] | -2.19 [-2.26, -2.13] |

fine-tuned: percep_s0 − zero-shot, AV: 0.22 [0.12, 0.32]

fine-tuned: percep_s1 − zero-shot, AV: 0.18 [0.08, 0.28]

fine-tuned: percep_s2 − zero-shot, AV: 0.19 [0.10, 0.29]

fine-tuned: shuffled_s0 − zero-shot, AV: -0.54 [-0.70, -0.38]

Clips whose only votes were Surprise are left out of that mode's average.
