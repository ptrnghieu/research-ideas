# Follow-up analyses of the perception/combination decomposition (bits per AV vote)

## 1. Voice vs face share of the perception part (symmetric split)

| Model | Dataset | perception H − R | voice part | face part | voice share |
|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 2.59 [2.49, 2.71] | 0.82 [0.77, 0.87] | 1.78 [1.69, 1.86] | 32% |
| MiniCPM-o 4.5 | CREMA-D | 4.01 [3.90, 4.11] | 1.59 [1.53, 1.64] | 2.42 [2.33, 2.51] | 40% |
| MiniCPM-o 2.6 | CREMA-D | 5.48 [5.33, 5.63] | 1.04 [1.00, 1.09] | 4.44 [4.30, 4.58] | 19% |
| Baichuan-Omni-1.5 | CREMA-D | 1.86 [1.76, 1.95] | 0.79 [0.76, 0.83] | 1.06 [1.00, 1.13] | 43% |
| Qwen2.5-Omni | RAVDESS | 3.44 [3.27, 3.62] | 0.73 [0.66, 0.80] | 2.71 [2.54, 2.88] | 21% |
| MiniCPM-o 4.5 | RAVDESS | 4.77 [4.52, 5.02] | 1.74 [1.61, 1.88] | 3.03 [2.83, 3.23] | 37% |
| MiniCPM-o 2.6 | RAVDESS | 4.55 [4.29, 4.80] | 1.30 [1.18, 1.41] | 3.25 [3.00, 3.52] | 29% |
| Baichuan-Omni-1.5 | RAVDESS | 3.73 [3.56, 3.91] | 1.38 [1.32, 1.44] | 2.35 [2.21, 2.49] | 37% |
| Qwen2.5-Omni | EmotionTalk | 1.27 [1.08, 1.47] | 0.13 [0.05, 0.22] | 1.14 [0.96, 1.32] | 10% |
| MiniCPM-o 4.5 | EmotionTalk | 2.38 [1.98, 2.79] | 1.00 [0.81, 1.19] | 1.39 [1.17, 1.62] | 42% |
| MiniCPM-o 2.6 | EmotionTalk | 2.54 [2.22, 2.85] | 0.20 [0.14, 0.26] | 2.33 [2.02, 2.63] | 8% |
| Baichuan-Omni-1.5 | EmotionTalk | 0.87 [0.69, 1.04] | 0.48 [0.40, 0.56] | 0.38 [0.28, 0.49] | 56% |

## 2. Per emotion: perception part H − R (combination part R − M in parentheses)

### CREMA-D

| Model | Anger (n=1271) | Disgust (n=1270) | Fear (n=1271) | Happy (n=1271) | Neutral (n=1087) | Sad (n=1271) |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | 5.22 (-1.70) | 2.34 (-0.55) | 3.63 (-1.06) | 0.58 (-0.08) | 0.82 (-0.25) | 2.72 (-0.81) |
| MiniCPM-o 4.5 | 6.65 (-2.79) | 5.27 (-2.51) | 4.81 (-1.72) | 2.26 (-1.07) | 0.90 (-0.08) | 3.68 (-0.78) |
| MiniCPM-o 2.6 | 7.48 (-0.34) | 6.56 (-1.72) | 6.20 (-0.37) | 6.78 (-1.98) | 0.92 (-0.03) | 4.27 (-0.18) |
| Baichuan-Omni-1.5 | 3.79 (-1.29) | 1.55 (-0.49) | 2.74 (-0.94) | 0.37 (-0.12) | 0.41 (-0.19) | 2.07 (-0.72) |

### RAVDESS

