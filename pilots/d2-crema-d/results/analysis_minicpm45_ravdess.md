# Full-run analysis: minicpm45 vs. RAVDESS speech humans (1440 clips, 24 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 3.000). One option order per clip (order 1). 

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | V > A > AV | A > V > AV | — | **Yes** |
| Entropy drop A → AV | 0.03 [-0.05, 0.11] | 0.45 [0.39, 0.52] | -0.42 [-0.52, -0.33] | **Yes** |
| JSD above the human noise ceiling | A 0.42 [0.39, 0.45]; V 0.41 [0.38, 0.43]; AV 0.45 [0.43, 0.47] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.64 [0.60, 0.68] | 0.60 [0.55, 0.64] | 0.04 [-0.02, 0.10] | **No** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.71 [0.66, 0.75] | 0.38 [0.33, 0.42] | 0.37 [0.31, 0.42] |
| standard, calibrated | 0.33 [0.30, 0.37] | 0.02 [0.01, 0.02] | 0.09 [0.07, 0.12] |
| cue | 0.62 [0.58, 0.67] | 0.43 [0.38, 0.49] | 0.32 [0.27, 0.38] |
| cue, calibrated | 0.25 [0.22, 0.28] | 0.01 [0.01, 0.02] | 0.08 [0.06, 0.11] |
| humans | 0.18 [0.15, 0.20] | 0.09 [0.08, 0.11] | 0.09 [0.07, 0.10] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.71 [0.63, 0.79] | 0.88 [0.82, 0.94] | 0.68 [0.63, 0.72] | 0.03 [-0.05, 0.11] | -0.42 [-0.52, -0.33] |
| standard, calibrated | 1.56 [1.51, 1.61] | 0.96 [0.91, 1.01] | 0.92 [0.88, 0.96] | 0.64 [0.57, 0.72] | 0.19 [0.10, 0.27] |
| cue | 0.89 [0.81, 0.96] | 0.84 [0.78, 0.89] | 0.64 [0.60, 0.68] | 0.24 [0.17, 0.32] | -0.21 [-0.30, -0.12] |
| cue, calibrated | 1.43 [1.40, 1.47] | 1.00 [0.94, 1.05] | 0.81 [0.77, 0.85] | 0.62 [0.57, 0.68] | 0.17 [0.09, 0.24] |
| humans | 1.09 [1.04, 1.15] | 0.82 [0.76, 0.89] | 0.64 [0.59, 0.69] | 0.45 [0.39, 0.52] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -5.11 [-5.36, -4.88] | -4.20 [-4.46, -3.95] | -4.55 [-4.82, -4.29] |
| standard, calibrated | -3.18 [-3.30, -3.07] | -3.85 [-4.04, -3.65] | -3.73 [-3.95, -3.50] |
| cue | -4.81 [-5.04, -4.60] | -4.41 [-4.68, -4.12] | -4.49 [-4.78, -4.21] |
| cue, calibrated | -3.54 [-3.70, -3.39] | -3.84 [-4.03, -3.66] | -3.83 [-4.09, -3.57] |
| base rates from other clips | -2.97 [-2.99, -2.94] | -2.97 [-2.99, -2.96] | -2.99 [-2.99, -2.98] |
| one rater predicted from the others | -1.75 [-1.81, -1.68] | -1.43 [-1.51, -1.35] | -1.21 [-1.28, -1.15] |
| uniform | -3.00 | -3.00 | -3.00 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.42 [0.39, 0.45] | 0.41 [0.38, 0.43] | 0.45 [0.43, 0.47] |
| standard, calibrated | 0.36 [0.33, 0.38] | 0.44 [0.42, 0.46] | 0.43 [0.41, 0.44] |
| cue | 0.40 [0.37, 0.43] | 0.42 [0.39, 0.45] | 0.43 [0.41, 0.46] |
| cue, calibrated | 0.36 [0.33, 0.38] | 0.45 [0.42, 0.47] | 0.42 [0.40, 0.44] |
| (ceiling itself: half vs. half JSD) | 0.21 [0.20, 0.23] | 0.16 [0.14, 0.17] | 0.12 [0.11, 0.13] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.16 / 0.29 | 0.27 / 0.36 | 0.34 / 0.38 |
| standard, calibrated | 0.22 / 0.33 | 0.22 / 0.27 | 0.35 / 0.37 |
| cue | 0.17 / 0.30 | 0.26 / 0.34 | 0.35 / 0.38 |
| cue, calibrated | 0.26 / 0.30 | 0.21 / 0.27 | 0.37 / 0.38 |
| humans (majority vote) | 0.73 / 1.00 | 0.84 / 1.00 | 0.92 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.64 [0.60, 0.68] | 0.04 [-0.02, 0.10] |
| standard, calibrated | 0.74 [0.71, 0.77] | 0.14 [0.08, 0.19] |
| cue | 0.67 [0.62, 0.71] | 0.07 [0.01, 0.13] |
| cue, calibrated | 0.66 [0.62, 0.70] | 0.06 [0.01, 0.11] |
| humans | 0.60 [0.55, 0.64] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.57 | -0.28 | 0.06 | -0.25 | 0.03 |
| V | 0.59 | 0.02 | 0.12 | -0.02 | 0.16 |
| AV | 0.61 | -0.08 | 0.06 | -0.05 | 0.07 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the acted emotion, by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Neutral | A | 0.98 | 0.67 |
| Neutral | V | 0.88 | 0.68 |
| Neutral | AV | 0.96 | 0.69 |
| Calm | A | 0.01 | 0.49 |
| Calm | V | 0.10 | 0.46 |
| Calm | AV | 0.10 | 0.61 |
| Happy | A | 0.10 | 0.39 |
| Happy | V | 0.90 | 0.88 |
| Happy | AV | 0.90 | 0.83 |
| Sad | A | 0.03 | 0.49 |
| Sad | V | 0.32 | 0.69 |
| Sad | AV | 0.26 | 0.71 |
| Anger | A | 0.20 | 0.77 |
| Anger | V | 0.15 | 0.87 |
| Anger | AV | 0.37 | 0.86 |
| Fear | A | 0.17 | 0.68 |
| Fear | V | 0.08 | 0.70 |
| Fear | AV | 0.29 | 0.80 |
| Surprise | A | 0.05 | 0.56 |
| Surprise | V | 0.01 | 0.70 |
| Surprise | AV | 0.01 | 0.90 |
| Disgust | A | 0.00 | 0.71 |
| Disgust | V | 0.02 | 0.69 |
| Disgust | AV | 0.01 | 0.88 |

