# Cue combination: Qwen2.5-Omni-7B vs. humans (et)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over dialogues.

## Prompt: standard (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.20, -0.15] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.09 [0.07, 0.10] | -0.45 [-0.49, -0.41] | 0.68 | 0.37 | 0.67 |
| model, exact probabilities | 0.13 [0.11, 0.15] | -0.53 [-0.58, -0.49] | 1.06 | 0.60 | 1.02 |

Model − humans, share with a gain: 0.00 [-0.02, 0.03]; mean gain: -0.28 [-0.32, -0.24] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.87, 0.96] | 0.85 [0.78, 0.91] | 0.93 [0.85, 1.01] | 1.77 [1.69, 1.85] |
| model, matched sampling (same noise as humans) | 1.18 [1.14, 1.22] | 0.71 [0.65, 0.78] | 0.61 [0.55, 0.66] | 1.89 [1.83, 1.96] |
| model, exact probabilities | 0.73 [0.71, 0.75] | 0.38 [0.35, 0.41] | 0.52 [0.48, 0.56] | 1.11 [1.08, 1.14] |

Model (matched) − humans: face/voice weight ratio -0.32 [-0.41, -0.24]; total weight 0.12 [0.02, 0.23] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 1209 (63%) | 0.24 | 0.67 | 0.09 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 1.08 / 0.59 |
| Disgust | 134 | 0.15 / 0.14 | 0.99 / 0.48 |
| Fear | 125 | 0.35 / 0.22 | 1.16 / 0.37 |
| Happy | 246 | 0.32 / 0.36 | 0.96 / 0.57 |
| Neutral | 801 | 0.44 / 0.36 | 1.05 / 0.50 |
| Sad | 123 | 0.18 / 0.46 | 1.12 / 0.67 |
| Surprise | 161 | 0.39 / 0.28 | 0.84 / 0.70 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.221, 0.254] |
| human rule on the model (**integration discrepancy**) | 0.258 [0.242, 0.273] |
| model's own best rule on the model | 0.201 [0.193, 0.209] |
| discrepancy − human reference (total excess) | 0.019 [0.003, 0.039] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.057 [0.045, 0.070] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.038 [-0.050, -0.025] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.193 [0.174, 0.211]; to its own best rule 0.045 [0.042, 0.048].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.02, 0.04] |
| model, actual | 0.08 [0.07, 0.09] |
| human rule applied to the model's A and V | 0.04 [0.04, 0.05] |

## Prompt: cue (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.20, -0.14] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.11 [0.09, 0.12] | -0.42 [-0.47, -0.38] | 0.70 | 0.52 | 0.71 |
| model, exact probabilities | 0.16 [0.13, 0.18] | -0.47 [-0.51, -0.43] | 1.10 | 0.84 | 1.08 |

Model − humans, share with a gain: 0.02 [0.00, 0.05]; mean gain: -0.25 [-0.30, -0.21] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.86, 0.96] | 0.85 [0.78, 0.91] | 0.93 [0.84, 0.99] | 1.77 [1.65, 1.84] |
| model, matched sampling (same noise as humans) | 1.12 [1.08, 1.16] | 0.73 [0.66, 0.78] | 0.65 [0.58, 0.70] | 1.85 [1.78, 1.92] |
| model, exact probabilities | 0.70 [0.69, 0.72] | 0.45 [0.42, 0.47] | 0.63 [0.59, 0.68] | 1.15 [1.12, 1.18] |

Model (matched) − humans: face/voice weight ratio -0.28 [-0.37, -0.20]; total weight 0.08 [-0.04, 0.19] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 1335 (69%) | 0.24 | 0.67 | 0.09 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 1.09 / 0.58 |
| Disgust | 134 | 0.15 / 0.14 | 0.94 / 0.47 |
| Fear | 125 | 0.35 / 0.22 | 1.15 / 0.35 |
| Happy | 246 | 0.32 / 0.36 | 1.03 / 0.69 |
| Neutral | 801 | 0.44 / 0.36 | 0.98 / 0.57 |
| Sad | 123 | 0.18 / 0.46 | 0.99 / 0.68 |
| Surprise | 161 | 0.39 / 0.28 | 0.80 / 0.78 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.223, 0.258] |
| human rule on the model (**integration discrepancy**) | 0.277 [0.266, 0.288] |
| model's own best rule on the model | 0.213 [0.204, 0.222] |
| discrepancy − human reference (total excess) | 0.037 [0.022, 0.053] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.064 [0.054, 0.073] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.026 [-0.041, -0.013] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.160 [0.144, 0.177]; to its own best rule 0.044 [0.041, 0.048].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.02, 0.04] |
| model, actual | 0.11 [0.10, 0.12] |
| human rule applied to the model's A and V | 0.05 [0.05, 0.06] |

