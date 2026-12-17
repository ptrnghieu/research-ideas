# P1c: face blur and Neutral answers, MiniCPM-o 4.5, CREMA-D

600 clips with all four runs; face-only (V) answers; 95% intervals: cluster bootstrap over 91 actors.

| Face | Top answer = Neutral | Mean p(Neutral) | Δ top-Neutral share vs no blur |
|---|---|---|---|
| no blur | 0.79 [0.75, 0.82] | 0.72 [0.69, 0.75] | — |
| sigma 2 | 0.81 [0.78, 0.84] | 0.75 [0.72, 0.77] | 0.02 [0.00, 0.04] |
| sigma 4 | 0.83 [0.80, 0.86] | 0.79 [0.76, 0.81] | 0.04 [0.02, 0.07] |
| sigma 8 | 0.80 [0.77, 0.83] | 0.79 [0.75, 0.81] | 0.01 [-0.03, 0.06] |

**P1c NOT MET**: share rise at sigma 8 = 0.01 [-0.03, 0.06].
