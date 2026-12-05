# Full-run analysis: Qwen2.5-Omni-7B vs. EmotionTalk (test split) humans (1929 clips, 84 dialogues)

Means over clips; 95% intervals from a cluster bootstrap over dialogues. Entropy in bits (max 2.807). One option order per clip (order 1).  Humans: 5 annotators per clip and condition. **Caveat:** the test split has only 4 speakers; intervals cover clips and dialogues, not generalisation to new speakers.

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | A > AV > V | V > AV > A | — | **Yes** |
| Entropy drop A → AV | 0.03 [0.02, 0.05] | -0.03 [-0.06, 0.00] | 0.06 [0.03, 0.09] | **Yes** |
| JSD above the human noise ceiling | A 0.33 [0.31, 0.35]; V 0.32 [0.28, 0.36]; AV 0.30 [0.27, 0.32] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.27 [0.24, 0.30] | 0.28 [0.25, 0.31] | -0.01 [-0.05, 0.04] | **No** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.32 [0.29, 0.35] | 0.73 [0.70, 0.76] | 0.37 [0.34, 0.40] |
| cue | 0.23 [0.21, 0.25] | 0.62 [0.58, 0.65] | 0.27 [0.24, 0.30] |
| standard, calibrated | 0.21 [0.19, 0.23] | 0.46 [0.43, 0.49] | 0.25 [0.22, 0.28] |
| cue, calibrated | 0.20 [0.18, 0.22] | 0.39 [0.36, 0.42] | 0.27 [0.24, 0.30] |
| humans | 0.49 [0.43, 0.54] | 0.41 [0.36, 0.46] | 0.41 [0.36, 0.46] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.69 [0.66, 0.72] | 0.37 [0.34, 0.39] | 0.66 [0.63, 0.69] | 0.03 [0.02, 0.05] | 0.06 [0.03, 0.09] |
| cue | 0.71 [0.67, 0.75] | 0.52 [0.49, 0.55] | 0.70 [0.66, 0.74] | 0.01 [-0.01, 0.03] | 0.04 [0.00, 0.07] |
| standard, calibrated | 0.72 [0.69, 0.76] | 0.87 [0.84, 0.90] | 0.75 [0.71, 0.79] | -0.03 [-0.05, -0.01] | -0.00 [-0.03, 0.03] |
| cue, calibrated | 0.72 [0.68, 0.76] | 0.87 [0.84, 0.91] | 0.76 [0.71, 0.80] | -0.04 [-0.06, -0.02] | -0.01 [-0.04, 0.02] |
| humans | 0.29 [0.26, 0.32] | 0.39 [0.36, 0.43] | 0.32 [0.28, 0.35] | -0.03 [-0.06, 0.00] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -1.88 [-2.00, -1.76] | -3.04 [-3.40, -2.69] | -1.87 [-2.04, -1.68] |
| cue | -2.14 [-2.27, -2.00] | -2.64 [-2.95, -2.34] | -2.01 [-2.20, -1.82] |
| standard, calibrated | -2.31 [-2.45, -2.16] | -2.36 [-2.61, -2.12] | -2.04 [-2.20, -1.87] |
| cue, calibrated | -2.33 [-2.47, -2.19] | -2.34 [-2.59, -2.10] | -2.00 [-2.16, -1.83] |
| base rates from other clips | -2.24 [-2.35, -2.13] | -2.29 [-2.38, -2.20] | -2.43 [-2.52, -2.33] |
| one rater predicted from the others | -1.10 [-1.14, -1.07] | -1.24 [-1.29, -1.19] | -1.14 [-1.19, -1.10] |
| uniform | -2.81 | -2.81 | -2.81 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.33 [0.31, 0.35] | 0.32 [0.28, 0.36] | 0.30 [0.27, 0.32] |
| cue | 0.38 [0.36, 0.41] | 0.31 [0.27, 0.36] | 0.33 [0.31, 0.36] |
| standard, calibrated | 0.40 [0.37, 0.42] | 0.36 [0.32, 0.40] | 0.35 [0.32, 0.37] |
| cue, calibrated | 0.41 [0.39, 0.44] | 0.36 [0.33, 0.40] | 0.34 [0.32, 0.37] |
| (ceiling itself: half vs. half JSD) | 0.10 [0.09, 0.11] | 0.14 [0.12, 0.15] | 0.11 [0.10, 0.12] |

