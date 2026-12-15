# Cue combination: minicpm26 vs. humans (ravdess)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.03, 0.04] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.19 [0.17, 0.22] | -0.24 [-0.28, -0.20] | 1.06 | 0.57 | 0.62 |
| model, exact probabilities | 0.29 [0.25, 0.33] | -0.27 [-0.31, -0.22] | 1.36 | 0.75 | 0.83 |

Model − humans, share with a gain: -0.20 [-0.24, -0.15]; mean gain: -0.24 [-0.29, -0.19] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.67, 0.78] | 1.08 [1.03, 1.15] | 1.49 [1.34, 1.72] | 1.81 [1.77, 1.86] |
| model, matched sampling (same noise as humans) | 0.48 [0.40, 0.56] | 1.35 [1.30, 1.40] | 2.78 [2.43, 3.29] | 1.83 [1.73, 1.95] |
| model, exact probabilities | 0.22 [0.19, 0.25] | 0.90 [0.88, 0.93] | 4.11 [3.57, 4.89] | 1.12 [1.09, 1.15] |

Model (matched) − humans: face/voice weight ratio 1.30 [0.90, 1.92]; total weight 0.02 [-0.11, 0.15] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 993 (69%) | 0.86 | 0.07 | 0.07 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | 0.22 / 1.01 |
| Happy | 192 | 0.33 / 0.75 | 0.14 / 1.03 |
| Sad | 192 | 0.56 / 0.86 | 0.36 / 1.39 |
| Anger | 192 | 0.36 / 0.87 | 0.54 / 1.17 |
| Fear | 192 | 0.58 / 0.64 | 0.36 / 1.01 |
| Surprise | 192 | 0.52 / 0.66 | 0.26 / 0.98 |
| Disgust | 192 | 0.42 / 0.75 | 0.34 / 0.99 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.094, 0.107] |
| human rule on the model (**integration discrepancy**) | 0.224 [0.214, 0.232] |
| model's own best rule on the model | 0.113 [0.105, 0.121] |
| discrepancy − human reference (total excess) | 0.123 [0.110, 0.135] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.111 [0.101, 0.120] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.012 [0.000, 0.024] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.162 [0.140, 0.178]; to its own best rule 0.020 [0.017, 0.023].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.32 [0.30, 0.35] |
| model, actual | 0.20 [0.18, 0.22] |
| human rule applied to the model's A and V | 0.08 [0.06, 0.09] |

## Prompt: cue (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.04, 0.03] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.19 [0.17, 0.22] | -0.24 [-0.28, -0.20] | 1.00 | 0.53 | 0.62 |
| model, exact probabilities | 0.21 [0.17, 0.25] | -0.25 [-0.29, -0.22] | 1.31 | 0.69 | 0.81 |

Model − humans, share with a gain: -0.20 [-0.24, -0.15]; mean gain: -0.24 [-0.30, -0.18] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.66, 0.78] | 1.08 [1.03, 1.16] | 1.49 [1.32, 1.74] | 1.81 [1.78, 1.85] |
| model, matched sampling (same noise as humans) | 0.34 [0.27, 0.41] | 1.27 [1.22, 1.32] | 3.70 [3.06, 4.60] | 1.62 [1.53, 1.71] |
| model, exact probabilities | 0.17 [0.14, 0.20] | 0.84 [0.81, 0.87] | 4.99 [4.16, 6.09] | 1.01 [0.97, 1.04] |

Model (matched) − humans: face/voice weight ratio 2.22 [1.47, 3.15]; total weight -0.19 [-0.31, -0.08] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 784 (54%) | 0.83 | 0.08 | 0.09 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | 0.28 / 0.96 |
| Happy | 192 | 0.33 / 0.75 | 0.20 / 0.90 |
| Sad | 192 | 0.56 / 0.86 | 0.26 / 1.10 |
| Anger | 192 | 0.36 / 0.87 | 0.37 / 1.05 |
| Fear | 192 | 0.58 / 0.64 | 0.32 / 0.98 |
| Surprise | 192 | 0.52 / 0.66 | 0.22 / 1.05 |
| Disgust | 192 | 0.42 / 0.75 | 0.10 / 0.91 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.094, 0.107] |
| human rule on the model (**integration discrepancy**) | 0.195 [0.185, 0.205] |
| model's own best rule on the model | 0.110 [0.102, 0.119] |
| discrepancy − human reference (total excess) | 0.095 [0.082, 0.109] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.085 [0.076, 0.093] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.010 [-0.003, 0.023] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.153 [0.136, 0.170]; to its own best rule 0.021 [0.017, 0.024].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.35 [0.32, 0.37] |
| model, actual | 0.19 [0.17, 0.20] |
| human rule applied to the model's A and V | 0.08 [0.07, 0.10] |

