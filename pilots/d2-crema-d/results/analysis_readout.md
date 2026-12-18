# Where the single-cue judgement fails (2026-12-18)

## Part 1. Fusion headroom, separated from re-reading each cue (analyze_readout_headroom.py)

| Model | Dataset | H | R | Rm | R* | M | Mm | H−M | re-read cues R→Rm | H−Rm (cue info missing) | fusion headroom R*−Rm | Mm−Rm |
| Qwen2.5-Omni | CREMA-D | -1.42 | -1.90 | -1.72 | -1.64 | -1.98 | -1.82 | 0.56 [0.53, 0.58] | 0.17 [0.16, 0.19] | 0.30 [0.27, 0.33] | 0.08 [0.07, 0.09] | -0.09 [-0.11, -0.08] |
| MiniCPM-o 4.5 | CREMA-D | -1.42 | -1.98 | -1.85 | -1.78 | -2.00 | -1.87 | 0.57 [0.55, 0.60] | 0.13 [0.12, 0.15] | 0.42 [0.40, 0.45] | 0.07 [0.06, 0.09] | -0.02 [-0.04, -0.01] |
| MiniCPM-o 2.6 | CREMA-D | -1.42 | -2.05 | -1.98 | -1.89 | -2.11 | -2.08 | 0.69 [0.65, 0.72] | 0.07 [0.06, 0.08] | 0.56 [0.52, 0.60] | 0.09 [0.08, 0.11] | -0.09 [-0.11, -0.08] |
| Baichuan-Omni-1.5 | CREMA-D | -1.42 | -2.06 | -1.93 | -1.90 | -2.07 | -1.94 | 0.65 [0.62, 0.68] | 0.13 [0.12, 0.15] | 0.50 [0.47, 0.54] | 0.03 [0.02, 0.04] | -0.01 [-0.02, -0.00] |
| Qwen2.5-Omni | RAVDESS | -1.05 | -2.35 | -1.46 | -1.32 | -2.43 | -1.55 | 1.38 [1.29, 1.46] | 0.89 [0.79, 1.00] | 0.40 [0.33, 0.48] | 0.14 [0.09, 0.18] | -0.09 [-0.14, -0.04] |
| MiniCPM-o 4.5 | RAVDESS | -1.05 | -2.57 | -1.72 | -1.65 | -2.49 | -1.79 | 1.44 [1.38, 1.50] | 0.85 [0.75, 0.95] | 0.67 [0.60, 0.73] | 0.07 [0.01, 0.11] | -0.07 [-0.12, -0.02] |
| MiniCPM-o 2.6 | RAVDESS | -1.05 | -2.47 | -1.74 | -1.66 | -2.47 | -1.93 | 1.42 [1.33, 1.49] | 0.73 [0.63, 0.83] | 0.69 [0.61, 0.76] | 0.08 [0.03, 0.13] | -0.19 [-0.24, -0.15] |
| Baichuan-Omni-1.5 | RAVDESS | -1.05 | -2.70 | -1.88 | -1.91 | -2.75 | -1.94 | 1.70 [1.62, 1.78] | 0.82 [0.69, 0.95] | 0.83 [0.73, 0.92] | -0.03 [-0.08, 0.02] | -0.06 [-0.09, -0.02] |

## Part 2. Read-out per condition: probe on the final-layer state vs the matrix-scaled answer (analyze_readout.py --part 2)

