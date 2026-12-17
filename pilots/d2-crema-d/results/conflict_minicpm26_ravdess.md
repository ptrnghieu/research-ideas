# Conflicting cues: minicpm26, ravdess

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1008 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.12 [0.10, 0.13] | 0.19 [0.17, 0.22] |
| human rule on the model's own | 0.15 [0.12, 0.17] | 0.21 [0.19, 0.24] |
| human rule on people's votes | 0.13 [0.10, 0.15] | 0.69 [0.65, 0.73] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.83 [0.77, 0.88] | 0.69 [0.61, 0.76] | 0.09 [0.07, 0.12] |
| people's votes | 0.22 [0.18, 0.27] | 0.16 [0.11, 0.20] | 0.55 [0.52, 0.58] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.18 [0.14, 0.23] | 0.18 [0.14, 0.23] |
| human rule on the model's own | 0.22 [0.17, 0.27] | 0.22 [0.17, 0.27] |
| human rule on people's votes | 0.90 [0.85, 0.94] | 0.90 [0.85, 0.94] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.85 [0.80, 0.90] | 0.74 [0.66, 0.82] | 0.08 [0.06, 0.10] |
| people's votes | 0.21 [0.17, 0.26] | 0.15 [0.12, 0.18] | 0.60 [0.57, 0.64] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.020 -> MET
P1b (rule on people − model ≥ 0.15): 0.498 -> MET
