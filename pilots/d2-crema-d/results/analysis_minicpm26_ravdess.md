# Full-run analysis: minicpm26 vs. RAVDESS speech humans (1440 clips, 24 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 3.000). One option order per clip (order 1). 

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | A > AV > V | A > V > AV | — | **Yes** |
| Entropy drop A → AV | 0.44 [0.36, 0.53] | 0.45 [0.39, 0.52] | -0.02 [-0.13, 0.10] | **No** |
| JSD above the human noise ceiling | A 0.42 [0.40, 0.44]; V 0.53 [0.50, 0.56]; AV 0.57 [0.54, 0.59] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.96 [0.95, 0.98] | 0.60 [0.55, 0.64] | 0.36 [0.32, 0.41] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.21 [0.19, 0.22] | 0.70 [0.65, 0.75] | 0.65 [0.59, 0.70] |
| standard, calibrated | 0.04 [0.04, 0.05] | 0.06 [0.04, 0.07] | 0.04 [0.03, 0.05] |
| cue | 0.35 [0.33, 0.38] | 0.72 [0.67, 0.77] | 0.68 [0.63, 0.74] |
| cue, calibrated | 0.04 [0.04, 0.05] | 0.23 [0.18, 0.27] | 0.05 [0.04, 0.07] |
| humans | 0.18 [0.15, 0.20] | 0.09 [0.08, 0.11] | 0.09 [0.07, 0.10] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 1.07 [1.02, 1.11] | 0.56 [0.50, 0.62] | 0.63 [0.57, 0.69] | 0.44 [0.36, 0.53] | -0.02 [-0.13, 0.10] |
| standard, calibrated | 1.34 [1.29, 1.39] | 1.11 [1.04, 1.19] | 1.14 [1.08, 1.20] | 0.21 [0.14, 0.27] | -0.25 [-0.33, -0.16] |
| cue | 1.00 [0.97, 1.03] | 0.52 [0.45, 0.57] | 0.61 [0.55, 0.67] | 0.39 [0.32, 0.47] | -0.06 [-0.16, 0.04] |
| cue, calibrated | 1.51 [1.45, 1.57] | 1.11 [1.05, 1.16] | 1.19 [1.13, 1.26] | 0.32 [0.24, 0.39] | -0.13 [-0.23, -0.04] |
| humans | 1.09 [1.04, 1.15] | 0.82 [0.76, 0.89] | 0.64 [0.59, 0.69] | 0.45 [0.39, 0.52] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -4.57 [-4.74, -4.40] | -5.27 [-5.55, -4.97] | -5.03 [-5.33, -4.73] |
| standard, calibrated | -4.23 [-4.40, -4.07] | -3.79 [-3.92, -3.65] | -3.46 [-3.60, -3.34] |
| cue | -4.21 [-4.37, -4.05] | -5.55 [-5.86, -5.20] | -5.08 [-5.37, -4.81] |
| cue, calibrated | -4.21 [-4.38, -4.05] | -3.48 [-3.60, -3.36] | -3.41 [-3.53, -3.30] |
| base rates from other clips | -2.97 [-2.99, -2.94] | -2.97 [-2.99, -2.96] | -2.99 [-2.99, -2.98] |
| one rater predicted from the others | -1.75 [-1.81, -1.68] | -1.43 [-1.51, -1.35] | -1.21 [-1.28, -1.15] |
| uniform | -3.00 | -3.00 | -3.00 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.42 [0.40, 0.44] | 0.53 [0.50, 0.56] | 0.57 [0.54, 0.59] |
| standard, calibrated | 0.46 [0.44, 0.48] | 0.45 [0.43, 0.48] | 0.48 [0.46, 0.50] |
| cue | 0.37 [0.35, 0.40] | 0.55 [0.52, 0.58] | 0.59 [0.56, 0.62] |
| cue, calibrated | 0.44 [0.43, 0.46] | 0.40 [0.38, 0.43] | 0.47 [0.45, 0.49] |
| (ceiling itself: half vs. half JSD) | 0.21 [0.20, 0.23] | 0.16 [0.14, 0.17] | 0.12 [0.11, 0.13] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.23 / 0.29 | 0.17 / 0.22 | 0.20 / 0.23 |
| standard, calibrated | 0.23 / 0.18 | 0.23 / 0.27 | 0.26 / 0.29 |
| cue | 0.21 / 0.32 | 0.16 / 0.21 | 0.18 / 0.20 |
| cue, calibrated | 0.24 / 0.22 | 0.27 / 0.34 | 0.29 / 0.31 |
| humans (majority vote) | 0.73 / 1.00 | 0.84 / 1.00 | 0.92 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.96 [0.95, 0.98] | 0.36 [0.32, 0.41] |
| standard, calibrated | 0.87 [0.85, 0.89] | 0.27 [0.22, 0.32] |
| cue | 0.97 [0.96, 0.98] | 0.37 [0.33, 0.42] |
| cue, calibrated | 0.83 [0.80, 0.86] | 0.23 [0.18, 0.28] |
| humans | 0.60 [0.55, 0.64] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.56 | 0.27 | 0.30 | 0.24 | 0.28 |
| V | 0.59 | -0.23 | 0.24 | -0.26 | 0.09 |
| AV | 0.60 | -0.29 | 0.20 | -0.33 | 0.16 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the acted emotion, by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Neutral | A | 0.44 | 0.67 |
| Neutral | V | 0.99 | 0.68 |
| Neutral | AV | 0.99 | 0.69 |
| Calm | A | 0.09 | 0.49 |
| Calm | V | 0.04 | 0.46 |
| Calm | AV | 0.04 | 0.61 |
| Happy | A | 0.08 | 0.39 |
| Happy | V | 0.58 | 0.88 |
| Happy | AV | 0.61 | 0.83 |
| Sad | A | 0.05 | 0.49 |
| Sad | V | 0.20 | 0.69 |
| Sad | AV | 0.19 | 0.71 |
| Anger | A | 0.30 | 0.77 |
| Anger | V | 0.04 | 0.87 |
| Anger | AV | 0.14 | 0.86 |
| Fear | A | 0.14 | 0.68 |
| Fear | V | 0.02 | 0.70 |
| Fear | AV | 0.07 | 0.80 |
| Surprise | A | 0.66 | 0.56 |
| Surprise | V | 0.04 | 0.70 |
| Surprise | AV | 0.07 | 0.90 |
| Disgust | A | 0.00 | 0.71 |
| Disgust | V | 0.01 | 0.69 |
| Disgust | AV | 0.01 | 0.88 |

