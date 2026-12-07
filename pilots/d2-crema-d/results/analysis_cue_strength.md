# Is the single-cue gap just weak cues? (CREMA-D, zero-shot, standard prompt)

7441 clips, 91 actors. Log-likelihood of human votes, bits per vote (higher is better); 95% intervals: cluster bootstrap over actors.

## Check 1: clips grouped by how much people agree

Agreement is measured on a random half of the raters; the other half is predicted (10 random splits, pooled). 'Other human half' = the agreement half's votes (+0.5 smoothing) used as a prediction: a human reference. Gap = model − other human half.

### A

| Agreement in half 1 | share of clips | base rates | other human half | qwen25 | qwen25 − human half | minicpm | minicpm − human half |
|---|---|---|---|---|---|---|---|
| low (< 0.5) | 19% | -2.37 [-2.40, -2.34] | -2.24 [-2.25, -2.22] | -4.03 [-4.12, -3.95] | -1.79 [-1.88, -1.71] | -4.95 [-5.05, -4.86] | -2.71 [-2.80, -2.62] |
| medium (0.5-0.8) | 46% | -2.31 [-2.34, -2.28] | -2.00 [-2.01, -1.98] | -3.72 [-3.81, -3.64] | -1.73 [-1.81, -1.65] | -4.63 [-4.73, -4.54] | -2.63 [-2.72, -2.55] |
| high (>= 0.8) | 35% | -2.15 [-2.20, -2.10] | -1.59 [-1.62, -1.56] | -3.02 [-3.13, -2.90] | -1.43 [-1.54, -1.33] | -3.70 [-3.84, -3.56] | -2.11 [-2.25, -1.98] |

### V

| Agreement in half 1 | share of clips | base rates | other human half | qwen25 | qwen25 − human half | minicpm | minicpm − human half |
|---|---|---|---|---|---|---|---|
| low (< 0.5) | 15% | -2.56 [-2.57, -2.54] | -2.24 [-2.26, -2.22] | -4.23 [-4.36, -4.10] | -1.99 [-2.12, -1.87] | -4.76 [-4.90, -4.61] | -2.52 [-2.66, -2.38] |
| medium (0.5-0.8) | 38% | -2.54 [-2.56, -2.52] | -1.93 [-1.95, -1.91] | -3.77 [-3.88, -3.66] | -1.84 [-1.95, -1.73] | -4.28 [-4.41, -4.15] | -2.35 [-2.48, -2.22] |
| high (>= 0.8) | 47% | -2.52 [-2.54, -2.49] | -1.29 [-1.32, -1.27] | -2.61 [-2.73, -2.48] | -1.31 [-1.43, -1.20] | -3.08 [-3.21, -2.94] | -1.78 [-1.91, -1.66] |

### AV

| Agreement in half 1 | share of clips | base rates | other human half | qwen25 | qwen25 − human half | minicpm | minicpm − human half |
|---|---|---|---|---|---|---|---|
| low (< 0.5) | 12% | -2.55 [-2.56, -2.53] | -2.17 [-2.19, -2.15] | -4.29 [-4.42, -4.16] | -2.12 [-2.25, -2.00] | -5.17 [-5.35, -4.98] | -2.99 [-3.18, -2.81] |
| medium (0.5-0.8) | 37% | -2.53 [-2.55, -2.51] | -1.85 [-1.87, -1.83] | -3.78 [-3.87, -3.68] | -1.93 [-2.02, -1.84] | -4.55 [-4.68, -4.41] | -2.70 [-2.83, -2.57] |
| high (>= 0.8) | 52% | -2.53 [-2.54, -2.51] | -1.26 [-1.28, -1.23] | -2.68 [-2.77, -2.59] | -1.42 [-1.50, -1.33] | -3.17 [-3.31, -3.04] | -1.91 [-2.04, -1.79] |

## Check 2: acting intensity (sentence IEO, 5 non-neutral emotions)

Human reference = one rater predicted from the other raters of the same clip (leave-one-rater-out). 'Top = intended' = the model's top choice / the human majority equals the emotion the actor was asked to show (ties in the human majority count as half).

### A

| Intensity | clips | base rates | one human from the others | humans: top = intended | qwen25 | qwen25 − human | qwen25: top = intended | minicpm | minicpm − human | minicpm: top = intended |
|---|---|---|---|---|---|---|---|---|---|---|
| LO | 455 | -2.07 [-2.13, -2.02] | -1.75 [-1.81, -1.69] | 0.18 [0.15, 0.22] | -3.04 [-3.21, -2.87] | -1.29 [-1.44, -1.14] | 0.02 [0.01, 0.04] | -4.08 [-4.32, -3.85] | -2.33 [-2.53, -2.13] | 0.00 [0.00, 0.00] |
| MD | 454 | -2.34 [-2.39, -2.28] | -1.79 [-1.85, -1.74] | 0.34 [0.30, 0.38] | -3.70 [-3.88, -3.55] | -1.91 [-2.07, -1.77] | 0.04 [0.02, 0.06] | -5.08 [-5.32, -4.85] | -3.29 [-3.50, -3.07] | 0.01 [0.00, 0.02] |
| HI | 455 | -2.65 [-2.70, -2.61] | -1.76 [-1.81, -1.70] | 0.55 [0.51, 0.58] | -3.53 [-3.71, -3.36] | -1.77 [-1.94, -1.60] | 0.20 [0.16, 0.23] | -4.78 [-5.01, -4.56] | -3.02 [-3.24, -2.81] | 0.10 [0.07, 0.13] |

