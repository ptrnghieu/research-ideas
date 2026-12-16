# Follow-up analyses of the perception/combination decomposition (bits per AV vote)

## 1. Voice vs face share of the perception part (symmetric split)

| Model | Dataset | perception H − R | voice part | face part | voice share |
|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.47 [0.44, 0.50] | 0.14 [0.13, 0.16] | 0.33 [0.30, 0.35] | 31% |
| MiniCPM-o 4.5 | CREMA-D | 0.56 [0.53, 0.58] | 0.19 [0.18, 0.21] | 0.36 [0.34, 0.38] | 35% |
| MiniCPM-o 2.6 | CREMA-D | 0.63 [0.59, 0.67] | 0.21 [0.19, 0.22] | 0.42 [0.39, 0.45] | 33% |
| Baichuan-Omni-1.5 | CREMA-D | 0.64 [0.60, 0.67] | 0.25 [0.24, 0.26] | 0.39 [0.36, 0.41] | 39% |
| Qwen2.5-Omni | RAVDESS | 1.30 [1.21, 1.38] | 0.44 [0.40, 0.48] | 0.86 [0.78, 0.93] | 34% |
| MiniCPM-o 4.5 | RAVDESS | 1.52 [1.44, 1.59] | 0.57 [0.53, 0.61] | 0.95 [0.89, 1.01] | 37% |
| MiniCPM-o 2.6 | RAVDESS | 1.42 [1.33, 1.50] | 0.52 [0.48, 0.55] | 0.90 [0.83, 0.97] | 36% |
| Baichuan-Omni-1.5 | RAVDESS | 1.65 [1.57, 1.74] | 0.60 [0.57, 0.63] | 1.05 [0.98, 1.13] | 36% |
| Qwen2.5-Omni | EmotionTalk | 0.63 [0.50, 0.77] | 0.24 [0.17, 0.31] | 0.40 [0.31, 0.48] | 37% |
| MiniCPM-o 4.5 | EmotionTalk | 0.66 [0.53, 0.81] | 0.33 [0.26, 0.40] | 0.33 [0.25, 0.42] | 50% |
| MiniCPM-o 2.6 | EmotionTalk | 0.72 [0.60, 0.84] | 0.28 [0.22, 0.34] | 0.44 [0.37, 0.51] | 39% |
| Baichuan-Omni-1.5 | EmotionTalk | 0.86 [0.72, 0.99] | 0.47 [0.39, 0.54] | 0.39 [0.31, 0.47] | 54% |

## 2. Per emotion: perception part H − R (combination part R − M in parentheses)

### CREMA-D

| Model | Anger (n=1271) | Disgust (n=1270) | Fear (n=1271) | Happy (n=1271) | Neutral (n=1087) | Sad (n=1271) |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | 1.05 (-0.08) | 0.49 (+0.09) | 0.39 (+0.06) | 0.32 (+0.14) | 0.19 (+0.20) | 0.35 (+0.10) |
| MiniCPM-o 4.5 | 1.16 (-0.16) | 0.46 (+0.17) | 0.50 (-0.01) | 0.50 (+0.02) | 0.14 (+0.11) | 0.52 (-0.03) |
| MiniCPM-o 2.6 | 1.06 (+0.15) | 0.48 (+0.06) | 0.59 (+0.02) | 0.70 (-0.06) | 0.31 (+0.17) | 0.58 (+0.03) |
| Baichuan-Omni-1.5 | 1.27 (-0.02) | 0.54 (+0.04) | 0.58 (-0.02) | 0.51 (+0.00) | 0.31 (+0.12) | 0.56 (-0.02) |

### RAVDESS