### 4b. By intensity level (normal / strong)

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| normal | 768 | A | 0.39 | 1.23 | 0.88 | 0.27 |
| normal | 768 | V | 0.83 | 0.92 | 0.48 | 0.15 |
| normal | 768 | AV | 0.62 | 0.75 | 0.52 | 0.15 |
| strong | 672 | A | 1.07 | 0.94 | 0.51 | 0.07 |
| strong | 672 | V | 0.94 | 0.71 | 0.25 | 0.03 |
| strong | 672 | AV | 0.75 | 0.51 | 0.19 | 0.02 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Neutral | Calm | Happy | Sad | Anger | Fear | Surprise | Disgust |
|---|---|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.71 | 0.01 | 0.06 | 0.02 | 0.08 | 0.06 | 0.07 | 0.00 |
| A | model (cue, calibrated) | 0.25 | 0.22 | 0.18 | 0.05 | 0.06 | 0.07 | 0.16 | 0.02 |
| A | humans | 0.18 | 0.12 | 0.08 | 0.11 | 0.14 | 0.13 | 0.10 | 0.14 |
| V | model (standard) | 0.38 | 0.08 | 0.24 | 0.14 | 0.06 | 0.02 | 0.05 | 0.02 |
| V | model (cue, calibrated) | 0.01 | 0.16 | 0.38 | 0.11 | 0.05 | 0.02 | 0.11 | 0.15 |
| V | humans | 0.09 | 0.09 | 0.17 | 0.15 | 0.15 | 0.12 | 0.12 | 0.11 |
| AV | model (standard) | 0.37 | 0.05 | 0.20 | 0.10 | 0.12 | 0.07 | 0.09 | 0.01 |
| AV | model (cue, calibrated) | 0.08 | 0.19 | 0.23 | 0.09 | 0.10 | 0.07 | 0.15 | 0.07 |
| AV | humans | 0.09 | 0.11 | 0.15 | 0.11 | 0.13 | 0.12 | 0.15 | 0.14 |

