# Cue combination: MiniCPM-o 4.5 vs. humans (crema)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (7441 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.36 [0.34, 0.37] | -0.13 [-0.14, -0.11] | 1.24 | 1.03 | 0.95 |
| model, matched to 10 votes | 0.06 [0.05, 0.07] | -0.35 [-0.39, -0.33] | 0.19 | 0.57 | 0.47 |
| model, exact probabilities | 0.39 [0.37, 0.42] | -0.40 [-0.44, -0.36] | 0.28 | 0.73 | 0.62 |

Model − humans, share with a gain: -0.30 [-0.31, -0.28]; mean gain: -0.23 [-0.27, -0.19] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.63 [0.61, 0.65] | 0.94 [0.93, 0.96] | 1.50 [1.43, 1.57] | 1.58 [1.56, 1.59] |
| model, matched sampling (same noise as humans) | 1.06 [1.01, 1.12] | 1.30 [1.26, 1.33] | 1.23 [1.16, 1.31] | 2.35 [2.28, 2.43] |
| model, exact probabilities | 0.81 [0.77, 0.83] | 0.91 [0.88, 0.92] | 1.12 [1.08, 1.19] | 1.71 [1.68, 1.74] |

Model (matched) − humans: face/voice weight ratio -0.27 [-0.36, -0.17]; total weight 0.78 [0.71, 0.85] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 3677 (49%) | 0.62 | 0.21 | 0.16 |
| model, exact probabilities | 1540 (21%) | 0.68 | 0.20 | 0.12 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 1271 | 0.54 / 0.51 | 1.08 / 1.19 |
| Disgust | 1270 | 0.43 / 0.66 | 0.56 / 1.05 |
| Fear | 1271 | 0.51 / 0.60 | 1.02 / 0.97 |
| Happy | 1271 | 0.25 / 0.74 | 0.63 / 0.92 |
| Neutral | 1087 | 0.45 / 0.53 | 1.12 / 1.54 |
| Sad | 1271 | 0.45 / 0.62 | 1.14 / 1.23 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.127 [0.124, 0.130] |
| human rule on the model (**integration discrepancy**) | 0.144 [0.133, 0.153] |
| model's own best rule on the model | 0.126 [0.119, 0.133] |
| discrepancy − human reference (total excess) | 0.017 [0.005, 0.027] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.018 [0.014, 0.022] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.001 [-0.008, 0.007] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.133 [0.120, 0.145]; to its own best rule 0.040 [0.037, 0.042].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.36 [0.34, 0.37] |
| human rule applied to humans' A and V | 0.25 [0.24, 0.27] |
| model, actual | 0.06 [0.05, 0.07] |
| human rule applied to the model's A and V | 0.03 [0.02, 0.03] |

## Prompt: cue (7441 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.36 [0.34, 0.37] | -0.13 [-0.15, -0.11] | 1.24 | 1.03 | 0.95 |
| model, matched to 10 votes | 0.12 [0.11, 0.14] | -0.22 [-0.25, -0.20] | 0.28 | 0.61 | 0.39 |
| model, exact probabilities | 0.57 [0.54, 0.60] | -0.21 [-0.24, -0.18] | 0.39 | 0.78 | 0.51 |

Model − humans, share with a gain: -0.24 [-0.25, -0.22]; mean gain: -0.09 [-0.13, -0.06] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.63 [0.62, 0.65] | 0.94 [0.92, 0.96] | 1.50 [1.44, 1.55] | 1.58 [1.56, 1.59] |
| model, matched sampling (same noise as humans) | 1.02 [0.97, 1.07] | 1.48 [1.42, 1.54] | 1.45 [1.36, 1.54] | 2.50 [2.41, 2.59] |
| model, exact probabilities | 0.70 [0.66, 0.73] | 1.08 [1.05, 1.12] | 1.56 [1.48, 1.65] | 1.78 [1.74, 1.82] |

Model (matched) − humans: face/voice weight ratio -0.04 [-0.14, 0.06]; total weight 0.93 [0.83, 1.01] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 3677 (49%) | 0.62 | 0.21 | 0.16 |
| model, exact probabilities | 1500 (20%) | 0.66 | 0.19 | 0.16 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 1271 | 0.54 / 0.51 | 1.03 / 1.34 |
| Disgust | 1270 | 0.43 / 0.66 | 0.51 / 1.12 |
| Fear | 1271 | 0.51 / 0.60 | 1.03 / 1.13 |
| Happy | 1271 | 0.25 / 0.74 | 0.56 / 1.18 |
| Neutral | 1087 | 0.45 / 0.53 | 0.84 / 1.49 |
| Sad | 1271 | 0.45 / 0.62 | 0.98 / 1.30 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.127 [0.124, 0.129] |
| human rule on the model (**integration discrepancy**) | 0.176 [0.164, 0.186] |
| model's own best rule on the model | 0.144 [0.136, 0.151] |
| discrepancy − human reference (total excess) | 0.049 [0.035, 0.061] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.032 [0.027, 0.037] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.017 [0.008, 0.024] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.167 [0.151, 0.181]; to its own best rule 0.062 [0.059, 0.066].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.36 [0.34, 0.37] |
| human rule applied to humans' A and V | 0.26 [0.24, 0.27] |
| model, actual | 0.12 [0.11, 0.14] |
| human rule applied to the model's A and V | 0.04 [0.04, 0.05] |

## Conclusions (MiniCPM-o 4.5, CREMA-D)

1. **Missing AV gain is again a single-cue problem.** Humans gain on 36% of clips, the model on 6% (standard) / 12% (cue).
   The human rule applied to the model's own A and V answers gives 3% / 4% — even less. Same pattern as Qwen.
2. **Combination is close to human-like under the fair (noise-matched) comparison:** excess discrepancy 0.017
   [0.005, 0.027] bits with the standard prompt, almost all of it weighting (0.018); no "not integrating" part.
   With the cue prompt the excess is larger (0.049: weights 0.032, not integrating 0.017).
3. The model's fitted total weight is larger than humans' (2.35 vs 1.58, matched): when both cues point the same way
   it sharpens *more* than people; its face/voice ratio is lower (1.23 vs 1.50) with the standard prompt and human-like
   with the cue prompt (1.45). Noise-free, its AV answer follows a consistent rule of its own (JSD 0.040) that differs
   from the human rule (0.133) — differences the 10-vote noise partly hides.