| Model | Neutral (n=96) | Calm (n=192) | Happy (n=192) | Sad (n=192) | Angry (n=192) | Fearful (n=192) | Surprised (n=192) | Disgust (n=192) |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | 0.62 (+0.17) | 0.65 (-0.01) | 0.30 (+0.27) | 0.70 (+0.16) | 1.12 (+0.16) | 0.97 (-0.12) | 3.02 (+0.18) | 2.67 (-0.12) |
| MiniCPM-o 4.5 | 0.55 (+0.05) | 0.86 (-0.04) | 0.41 (+0.07) | 1.23 (+0.01) | 1.70 (-0.19) | 1.46 (-0.23) | 3.03 (-0.32) | 2.41 (+0.10) |
| MiniCPM-o 2.6 | 0.87 (+0.00) | 0.71 (+0.04) | 0.33 (+0.06) | 1.14 (-0.03) | 1.51 (-0.03) | 1.43 (-0.10) | 2.68 (+0.03) | 2.41 (-0.01) |
| Baichuan-Omni-1.5 | 1.30 (-0.05) | 1.08 (-0.05) | 0.46 (+0.36) | 1.16 (+0.02) | 1.77 (+0.10) | 1.66 (-0.11) | 3.28 (-0.13) | 2.31 (+0.22) |

### EmotionTalk

| Model | Angry (n=339) | Disgusted (n=134) | Fearful (n=125) | Happy (n=246) | Neutral (n=801) | Sad (n=123) | Surprised (n=161) |
|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | 0.40 (-0.08) | 1.83 (-1.45) | 2.38 (-1.72) | 0.43 (-0.02) | -0.22 (+0.37) | 2.83 (-2.67) | 1.65 (-1.48) |
| MiniCPM-o 4.5 | 0.60 (-0.27) | 1.82 (-1.63) | 2.25 (-1.61) | 0.41 (-0.17) | -0.14 (+0.18) | 1.86 (-1.57) | 2.01 (-1.69) |
| MiniCPM-o 2.6 | 0.56 (+0.13) | 2.10 (-1.10) | 2.66 (-1.63) | 0.82 (-0.43) | -0.20 (+0.43) | 2.05 (-1.62) | 1.75 (-1.24) |
| Baichuan-Omni-1.5 | 0.91 (+0.01) | 1.93 (-1.22) | 2.74 (-1.91) | 0.58 (-0.23) | -0.17 (+0.37) | 2.92 (-1.89) | 2.42 (-1.77) |

## 3. CREMA-D speaker demographics: perception part H − R by group (95% CI over actors)

Human reference H per group in the last column, to separate a model effect from a difference in how predictable people are for that group.