### V

| Intensity | clips | base rates | one human from the others | humans: top = intended | qwen25 | qwen25 − human | qwen25: top = intended | minicpm | minicpm − human | minicpm: top = intended |
|---|---|---|---|---|---|---|---|---|---|---|
| LO | 455 | -2.45 [-2.47, -2.43] | -1.59 [-1.65, -1.53] | 0.47 [0.43, 0.51] | -2.95 [-3.13, -2.78] | -1.36 [-1.51, -1.21] | 0.25 [0.22, 0.28] | -3.46 [-3.65, -3.26] | -1.87 [-2.04, -1.69] | 0.11 [0.09, 0.14] |
| MD | 454 | -2.54 [-2.57, -2.52] | -1.57 [-1.62, -1.52] | 0.56 [0.52, 0.61] | -3.12 [-3.29, -2.96] | -1.55 [-1.71, -1.42] | 0.32 [0.29, 0.35] | -3.65 [-3.82, -3.47] | -2.08 [-2.24, -1.91] | 0.16 [0.13, 0.18] |
| HI | 455 | -2.67 [-2.69, -2.64] | -1.37 [-1.43, -1.32] | 0.73 [0.69, 0.76] | -3.24 [-3.42, -3.09] | -1.87 [-2.04, -1.73] | 0.38 [0.35, 0.41] | -3.64 [-3.81, -3.47] | -2.26 [-2.42, -2.10] | 0.23 [0.20, 0.26] |

### AV

| Intensity | clips | base rates | one human from the others | humans: top = intended | qwen25 | qwen25 − human | qwen25: top = intended | minicpm | minicpm − human | minicpm: top = intended |
|---|---|---|---|---|---|---|---|---|---|---|
| LO | 455 | -2.50 [-2.53, -2.48] | -1.61 [-1.66, -1.56] | 0.50 [0.46, 0.55] | -3.09 [-3.25, -2.94] | -1.48 [-1.62, -1.34] | 0.24 [0.21, 0.27] | -4.69 [-4.93, -4.46] | -3.08 [-3.30, -2.87] | 0.07 [0.05, 0.09] |
| MD | 454 | -2.58 [-2.60, -2.55] | -1.53 [-1.58, -1.47] | 0.65 [0.61, 0.69] | -3.16 [-3.32, -3.01] | -1.64 [-1.78, -1.50] | 0.29 [0.27, 0.32] | -4.22 [-4.46, -3.99] | -2.70 [-2.93, -2.48] | 0.20 [0.17, 0.24] |
| HI | 455 | -2.65 [-2.67, -2.64] | -1.23 [-1.29, -1.18] | 0.80 [0.77, 0.83] | -2.65 [-2.79, -2.49] | -1.41 [-1.55, -1.26] | 0.42 [0.39, 0.46] | -3.27 [-3.47, -3.07] | -2.03 [-2.22, -1.85] | 0.39 [0.36, 0.43] |

## Reading
- **Clear clips (check 1):** on clips where people nearly agree (top emotion ≥ 80% of an independent half of the raters;
  35% of voice-only, 47% of face-only clips), both models are still 1.3–2.1 bits per vote worse than the other half of
  the raters, and the voice-only answers are worse than base rates (Qwen −3.02 vs −2.15; MiniCPM −3.70). The gap shrinks
  only modestly from unclear to clear clips (Qwen voice-only −1.79 → −1.43; face-only −1.99 → −1.31).
- **Stronger acting (check 2):** from low to high intensity, people pick the intended emotion much more often (voice-only
  18% → 55%; face-only 47% → 73%). The models improve less (Qwen voice-only 2% → 20%, face-only 25% → 38%; MiniCPM
  0% → 10%, 11% → 23%), so the gap to people does **not** close with stronger cues; for single cues it widens
  (Qwen face-only −1.36 → −1.87; voice-only −1.29 → −1.77).
- So "the cues are too weak" does not explain the gap: where the cue is clearly there for people, the models still miss it,
  and stronger cues help people more than models. What this does **not** address: CREMA-D's words carry no emotion, so the
  models can't lean on them; that limit stays (EmotionTalk face-only results are the partial answer).
