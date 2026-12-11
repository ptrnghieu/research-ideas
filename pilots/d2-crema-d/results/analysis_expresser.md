# Model-human gap by expresser group (CREMA-D, 7441 clips, 91 actors)

Same protocol and rater pool for every expresser; groups from VideoDemographics.csv. Bits per vote; 95% intervals: cluster bootstrap over actors (within group; differences: two-sample).

Columns: **human hit** = share of human votes on the intended emotion; **model hit** = model's top answer is the intended emotion; **gap** = model log-likelihood of the votes − one human predicted from the others (more negative = further from people); **Δ gap** = gap minus the reference group's gap.

## Race (reference: Caucasian)

### A

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Caucasian | 61 | 0.39 [0.37, 0.41] | 0.22 [0.21, 0.24] | -1.77 [-1.87, -1.68] | — | 0.16 [0.16, 0.16] | -2.60 [-2.73, -2.48] | — |
| African American | 22 | 0.40 [0.37, 0.42] | 0.22 [0.20, 0.25] | -1.72 [-1.86, -1.58] | 0.05 [-0.13, 0.23] | 0.16 [0.15, 0.17] | -2.55 [-2.73, -2.39] | 0.05 [-0.17, 0.25] |
| Asian | 7 | 0.36 [0.32, 0.40] | 0.21 [0.18, 0.24] | -1.77 [-2.04, -1.47] | -0.00 [-0.28, 0.30] | 0.15 [0.15, 0.16] | -2.66 [-3.03, -2.23] | -0.06 [-0.46, 0.40] |

### V

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Caucasian | 61 | 0.57 [0.55, 0.59] | 0.40 [0.38, 0.42] | -1.76 [-1.86, -1.66] | — | 0.26 [0.24, 0.28] | -2.31 [-2.42, -2.18] | — |
| African American | 22 | 0.57 [0.53, 0.60] | 0.40 [0.37, 0.44] | -1.70 [-1.92, -1.49] | 0.06 [-0.18, 0.28] | 0.30 [0.27, 0.33] | -2.11 [-2.38, -1.86] | 0.19 [-0.10, 0.47] |
| Asian | 7 | 0.54 [0.50, 0.59] | 0.40 [0.35, 0.45] | -1.91 [-2.34, -1.48] | -0.16 [-0.59, 0.29] | 0.28 [0.25, 0.31] | -2.20 [-2.48, -1.90] | 0.10 [-0.21, 0.43] |

### AV

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Caucasian | 61 | 0.63 [0.60, 0.65] | 0.36 [0.34, 0.38] | -1.82 [-1.90, -1.73] | — | 0.32 [0.30, 0.35] | -2.52 [-2.67, -2.39] | — |
| African American | 22 | 0.63 [0.60, 0.66] | 0.35 [0.32, 0.38] | -1.83 [-2.00, -1.67] | -0.01 [-0.21, 0.17] | 0.35 [0.31, 0.38] | -2.29 [-2.57, -2.04] | 0.24 [-0.07, 0.52] |
| Asian | 7 | 0.61 [0.58, 0.64] | 0.36 [0.30, 0.41] | -1.97 [-2.17, -1.76] | -0.16 [-0.38, 0.07] | 0.32 [0.28, 0.37] | -2.68 [-2.93, -2.41] | -0.16 [-0.45, 0.14] |

## Ethnicity (reference: Not Hispanic)

### A

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Not Hispanic | 81 | 0.39 [0.38, 0.41] | 0.22 [0.21, 0.23] | -1.80 [-1.88, -1.72] | — | 0.16 [0.15, 0.16] | -2.63 [-2.72, -2.53] | — |
| Hispanic | 10 | 0.39 [0.34, 0.44] | 0.24 [0.20, 0.29] | -1.48 [-1.74, -1.22] | 0.31 [0.03, 0.60] | 0.17 [0.15, 0.18] | -2.27 [-2.61, -1.85] | 0.36 [0.02, 0.79] |

### V

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Not Hispanic | 81 | 0.57 [0.55, 0.59] | 0.40 [0.38, 0.42] | -1.78 [-1.88, -1.69] | — | 0.27 [0.25, 0.29] | -2.30 [-2.41, -2.19] | — |
| Hispanic | 10 | 0.54 [0.48, 0.59] | 0.41 [0.35, 0.45] | -1.48 [-1.68, -1.25] | 0.31 [0.08, 0.55] | 0.28 [0.24, 0.31] | -1.80 [-1.99, -1.61] | 0.50 [0.28, 0.72] |

### AV

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Not Hispanic | 81 | 0.63 [0.61, 0.64] | 0.36 [0.34, 0.38] | -1.87 [-1.95, -1.80] | — | 0.32 [0.30, 0.34] | -2.53 [-2.66, -2.41] | — |
| Hispanic | 10 | 0.60 [0.54, 0.66] | 0.37 [0.32, 0.42] | -1.44 [-1.59, -1.29] | 0.44 [0.28, 0.60] | 0.35 [0.30, 0.40] | -1.93 [-2.22, -1.65] | 0.61 [0.29, 0.91] |

## Sex (reference: Male)

