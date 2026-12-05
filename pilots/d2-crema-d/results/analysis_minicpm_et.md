# Full-run analysis: MiniCPM-o 4.5 vs. EmotionTalk (test split) humans (1929 clips, 84 dialogues)

Means over clips; 95% intervals from a cluster bootstrap over dialogues. Entropy in bits (max 2.807). One option order per clip (order 1).  Humans: 5 annotators per clip and condition. **Caveat:** the test split has only 4 speakers; intervals cover clips and dialogues, not generalisation to new speakers.

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | A > AV > V | V > AV > A | — | **Yes** |
| Entropy drop A → AV | 0.18 [0.13, 0.23] | -0.03 [-0.06, 0.00] | 0.21 [0.16, 0.25] | **Yes** |
| JSD above the human noise ceiling | A 0.36 [0.33, 0.40]; V 0.30 [0.25, 0.34]; AV 0.27 [0.24, 0.29] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.62 [0.59, 0.66] | 0.28 [0.25, 0.31] | 0.35 [0.30, 0.39] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.71 [0.69, 0.73] | 0.62 [0.58, 0.66] | 0.38 [0.34, 0.42] |
| cue | 0.62 [0.60, 0.64] | 0.57 [0.53, 0.61] | 0.38 [0.34, 0.42] |
| standard, calibrated | 0.10 [0.09, 0.11] | 0.11 [0.09, 0.13] | 0.08 [0.07, 0.10] |
| cue, calibrated | 0.07 [0.07, 0.08] | 0.03 [0.03, 0.04] | 0.05 [0.04, 0.06] |
| humans | 0.49 [0.43, 0.54] | 0.41 [0.36, 0.46] | 0.41 [0.36, 0.46] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.70 [0.67, 0.74] | 0.39 [0.35, 0.43] | 0.52 [0.48, 0.56] | 0.18 [0.13, 0.23] | 0.21 [0.16, 0.25] |
| cue | 0.84 [0.80, 0.87] | 0.46 [0.42, 0.50] | 0.49 [0.45, 0.53] | 0.35 [0.30, 0.39] | 0.37 [0.33, 0.42] |
| standard, calibrated | 1.40 [1.38, 1.43] | 1.11 [1.06, 1.15] | 0.84 [0.79, 0.88] | 0.57 [0.53, 0.61] | 0.60 [0.55, 0.64] |
| cue, calibrated | 1.36 [1.33, 1.39] | 1.00 [0.95, 1.04] | 0.76 [0.71, 0.81] | 0.60 [0.56, 0.64] | 0.63 [0.59, 0.67] |
| humans | 0.29 [0.26, 0.32] | 0.39 [0.36, 0.43] | 0.32 [0.28, 0.35] | -0.03 [-0.06, 0.00] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -2.36 [-2.65, -2.08] | -3.06 [-3.42, -2.71] | -1.97 [-2.19, -1.75] |
| cue | -2.30 [-2.56, -2.04] | -2.93 [-3.30, -2.57] | -2.01 [-2.24, -1.79] |
| standard, calibrated | -2.76 [-2.85, -2.66] | -3.29 [-3.58, -3.01] | -2.96 [-3.19, -2.73] |
| cue, calibrated | -2.99 [-3.10, -2.88] | -4.07 [-4.36, -3.77] | -3.33 [-3.57, -3.09] |
| base rates from other clips | -2.24 [-2.35, -2.13] | -2.29 [-2.38, -2.20] | -2.43 [-2.52, -2.33] |
| one rater predicted from the others | -1.10 [-1.14, -1.07] | -1.24 [-1.29, -1.19] | -1.14 [-1.19, -1.10] |
| uniform | -2.81 | -2.81 | -2.81 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.36 [0.33, 0.40] | 0.30 [0.25, 0.34] | 0.27 [0.24, 0.29] |
| cue | 0.38 [0.34, 0.41] | 0.30 [0.25, 0.34] | 0.26 [0.24, 0.29] |
| standard, calibrated | 0.60 [0.58, 0.62] | 0.53 [0.50, 0.56] | 0.44 [0.41, 0.46] |
| cue, calibrated | 0.63 [0.61, 0.65] | 0.58 [0.55, 0.61] | 0.46 [0.43, 0.49] |
| (ceiling itself: half vs. half JSD) | 0.10 [0.09, 0.11] | 0.14 [0.13, 0.15] | 0.11 [0.10, 0.12] |

