# Full-run analysis: qwen25 vs. RAVDESS speech humans (1440 clips, 24 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 3.000). One option order per clip (order 1). 

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | AV > A > V | A > V > AV | — | **Yes** |
| Entropy drop A → AV | -0.28 [-0.32, -0.24] | 0.45 [0.39, 0.52] | -0.73 [-0.80, -0.66] | **Yes** |
| JSD above the human noise ceiling | A 0.30 [0.27, 0.32]; V 0.35 [0.32, 0.37]; AV 0.39 [0.36, 0.41] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.65 [0.62, 0.68] | 0.60 [0.55, 0.64] | 0.05 [0.00, 0.11] | **No** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.49 [0.46, 0.52] | 0.20 [0.17, 0.24] | 0.21 [0.18, 0.24] |
| standard, calibrated | 0.40 [0.37, 0.42] | 0.13 [0.10, 0.16] | 0.19 [0.17, 0.22] |
| cue | 0.24 [0.22, 0.25] | 0.16 [0.13, 0.20] | 0.16 [0.14, 0.19] |
| cue, calibrated | 0.27 [0.25, 0.29] | 0.13 [0.10, 0.16] | 0.21 [0.18, 0.24] |
| humans | 0.18 [0.15, 0.20] | 0.09 [0.08, 0.11] | 0.09 [0.07, 0.10] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.93 [0.90, 0.96] | 0.86 [0.79, 0.92] | 1.21 [1.16, 1.25] | -0.28 [-0.32, -0.24] | -0.73 [-0.80, -0.66] |
| standard, calibrated | 1.03 [1.00, 1.06] | 0.94 [0.85, 1.02] | 1.29 [1.24, 1.33] | -0.26 [-0.29, -0.22] | -0.71 [-0.78, -0.64] |
| cue | 1.18 [1.15, 1.22] | 0.85 [0.79, 0.92] | 1.15 [1.10, 1.20] | 0.03 [-0.01, 0.08] | -0.42 [-0.49, -0.35] |
| cue, calibrated | 1.20 [1.16, 1.24] | 0.90 [0.82, 0.98] | 1.17 [1.12, 1.22] | 0.03 [-0.02, 0.08] | -0.42 [-0.49, -0.35] |
| humans | 1.09 [1.04, 1.15] | 0.82 [0.76, 0.89] | 0.64 [0.59, 0.69] | 0.45 [0.39, 0.52] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -3.44 [-3.54, -3.34] | -3.93 [-4.13, -3.71] | -3.11 [-3.24, -2.98] |
| standard, calibrated | -3.14 [-3.23, -3.04] | -3.52 [-3.73, -3.30] | -2.98 [-3.11, -2.86] |
| cue | -2.98 [-3.07, -2.88] | -3.87 [-4.08, -3.64] | -3.10 [-3.26, -2.96] |
| cue, calibrated | -2.82 [-2.91, -2.73] | -3.55 [-3.77, -3.33] | -3.04 [-3.18, -2.92] |
| base rates from other clips | -2.97 [-2.99, -2.94] | -2.97 [-2.99, -2.96] | -2.99 [-2.99, -2.98] |
| one rater predicted from the others | -1.75 [-1.81, -1.68] | -1.43 [-1.51, -1.35] | -1.21 [-1.28, -1.15] |
| uniform | -3.00 | -3.00 | -3.00 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.30 [0.27, 0.32] | 0.35 [0.32, 0.37] | 0.39 [0.36, 0.41] |
| standard, calibrated | 0.28 [0.26, 0.30] | 0.34 [0.31, 0.36] | 0.38 [0.35, 0.40] |
| cue | 0.24 [0.22, 0.27] | 0.35 [0.32, 0.37] | 0.37 [0.35, 0.40] |
| cue, calibrated | 0.25 [0.23, 0.26] | 0.34 [0.31, 0.36] | 0.36 [0.34, 0.39] |
| (ceiling itself: half vs. half JSD) | 0.21 [0.20, 0.22] | 0.16 [0.14, 0.17] | 0.12 [0.11, 0.13] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.29 / 0.41 | 0.35 / 0.42 | 0.41 / 0.42 |
| standard, calibrated | 0.33 / 0.44 | 0.36 / 0.43 | 0.43 / 0.45 |
| cue | 0.39 / 0.45 | 0.38 / 0.42 | 0.45 / 0.46 |
| cue, calibrated | 0.39 / 0.47 | 0.38 / 0.43 | 0.43 / 0.45 |
| humans (majority vote) | 0.73 / 1.00 | 0.84 / 1.00 | 0.92 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.65 [0.62, 0.68] | 0.05 [0.00, 0.11] |
| standard, calibrated | 0.60 [0.56, 0.63] | -0.00 [-0.06, 0.06] |
| cue | 0.62 [0.58, 0.66] | 0.02 [-0.04, 0.09] |
| cue, calibrated | 0.63 [0.61, 0.66] | 0.03 [-0.02, 0.09] |
| humans | 0.60 [0.55, 0.64] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.56 | 0.13 | 0.21 | 0.32 | 0.32 |
| V | 0.59 | 0.18 | 0.25 | 0.18 | 0.23 |
| AV | 0.60 | 0.17 | 0.20 | 0.22 | 0.13 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the acted emotion, by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Neutral | A | 0.90 | 0.67 |
| Neutral | V | 0.56 | 0.68 |
| Neutral | AV | 0.59 | 0.69 |
| Calm | A | 0.10 | 0.49 |
| Calm | V | 0.33 | 0.46 |
| Calm | AV | 0.28 | 0.61 |
| Happy | A | 0.13 | 0.39 |
| Happy | V | 0.87 | 0.88 |
| Happy | AV | 0.53 | 0.83 |
| Sad | A | 0.35 | 0.49 |
| Sad | V | 0.66 | 0.69 |
| Sad | AV | 0.58 | 0.71 |
| Anger | A | 0.50 | 0.77 |
| Anger | V | 0.29 | 0.87 |
| Anger | AV | 0.55 | 0.86 |
| Fear | A | 0.44 | 0.68 |
| Fear | V | 0.04 | 0.70 |
| Fear | AV | 0.33 | 0.80 |
| Surprise | A | 0.07 | 0.56 |
| Surprise | V | 0.01 | 0.70 |
| Surprise | AV | 0.01 | 0.90 |
| Disgust | A | 0.02 | 0.71 |
| Disgust | V | 0.04 | 0.69 |
| Disgust | AV | 0.05 | 0.88 |

