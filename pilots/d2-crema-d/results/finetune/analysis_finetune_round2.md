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
| fine-tuned: all_s1 | -1.66 [-1.69, -1.62] | -1.85 [-1.92, -1.78] | -1.44 [-1.53, -1.36] | 0.063 [0.055, 0.070] |
| fine-tuned: all_s2 | -1.66 [-1.70, -1.62] | -1.86 [-1.94, -1.79] | -1.44 [-1.52, -1.36] | 0.059 [0.051, 0.067] |
| fine-tuned: hard_s0 | -1.94 [-2.00, -1.88] | -2.06 [-2.17, -1.96] | -1.72 [-1.80, -1.64] | 0.120 [0.105, 0.137] |
| one human rater predicted from the others | — | — | -1.47 [-1.55, -1.39] | — |

## Pre-registered criterion (AV log-likelihood differences, perception-only run)

- **percep_s0** − zero-shot: 1.65 [1.52, 1.78]; − zero-shot + calibration: 0.37 [0.33, 0.40]; − training-free method: 0.29 [0.25, 0.33] → criterion **met**
- **percep_s1** − zero-shot: 1.64 [1.51, 1.77]; − zero-shot + calibration: 0.36 [0.32, 0.39]; − training-free method: 0.28 [0.24, 0.32] → criterion **met**
- **percep_s2** − zero-shot: 1.62 [1.48, 1.75]; − zero-shot + calibration: 0.34 [0.29, 0.38]; − training-free method: 0.26 [0.21, 0.30] → criterion **met**
- percep_s0 − all_s0 (AV; how much of the all-versions gain perception-only captures): -0.20 [-0.24, -0.16]
- percep_s1 − all_s0 (AV; how much of the all-versions gain perception-only captures): -0.21 [-0.26, -0.17]
- percep_s2 − all_s0 (AV; how much of the all-versions gain perception-only captures): -0.23 [-0.29, -0.18]
- percep_s0 − all_s1 (AV; how much of the all-versions gain perception-only captures): -0.18 [-0.22, -0.15]
- percep_s1 − all_s1 (AV; how much of the all-versions gain perception-only captures): -0.20 [-0.23, -0.16]
- percep_s2 − all_s1 (AV; how much of the all-versions gain perception-only captures): -0.22 [-0.26, -0.17]
- percep_s0 − all_s2 (AV; how much of the all-versions gain perception-only captures): -0.19 [-0.22, -0.16]
- percep_s1 − all_s2 (AV; how much of the all-versions gain perception-only captures): -0.20 [-0.24, -0.17]
- percep_s2 − all_s2 (AV; how much of the all-versions gain perception-only captures): -0.22 [-0.27, -0.18]

## Combination after fine-tuning (test actors)

| Predictor | AV-gain share (matched votes) | JSD(AV, human rule on own A, V) |
|---|---|---|
| humans | 0.36 [0.34, 0.39] | 0.130 [0.123, 0.136] |
| zero-shot | 0.10 [0.09, 0.12] | 0.055 [0.050, 0.061] |
| fine-tuned: percep_s0 | 0.21 [0.19, 0.22] | 0.039 [0.036, 0.041] |
| fine-tuned: percep_s1 | 0.22 [0.20, 0.23] | 0.040 [0.037, 0.044] |
| fine-tuned: percep_s2 | 0.23 [0.21, 0.25] | 0.034 [0.032, 0.037] |
| fine-tuned: all_s0 | 0.37 [0.35, 0.39] | 0.031 [0.026, 0.036] |
| fine-tuned: all_s1 | 0.37 [0.34, 0.39] | 0.027 [0.023, 0.031] |
| fine-tuned: all_s2 | 0.37 [0.35, 0.39] | 0.027 [0.023, 0.031] |
| fine-tuned: hard_s0 | 0.15 [0.13, 0.16] | 0.046 [0.042, 0.051] |

## EmotionTalk zero-shot transfer (6 shared emotions; Surprise votes removed; 1929 clips, 84 dialogues)

