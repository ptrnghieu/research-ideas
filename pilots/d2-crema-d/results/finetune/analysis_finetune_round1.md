# Fine-tuning test: Qwen2.5-Omni-7B, CREMA-D test actors (1557 clips, 19 actors)

Log-likelihood of human votes (bits per vote, higher is better); 95% intervals: cluster bootstrap over test actors. Calibration and the human rule are fitted on the 62 training actors only.

| Predictor | A | V | AV | JSD gap above noise ceiling (AV) |
|---|---|---|---|---|
| zero-shot | -3.48 [-3.66, -3.31] | -3.37 [-3.56, -3.16] | -3.28 [-3.44, -3.11] | 0.259 [0.239, 0.278] |
| zero-shot + calibration | -2.04 [-2.10, -1.98] | -2.01 [-2.06, -1.95] | -2.00 [-2.07, -1.93] | 0.234 [0.220, 0.249] |
| training-free (cal A, cal V → human rule) | -2.04 [-2.10, -1.98] | -2.01 [-2.06, -1.95] | -1.92 [-1.98, -1.85] | 0.211 [0.195, 0.226] |
| fine-tuned: percep_s0 | -1.66 [-1.70, -1.62] | -1.82 [-1.89, -1.76] | -1.63 [-1.69, -1.56] | 0.138 [0.124, 0.152] |
| fine-tuned: all_s0 | -1.66 [-1.70, -1.62] | -1.82 [-1.90, -1.75] | -1.43 [-1.51, -1.34] | 0.058 [0.051, 0.065] |
| one human rater predicted from the others | — | — | -1.47 [-1.55, -1.39] | — |

## Pre-registered criterion (AV log-likelihood differences, perception-only run)

- **percep_s0** − zero-shot: 1.65 [1.52, 1.78]; − zero-shot + calibration: 0.37 [0.33, 0.40]; − training-free method: 0.29 [0.25, 0.33] → criterion **met**
- percep_s0 − all_s0 (AV; how much of the all-versions gain perception-only captures): -0.20 [-0.24, -0.16]

## Combination after fine-tuning (test actors)

| Predictor | AV-gain share (matched votes) | JSD(AV, human rule on own A, V) |
|---|---|---|
| humans | 0.36 [0.34, 0.39] | 0.130 [0.123, 0.136] |
| zero-shot | 0.10 [0.09, 0.12] | 0.055 [0.050, 0.061] |
| fine-tuned: percep_s0 | 0.21 [0.19, 0.22] | 0.039 [0.036, 0.041] |
| fine-tuned: all_s0 | 0.37 [0.35, 0.39] | 0.031 [0.026, 0.036] |

## EmotionTalk zero-shot transfer (6 shared emotions; Surprise votes removed; 1929 clips, 84 dialogues)

| Model | T | A | V | AV |
|---|---|---|---|---|
| zero-shot | -2.55 [-2.69, -2.41] | -1.69 [-1.79, -1.57] | -2.92 [-3.28, -2.54] | -1.63 [-1.80, -1.48] |
| fine-tuned: percep_s0 | -1.71 [-1.80, -1.63] | -1.43 [-1.50, -1.35] | -1.92 [-2.05, -1.80] | -1.40 [-1.48, -1.33] |
| fine-tuned: all_s0 | -1.75 [-1.83, -1.68] | -1.47 [-1.54, -1.40] | -2.00 [-2.14, -1.85] | -1.53 [-1.61, -1.44] |

fine-tuned: percep_s0 − zero-shot, AV: 0.22 [0.12, 0.32]

fine-tuned: all_s0 − zero-shot, AV: 0.10 [-0.01, 0.22]

Clips whose only votes were Surprise are left out of that mode's average.

## Control: is the EmotionTalk transfer just re-calibration?
CREMA-D-fitted calibration (temperature + per-emotion bias per version, training actors) applied to the zero-shot
EmotionTalk answers (6 emotions):

| Version | zero-shot | + CREMA-D calibration | perception-only FT | FT − calibration transfer |
|---|---|---|---|---|
| A | −1.69 | −1.81 | −1.43 | +0.38 [0.33, 0.42] |
| V | −2.92 | −1.95 | −1.92 | +0.02 [−0.02, 0.07] |
| AV | −1.63 | −2.06 | −1.40 | +0.66 [0.55, 0.76] |

Calibration transfer explains the face-only gain but *hurts* voice and AV; the fine-tuned model improves them.

## Conclusions (round 1, one seed each; seeds 1–2 running)
1. **Pre-registered criterion met.** Training on voice-only and face-only clips only improves the never-trained AV
   judgement on unseen actors by 1.65 bits/vote over zero-shot [1.52, 1.78], 0.37 over post-hoc calibration [0.33, 0.40]
   and 0.29 over the training-free composition [0.25, 0.33].
2. **Perception-only captures ~89% of the AV gain of training on all versions** (1.65 of 1.85 bits); the remaining gap is
   0.20 [0.16, 0.24]. Training on all versions reaches human-level AV agreement (−1.43 vs one rater predicted from the
   others −1.47; JSD gap 0.058).
3. **The AV-gain share doubles without AV training** (0.10 → 0.21; humans 0.36), and the AV answer becomes more consistent
   with the human combination rule applied to the model's own A and V (JSD 0.055 → 0.039). Training on all versions reaches
   the human gain share (0.37). So: perception explains most of the log-likelihood gap, while about half of the
   integration benefit needs AV training — combination matters too, just less.
4. **Zero-shot transfer to EmotionTalk (Chinese, conversational, 6 shared emotions):** perception-only improves every
   condition (AV +0.22 [0.12, 0.32] over zero-shot; text-only −2.55 → −1.71), beyond CREMA-D calibration transfer for voice
   and AV. Training on all versions transfers less (AV +0.10 [−0.01, 0.22]), i.e. AV training on acted CREMA-D partly
   overfits that dataset.

Caveats: one seed per run (seeds 1–2 in progress); 19 test actors; the 12 CREMA-D sentences appear in every split.