### 4b. By intensity level (normal / strong)

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| normal | 768 | A | 1.26 | 1.23 | 0.28 | 0.27 |
| normal | 768 | V | 0.43 | 0.92 | 0.80 | 0.15 |
| normal | 768 | AV | 0.47 | 0.75 | 0.78 | 0.15 |
| strong | 672 | A | 0.85 | 0.94 | 0.12 | 0.07 |
| strong | 672 | V | 0.71 | 0.71 | 0.58 | 0.03 |
| strong | 672 | AV | 0.81 | 0.51 | 0.49 | 0.02 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Neutral | Calm | Happy | Sad | Anger | Fear | Surprise | Disgust |
|---|---|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.21 | 0.04 | 0.07 | 0.01 | 0.08 | 0.04 | 0.55 | 0.01 |
| A | model (cue, calibrated) | 0.04 | 0.01 | 0.12 | 0.09 | 0.24 | 0.20 | 0.27 | 0.03 |
| A | humans | 0.18 | 0.12 | 0.08 | 0.11 | 0.14 | 0.13 | 0.10 | 0.14 |
| V | model (standard) | 0.70 | 0.01 | 0.09 | 0.09 | 0.01 | 0.01 | 0.06 | 0.02 |
| V | model (cue, calibrated) | 0.23 | 0.02 | 0.32 | 0.15 | 0.03 | 0.06 | 0.13 | 0.07 |
| V | humans | 0.09 | 0.09 | 0.17 | 0.15 | 0.15 | 0.12 | 0.12 | 0.11 |
| AV | model (standard) | 0.65 | 0.02 | 0.10 | 0.07 | 0.03 | 0.02 | 0.09 | 0.03 |
| AV | model (cue, calibrated) | 0.05 | 0.01 | 0.34 | 0.15 | 0.04 | 0.07 | 0.16 | 0.17 |
| AV | humans | 0.09 | 0.11 | 0.15 | 0.11 | 0.13 | 0.12 | 0.15 | 0.14 |

