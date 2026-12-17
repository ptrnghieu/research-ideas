# Conflicting cues: baichuan, ravdess

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1008 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.10 [0.08, 0.12] | 0.29 [0.26, 0.32] |
| human rule on the model's own | 0.12 [0.10, 0.13] | 0.24 [0.21, 0.26] |
| human rule on people's votes | 0.13 [0.10, 0.15] | 0.69 [0.65, 0.73] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.78 [0.73, 0.82] | 0.46 [0.38, 0.54] | 0.09 [0.08, 0.10] |
| people's votes | 0.35 [0.30, 0.39] | 0.16 [0.13, 0.20] | 0.35 [0.32, 0.37] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.27 [0.22, 0.32] | 0.27 [0.22, 0.32] |
| human rule on the model's own | 0.24 [0.20, 0.28] | 0.24 [0.20, 0.28] |
| human rule on people's votes | 0.90 [0.85, 0.94] | 0.90 [0.85, 0.94] |

Per-pair agreement of the model's top emotion with the rule's top emotion (and mean Jensen-Shannon divergence, bits) — shuffled = the rule's predictions permuted across pairs of the same actor:

| Rule applied to | Same top emotion | Same top, shuffled pairs | JSD to model |
|---|---|---|---|
| the model's own cues | 0.75 [0.70, 0.80] | 0.49 [0.40, 0.58] | 0.10 [0.08, 0.11] |
| people's votes | 0.30 [0.24, 0.36] | 0.18 [0.13, 0.23] | 0.43 [0.40, 0.46] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.052 -> MET
P1b (rule on people − model ≥ 0.15): 0.404 -> MET