### A

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Male | 48 | 0.37 [0.35, 0.39] | 0.22 [0.20, 0.23] | -1.67 [-1.78, -1.56] | — | 0.16 [0.15, 0.16] | -2.57 [-2.71, -2.42] | — |
| Female | 43 | 0.41 [0.40, 0.43] | 0.23 [0.21, 0.25] | -1.86 [-1.97, -1.75] | -0.19 [-0.35, -0.04] | 0.16 [0.16, 0.17] | -2.62 [-2.74, -2.49] | -0.05 [-0.23, 0.13] |

### V

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Male | 48 | 0.54 [0.52, 0.57] | 0.37 [0.35, 0.39] | -1.73 [-1.86, -1.61] | — | 0.25 [0.23, 0.26] | -2.30 [-2.45, -2.14] | — |
| Female | 43 | 0.60 [0.57, 0.62] | 0.43 [0.41, 0.46] | -1.77 [-1.90, -1.64] | -0.03 [-0.22, 0.15] | 0.30 [0.27, 0.32] | -2.18 [-2.33, -2.03] | 0.12 [-0.11, 0.34] |

### AV

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| Male | 48 | 0.60 [0.57, 0.62] | 0.33 [0.31, 0.35] | -1.85 [-1.94, -1.76] | — | 0.30 [0.27, 0.32] | -2.61 [-2.76, -2.45] | — |
| Female | 43 | 0.66 [0.63, 0.68] | 0.39 [0.37, 0.42] | -1.80 [-1.92, -1.69] | 0.04 [-0.12, 0.20] | 0.36 [0.34, 0.39] | -2.31 [-2.47, -2.14] | 0.31 [0.08, 0.53] |

## Age group (reference: 20-30)

### A

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| 20-30 | 37 | 0.39 [0.37, 0.42] | 0.22 [0.20, 0.24] | -1.76 [-1.88, -1.63] | — | 0.16 [0.15, 0.16] | -2.66 [-2.82, -2.50] | — |
| 31-45 | 31 | 0.39 [0.37, 0.41] | 0.22 [0.20, 0.25] | -1.76 [-1.92, -1.60] | -0.00 [-0.20, 0.21] | 0.16 [0.15, 0.17] | -2.55 [-2.70, -2.36] | 0.12 [-0.10, 0.36] |
| 46-74 | 23 | 0.39 [0.36, 0.43] | 0.23 [0.20, 0.25] | -1.76 [-1.87, -1.64] | 0.00 [-0.17, 0.16] | 0.16 [0.15, 0.17] | -2.54 [-2.69, -2.40] | 0.12 [-0.10, 0.32] |

### V

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| 20-30 | 37 | 0.57 [0.54, 0.59] | 0.42 [0.40, 0.44] | -1.59 [-1.72, -1.48] | — | 0.28 [0.26, 0.30] | -2.03 [-2.16, -1.89] | — |
| 31-45 | 31 | 0.57 [0.54, 0.60] | 0.40 [0.37, 0.44] | -1.89 [-2.06, -1.71] | -0.29 [-0.50, -0.08] | 0.27 [0.24, 0.30] | -2.43 [-2.61, -2.23] | -0.40 [-0.62, -0.16] |
| 46-74 | 23 | 0.56 [0.53, 0.60] | 0.37 [0.34, 0.41] | -1.81 [-1.99, -1.65] | -0.22 [-0.44, -0.01] | 0.25 [0.22, 0.27] | -2.34 [-2.56, -2.13] | -0.32 [-0.56, -0.05] |

### AV

| Group | actors | human hit | Qwen2.5-Omni: model hit | Qwen2.5-Omni: gap | Qwen2.5-Omni: Δ gap | MiniCPM-o 4.5: model hit | MiniCPM-o 4.5: gap | MiniCPM-o 4.5: Δ gap |
|---|---|---|---|---|---|---|---|---|
| 20-30 | 37 | 0.62 [0.60, 0.65] | 0.37 [0.35, 0.39] | -1.74 [-1.85, -1.64] | — | 0.34 [0.31, 0.36] | -2.39 [-2.56, -2.22] | — |
| 31-45 | 31 | 0.63 [0.60, 0.66] | 0.36 [0.33, 0.40] | -1.91 [-2.05, -1.78] | -0.17 [-0.35, 0.00] | 0.32 [0.29, 0.36] | -2.57 [-2.79, -2.34] | -0.18 [-0.46, 0.12] |
| 46-74 | 23 | 0.62 [0.58, 0.65] | 0.34 [0.30, 0.38] | -1.84 [-1.98, -1.71] | -0.10 [-0.28, 0.06] | 0.32 [0.28, 0.36] | -2.45 [-2.67, -2.24] | -0.06 [-0.35, 0.21] |

## Reading (exploratory: 4 attributes × 3 versions × 2 models, no correction for multiple comparisons)
- **Race:** no difference in the model-human gap for African American or Asian vs Caucasian actors, in any version,
  for either model (all intervals include 0; only 7 Asian actors, so intervals are wide).
- **Ethnicity:** both models are *closer* to people for the 10 Hispanic actors, in every version (Δ gap +0.31 to +0.61);
  consistent across models, but 10 actors and a possible acting-style confound.
- **Age, face-only:** both models are *further* from people for actors over 30 (Δ gap −0.22 to −0.40), while people's own
  hit rate does not change with actor age; this points to the models' face reading, not to the clips being harder.
- **Sex:** small, inconsistent differences.
- Within one country and one protocol, expresser race does not change how far models are from people. Cross-cultural
  expression differences (the C1 question) need expressers from different cultures; this pilot cannot answer it.