### 4b. By intensity level (normal / strong)

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| normal | 768 | A | 0.87 | 1.23 | 0.64 | 0.27 |
| normal | 768 | V | 0.93 | 0.92 | 0.27 | 0.15 |
| normal | 768 | AV | 1.32 | 0.75 | 0.29 | 0.15 |
| strong | 672 | A | 1.00 | 0.94 | 0.33 | 0.07 |
| strong | 672 | V | 0.78 | 0.71 | 0.13 | 0.03 |
| strong | 672 | AV | 1.07 | 0.51 | 0.11 | 0.02 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Neutral | Calm | Happy | Sad | Anger | Fear | Surprise | Disgust |
|---|---|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.49 | 0.07 | 0.03 | 0.07 | 0.14 | 0.10 | 0.09 | 0.03 |
| A | model (cue, calibrated) | 0.27 | 0.07 | 0.06 | 0.11 | 0.19 | 0.19 | 0.05 | 0.07 |
| A | humans | 0.18 | 0.12 | 0.08 | 0.11 | 0.14 | 0.13 | 0.10 | 0.14 |
| V | model (standard) | 0.20 | 0.14 | 0.17 | 0.28 | 0.10 | 0.01 | 0.05 | 0.04 |
| V | model (cue, calibrated) | 0.13 | 0.12 | 0.17 | 0.31 | 0.10 | 0.04 | 0.06 | 0.07 |
| V | humans | 0.09 | 0.09 | 0.17 | 0.15 | 0.15 | 0.12 | 0.12 | 0.11 |
| AV | model (standard) | 0.21 | 0.10 | 0.09 | 0.19 | 0.19 | 0.06 | 0.10 | 0.05 |
| AV | model (cue, calibrated) | 0.21 | 0.07 | 0.12 | 0.21 | 0.13 | 0.10 | 0.05 | 0.12 |
| AV | humans | 0.09 | 0.11 | 0.15 | 0.11 | 0.13 | 0.12 | 0.15 | 0.14 |

