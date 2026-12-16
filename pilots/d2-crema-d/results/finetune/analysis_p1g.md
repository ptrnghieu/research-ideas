# P1g: direction of transfer (Qwen2.5-Omni-7B, CREMA-D, 1557 test clips, 19 actors)

(Run on the rented machine with analyze_p1g.py on 2026-12-16; output copied verbatim. The raw run file
ft_av_s0_crema_test.csv comes with the round-4 archive.)

Gain over zero-shot + calibration (bits per vote); 95% intervals: cluster bootstrap over test actors.

| Adapter (trained on) | A | V | AV |
|---|---|---|---|
| AV-only (seed 0) | 0.07 [0.01, 0.13] | -0.02 [-0.08, 0.04] | 0.55 [0.51, 0.60] |
| perception-only s0 | 0.38 [0.35, 0.41] | 0.18 [0.14, 0.23] | 0.37 [0.33, 0.40] |
| perception-only s1 | 0.37 [0.34, 0.40] | 0.17 [0.12, 0.22] | 0.36 [0.32, 0.39] |
| perception-only s2 | 0.37 [0.34, 0.40] | 0.18 [0.13, 0.24] | 0.34 [0.29, 0.38] |
| all conditions s0 | 0.38 [0.35, 0.42] | 0.18 [0.14, 0.22] | 0.57 [0.53, 0.61] |
| all conditions s1 | 0.38 [0.35, 0.42] | 0.15 [0.10, 0.21] | 0.55 [0.52, 0.59] |
| all conditions s2 | 0.38 [0.35, 0.41] | 0.14 [0.08, 0.20] | 0.56 [0.52, 0.60] |

| Transfer ratio | estimate [95% CI] |
|---|---|
| forward: single-cue adapters on AV / all-condition adapters on AV | 0.63 [0.57, 0.69] |
| reverse A: AV-only adapter on A / single-cue adapters on A | 0.18 [0.03, 0.32] |
| reverse V: AV-only adapter on V / single-cue adapters on V | -0.09 [-0.44, 0.25] |

P1g (amended): **DIRECTIONAL (supports the perception account)**

Notes: one seed for the AV-only adapter. The upper interval bound of the A ratio (0.32) exceeds the 0.25 threshold:
the point estimate is directional, the interval does not exclude a small reverse transfer to A.
