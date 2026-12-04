# Analysis: qwen25omni_smoke50.csv (50 clips)

All numbers are means over clips with 95% bootstrap intervals over clips. Entropy in bits (max 2.585 for 6 emotions).

## 1. How spread out are the answers? (entropy)

| Mode | Model (its own spread) | Model, matched to ~10 votes | Humans (10 votes) | Humans, Miller–Madow corrected |
|---|---|---|---|---|
| A | 0.562 [0.422, 0.710] | 0.406 [0.297, 0.526] | 1.320 [1.177, 1.463] | 1.488 [1.328, 1.647] |
| V | 0.823 [0.649, 1.000] | 0.640 [0.488, 0.794] | 1.095 [0.924, 1.259] | 1.226 [1.035, 1.406] |
| AV | 0.828 [0.649, 1.014] | 0.623 [0.474, 0.784] | 1.063 [0.900, 1.227] | 1.196 [0.997, 1.376] |

**Entropy drop when the face is added (A → AV), matched sampling:**

- Humans: 0.257 [0.020, 0.493]
- Model: -0.218 [-0.370, -0.067]
- Difference (model − human): -0.475 [-0.751, -0.243]

## 2. How well does the model predict the real human votes? (log-likelihood, bits per vote; higher is better)

| Mode | Model | Base rates from other clips | One rater predicted from the others (human) | Uniform guess |
|---|---|---|---|---|
| A | -3.831 [-4.514, -3.180] | -2.240 [-2.383, -2.092] | -1.879 [-2.049, -1.713] | -2.585 |
| V | -2.858 [-3.382, -2.341] | -2.521 [-2.584, -2.454] | -1.601 [-1.778, -1.408] | -2.585 |
| AV | -3.443 [-4.035, -2.890] | -2.530 [-2.591, -2.467] | -1.577 [-1.765, -1.384] | -2.585 |

Model probabilities are floored at 0.001 before taking logs.

## 3. Distance to the human spread (JSD, 0 = identical, 1 = no overlap)

Noise-matched: the model's sample of k votes vs. half of the raters, compared with one half of the raters vs. the other half (k = half the raters).

| Mode | Human half vs. other half (ceiling) | Model sample vs. human half | Model spread vs. all raters |
|---|---|---|---|
| A | 0.252 [0.218, 0.287] | 0.396 [0.328, 0.471] | 0.319 [0.253, 0.391] |
| V | 0.196 [0.166, 0.229] | 0.360 [0.294, 0.432] | 0.275 [0.222, 0.334] |
| AV | 0.202 [0.169, 0.235] | 0.452 [0.379, 0.528] | 0.373 [0.301, 0.443] |

## 4. Accuracy and agreement

| Mode | Model top = acted emotion | Human majority = acted emotion | Model top = human majority |
|---|---|---|---|
| A | 0.220 [0.100, 0.340] | 0.480 [0.340, 0.620] | 0.540 [0.400, 0.680] |
| V | 0.380 [0.260, 0.520] | 0.640 [0.500, 0.780] | 0.600 [0.460, 0.740] |
| AV | 0.320 [0.200, 0.460] | 0.740 [0.620, 0.860] | 0.440 [0.320, 0.580] |

**Which emotion gets the most probability? (count of clips)**

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad |
|---|---|---|---|---|---|---|---|
| A | Model | 0 | 1 | 1 | 1 | 46 | 1 |
| A | Humans | 10 | 6 | 3 | 3 | 27 | 1 |
| V | Model | 2 | 8 | 2 | 8 | 27 | 3 |
| V | Humans | 8 | 9 | 4 | 8 | 15 | 6 |
| AV | Model | 2 | 4 | 1 | 4 | 39 | 0 |
| AV | Humans | 10 | 10 | 8 | 8 | 12 | 2 |

**Average probability per emotion**

| Mode | Who | Anger | Disgust | Fear | Happy | Neutral | Sad |
|---|---|---|---|---|---|---|---|
| A | Model | 0.02 | 0.02 | 0.05 | 0.04 | 0.86 | 0.02 |
| A | Humans | 0.16 | 0.16 | 0.08 | 0.07 | 0.45 | 0.08 |
| V | Model | 0.08 | 0.15 | 0.03 | 0.15 | 0.53 | 0.06 |
| V | Humans | 0.14 | 0.22 | 0.09 | 0.16 | 0.26 | 0.14 |
| AV | Model | 0.05 | 0.09 | 0.03 | 0.10 | 0.70 | 0.02 |
| AV | Humans | 0.18 | 0.20 | 0.14 | 0.14 | 0.25 | 0.08 |

## 5. Cue reliance: is the AV spread closer to face-only (V) than to voice-only (A)?

- Model: 0.480 [0.340, 0.620] of clips closer to V
- Humans: 0.720 [0.580, 0.840] of clips closer to V

## 6. Same clips hard for both? (Spearman correlation of model vs. human entropy)

- A: rho = 0.37 [0.08, 0.62]
- V: rho = -0.02 [-0.29, 0.27]
- AV: rho = -0.11 [-0.37, 0.20]

## 7. Extra checks (paired bootstrap over clips)

- Cue reliance, model − humans (share of clips with AV closer to V): −0.24 [−0.42, −0.06]
- Model entropy, A − V: −0.261 [−0.475, −0.049]; V − AV: −0.005 [−0.165, 0.183]; A − AV: −0.266 [−0.449, −0.095]
  → the model is **least** spread out with voice only (the opposite of humans).
- Quality: no NaN rows with fp16 on T4; probability mass on the 6 option letters 0.77–0.82 on average
  (minimum 0.61); option-order disagreement small (JSD 0.03–0.06). Run time 7.3 s per clip (3 modes × 3 orders).

## 8. Pre-registered go / no-go (plan §4)

| Rule | Result | Met? |
|---|---|---|
| Model entropy doesn't follow the human order A > V > AV | Model: A (0.41) < V (0.64) ≈ AV (0.62), matched sampling | **Yes** |
| A → AV entropy drop differs from humans | Model − human: −0.475 [−0.751, −0.243] | **Yes** |
| JSD above the noise ceiling in one mode but not the others | Above the ceiling in **all** modes | No (above everywhere) |
| Cue reliance differs from humans | 48% vs. 72% closer to face; difference −0.24 [−0.42, −0.06] | **Yes** |

**Decision: go**, with the caveat that 50 clips is small and that the main driver is a strong
"Neutral" bias (46/50 clips top-Neutral with voice only), which needs the controls below before
the full run means much.

## 9. Caveats
- 50 clips only; intervals are wide.
- The Neutral bias may come from the words (CREMA-D sentences are neutral by design), from the
  prompt, or from the model's prior. These lead to different stories, so the next step tests them.
