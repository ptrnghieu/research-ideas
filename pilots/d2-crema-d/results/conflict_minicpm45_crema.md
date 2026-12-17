# Conflicting cues: minicpm45, crema

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1020 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.17 [0.15, 0.19] | 0.31 [0.28, 0.35] |
| human rule on the model's own | 0.17 [0.15, 0.19] | 0.19 [0.17, 0.21] |
| human rule on people's votes | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.78 [0.74, 0.81] | 0.74 [0.70, 0.78] | 0.13 [0.11, 0.15] |
| people's votes | 0.47 [0.44, 0.51] | 0.31 [0.28, 0.35] | 0.35 [0.33, 0.37] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.23 [0.17, 0.30] | 0.23 [0.17, 0.30] |
| human rule on the model's own | 0.07 [0.03, 0.11] | 0.07 [0.03, 0.11] |
| human rule on people's votes | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.63 [0.56, 0.70] | 0.59 [0.51, 0.67] | 0.21 [0.17, 0.25] |
| people's votes | 0.45 [0.38, 0.52] | 0.34 [0.27, 0.42] | 0.35 [0.32, 0.39] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.125 -> NOT MET
P1b (rule on people − model ≥ 0.15): 0.294 -> MET