| Model | T | A | V | AV |
|---|---|---|---|---|
| zero-shot | -2.55 [-2.69, -2.41] | -1.69 [-1.79, -1.57] | -2.92 [-3.28, -2.54] | -1.63 [-1.80, -1.48] |
| fine-tuned: percep_s0 | -1.71 [-1.80, -1.63] | -1.43 [-1.50, -1.35] | -1.92 [-2.05, -1.80] | -1.40 [-1.48, -1.33] |
| fine-tuned: percep_s1 | -1.73 [-1.81, -1.66] | -1.43 [-1.49, -1.36] | -2.06 [-2.19, -1.94] | -1.44 [-1.51, -1.37] |
| fine-tuned: percep_s2 | -1.73 [-1.80, -1.66] | -1.46 [-1.52, -1.38] | -1.87 [-1.99, -1.75] | -1.43 [-1.51, -1.36] |
| fine-tuned: all_s0 | -1.75 [-1.83, -1.68] | -1.47 [-1.54, -1.40] | -2.00 [-2.14, -1.85] | -1.53 [-1.61, -1.44] |
| fine-tuned: all_s1 | -1.71 [-1.79, -1.63] | -1.43 [-1.50, -1.36] | -1.93 [-2.03, -1.82] | -1.45 [-1.53, -1.38] |
| fine-tuned: all_s2 | -1.71 [-1.79, -1.63] | -1.43 [-1.49, -1.36] | -1.95 [-2.07, -1.82] | -1.49 [-1.57, -1.41] |
| fine-tuned: hard_s0 | -1.93 [-2.04, -1.83] | -1.46 [-1.55, -1.35] | -2.18 [-2.35, -2.01] | -1.58 [-1.69, -1.46] |

fine-tuned: percep_s0 − zero-shot, AV: 0.22 [0.12, 0.32]

fine-tuned: percep_s1 − zero-shot, AV: 0.18 [0.08, 0.28]

fine-tuned: percep_s2 − zero-shot, AV: 0.19 [0.10, 0.29]

fine-tuned: all_s0 − zero-shot, AV: 0.10 [-0.01, 0.22]

fine-tuned: all_s1 − zero-shot, AV: 0.17 [0.07, 0.28]

fine-tuned: all_s2 − zero-shot, AV: 0.13 [0.03, 0.25]

fine-tuned: hard_s0 − zero-shot, AV: 0.05 [-0.04, 0.16]

Clips whose only votes were Surprise are left out of that mode's average.

## Summary across seeds (added by hand from the tables above and a paired EmotionTalk check)

| Quantity (CREMA-D test actors, AV) | seed 0 | seed 1 | seed 2 | mean |
|---|---|---|---|---|
| perception-only − zero-shot | +1.65 | +1.64 | +1.62 | **+1.64** |
| perception-only − zero-shot + calibration | +0.37 | +0.36 | +0.34 | **+0.36** |
| perception-only − training-free method | +0.29 | +0.28 | +0.26 | **+0.28** |
| perception-only AV log-likelihood | −1.63 | −1.64 | −1.66 | −1.64 |
| all versions AV log-likelihood | −1.43 | −1.44 | −1.44 | −1.44 (human leave-one-out −1.47) |
| AV-gain share, perception-only / all versions | 0.21 / 0.37 | 0.22 / 0.37 | 0.23 / 0.37 | 0.22 / 0.37 (humans 0.36) |

- Pre-registered criterion met in **all three seeds**; every interval far from 0. Spread across seeds ≤ 0.03 bits.
- Share of the all-versions AV gain that perception-only training reaches without AV training: 89% measured from
  zero-shot ((3.28 − 1.64) / (3.28 − 1.44)); **64% measured from calibrated zero-shot** ((2.00 − 1.64) / (2.00 − 1.44)),
  the stricter figure to report.
- Majority labels (hard_s0, A+V only) are worse than vote distributions in every version (AV −1.72 vs −1.63; A −1.94 vs
  −1.66; V −2.06 vs −1.82) and raise the AV-gain share much less (0.15 vs 0.22): training on the spread of votes matters.

EmotionTalk zero-shot transfer, AV (6 shared emotions): perception-only − zero-shot +0.22 [0.12, 0.32], +0.18 [0.08, 0.28],
+0.19 [0.10, 0.29]; all versions +0.10 [−0.01, 0.22], +0.17 [0.07, 0.28], +0.13 [0.03, 0.25]; majority labels +0.05 [−0.04, 0.16].
Paired, same seed, AV: perception-only − all versions +0.12 [0.08, 0.16], +0.01 [−0.02, 0.04], +0.06 [0.03, 0.09];
perception-only − majority labels +0.17 [0.12, 0.23]. So perception-only training transfers **at least as well** as training
on all versions (better in 2 of 3 seeds). Seed-to-seed variation is larger on EmotionTalk than on CREMA-D (V: perception-only
− all versions ranges from −0.14 to +0.07).
