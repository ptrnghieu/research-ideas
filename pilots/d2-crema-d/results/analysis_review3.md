# Review 3 checks (CREMA-D, RAVDESS; bits per AV vote)

## A. Split of the fine-tuned models, including the AV-only adapter (calibrated answers; 19 CREMA-D test actors)

| Model | H | R | M | gap H−M | perception H−R | combination R−M | Shapley perception | Shapley combination |
|---|---|---|---|---|---|---|---|---|
| zero-shot | -1.47 | -1.94 | -2.00 | 0.54 [0.49, 0.59] | 0.47 [0.40, 0.53] | 0.06 [0.04, 0.10] | 0.48 [0.42, 0.53] | 0.06 [0.04, 0.07] |
| single-cue s0 | -1.47 | -1.55 | -1.59 | 0.13 [0.08, 0.17] | 0.09 [0.04, 0.14] | 0.04 [-0.00, 0.08] | 0.10 [0.05, 0.14] | 0.03 [0.01, 0.05] |
| all conditions s0 | -1.47 | -1.54 | -1.43 | -0.03 [-0.06, -0.01] | 0.08 [0.04, 0.12] | -0.11 [-0.15, -0.08] | 0.00 [-0.03, 0.03] | -0.03 [-0.05, -0.02] |
| AV-only s0 | -1.47 | -1.58 | -1.44 | -0.02 [-0.05, 0.00] | 0.11 [0.07, 0.15] | -0.13 [-0.17, -0.11] | 0.01 [-0.02, 0.04] | -0.04 [-0.05, -0.02] |

Raw answers:

| Model | H | R | M | gap H−M | perception H−R | combination R−M | Shapley perception | Shapley combination |
|---|---|---|---|---|---|---|---|---|
| zero-shot | -1.47 | -4.09 | -3.28 | 1.81 [1.68, 1.94] | 2.62 [2.38, 2.87] | -0.81 [-0.94, -0.69] | 2.12 [1.93, 2.31] | -0.31 [-0.37, -0.24] |
| single-cue s0 | -1.47 | -1.57 | -1.63 | 0.16 [0.11, 0.22] | 0.11 [0.06, 0.16] | 0.05 [0.01, 0.10] | 0.07 [0.03, 0.11] | 0.09 [0.06, 0.12] |
| all conditions s0 | -1.47 | -1.58 | -1.43 | -0.04 [-0.06, -0.01] | 0.11 [0.07, 0.16] | -0.15 [-0.19, -0.12] | 0.00 [-0.03, 0.03] | -0.04 [-0.06, -0.02] |
| AV-only s0 | -1.47 | -1.66 | -1.44 | -0.02 [-0.05, 0.01] | 0.20 [0.14, 0.26] | -0.22 [-0.26, -0.18] | 0.03 [-0.01, 0.08] | -0.06 [-0.08, -0.03] |

## B. Face share of the perception gap: human rule with free vs tied weights (calibrated answers)

| Model | Dataset | face share, free weights | face share, tied weights | perception H−R free / tied |
|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 69% [67%, 71%] | 63% [61%, 66%] | 0.47 / 0.44 |
| MiniCPM-o 4.5 | CREMA-D | 65% [63%, 67%] | 58% [56%, 60%] | 0.56 / 0.54 |
| MiniCPM-o 2.6 | CREMA-D | 67% [66%, 69%] | 61% [59%, 62%] | 0.63 / 0.61 |
| Baichuan-Omni-1.5 | CREMA-D | 61% [59%, 62%] | 54% [52%, 56%] | 0.64 / 0.63 |
| Qwen2.5-Omni | RAVDESS | 66% [64%, 68%] | 57% [55%, 60%] | 1.30 / 1.27 |
| MiniCPM-o 4.5 | RAVDESS | 63% [60%, 65%] | 54% [52%, 57%] | 1.52 / 1.50 |
| MiniCPM-o 2.6 | RAVDESS | 64% [61%, 66%] | 55% [53%, 57%] | 1.42 / 1.40 |
| Baichuan-Omni-1.5 | RAVDESS | 64% [62%, 65%] | 56% [53%, 58%] | 1.65 / 1.63 |

## C. Conflicting cues: which rule, applied to the model's own A and V, reproduces its AV answer? (raw answers)

