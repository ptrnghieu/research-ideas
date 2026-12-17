# Conflicting cues: minicpm26, ravdess

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1008 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.12 [0.10, 0.13] | 0.19 [0.17, 0.22] |
| human rule on the model's own | 0.15 [0.12, 0.17] | 0.21 [0.19, 0.24] |
| human rule on people's votes | 0.13 [0.10, 0.15] | 0.69 [0.65, 0.73] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.18 [0.14, 0.23] | 0.18 [0.14, 0.23] |
| human rule on the model's own | 0.22 [0.17, 0.27] | 0.22 [0.17, 0.27] |
| human rule on people's votes | 0.90 [0.85, 0.94] | 0.90 [0.85, 0.94] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.020 -> MET
P1b (rule on people − model ≥ 0.15): 0.498 -> MET
