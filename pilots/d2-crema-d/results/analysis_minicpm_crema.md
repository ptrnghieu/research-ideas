# Full-run analysis: MiniCPM-o 4.5 vs. CREMA-D humans (7441 clips, 91 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 2.585). One option order per clip (order 1). Excluded: `1064_IEO_DIS_MD` (61.8 s long (typical clips are 2-3 s); ran out of GPU memory in V and AV).

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | V > AV > A | A > V > AV | — | **Yes** |
| Entropy drop A → AV | -0.29 [-0.32, -0.26] | 0.30 [0.27, 0.33] | -0.58 [-0.63, -0.54] | **Yes** |
| JSD above the human noise ceiling | A 0.19 [0.17, 0.20]; V 0.28 [0.27, 0.30]; AV 0.29 [0.28, 0.30] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.57 [0.55, 0.59] | 0.64 [0.62, 0.65] | -0.07 [-0.09, -0.04] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.94 [0.94, 0.95] | 0.73 [0.71, 0.76] | 0.69 [0.67, 0.72] |
| cue | 0.90 [0.89, 0.91] | 0.73 [0.71, 0.76] | 0.65 [0.62, 0.68] |
| standard, calibrated | 0.58 [0.56, 0.59] | 0.11 [0.10, 0.13] | 0.32 [0.29, 0.34] |
| cue, calibrated | 0.52 [0.50, 0.55] | 0.07 [0.06, 0.08] | 0.37 [0.34, 0.40] |
| humans | 0.44 [0.42, 0.46] | 0.26 [0.24, 0.28] | 0.26 [0.25, 0.28] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.19 [0.17, 0.21] | 0.57 [0.52, 0.61] | 0.48 [0.44, 0.51] | -0.29 [-0.32, -0.26] | -0.58 [-0.63, -0.54] |
| cue | 0.28 [0.25, 0.31] | 0.61 [0.57, 0.65] | 0.39 [0.36, 0.43] | -0.11 [-0.14, -0.08] | -0.41 [-0.45, -0.38] |
| standard, calibrated | 1.21 [1.18, 1.24] | 1.29 [1.26, 1.32] | 1.03 [1.00, 1.06] | 0.18 [0.15, 0.22] | -0.11 [-0.15, -0.08] |
| cue, calibrated | 1.19 [1.17, 1.22] | 1.25 [1.22, 1.28] | 0.75 [0.71, 0.78] | 0.45 [0.41, 0.48] | 0.15 [0.11, 0.19] |
| humans | 1.24 [1.22, 1.26] | 1.03 [1.01, 1.06] | 0.95 [0.92, 0.97] | 0.30 [0.27, 0.33] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -4.37 [-4.48, -4.26] | -3.79 [-3.90, -3.67] | -3.90 [-4.04, -3.78] |
| cue | -4.14 [-4.24, -4.04] | -3.67 [-3.77, -3.55] | -4.00 [-4.13, -3.86] |
| standard, calibrated | -2.38 [-2.42, -2.33] | -2.53 [-2.61, -2.46] | -2.27 [-2.32, -2.22] |
| cue, calibrated | -2.39 [-2.43, -2.34] | -2.74 [-2.82, -2.66] | -2.66 [-2.73, -2.59] |
| base rates from other clips | -2.27 [-2.30, -2.23] | -2.53 [-2.55, -2.52] | -2.53 [-2.55, -2.52] |
| one rater predicted from the others | -1.78 [-1.80, -1.76] | -1.54 [-1.57, -1.51] | -1.44 [-1.47, -1.41] |
| uniform | -2.58 | -2.58 | -2.58 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.19 [0.17, 0.20] | 0.28 [0.27, 0.30] | 0.29 [0.28, 0.30] |
| cue | 0.17 [0.16, 0.19] | 0.29 [0.27, 0.30] | 0.27 [0.25, 0.28] |
| standard, calibrated | 0.16 [0.15, 0.17] | 0.25 [0.24, 0.26] | 0.21 [0.20, 0.22] |
| cue, calibrated | 0.17 [0.16, 0.17] | 0.28 [0.27, 0.29] | 0.21 [0.20, 0.22] |
| (ceiling itself: half vs. half JSD) | 0.23 [0.23, 0.23] | 0.19 [0.19, 0.20] | 0.17 [0.17, 0.18] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.16 / 0.56 | 0.27 / 0.43 | 0.33 / 0.46 |
| cue | 0.18 / 0.57 | 0.26 / 0.41 | 0.37 / 0.49 |
| standard, calibrated | 0.24 / 0.59 | 0.41 / 0.46 | 0.45 / 0.55 |
| cue, calibrated | 0.28 / 0.58 | 0.39 / 0.40 | 0.45 / 0.55 |
| humans (majority vote) | 0.45 / 1.00 | 0.69 / 1.00 | 0.75 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.57 [0.55, 0.59] | -0.07 [-0.09, -0.04] |
| cue | 0.53 [0.51, 0.55] | -0.11 [-0.13, -0.08] |
| standard, calibrated | 0.55 [0.52, 0.57] | -0.09 [-0.12, -0.06] |
| cue, calibrated | 0.53 [0.50, 0.56] | -0.10 [-0.13, -0.08] |
| humans | 0.64 [0.62, 0.65] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.45 | 0.13 | 0.12 | 0.21 | 0.23 |
| V | 0.61 | -0.09 | -0.05 | 0.31 | 0.26 |
| AV | 0.59 | -0.10 | -0.03 | 0.28 | 0.29 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the acted emotion, by emotion

