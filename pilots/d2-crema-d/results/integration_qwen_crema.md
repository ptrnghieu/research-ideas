# Cue combination: Qwen2.5-Omni-7B vs. humans (crema)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over actors.

## Prompt: standard (7441 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.36 [0.34, 0.37] | -0.13 [-0.14, -0.11] | 1.24 | 1.03 | 0.95 |
| model, matched to 10 votes | 0.10 [0.09, 0.10] | -0.45 [-0.46, -0.43] | 0.46 | 0.56 | 0.68 |
| model, exact probabilities | 0.09 [0.08, 0.09] | -0.48 [-0.50, -0.46] | 0.60 | 0.72 | 0.88 |

Model − humans, share with a gain: -0.26 [-0.27, -0.25]; mean gain: -0.32 [-0.35, -0.29] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.63 [0.61, 0.65] | 0.94 [0.93, 0.96] | 1.50 [1.43, 1.57] | 1.58 [1.56, 1.59] |
| model, matched sampling (same noise as humans) | 0.70 [0.67, 0.73] | 0.76 [0.74, 0.78] | 1.08 [1.03, 1.14] | 1.46 [1.43, 1.50] |
| model, exact probabilities | 0.48 [0.46, 0.49] | 0.49 [0.48, 0.51] | 1.03 [0.99, 1.09] | 0.97 [0.96, 0.99] |

Model (matched) − humans: face/voice weight ratio -0.42 [-0.51, -0.33]; total weight -0.11 [-0.15, -0.08] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 3677 (49%) | 0.62 | 0.21 | 0.16 |
| model, exact probabilities | 3564 (48%) | 0.51 | 0.42 | 0.07 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 1271 | 0.54 / 0.51 | 0.68 / 0.63 |
| Disgust | 1270 | 0.43 / 0.66 | 0.51 / 0.75 |
| Fear | 1271 | 0.51 / 0.60 | 0.75 / 0.53 |
| Happy | 1271 | 0.25 / 0.74 | 0.35 / 0.61 |
| Neutral | 1087 | 0.45 / 0.53 | 0.64 / 0.70 |
| Sad | 1271 | 0.45 / 0.62 | 0.63 / 0.63 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.127 [0.124, 0.130] |
| human rule on the model (**integration discrepancy**) | 0.135 [0.129, 0.140] |
| model's own best rule on the model | 0.118 [0.113, 0.122] |
| discrepancy − human reference (total excess) | 0.008 [0.002, 0.014] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.017 [0.015, 0.019] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.009 [-0.014, -0.003] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.058 [0.056, 0.061]; to its own best rule 0.035 [0.033, 0.036].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.36 [0.34, 0.37] |
| human rule applied to humans' A and V | 0.25 [0.24, 0.27] |
| model, actual | 0.09 [0.09, 0.10] |
| human rule applied to the model's A and V | 0.05 [0.04, 0.05] |

## Prompt: cue (7441 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.36 [0.34, 0.37] | -0.13 [-0.15, -0.11] | 1.24 | 1.03 | 0.95 |
| model, matched to 10 votes | 0.15 [0.14, 0.16] | -0.42 [-0.44, -0.40] | 0.85 | 0.64 | 0.83 |
| model, exact probabilities | 0.11 [0.11, 0.12] | -0.43 [-0.45, -0.42] | 1.08 | 0.83 | 1.06 |

Model − humans, share with a gain: -0.21 [-0.23, -0.20]; mean gain: -0.30 [-0.32, -0.27] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.63 [0.61, 0.65] | 0.94 [0.93, 0.96] | 1.50 [1.43, 1.57] | 1.58 [1.56, 1.59] |
| model, matched sampling (same noise as humans) | 0.60 [0.57, 0.63] | 0.84 [0.82, 0.86] | 1.40 [1.33, 1.48] | 1.44 [1.41, 1.47] |
| model, exact probabilities | 0.46 [0.44, 0.47] | 0.56 [0.55, 0.57] | 1.23 [1.16, 1.30] | 1.02 [1.00, 1.03] |

Model (matched) − humans: face/voice weight ratio -0.10 [-0.19, -0.01]; total weight -0.14 [-0.17, -0.11] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 3677 (49%) | 0.62 | 0.21 | 0.16 |
| model, exact probabilities | 4201 (56%) | 0.64 | 0.28 | 0.08 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 1271 | 0.54 / 0.51 | 0.56 / 0.73 |
| Disgust | 1270 | 0.43 / 0.66 | 0.39 / 0.83 |
| Fear | 1271 | 0.51 / 0.60 | 0.61 / 0.60 |
| Happy | 1271 | 0.25 / 0.74 | 0.42 / 0.74 |
| Neutral | 1087 | 0.45 / 0.53 | 0.53 / 0.71 |
| Sad | 1271 | 0.45 / 0.62 | 0.49 / 0.70 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other actors (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.127 [0.124, 0.130] |
| human rule on the model (**integration discrepancy**) | 0.139 [0.135, 0.143] |
| model's own best rule on the model | 0.127 [0.122, 0.130] |
| discrepancy − human reference (total excess) | 0.013 [0.007, 0.018] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.013 [0.011, 0.014] |
| … of which **not integrating** (own rule on model − human rule on humans) | -0.000 [-0.006, 0.006] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.051 [0.049, 0.054]; to its own best rule 0.028 [0.027, 0.030].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.36 [0.34, 0.37] |
| human rule applied to humans' A and V | 0.26 [0.25, 0.27] |
| model, actual | 0.14 [0.14, 0.15] |
| human rule applied to the model's A and V | 0.08 [0.08, 0.09] |

## Conclusions (Qwen2.5-Omni-7B, CREMA-D; revised 2026-12-05 after adding §5–6)

1. **Cue weighting:** with the standard prompt the model weights voice and face about equally, humans favour the
   face ~1.5×; the cue prompt closes this (§2). The integration discrepancy confirms a small weighting component
   (0.017 [0.015, 0.019] bits under the standard prompt).
2. **Missing AV gain: a single-cue problem, not a combination problem.** Humans gain certainty from voice + face on
   36% of clips; the model on 9% (standard) / 14% (cue). But the *human* combination rule applied to the model's
   own voice-only and face-only answers would gain on only 5% / 8% (§6), while the same rule reproduces most of the
   human gain from human inputs (25–26%). The model combines about as people would **given its inputs**; its AV answer
   is in fact closer to a combination rule than humans' is ("not integrating" −0.009 [−0.014, −0.003], §5).
   What blocks the gain is the single-cue answers themselves (e.g. confident Neutral with voice only).
3. **Correction:** the earlier conclusion ("the prompt fixes the weighting but not the integration benefit, so the
   method should target the integration benefit") overstated the case. The benefit is missing, but not because of
   the combination step.
