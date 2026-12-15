# Cue combination: qwen25 vs. humans (ravdess)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.03, 0.04] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.12 [0.10, 0.14] | -0.71 [-0.75, -0.67] | 0.92 | 0.86 | 1.21 |
| model, exact probabilities | 0.10 [0.08, 0.13] | -0.79 [-0.84, -0.74] | 1.24 | 1.09 | 1.56 |

Model − humans, share with a gain: -0.27 [-0.31, -0.24]; mean gain: -0.71 [-0.76, -0.65] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.67, 0.78] | 1.08 [1.03, 1.15] | 1.49 [1.34, 1.72] | 1.81 [1.77, 1.86] |
| model, matched sampling (same noise as humans) | 0.70 [0.66, 0.74] | 0.84 [0.80, 0.88] | 1.20 [1.11, 1.30] | 1.54 [1.48, 1.60] |
| model, exact probabilities | 0.42 [0.39, 0.45] | 0.50 [0.47, 0.52] | 1.19 [1.09, 1.32] | 0.91 [0.88, 0.95] |

Model (matched) − humans: face/voice weight ratio -0.30 [-0.50, -0.12]; total weight -0.28 [-0.34, -0.22] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 936 (65%) | 0.52 | 0.38 | 0.10 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | 0.01 / 0.52 |
| Happy | 192 | 0.33 / 0.75 | 0.45 / 0.75 |
| Sad | 192 | 0.56 / 0.86 | 0.52 / 0.64 |
| Anger | 192 | 0.36 / 0.87 | 0.48 / 0.69 |
| Fear | 192 | 0.58 / 0.64 | 0.63 / 0.64 |
| Surprise | 192 | 0.52 / 0.66 | 0.35 / 0.72 |
| Disgust | 192 | 0.42 / 0.75 | 0.49 / 0.77 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.094, 0.107] |
| human rule on the model (**integration discrepancy**) | 0.210 [0.200, 0.222] |
| model's own best rule on the model | 0.202 [0.195, 0.208] |
| discrepancy − human reference (total excess) | 0.110 [0.096, 0.123] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.009 [0.001, 0.015] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.101 [0.091, 0.110] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.148 [0.133, 0.163]; to its own best rule 0.049 [0.044, 0.053].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.32 [0.30, 0.34] |
| model, actual | 0.12 [0.10, 0.13] |
| human rule applied to the model's A and V | 0.12 [0.10, 0.13] |

## Prompt: cue (1440 clips, 24 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.39 [0.36, 0.43] | -0.00 [-0.03, 0.04] | 1.09 | 0.82 | 0.64 |
| model, matched to 10 votes | 0.15 [0.13, 0.17] | -0.52 [-0.56, -0.46] | 1.18 | 0.86 | 1.17 |
| model, exact probabilities | 0.07 [0.06, 0.09] | -0.59 [-0.63, -0.55] | 1.53 | 1.08 | 1.48 |

Model − humans, share with a gain: -0.25 [-0.29, -0.21]; mean gain: -0.52 [-0.56, -0.47] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.73 [0.67, 0.78] | 1.08 [1.02, 1.15] | 1.49 [1.32, 1.73] | 1.81 [1.77, 1.86] |
| model, matched sampling (same noise as humans) | 0.59 [0.55, 0.64] | 0.87 [0.84, 0.91] | 1.48 [1.34, 1.61] | 1.46 [1.41, 1.51] |
| model, exact probabilities | 0.38 [0.35, 0.42] | 0.55 [0.53, 0.57] | 1.43 [1.31, 1.58] | 0.93 [0.90, 0.97] |

Model (matched) − humans: face/voice weight ratio -0.01 [-0.27, 0.19]; total weight -0.35 [-0.40, -0.30] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 500 (35%) | 0.63 | 0.28 | 0.09 |
| model, exact probabilities | 978 (68%) | 0.53 | 0.35 | 0.12 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Calm | 192 | 0.36 / 0.79 | 0.12 / 0.59 |
| Happy | 192 | 0.33 / 0.75 | 0.32 / 0.76 |
| Sad | 192 | 0.56 / 0.86 | 0.42 / 0.72 |
| Anger | 192 | 0.36 / 0.87 | 0.49 / 0.76 |
| Fear | 192 | 0.58 / 0.64 | 0.64 / 0.71 |
| Surprise | 192 | 0.52 / 0.66 | 0.26 / 0.76 |
| Disgust | 192 | 0.42 / 0.75 | 0.44 / 0.74 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.101 [0.094, 0.108] |
| human rule on the model (**integration discrepancy**) | 0.205 [0.197, 0.211] |
| model's own best rule on the model | 0.191 [0.186, 0.195] |
| discrepancy − human reference (total excess) | 0.104 [0.096, 0.110] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.014 [0.009, 0.018] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.090 [0.083, 0.097] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.132 [0.121, 0.142]; to its own best rule 0.041 [0.038, 0.045].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.39 [0.36, 0.43] |
| human rule applied to humans' A and V | 0.32 [0.30, 0.35] |
| model, actual | 0.14 [0.13, 0.16] |
| human rule applied to the model's A and V | 0.17 [0.14, 0.19] |

