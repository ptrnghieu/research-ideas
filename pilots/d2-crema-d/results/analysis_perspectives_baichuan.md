# Extra perspectives: Baichuan-Omni-1.5

CREMA-D 600-clip subset unless noted; 95% intervals: cluster bootstrap over actors. 'full' = unmanipulated main run.

## (a) Cue reliability

| Condition | Entropy of the degraded cue | Cue reliance: AV closer to face | w_A | w_V | w_V / w_A | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | A 1.17 [1.13, 1.21] / V 1.43 [1.37, 1.49] | 0.84 [0.81, 0.87] | 0.33 | 0.88 | 2.64 [2.36, 2.90] | -2.63 [-2.74, -2.52] |
| voice noise, SNR 20 dB | A 1.12 [1.08, 1.15] | 0.84 [0.81, 0.87] | 0.29 | 0.90 | 3.10 [2.69, 3.68] | -2.67 [-2.78, -2.56] |
| voice noise, SNR 10 dB | A 1.17 [1.13, 1.21] | 0.86 [0.83, 0.90] | 0.35 | 0.88 | 2.55 [2.23, 2.98] | -2.63 [-2.74, -2.52] |
| voice noise, SNR 5 dB | A 1.32 [1.27, 1.36] | 0.90 [0.87, 0.92] | 0.33 | 0.89 | 2.65 [2.32, 3.14] | -2.59 [-2.71, -2.48] |
| voice noise, SNR 0 dB | A 1.48 [1.44, 1.52] | 0.95 [0.93, 0.97] | 0.26 | 0.88 | 3.34 [2.85, 4.12] | -2.50 [-2.60, -2.39] |
| face blur, sigma 2 | V 1.35 [1.28, 1.41] | 0.83 [0.80, 0.86] | 0.31 | 0.90 | 2.91 [2.62, 3.20] | -2.85 [-2.99, -2.73] |
| face blur, sigma 4 | V 1.26 [1.19, 1.33] | 0.84 [0.81, 0.87] | 0.31 | 0.91 | 2.92 [2.57, 3.31] | -3.12 [-3.25, -2.98] |
| face blur, sigma 8 | V 1.06 [1.00, 1.12] | 0.82 [0.79, 0.85] | 0.34 | 0.86 | 2.53 [2.29, 2.82] | -3.66 [-3.83, -3.50] |

Expected for a reliability-weighting observer: reliance moves towards the clean cue as the other is degraded, while the fitted weights on the model's *own* degraded answers stay roughly constant.

## (b) Conflicting cues (face of one clip + voice of another; same actor and sentence)

### conflict (1020 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.14 [0.12, 0.16] | 0.38 [0.35, 0.42] | 0.48 [0.44, 0.51] |
| human rule on people's votes for the two source clips | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] | 0.24 [0.21, 0.28] |
| human rule on the model's own A and V of the source clips | 0.15 [0.13, 0.17] | 0.35 [0.31, 0.38] | 0.50 [0.47, 0.54] |

JSD(model AV, human rule on people's source votes): 0.223 [0.212, 0.235]; JSD(model AV, human rule on the model's own source answers): 0.039 [0.036, 0.042].

### control_same_emotion (200 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.23 [0.17, 0.29] | 0.23 [0.17, 0.29] | 0.78 [0.71, 0.83] |
| human rule on people's votes for the two source clips | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] | 0.35 [0.28, 0.42] |
| human rule on the model's own A and V of the source clips | 0.23 [0.17, 0.29] | 0.23 [0.17, 0.29] | 0.77 [0.71, 0.83] |

JSD(model AV, human rule on people's source votes): 0.269 [0.245, 0.294]; JSD(model AV, human rule on the model's own source answers): 0.033 [0.028, 0.038].

Dubbing control: JSD(dubbed same-emotion AV, the face clip's original AV) = 0.008 [0.006, 0.011]; AV top = the emotion: dubbed 0.23 [0.17, 0.29] vs original 0.23 [0.17, 0.29].

Reference, natural (congruent) clips of the subset: JSD(model AV, human rule on its own A and V) = 0.035 [0.032, 0.037].

## (d) Prompt language (Chinese vs English; standard prompt)

## (e) Less evidence (clips cut to their first t seconds; human votes are for the full clips)

| Length | Entropy A | Entropy V | Entropy AV | AV-gain share (vote-matched) | Cue reliance | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | 1.17 [1.13, 1.22] | 1.43 [1.37, 1.49] | 1.39 [1.33, 1.44] | 0.20 [0.19, 0.22] | 0.84 [0.81, 0.87] | -2.63 [-2.74, -2.52] |

People (full clips): AV-gain share 0.31 [0.27, 0.35], cue reliance 0.65 [0.61, 0.68].

