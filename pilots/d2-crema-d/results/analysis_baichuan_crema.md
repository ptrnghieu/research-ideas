# Full-run analysis: baichuan vs. CREMA-D humans (7441 clips, 91 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 2.585). One option order per clip (order 1). Excluded: `1064_IEO_DIS_MD` (61.8 s long (typical clips are 2-3 s); ran out of GPU memory in V and AV).

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | V > AV > A | A > V > AV | — | **Yes** |
| Entropy drop A → AV | -0.17 [-0.21, -0.13] | 0.30 [0.27, 0.33] | -0.46 [-0.52, -0.41] | **Yes** |
| JSD above the human noise ceiling | A 0.22 [0.21, 0.24]; V 0.21 [0.20, 0.22]; AV 0.27 [0.26, 0.28] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.85 [0.84, 0.86] | 0.64 [0.62, 0.65] | 0.21 [0.19, 0.23] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.73 [0.73, 0.74] | 0.48 [0.46, 0.51] | 0.53 [0.51, 0.56] |
| standard, calibrated | 0.51 [0.50, 0.51] | 0.05 [0.05, 0.06] | 0.13 [0.12, 0.14] |
| humans | 0.44 [0.42, 0.46] | 0.26 [0.24, 0.28] | 0.26 [0.25, 0.28] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.91 [0.90, 0.92] | 1.12 [1.08, 1.17] | 1.08 [1.04, 1.12] | -0.17 [-0.21, -0.13] | -0.46 [-0.52, -0.41] |
| standard, calibrated | 1.57 [1.56, 1.58] | 1.28 [1.25, 1.31] | 1.46 [1.44, 1.48] | 0.11 [0.09, 0.14] | -0.18 [-0.22, -0.15] |
| humans | 1.24 [1.22, 1.26] | 1.03 [1.01, 1.06] | 0.95 [0.92, 0.97] | 0.30 [0.27, 0.33] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -3.14 [-3.23, -3.05] | -2.39 [-2.45, -2.33] | -2.65 [-2.72, -2.58] |
| standard, calibrated | -2.46 [-2.51, -2.42] | -2.59 [-2.66, -2.52] | -2.30 [-2.35, -2.25] |
| base rates from other clips | -2.27 [-2.30, -2.23] | -2.53 [-2.55, -2.52] | -2.53 [-2.55, -2.52] |
| one rater predicted from the others | -1.78 [-1.80, -1.76] | -1.54 [-1.57, -1.51] | -1.44 [-1.47, -1.41] |
| uniform | -2.58 | -2.58 | -2.58 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.22 [0.21, 0.24] | 0.21 [0.20, 0.22] | 0.27 [0.26, 0.28] |
| standard, calibrated | 0.23 [0.22, 0.24] | 0.29 [0.28, 0.30] | 0.29 [0.28, 0.30] |
| (ceiling itself: half vs. half JSD) | 0.23 [0.23, 0.23] | 0.19 [0.19, 0.20] | 0.17 [0.17, 0.18] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.15 / 0.54 | 0.39 / 0.52 | 0.35 / 0.47 |
| standard, calibrated | 0.15 / 0.52 | 0.34 / 0.34 | 0.41 / 0.44 |
| humans (majority vote) | 0.45 / 1.00 | 0.69 / 1.00 | 0.75 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.85 [0.84, 0.86] | 0.21 [0.19, 0.23] |
| standard, calibrated | 0.90 [0.88, 0.91] | 0.26 [0.24, 0.28] |
| humans | 0.64 [0.62, 0.65] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.45 | 0.06 | 0.06 |
| V | 0.61 | 0.20 | 0.22 |
| AV | 0.59 | 0.13 | 0.25 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the acted emotion, by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Anger | A | 0.03 | 0.52 |
| Anger | V | 0.09 | 0.56 |
| Anger | AV | 0.09 | 0.64 |
| Disgust | A | 0.03 | 0.28 |
| Disgust | V | 0.38 | 0.54 |
| Disgust | AV | 0.27 | 0.60 |
| Fear | A | 0.03 | 0.31 |
| Fear | V | 0.11 | 0.43 |
| Fear | AV | 0.12 | 0.56 |
| Happy | A | 0.17 | 0.28 |
| Happy | V | 0.64 | 0.87 |
| Happy | AV | 0.62 | 0.85 |
| Neutral | A | 0.74 | 0.75 |
| Neutral | V | 0.77 | 0.71 |
| Neutral | AV | 0.79 | 0.78 |
| Sad | A | 0.03 | 0.25 |
| Sad | V | 0.06 | 0.32 |
| Sad | AV | 0.05 | 0.33 |

### 4b. By intensity level (sentence IEO only; other sentences are 'unspecified')

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| LO | 455 | A | 0.89 | 1.22 | 0.76 | 0.55 |
| LO | 455 | V | 1.05 | 1.08 | 0.53 | 0.33 |
| LO | 455 | AV | 1.01 | 1.10 | 0.59 | 0.30 |
| MD | 454 | A | 0.90 | 1.25 | 0.75 | 0.40 |
| MD | 454 | V | 1.10 | 1.06 | 0.44 | 0.24 |
| MD | 454 | AV | 1.04 | 1.03 | 0.50 | 0.22 |
| HI | 455 | A | 0.97 | 1.22 | 0.73 | 0.23 |
| HI | 455 | V | 1.23 | 0.89 | 0.34 | 0.13 |
| HI | 455 | AV | 1.20 | 0.77 | 0.39 | 0.11 |
| XX | 91 | A | 0.83 | 0.60 | 0.78 | 0.86 |
| XX | 91 | V | 0.76 | 0.74 | 0.78 | 0.81 |
| XX | 91 | AV | 0.63 | 0.49 | 0.83 | 0.88 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad |
|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.03 | 0.03 | 0.03 | 0.16 | 0.73 | 0.03 |
| A | humans | 0.14 | 0.13 | 0.12 | 0.07 | 0.44 | 0.10 |
| V | model (standard) | 0.07 | 0.18 | 0.04 | 0.18 | 0.48 | 0.04 |
| V | humans | 0.14 | 0.17 | 0.13 | 0.17 | 0.26 | 0.13 |
| AV | model (standard) | 0.08 | 0.11 | 0.05 | 0.19 | 0.53 | 0.03 |
| AV | humans | 0.14 | 0.17 | 0.17 | 0.15 | 0.26 | 0.11 |

