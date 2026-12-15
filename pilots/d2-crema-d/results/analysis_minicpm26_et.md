# Full-run analysis: minicpm26 vs. EmotionTalk (test split) humans (1929 clips, 84 dialogues)

Means over clips; 95% intervals from a cluster bootstrap over dialogues. Entropy in bits (max 2.807). One option order per clip (order 1).  Humans: 5 annotators per clip and condition. **Caveat:** the test split has only 4 speakers; intervals cover clips and dialogues, not generalisation to new speakers.

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | A > AV > V | V > AV > A | — | **Yes** |
| Entropy drop A → AV | 0.36 [0.31, 0.41] | -0.03 [-0.06, 0.00] | 0.39 [0.32, 0.45] | **Yes** |
| JSD above the human noise ceiling | A 0.32 [0.31, 0.34]; V 0.39 [0.34, 0.44]; AV 0.36 [0.32, 0.41] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.88 [0.85, 0.89] | 0.28 [0.25, 0.31] | 0.60 [0.56, 0.63] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.40 [0.37, 0.43] | 0.93 [0.92, 0.95] | 0.79 [0.76, 0.81] |
| standard, calibrated | 0.05 [0.05, 0.06] | 0.29 [0.27, 0.32] | 0.08 [0.07, 0.10] |
| cue | 0.35 [0.32, 0.38] | 0.90 [0.89, 0.92] | 0.82 [0.79, 0.84] |
| cue, calibrated | 0.07 [0.06, 0.07] | 0.23 [0.21, 0.25] | 0.11 [0.09, 0.12] |
| humans | 0.49 [0.43, 0.54] | 0.41 [0.36, 0.46] | 0.41 [0.36, 0.46] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.79 [0.76, 0.82] | 0.14 [0.11, 0.16] | 0.43 [0.39, 0.48] | 0.36 [0.31, 0.41] | 0.39 [0.32, 0.45] |
| standard, calibrated | 0.80 [0.75, 0.85] | 0.96 [0.94, 0.99] | 1.00 [0.95, 1.05] | -0.20 [-0.25, -0.15] | -0.17 [-0.23, -0.11] |
| cue | 0.87 [0.83, 0.90] | 0.21 [0.18, 0.24] | 0.40 [0.36, 0.44] | 0.47 [0.41, 0.53] | 0.50 [0.43, 0.56] |
| cue, calibrated | 0.86 [0.81, 0.91] | 1.20 [1.15, 1.24] | 0.97 [0.90, 1.04] | -0.11 [-0.19, -0.04] | -0.09 [-0.17, -0.01] |
| humans | 0.29 [0.26, 0.32] | 0.39 [0.36, 0.43] | 0.32 [0.28, 0.35] | -0.03 [-0.06, 0.00] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -1.76 [-1.88, -1.65] | -4.59 [-5.03, -4.16] | -3.00 [-3.29, -2.69] |
| standard, calibrated | -3.23 [-3.43, -3.02] | -3.20 [-3.54, -2.85] | -2.93 [-3.10, -2.76] |
| cue | -1.72 [-1.84, -1.61] | -4.38 [-4.84, -3.95] | -3.03 [-3.35, -2.71] |
| cue, calibrated | -2.92 [-3.09, -2.74] | -2.78 [-3.04, -2.52] | -2.80 [-2.96, -2.64] |
| base rates from other clips | -2.24 [-2.35, -2.13] | -2.29 [-2.38, -2.20] | -2.43 [-2.52, -2.33] |
| one rater predicted from the others | -1.10 [-1.14, -1.07] | -1.24 [-1.29, -1.19] | -1.14 [-1.19, -1.10] |
| uniform | -2.81 | -2.81 | -2.81 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.32 [0.31, 0.34] | 0.39 [0.34, 0.44] | 0.36 [0.32, 0.41] |
| standard, calibrated | 0.52 [0.49, 0.56] | 0.48 [0.44, 0.51] | 0.52 [0.49, 0.55] |
| cue | 0.33 [0.32, 0.35] | 0.38 [0.34, 0.43] | 0.37 [0.33, 0.41] |
| cue, calibrated | 0.51 [0.48, 0.55] | 0.49 [0.46, 0.52] | 0.52 [0.49, 0.55] |
| (ceiling itself: half vs. half JSD) | 0.10 [0.09, 0.11] | 0.14 [0.12, 0.15] | 0.11 [0.10, 0.12] |

