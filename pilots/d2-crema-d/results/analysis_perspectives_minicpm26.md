# Extra perspectives: minicpm26

CREMA-D 600-clip subset unless noted; 95% intervals: cluster bootstrap over actors. 'full' = unmanipulated main run.

## (a) Cue reliability

| Condition | Entropy of the degraded cue | Cue reliance: AV closer to face | w_A | w_V | w_V / w_A | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | A 0.31 [0.28, 0.34] / V 0.11 [0.09, 0.13] | 0.99 [0.98, 0.99] | 0.16 | 0.92 | 5.66 [4.06, 9.64] | -6.19 [-6.39, -6.00] |
| voice noise, SNR 20 dB | A 0.35 [0.32, 0.38] | 0.97 [0.96, 0.99] | 0.20 | 0.89 | 4.51 [2.97, 9.42] | -6.25 [-6.44, -6.05] |
| voice noise, SNR 10 dB | A 0.46 [0.42, 0.50] | 0.97 [0.96, 0.98] | 0.14 | 0.91 | 6.71 [4.53, 12.40] | -6.25 [-6.43, -6.06] |
| voice noise, SNR 5 dB | A 0.59 [0.55, 0.63] | 0.97 [0.96, 0.99] | 0.13 | 0.91 | 6.87 [4.46, 14.60] | -6.18 [-6.38, -6.00] |
| voice noise, SNR 0 dB | A 0.74 [0.70, 0.78] | 0.97 [0.96, 0.99] | 0.15 | 0.86 | 5.60 [3.10, 13.24] | -6.05 [-6.23, -5.86] |
| face blur, sigma 2 | V 0.10 [0.08, 0.12] | 0.98 [0.97, 0.99] | 0.26 | 0.89 | 3.36 [2.33, 5.64] | -6.20 [-6.38, -6.01] |
| face blur, sigma 4 | V 0.13 [0.11, 0.16] | 0.96 [0.95, 0.98] | 0.32 | 0.87 | 2.67 [1.96, 3.97] | -6.06 [-6.26, -5.87] |
| face blur, sigma 8 | V 0.16 [0.12, 0.19] | 0.96 [0.94, 0.97] | 0.36 | 0.88 | 2.41 [1.82, 3.97] | -6.14 [-6.35, -5.91] |

Expected for a reliability-weighting observer: reliance moves towards the clean cue as the other is degraded, while the fitted weights on the model's *own* degraded answers stay roughly constant.

## (b) Conflicting cues (face of one clip + voice of another; same actor and sentence)

### conflict (1020 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.16 [0.14, 0.19] | 0.18 [0.16, 0.20] | 0.66 [0.62, 0.68] |
| human rule on people's votes for the two source clips | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] | 0.24 [0.21, 0.28] |
| human rule on the model's own A and V of the source clips | 0.17 [0.15, 0.19] | 0.17 [0.15, 0.19] | 0.67 [0.64, 0.69] |

JSD(model AV, human rule on people's source votes): 0.541 [0.522, 0.562]; JSD(model AV, human rule on the model's own source answers): 0.013 [0.009, 0.016].

### control_same_emotion (200 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.04 [0.01, 0.08] | 0.04 [0.01, 0.08] | 0.96 [0.92, 0.99] |
| human rule on people's votes for the two source clips | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] | 0.35 [0.28, 0.42] |
| human rule on the model's own A and V of the source clips | 0.01 [0.00, 0.02] | 0.01 [0.00, 0.02] | 0.99 [0.98, 1.00] |

JSD(model AV, human rule on people's source votes): 0.573 [0.532, 0.615]; JSD(model AV, human rule on the model's own source answers): 0.032 [0.019, 0.048].

Dubbing control: JSD(dubbed same-emotion AV, the face clip's original AV) = 0.004 [0.002, 0.005]; AV top = the emotion: dubbed 0.04 [0.01, 0.08] vs original 0.04 [0.01, 0.07].

Reference, natural (congruent) clips of the subset: JSD(model AV, human rule on its own A and V) = 0.013 [0.010, 0.018].

## (d) Prompt language (Chinese vs English; standard prompt)

## (e) Less evidence (clips cut to their first t seconds; human votes are for the full clips)

| Length | Entropy A | Entropy V | Entropy AV | AV-gain share (vote-matched) | Cue reliance | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | 0.31 [0.28, 0.34] | 0.11 [0.09, 0.13] | 0.14 [0.12, 0.16] | 0.02 [0.02, 0.03] | 0.99 [0.98, 1.00] | -6.19 [-6.38, -6.00] |

People (full clips): AV-gain share 0.31 [0.27, 0.35], cue reliance 0.65 [0.61, 0.68].

