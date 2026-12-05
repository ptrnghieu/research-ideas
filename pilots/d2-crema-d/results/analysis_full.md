# Full-run analysis: Qwen2.5-Omni-7B vs. CREMA-D humans (7441 clips, 91 actors)

Means over clips; 95% intervals from a cluster bootstrap over actors. Entropy in bits (max 2.585). One option order per clip (order 1). Excluded: `1064_IEO_DIS_MD` (61.8 s long (typical clips are 2-3 s); ran out of GPU memory in V and AV).

## 1. Pre-registered go / no-go rules (plan §4), standard prompt

| Rule | Model | Humans | Model − humans | Met? |
|---|---|---|---|---|
| Entropy order across modes (matched sampling) | AV > V > A | A > V > AV | — | **Yes** |
| Entropy drop A → AV | -0.23 [-0.25, -0.21] | 0.30 [0.27, 0.33] | -0.53 [-0.56, -0.49] | **Yes** |
| JSD above the human noise ceiling | A 0.16 [0.15, 0.17]; V 0.21 [0.20, 0.22]; AV 0.27 [0.26, 0.28] | 0 by definition | — | Above in **all** modes (rule wanted some but not all) |
| Cue reliance (AV closer to V than to A) | 0.52 [0.50, 0.53] | 0.64 [0.62, 0.65] | -0.12 [-0.14, -0.10] | **Yes** |

## 2. All conditions

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.81 [0.80, 0.83] | 0.52 [0.49, 0.56] | 0.64 [0.62, 0.66] |
| cue | 0.61 [0.59, 0.63] | 0.46 [0.43, 0.50] | 0.52 [0.49, 0.55] |
| standard, calibrated | 0.67 [0.65, 0.69] | 0.35 [0.31, 0.38] | 0.57 [0.54, 0.59] |
| cue, calibrated | 0.52 [0.50, 0.54] | 0.35 [0.32, 0.38] | 0.52 [0.50, 0.55] |
| humans | 0.44 [0.42, 0.46] | 0.26 [0.24, 0.28] | 0.26 [0.25, 0.28] |

### 2b. Spread (entropy, matched to the clip's number of raters)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| standard | 0.45 [0.43, 0.48] | 0.56 [0.53, 0.60] | 0.68 [0.65, 0.71] | -0.23 [-0.25, -0.21] | -0.53 [-0.56, -0.49] |
| cue | 0.84 [0.82, 0.87] | 0.64 [0.61, 0.68] | 0.83 [0.80, 0.86] | 0.01 [-0.02, 0.04] | -0.28 [-0.33, -0.24] |
| standard, calibrated | 0.74 [0.71, 0.76] | 0.70 [0.67, 0.72] | 0.75 [0.73, 0.77] | -0.01 [-0.04, 0.01] | -0.31 [-0.35, -0.28] |
| cue, calibrated | 0.96 [0.94, 0.98] | 0.76 [0.73, 0.79] | 0.79 [0.76, 0.82] | 0.17 [0.14, 0.20] | -0.13 [-0.17, -0.08] |
| humans | 1.24 [1.22, 1.26] | 1.03 [1.01, 1.06] | 0.95 [0.92, 0.97] | 0.30 [0.27, 0.33] | — |

### 2c. Fit to the human votes

Log-likelihood of the human votes (bits per vote; higher is better):

| Predictor | A | V | AV |
|---|---|---|---|
| standard | -3.54 [-3.64, -3.45] | -3.29 [-3.39, -3.19] | -3.26 [-3.35, -3.18] |
| cue | -2.72 [-2.78, -2.66] | -2.96 [-3.05, -2.86] | -2.66 [-2.73, -2.59] |
| standard, calibrated | -2.82 [-2.88, -2.76] | -2.80 [-2.89, -2.70] | -2.92 [-2.99, -2.84] |
| cue, calibrated | -2.77 [-2.83, -2.72] | -2.65 [-2.73, -2.57] | -2.81 [-2.88, -2.74] |
| base rates from other clips | -2.27 [-2.30, -2.23] | -2.53 [-2.55, -2.52] | -2.53 [-2.55, -2.52] |
| one rater predicted from the others | -1.78 [-1.80, -1.76] | -1.54 [-1.57, -1.51] | -1.44 [-1.47, -1.41] |
| uniform | -2.58 | -2.58 | -2.58 |

