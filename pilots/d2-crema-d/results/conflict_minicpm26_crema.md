# Conflicting cues: minicpm26, crema

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1020 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.16 [0.14, 0.19] | 0.18 [0.16, 0.20] |
| human rule on the model's own | 0.17 [0.15, 0.19] | 0.17 [0.15, 0.19] |
| human rule on people's votes | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.99 [0.98, 0.99] | 0.99 [0.97, 0.99] | 0.01 [0.01, 0.02] |
| people's votes | 0.33 [0.29, 0.37] | 0.32 [0.28, 0.36] | 0.54 [0.52, 0.56] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.04 [0.01, 0.07] | 0.04 [0.01, 0.07] |
| human rule on the model's own | 0.01 [0.00, 0.02] | 0.01 [0.00, 0.02] |
| human rule on people's votes | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.96 [0.93, 0.99] | 0.96 [0.93, 0.99] | 0.03 [0.02, 0.05] |
| people's votes | 0.27 [0.20, 0.33] | 0.23 [0.17, 0.29] | 0.57 [0.53, 0.62] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.013 -> MET
P1b (rule on people − model ≥ 0.15): 0.427 -> MET
