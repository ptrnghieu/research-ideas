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

## Prompt: cue (1929 clips, 84 dialogues)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.08 [0.07, 0.10] | -0.17 [-0.19, -0.14] | 0.29 | 0.39 | 0.32 |
| model, matched to 5 votes | 0.19 [0.16, 0.21] | -0.18 [-0.21, -0.14] | 0.83 | 0.45 | 0.49 |
| model, exact probabilities | 0.46 [0.43, 0.49] | -0.11 [-0.15, -0.06] | 1.27 | 0.74 | 0.77 |

Model − humans, share with a gain: 0.10 [0.08, 0.13]; mean gain: -0.01 [-0.05, 0.03] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.92 [0.86, 0.97] | 0.85 [0.78, 0.92] | 0.93 [0.85, 1.01] | 1.77 [1.68, 1.85] |
| model, matched sampling (same noise as humans) | 1.03 [0.93, 1.14] | 1.15 [1.07, 1.25] | 1.12 [0.99, 1.27] | 2.19 [2.08, 2.32] |
| model, exact probabilities | 1.34 [1.28, 1.40] | 0.68 [0.65, 0.72] | 0.51 [0.48, 0.54] | 2.02 [1.95, 2.10] |

Model (matched) − humans: face/voice weight ratio 0.19 [0.06, 0.33]; total weight 0.43 [0.31, 0.56] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 812 (42%) | 0.37 | 0.44 | 0.19 |
| model, exact probabilities | 756 (39%) | 0.55 | 0.19 | 0.27 |

### 4. Exploratory: cue weights by final AV label

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 339 | 0.46 / 0.27 | 0.81 / 1.09 |
| Disgust | 134 | 0.15 / 0.14 | 0.67 / 0.81 |
| Fear | 125 | 0.35 / 0.22 | 0.88 / 0.90 |
| Happy | 246 | 0.32 / 0.36 | 0.59 / 1.01 |
| Neutral | 801 | 0.44 / 0.36 | 0.81 / 0.97 |
| Sad | 123 | 0.18 / 0.46 | 1.11 / 0.92 |
| Surprise | 161 | 0.39 / 0.28 | 0.89 / 1.04 |

## Conclusions (MiniCPM-o 4.5, EmotionTalk test split)

1. **Integration benefit: not replicated, but this dataset is a weak test.** Humans are more certain with both
   cues than with the better single cue on only 8% of clips (CREMA-D: 36%), because their single-cue votes are
   already near-unanimous (mean entropy 0.29–0.39 bits with 5 votes), leaving little room to gain. The model gains
   *more* often than humans here (14% matched; difference +0.05 [0.02, 0.08]).
2. **Cue weighting: mixed.** The noise-matched fit gives similar face/voice ratios (humans 0.93, model 0.97;
   difference 0.05 [−0.08, 0.18]) and a larger total weight for the model (2.12 vs 1.77, i.e. it combines more
   aggressively). But in conflicts humans follow the voice more (44% vs face 37%) while the model follows the face
   (56% vs 17%), and the model's AV answer most often resembles its face-only answer (44%) whereas humans' AV most
   often resembles their voice-only answer (45%) — the voice here carries the words. The two measures disagree, so
   no firm weighting claim from this run.
3. Compared with CREMA-D/Qwen (model over-trusts the voice/words, under-weights the face), the direction is
   reversed here (model under-uses the voice). Humans themselves weight cues differently in the two datasets
   (face 1.5× voice in CREMA-D; about equal in EmotionTalk). Whether the *model* fails to adapt, or the two models
   just differ, needs the missing cells: MiniCPM-o on CREMA-D and Qwen on EmotionTalk.
