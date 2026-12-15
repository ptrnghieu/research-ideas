# Extra perspectives: Qwen2.5-Omni-7B

CREMA-D 600-clip subset unless noted; 95% intervals: cluster bootstrap over actors. 'full' = unmanipulated main run.

## (a) Cue reliability

| Condition | Entropy of the degraded cue | Cue reliance: AV closer to face | w_A | w_V | w_V / w_A | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | A 0.59 [0.54, 0.63] / V 0.72 [0.67, 0.78] | 0.53 [0.49, 0.57] | 0.49 | 0.51 | 1.03 [0.94, 1.15] | -3.26 [-3.42, -3.09] |
| voice noise, SNR 20 dB | A 0.55 [0.51, 0.60] | 0.61 [0.57, 0.65] | 0.47 | 0.54 | 1.16 [1.04, 1.30] | -3.23 [-3.39, -3.07] |
| voice noise, SNR 10 dB | A 0.66 [0.61, 0.72] | 0.70 [0.66, 0.73] | 0.44 | 0.56 | 1.28 [1.17, 1.37] | -3.18 [-3.33, -3.02] |
| voice noise, SNR 5 dB | A 0.90 [0.83, 0.97] | 0.74 [0.71, 0.78] | 0.40 | 0.56 | 1.41 [1.26, 1.55] | -3.03 [-3.19, -2.89] |
| voice noise, SNR 0 dB | A 1.28 [1.20, 1.35] | 0.69 [0.65, 0.72] | 0.40 | 0.56 | 1.41 [1.30, 1.57] | -2.94 [-3.08, -2.79] |
| face blur, sigma 2 | V 0.68 [0.63, 0.73] | 0.49 [0.45, 0.54] | 0.53 | 0.48 | 0.90 [0.83, 0.98] | -3.40 [-3.56, -3.23] |
| face blur, sigma 4 | V 0.64 [0.59, 0.70] | 0.48 [0.45, 0.53] | 0.59 | 0.47 | 0.80 [0.73, 0.87] | -3.58 [-3.77, -3.40] |
| face blur, sigma 8 | V 0.47 [0.44, 0.50] | 0.49 [0.45, 0.54] | 0.64 | 0.41 | 0.65 [0.58, 0.71] | -3.92 [-4.10, -3.73] |

Expected for a reliability-weighting observer: reliance moves towards the clean cue as the other is degraded, while the fitted weights on the model's *own* degraded answers stay roughly constant.

## (b) Conflicting cues (face of one clip + voice of another; same actor and sentence)

### conflict (1020 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.16 [0.14, 0.19] | 0.33 [0.30, 0.36] | 0.51 [0.47, 0.54] |
| human rule on people's votes for the two source clips | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] | 0.24 [0.21, 0.28] |
| human rule on the model's own A and V of the source clips | 0.15 [0.13, 0.18] | 0.34 [0.31, 0.37] | 0.50 [0.46, 0.54] |

JSD(model AV, human rule on people's source votes): 0.324 [0.308, 0.338]; JSD(model AV, human rule on the model's own source answers): 0.067 [0.060, 0.074].

### control_same_emotion (200 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.34 [0.28, 0.41] | 0.34 [0.28, 0.41] | 0.66 [0.59, 0.72] |
| human rule on people's votes for the two source clips | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] | 0.35 [0.28, 0.42] |
| human rule on the model's own A and V of the source clips | 0.29 [0.23, 0.36] | 0.29 [0.23, 0.36] | 0.70 [0.64, 0.77] |

JSD(model AV, human rule on people's source votes): 0.270 [0.244, 0.299]; JSD(model AV, human rule on the model's own source answers): 0.074 [0.063, 0.087].

Dubbing control: JSD(dubbed same-emotion AV, the face clip's original AV) = 0.070 [0.052, 0.090]; AV top = the emotion: dubbed 0.34 [0.28, 0.41] vs original 0.38 [0.31, 0.45].

Reference, natural (congruent) clips of the subset: JSD(model AV, human rule on its own A and V) = 0.058 [0.051, 0.064].

## (d) Prompt language (Chinese vs English; standard prompt)

## (e) Less evidence (clips cut to their first t seconds; human votes are for the full clips)

| Length | Entropy A | Entropy V | Entropy AV | AV-gain share (vote-matched) | Cue reliance | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | 0.59 [0.54, 0.63] | 0.72 [0.67, 0.77] | 0.89 [0.84, 0.94] | 0.08 [0.07, 0.09] | 0.53 [0.49, 0.56] | -3.26 [-3.43, -3.09] |

People (full clips): AV-gain share 0.31 [0.27, 0.35], cue reliance 0.65 [0.61, 0.68].

