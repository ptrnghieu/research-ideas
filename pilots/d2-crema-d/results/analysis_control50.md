# Control analysis (50 clips, Qwen2.5-Omni-7B)

Means over clips with 95% bootstrap intervals. Same metrics as `analysis_smoke50.md`.

## 0. Checks

- Reproducibility: standard prompt on 5 clips × 3 modes; largest difference from the smoke run = 0.0e+00 (identical).
- NaN rows: 0. Mean probability on the option letters by condition: cue 0.77, noneutral 0.69, null 0.67, null_cue 0.69, repro 0.75, text 0.83.

## 1. Words alone (transcript only, no audio or video)

Average probability of Neutral over the 12 sentences: **0.996** (lowest: 0.987, "IWL"). So the words alone say "Neutral" almost with certainty, which is what CREMA-D intends.

Compare the average Neutral probability with media (standard prompt): A 0.86, V 0.53, AV 0.70; humans: A 0.45, V 0.26, AV 0.25.

## 2. Does the bias go away? (all 6 options)

Content-free answers (prior) used for calibration — probability of Neutral: standard prompt A 0.47, V 0.59, AV 0.26; cue prompt A 0.22, V 0.41, AV 0.13.

### 2a. Probability of Neutral

| Condition | A | V | AV |
|---|---|---|---|
| base (standard prompt) | 0.86 [0.80, 0.91] | 0.53 [0.41, 0.64] | 0.70 [0.61, 0.79] |
| cue prompt | 0.67 [0.59, 0.75] | 0.48 [0.37, 0.60] | 0.59 [0.50, 0.69] |
| base, calibrated | 0.71 [0.63, 0.78] | 0.36 [0.26, 0.46] | 0.64 [0.54, 0.73] |
| cue, calibrated | 0.60 [0.51, 0.68] | 0.37 [0.27, 0.47] | 0.61 [0.51, 0.70] |
| humans | 0.45 [0.37, 0.53] | 0.26 [0.18, 0.34] | 0.25 [0.17, 0.33] |

### 2b. Spread (entropy, bits, matched to ~10 votes)

| Condition | A | V | AV | Drop A → AV | Drop, model − human |
|---|---|---|---|---|---|
| base (standard prompt) | 0.41 [0.29, 0.53] | 0.64 [0.50, 0.81] | 0.62 [0.47, 0.78] | -0.22 [-0.37, -0.06] | -0.47 [-0.74, -0.21] |
| cue prompt | 0.85 [0.70, 1.00] | 0.71 [0.57, 0.85] | 0.84 [0.68, 1.01] | 0.00 [-0.18, 0.18] | -0.25 [-0.52, 0.01] |
| base, calibrated | 0.76 [0.61, 0.90] | 0.84 [0.72, 0.98] | 0.75 [0.59, 0.91] | 0.01 [-0.15, 0.18] | -0.25 [-0.52, -0.00] |
| cue, calibrated | 0.96 [0.82, 1.11] | 0.90 [0.73, 1.04] | 0.80 [0.64, 0.98] | 0.16 [-0.01, 0.33] | -0.10 [-0.38, 0.16] |
| humans | 1.32 [1.18, 1.46] | 1.10 [0.92, 1.25] | 1.06 [0.89, 1.22] | 0.26 [0.02, 0.49] | — |

### 2c. Fit to human votes

Log-likelihood of the human votes (bits per vote, higher is better; base rates from other clips: A −2.24, V −2.52, AV −2.53; one rater from the others: A −1.88, V −1.60, AV −1.58).

| Condition | A | V | AV |
|---|---|---|---|
| base (standard prompt) | -3.83 [-4.56, -3.12] | -2.86 [-3.39, -2.35] | -3.44 [-4.06, -2.86] |
| cue prompt | -3.13 [-3.71, -2.58] | -2.57 [-3.02, -2.15] | -2.62 [-3.01, -2.22] |
| base, calibrated | -3.11 [-3.65, -2.62] | -2.30 [-2.69, -1.93] | -3.04 [-3.56, -2.53] |
| cue, calibrated | -3.09 [-3.66, -2.59] | -2.29 [-2.67, -1.92] | -2.76 [-3.25, -2.29] |

Distance above the human noise ceiling (model-sample JSD − human split-half JSD; 0 = as close as another group of humans):

| Condition | A | V | AV |
|---|---|---|---|
| base (standard prompt) | 0.15 [0.07, 0.23] | 0.16 [0.10, 0.22] | 0.26 [0.18, 0.34] |
| cue prompt | 0.15 [0.08, 0.22] | 0.16 [0.10, 0.22] | 0.20 [0.13, 0.27] |
| base, calibrated | 0.14 [0.08, 0.21] | 0.15 [0.10, 0.20] | 0.23 [0.16, 0.30] |
| cue, calibrated | 0.17 [0.10, 0.24] | 0.15 [0.10, 0.20] | 0.20 [0.13, 0.28] |

Accuracy (top answer = acted emotion) / agreement with the human majority:

