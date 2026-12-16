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
