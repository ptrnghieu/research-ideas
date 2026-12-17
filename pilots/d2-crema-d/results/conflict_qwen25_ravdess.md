# Conflicting cues: qwen25, ravdess

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1008 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.18 [0.15, 0.20] | 0.28 [0.25, 0.31] |
| human rule on the model's own | 0.14 [0.13, 0.15] | 0.28 [0.25, 0.31] |
| human rule on people's votes | 0.13 [0.10, 0.15] | 0.69 [0.65, 0.73] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.75 [0.70, 0.80] | 0.38 [0.31, 0.46] | 0.15 [0.14, 0.17] |
| people's votes | 0.31 [0.28, 0.35] | 0.16 [0.13, 0.19] | 0.32 [0.30, 0.34] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.38 [0.31, 0.45] | 0.38 [0.31, 0.45] |
| human rule on the model's own | 0.32 [0.26, 0.38] | 0.32 [0.26, 0.38] |
| human rule on people's votes | 0.90 [0.85, 0.94] | 0.90 [0.85, 0.94] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.81 [0.75, 0.86] | 0.39 [0.32, 0.46] | 0.13 [0.11, 0.14] |
| people's votes | 0.39 [0.33, 0.45] | 0.17 [0.14, 0.21] | 0.36 [0.32, 0.38] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.001 -> MET
P1b (rule on people − model ≥ 0.15): 0.414 -> MET
