# Cue combination: minicpm45 vs. humans (ravdess)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.03, 0.04] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.20 [0.17, 0.23] | -0.29 [-0.34, -0.25] | 0.72 | 0.88 | 0.68 |
| model, exact probabilities | 0.40 [0.37, 0.44] | -0.27 [-0.32, -0.21] | 0.97 | 1.14 | 0.89 |

Model − humans, share with a gain: -0.19 [-0.24, -0.15]; mean gain: -0.29 [-0.35, -0.24] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.67, 0.78] | 1.08 [1.03, 1.15] | 1.49 [1.34, 1.72] | 1.81 [1.77, 1.86] |
| model, matched sampling (same noise as humans) | 0.87 [0.79, 0.95] | 1.31 [1.25, 1.39] | 1.52 [1.37, 1.69] | 2.18 [2.08, 2.29] |
| model, exact probabilities | 0.61 [0.56, 0.66] | 0.86 [0.82, 0.90] | 1.40 [1.26, 1.57] | 1.47 [1.43, 1.52] |

Model (matched) − humans: face/voice weight ratio 0.01 [-0.23, 0.25]; total weight 0.38 [0.29, 0.46] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 773 (54%) | 0.69 | 0.19 | 0.12 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | -0.07 / 1.04 |
| Happy | 192 | 0.33 / 0.75 | 0.50 / 1.48 |
| Sad | 192 | 0.56 / 0.86 | 0.83 / 1.23 |
| Anger | 192 | 0.36 / 0.87 | 0.74 / 1.04 |
| Fear | 192 | 0.58 / 0.64 | 0.65 / 0.83 |
| Surprise | 192 | 0.52 / 0.66 | 0.63 / 1.05 |
| Disgust | 192 | 0.42 / 0.75 | 0.69 / 1.02 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.094, 0.107] |
| human rule on the model (**integration discrepancy**) | 0.201 [0.187, 0.214] |
| model's own best rule on the model | 0.172 [0.161, 0.181] |
| discrepancy − human reference (total excess) | 0.101 [0.081, 0.118] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.029 [0.023, 0.035] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.071 [0.055, 0.085] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.148 [0.130, 0.163]; to its own best rule 0.060 [0.055, 0.064].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.34 [0.32, 0.36] |
| model, actual | 0.21 [0.19, 0.24] |
| human rule applied to the model's A and V | 0.11 [0.09, 0.13] |

## Prompt: cue (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.03, 0.04] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.31 [0.28, 0.34] | -0.13 [-0.18, -0.09] | 0.89 | 0.83 | 0.61 |
| model, exact probabilities | 0.53 [0.50, 0.57] | -0.10 [-0.16, -0.05] | 1.17 | 1.09 | 0.83 |

Model − humans, share with a gain: -0.08 [-0.13, -0.03]; mean gain: -0.13 [-0.18, -0.08] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.66, 0.78] | 1.08 [1.03, 1.16] | 1.49 [1.33, 1.70] | 1.81 [1.77, 1.86] |
| model, matched sampling (same noise as humans) | 0.82 [0.74, 0.90] | 1.49 [1.41, 1.58] | 1.82 [1.60, 2.00] | 2.30 [2.20, 2.41] |
| model, exact probabilities | 0.60 [0.56, 0.65] | 0.98 [0.94, 1.03] | 1.64 [1.50, 1.78] | 1.58 [1.53, 1.64] |

Model (matched) − humans: face/voice weight ratio 0.31 [0.06, 0.59]; total weight 0.49 [0.39, 0.59] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 744 (52%) | 0.66 | 0.18 | 0.16 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | 0.23 / 1.03 |
| Happy | 192 | 0.33 / 0.75 | 0.40 / 1.74 |
| Sad | 192 | 0.56 / 0.86 | 0.68 / 1.24 |
| Anger | 192 | 0.36 / 0.87 | 0.64 / 1.19 |
| Fear | 192 | 0.58 / 0.64 | 0.65 / 1.14 |
| Surprise | 192 | 0.52 / 0.66 | 0.49 / 1.14 |
| Disgust | 192 | 0.42 / 0.75 | 0.63 / 1.22 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.093, 0.108] |
| human rule on the model (**integration discrepancy**) | 0.232 [0.216, 0.246] |
| model's own best rule on the model | 0.188 [0.177, 0.197] |
| discrepancy − human reference (total excess) | 0.132 [0.109, 0.151] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.044 [0.034, 0.055] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.088 [0.072, 0.101] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.195 [0.174, 0.215]; to its own best rule 0.068 [0.061, 0.073].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.34 [0.31, 0.37] |
| model, actual | 0.28 [0.26, 0.31] |
| human rule applied to the model's A and V | 0.13 [0.11, 0.15] |

