# Does the combination analysis depend on the rule? (standard prompt)

JSD in bits; rule parameters fitted on human votes with 5-fold cross-fitting over actors (CREMA-D) or dialogues (EmotionTalk); model side uses vote-matched samples (5 draws). 95% intervals: cluster bootstrap.

## Qwen2.5-Omni, CREMA-D (7441 clips, 91 actors)

AV-gain share: humans 0.36 [0.35, 0.37]; model actual 0.09 [0.09, 0.10].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.127 [0.124, 0.129] | 0.134 [0.129, 0.139] | 0.008 [0.001, 0.014] | 0.04 [0.04, 0.05] |
| product (ideal observer) | 0.137 [0.133, 0.141] | 0.114 [0.109, 0.119] | -0.022 [-0.030, -0.015] | 0.12 [0.11, 0.13] |
| averaging (fitted) | 0.173 [0.170, 0.175] | 0.172 [0.167, 0.176] | -0.001 [-0.005, 0.004] | 0.01 [0.01, 0.01] |
| more confident cue | 0.176 [0.172, 0.179] | 0.191 [0.184, 0.198] | 0.015 [0.008, 0.022] | 0.04 [0.03, 0.04] |
| voice only | 0.264 [0.258, 0.271] | 0.228 [0.220, 0.237] | -0.036 [-0.044, -0.028] | 0.03 [0.02, 0.03] |
| face only | 0.175 [0.172, 0.178] | 0.201 [0.194, 0.208] | 0.026 [0.018, 0.033] | 0.02 [0.02, 0.03] |

## MiniCPM-o 4.5, CREMA-D (7441 clips, 91 actors)

AV-gain share: humans 0.36 [0.35, 0.37]; model actual 0.06 [0.05, 0.07].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.127 [0.124, 0.129] | 0.144 [0.135, 0.154] | 0.018 [0.007, 0.028] | 0.03 [0.02, 0.03] |
| product (ideal observer) | 0.137 [0.133, 0.140] | 0.169 [0.154, 0.185] | 0.032 [0.015, 0.049] | 0.09 [0.08, 0.10] |
| averaging (fitted) | 0.173 [0.170, 0.175] | 0.178 [0.172, 0.185] | 0.005 [-0.001, 0.012] | 0.01 [0.01, 0.01] |
| more confident cue | 0.176 [0.173, 0.179] | 0.225 [0.212, 0.238] | 0.049 [0.035, 0.063] | 0.02 [0.02, 0.02] |
| voice only | 0.264 [0.258, 0.270] | 0.235 [0.220, 0.249] | -0.029 [-0.043, -0.016] | 0.02 [0.01, 0.02] |
| face only | 0.175 [0.172, 0.178] | 0.179 [0.173, 0.186] | 0.004 [-0.002, 0.011] | 0.01 [0.01, 0.01] |

## Qwen2.5-Omni, EmotionTalk (1929 clips, 84 dialogues)

AV-gain share: humans 0.08 [0.07, 0.10]; model actual 0.08 [0.07, 0.09].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.239 [0.223, 0.256] | 0.261 [0.246, 0.276] | 0.021 [0.003, 0.040] | 0.04 [0.04, 0.04] |
| product (ideal observer) | 0.224 [0.206, 0.242] | 0.244 [0.229, 0.260] | 0.020 [0.002, 0.041] | 0.06 [0.05, 0.06] |
| averaging (fitted) | 0.323 [0.312, 0.334] | 0.302 [0.294, 0.309] | -0.022 [-0.033, -0.010] | 0.01 [0.01, 0.01] |
| more confident cue | 0.327 [0.314, 0.340] | 0.313 [0.303, 0.324] | -0.014 [-0.028, 0.002] | 0.02 [0.01, 0.02] |
| voice only | 0.336 [0.323, 0.348] | 0.294 [0.289, 0.300] | -0.041 [-0.053, -0.029] | 0.01 [0.01, 0.01] |
| face only | 0.364 [0.349, 0.381] | 0.410 [0.387, 0.434] | 0.045 [0.019, 0.073] | 0.01 [0.01, 0.01] |

## MiniCPM-o 4.5, EmotionTalk (1929 clips, 84 dialogues)

AV-gain share: humans 0.08 [0.07, 0.10]; model actual 0.13 [0.12, 0.15].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.239 [0.222, 0.257] | 0.371 [0.342, 0.404] | 0.132 [0.104, 0.166] | 0.06 [0.05, 0.06] |
| product (ideal observer) | 0.224 [0.204, 0.244] | 0.362 [0.332, 0.396] | 0.138 [0.109, 0.173] | 0.08 [0.07, 0.09] |
| averaging (fitted) | 0.323 [0.312, 0.335] | 0.401 [0.383, 0.423] | 0.078 [0.059, 0.101] | 0.01 [0.01, 0.02] |
| more confident cue | 0.327 [0.313, 0.342] | 0.407 [0.385, 0.431] | 0.080 [0.056, 0.108] | 0.02 [0.02, 0.02] |
| voice only | 0.336 [0.323, 0.349] | 0.451 [0.431, 0.474] | 0.116 [0.094, 0.141] | 0.02 [0.01, 0.02] |
| face only | 0.364 [0.348, 0.381] | 0.377 [0.357, 0.399] | 0.012 [-0.011, 0.038] | 0.02 [0.01, 0.02] |

## Which rule describes people best? (lower = better; humans: JSD to rule)

| Rule | CREMA-D | EmotionTalk |
|---|---|---|
| log-linear (fitted; main) | 0.127 | 0.239 |
| product (ideal observer) | 0.137 | 0.224 |
| averaging (fitted) | 0.173 | 0.323 |
| more confident cue | 0.176 | 0.327 |
| voice only | 0.264 | 0.336 |
| face only | 0.175 | 0.364 |

## Reading
- **People combine multiplicatively.** The rules that describe human AV votes best are log-linear pooling (CREMA-D) and
  the product rule (EmotionTalk); averaging and "trust the more confident cue" fit people clearly worse. This supports
  the main rule choice.
- **CREMA-D, combination near-human given the model's own cues, under either multiplicative rule:** excess Qwen 0.008 /
  −0.022, MiniCPM 0.018 / 0.032 bits, against a human floor of ~0.13.
- **The missing AV gain comes from the single-cue answers under every rule:** applying any rule to the model's own A and V
  gives an AV-gain share of 0.01–0.12, vs 0.36 for people.
- **EmotionTalk:** Qwen's excess stays small (~0.02) under both multiplicative rules; **MiniCPM's non-human combination is
  robust to the rule** (excess 0.13–0.14), and its AV answer is described best by simply copying its face-only answer
  (excess 0.01), which matches its heavy face weighting.
- In conversation, people themselves rarely become more certain with voice + face (gain share 0.08 vs 0.36 on CREMA-D).
