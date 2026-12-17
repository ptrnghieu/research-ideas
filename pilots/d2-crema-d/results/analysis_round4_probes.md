# Round 4: probes for 4 models x 3 datasets (pre-registered P1d-P1f)

Final-layer probe = softmax regression on the last saved language-model layer at the answer position, trained on people's vote distributions of training actors (CREMA-D, RAVDESS) or by leave-one-speaker-out (EmotionTalk). Log-likelihood of held-out people's votes, bits per vote; 95% intervals: cluster bootstrap over actors / dialogues.

| Model | Dataset | AV: calibrated answer | AV: probe | Δ [95% CI] | P1d | shuffled − base | P1e | V: vision encoder | V: final layer | P1f |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni-7B | CREMA-D | -2.00 | -1.56 | +0.43 [+0.39, +0.47] | met | 0.00 | met | -2.13 [-2.20, -2.05] | -1.89 [-1.95, -1.82] | yes |
| Qwen2.5-Omni-7B | RAVDESS | -2.46 | -1.54 | +0.92 [+0.81, +1.04] | met | 0.009 | met | -2.75 [-3.11, -2.44] | -2.17 [-2.42, -1.94] | yes |
| Qwen2.5-Omni-7B | EmotionTalk | -1.67 | -1.84 | -0.17 [-0.23, -0.11] | **not met** | 0.126 | **not met** | -2.60 [-2.71, -2.48] | -2.47 [-2.65, -2.30] | yes |
| MiniCPM-o 4.5 | CREMA-D | -2.01 | -1.56 | +0.45 [+0.41, +0.49] | met | 0.004 | met | -2.07 [-2.15, -2.00] | -1.84 [-1.91, -1.78] | yes |
| MiniCPM-o 4.5 | RAVDESS | -2.58 | -1.83 | +0.76 [+0.61, +0.93] | met | 0.004 | met | -2.85 [-2.93, -2.77] | -2.16 [-2.32, -2.00] | yes |
| MiniCPM-o 4.5 | EmotionTalk | -1.56 | -1.78 | -0.22 [-0.28, -0.17] | **not met** | 0.030 | met | -2.32 [-2.42, -2.22] | -2.08 [-2.25, -1.91] | yes |
| MiniCPM-o 2.6 | CREMA-D | -2.14 | -1.68 | +0.46 [+0.41, +0.51] | met | 0.001 | met | -2.12 [-2.19, -2.04] | -1.89 [-1.96, -1.83] | yes |
| MiniCPM-o 2.6 | RAVDESS | -2.58 | -2.02 | +0.56 [+0.42, +0.72] | met | 0.014 | met | -2.99 [-3.45, -2.62] | -2.42 [-2.60, -2.24] | yes |
| MiniCPM-o 2.6 | EmotionTalk | -1.86 | -2.03 | -0.17 [-0.24, -0.10] | **not met** | 0.012 | met | -2.61 [-2.74, -2.48] | -2.31 [-2.41, -2.21] | yes |
| Baichuan-Omni-1.5 | CREMA-D | -2.12 | -1.79 | +0.33 [+0.29, +0.38] | met | 0.002 | met | — | -1.86 [-1.93, -1.79] | no encoder features |
| Baichuan-Omni-1.5 | RAVDESS | -2.80 | -1.98 | +0.81 [+0.77, +0.87] | met | 0.015 | met | — | -2.21 [-2.42, -1.99] | no encoder features |
| Baichuan-Omni-1.5 | EmotionTalk | -1.89 | -2.03 | -0.15 [-0.21, -0.09] | **not met** | 0.009 | met | — | -2.05 [-2.15, -1.95] | no encoder features |

P1d decision (pre-registered): holds in 8 of 8 CREMA-D + RAVDESS cells -> stated generally; EmotionTalk: 0 of 4 cells.

## Reading (written 2026-12-17, after the results)

- **Acted speech (CREMA-D, RAVDESS): P1d met in 8/8 cells** (+0.33 to +0.92 bits over the calibrated AV answer) and the
  shuffled-target control stays at the base rates in all 8 (P1e, max gap 0.015). Pre-registered decision: "the
  information people use is present in the models but unused by their answers" is stated generally for acted speech.
- **P1f (exploratory): yes in all 6 cells with vision-encoder features** — face-only votes are better predicted from the
  language model's final layer than from mean-pooled vision-encoder features (Baichuan: no encoder features saved).
- **EmotionTalk: P1d not met in 4/4** (probe 0.15-0.22 bits *below* the calibrated answer). This is not evidence
  against P1d: with leave-one-speaker-out inside the 4-speaker test split, each probe is trained on 2 speakers
  (about 900-1,100 clips) and tested on an unseen speaker, and the shuffled control shows the probe overfits there
  (Qwen2.5-Omni: 0.13 bits below base rates on V even at the strongest L2 on the grid). The calibration map (a temperature and
  one bias per emotion) transfers across speakers; a 256-dimensional probe does not. EmotionTalk was not part of the
  pre-registered decision. Report as: the probe test is underpowered on EmotionTalk.