| Model | Dataset | cond. | n test | answer cal. | answer matrix-scaled | probe encoder | probe final layer | final-layer probe − matrix-scaled answer | encoder probe − matrix-scaled answer |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | A | 1557 | -2.04 | -1.93 | -1.69 | -1.72 | 0.20 [0.17, 0.24] | 0.23 [0.20, 0.27] |
| Qwen2.5-Omni | CREMA-D | V | 1557 | -2.01 | -1.90 | -2.13 | -1.89 | 0.01 [-0.02, 0.04] | -0.23 [-0.30, -0.16] |
| Qwen2.5-Omni | CREMA-D | AV | 1557 | -2.00 | -1.84 | nan | -1.56 | 0.28 [0.25, 0.31] | — |
| MiniCPM-o 4.5 | CREMA-D | A | 1557 | -2.07 | -1.99 | -1.71 | -1.71 | 0.28 [0.25, 0.31] | 0.28 [0.25, 0.31] |
| MiniCPM-o 4.5 | CREMA-D | V | 1557 | -2.02 | -1.94 | -2.07 | -1.84 | 0.10 [0.05, 0.16] | -0.13 [-0.20, -0.07] |
| MiniCPM-o 4.5 | CREMA-D | AV | 1557 | -2.01 | -1.90 | nan | -1.56 | 0.34 [0.30, 0.39] | — |
| MiniCPM-o 2.6 | CREMA-D | A | 1557 | -2.08 | -2.01 | -1.71 | -1.79 | 0.22 [0.19, 0.24] | 0.30 [0.27, 0.34] |
| MiniCPM-o 2.6 | CREMA-D | V | 1557 | -2.15 | -2.13 | -2.12 | -1.89 | 0.23 [0.19, 0.28] | 0.00 [-0.07, 0.07] |
| MiniCPM-o 2.6 | CREMA-D | AV | 1557 | -2.14 | -2.12 | nan | -1.68 | 0.44 [0.39, 0.49] | — |
| Baichuan-Omni-1.5 | CREMA-D | A | 1557 | -2.21 | -2.19 | nan | -1.98 | 0.21 [0.19, 0.24] | — |
| Baichuan-Omni-1.5 | CREMA-D | V | 1557 | -2.05 | -1.95 | nan | -1.86 | 0.09 [0.06, 0.12] | — |
| Baichuan-Omni-1.5 | CREMA-D | AV | 1557 | -2.12 | -1.99 | nan | -1.79 | 0.20 [0.16, 0.24] | — |
| Qwen2.5-Omni | RAVDESS | A | 360 | -2.50 | -1.95 | -1.81 | -1.87 | 0.08 [-0.01, 0.17] | 0.14 [0.08, 0.19] |
| Qwen2.5-Omni | RAVDESS | V | 360 | -2.51 | -2.04 | -2.75 | -2.17 | -0.13 [-0.31, 0.03] | -0.71 [-1.01, -0.47] |
| Qwen2.5-Omni | RAVDESS | AV | 360 | -2.46 | -1.61 | nan | -1.54 | 0.07 [-0.03, 0.17] | — |
| MiniCPM-o 4.5 | RAVDESS | A | 360 | -2.74 | -2.29 | -1.92 | -1.90 | 0.39 [0.29, 0.51] | 0.37 [0.24, 0.51] |
| MiniCPM-o 4.5 | RAVDESS | V | 360 | -2.53 | -2.05 | -2.85 | -2.16 | -0.10 [-0.16, -0.06] | -0.80 [-0.92, -0.69] |
| MiniCPM-o 4.5 | RAVDESS | AV | 360 | -2.58 | -1.92 | nan | -1.83 | 0.09 [-0.07, 0.29] | — |
| MiniCPM-o 2.6 | RAVDESS | A | 360 | -2.75 | -2.30 | -1.94 | -2.08 | 0.22 [0.17, 0.29] | 0.37 [0.29, 0.45] |
| MiniCPM-o 2.6 | RAVDESS | V | 360 | -2.59 | -2.27 | -2.99 | -2.42 | -0.15 [-0.21, -0.08] | -0.73 [-1.26, -0.33] |
| MiniCPM-o 2.6 | RAVDESS | AV | 360 | -2.58 | -2.28 | nan | -2.02 | 0.25 [-0.01, 0.53] | — |
| Baichuan-Omni-1.5 | RAVDESS | A | 360 | -2.94 | -2.83 | nan | -2.56 | 0.27 [0.13, 0.40] | — |
| Baichuan-Omni-1.5 | RAVDESS | V | 360 | -2.60 | -2.07 | nan | -2.21 | -0.14 [-0.25, 0.01] | — |
| Baichuan-Omni-1.5 | RAVDESS | AV | 360 | -2.80 | -2.13 | nan | -1.98 | 0.15 [-0.01, 0.32] | — |