| Model | Factor | Group | actors | perception H − R | difference vs first group | H |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | Sex | Male | 48 | 0.44 [0.40, 0.49] | — | -1.46 |
| Qwen2.5-Omni | Sex | Female | 43 | 0.50 [0.46, 0.55] | +0.06 [-0.00, +0.12], p=0.0590 | -1.38 |
| Qwen2.5-Omni | AgeGroup | ≤30 | 37 | 0.44 [0.40, 0.48] | — | -1.40 |
| Qwen2.5-Omni | AgeGroup | 31–45 | 31 | 0.49 [0.45, 0.55] | +0.05 [-0.01, +0.12], p=0.1036 | -1.41 |
| Qwen2.5-Omni | AgeGroup | >45 | 23 | 0.49 [0.41, 0.56] | +0.05 [-0.04, +0.13], p=0.2950 | -1.47 |
| Qwen2.5-Omni | Race | Caucasian | 61 | 0.47 [0.43, 0.51] | — | -1.42 |
| Qwen2.5-Omni | Race | African American | 22 | 0.47 [0.42, 0.54] | +0.01 [-0.06, +0.08], p=0.8502 | -1.43 |
| Qwen2.5-Omni | Race | Asian | 7 | 0.49 [0.45, 0.54] | +0.02 [-0.04, +0.08], p=0.4245 | -1.42 |
| MiniCPM-o 4.5 | Sex | Male | 48 | 0.54 [0.51, 0.58] | — | -1.46 |
| MiniCPM-o 4.5 | Sex | Female | 43 | 0.57 [0.54, 0.61] | +0.03 [-0.02, +0.08], p=0.2822 | -1.38 |
| MiniCPM-o 4.5 | AgeGroup | ≤30 | 37 | 0.53 [0.50, 0.57] | — | -1.40 |
| MiniCPM-o 4.5 | AgeGroup | 31–45 | 31 | 0.58 [0.54, 0.62] | +0.05 [-0.01, +0.11], p=0.0817 | -1.41 |
| MiniCPM-o 4.5 | AgeGroup | >45 | 23 | 0.56 [0.50, 0.63] | +0.03 [-0.05, +0.10], p=0.4390 | -1.47 |
| MiniCPM-o 4.5 | Race | Caucasian | 61 | 0.55 [0.51, 0.58] | — | -1.42 |
| MiniCPM-o 4.5 | Race | African American | 22 | 0.59 [0.54, 0.63] | +0.04 [-0.02, +0.10], p=0.1802 | -1.43 |
| MiniCPM-o 4.5 | Race | Asian | 7 | 0.57 [0.54, 0.60] | +0.02 [-0.02, +0.07], p=0.3241 | -1.42 |
| MiniCPM-o 2.6 | Sex | Male | 48 | 0.60 [0.55, 0.65] | — | -1.46 |
| MiniCPM-o 2.6 | Sex | Female | 43 | 0.66 [0.61, 0.71] | +0.05 [-0.02, +0.13], p=0.1372 | -1.38 |
| MiniCPM-o 2.6 | AgeGroup | ≤30 | 37 | 0.58 [0.54, 0.63] | — | -1.40 |
| MiniCPM-o 2.6 | AgeGroup | 31–45 | 31 | 0.66 [0.61, 0.71] | +0.08 [+0.00, +0.15], p=0.0392 | -1.41 |
| MiniCPM-o 2.6 | AgeGroup | >45 | 23 | 0.65 [0.56, 0.75] | +0.07 [-0.03, +0.17], p=0.1941 | -1.47 |
| MiniCPM-o 2.6 | Race | Caucasian | 61 | 0.62 [0.58, 0.67] | — | -1.42 |
| MiniCPM-o 2.6 | Race | African American | 22 | 0.64 [0.57, 0.71] | +0.01 [-0.07, +0.10], p=0.7472 | -1.43 |
| MiniCPM-o 2.6 | Race | Asian | 7 | 0.65 [0.58, 0.73] | +0.03 [-0.06, +0.12], p=0.5203 | -1.42 |
| Baichuan-Omni-1.5 | Sex | Male | 48 | 0.60 [0.56, 0.65] | — | -1.46 |
| Baichuan-Omni-1.5 | Sex | Female | 43 | 0.67 [0.62, 0.72] | +0.07 [+0.01, +0.14], p=0.0338 | -1.38 |
| Baichuan-Omni-1.5 | AgeGroup | ≤30 | 37 | 0.61 [0.56, 0.65] | — | -1.40 |
| Baichuan-Omni-1.5 | AgeGroup | 31–45 | 31 | 0.66 [0.61, 0.71] | +0.05 [-0.02, +0.12], p=0.1494 | -1.41 |
| Baichuan-Omni-1.5 | AgeGroup | >45 | 23 | 0.66 [0.58, 0.74] | +0.05 [-0.04, +0.15], p=0.2718 | -1.47 |
| Baichuan-Omni-1.5 | Race | Caucasian | 61 | 0.64 [0.60, 0.69] | — | -1.42 |
| Baichuan-Omni-1.5 | Race | African American | 22 | 0.62 [0.56, 0.69] | -0.02 [-0.10, +0.06], p=0.6163 | -1.43 |
| Baichuan-Omni-1.5 | Race | Asian | 7 | 0.60 [0.54, 0.67] | -0.04 [-0.12, +0.04], p=0.3343 | -1.42 |

Holm correction over the 20 group differences: smallest adjusted p = 0.6750; differences significant at 0.05 after correction: 0

