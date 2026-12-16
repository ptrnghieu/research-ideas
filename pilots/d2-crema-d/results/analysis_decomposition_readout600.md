# Perception vs combination, in one unit: log-likelihood of people's AV votes (bits per vote)

H = human rule on people's A and V votes; R = human rule on the model's A and V answers; M = the model's AV answer. Perception part = H − R; combination part = R − M (negative = the model's own combination beats the human rule applied to its cues). Human rule cross-fitted (5 folds). 95% intervals: cluster bootstrap.

| Model | Dataset | clips | H | R | M | total gap H − M | perception H − R | combination R − M | perception share |
|---|---|---|---|---|---|---|---|---|---|
| letter | CREMA-D | 600 | -1.45 [-1.50, -1.39] | -4.01 [-4.21, -3.80] | -3.26 [-3.42, -3.09] | 1.81 [1.66, 1.96] | 2.57 [2.36, 2.76] | -0.75 [-0.87, -0.65] | 142% |
| sampled word | CREMA-D | 600 | -1.45 [-1.50, -1.38] | -4.72 [-4.93, -4.49] | -3.84 [-4.05, -3.64] | 2.40 [2.19, 2.57] | 3.28 [3.05, 3.48] | -0.88 [-1.05, -0.71] | 137% |
