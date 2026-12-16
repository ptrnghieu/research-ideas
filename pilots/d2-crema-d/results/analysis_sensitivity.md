# Read-out sensitivity

## 1. Probability floor (log-likelihood of human votes, bits per vote)

| Dataset | Model | A (1e-3 → 1e-2) | V | AV |
|---|---|---|---|---|
| CREMA-D | Qwen2.5-Omni | -3.54 → -3.02 | -3.29 → -2.85 | -3.26 → -2.93 |
| CREMA-D | MiniCPM-o 4.5 | -4.37 → -3.42 | -3.79 → -3.22 | -3.90 → -3.17 |
| CREMA-D | MiniCPM-o 2.6 | -4.08 → -3.29 | -6.27 → -4.51 | -6.11 → -4.45 |
| CREMA-D | Baichuan-Omni-1.5 | -3.14 → -3.06 | -2.39 → -2.36 | -2.65 → -2.59 |
| RAVDESS | Qwen2.5-Omni | -3.44 → -3.23 | -3.93 → -3.26 | -3.11 → -2.86 |
| RAVDESS | MiniCPM-o 4.5 | -5.11 → -4.31 | -4.20 → -3.58 | -4.55 → -3.68 |
| RAVDESS | MiniCPM-o 2.6 | -4.57 → -3.92 | -5.27 → -4.41 | -5.03 → -4.24 |
| RAVDESS | Baichuan-Omni-1.5 | -4.81 → -4.56 | -3.34 → -3.05 | -3.88 → -3.45 |
| EmotionTalk | Qwen2.5-Omni | -1.88 → -1.82 | -3.04 → -2.66 | -1.87 → -1.78 |
| EmotionTalk | MiniCPM-o 4.5 | -2.36 → -2.25 | -3.06 → -2.59 | -1.97 → -1.82 |
| EmotionTalk | MiniCPM-o 2.6 | -1.76 → -1.70 | -4.59 → -3.44 | -3.00 → -2.57 |
| EmotionTalk | Baichuan-Omni-1.5 | -2.10 → -2.08 | -1.95 → -1.95 | -1.89 → -1.88 |

Ordering of models unchanged: CREMA-D A: NO, CREMA-D V: yes, CREMA-D AV: yes, RAVDESS A: NO, RAVDESS V: yes, RAVDESS AV: yes, EmotionTalk A: yes, EmotionTalk V: NO, EmotionTalk AV: NO

## 2. Decomposition on the upper half of clips by letter mass (per model)

| Model | Dataset | mean letter mass | clips kept | perception share (all clips, raw) | (mass-filtered, raw) | (all, calibrated) | (mass-filtered, calibrated) |
|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.77 (upper half ≥ 0.77) | 3721 / 7441 | 141% | 136% | 85% | 89% |
| MiniCPM-o 4.5 | CREMA-D | 1.00 (upper half ≥ 1.00) | 3721 / 7441 | 161% | 117% | 97% | 97% |
| MiniCPM-o 2.6 | CREMA-D | 0.99 (upper half ≥ 0.99) | 3721 / 7441 | 117% | 123% | 91% | 89% |
| Baichuan-Omni-1.5 | CREMA-D | 1.00 (upper half ≥ 1.00) | 3721 / 7441 | 152% | 153% | 98% | 99% |
| Qwen2.5-Omni | RAVDESS | 0.79 (upper half ≥ 0.79) | 720 / 1440 | 168% | 173% | 94% | 101% |
| MiniCPM-o 4.5 | RAVDESS | 1.00 (upper half ≥ 1.00) | 720 / 1440 | 136% | 124% | 105% | 109% |
| MiniCPM-o 2.6 | RAVDESS | 0.96 (upper half ≥ 0.97) | 720 / 1440 | 114% | 113% | 100% | 105% |
| Baichuan-Omni-1.5 | RAVDESS | 1.00 (upper half ≥ 1.00) | 720 / 1440 | 132% | 129% | 97% | 99% |
| Qwen2.5-Omni | EmotionTalk | 0.80 (upper half ≥ 0.80) | 965 / 1929 | 236% | 217% | 240% | 239% |
| MiniCPM-o 4.5 | EmotionTalk | 0.99 (upper half ≥ 1.00) | 965 / 1929 | 372% | 431% | 319% | 337% |
| MiniCPM-o 2.6 | EmotionTalk | 0.99 (upper half ≥ 0.99) | 965 / 1929 | 152% | 137% | 151% | 145% |
| Baichuan-Omni-1.5 | EmotionTalk | 0.99 (upper half ≥ 1.00) | 965 / 1929 | 154% | 136% | 169% | 164% |
