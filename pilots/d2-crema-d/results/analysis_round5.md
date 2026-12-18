# Round 5 experiments (requested by the PDF-only review of v16.3)

## E1. AV-only adapter, three seeds (calibrated gain over calibrated zero-shot, bits per vote)

| Adapter | A | V | AV |
|---|---|---|---|
| AV-only s0 | 0.32 [0.28, 0.35] | 0.14 [0.11, 0.17] | 0.56 [0.52, 0.60] |
| AV-only s1 | missing (ft_av_s1_crema_test.csv) | | |
| AV-only s2 | missing (ft_av_s2_crema_test.csv) | | |
| single-cue adapters (mean of 3 seeds) | 0.38 | 0.20 | 0.41 |

AV-only mean over 1 seed(s) as a share of the single-cue adapters' gain: A 84%, V 72%; seed range A 0.32–0.32, V 0.14–0.14.

## E2. CREMA-D adapters on RAVDESS (six shared emotions, CREMA-D labels; calibrated, cross-fitted over actors)

missing: rav6_zs.csv — skipped

## E3. Frame rate (Qwen2.5-Omni, 600 CREMA-D clips): 2 vs 6 frames per second

| Frames | V score (calibrated) | AV score (calibrated) | face share of the single-cue gap |
|---|---|---|---|
| 2 fps (main run) | -1.99 [-2.05, -1.92] | -2.00 [-2.07, -1.93] | 67% |
| 6 fps | -1.93 [-2.00, -1.86] | -1.96 [-2.02, -1.89] | 66% |

V score change at 6 fps: 0.06 [0.03, 0.09]

## E4. Option order (600 CREMA-D clips; orders 1 and 2 vs the main run's order 0)

| Model | order | top = Neutral (A / V / AV) | raw score A / V / AV |
|---|---|---|---|
| MiniCPM-o 2.6 | 0 | 0.97 / 0.99 / 0.98 | -4.17 / -6.35 / -6.19 |
| MiniCPM-o 2.6 | 1 | 0.84 / 0.95 / 0.97 | -2.92 / -5.16 / -5.45 |
| MiniCPM-o 2.6 | 2 | 0.96 / 0.98 / 0.97 | -3.73 / -5.93 / -5.87 |
| Baichuan-Omni-1.5 | 0 | 0.97 / 0.58 / 0.67 | -3.22 / -2.40 / -2.63 |
| Baichuan-Omni-1.5 | 1 | 1.00 / 0.65 / 0.75 | -3.94 / -2.62 / -3.11 |
| Baichuan-Omni-1.5 | 2 | 1.00 / 0.62 / 0.70 | -2.97 / -2.50 / -2.79 |


## E4b. Calibrated scores and single-cue share per option order (600 clips)

```
MiniCPM-o 2.6 order 0: calibrated A/V/AV -2.14 / -2.12 / -2.14 | gap 0.69 | single-cue share 93%
MiniCPM-o 2.6 order 1: calibrated A/V/AV -2.15 / -2.11 / -2.14 | gap 0.70 | single-cue share 94%
MiniCPM-o 2.6 order 2: calibrated A/V/AV -2.17 / -2.15 / -2.13 | gap 0.69 | single-cue share 99%
MiniCPM-o 2.6 order avg: calibrated A/V/AV -2.15 / -2.10 / -2.13 | gap 0.68 | single-cue share 94%
Baichuan-Omni-1.5 order 0: calibrated A/V/AV -2.27 / -2.00 / -2.08 | gap 0.63 | single-cue share 70%
Baichuan-Omni-1.5 order 1: calibrated A/V/AV -2.27 / -2.03 / -2.13 | gap 0.68 | single-cue share 85%
Baichuan-Omni-1.5 order 2: calibrated A/V/AV -2.27 / -2.01 / -2.09 | gap 0.64 | single-cue share 60%
Baichuan-Omni-1.5 order avg: calibrated A/V/AV -2.27 / -2.00 / -2.08 | gap 0.63 | single-cue share 66%
```

## Reading (2026-12-18, quick stage: E3 + E4)
- E3: six frames per second improve Qwen2.5-Omni's face-only score slightly (+0.06 bits [0.03, 0.09]) but leave the
  face share of the single-cue gap unchanged (67% -> 66%). "Mostly the face" is not an artefact of the 2-fps input.
- E4: the Neutral collapse does not depend on the option order (MiniCPM-o 2.6: 84-99% top answers Neutral in every
  order; Baichuan-Omni-1.5 voice-only: 97-100%). Raw scores do depend on the order (letter bias; e.g. MiniCPM-o 2.6
  voice-only -2.92 to -4.17), calibrated scores barely (within 0.05 bits). The single-cue share is stable for
  MiniCPM-o 2.6 (93-99%) but varies with the order for Baichuan-Omni-1.5 (60-85%; 66% averaged over the three
  orders, vs 70% for order 0 on the same 600 clips): still the larger part, but less precise for that model.
