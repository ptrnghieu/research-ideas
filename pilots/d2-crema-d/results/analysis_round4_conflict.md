# Round 4: conflicting cues (pre-registered P1a / P1b), run on the rented machine 2026-12-16

Output of analyze_conflict.py, copied from the run log (full .md files and raw pair runs come with the round-4 archive).
Share of dubbed pairs whose AV top emotion is the face's emotion (95% CI over actors).

| Model | Dataset | model | human rule on the model's own cues | human rule on people's votes | P1a (≤ 0.06) | P1b (≥ 0.15) |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | RAVDESS | 0.28 [0.25, 0.31] | 0.28 [0.25, 0.31] | 0.69 [0.65, 0.73] | met (0.001) | met (0.41) |
| MiniCPM-o 4.5 | RAVDESS | 0.27 [0.24, 0.31] | 0.22 [0.19, 0.25] | 0.69 | met (0.053) | met (0.42) |
| MiniCPM-o 2.6 | RAVDESS | 0.19 [0.17, 0.22] | 0.21 [0.19, 0.24] | 0.69 | met (0.020) | met (0.50) |
| Baichuan-Omni-1.5 | RAVDESS | 0.29 [0.26, 0.32] | 0.24 [0.21, 0.26] | 0.69 | met (0.052) | met (0.40) |
| MiniCPM-o 4.5 | CREMA-D | 0.31 [0.28, 0.35] | 0.19 [0.17, 0.21] | 0.61 [0.57, 0.65] | **not met (0.125)** | met (0.29) |
| (known before pre-registration) Qwen2.5-Omni / Baichuan / MiniCPM-o 2.6 | CREMA-D | 0.33 / 0.38 / — | 0.34 / 0.35 / — | 0.61 | met | met |

Voice's emotion wins (model / rule on own cues), RAVDESS: Qwen 0.18/0.14, MiniCPM-o 4.5 0.14/0.13, MiniCPM-o 2.6 0.12/0.15,
Baichuan 0.10/0.12; CREMA-D MiniCPM-o 4.5 0.17/0.17.
Same-emotion dubbing controls (share with the shared emotion on top, model / rule on own cues / rule on people):
RAVDESS Qwen 0.38/0.32/0.90, MiniCPM-o 4.5 0.26/0.22/0.90, MiniCPM-o 2.6 0.18/0.22/0.90, Baichuan 0.27/0.24/0.90;
CREMA-D MiniCPM-o 4.5 0.23/0.07/0.65.

Decision rule (pre-registered): keep "models resolve conflicts as people would, given their own cues" for a dataset if
P1a holds for >= 3 of 4 models.
- RAVDESS: 4/4 met (two close to the threshold: 0.052, 0.053) -> kept.
- CREMA-D: 3/4 met, but the three were known before the pre-registration; the one new test (MiniCPM-o 4.5) is NOT met:
  it lets the face win more often (0.31) than its own cues predict (0.19). Report this exception.
P1b met everywhere: people's votes would make the face win 0.61-0.69 of conflicts; the models 0.19-0.31.

## Added 2026-12-17: per-pair agreement (from the full archive; analyze_conflict.py, conflict_<model>_<dataset>.md)

Share of conflict pairs where the model's top AV emotion equals the rule's top emotion on the same pair
(shuffled = rule predictions permuted across pairs of the same actor, a chance baseline):

| Model | Dataset | rule on own cues | shuffled | rule on people's votes |
|---|---|---|---|---|
| Qwen2.5-Omni | RAVDESS | 0.75 [0.70, 0.80] | 0.38 | 0.31 |
| MiniCPM-o 4.5 | RAVDESS | 0.78 [0.74, 0.82] | 0.53 | 0.34 |
| MiniCPM-o 2.6 | RAVDESS | 0.83 [0.77, 0.88] | 0.69 | 0.22 |
| Baichuan-Omni-1.5 | RAVDESS | 0.78 [0.73, 0.82] | 0.46 | 0.35 |
| Qwen2.5-Omni | CREMA-D | 0.85 [0.82, 0.88] | 0.60 | 0.46 |
| MiniCPM-o 4.5 | CREMA-D | 0.78 [0.74, 0.81] | 0.74 | 0.47 |
| MiniCPM-o 2.6 | CREMA-D | 0.99 [0.98, 0.99] | 0.99 | 0.33 |
| Baichuan-Omni-1.5 | CREMA-D | 0.86 [0.84, 0.89] | 0.59 | 0.51 |

Reading: the rule on the model's own cues predicts the model's pick pair by pair well above chance for 6/8 cells
(+0.14 to +0.37 over shuffled). The two MiniCPMs on CREMA-D answer almost every pair with the same emotion
(Neutral), so the shuffled baseline is already 0.74-0.99 and the per-pair test is uninformative there.

## Added 2026-12-17: P1c (degraded face, MiniCPM-o 4.5) — NOT MET (analysis_p1c.md)

Top-Neutral share of face-only answers: 0.79 (no blur), 0.81 / 0.83 / 0.80 (sigma 2 / 4 / 8); rise at sigma 8 = 0.01
[-0.03, 0.06]. Mean p(Neutral) rises 0.72 -> 0.79. Ceiling: MiniCPM-o 4.5 already calls 79% of clear faces Neutral
(MiniCPM-o 2.6: 99%), so there is little room for a blur-induced rise. Blur makes its face answers more confident
(entropy 0.74 -> 0.37) and its AV answer does not shift reliance to the voice (0.55 -> 0.56; analysis_perspectives_minicpm45.md).
The paper's "blurred face read as Neutral" statement stays limited to Qwen2.5-Omni and Baichuan-Omni-1.5.