| Model | Dataset | rule | w_A, w_V | face wins | same top emotion as the model |
|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | model's AV answer | — | 0.33 [0.30, 0.36] | — |
| Qwen2.5-Omni | CREMA-D | human rule | 0.63, 0.94 | 0.34 [0.31, 0.37] | 0.85 [0.82, 0.88] |
| Qwen2.5-Omni | CREMA-D | human rule, tied weights | 0.82, 0.82 | 0.29 [0.26, 0.32] | 0.82 [0.78, 0.85] |
| Qwen2.5-Omni | CREMA-D | product rule (w=1, no bias) | 1.00, 1.00 | 0.25 [0.23, 0.28] | 0.78 [0.74, 0.82] |
| Qwen2.5-Omni | CREMA-D | model's own rule | 0.48, 0.49 | 0.32 [0.29, 0.35] | 0.85 [0.82, 0.88] |
| MiniCPM-o 4.5 | CREMA-D | model's AV answer | — | 0.31 [0.28, 0.35] | — |
| MiniCPM-o 4.5 | CREMA-D | human rule | 0.63, 0.94 | 0.19 [0.17, 0.21] | 0.78 [0.74, 0.81] |
| MiniCPM-o 4.5 | CREMA-D | human rule, tied weights | 0.82, 0.82 | 0.18 [0.16, 0.21] | 0.77 [0.73, 0.80] |
| MiniCPM-o 4.5 | CREMA-D | product rule (w=1, no bias) | 1.00, 1.00 | 0.17 [0.15, 0.19] | 0.76 [0.72, 0.79] |
| MiniCPM-o 4.5 | CREMA-D | model's own rule | 0.81, 0.91 | 0.26 [0.24, 0.29] | 0.86 [0.84, 0.89] |
| MiniCPM-o 2.6 | CREMA-D | model's AV answer | — | 0.18 [0.16, 0.20] | — |
| MiniCPM-o 2.6 | CREMA-D | human rule | 0.63, 0.94 | 0.17 [0.15, 0.19] | 0.99 [0.98, 1.00] |
| MiniCPM-o 2.6 | CREMA-D | human rule, tied weights | 0.82, 0.82 | 0.17 [0.15, 0.19] | 0.99 [0.98, 1.00] |
| MiniCPM-o 2.6 | CREMA-D | product rule (w=1, no bias) | 1.00, 1.00 | 0.17 [0.15, 0.19] | 0.99 [0.98, 0.99] |
| MiniCPM-o 2.6 | CREMA-D | model's own rule | 0.17, 0.86 | 0.17 [0.15, 0.20] | 0.99 [0.98, 1.00] |
| Baichuan-Omni-1.5 | CREMA-D | model's AV answer | — | 0.38 [0.35, 0.42] | — |
| Baichuan-Omni-1.5 | CREMA-D | human rule | 0.63, 0.94 | 0.35 [0.31, 0.38] | 0.86 [0.84, 0.89] |
| Baichuan-Omni-1.5 | CREMA-D | human rule, tied weights | 0.82, 0.82 | 0.32 [0.29, 0.35] | 0.83 [0.79, 0.85] |
| Baichuan-Omni-1.5 | CREMA-D | product rule (w=1, no bias) | 1.00, 1.00 | 0.27 [0.24, 0.30] | 0.77 [0.74, 0.80] |
| Baichuan-Omni-1.5 | CREMA-D | model's own rule | 0.31, 0.89 | 0.38 [0.34, 0.41] | 0.91 [0.88, 0.93] |
| Qwen2.5-Omni | RAVDESS | model's AV answer | — | 0.28 [0.25, 0.31] | — |
| Qwen2.5-Omni | RAVDESS | human rule | 0.73, 1.08 | 0.28 [0.25, 0.31] | 0.75 [0.71, 0.80] |
| Qwen2.5-Omni | RAVDESS | human rule, tied weights | 0.92, 0.92 | 0.24 [0.21, 0.27] | 0.70 [0.66, 0.75] |
| Qwen2.5-Omni | RAVDESS | product rule (w=1, no bias) | 1.00, 1.00 | 0.22 [0.20, 0.25] | 0.66 [0.61, 0.71] |
| Qwen2.5-Omni | RAVDESS | model's own rule | 0.42, 0.50 | 0.29 [0.26, 0.32] | 0.83 [0.80, 0.86] |
| MiniCPM-o 4.5 | RAVDESS | model's AV answer | — | 0.27 [0.25, 0.31] | — |
| MiniCPM-o 4.5 | RAVDESS | human rule | 0.73, 1.08 | 0.22 [0.20, 0.25] | 0.78 [0.74, 0.82] |
| MiniCPM-o 4.5 | RAVDESS | human rule, tied weights | 0.92, 0.92 | 0.20 [0.18, 0.23] | 0.73 [0.68, 0.77] |
| MiniCPM-o 4.5 | RAVDESS | product rule (w=1, no bias) | 1.00, 1.00 | 0.19 [0.17, 0.21] | 0.69 [0.64, 0.74] |
| MiniCPM-o 4.5 | RAVDESS | model's own rule | 0.61, 0.86 | 0.27 [0.24, 0.31] | 0.87 [0.84, 0.90] |
| MiniCPM-o 2.6 | RAVDESS | model's AV answer | — | 0.19 [0.17, 0.22] | — |
| MiniCPM-o 2.6 | RAVDESS | human rule | 0.73, 1.08 | 0.21 [0.19, 0.24] | 0.83 [0.78, 0.88] |
| MiniCPM-o 2.6 | RAVDESS | human rule, tied weights | 0.92, 0.92 | 0.22 [0.20, 0.25] | 0.73 [0.67, 0.78] |
| MiniCPM-o 2.6 | RAVDESS | product rule (w=1, no bias) | 1.00, 1.00 | 0.18 [0.16, 0.20] | 0.80 [0.75, 0.85] |
| MiniCPM-o 2.6 | RAVDESS | model's own rule | 0.22, 0.90 | 0.20 [0.17, 0.22] | 0.97 [0.95, 0.98] |
| Baichuan-Omni-1.5 | RAVDESS | model's AV answer | — | 0.29 [0.26, 0.32] | — |
| Baichuan-Omni-1.5 | RAVDESS | human rule | 0.73, 1.08 | 0.24 [0.21, 0.26] | 0.78 [0.74, 0.82] |
| Baichuan-Omni-1.5 | RAVDESS | human rule, tied weights | 0.92, 0.92 | 0.23 [0.20, 0.25] | 0.71 [0.66, 0.76] |
| Baichuan-Omni-1.5 | RAVDESS | product rule (w=1, no bias) | 1.00, 1.00 | 0.20 [0.18, 0.22] | 0.64 [0.58, 0.68] |
| Baichuan-Omni-1.5 | RAVDESS | model's own rule | 0.11, 0.89 | 0.28 [0.25, 0.31] | 0.93 [0.92, 0.95] |

