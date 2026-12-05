# Training-free method: Qwen2.5-Omni-7B, crema, standard prompt (7441 clips)

Predicting **human voice + face (AV) votes** without using human AV labels of the evaluated clips. All calibrations and the human combination rule are fitted on training folds only. Higher log-likelihood is better; lower JSD gap is better (0 = as close as another group of humans).

## 5-fold cross-fitting over actors (7441 held-out clips)

| Predictor of human AV votes | Log-likelihood (bits/vote) | JSD gap above noise ceiling |
|---|---|---|
| native AV | -3.26 [-3.36, -3.18] | 0.273 [0.262, 0.284] |
| calibrated AV | -1.98 [-2.01, -1.95] | 0.238 [0.231, 0.244] |
| rule(raw A, raw V) | -4.02 [-4.15, -3.89] | 0.277 [0.266, 0.289] |
| rule(cal A, cal V)  ← training-free method | -1.90 [-1.93, -1.86] | 0.211 [0.204, 0.218] |
| rule(human A, human V)  (reference) | -1.42 [-1.46, -1.39] | 0.059 [0.057, 0.063] |
| one human rater predicted from the others | -1.44 [-1.47, -1.41] | — |

Training-free method − native AV, log-likelihood: 1.37 [1.30, 1.43]; − calibrated AV: 0.08 [0.07, 0.10].

Single-cue answers, log-likelihood of the matching human votes (before → after calibration):

- A: -3.54 [-3.63, -3.46] → -2.07 [-2.10, -2.05]
- V: -3.29 [-3.39, -3.19] → -1.98 [-2.02, -1.94]

## fixed actor split (train 62 → test 19 actors; same split as the fine-tuning test) (1557 held-out clips)

| Predictor of human AV votes | Log-likelihood (bits/vote) | JSD gap above noise ceiling |
|---|---|---|
| native AV | -3.28 [-3.44, -3.11] | 0.258 [0.240, 0.276] |
| calibrated AV | -2.00 [-2.06, -1.93] | 0.232 [0.220, 0.245] |
| rule(raw A, raw V) | -4.07 [-4.33, -3.78] | 0.263 [0.240, 0.284] |
| rule(cal A, cal V)  ← training-free method | -1.92 [-1.98, -1.85] | 0.211 [0.196, 0.226] |
| rule(human A, human V)  (reference) | -1.46 [-1.55, -1.38] | 0.062 [0.056, 0.068] |
| one human rater predicted from the others | -1.47 [-1.55, -1.40] | — |

Training-free method − native AV, log-likelihood: 1.36 [1.23, 1.48]; − calibrated AV: 0.08 [0.05, 0.11].

Single-cue answers, log-likelihood of the matching human votes (before → after calibration):

- A: -3.48 [-3.66, -3.29] → -2.04 [-2.10, -1.98]
- V: -3.37 [-3.59, -3.15] → -2.01 [-2.07, -1.95]

