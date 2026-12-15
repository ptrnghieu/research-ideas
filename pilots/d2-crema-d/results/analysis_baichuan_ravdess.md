# Full-run analysis: baichuan vs. RAVDESS speech humans (1440 clips, 24 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 3.000). One option order per clip (order 1). 

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | V > AV > A | A > V > AV | — | **Yes** |
| Entropy drop A → AV | -0.39 [-0.45, -0.33] | 0.45 [0.39, 0.52] | -0.84 [-0.91, -0.77] | **Yes** |
| JSD above the human noise ceiling | A 0.49 [0.46, 0.52]; V 0.36 [0.34, 0.39]; AV 0.47 [0.45, 0.49] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.98 [0.97, 0.99] | 0.60 [0.55, 0.64] | 0.38 [0.34, 0.43] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.78 [0.76, 0.80] | 0.27 [0.23, 0.31] | 0.32 [0.28, 0.36] |
| standard, calibrated | 0.57 [0.55, 0.59] | 0.05 [0.04, 0.06] | 0.10 [0.08, 0.12] |
| cue | 0.78 [0.77, 0.79] | 0.22 [0.19, 0.26] | 0.26 [0.23, 0.30] |
| cue, calibrated | 0.38 [0.36, 0.39] | 0.05 [0.04, 0.07] | 0.09 [0.07, 0.11] |
| humans | 0.18 [0.15, 0.20] | 0.09 [0.08, 0.11] | 0.09 [0.07, 0.10] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.78 [0.75, 0.82] | 1.20 [1.15, 1.25] | 1.17 [1.13, 1.22] | -0.39 [-0.45, -0.33] | -0.84 [-0.91, -0.77] |
| standard, calibrated | 1.43 [1.40, 1.47] | 1.26 [1.20, 1.31] | 1.32 [1.25, 1.40] | 0.11 [0.02, 0.19] | -0.35 [-0.45, -0.24] |
| cue | 0.81 [0.78, 0.83] | 1.26 [1.21, 1.31] | 1.30 [1.26, 1.35] | -0.49 [-0.55, -0.44] | -0.95 [-1.02, -0.88] |
| cue, calibrated | 1.88 [1.85, 1.91] | 1.30 [1.23, 1.37] | 1.37 [1.30, 1.44] | 0.51 [0.44, 0.59] | 0.06 [-0.04, 0.16] |
| humans | 1.09 [1.04, 1.15] | 0.82 [0.76, 0.89] | 0.64 [0.59, 0.69] | 0.45 [0.39, 0.52] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -4.81 [-4.95, -4.66] | -3.34 [-3.50, -3.15] | -3.88 [-4.06, -3.71] |
| standard, calibrated | -3.63 [-3.72, -3.52] | -3.07 [-3.25, -2.89] | -3.48 [-3.69, -3.29] |
| cue | -4.85 [-4.98, -4.70] | -3.13 [-3.30, -2.94] | -3.55 [-3.71, -3.40] |
| cue, calibrated | -3.22 [-3.28, -3.15] | -2.99 [-3.18, -2.79] | -3.34 [-3.53, -3.17] |
| base rates from other clips | -2.97 [-2.99, -2.94] | -2.97 [-2.99, -2.96] | -2.99 [-2.99, -2.98] |
| one rater predicted from the others | -1.75 [-1.81, -1.68] | -1.43 [-1.51, -1.35] | -1.21 [-1.28, -1.15] |
| uniform | -3.00 | -3.00 | -3.00 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.49 [0.46, 0.52] | 0.36 [0.34, 0.39] | 0.47 [0.45, 0.49] |
| standard, calibrated | 0.45 [0.42, 0.48] | 0.36 [0.33, 0.38] | 0.44 [0.42, 0.46] |
| cue | 0.49 [0.45, 0.52] | 0.35 [0.33, 0.37] | 0.45 [0.43, 0.47] |
| cue, calibrated | 0.44 [0.42, 0.46] | 0.35 [0.32, 0.37] | 0.44 [0.42, 0.46] |
| (ceiling itself: half vs. half JSD) | 0.21 [0.20, 0.23] | 0.16 [0.14, 0.17] | 0.12 [0.11, 0.13] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.08 / 0.22 | 0.30 / 0.39 | 0.30 / 0.33 |
| standard, calibrated | 0.10 / 0.24 | 0.32 / 0.38 | 0.38 / 0.39 |
| cue | 0.07 / 0.21 | 0.32 / 0.41 | 0.32 / 0.35 |
| cue, calibrated | 0.12 / 0.24 | 0.35 / 0.40 | 0.38 / 0.40 |
| humans (majority vote) | 0.73 / 1.00 | 0.84 / 1.00 | 0.92 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.98 [0.97, 0.99] | 0.38 [0.34, 0.43] |
| standard, calibrated | 0.94 [0.93, 0.96] | 0.34 [0.29, 0.39] |
| cue | 0.97 [0.96, 0.98] | 0.37 [0.32, 0.42] |
| cue, calibrated | 0.93 [0.92, 0.95] | 0.33 [0.28, 0.39] |
| humans | 0.60 [0.55, 0.64] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.56 | -0.03 | 0.03 | -0.04 | 0.08 |
| V | 0.59 | 0.08 | 0.28 | 0.12 | 0.30 |
| AV | 0.60 | -0.09 | 0.22 | -0.03 | 0.23 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the acted emotion, by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Neutral | A | 0.80 | 0.67 |
| Neutral | V | 0.74 | 0.68 |
| Neutral | AV | 0.77 | 0.69 |
| Calm | A | 0.03 | 0.49 |
| Calm | V | 0.14 | 0.46 |
| Calm | AV | 0.10 | 0.61 |
| Happy | A | 0.07 | 0.39 |
| Happy | V | 0.82 | 0.88 |
| Happy | AV | 0.74 | 0.83 |
| Sad | A | 0.04 | 0.49 |
| Sad | V | 0.43 | 0.69 |
| Sad | AV | 0.43 | 0.71 |
| Anger | A | 0.09 | 0.77 |
| Anger | V | 0.20 | 0.87 |
| Anger | AV | 0.20 | 0.86 |
| Fear | A | 0.02 | 0.68 |
| Fear | V | 0.12 | 0.70 |
| Fear | AV | 0.15 | 0.80 |
| Surprise | A | 0.03 | 0.56 |
| Surprise | V | 0.01 | 0.70 |
| Surprise | AV | 0.01 | 0.90 |
| Disgust | A | 0.01 | 0.71 |
| Disgust | V | 0.06 | 0.69 |
| Disgust | AV | 0.03 | 0.88 |

