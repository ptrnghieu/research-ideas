# Conflicting cues: qwen25, crema

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1020 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.16 [0.14, 0.19] | 0.33 [0.30, 0.36] |
| human rule on the model's own | 0.15 [0.13, 0.18] | 0.34 [0.31, 0.37] |
| human rule on people's votes | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.85 [0.82, 0.88] | 0.60 [0.56, 0.65] | 0.07 [0.06, 0.07] |
| people's votes | 0.46 [0.43, 0.50] | 0.30 [0.27, 0.34] | 0.32 [0.31, 0.34] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.34 [0.28, 0.42] | 0.34 [0.28, 0.42] |
| human rule on the model's own | 0.29 [0.24, 0.36] | 0.29 [0.24, 0.36] |
| human rule on people's votes | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.86 [0.81, 0.91] | 0.69 [0.60, 0.77] | 0.07 [0.06, 0.09] |
| people's votes | 0.52 [0.44, 0.60] | 0.40 [0.32, 0.47] | 0.27 [0.25, 0.30] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.012 -> MET
P1b (rule on people − model ≥ 0.15): 0.277 -> MET