| Model | Neutral (n=96) | Calm (n=192) | Happy (n=192) | Sad (n=192) | Angry (n=192) | Fearful (n=192) | Surprised (n=192) | Disgust (n=192) |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | 0.34 (-0.28) | 1.30 (-0.60) | 0.65 (+0.07) | 1.67 (-1.05) | 2.57 (-1.64) | 5.17 (-3.45) | 8.32 (-1.68) | 5.98 (-1.93) |
| MiniCPM-o 4.5 | 1.29 (-0.40) | 3.74 (-1.88) | 0.79 (-0.28) | 4.43 (-1.10) | 5.27 (-2.15) | 4.98 (-1.89) | 7.97 (-1.02) | 7.95 (-1.00) |
| MiniCPM-o 2.6 | 1.44 (-0.25) | 4.61 (-1.51) | 1.96 (-0.75) | 4.85 (-1.37) | 5.45 (-0.01) | 6.32 (-1.28) | 1.65 (+2.47) | 8.56 (-1.70) |
| Baichuan-Omni-1.5 | 0.68 (-0.43) | 2.32 (-1.11) | 0.55 (-0.16) | 2.58 (-1.54) | 4.39 (-0.76) | 4.70 (-2.16) | 6.42 (+0.11) | 6.67 (-0.92) |

### EmotionTalk

| Model | Angry (n=339) | Disgusted (n=134) | Fearful (n=125) | Happy (n=246) | Neutral (n=801) | Sad (n=123) | Surprised (n=161) |
|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | 2.30 (-2.15) | 2.99 (-1.75) | 3.99 (-1.93) | 0.10 (-0.15) | -0.11 (+0.53) | 1.72 (-1.85) | 3.83 (-2.28) |
| MiniCPM-o 4.5 | 6.37 (-5.99) | 5.93 (-4.39) | 5.87 (-3.55) | 0.85 (-0.64) | -0.15 (+0.60) | 2.38 (-2.80) | 3.30 (-1.71) |
| MiniCPM-o 2.6 | 5.46 (-0.77) | 4.75 (-1.27) | 5.66 (-1.78) | 3.64 (-1.58) | -0.18 (-0.03) | 4.35 (-2.41) | 2.60 (-1.98) |
| Baichuan-Omni-1.5 | 2.42 (-0.78) | 1.05 (-0.40) | 2.22 (-1.30) | 0.16 (-0.27) | -0.08 (+0.20) | 1.91 (-0.95) | 1.40 (-0.55) |

## 3. CREMA-D speaker demographics: perception part H − R by group (95% CI over actors)

Human reference H per group in the last column, to separate a model effect from a difference in how predictable people are for that group.

