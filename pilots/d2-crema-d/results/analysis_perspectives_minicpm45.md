# Extra perspectives: MiniCPM-o 4.5

CREMA-D 600-clip subset unless noted; 95% intervals: cluster bootstrap over actors. 'full' = unmanipulated main run.

## (a) Cue reliability

| Condition | Entropy of the degraded cue | Cue reliance: AV closer to face | w_A | w_V | w_V / w_A | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | A 0.27 [0.24, 0.31] / V 0.74 [0.67, 0.81] | 0.55 [0.51, 0.58] | 0.88 | 0.91 | 1.03 [0.93, 1.16] | -3.98 [-4.18, -3.77] |
| face blur, sigma 2 | V 0.68 [0.62, 0.76] | 0.52 [0.48, 0.56] | 0.91 | 0.92 | 1.01 [0.91, 1.12] | -4.25 [-4.47, -4.04] |
| face blur, sigma 4 | V 0.52 [0.47, 0.58] | 0.54 [0.50, 0.58] | 0.90 | 0.92 | 1.02 [0.94, 1.14] | -4.64 [-4.86, -4.40] |
| face blur, sigma 8 | V 0.37 [0.34, 0.41] | 0.56 [0.52, 0.60] | 0.91 | 0.86 | 0.95 [0.83, 1.10] | -5.28 [-5.52, -5.07] |

Expected for a reliability-weighting observer: reliance moves towards the clean cue as the other is degraded, while the fitted weights on the model's *own* degraded answers stay roughly constant.

## (b) Conflicting cues (face of one clip + voice of another; same actor and sentence)

### conflict (1020 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.17 [0.15, 0.19] | 0.31 [0.28, 0.35] | 0.52 [0.48, 0.55] |
| human rule on people's votes for the two source clips | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] | 0.24 [0.21, 0.28] |
| human rule on the model's own A and V of the source clips | 0.17 [0.14, 0.19] | 0.19 [0.17, 0.21] | 0.64 [0.61, 0.67] |

JSD(model AV, human rule on people's source votes): 0.350 [0.333, 0.369]; JSD(model AV, human rule on the model's own source answers): 0.133 [0.115, 0.152].

### control_same_emotion (200 pairs)

| Who | AV top = voice's emotion | AV top = face's emotion | other |
|---|---|---|---|
| model | 0.23 [0.17, 0.30] | 0.23 [0.17, 0.30] | 0.77 [0.70, 0.83] |
| human rule on people's votes for the two source clips | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] | 0.35 [0.28, 0.42] |
| human rule on the model's own A and V of the source clips | 0.07 [0.03, 0.11] | 0.07 [0.03, 0.11] | 0.93 [0.89, 0.97] |

JSD(model AV, human rule on people's source votes): 0.355 [0.318, 0.391]; JSD(model AV, human rule on the model's own source answers): 0.212 [0.174, 0.251].

Dubbing control: JSD(dubbed same-emotion AV, the face clip's original AV) = 0.120 [0.090, 0.155]; AV top = the emotion: dubbed 0.23 [0.17, 0.30] vs original 0.26 [0.18, 0.33].

Reference, natural (congruent) clips of the subset: JSD(model AV, human rule on its own A and V) = 0.127 [0.110, 0.148].

## (d) Prompt language (Chinese vs English; standard prompt)

## (e) Less evidence (clips cut to their first t seconds; human votes are for the full clips)

| Length | Entropy A | Entropy V | Entropy AV | AV-gain share (vote-matched) | Cue reliance | LL of human AV votes |
|---|---|---|---|---|---|---|
| full | 0.27 [0.24, 0.31] | 0.74 [0.68, 0.81] | 0.61 [0.55, 0.67] | 0.06 [0.04, 0.07] | 0.55 [0.50, 0.58] | -3.98 [-4.19, -3.79] |

People (full clips): AV-gain share 0.31 [0.27, 0.35], cue reliance 0.65 [0.61, 0.68].

