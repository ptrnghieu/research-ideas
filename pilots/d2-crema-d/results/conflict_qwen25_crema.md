# Conflicting cues: Qwen2.5-Omni, crema

Share of pairs whose AV top emotion is the face's (or voice's) emotion. 95% intervals: cluster bootstrap over actors.

## conflict (1020 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.16 [0.14, 0.19] | 0.33 [0.30, 0.36] |
| human rule on the model's own | 0.15 [0.13, 0.18] | 0.34 [0.31, 0.37] |
| human rule on people's votes | 0.15 [0.13, 0.17] | 0.61 [0.57, 0.65] |

## control_same_emotion (200 pairs)

| Who | voice's emotion wins | face's emotion wins |
|---|---|---|
| model | 0.34 [0.28, 0.42] | 0.34 [0.28, 0.42] |
| human rule on the model's own | 0.29 [0.24, 0.36] | 0.29 [0.24, 0.36] |
| human rule on people's votes | 0.65 [0.58, 0.72] | 0.65 [0.58, 0.72] |

P1a (|model − rule on own cues| face share ≤ 0.06): 0.012 -> MET
P1b (rule on people − model ≥ 0.15): 0.277 -> MET