## Reading
- Fusion is small, robustly: even the best combiner we could fit to the model's own cues, after re-reading each cue,
  gains at most 0.14 bits (-0.03 to 0.14) over the human rule on those cues, against total gaps of 0.56-1.70 bits.
  The model's own (re-mapped) AV answer is 0.01-0.19 bits below the human rule on its re-mapped cues.
- The gap splits into: information missing from the single-cue answers even after the best per-cue re-mapping
  (H - Rm: 0.30-0.56 CREMA-D, 0.40-0.83 RAVDESS) and the mapping of each answer to labels (Rm - R: 0.07-0.17
  CREMA-D, 0.73-0.89 RAVDESS).
- Voice: the final-layer state predicts people's voice-only votes 0.20-0.39 bits better than even the matrix-scaled
  answer (7/8 cells; Qwen2.5-Omni RAVDESS 0.08, interval includes 0), and the audio encoder does as well: the voice
  information is encoded and lost when the answer is formed (read-out).
- Face: the final-layer state adds little over the matrix-scaled answer (CREMA-D 0.01-0.23; RAVDESS -0.10 to -0.15),
  and mean-pooled vision-encoder features are worse than the answer. The face deficit is not explained by the
  read-out; it lies upstream (how the frames are encoded and represented) — with the caveat that the encoder probe
  is mean-pooled. The earlier statement "face information is decodable from the final layer" held against the
  calibrated answer (K parameters), not against a full linear re-mapping.
- AV: the final-layer probe beats the matrix-scaled AV answer on CREMA-D (0.20-0.44); on RAVDESS (6 test actors)
  0.07-0.25 with intervals including 0.

## Part 3. Face-only votes at every layer (analyze_readout_layers.py): probe − matrix-scaled answer

