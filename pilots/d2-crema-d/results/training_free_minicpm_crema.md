# Training-free method: MiniCPM-o 4.5, crema, standard prompt (7441 clips)

Predicting **human voice + face (AV) votes** without using human AV labels of the evaluated clips. All calibrations and the human combination rule are fitted on training folds only. Higher log-likelihood is better; lower JSD gap is better (0 = as close as another group of humans).

## 5-fold cross-fitting over actors (7441 held-out clips)

| Predictor of human AV votes | Log-likelihood (bits/vote) | JSD gap above noise ceiling |
|---|---|---|
| native AV | -3.90 [-4.03, -3.77] | 0.289 [0.278, 0.301] |
| calibrated AV | -2.00 [-2.03, -1.97] | 0.240 [0.234, 0.245] |
| rule(raw A, raw V) | -5.43 [-5.54, -5.32] | 0.415 [0.398, 0.432] |
| rule(cal A, cal V)  ← training-free method | -1.98 [-2.02, -1.95] | 0.229 [0.221, 0.237] |
| rule(human A, human V)  (reference) | -1.42 [-1.46, -1.39] | 0.061 [0.058, 0.064] |
| one human rater predicted from the others | -1.44 [-1.47, -1.41] | — |

Training-free method − native AV, log-likelihood: 1.92 [1.81, 2.03]; − calibrated AV: 0.02 [0.00, 0.03].

Single-cue answers, log-likelihood of the matching human votes (before → after calibration):

- A: -4.37 [-4.48, -4.28] → -2.10 [-2.13, -2.07]
- V: -3.79 [-3.90, -3.67] → -1.99 [-2.02, -1.95]

## fixed actor split (train 62 → test 19 actors; same split as the fine-tuning test) (1557 held-out clips)

| Predictor of human AV votes | Log-likelihood (bits/vote) | JSD gap above noise ceiling |
|---|---|---|
| native AV | -3.97 [-4.29, -3.65] | 0.273 [0.251, 0.293] |
| calibrated AV | -2.01 [-2.07, -1.95] | 0.234 [0.223, 0.244] |
| rule(raw A, raw V) | -5.41 [-5.62, -5.21] | 0.395 [0.357, 0.432] |
| rule(cal A, cal V)  ← training-free method | -2.01 [-2.06, -1.95] | 0.228 [0.212, 0.242] |
| rule(human A, human V)  (reference) | -1.46 [-1.55, -1.38] | 0.063 [0.057, 0.068] |
| one human rater predicted from the others | -1.47 [-1.55, -1.40] | — |

Training-free method − native AV, log-likelihood: 1.96 [1.69, 2.23]; − calibrated AV: 0.00 [-0.02, 0.03].

Single-cue answers, log-likelihood of the matching human votes (before → after calibration):

- A: -4.32 [-4.55, -4.10] → -2.07 [-2.13, -2.01]
- V: -3.85 [-4.12, -3.58] → -2.02 [-2.08, -1.95]

