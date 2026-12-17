# Conflicting cues: baichuan, crema

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1020 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.14 [0.12, 0.16] | 0.38 [0.35, 0.42] |
| human rule on the model's own | 0.15 [0.13, 0.17] | 0.35 [0.31, 0.38] |
| human rule on people's votes | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.86 [0.84, 0.89] | 0.59 [0.55, 0.64] | 0.04 [0.04, 0.04] |
| people's votes | 0.51 [0.47, 0.55] | 0.31 [0.27, 0.35] | 0.22 [0.21, 0.24] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.23 [0.17, 0.29] | 0.23 [0.17, 0.29] |
| human rule on the model's own | 0.23 [0.17, 0.29] | 0.23 [0.17, 0.29] |
| human rule on people's votes | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.85 [0.79, 0.90] | 0.63 [0.55, 0.71] | 0.03 [0.03, 0.04] |
| people's votes | 0.43 [0.36, 0.51] | 0.34 [0.26, 0.41] | 0.27 [0.24, 0.30] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.038 -> MET
P1b (rule on people − model ≥ 0.15): 0.224 -> MET