### 2d. Accuracy (top = final AV label (annotators' aggregate)) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.55 / 0.61 | 0.44 / 0.45 | 0.49 / 0.49 |
| standard, calibrated | 0.36 / 0.35 | 0.34 / 0.39 | 0.36 / 0.36 |
| cue | 0.54 / 0.60 | 0.45 / 0.45 | 0.49 / 0.49 |
| cue, calibrated | 0.36 / 0.35 | 0.33 / 0.39 | 0.34 / 0.34 |
| humans (majority vote) | 0.69 / 1.00 | 0.66 / 1.00 | 1.00 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.88 [0.85, 0.89] | 0.60 [0.56, 0.63] |
| standard, calibrated | 0.49 [0.46, 0.51] | 0.21 [0.17, 0.25] |
| cue | 0.96 [0.95, 0.97] | 0.68 [0.65, 0.71] |
| cue, calibrated | 0.71 [0.68, 0.74] | 0.43 [0.39, 0.47] |
| humans | 0.28 [0.25, 0.31] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.04 | 0.11 | -0.03 | 0.06 | -0.03 |
| V | -0.13 | -0.07 | 0.14 | -0.06 | 0.14 |
| AV | -0.11 | 0.04 | 0.06 | 0.02 | 0.12 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the final AV label (annotators' aggregate), by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Anger | A | 0.57 | 0.75 |
| Anger | V | 0.00 | 0.71 |
| Anger | AV | 0.09 | 0.93 |
| Disgust | A | 0.23 | 0.38 |
| Disgust | V | 0.01 | 0.27 |
| Disgust | AV | 0.07 | 0.83 |
| Fear | A | 0.28 | 0.49 |
| Fear | V | 0.00 | 0.38 |
| Fear | AV | 0.07 | 0.87 |
| Happy | A | 0.32 | 0.54 |
| Happy | V | 0.22 | 0.91 |
| Happy | AV | 0.32 | 0.94 |
| Neutral | A | 0.55 | 0.81 |
| Neutral | V | 0.98 | 0.71 |
| Neutral | AV | 0.90 | 0.92 |
| Sad | A | 0.51 | 0.54 |
| Sad | V | 0.01 | 0.36 |
| Sad | AV | 0.20 | 0.89 |
| Surprise | A | 0.38 | 0.48 |
| Surprise | V | 0.09 | 0.27 |
| Surprise | AV | 0.27 | 0.90 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad | Surprise |
|---|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.17 | 0.07 | 0.05 | 0.09 | 0.40 | 0.08 | 0.14 |
| A | model (cue, calibrated) | 0.24 | 0.15 | 0.12 | 0.24 | 0.07 | 0.14 | 0.04 |
| A | humans | 0.18 | 0.07 | 0.05 | 0.09 | 0.49 | 0.05 | 0.08 |
| V | model (standard) | 0.00 | 0.01 | 0.00 | 0.03 | 0.93 | 0.00 | 0.02 |
| V | model (cue, calibrated) | 0.02 | 0.15 | 0.08 | 0.32 | 0.23 | 0.09 | 0.11 |
| V | humans | 0.22 | 0.06 | 0.04 | 0.18 | 0.41 | 0.05 | 0.04 |
| AV | model (standard) | 0.02 | 0.02 | 0.01 | 0.05 | 0.79 | 0.03 | 0.08 |
| AV | model (cue, calibrated) | 0.08 | 0.08 | 0.07 | 0.42 | 0.11 | 0.09 | 0.16 |
| AV | humans | 0.18 | 0.07 | 0.06 | 0.12 | 0.41 | 0.06 | 0.09 |

## 5. Text only (transcript), standard prompt

| Measure | Model | Humans / reference |
|---|---|---|
| P(Neutral) | 0.32 [0.29, 0.35] | 0.46 [0.42, 0.50] |
| Entropy (model matched to 5 votes) | 0.44 [0.42, 0.46] | 0.50 [0.47, 0.52] |
| Log-likelihood of human votes | -3.46 [-3.64, -3.29] | base rates -2.31 [-2.40, -2.21] |
| Agreement with human majority | 0.42 | — |

### 5b. Which single condition does the AV judgement resemble most? (share of clips, smallest JSD)

| Who | closest to T (words) | closest to A (voice) | closest to V (face) |
|---|---|---|---|
| humans | 0.34 | 0.45 | 0.21 |
| model (standard) | 0.08 | 0.10 | 0.81 |

