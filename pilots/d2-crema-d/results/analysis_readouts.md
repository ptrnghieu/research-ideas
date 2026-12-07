# Read-out robustness: Qwen2.5-Omni-7B, CREMA-D 600-clip subset

Letter = option-letter probabilities (main read-out); word = one emotion word, 20 samples at temperature 1; verbal = stated percentages (greedy). Bits per vote; 95% intervals: cluster bootstrap over actors.

## Usable answers

| Read-out | A | V | AV |
|---|---|---|---|
| word: samples naming one of the 6 emotions | 90% | 83% | 85% |
| verbal: answers with parseable percentages | 78% | 87% | 82% |

Unusable verbal answers are mostly refusals or requests for a description (85% contain phrases such as "I can't see the video" or "I'm not sure what the audio clip says").

## Letter vs word (600 clips usable in all three versions, 91 actors)

| Predictor | LL A | LL V | LL AV | JSD gap above ceiling A | V | AV |
|---|---|---|---|---|---|---|
| base rates (human votes outside the subset) | -2.27 [-2.31, -2.23] | -2.54 [-2.56, -2.52] | -2.53 [-2.55, -2.51] | — | — | — |
| letter | -3.63 [-3.77, -3.49] | -3.32 [-3.49, -3.14] | -3.26 [-3.42, -3.09] | 0.174 [0.157, 0.192] | 0.211 [0.187, 0.234] | 0.262 [0.239, 0.284] |
| word | -4.05 [-4.21, -3.89] | -3.56 [-3.77, -3.31] | -3.84 [-4.05, -3.64] | 0.172 [0.153, 0.191] | 0.228 [0.204, 0.249] | 0.304 [0.280, 0.327] |
| word, +0.5 per option | -2.66 [-2.75, -2.57] | -2.50 [-2.61, -2.37] | -2.72 [-2.82, -2.62] | 0.171 [0.153, 0.189] | 0.235 [0.215, 0.254] | 0.307 [0.284, 0.329] |

| Predictor | entropy A | entropy V | entropy AV | A→AV drop | AV-gain share | w_V / w_A | JSD(AV, human rule on own A, V) | top choice = human majority (AV) |
|---|---|---|---|---|---|---|---|---|
| humans | 1.25 [1.21, 1.28] | 1.03 [0.98, 1.08] | 0.98 [0.93, 1.03] | 0.26 [0.21, 0.32] | 0.31 [0.27, 0.35] | 1.50 | 0.122 [0.116, 0.128] | — |
| letter | 0.44 [0.40, 0.48] | 0.56 [0.52, 0.61] | 0.69 [0.65, 0.74] | -0.25 [-0.30, -0.21] | 0.08 [0.07, 0.09] | 1.04 | 0.057 [0.051, 0.064] | 0.49 [0.46, 0.53] |
| word | 0.54 [0.49, 0.58] | 0.71 [0.65, 0.77] | 0.78 [0.73, 0.84] | -0.25 [-0.29, -0.20] | 0.12 [0.10, 0.14] | 0.92 | 0.139 [0.126, 0.153] | 0.41 [0.38, 0.45] |
| word, +0.5 per option | 0.90 [0.86, 0.94] | 1.04 [0.99, 1.08] | 1.09 [1.04, 1.13] | -0.19 [-0.22, -0.15] | 0.21 [0.19, 0.23] | 0.80 | 0.090 [0.083, 0.099] | 0.41 [0.38, 0.45] |

JSD between the letter and word read-outs of the same clip (bits): A 0.057 [0.052, 0.063], V 0.090 [0.081, 0.098], AV 0.093 [0.086, 0.100]

## Letter vs verbal (364 clips usable in all three versions, 91 actors)

| Predictor | LL A | LL V | LL AV | JSD gap above ceiling A | V | AV |
|---|---|---|---|---|---|---|
| base rates (human votes outside the subset) | -2.18 [-2.23, -2.13] | -2.49 [-2.52, -2.47] | -2.49 [-2.52, -2.47] | — | — | — |
| letter | -3.63 [-3.82, -3.44] | -3.36 [-3.58, -3.15] | -3.34 [-3.54, -3.13] | 0.160 [0.137, 0.186] | 0.209 [0.180, 0.239] | 0.242 [0.214, 0.271] |
| verbal | -4.90 [-5.18, -4.63] | -3.60 [-3.85, -3.35] | -4.50 [-4.81, -4.21] | 0.191 [0.164, 0.220] | 0.255 [0.227, 0.283] | 0.281 [0.250, 0.311] |

| Predictor | entropy A | entropy V | entropy AV | A→AV drop | AV-gain share | w_V / w_A | JSD(AV, human rule on own A, V) | top choice = human majority (AV) |
|---|---|---|---|---|---|---|---|---|
| humans | 1.18 [1.12, 1.23] | 1.02 [0.96, 1.08] | 0.98 [0.92, 1.03] | 0.20 [0.13, 0.28] | 0.29 [0.24, 0.33] | 1.49 | 0.119 [0.112, 0.126] | — |
| letter | 0.32 [0.28, 0.35] | 0.48 [0.43, 0.52] | 0.56 [0.51, 0.61] | -0.24 [-0.28, -0.20] | 0.08 [0.07, 0.10] | 0.96 | 0.050 [0.043, 0.058] | 0.52 [0.47, 0.56] |
| verbal | 0.13 [0.09, 0.18] | 0.91 [0.85, 0.97] | 0.55 [0.48, 0.62] | -0.42 [-0.48, -0.35] | 0.04 [0.03, 0.06] | 6.00 | 0.139 [0.119, 0.160] | 0.49 [0.44, 0.54] |

JSD between the letter and verbal read-outs of the same clip (bits): A 0.091 [0.075, 0.109], V 0.144 [0.131, 0.158], AV 0.107 [0.095, 0.121]

Entropies of model read-outs are vote-matched (the model's distribution sampled with each clip's number of human votes), so they are comparable with the humans' plug-in entropies. Top-choice agreement counts ties in the human majority as matches. The integration discrepancy is not noise-matched here; compare read-outs with each other rather than with the human row.

## Sampling-noise floor for the word read-out's combination discrepancy (added)
A simulated model that combines **exactly** by the human rule, read out with the same number of valid word samples per
clip, would show JSD(AV, human rule on own A, V) of 0.064 (true single-cue distributions = letter read-out) to 0.103
(= smoothed word read-out); observed 0.139. So the word read-out shows an **excess of about 0.04–0.08 bits**, larger than
the letter read-out's noise-matched excess on the full data (0.008).

## Reading
- **Robust across read-outs:** the mismatch (every read-out is worse than base rates in every version, JSD gaps similar or
  larger than with letters); the **reversed uncertainty pattern** (people become more certain from voice-only to
  voice+face, drop +0.26; the model becomes less certain under every read-out, −0.19 to −0.42); the low AV-gain share
  (0.04–0.12 vs humans 0.29–0.31; 0.21 only after artificial +0.5 smoothing); face/voice weights near 1 vs humans 1.5
  (letter 1.04, word 0.92).
- **Not fully robust:** "combination is near-human given the model's own single-cue answers." Under the word read-out the
  discrepancy exceeds its noise floor by 0.04–0.08 bits. Report it as read-out-dependent in magnitude.
- **Verbal (stated percentages) is not a usable read-out for this model:** 13–22% refusals ("I can't see the video"),
  and many answers are "Neutral: 100" (voice-only entropy 0.13); its weight ratio (6.0) reflects that, not perception.
