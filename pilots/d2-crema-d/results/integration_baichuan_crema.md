# Cue combination: baichuan vs. humans (crema)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (7441 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.36 [0.34, 0.37] | -0.13 [-0.14, -0.11] | 1.24 | 1.03 | 0.95 |
| model, matched to 10 votes | 0.21 [0.20, 0.22] | -0.41 [-0.44, -0.38] | 0.91 | 1.12 | 1.08 |
| model, exact probabilities | 0.18 [0.17, 0.20] | -0.37 [-0.40, -0.34] | 1.20 | 1.43 | 1.38 |

Model − humans, share with a gain: -0.15 [-0.17, -0.13]; mean gain: -0.28 [-0.32, -0.25] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.63 [0.61, 0.65] | 0.94 [0.93, 0.96] | 1.50 [1.43, 1.57] | 1.58 [1.56, 1.59] |
| model, matched sampling (same noise as humans) | 0.13 [0.10, 0.16] | 0.91 [0.89, 0.93] | 6.97 [5.73, 8.91] | 1.04 [1.01, 1.07] |
| model, exact probabilities | 0.31 [0.30, 0.33] | 0.89 [0.88, 0.89] | 2.84 [2.70, 2.94] | 1.20 [1.19, 1.22] |

Model (matched) − humans: face/voice weight ratio 5.58 [4.27, 7.34]; total weight -0.53 [-0.56, -0.51] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 3677 (49%) | 0.62 | 0.21 | 0.16 |
| model, exact probabilities | 3048 (41%) | 0.73 | 0.19 | 0.08 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 1271 | 0.54 / 0.51 | 0.12 / 0.78 |
| Disgust | 1270 | 0.43 / 0.66 | 0.11 / 0.80 |
| Fear | 1271 | 0.51 / 0.60 | 0.11 / 0.73 |
| Happy | 1271 | 0.25 / 0.74 | 0.15 / 0.79 |
| Neutral | 1087 | 0.45 / 0.53 | 0.22 / 0.65 |
| Sad | 1271 | 0.45 / 0.62 | 0.13 / 0.76 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.127 [0.124, 0.130] |
| human rule on the model (**integration discrepancy**) | 0.137 [0.134, 0.141] |
| model's own best rule on the model | 0.130 [0.127, 0.134] |
| discrepancy − human reference (total excess) | 0.011 [0.006, 0.016] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.007 [0.007, 0.008] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.004 [-0.001, 0.008] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.035 [0.033, 0.037]; to its own best rule 0.010 [0.009, 0.010].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.36 [0.34, 0.37] |
| human rule applied to humans' A and V | 0.25 [0.24, 0.26] |
| model, actual | 0.22 [0.22, 0.23] |
| human rule applied to the model's A and V | 0.15 [0.14, 0.15] |

## Prompt: cue (600 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.31 [0.27, 0.34] | -0.17 [-0.22, -0.12] | 1.25 | 1.03 | 0.98 |
| model, matched to 10 votes | 0.20 [0.16, 0.23] | -0.51 [-0.58, -0.46] | 0.83 | 1.28 | 1.18 |
| model, exact probabilities | 0.19 [0.16, 0.23] | -0.48 [-0.52, -0.43] | 1.16 | 1.62 | 1.52 |

Model − humans, share with a gain: -0.11 [-0.15, -0.06]; mean gain: -0.34 [-0.42, -0.26] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.62 [0.57, 0.68] | 0.93 [0.89, 0.97] | 1.50 [1.34, 1.67] | 1.55 [1.50, 1.62] |
| model, matched sampling (same noise as humans) | 0.05 [-0.03, 0.14] | 0.87 [0.80, 0.92] | 16.96 [-132.65, 229.02] | 0.92 [0.83, 1.02] |
| model, exact probabilities | 0.29 [0.26, 0.32] | 0.89 [0.87, 0.90] | 3.09 [2.74, 3.43] | 1.17 [1.14, 1.21] |

Model (matched) − humans: face/voice weight ratio 25.85 [-134.11, 227.61]; total weight -0.64 [-0.74, -0.53] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 303 (50%) | 0.63 | 0.21 | 0.16 |
| model, exact probabilities | 321 (54%) | 0.61 | 0.29 | 0.10 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 104 | 0.47 / 0.62 | -0.05 / 0.75 |
| Disgust | 102 | 0.39 / 0.58 | -0.04 / 0.76 |
| Fear | 102 | 0.54 / 0.67 | 0.12 / 0.77 |
| Happy | 102 | 0.24 / 0.63 | 0.21 / 0.68 |
| Sad | 102 | 0.45 / 0.61 | 0.08 / 0.68 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.123 [0.117, 0.128] |
| human rule on the model (**integration discrepancy**) | 0.150 [0.146, 0.155] |
| model's own best rule on the model | 0.141 [0.137, 0.147] |
| discrepancy − human reference (total excess) | 0.027 [0.020, 0.035] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.009 [0.007, 0.011] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.019 [0.011, 0.026] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.026 [0.024, 0.028]; to its own best rule 0.010 [0.009, 0.011].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.31 [0.27, 0.34] |
| human rule applied to humans' A and V | 0.26 [0.22, 0.29] |
| model, actual | 0.19 [0.17, 0.21] |
| human rule applied to the model's A and V | 0.12 [0.11, 0.14] |

