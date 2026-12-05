# Training-free method: MiniCPM-o 4.5, et, standard prompt (1929 clips)

Predicting **human voice + face (AV) votes** without using human AV labels of the evaluated clips. All calibrations and the human combination rule are fitted on training folds only. Higher log-likelihood is better; lower JSD gap is better (0 = as close as another group of humans).

## 5-fold cross-fitting over dialogues (1929 held-out clips)

| Predictor of human AV votes | Log-likelihood (bits/vote) | JSD gap above noise ceiling |
|---|---|---|
| native AV | -1.97 [-2.19, -1.75] | 0.270 [0.243, 0.296] |
| calibrated AV | -1.54 [-1.66, -1.41] | 0.301 [0.280, 0.321] |
| rule(raw A, raw V) | -3.71 [-4.19, -3.29] | 0.346 [0.301, 0.395] |
| rule(cal A, cal V)  ← training-free method | -1.99 [-2.21, -1.78] | 0.294 [0.268, 0.324] |
| rule(human A, human V)  (reference) | -1.33 [-1.44, -1.21] | 0.227 [0.211, 0.243] |
| one human rater predicted from the others | -1.14 [-1.19, -1.10] | — |

Training-free method − native AV, log-likelihood: -0.02 [-0.11, 0.06]; − calibrated AV: -0.45 [-0.56, -0.36].

Single-cue answers, log-likelihood of the matching human votes (before → after calibration):

- A: -2.36 [-2.64, -2.08] → -1.69 [-1.80, -1.59]
- V: -3.06 [-3.41, -2.72] → -1.70 [-1.84, -1.57]