Distance above the human noise ceiling (model sample vs. half the raters, minus half vs. half; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.16 [0.15, 0.17] | 0.21 [0.20, 0.22] | 0.27 [0.26, 0.28] |
| cue | 0.14 [0.13, 0.15] | 0.19 [0.18, 0.20] | 0.22 [0.22, 0.23] |
| standard, calibrated | 0.15 [0.14, 0.16] | 0.20 [0.19, 0.22] | 0.25 [0.24, 0.26] |
| cue, calibrated | 0.17 [0.16, 0.17] | 0.19 [0.17, 0.20] | 0.23 [0.22, 0.24] |
| (ceiling itself: half vs. half JSD) | 0.23 [0.23, 0.23] | 0.19 [0.19, 0.20] | 0.17 [0.17, 0.18] |

### 2d. Accuracy (top = acted emotion) and agreement with the human majority

| Condition | A | V | AV |
|---|---|---|---|
| standard | 0.22 / 0.57 | 0.40 / 0.53 | 0.36 / 0.48 |
| cue | 0.31 / 0.57 | 0.42 / 0.54 | 0.42 / 0.52 |
| standard, calibrated | 0.28 / 0.57 | 0.41 / 0.52 | 0.39 / 0.50 |
| cue, calibrated | 0.33 / 0.53 | 0.43 / 0.54 | 0.42 / 0.53 |
| humans (majority vote) | 0.45 / 1.00 | 0.69 / 1.00 | 0.75 / 1.00 |

### 2e. Cue reliance (share of clips where AV is closer to V than to A)

| Condition | Share | Model − humans |
|---|---|---|
| standard | 0.52 [0.50, 0.53] | -0.12 [-0.14, -0.10] |
| cue | 0.69 [0.68, 0.71] | 0.05 [0.04, 0.07] |
| standard, calibrated | 0.46 [0.45, 0.48] | -0.17 [-0.19, -0.15] |
| cue, calibrated | 0.63 [0.61, 0.65] | -0.01 [-0.03, 0.01] |
| humans | 0.64 [0.62, 0.65] | — |

## 3. Are the same clips hard for the model and for humans? (Spearman, entropy)

Human reliability = correlation between the entropies of two random rater halves, stepped up to the full rater count (Spearman–Brown). A model can't be expected to beat it.

| Mode | Human reliability (ceiling) | standard | cue | standard, calibrated | cue, calibrated |
|---|---|---|---|---|---|
| A | 0.45 | 0.15 | 0.20 | 0.18 | 0.18 |
| V | 0.61 | 0.19 | 0.27 | 0.34 | 0.36 |
| AV | 0.59 | -0.03 | 0.13 | 0.04 | 0.14 |

## 4. Exploratory breakdowns (standard prompt)

### 4a. Probability given to the **acted** emotion, by emotion

| Acted emotion | Mode | Model | Humans |
|---|---|---|---|
| Anger | A | 0.07 | 0.52 |
| Anger | V | 0.04 | 0.56 |
| Anger | AV | 0.07 | 0.64 |
| Disgust | A | 0.03 | 0.28 |
| Disgust | V | 0.52 | 0.54 |
| Disgust | AV | 0.36 | 0.60 |
| Fear | A | 0.17 | 0.31 |
| Fear | V | 0.05 | 0.43 |
| Fear | AV | 0.11 | 0.56 |
| Happy | A | 0.15 | 0.28 |
| Happy | V | 0.77 | 0.87 |
| Happy | AV | 0.57 | 0.85 |
| Neutral | A | 0.95 | 0.75 |
| Neutral | V | 0.88 | 0.71 |
| Neutral | AV | 0.91 | 0.78 |
| Sad | A | 0.10 | 0.25 |
| Sad | V | 0.08 | 0.32 |
| Sad | AV | 0.06 | 0.33 |

### 4b. By intensity level (sentence IEO only; other sentences are 'unspecified')

| Level | Clips | Mode | Model entropy (matched) | Human entropy | Model P(Neutral) | Human P(Neutral) |
|---|---|---|---|---|---|---|
| LO | 455 | A | 0.31 | 1.22 | 0.90 | 0.55 |
| LO | 455 | V | 0.50 | 1.08 | 0.59 | 0.33 |
| LO | 455 | AV | 0.73 | 1.10 | 0.64 | 0.30 |
| MD | 454 | A | 0.41 | 1.25 | 0.86 | 0.40 |
| MD | 454 | V | 0.54 | 1.06 | 0.47 | 0.24 |
| MD | 454 | AV | 0.80 | 1.03 | 0.56 | 0.22 |
| HI | 455 | A | 0.71 | 1.22 | 0.67 | 0.23 |
| HI | 455 | V | 0.66 | 0.89 | 0.31 | 0.13 |
| HI | 455 | AV | 1.00 | 0.77 | 0.37 | 0.11 |
| XX | 91 | A | 0.08 | 0.60 | 0.98 | 0.86 |
| XX | 91 | V | 0.20 | 0.74 | 0.93 | 0.81 |
| XX | 91 | AV | 0.35 | 0.49 | 0.91 | 0.88 |

### 4c. Average probability per emotion (all clips)

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad |
|---|---|---|---|---|---|---|---|
| A | model (standard) | 0.02 | 0.02 | 0.05 | 0.07 | 0.81 | 0.04 |
| A | model (cue, calibrated) | 0.04 | 0.05 | 0.10 | 0.19 | 0.52 | 0.10 |
| A | humans | 0.14 | 0.13 | 0.12 | 0.07 | 0.44 | 0.10 |
| V | model (standard) | 0.03 | 0.23 | 0.01 | 0.16 | 0.52 | 0.04 |
| V | model (cue, calibrated) | 0.05 | 0.28 | 0.05 | 0.20 | 0.35 | 0.07 |
| V | humans | 0.14 | 0.17 | 0.13 | 0.17 | 0.26 | 0.13 |
| AV | model (standard) | 0.03 | 0.13 | 0.03 | 0.14 | 0.64 | 0.03 |
| AV | model (cue, calibrated) | 0.03 | 0.19 | 0.04 | 0.17 | 0.52 | 0.05 |
| AV | humans | 0.14 | 0.17 | 0.17 | 0.15 | 0.26 | 0.11 |

## 5. Conclusions

1. **The smoke-run findings hold on all 7,441 clips**, with intervals ~5× narrower. Three of the four
   pre-registered rules are met; the fourth fails only because the model is far from humans in
   *every* mode, not just some.
2. **Fixes help the averages, not the clip-level match.** The cue prompt plus calibration brings
   Neutral down (A 0.81 → 0.52; humans 0.44), restores the human-like cue reliance (63% vs. 64%),
   and moves the A → AV entropy drop closer (model − human −0.13). But in every condition:
   - the model stays 0.14–0.27 JSD above the human noise ceiling;
   - it predicts the human votes **worse than simple base rates** in every mode;
   - its clip-level uncertainty barely tracks humans' (entropy correlation 0.13–0.36 vs. human
     reliability 0.45–0.61; ~0 in AV with the standard prompt).
   → **The model is uncertain on different clips, for different reasons, than humans.** That is the D2 claim.
3. **Emotion blind spots.** The model gives the acted emotion almost no probability for Anger
   (0.04–0.07 vs. humans 0.52–0.64), Fear and Sad, in every mode. Happy and Disgust are recognised
   from the face (0.77 / 0.52 in V) but much less from the voice (0.15 / 0.03).
4. **Intensity goes the wrong way.** Humans become *less* divided as intensity rises (AV entropy
   1.10 → 1.03 → 0.77 for low → medium → high); the model becomes *more* divided (0.73 → 0.80 → 1.00).
5. **Note on the halves:** part 1 / part 2 split clips by alternating names, which alternated emotions.
   Each half alone is unbalanced by emotion; the combined data are complete. Fixed in the builder for future runs.
