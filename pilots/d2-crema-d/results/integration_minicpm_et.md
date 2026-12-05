# Cue combination: MiniCPM-o 4.5 vs. humans (et)

Do humans and the model combine voice (A) and face (V) evidence in the same way when they get both (AV)? 95% intervals: cluster bootstrap over dialogues.

## Prompt: standard (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.20, -0.15] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.14 [0.11, 0.16] | -0.30 [-0.34, -0.25] | 0.70 | 0.39 | 0.53 |
| model, exact probabilities | 0.34 [0.31, 0.37] | -0.30 [-0.37, -0.24] | 1.11 | 0.62 | 0.82 |

Model − humans, share with a gain: 0.05 [0.02, 0.08]; mean gain: -0.13 [-0.17, -0.09] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.87, 0.96] | 0.85 [0.78, 0.91] | 0.93 [0.85, 1.01] | 1.77 [1.69, 1.85] |
| model, matched sampling (same noise as humans) | 1.08 [0.99, 1.17] | 1.05 [0.97, 1.14] | 0.97 [0.86, 1.11] | 2.12 [2.01, 2.25] |
| model, exact probabilities | 1.38 [1.31, 1.44] | 0.60 [0.57, 0.63] | 0.43 [0.41, 0.46] | 1.97 [1.90, 2.05] |

Model (matched) − humans: face/voice weight ratio 0.05 [-0.08, 0.18]; total weight 0.36 [0.25, 0.49] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 676 (35%) | 0.56 | 0.17 | 0.28 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 0.81 / 0.90 |
| Disgust | 134 | 0.15 / 0.14 | 1.01 / 0.58 |
| Fear | 125 | 0.35 / 0.22 | 0.87 / 0.89 |
| Happy | 246 | 0.32 / 0.36 | 0.89 / 1.00 |
| Neutral | 801 | 0.44 / 0.36 | 0.85 / 0.88 |
| Sad | 123 | 0.18 / 0.46 | 0.97 / 0.77 |
| Surprise | 161 | 0.39 / 0.28 | 0.72 / 1.01 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.221, 0.254] |
| human rule on the model (**integration discrepancy**) | 0.372 [0.336, 0.404] |
| model's own best rule on the model | 0.319 [0.305, 0.332] |
| discrepancy − human reference (total excess) | 0.132 [0.103, 0.163] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.052 [0.029, 0.074] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.080 [0.067, 0.094] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.343 [0.299, 0.384]; to its own best rule 0.112 [0.105, 0.119].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.02, 0.04] |
| model, actual | 0.14 [0.12, 0.16] |
| human rule applied to the model's A and V | 0.06 [0.05, 0.07] |

## Prompt: cue (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.20, -0.15] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.18 [0.16, 0.21] | -0.17 [-0.20, -0.13] | 0.83 | 0.46 | 0.49 |
| model, exact probabilities | 0.46 [0.43, 0.49] | -0.11 [-0.15, -0.06] | 1.27 | 0.74 | 0.77 |

Model − humans, share with a gain: 0.10 [0.08, 0.13]; mean gain: 0.00 [-0.03, 0.05] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.86, 0.96] | 0.85 [0.78, 0.92] | 0.93 [0.85, 1.03] | 1.77 [1.66, 1.86] |
| model, matched sampling (same noise as humans) | 1.02 [0.92, 1.11] | 1.14 [1.07, 1.21] | 1.12 [1.00, 1.27] | 2.16 [2.04, 2.27] |
| model, exact probabilities | 1.34 [1.27, 1.39] | 0.68 [0.66, 0.72] | 0.51 [0.48, 0.55] | 2.02 [1.95, 2.08] |

Model (matched) − humans: face/voice weight ratio 0.19 [0.07, 0.34]; total weight 0.39 [0.28, 0.50] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 756 (39%) | 0.55 | 0.19 | 0.27 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 0.70 / 1.01 |
| Disgust | 134 | 0.15 / 0.14 | 0.96 / 0.77 |
| Fear | 125 | 0.35 / 0.22 | 0.86 / 1.09 |
| Happy | 246 | 0.32 / 0.36 | 0.57 / 0.92 |
| Neutral | 801 | 0.44 / 0.36 | 0.83 / 0.97 |
| Sad | 123 | 0.18 / 0.46 | 0.91 / 0.97 |
| Surprise | 161 | 0.39 / 0.28 | 0.57 / 1.05 |

### 5. Integration discrepancy: is the AV answer what the human rule predicts from the A and V answers?

Divergence (JSD, bits) between the observed AV distribution and a pooling rule applied to the same judge's A and V distributions, averaged over clips. Rules are fitted on other dialogues (5-fold cross-fitting); the model uses matched-sample votes (same number as humans, 5 draws averaged), so both sides carry the same sampling noise. Lower = closer to the rule.

- **human rule on humans** = how well the rule describes people themselves (the floor set by noise and by what the rule can't capture)
- **human rule on the model** = the integration discrepancy
- **model's own best rule on the model** = what is left after the best possible re-weighting

Decomposition of (model under human rule − humans under human rule): **wrong weights** = human rule − own rule (on the model); **not integrating** = own rule on the model − human rule on humans.

| Quantity | JSD (bits) |
|---|---|
| human rule on humans (reference) | 0.239 [0.222, 0.256] |
| human rule on the model (**integration discrepancy**) | 0.348 [0.318, 0.378] |
| model's own best rule on the model | 0.303 [0.289, 0.319] |
| discrepancy − human reference (total excess) | 0.109 [0.084, 0.142] |
| … of which **wrong weights** (human rule − own rule, on the model) | 0.045 [0.028, 0.065] |
| … of which **not integrating** (own rule on model − human rule on humans) | 0.064 [0.050, 0.082] |

Noise-free view (model's exact probabilities): JSD to the human-rule prediction 0.293 [0.257, 0.332]; to its own best rule 0.109 [0.101, 0.118].

### 6. Is a missing AV gain due to the combination or to the single-cue answers?

AV-gain share (AV more certain than the better single cue), all with matched vote noise. If the human rule applied to the model's *own* A and V answers also gives little gain, the missing gain comes from the single-cue answers, not from how they are combined.

| | Share of clips |
|---|---|
| humans, actual | 0.08 [0.07, 0.10] |
| human rule applied to humans' A and V | 0.03 [0.02, 0.04] |
| model, actual | 0.19 [0.17, 0.21] |
| human rule applied to the model's A and V | 0.08 [0.07, 0.08] |

## Conclusions (MiniCPM-o 4.5, EmotionTalk test split; revised 2026-12-05 after adding §5–6)

1. **AV gain:** a weak test here (humans gain on only 8% of clips; their single-cue votes are near-unanimous). The model
   gains *more* often (14%), and the human rule on the model's own inputs gives 6% (§6).
2. **Combination differs from humans here.** Noise-free, the model's AV answer is well described by its *own* rule
   (JSD 0.112) but poorly by the human rule (0.343). With matched noise the excess over the human reference is
   0.132 [0.103, 0.163] bits: **wrong weights** 0.052 [0.029, 0.074] (the model leans on the face, humans on the voice,
   which here carries the words) and **not integrating** 0.080 [0.067, 0.094].
3. Contrast with Qwen/CREMA-D, where combination was close to human-like given the model's inputs. Model vs. dataset
   can't be separated until MiniCPM-o/CREMA-D and Qwen/EmotionTalk are in. Caveat: only 4 speakers in the test split.