### 4b. By intensity level (normal / strong)

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| normal | 768 | A | 0.76 | 1.23 | 0.81 | 0.27 |
| normal | 768 | V | 1.21 | 0.92 | 0.36 | 0.15 |
| normal | 768 | AV | 1.17 | 0.75 | 0.42 | 0.15 |
| strong | 672 | A | 0.81 | 0.94 | 0.75 | 0.07 |
| strong | 672 | V | 1.18 | 0.71 | 0.17 | 0.03 |
| strong | 672 | AV | 1.18 | 0.51 | 0.21 | 0.02 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Neutral | Calm | Happy | Sad | Anger | Fear | Surprise | Disgust |
|---|---|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.78 | 0.03 | 0.06 | 0.02 | 0.06 | 0.01 | 0.03 | 0.01 |
| A | model (cue, calibrated) | 0.38 | 0.09 | 0.07 | 0.08 | 0.14 | 0.11 | 0.08 | 0.06 |
| A | humans | 0.18 | 0.12 | 0.08 | 0.11 | 0.14 | 0.13 | 0.10 | 0.14 |
| V | model (standard) | 0.27 | 0.07 | 0.21 | 0.16 | 0.09 | 0.04 | 0.09 | 0.07 |
| V | model (cue, calibrated) | 0.05 | 0.06 | 0.19 | 0.24 | 0.11 | 0.10 | 0.12 | 0.13 |
| V | humans | 0.09 | 0.09 | 0.17 | 0.15 | 0.15 | 0.12 | 0.12 | 0.11 |
| AV | model (standard) | 0.32 | 0.06 | 0.18 | 0.17 | 0.08 | 0.05 | 0.10 | 0.04 |
| AV | model (cue, calibrated) | 0.09 | 0.05 | 0.17 | 0.25 | 0.10 | 0.16 | 0.08 | 0.10 |
| AV | humans | 0.09 | 0.11 | 0.15 | 0.11 | 0.13 | 0.12 | 0.15 | 0.14 |

