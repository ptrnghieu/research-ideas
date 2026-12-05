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

## Prompt: cue (7441 clips, 91 actors)

### 1. Audio-visual gain

| Who | AV more certain than the better single cue (share of clips) | Mean gain, bits (min(H_A, H_V) − H_AV) | H_A | H_V | H_AV |
|---|---|---|---|---|---|
| humans | 0.36 [0.35, 0.37] | -0.13 [-0.14, -0.11] | 1.24 | 1.03 | 0.95 |
| model, matched to 10 votes | 0.15 [0.14, 0.15] | -0.44 [-0.45, -0.42] | 0.84 | 0.64 | 0.84 |
| model, exact probabilities | 0.11 [0.11, 0.12] | -0.43 [-0.45, -0.42] | 1.08 | 0.83 | 1.06 |

Model − humans, share with a gain: -0.21 [-0.22, -0.20]; mean gain: -0.31 [-0.33, -0.28] bits.

### 2. Cue-combination fit: log p_AV = w_A·log p_A + w_V·log p_V + b

Ideal observer (independent cues, flat prior): w_A = w_V = 1. Larger w_V / w_A = more weight on the face.

| Who | w_A (voice) | w_V (face) | w_V / w_A | w_A + w_V |
|---|---|---|---|---|
| humans | 0.63 [0.61, 0.65] | 0.94 [0.93, 0.96] | 1.50 [1.44, 1.57] | 1.58 [1.56, 1.59] |
| model, matched sampling (same noise as humans) | 0.59 [0.56, 0.62] | 0.83 [0.81, 0.85] | 1.41 [1.33, 1.50] | 1.42 [1.40, 1.45] |
| model, exact probabilities | 0.46 [0.44, 0.47] | 0.56 [0.55, 0.57] | 1.23 [1.17, 1.30] | 1.02 [1.01, 1.04] |

Model (matched) − humans: face/voice weight ratio -0.08 [-0.18, 0.02]; total weight -0.16 [-0.19, -0.13] (bootstrap draws are paired by resampled actor set).

Note: weights from vote counts are shrunk towards 0 by sampling noise in p_A and p_V (errors-in-variables); the matched-sampling model fit has the same shrinkage as the human fit, so compare those two rows.

### 3. When voice and face disagree, which one wins in AV?

| Who | Clips where top(A) ≠ top(V) | AV top = V top | AV top = A top | Neither |
|---|---|---|---|---|
| humans | 3677 (49%) | 0.62 | 0.21 | 0.16 |
| model, exact probabilities | 4201 (56%) | 0.64 | 0.28 | 0.08 |

### 4. Exploratory: cue weights by acted emotion

| Label | Clips | Humans w_A / w_V | Model (matched) w_A / w_V |
|---|---|---|---|
| Anger | 1271 | 0.54 / 0.51 | 0.55 / 0.74 |
| Disgust | 1270 | 0.43 / 0.66 | 0.39 / 0.79 |
| Fear | 1271 | 0.51 / 0.60 | 0.62 / 0.60 |
| Happy | 1271 | 0.25 / 0.74 | 0.44 / 0.76 |
| Neutral | 1087 | 0.45 / 0.53 | 0.46 / 0.76 |
| Sad | 1271 | 0.45 / 0.62 | 0.45 / 0.66 |

## Conclusions (Qwen2.5-Omni-7B, CREMA-D, 7,441 clips)

1. **Two separate failures.**
   - *Cue weighting* (which cue counts more): humans weight the face ~1.5× the voice. With the standard
     prompt the model weights them equally (1.08×; model − human −0.42 [−0.51, −0.33]). The cue prompt
     ("ignore the words") brings it to human level (1.41×; difference −0.08 [−0.18, 0.02]).
   - *Integration benefit* (more certainty from two cues than from the better one): humans 36% of clips,
     model 10% (standard) and 15% (cue prompt); difference −0.26 / −0.21, intervals far from 0.
     **The prompt fixes the weighting but not the benefit.**
2. In conflicts (voice and face point to different emotions), humans follow the face 62% vs. the voice 21%;
   the model splits 51% / 42% with the standard prompt and 64% / 28% with the cue prompt — consistent with (1).
3. Exploratory: humans weight the face most for Happy (0.74 vs. voice 0.25) and nearly equally for Anger;
   the model's emotion-specific pattern differs (e.g. Fear: model favours the voice).

**For the method:** the target is the integration benefit, which prompting does not reach. A fine-tuning
objective should reward AV answers that are sharper than either single-cue answer when the cues agree,
the way human AV votes are.

Caveat: weights fitted to vote-based distributions are shrunk by sampling noise; human and matched-sampling
model fits share the same noise, so only those two rows are compared.
