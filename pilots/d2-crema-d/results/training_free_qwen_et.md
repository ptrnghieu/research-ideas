# Training-free method: Qwen2.5-Omni-7B, et, standard prompt (1929 clips)

Predicting **human voice + face (AV) votes** without using human AV labels of the evaluated clips. All calibrations and the human combination rule are fitted on training folds only. Higher log-likelihood is better; lower JSD gap is better (0 = as close as another group of humans).

## 5-fold cross-fitting over dialogues (1929 held-out clips)

| Predictor of human AV votes | Log-likelihood (bits/vote) | JSD gap above noise ceiling |
|---|---|---|
| native AV | -1.87 [-2.04, -1.69] | 0.296 [0.275, 0.321] |
| calibrated AV | -1.59 [-1.71, -1.48] | 0.333 [0.318, 0.351] |
| rule(raw A, raw V) | -2.60 [-2.86, -2.34] | 0.295 [0.266, 0.328] |
| rule(cal A, cal V)  ← training-free method | -1.96 [-2.16, -1.77] | 0.288 [0.263, 0.315] |
| rule(human A, human V)  (reference) | -1.33 [-1.44, -1.21] | 0.228 [0.212, 0.244] |
| one human rater predicted from the others | -1.14 [-1.19, -1.10] | — |

Training-free method − native AV, log-likelihood: -0.10 [-0.20, -0.00]; − calibrated AV: -0.37 [-0.48, -0.26].

Single-cue answers, log-likelihood of the matching human votes (before → after calibration):

- A: -1.88 [-2.00, -1.76] → -1.50 [-1.59, -1.41]
- V: -3.04 [-3.40, -2.72] → -1.79 [-1.92, -1.67]

