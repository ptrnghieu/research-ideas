# Perception vs combination, in one unit: log-likelihood of people's AV votes (bits per vote) — calibrated model answers

H = human rule on people's A and V votes; R = human rule on the model's A and V answers; M = the model's AV answer. Perception part = H − R; combination part = R − M (negative = the model's own combination beats the human rule applied to its cues). Human rule cross-fitted (5 folds). 95% intervals: cluster bootstrap.

| Model | Dataset | clips | H | R | M | total gap H − M | perception H − R | combination R − M | perception share |
|---|---|---|---|---|---|---|---|---|---|
| letter | CREMA-D | 600 | -1.45 [-1.50, -1.39] | -1.91 [-1.97, -1.84] | -2.00 [-2.06, -1.93] | 0.55 [0.49, 0.61] | 0.46 [0.40, 0.52] | 0.09 [0.06, 0.13] | 84% |
| sampled word | CREMA-D | 600 | -1.45 [-1.50, -1.38] | -2.18 [-2.24, -2.12] | -2.30 [-2.35, -2.25] | 0.86 [0.80, 0.91] | 0.74 [0.67, 0.80] | 0.12 [0.07, 0.17] | 86% |