| Model | Dataset | layer | probe − matrix-scaled answer (V) |
|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | vision encoder | -0.23 [-0.30, -0.16] |
| Qwen2.5-Omni | CREMA-D | LM layer 7 | -0.15 [-0.21, -0.10] |
| Qwen2.5-Omni | CREMA-D | LM layer 14 | -0.04 [-0.08, 0.00] |
| Qwen2.5-Omni | CREMA-D | LM layer 21 | 0.03 [-0.00, 0.05] |
| Qwen2.5-Omni | CREMA-D | LM layer 28 | 0.01 [-0.02, 0.03] |
| MiniCPM-o 4.5 | CREMA-D | vision encoder | -0.13 [-0.19, -0.06] |
| MiniCPM-o 4.5 | CREMA-D | LM layer 9 | 0.02 [-0.05, 0.08] |
| MiniCPM-o 4.5 | CREMA-D | LM layer 18 | 0.07 [0.01, 0.13] |
| MiniCPM-o 4.5 | CREMA-D | LM layer 27 | 0.10 [0.05, 0.15] |
| MiniCPM-o 4.5 | CREMA-D | LM layer 36 | 0.10 [0.05, 0.16] |
| MiniCPM-o 2.6 | CREMA-D | vision encoder | 0.00 [-0.07, 0.07] |
| MiniCPM-o 2.6 | CREMA-D | LM layer 7 | 0.04 [-0.08, 0.15] |
| MiniCPM-o 2.6 | CREMA-D | LM layer 14 | 0.15 [0.08, 0.22] |
| MiniCPM-o 2.6 | CREMA-D | LM layer 21 | 0.24 [0.18, 0.30] |
| MiniCPM-o 2.6 | CREMA-D | LM layer 28 | 0.23 [0.19, 0.29] |
| Baichuan-Omni-1.5 | CREMA-D | LM layer 7 | 0.01 [-0.03, 0.05] |
| Baichuan-Omni-1.5 | CREMA-D | LM layer 14 | 0.03 [-0.01, 0.07] |
| Baichuan-Omni-1.5 | CREMA-D | LM layer 21 | 0.07 [0.03, 0.10] |
| Baichuan-Omni-1.5 | CREMA-D | LM layer 28 | 0.09 [0.05, 0.12] |
| Qwen2.5-Omni | RAVDESS | vision encoder | -0.71 [-0.97, -0.46] |
| Qwen2.5-Omni | RAVDESS | LM layer 7 | -0.90 [-1.47, -0.34] |
| Qwen2.5-Omni | RAVDESS | LM layer 14 | -0.36 [-0.60, -0.14] |
| Qwen2.5-Omni | RAVDESS | LM layer 21 | -0.16 [-0.30, 0.01] |
| Qwen2.5-Omni | RAVDESS | LM layer 28 | -0.13 [-0.29, 0.03] |
| MiniCPM-o 4.5 | RAVDESS | vision encoder | -0.80 [-0.92, -0.69] |
| MiniCPM-o 4.5 | RAVDESS | LM layer 9 | -0.55 [-0.80, -0.34] |
| MiniCPM-o 4.5 | RAVDESS | LM layer 18 | -0.61 [-1.25, -0.14] |
| MiniCPM-o 4.5 | RAVDESS | LM layer 27 | -0.14 [-0.32, 0.01] |
| MiniCPM-o 4.5 | RAVDESS | LM layer 36 | -0.10 [-0.16, -0.05] |
| MiniCPM-o 2.6 | RAVDESS | vision encoder | -0.73 [-1.24, -0.34] |
| MiniCPM-o 2.6 | RAVDESS | LM layer 7 | -0.32 [-0.42, -0.23] |
| MiniCPM-o 2.6 | RAVDESS | LM layer 14 | -0.54 [-0.88, -0.25] |
| MiniCPM-o 2.6 | RAVDESS | LM layer 21 | -0.32 [-0.56, -0.07] |
| MiniCPM-o 2.6 | RAVDESS | LM layer 28 | -0.15 [-0.21, -0.08] |
| Baichuan-Omni-1.5 | RAVDESS | LM layer 7 | -0.47 [-0.55, -0.41] |
| Baichuan-Omni-1.5 | RAVDESS | LM layer 14 | -0.47 [-0.62, -0.36] |
| Baichuan-Omni-1.5 | RAVDESS | LM layer 21 | -0.21 [-0.37, -0.05] |
| Baichuan-Omni-1.5 | RAVDESS | LM layer 28 | -0.14 [-0.25, -0.00] |

## Part 4. Share of people's information each cue's answer recovers (analyze_info_recovered.py)

| Model | Dataset | people's information A / V (bits) | recovered A | recovered V |
|---|---|---|---|---|
| Qwen2.5-Omni | CREMA-D | 0.49 / 0.99 | 41% | 56% |
| MiniCPM-o 4.5 | CREMA-D | 0.49 / 0.99 | 35% | 55% |
| MiniCPM-o 2.6 | CREMA-D | 0.49 / 0.99 | 31% | 43% |
| Baichuan-Omni-1.5 | CREMA-D | 0.49 / 0.99 | 0% | 56% |
| Qwen2.5-Omni | RAVDESS | 1.22 / 1.54 | 40% | 34% |
| MiniCPM-o 4.5 | RAVDESS | 1.22 / 1.54 | 19% | 31% |
| MiniCPM-o 2.6 | RAVDESS | 1.22 / 1.54 | 18% | 32% |
| Baichuan-Omni-1.5 | RAVDESS | 1.22 / 1.54 | 2% | 26% |

Reading (parts 3-4): no layer of the frozen models holds linearly more face information than the re-mapped answer
(at most +0.24 bits, MiniCPM-o 2.6 on CREMA-D; negative on RAVDESS), yet LoRA on the language-model layers with frozen
encoders improves face-only answers by 0.21 bits: the face information is not available in the frozen model's states
and returns only when the language layers are changed. The face dominates the single-cue gap because people draw most
of their information from it (0.99 vs 0.49 bits over base rates on CREMA-D; 1.54 vs 1.22 on RAVDESS); relative to that,
the models recover 26-56% of the face information and 0-41% of the voice information.