## D. Shapley split with temperature-only calibration of the AV answer

| Model | Dataset | gap H−M | Shapley perception | Shapley combination | share (temp-only AV) | share (paper) |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.78 [0.75, 0.81] | 0.42 [0.40, 0.45] | 0.36 [0.34, 0.38] | 54% | 88% |
| MiniCPM-o 4.5 | CREMA-D | 0.80 [0.77, 0.83] | 0.48 [0.46, 0.51] | 0.32 [0.30, 0.34] | 60% | 96% |
| MiniCPM-o 2.6 | CREMA-D | 0.99 [0.95, 1.03] | 0.41 [0.38, 0.43] | 0.58 [0.55, 0.62] | 41% | 92% |
| Baichuan-Omni-1.5 | CREMA-D | 0.81 [0.77, 0.84] | 0.63 [0.60, 0.66] | 0.18 [0.16, 0.19] | 78% | 83% |
| Qwen2.5-Omni | RAVDESS | 1.52 [1.42, 1.62] | 1.16 [1.08, 1.24] | 0.36 [0.33, 0.40] | 76% | 91% |
| MiniCPM-o 4.5 | RAVDESS | 1.66 [1.60, 1.71] | 1.23 [1.18, 1.29] | 0.42 [0.40, 0.44] | 75% | 100% |
| MiniCPM-o 2.6 | RAVDESS | 1.74 [1.66, 1.81] | 1.05 [0.99, 1.11] | 0.69 [0.65, 0.73] | 60% | 96% |
| Baichuan-Omni-1.5 | RAVDESS | 1.80 [1.72, 1.86] | 1.31 [1.24, 1.38] | 0.49 [0.46, 0.52] | 73% | 87% |

## D2. Shapley split with temperature-only calibration in all three conditions (symmetric; D above is asymmetric: A,V temp+bias, AV temp only)

