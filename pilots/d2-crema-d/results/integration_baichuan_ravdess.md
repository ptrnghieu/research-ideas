# Cue combination: baichuan vs. humans (ravdess)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.03, 0.04] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.18 [0.16, 0.19] | -0.57 [-0.60, -0.53] | 0.79 | 1.20 | 1.17 |
| model, exact probabilities | 0.13 [0.11, 0.15] | -0.56 [-0.61, -0.51] | 1.13 | 1.56 | 1.54 |

Model − humans, share with a gain: -0.22 [-0.25, -0.19]; mean gain: -0.57 [-0.61, -0.53] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.67, 0.78] | 1.08 [1.03, 1.15] | 1.49 [1.34, 1.72] | 1.81 [1.77, 1.86] |
| model, matched sampling (same noise as humans) | 0.09 [0.04, 0.14] | 1.12 [1.09, 1.16] | 12.30 [7.79, 27.38] | 1.22 [1.16, 1.27] |
| model, exact probabilities | 0.11 [0.08, 0.13] | 0.89 [0.88, 0.91] | 8.20 [6.66, 11.67] | 1.00 [0.96, 1.03] |

Model (matched) − humans: face/voice weight ratio 12.33 [6.36, 25.76]; total weight -0.60 [-0.66, -0.54] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 954 (66%) | 0.85 | 0.08 | 0.07 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | 0.09 / 0.82 |
| Happy | 192 | 0.33 / 0.75 | 0.09 / 1.07 |
| Sad | 192 | 0.56 / 0.86 | -0.01 / 0.96 |
| Anger | 192 | 0.36 / 0.87 | 0.11 / 0.96 |
| Fear | 192 | 0.58 / 0.64 | 0.10 / 0.87 |
| Surprise | 192 | 0.52 / 0.66 | 0.16 / 0.90 |
| Disgust | 192 | 0.42 / 0.75 | 0.04 / 1.01 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.094, 0.107] |
| human rule on the model (**integration discrepancy**) | 0.195 [0.186, 0.205] |
| model's own best rule on the model | 0.169 [0.164, 0.174] |
| discrepancy − human reference (total excess) | 0.095 [0.082, 0.108] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.026 [0.019, 0.034] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.069 [0.060, 0.078] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.096 [0.088, 0.104]; to its own best rule 0.017 [0.015, 0.018].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.33 [0.31, 0.35] |
| model, actual | 0.17 [0.16, 0.18] |
| human rule applied to the model's A and V | 0.13 [0.12, 0.15] |

## Prompt: cue (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.04, 0.04] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.15 [0.13, 0.17] | -0.67 [-0.73, -0.62] | 0.80 | 1.27 | 1.30 |
| model, exact probabilities | 0.08 [0.06, 0.10] | -0.69 [-0.74, -0.64] | 1.15 | 1.63 | 1.69 |

Model − humans, share with a gain: -0.24 [-0.28, -0.21]; mean gain: -0.67 [-0.73, -0.62] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.66, 0.78] | 1.08 [1.03, 1.16] | 1.49 [1.33, 1.74] | 1.81 [1.77, 1.86] |
| model, matched sampling (same noise as humans) | 0.14 [0.08, 0.21] | 1.08 [1.05, 1.11] | 7.46 [5.09, 13.80] | 1.22 [1.16, 1.28] |
| model, exact probabilities | 0.13 [0.10, 0.16] | 0.85 [0.84, 0.86] | 6.32 [5.38, 8.16] | 0.98 [0.95, 1.01] |

Model (matched) − humans: face/voice weight ratio 6.56 [3.60, 12.30]; total weight -0.59 [-0.66, -0.52] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 1011 (70%) | 0.84 | 0.06 | 0.10 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | 0.09 / 0.75 |
| Happy | 192 | 0.33 / 0.75 | 0.21 / 0.99 |
| Sad | 192 | 0.56 / 0.86 | 0.09 / 0.86 |
| Anger | 192 | 0.36 / 0.87 | 0.03 / 0.95 |
| Fear | 192 | 0.58 / 0.64 | 0.25 / 0.89 |
| Surprise | 192 | 0.52 / 0.66 | 0.12 / 0.75 |
| Disgust | 192 | 0.42 / 0.75 | 0.22 / 1.01 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.094, 0.107] |
| human rule on the model (**integration discrepancy**) | 0.211 [0.203, 0.219] |
| model's own best rule on the model | 0.179 [0.175, 0.183] |
| discrepancy − human reference (total excess) | 0.110 [0.098, 0.123] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.032 [0.024, 0.039] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.078 [0.071, 0.086] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.101 [0.094, 0.108]; to its own best rule 0.017 [0.015, 0.018].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.31 [0.29, 0.34] |
| model, actual | 0.14 [0.12, 0.15] |
| human rule applied to the model's A and V | 0.11 [0.09, 0.12] |

