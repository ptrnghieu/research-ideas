# Cue combination: Baichuan-Omni-1.5 vs. humans (et)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over dialogues.

## Prompt: standard (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.20, -0.15] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.23 [0.21, 0.24] | -0.28 [-0.30, -0.25] | 1.10 | 1.10 | 1.06 |
| model, exact probabilities | 0.25 [0.23, 0.27] | -0.25 [-0.28, -0.23] | 1.73 | 1.73 | 1.69 |

Model − humans, share with a gain: 0.14 [0.12, 0.17]; mean gain: -0.11 [-0.15, -0.06] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.87, 0.96] | 0.85 [0.78, 0.91] | 0.93 [0.85, 1.01] | 1.77 [1.69, 1.85] |
| model, matched sampling (same noise as humans) | 0.52 [0.48, 0.56] | 0.78 [0.73, 0.81] | 1.49 [1.36, 1.66] | 1.30 [1.24, 1.35] |
| model, exact probabilities | 0.39 [0.37, 0.41] | 0.80 [0.78, 0.81] | 2.06 [1.95, 2.18] | 1.18 [1.16, 1.20] |

Model (matched) − humans: face/voice weight ratio 0.56 [0.40, 0.73]; total weight -0.47 [-0.57, -0.40] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 1014 (53%) | 0.64 | 0.26 | 0.10 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 0.44 / 0.65 |
| Disgust | 134 | 0.15 / 0.14 | 0.59 / 0.67 |
| Fear | 125 | 0.35 / 0.22 | 0.53 / 0.58 |
| Happy | 246 | 0.32 / 0.36 | 0.41 / 0.72 |
| Neutral | 801 | 0.44 / 0.36 | 0.36 / 0.49 |
| Sad | 123 | 0.18 / 0.46 | 0.40 / 0.79 |
| Surprise | 161 | 0.39 / 0.28 | 0.37 / 0.70 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.221, 0.254] |
| human rule on the model (**integration discrepancy**) | 0.270 [0.259, 0.279] |
| model's own best rule on the model | 0.261 [0.251, 0.270] |
| discrepancy − human reference (total excess) | 0.030 [0.016, 0.047] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.009 [0.006, 0.011] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.021 [0.008, 0.037] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.081 [0.075, 0.086]; to its own best rule 0.027 [0.024, 0.030].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.02, 0.04] |
| model, actual | 0.22 [0.21, 0.23] |
| human rule applied to the model's A and V | 0.17 [0.16, 0.18] |

## Prompt: cue (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.19, -0.15] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.22 [0.20, 0.23] | -0.32 [-0.35, -0.28] | 1.20 | 1.17 | 1.18 |
| model, exact probabilities | 0.21 [0.19, 0.23] | -0.26 [-0.28, -0.24] | 1.90 | 1.84 | 1.85 |

Model − humans, share with a gain: 0.13 [0.11, 0.15]; mean gain: -0.15 [-0.18, -0.11] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.86, 0.97] | 0.85 [0.78, 0.92] | 0.93 [0.85, 1.03] | 1.77 [1.67, 1.85] |
| model, matched sampling (same noise as humans) | 0.42 [0.38, 0.45] | 0.71 [0.65, 0.75] | 1.68 [1.50, 1.87] | 1.13 [1.06, 1.19] |
| model, exact probabilities | 0.38 [0.36, 0.40] | 0.78 [0.76, 0.79] | 2.04 [1.93, 2.18] | 1.16 [1.14, 1.18] |

Model (matched) − humans: face/voice weight ratio 0.76 [0.56, 0.95]; total weight -0.64 [-0.73, -0.54] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 1006 (52%) | 0.55 | 0.28 | 0.17 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 0.39 / 0.47 |
| Disgust | 134 | 0.15 / 0.14 | 0.35 / 0.53 |
| Fear | 125 | 0.35 / 0.22 | 0.46 / 0.52 |
| Happy | 246 | 0.32 / 0.36 | 0.24 / 0.62 |
| Neutral | 801 | 0.44 / 0.36 | 0.29 / 0.50 |
| Sad | 123 | 0.18 / 0.46 | 0.31 / 0.72 |
| Surprise | 161 | 0.39 / 0.28 | 0.16 / 0.67 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.223, 0.256] |
| human rule on the model (**integration discrepancy**) | 0.294 [0.284, 0.302] |
| model's own best rule on the model | 0.280 [0.272, 0.289] |
| discrepancy − human reference (total excess) | 0.054 [0.040, 0.071] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.014 [0.011, 0.016] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.041 [0.027, 0.057] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.091 [0.088, 0.095]; to its own best rule 0.026 [0.023, 0.028].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.03, 0.04] |
| model, actual | 0.23 [0.22, 0.24] |
| human rule applied to the model's A and V | 0.21 [0.19, 0.22] |