| Condition | A | V | AV |
|---|---|---|---|
| base (standard prompt) | 0.22 / 0.54 | 0.38 / 0.60 | 0.32 / 0.44 |
| cue prompt | 0.34 / 0.54 | 0.36 / 0.56 | 0.34 / 0.46 |
| base, calibrated | 0.28 / 0.56 | 0.40 / 0.60 | 0.34 / 0.46 |
| cue, calibrated | 0.36 / 0.50 | 0.36 / 0.58 | 0.40 / 0.52 |
| humans (majority) | 0.48 / 1.00 | 0.64 / 1.00 | 0.74 / 1.00 |

### 2d. Cue reliance (AV closer to face-only than to voice-only)

| Condition | Share of clips | Model − humans |
|---|---|---|
| base (standard prompt) | 0.48 [0.34, 0.62] | -0.24 [-0.42, -0.06] |
| cue prompt | 0.60 [0.46, 0.74] | -0.12 [-0.26, 0.04] |
| base, calibrated | 0.34 [0.22, 0.48] | -0.38 [-0.54, -0.22] |
| cue, calibrated | 0.52 [0.38, 0.66] | -0.20 [-0.36, -0.04] |
| humans | 0.72 [0.60, 0.84] | — |

## 3. Neutral removed (compared with humans' non-Neutral votes; 32 clips with at least 4 non-Neutral votes in every mode)

| Answers | Measure | A | V | AV |
|---|---|---|---|---|
| asked without Neutral | log-likelihood | -3.37 [-3.86, -2.89] | -2.22 [-2.74, -1.70] | -1.87 [-2.30, -1.45] |
| | gap to noise ceiling | 0.31 [0.20, 0.42] | 0.23 [0.15, 0.31] | 0.23 [0.15, 0.31] |
| | agrees with human non-Neutral majority | 0.19 [0.06, 0.34] | 0.41 [0.25, 0.59] | 0.56 [0.38, 0.72] |
| | entropy (matched) | 1.12 [0.99, 1.25] | 0.85 [0.67, 1.03] | 1.16 [0.97, 1.34] |
| standard answers with Neutral dropped afterwards | log-likelihood | -3.15 [-3.65, -2.68] | -2.17 [-2.67, -1.67] | -1.86 [-2.27, -1.45] |
| | gap to noise ceiling | 0.29 [0.17, 0.39] | 0.22 [0.15, 0.30] | 0.23 [0.15, 0.32] |
| | agrees with human non-Neutral majority | 0.25 [0.12, 0.41] | 0.44 [0.28, 0.62] | 0.56 [0.41, 0.72] |
| | entropy (matched) | 1.13 [0.98, 1.27] | 0.86 [0.68, 1.05] | 1.14 [0.95, 1.33] |
| humans | entropy | 1.21 [1.02, 1.39] | 0.84 [0.64, 1.03] | 0.75 [0.54, 0.96] |
| base rates | log-likelihood | -2.27 [-2.37, -2.18] | -2.29 [-2.33, -2.24] | -2.30 [-2.34, -2.26] |
| one rater from the others | log-likelihood | -1.96 [-2.24, -1.71] | -1.40 [-1.64, -1.17] | -1.27 [-1.52, -1.01] |

Average probability per emotion, asked without Neutral (model) vs. human non-Neutral votes:

| Mode | Who | Anger | Disgust | Fear | Happy | Sad |
|---|---|---|---|---|---|---|
| A | model | 0.08 | 0.10 | 0.23 | 0.41 | 0.17 |
| A | humans | 0.29 | 0.29 | 0.13 | 0.14 | 0.15 |
| V | model | 0.11 | 0.35 | 0.06 | 0.31 | 0.18 |
| V | humans | 0.19 | 0.29 | 0.13 | 0.23 | 0.16 |
| AV | model | 0.13 | 0.28 | 0.11 | 0.34 | 0.13 |
| AV | humans | 0.28 | 0.25 | 0.15 | 0.22 | 0.10 |

## 4. Conclusions (50 clips; treat as a pilot)

1. **The words push towards Neutral.** Transcript only gives Neutral 0.996. Voice-only answers
   (Neutral 0.86) are the closest to text-only, matching the free-text answers ("from that one sentence…").
2. **The bias is partly the words and partly the model's prior.** Telling the model to ignore the
   words lowers Neutral (A 0.86 → 0.67); correcting for its answers on silence / grey video also
   lowers it. Both together bring the A → AV entropy drop close to the human pattern
   (model − human −0.10 [−0.38, 0.16]).
3. **But the core mismatch survives every fix.** In all conditions the model stays 0.14–0.26 JSD above
   the human noise ceiling in every mode, and with voice only it predicts human votes worse than
   simple base rates.
4. **The gap isn't just Neutral.** With Neutral removed (and compared with humans' non-Neutral votes),
   the model still sits 0.23–0.31 above the ceiling. With voice only it gives Anger and Disgust 0.08 and
   0.10 where humans give 0.29 each, and over-predicts Happy (0.41 vs. 0.14). Asking without Neutral
   and dropping Neutral afterwards give the same answers, so the Neutral option does not distort the rest.
5. **The model relies on the face less than humans** in every condition (closest: cue prompt,
   60% vs. 72%, difference −0.12 [−0.26, 0.04]).

**For D2:** the mismatch with human judgement distributions is not a prompt or Neutral-option
artefact. Worth running the full set, with the cue prompt and calibration as standard variants.