### 2d. Accuracy (top = final AV label (annotators' aggregate)) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.47 / 0.54 | 0.52 / 0.55 | 0.61 / 0.61 |
| cue | 0.49 / 0.56 | 0.52 / 0.57 | 0.62 / 0.62 |
| standard, calibrated | 0.31 / 0.29 | 0.35 / 0.39 | 0.45 / 0.45 |
| cue, calibrated | 0.27 / 0.24 | 0.22 / 0.25 | 0.42 / 0.42 |
| humans (majority vote) | 0.69 / 1.00 | 0.66 / 1.00 | 1.00 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.62 [0.59, 0.66] | 0.35 [0.30, 0.39] |
| cue | 0.67 [0.64, 0.71] | 0.40 [0.35, 0.44] |
| standard, calibrated | 0.49 [0.46, 0.52] | 0.21 [0.17, 0.25] |
| cue, calibrated | 0.52 [0.48, 0.55] | 0.24 [0.19, 0.28] |
| humans | 0.28 [0.25, 0.31] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.04 | 0.09 | 0.14 | 0.04 | 0.01 |
| V | -0.11 | 0.22 | 0.19 | -0.04 | -0.02 |
| AV | -0.13 | 0.31 | 0.31 | 0.10 | 0.09 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the final AV label (annotators' aggregate), by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Anger | A | 0.10 | 0.75 |
| Anger | V | 0.08 | 0.71 |
| Anger | AV | 0.65 | 0.93 |
| Disgust | A | 0.02 | 0.38 |
| Disgust | V | 0.01 | 0.27 |
| Disgust | AV | 0.17 | 0.83 |
| Fear | A | 0.07 | 0.49 |
| Fear | V | 0.01 | 0.38 |
| Fear | AV | 0.24 | 0.87 |
| Happy | A | 0.29 | 0.54 |
| Happy | V | 0.63 | 0.91 |
| Happy | AV | 0.69 | 0.94 |
| Neutral | A | 0.81 | 0.81 |
| Neutral | V | 0.86 | 0.71 |
| Neutral | AV | 0.67 | 0.92 |
| Sad | A | 0.17 | 0.54 |
| Sad | V | 0.38 | 0.36 |
| Sad | AV | 0.66 | 0.89 |
| Surprise | A | 0.17 | 0.48 |
| Surprise | V | 0.18 | 0.27 |
| Surprise | AV | 0.30 | 0.90 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad | Surprise |
|---|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.03 | 0.01 | 0.01 | 0.15 | 0.71 | 0.03 | 0.06 |
| A | model (cue, calibrated) | 0.06 | 0.08 | 0.10 | 0.32 | 0.07 | 0.11 | 0.25 |
| A | humans | 0.18 | 0.07 | 0.05 | 0.09 | 0.49 | 0.05 | 0.08 |
| V | model (standard) | 0.04 | 0.00 | 0.00 | 0.11 | 0.62 | 0.18 | 0.05 |
| V | model (cue, calibrated) | 0.04 | 0.09 | 0.06 | 0.26 | 0.03 | 0.30 | 0.22 |
| V | humans | 0.22 | 0.06 | 0.04 | 0.18 | 0.41 | 0.05 | 0.04 |
| AV | model (standard) | 0.20 | 0.04 | 0.03 | 0.13 | 0.38 | 0.16 | 0.05 |
| AV | model (cue, calibrated) | 0.17 | 0.17 | 0.09 | 0.23 | 0.05 | 0.16 | 0.14 |
| AV | humans | 0.18 | 0.07 | 0.06 | 0.12 | 0.41 | 0.06 | 0.09 |

## 5. Text only (transcript), standard prompt

| Measure | Model | Humans / reference |
|---|---|---|
| P(Neutral) | 0.46 [0.42, 0.49] | 0.46 [0.42, 0.50] |
| Entropy (model matched to 5 votes) | 0.36 [0.34, 0.39] | 0.50 [0.47, 0.52] |
| Log-likelihood of human votes | -3.57 [-3.77, -3.37] | base rates -2.31 [-2.40, -2.21] |
| Agreement with human majority | 0.45 | — |

### 5b. Which single condition does the AV judgement resemble most? (share of clips, smallest JSD)

| Who | closest to T (words) | closest to A (voice) | closest to V (face) |
|---|---|---|---|
| humans | 0.34 | 0.45 | 0.21 |
| model (standard) | 0.38 | 0.18 | 0.44 |

## 6. Conclusions (MiniCPM-o 4.5, EmotionTalk test split; exploratory where noted)

**Replicates the core D2 mismatch (second model and second dataset):**
- 3 of 4 pre-registered rules met; the model stays 0.27–0.36 JSD above the human noise ceiling in every mode
  (the ceiling itself is 0.10–0.14, because EmotionTalk annotators agree a lot).
- Uncertainty across conditions runs the wrong way: humans are *least* unsure with the voice (A: 0.29 bits),
  the model *most* (0.70).
- With voice only or face only, the model predicts human votes worse than base rates (A −2.36 vs −2.24;
  V −3.06 vs −2.29); with voice + face it does better (−1.97 vs −2.43). Text only: same Neutral rate as humans
  (0.46) but over-confident, far below base rates (−3.57 vs −2.31).
- Emotion blind spots again: with voice only or face only it gives the labelled emotion almost no probability
  for Anger (0.10 / 0.08 vs humans 0.75 / 0.71), Disgust, Fear and Surprise; it recovers Anger only with both (0.65).

**Does not replicate / can't be tested here:**
- Clip-level uncertainty: human reliability ≈ 0 with 5 mostly-agreeing annotators (2-vs-2 split), so this comparison is uninformative on EmotionTalk.
- Contextual calibration with content-free inputs **hurts** here (MiniCPM-o answers ~90–97% Neutral to silence/grey video), so it is not a general fix.

**Caveats:** only 4 speakers in the test split (intervals resample dialogues, not speakers); model and dataset
both differ from the Qwen/CREMA-D run, so differences can't yet be attributed to either.