| Label | Mode | Model | Humans |
|---|---|---|---|
| Anger | A | 0.04 | 0.52 |
| Anger | V | 0.03 | 0.56 |
| Anger | AV | 0.17 | 0.64 |
| Disgust | A | 0.00 | 0.28 |
| Disgust | V | 0.12 | 0.54 |
| Disgust | AV | 0.15 | 0.60 |
| Fear | A | 0.03 | 0.31 |
| Fear | V | 0.06 | 0.43 |
| Fear | AV | 0.12 | 0.56 |
| Happy | A | 0.05 | 0.28 |
| Happy | V | 0.51 | 0.87 |
| Happy | AV | 0.52 | 0.85 |
| Neutral | A | 0.99 | 0.75 |
| Neutral | V | 0.97 | 0.71 |
| Neutral | AV | 0.99 | 0.78 |
| Sad | A | 0.00 | 0.25 |
| Sad | V | 0.07 | 0.32 |
| Sad | AV | 0.04 | 0.33 |

### 4b. By intensity level (sentence IEO only; other sentences are 'unspecified')

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| LO | 455 | A | 0.06 | 1.22 | 0.98 | 0.55 |
| LO | 455 | V | 0.51 | 1.08 | 0.77 | 0.33 |
| LO | 455 | AV | 0.31 | 1.10 | 0.81 | 0.30 |
| MD | 454 | A | 0.13 | 1.25 | 0.96 | 0.40 |
| MD | 454 | V | 0.57 | 1.06 | 0.69 | 0.24 |
| MD | 454 | AV | 0.44 | 1.03 | 0.66 | 0.22 |
| HI | 455 | A | 0.54 | 1.22 | 0.80 | 0.23 |
| HI | 455 | V | 0.74 | 0.89 | 0.59 | 0.13 |
| HI | 455 | AV | 0.61 | 0.77 | 0.39 | 0.11 |
| XX | 91 | A | 0.01 | 0.60 | 1.00 | 0.86 |
| XX | 91 | V | 0.09 | 0.74 | 0.98 | 0.81 |
| XX | 91 | AV | 0.01 | 0.49 | 1.00 | 0.88 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad |
|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.01 | 0.00 | 0.01 | 0.03 | 0.94 | 0.00 |
| A | model (cue, calibrated) | 0.09 | 0.04 | 0.08 | 0.20 | 0.52 | 0.07 |
| A | humans | 0.14 | 0.13 | 0.12 | 0.07 | 0.44 | 0.10 |
| V | model (standard) | 0.03 | 0.03 | 0.02 | 0.12 | 0.73 | 0.07 |
| V | model (cue, calibrated) | 0.11 | 0.24 | 0.04 | 0.32 | 0.07 | 0.22 |
| V | humans | 0.14 | 0.17 | 0.13 | 0.17 | 0.26 | 0.13 |
| AV | model (standard) | 0.07 | 0.04 | 0.04 | 0.11 | 0.69 | 0.05 |
| AV | model (cue, calibrated) | 0.10 | 0.21 | 0.06 | 0.19 | 0.37 | 0.08 |
| AV | humans | 0.14 | 0.17 | 0.17 | 0.15 | 0.26 | 0.11 |

## 5. Conclusions (MiniCPM-o 4.5, CREMA-D, 7,441 clips)

- **Replicates Qwen on CREMA-D, more strongly.** 3 of 4 pre-registered rules met; uncertainty runs the wrong way
  (adding the face *raises* it: drop −0.29 vs humans +0.30); 0.19–0.29 JSD above the noise ceiling.
- Even more "Neutral" than Qwen: 94% with voice only (humans 44%). With the standard prompt it predicts human votes
  far worse than base rates in every mode (A −4.37 vs −2.27).
- Blind spots: the acted emotion gets ≤0.17 for Anger, Disgust, Fear and Sad in every mode (humans 0.25–0.64).
- Unlike on EmotionTalk, calibration with content-free inputs helps here (brings fit close to base rates), but
  stays far from humans. Clip-level uncertainty tracks humans only weakly (≤0.31 vs reliability 0.45–0.61).
