# Cue combination: minicpm26 vs. humans (crema)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (7441 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.36 [0.34, 0.37] | -0.13 [-0.14, -0.11] | 1.24 | 1.03 | 0.95 |
| model, matched to 10 votes | 0.02 [0.02, 0.03] | -0.07 [-0.09, -0.06] | 0.21 | 0.09 | 0.10 |
| model, exact probabilities | 0.26 [0.23, 0.28] | -0.07 [-0.08, -0.06] | 0.31 | 0.12 | 0.14 |

Model − humans, share with a gain: -0.34 [-0.35, -0.32]; mean gain: 0.05 [0.03, 0.07] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.63 [0.61, 0.65] | 0.94 [0.93, 0.96] | 1.50 [1.43, 1.57] | 1.58 [1.56, 1.59] |
| model, matched sampling (same noise as humans) | 0.50 [0.39, 0.58] | 1.60 [1.52, 1.68] | 3.22 [2.79, 4.14] | 2.09 [1.97, 2.23] |
| model, exact probabilities | 0.17 [0.15, 0.20] | 0.86 [0.84, 0.89] | 4.96 [4.24, 5.99] | 1.03 [1.01, 1.06] |

Model (matched) − humans: face/voice weight ratio 1.80 [1.27, 2.62]; total weight 0.52 [0.38, 0.65] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 3677 (49%) | 0.62 | 0.21 | 0.16 |
| model, exact probabilities | 349 (5%) | 0.93 | 0.05 | 0.02 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 1271 | 0.54 / 0.51 | 0.63 / 1.36 |
| Disgust | 1270 | 0.43 / 0.66 | 0.08 / 1.11 |
| Fear | 1271 | 0.51 / 0.60 | 0.57 / 1.44 |
| Happy | 1271 | 0.25 / 0.74 | 0.35 / 1.25 |
| Neutral | 1087 | 0.45 / 0.53 | 1.28 / 3.57 |
| Sad | 1271 | 0.45 / 0.62 | 0.63 / 2.61 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.127 [0.124, 0.130] |
| human rule on the model (**integration discrepancy**) | 0.055 [0.053, 0.057] |
| model's own best rule on the model | 0.018 [0.017, 0.020] |
| discrepancy − human reference (total excess) | -0.072 [-0.076, -0.068] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.036 [0.035, 0.037] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.108 [-0.112, -0.105] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.013 [0.011, 0.015]; to its own best rule 0.003 [0.003, 0.003].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.36 [0.34, 0.37] |
| human rule applied to humans' A and V | 0.26 [0.25, 0.28] |
| model, actual | 0.02 [0.02, 0.02] |
| human rule applied to the model's A and V | 0.01 [0.01, 0.01] |

## Prompt: cue (600 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.31 [0.27, 0.34] | -0.17 [-0.22, -0.12] | 1.25 | 1.03 | 0.98 |
| model, matched to 10 votes | 0.05 [0.03, 0.07] | -0.12 [-0.15, -0.10] | 0.40 | 0.14 | 0.19 |
| model, exact probabilities | 0.08 [0.06, 0.10] | -0.12 [-0.13, -0.10] | 0.56 | 0.20 | 0.27 |

Model − humans, share with a gain: -0.26 [-0.29, -0.22]; mean gain: 0.05 [-0.00, 0.11] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.62 [0.58, 0.67] | 0.93 [0.89, 0.98] | 1.50 [1.37, 1.68] | 1.55 [1.51, 1.61] |
| model, matched sampling (same noise as humans) | 0.42 [0.21, 0.60] | 1.30 [1.15, 1.43] | 3.06 [2.07, 6.21] | 1.72 [1.46, 1.97] |
| model, exact probabilities | 0.20 [0.12, 0.27] | 0.74 [0.71, 0.77] | 3.65 [2.66, 5.95] | 0.94 [0.86, 1.02] |

Model (matched) − humans: face/voice weight ratio 2.20 [0.57, 4.73]; total weight 0.17 [-0.10, 0.43] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 303 (50%) | 0.63 | 0.21 | 0.16 |
| model, exact probabilities | 36 (6%) | 0.94 | 0.06 | 0.00 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 104 | 0.47 / 0.62 | 0.53 / 1.22 |
| Disgust | 102 | 0.39 / 0.58 | 0.29 / 0.88 |
| Fear | 102 | 0.54 / 0.67 | 0.52 / 1.21 |
| Happy | 102 | 0.24 / 0.63 | 0.12 / 1.12 |
| Sad | 102 | 0.45 / 0.61 | 0.35 / 1.91 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.123 [0.117, 0.128] |
| human rule on the model (**integration discrepancy**) | 0.066 [0.062, 0.070] |
| model's own best rule on the model | 0.031 [0.028, 0.033] |
| discrepancy − human reference (total excess) | -0.057 [-0.064, -0.050] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.035 [0.033, 0.038] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.092 [-0.097, -0.086] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.015 [0.013, 0.018]; to its own best rule 0.003 [0.002, 0.004].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.31 [0.27, 0.34] |
| human rule applied to humans' A and V | 0.24 [0.21, 0.27] |
| model, actual | 0.05 [0.04, 0.07] |
| human rule applied to the model's A and V | 0.03 [0.02, 0.04] |

