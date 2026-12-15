# Full-run analysis: minicpm26 vs. CREMA-D humans (7441 clips, 91 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 2.585). One option order per clip (order 1). Excluded: `1064_IEO_DIS_MD` (61.8 s long (typical clips are 2-3 s); ran out of GPU memory in V and AV).

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | A > AV > V | A > V > AV | — | **Yes** |
| Entropy drop A → AV | 0.11 [0.10, 0.12] | 0.30 [0.27, 0.33] | -0.19 [-0.22, -0.16] | **Yes** |
| JSD above the human noise ceiling | A 0.18 [0.16, 0.19]; V 0.43 [0.41, 0.45]; AV 0.45 [0.43, 0.47] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.98 [0.97, 0.98] | 0.64 [0.62, 0.65] | 0.34 [0.33, 0.36] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.93 [0.92, 0.93] | 0.97 [0.96, 0.97] | 0.96 [0.96, 0.97] |
| standard, calibrated | 0.66 [0.65, 0.67] | 0.58 [0.55, 0.61] | 0.32 [0.29, 0.35] |
| humans | 0.44 [0.42, 0.46] | 0.26 [0.24, 0.28] | 0.26 [0.25, 0.28] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.21 [0.20, 0.23] | 0.09 [0.07, 0.10] | 0.10 [0.09, 0.12] | 0.11 [0.10, 0.12] | -0.19 [-0.22, -0.16] |
| standard, calibrated | 0.86 [0.85, 0.88] | 0.67 [0.63, 0.71] | 0.86 [0.83, 0.88] | 0.01 [-0.02, 0.04] | -0.29 [-0.33, -0.26] |
| humans | 1.24 [1.22, 1.26] | 1.03 [1.01, 1.06] | 0.95 [0.92, 0.97] | 0.30 [0.27, 0.33] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -4.08 [-4.18, -3.99] | -6.27 [-6.44, -6.10] | -6.11 [-6.24, -5.98] |
| standard, calibrated | -2.71 [-2.77, -2.65] | -3.48 [-3.58, -3.37] | -3.11 [-3.20, -3.03] |
| base rates from other clips | -2.27 [-2.30, -2.23] | -2.53 [-2.55, -2.52] | -2.53 [-2.55, -2.52] |
| one rater predicted from the others | -1.78 [-1.80, -1.76] | -1.54 [-1.57, -1.51] | -1.44 [-1.47, -1.41] |
| uniform | -2.58 | -2.58 | -2.58 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.18 [0.16, 0.19] | 0.43 [0.41, 0.45] | 0.45 [0.43, 0.47] |
| standard, calibrated | 0.14 [0.14, 0.15] | 0.26 [0.25, 0.28] | 0.30 [0.29, 0.31] |
| (ceiling itself: half vs. half JSD) | 0.23 [0.23, 0.23] | 0.19 [0.19, 0.20] | 0.17 [0.17, 0.18] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.17 / 0.57 | 0.16 / 0.30 | 0.16 / 0.29 |
| standard, calibrated | 0.21 / 0.59 | 0.35 / 0.47 | 0.37 / 0.44 |
| humans (majority vote) | 0.45 / 1.00 | 0.69 / 1.00 | 0.75 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.98 [0.97, 0.98] | 0.34 [0.33, 0.36] |
| standard, calibrated | 0.91 [0.90, 0.92] | 0.27 [0.25, 0.29] |
| humans | 0.64 [0.62, 0.65] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.45 | 0.11 | 0.17 |
| V | 0.61 | -0.21 | 0.07 |
| AV | 0.59 | -0.17 | 0.17 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the acted emotion, by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Anger | A | 0.07 | 0.52 |
| Anger | V | 0.00 | 0.56 |
| Anger | AV | 0.00 | 0.64 |
| Disgust | A | 0.01 | 0.28 |
| Disgust | V | 0.07 | 0.54 |
| Disgust | AV | 0.07 | 0.60 |
| Fear | A | 0.08 | 0.31 |
| Fear | V | 0.00 | 0.43 |
| Fear | AV | 0.00 | 0.56 |
| Happy | A | 0.01 | 0.28 |
| Happy | V | 0.07 | 0.87 |
| Happy | AV | 0.08 | 0.85 |
| Neutral | A | 0.98 | 0.75 |
| Neutral | V | 1.00 | 0.71 |
| Neutral | AV | 1.00 | 0.78 |
| Sad | A | 0.01 | 0.25 |
| Sad | V | 0.00 | 0.32 |
| Sad | AV | 0.00 | 0.33 |

### 4b. By intensity level (sentence IEO only; other sentences are 'unspecified')

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| LO | 455 | A | 0.07 | 1.22 | 0.98 | 0.55 |
| LO | 455 | V | 0.07 | 1.08 | 0.97 | 0.33 |
| LO | 455 | AV | 0.08 | 1.10 | 0.97 | 0.30 |
| MD | 454 | A | 0.10 | 1.25 | 0.97 | 0.40 |
| MD | 454 | V | 0.14 | 1.06 | 0.95 | 0.24 |
| MD | 454 | AV | 0.14 | 1.03 | 0.95 | 0.22 |
| HI | 455 | A | 0.38 | 1.22 | 0.83 | 0.23 |
| HI | 455 | V | 0.21 | 0.89 | 0.91 | 0.13 |
| HI | 455 | AV | 0.23 | 0.77 | 0.90 | 0.11 |
| XX | 91 | A | 0.02 | 0.60 | 1.00 | 0.86 |
| XX | 91 | V | 0.00 | 0.74 | 1.00 | 0.81 |
| XX | 91 | AV | 0.00 | 0.49 | 1.00 | 0.88 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad |
|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.02 | 0.01 | 0.04 | 0.00 | 0.93 | 0.00 |
| A | humans | 0.14 | 0.13 | 0.12 | 0.07 | 0.44 | 0.10 |
| V | model (standard) | 0.00 | 0.02 | 0.00 | 0.01 | 0.97 | 0.00 |
| V | humans | 0.14 | 0.17 | 0.13 | 0.17 | 0.26 | 0.13 |
| AV | model (standard) | 0.00 | 0.02 | 0.00 | 0.01 | 0.96 | 0.00 |
| AV | humans | 0.14 | 0.17 | 0.17 | 0.15 | 0.26 | 0.11 |

