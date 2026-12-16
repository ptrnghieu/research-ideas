# Cue combination: MiniCPM-o 2.6 vs. humans (et)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over dialogues.

## Prompt: standard (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.20, -0.15] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.04 [0.03, 0.04] | -0.34 [-0.38, -0.30] | 0.78 | 0.14 | 0.44 |
| model, exact probabilities | 0.05 [0.03, 0.06] | -0.46 [-0.51, -0.41] | 1.22 | 0.23 | 0.68 |

Model − humans, share with a gain: -0.05 [-0.07, -0.03]; mean gain: -0.17 [-0.21, -0.12] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.87, 0.96] | 0.85 [0.78, 0.91] | 0.93 [0.85, 1.01] | 1.77 [1.69, 1.85] |
| model, matched sampling (same noise as humans) | 0.69 [0.63, 0.74] | 1.43 [1.32, 1.55] | 2.08 [1.87, 2.37] | 2.12 [2.00, 2.23] |
| model, exact probabilities | 0.47 [0.44, 0.50] | 0.55 [0.51, 0.59] | 1.16 [1.05, 1.31] | 1.02 [0.98, 1.07] |

Model (matched) − humans: face/voice weight ratio 1.16 [0.93, 1.40]; total weight 0.35 [0.19, 0.50] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 984 (51%) | 0.87 | 0.10 | 0.03 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 0.54 / 0.90 |
| Disgust | 134 | 0.15 / 0.14 | 0.77 / 0.74 |
| Fear | 125 | 0.35 / 0.22 | 0.69 / 1.30 |
| Happy | 246 | 0.32 / 0.36 | 0.34 / 1.08 |
| Neutral | 801 | 0.44 / 0.36 | 0.50 / 1.20 |
| Sad | 123 | 0.18 / 0.46 | 0.54 / 1.59 |
| Surprise | 161 | 0.39 / 0.28 | 0.18 / 0.94 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.221, 0.254] |
| human rule on the model (**integration discrepancy**) | 0.199 [0.191, 0.208] |
| model's own best rule on the model | 0.130 [0.121, 0.139] |
| discrepancy − human reference (total excess) | -0.040 [-0.055, -0.022] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.070 [0.066, 0.075] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.110 [-0.127, -0.090] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.063 [0.057, 0.068]; to its own best rule 0.034 [0.031, 0.037].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.02, 0.03] |
| model, actual | 0.04 [0.03, 0.05] |
| human rule applied to the model's A and V | 0.02 [0.02, 0.03] |

## Prompt: cue (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.20, -0.14] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.07 [0.06, 0.08] | -0.26 [-0.29, -0.23] | 0.87 | 0.22 | 0.40 |
| model, exact probabilities | 0.10 [0.08, 0.12] | -0.32 [-0.35, -0.28] | 1.35 | 0.36 | 0.64 |

Model − humans, share with a gain: -0.01 [-0.03, 0.01]; mean gain: -0.09 [-0.13, -0.04] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.87, 0.97] | 0.85 [0.78, 0.92] | 0.93 [0.85, 1.00] | 1.77 [1.66, 1.86] |
| model, matched sampling (same noise as humans) | 0.60 [0.52, 0.68] | 1.31 [1.18, 1.43] | 2.18 [1.85, 2.60] | 1.90 [1.77, 2.03] |
| model, exact probabilities | 0.44 [0.41, 0.46] | 0.68 [0.65, 0.72] | 1.56 [1.43, 1.72] | 1.12 [1.08, 1.15] |

Model (matched) − humans: face/voice weight ratio 1.26 [0.93, 1.66]; total weight 0.13 [-0.02, 0.31] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 1041 (54%) | 0.92 | 0.06 | 0.02 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 0.57 / 0.96 |
| Disgust | 134 | 0.15 / 0.14 | 0.73 / 1.07 |
| Fear | 125 | 0.35 / 0.22 | 0.60 / 1.06 |
| Happy | 246 | 0.32 / 0.36 | 0.23 / 1.05 |
| Neutral | 801 | 0.44 / 0.36 | 0.35 / 1.22 |
| Sad | 123 | 0.18 / 0.46 | 0.49 / 1.10 |
| Surprise | 161 | 0.39 / 0.28 | 0.40 / 0.77 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.222, 0.256] |
| human rule on the model (**integration discrepancy**) | 0.219 [0.211, 0.229] |
| model's own best rule on the model | 0.113 [0.106, 0.123] |
| discrepancy − human reference (total excess) | -0.020 [-0.038, -0.001] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.106 [0.100, 0.113] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.126 [-0.143, -0.106] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.041 [0.036, 0.047]; to its own best rule 0.021 [0.019, 0.024].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.02, 0.03] |
| model, actual | 0.08 [0.07, 0.09] |
| human rule applied to the model's A and V | 0.03 [0.03, 0.04] |