| Model | Dataset | gap H−M | Shapley perception | Shapley combination | share | cue-first share |
|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.78 [0.75, 0.82] | 0.68 [0.65, 0.71] | 0.10 [0.10, 0.11] | 87% | 88% |
| MiniCPM-o 4.5 | CREMA-D | 0.80 [0.77, 0.84] | 0.82 [0.78, 0.85] | -0.02 [-0.02, -0.01] | 102% | 112% |
| MiniCPM-o 2.6 | CREMA-D | 0.99 [0.95, 1.03] | 0.92 [0.88, 0.97] | 0.07 [0.06, 0.07] | 93% | 98% |
| Baichuan-Omni-1.5 | CREMA-D | 0.81 [0.77, 0.84] | 0.78 [0.75, 0.82] | 0.02 [0.02, 0.03] | 97% | 101% |
| Qwen2.5-Omni | RAVDESS | 1.52 [1.43, 1.61] | 1.44 [1.37, 1.51] | 0.08 [0.05, 0.11] | 95% | 96% |
| MiniCPM-o 4.5 | RAVDESS | 1.66 [1.60, 1.70] | 1.67 [1.62, 1.72] | -0.01 [-0.03, -0.00] | 101% | 104% |
| MiniCPM-o 2.6 | RAVDESS | 1.74 [1.67, 1.81] | 1.70 [1.62, 1.76] | 0.04 [0.03, 0.05] | 98% | 102% |
| Baichuan-Omni-1.5 | RAVDESS | 1.80 [1.73, 1.87] | 1.57 [1.50, 1.63] | 0.23 [0.22, 0.25] | 87% | 95% |

## E. Every adapter's scores, raw and calibrated (cross-fitted over the 19 test actors), and calibrated gain over calibrated zero-shot

```
zero-shot 1557 raw A -3.48 V -3.37 AV -3.28 | calibrated A -2.04 V -2.02 AV -2.00
single-cue s0 1557 raw A -1.66 V -1.82 AV -1.63 | calibrated A -1.66 V -1.81 AV -1.59
single-cue s1 1557 raw A -1.67 V -1.84 AV -1.64 | calibrated A -1.66 V -1.82 AV -1.58
single-cue s2 1557 raw A -1.67 V -1.82 AV -1.66 | calibrated A -1.67 V -1.81 AV -1.60
all s0 1557 raw A -1.66 V -1.82 AV -1.43 | calibrated A -1.66 V -1.81 AV -1.43
all s1 1557 raw A -1.66 V -1.85 AV -1.44 | calibrated A -1.66 V -1.82 AV -1.45
all s2 1557 raw A -1.66 V -1.86 AV -1.44 | calibrated A -1.66 V -1.82 AV -1.44
AV-only s0 1557 raw A -1.97 V -2.02 AV -1.44 | calibrated A -1.73 V -1.87 AV -1.44
single-cue s0 calibrated gain over calibrated zero-shot: A 0.38 [0.35, 0.42] V 0.20 [0.16, 0.24] AV 0.41 [0.36, 0.45]
single-cue s1 calibrated gain over calibrated zero-shot: A 0.38 [0.34, 0.41] V 0.19 [0.15, 0.24] AV 0.42 [0.38, 0.46]
single-cue s2 calibrated gain over calibrated zero-shot: A 0.37 [0.34, 0.41] V 0.20 [0.16, 0.24] AV 0.40 [0.35, 0.44]
all s0 calibrated gain over calibrated zero-shot: A 0.38 [0.35, 0.42] V 0.21 [0.16, 0.24] AV 0.57 [0.53, 0.61]
all s1 calibrated gain over calibrated zero-shot: A 0.39 [0.35, 0.42] V 0.20 [0.15, 0.24] AV 0.56 [0.52, 0.59]
all s2 calibrated gain over calibrated zero-shot: A 0.38 [0.35, 0.42] V 0.19 [0.15, 0.24] AV 0.56 [0.52, 0.60]
AV-only s0 calibrated gain over calibrated zero-shot: A 0.32 [0.28, 0.35] V 0.14 [0.11, 0.17] AV 0.56 [0.52, 0.60]
```

## Reading

- A + E: the AV-only adapter's single-cue answers are badly calibrated (raw A −1.97, V −2.02), but once calibrated like
  every other model's answers they improve over calibrated zero-shot by +0.32 (A) and +0.14 (V), i.e. 84% and 70% of the
  single-cue adapters' gains (+0.38, +0.20). Its split: perception 0.11 (zero-shot 0.47; single-cue adapter 0.09).
  The "one-way transfer" reported in Table 3 (AV-only row = raw gain + calibrated zero-shot) compared an uncalibrated
  adapter with calibrated zero-shot answers. With calibration applied to both, transfer runs both ways: training on any
  condition improves the shared single-cue judgement.
- B: with tied rule weights the face share falls from 61–69% to 54–63%; still above half for every model and dataset.
- C: every rule applied to the model's own A and V predicts few face wins (17–38%) versus 61–69% from people's votes,
  so the low face-win rate follows from the single-cue answers whatever the weights. The model's own rule reproduces the
  model best (per-pair 0.83–0.93 excluding MiniCPM-o 2.6); the human rule is closer than tied or product rules.
- D vs D2: the 41–78% shares in D come from calibrating A,V with biases but AV without. With the same (temperature-only)
  calibration for all three conditions the perception share is 87–102%, in line with the paper's 83–100%.
