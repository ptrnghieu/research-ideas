# Conflicting cues: minicpm45, ravdess

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1008 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.14 [0.13, 0.16] | 0.27 [0.24, 0.31] |
| human rule on the model's own | 0.13 [0.12, 0.14] | 0.22 [0.19, 0.25] |
| human rule on people's votes | 0.13 [0.10, 0.15] | 0.69 [0.65, 0.73] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.26 [0.22, 0.29] | 0.26 [0.22, 0.29] |
| human rule on the model's own | 0.22 [0.18, 0.26] | 0.22 [0.18, 0.26] |
| human rule on people's votes | 0.90 [0.85, 0.94] | 0.90 [0.85, 0.94] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.053 -> MET
P1b (rule on people − model ≥ 0.15): 0.420 -> MET
