# Does the combination analysis depend on the rule? (standard prompt)

JSD in bits; rule parameters fitted on human votes with 5-fold cross-fitting over actors (CREMA-D) or dialogues (EmotionTalk); model side uses vote-matched samples (5 draws). 95% intervals: cluster bootstrap.

## Qwen2.5-Omni, RAVDESS (1440 clips, 24 actors)

AV-gain share: humans 0.39 [0.36, 0.43]; model actual 0.12 [0.10, 0.14].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.101 [0.094, 0.108] | 0.211 [0.202, 0.221] | 0.111 [0.099, 0.122] | 0.11 [0.10, 0.13] |
| product (ideal observer) | 0.107 [0.099, 0.116] | 0.223 [0.215, 0.232] | 0.116 [0.103, 0.128] | 0.20 [0.17, 0.23] |
| averaging (fitted) | 0.209 [0.203, 0.216] | 0.240 [0.231, 0.250] | 0.030 [0.020, 0.040] | 0.02 [0.02, 0.03] |
| more confident cue | 0.194 [0.188, 0.202] | 0.261 [0.253, 0.270] | 0.067 [0.055, 0.078] | 0.05 [0.04, 0.06] |
| voice only | 0.281 [0.266, 0.296] | 0.335 [0.321, 0.350] | 0.054 [0.032, 0.079] | 0.04 [0.03, 0.04] |
| face only | 0.208 [0.200, 0.218] | 0.262 [0.251, 0.274] | 0.054 [0.042, 0.066] | 0.03 [0.03, 0.04] |

## MiniCPM-o 4.5, RAVDESS (1440 clips, 24 actors)

AV-gain share: humans 0.39 [0.36, 0.43]; model actual 0.20 [0.18, 0.23].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.101 [0.094, 0.108] | 0.200 [0.187, 0.212] | 0.100 [0.080, 0.117] | 0.11 [0.09, 0.12] |
| product (ideal observer) | 0.107 [0.098, 0.116] | 0.242 [0.221, 0.261] | 0.135 [0.108, 0.161] | 0.16 [0.14, 0.19] |
| averaging (fitted) | 0.209 [0.203, 0.216] | 0.258 [0.249, 0.266] | 0.049 [0.035, 0.062] | 0.03 [0.02, 0.03] |
| more confident cue | 0.194 [0.188, 0.202] | 0.319 [0.297, 0.340] | 0.124 [0.099, 0.149] | 0.05 [0.04, 0.06] |
| voice only | 0.281 [0.265, 0.297] | 0.409 [0.382, 0.435] | 0.129 [0.093, 0.161] | 0.04 [0.03, 0.04] |
| face only | 0.208 [0.199, 0.217] | 0.255 [0.246, 0.264] | 0.047 [0.032, 0.062] | 0.04 [0.03, 0.04] |

## Baichuan-Omni-1.5, RAVDESS (1440 clips, 24 actors)

AV-gain share: humans 0.39 [0.36, 0.43]; model actual 0.16 [0.15, 0.18].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.101 [0.092, 0.108] | 0.197 [0.187, 0.207] | 0.096 [0.082, 0.112] | 0.12 [0.11, 0.14] |
| product (ideal observer) | 0.107 [0.096, 0.116] | 0.251 [0.237, 0.268] | 0.144 [0.122, 0.168] | 0.25 [0.22, 0.28] |
| averaging (fitted) | 0.209 [0.202, 0.216] | 0.210 [0.205, 0.214] | 0.000 [-0.009, 0.009] | 0.02 [0.02, 0.03] |
| more confident cue | 0.194 [0.187, 0.202] | 0.327 [0.308, 0.348] | 0.133 [0.110, 0.156] | 0.07 [0.06, 0.07] |
| voice only | 0.281 [0.265, 0.299] | 0.418 [0.389, 0.447] | 0.138 [0.101, 0.174] | 0.05 [0.05, 0.06] |
| face only | 0.208 [0.198, 0.218] | 0.203 [0.198, 0.207] | -0.005 [-0.016, 0.005] | 0.04 [0.03, 0.04] |

## MiniCPM-o 2.6, RAVDESS (1440 clips, 24 actors)

AV-gain share: humans 0.39 [0.36, 0.43]; model actual 0.19 [0.17, 0.21].

| Rule | Humans: JSD to rule (fit to people) | Model: JSD to rule | Excess (model − humans) | AV-gain share if the rule is applied to the model's A, V |
|---|---|---|---|---|
| log-linear (fitted; main) | 0.101 [0.093, 0.108] | 0.225 [0.214, 0.235] | 0.125 [0.110, 0.139] | 0.08 [0.07, 0.09] |
| product (ideal observer) | 0.107 [0.098, 0.117] | 0.199 [0.189, 0.208] | 0.092 [0.074, 0.107] | 0.12 [0.10, 0.14] |
| averaging (fitted) | 0.209 [0.203, 0.216] | 0.207 [0.204, 0.212] | -0.002 [-0.010, 0.006] | 0.01 [0.01, 0.02] |
| more confident cue | 0.194 [0.188, 0.202] | 0.279 [0.265, 0.292] | 0.084 [0.066, 0.101] | 0.04 [0.03, 0.04] |
| voice only | 0.281 [0.265, 0.297] | 0.517 [0.500, 0.534] | 0.237 [0.213, 0.259] | 0.02 [0.01, 0.02] |
| face only | 0.208 [0.199, 0.218] | 0.180 [0.174, 0.186] | -0.028 [-0.040, -0.018] | 0.03 [0.02, 0.03] |

## Which rule describes people best? (lower = better; humans: JSD to rule)

| Rule | CREMA-D | EmotionTalk |
|---|---|---|
| log-linear (fitted; main) | — | — |
| product (ideal observer) | — | — |
| averaging (fitted) | — | — |
| more confident cue | — | — |
| voice only | — | — |
| face only | — | — |