| Model | Factor | Group | actors | perception H − R | difference vs first group | H |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | Sex | Male | 48 | 2.63 [2.49, 2.78] | — | -1.46 |
| Qwen2.5-Omni | Sex | Female | 43 | 2.55 [2.39, 2.72] | -0.08 [-0.30, +0.14], p=0.4727 | -1.38 |
| Qwen2.5-Omni | AgeGroup | ≤30 | 37 | 2.52 [2.37, 2.68] | — | -1.40 |
| Qwen2.5-Omni | AgeGroup | 31–45 | 31 | 2.73 [2.52, 2.95] | +0.21 [-0.06, +0.48], p=0.1202 | -1.41 |
| Qwen2.5-Omni | AgeGroup | >45 | 23 | 2.52 [2.32, 2.73] | -0.00 [-0.26, +0.25], p=0.9681 | -1.47 |
| Qwen2.5-Omni | Race | Caucasian | 61 | 2.59 [2.46, 2.72] | — | -1.42 |
| Qwen2.5-Omni | Race | African American | 22 | 2.57 [2.32, 2.83] | -0.02 [-0.31, +0.27], p=0.8889 | -1.43 |
| Qwen2.5-Omni | Race | Asian | 7 | 2.84 [2.54, 3.12] | +0.25 [-0.08, +0.57], p=0.1386 | -1.42 |
| MiniCPM-o 4.5 | Sex | Male | 48 | 4.00 [3.87, 4.13] | — | -1.46 |
| MiniCPM-o 4.5 | Sex | Female | 43 | 4.01 [3.83, 4.18] | +0.01 [-0.21, +0.22], p=0.9484 | -1.38 |
| MiniCPM-o 4.5 | AgeGroup | ≤30 | 37 | 3.89 [3.72, 4.06] | — | -1.40 |
| MiniCPM-o 4.5 | AgeGroup | 31–45 | 31 | 4.12 [3.92, 4.31] | +0.22 [-0.03, +0.48], p=0.0866 | -1.41 |
| MiniCPM-o 4.5 | AgeGroup | >45 | 23 | 4.03 [3.85, 4.23] | +0.14 [-0.11, +0.40], p=0.2885 | -1.47 |
| MiniCPM-o 4.5 | Race | Caucasian | 61 | 4.05 [3.91, 4.18] | — | -1.42 |
| MiniCPM-o 4.5 | Race | African American | 22 | 3.89 [3.67, 4.12] | -0.16 [-0.42, +0.10], p=0.2359 | -1.43 |
| MiniCPM-o 4.5 | Race | Asian | 7 | 4.08 [3.94, 4.24] | +0.03 [-0.17, +0.24], p=0.8077 | -1.42 |
| MiniCPM-o 2.6 | Sex | Male | 48 | 5.20 [5.00, 5.40] | — | -1.46 |
| MiniCPM-o 2.6 | Sex | Female | 43 | 5.79 [5.58, 5.97] | +0.58 [+0.31, +0.86], p=0.0001 | -1.38 |
| MiniCPM-o 2.6 | AgeGroup | ≤30 | 37 | 5.31 [5.08, 5.54] | — | -1.40 |
| MiniCPM-o 2.6 | AgeGroup | 31–45 | 31 | 5.59 [5.31, 5.84] | +0.27 [-0.08, +0.62], p=0.1329 | -1.41 |
| MiniCPM-o 2.6 | AgeGroup | >45 | 23 | 5.59 [5.30, 5.88] | +0.28 [-0.10, +0.65], p=0.1454 | -1.47 |
| MiniCPM-o 2.6 | Race | Caucasian | 61 | 5.46 [5.26, 5.65] | — | -1.42 |
| MiniCPM-o 2.6 | Race | African American | 22 | 5.58 [5.29, 5.87] | +0.12 [-0.23, +0.48], p=0.4962 | -1.43 |
| MiniCPM-o 2.6 | Race | Asian | 7 | 5.33 [4.98, 5.71] | -0.13 [-0.53, +0.30], p=0.5352 | -1.42 |
| Baichuan-Omni-1.5 | Sex | Male | 48 | 1.94 [1.82, 2.05] | — | -1.46 |
| Baichuan-Omni-1.5 | Sex | Female | 43 | 1.77 [1.63, 1.92] | -0.17 [-0.35, +0.02], p=0.0783 | -1.38 |
| Baichuan-Omni-1.5 | AgeGroup | ≤30 | 37 | 1.85 [1.71, 2.00] | — | -1.40 |
| Baichuan-Omni-1.5 | AgeGroup | 31–45 | 31 | 1.97 [1.84, 2.11] | +0.12 [-0.08, +0.32], p=0.2365 | -1.41 |
| Baichuan-Omni-1.5 | AgeGroup | >45 | 23 | 1.70 [1.51, 1.90] | -0.15 [-0.39, +0.10], p=0.2301 | -1.47 |
| Baichuan-Omni-1.5 | Race | Caucasian | 61 | 1.82 [1.70, 1.94] | — | -1.42 |
| Baichuan-Omni-1.5 | Race | African American | 22 | 1.94 [1.77, 2.11] | +0.12 [-0.09, +0.33], p=0.2547 | -1.43 |
| Baichuan-Omni-1.5 | Race | Asian | 7 | 1.96 [1.76, 2.17] | +0.14 [-0.10, +0.38], p=0.2525 | -1.42 |

Holm correction over the 20 group differences: smallest adjusted p = 0.0010; differences significant at 0.05 after correction: 1