### 2d. Accuracy (top = final AV label (annotators' aggregate)) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.54 / 0.57 | 0.50 / 0.52 | 0.59 / 0.59 |
| cue | 0.49 / 0.50 | 0.51 / 0.53 | 0.55 / 0.55 |
| standard, calibrated | 0.49 / 0.50 | 0.49 / 0.53 | 0.55 / 0.55 |
| cue, calibrated | 0.47 / 0.48 | 0.47 / 0.52 | 0.55 / 0.55 |
| humans (majority vote) | 0.69 / 1.00 | 0.66 / 1.00 | 1.00 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.27 [0.24, 0.30] | -0.01 [-0.05, 0.04] |
| cue | 0.25 [0.23, 0.28] | -0.02 [-0.07, 0.02] |
| standard, calibrated | 0.27 [0.24, 0.30] | -0.01 [-0.06, 0.04] |
| cue, calibrated | 0.29 [0.27, 0.32] | 0.02 [-0.03, 0.06] |
| humans | 0.28 [0.25, 0.31] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.05 | 0.15 | 0.09 | 0.06 | 0.09 |
| V | -0.12 | 0.08 | 0.13 | 0.15 | 0.14 |
| AV | -0.12 | 0.25 | 0.19 | 0.17 | 0.18 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the final AV label (annotators' aggregate), by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Anger | A | 0.64 | 0.75 |
| Anger | V | 0.04 | 0.71 |
| Anger | AV | 0.67 | 0.93 |
| Disgust | A | 0.26 | 0.38 |
| Disgust | V | 0.02 | 0.27 |
| Disgust | AV | 0.20 | 0.83 |
| Fear | A | 0.33 | 0.49 |
| Fear | V | 0.00 | 0.38 |
| Fear | AV | 0.23 | 0.87 |
| Happy | A | 0.58 | 0.54 |
| Happy | V | 0.58 | 0.91 |
| Happy | AV | 0.70 | 0.94 |
| Neutral | A | 0.49 | 0.81 |
| Neutral | V | 0.90 | 0.71 |
| Neutral | AV | 0.59 | 0.92 |
| Sad | A | 0.48 | 0.54 |
| Sad | V | 0.27 | 0.36 |
| Sad | AV | 0.57 | 0.89 |
| Surprise | A | 0.26 | 0.48 |
| Surprise | V | 0.03 | 0.27 |
| Surprise | AV | 0.19 | 0.90 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad | Surprise |
|---|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.20 | 0.07 | 0.05 | 0.19 | 0.32 | 0.10 | 0.06 |
| A | model (cue, calibrated) | 0.19 | 0.10 | 0.10 | 0.27 | 0.20 | 0.11 | 0.03 |
| A | humans | 0.18 | 0.07 | 0.05 | 0.09 | 0.49 | 0.05 | 0.08 |
| V | model (standard) | 0.02 | 0.02 | 0.00 | 0.12 | 0.73 | 0.11 | 0.01 |
| V | model (cue, calibrated) | 0.05 | 0.09 | 0.08 | 0.21 | 0.39 | 0.17 | 0.02 |
| V | humans | 0.22 | 0.06 | 0.04 | 0.18 | 0.41 | 0.05 | 0.04 |
| AV | model (standard) | 0.22 | 0.06 | 0.03 | 0.18 | 0.37 | 0.11 | 0.03 |
| AV | model (cue, calibrated) | 0.19 | 0.09 | 0.07 | 0.24 | 0.27 | 0.13 | 0.02 |
| AV | humans | 0.18 | 0.07 | 0.06 | 0.12 | 0.41 | 0.06 | 0.09 |

## 5. Text only (transcript), standard prompt

| Measure | Model | Humans / reference |
|---|---|---|
| P(Neutral) | 0.37 [0.34, 0.40] | 0.46 [0.42, 0.50] |
| Entropy (model matched to 5 votes) | 0.55 [0.52, 0.57] | 0.50 [0.47, 0.52] |
| Log-likelihood of human votes | -2.88 [-3.04, -2.72] | base rates -2.31 [-2.40, -2.21] |
| Agreement with human majority | 0.44 | — |

### 5b. Which single condition does the AV judgement resemble most? (share of clips, smallest JSD)

| Who | closest to T (words) | closest to A (voice) | closest to V (face) |
|---|---|---|---|
| humans | 0.34 | 0.45 | 0.21 |
| model (standard) | 0.20 | 0.58 | 0.22 |

## 6. Conclusions (Qwen2.5-Omni-7B, EmotionTalk test split)

- 3 of 4 rules met; cue reliance matches humans here (27% vs 28% of clips closer to the face).
- 0.30–0.33 JSD above the noise ceiling in every mode; uncertainty highest with voice only (humans: lowest).
- Unlike MiniCPM-o, Qwen predicts human votes *better* than base rates with the voice (A −1.88 vs −2.24) and with both
  (AV −1.87 vs −2.43), but far worse with the face (V −3.04 vs −2.29): face-only blind spots (Anger 0.04 vs 0.71,
  Disgust 0.02, Fear 0.00, Surprise 0.03), while the voice carries Anger reasonably (0.64 vs 0.75).
- Content-free calibration hurts again on EmotionTalk. Only 4 speakers in the test split.
