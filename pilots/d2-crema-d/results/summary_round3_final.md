# Round 3, machine X complete (2026-12-15)

## A. Perception vs combination in one unit (log-likelihood of people's AV votes) — `analysis_decomposition.md`
H = human rule on people's A, V; R = human rule on the model's A, V; M = the model's AV answer.
In all 12 model × dataset cells (4 models × CREMA-D, RAVDESS, EmotionTalk):
- **perception part (H − R) exceeds the total gap (H − M)**: replacing the model's single-cue judgements with people's,
  keeping the human rule, closes the whole AV gap (114-372% of it);
- **combination part (R − M) is negative** (−0.30 to −1.74 bits/vote): the model's own combination predicts people better
  than the human rule applied to its cues; combination never adds to the gap, it partly compensates.
This replaces the earlier comparison of a log-likelihood gap with a JSD excess (different units).

## B. Is the combination human-like in form? (JSD to the human rule) — depends on the dataset
- CREMA-D: yes (excess 0.008-0.018 for Qwen2.5, MiniCPM-o 4.5, Baichuan); also under conflict (Qwen2.5 0.067 vs 0.058
  natural; Baichuan 0.039 vs 0.035).
- RAVDESS: no, for all four models (excess 0.095-0.125; models' AV answers are predicted from their own A, V about half
  as well as people's, under every rule: `analysis_rules_ravdess.md`).
- EmotionTalk: Qwen2.5 yes (0.019); MiniCPM-o 4.5 no (0.132).
So: combination is never where the gap comes from (A), but its form matches people's only on CREMA-D.

## C. Perception
- RAVDESS (base rates −2.97 bits/vote): every model below base rates in every condition except none (Qwen2.5 A/V/AV
  −3.44/−3.93/−3.11; MiniCPM-o 4.5 −5.11/−4.20/−4.55; MiniCPM-o 2.6 −4.57/−5.27/−5.03; Baichuan −4.81/−3.34/−3.88).
- MiniCPM-o 2.6 on RAVDESS no longer collapses to Neutral in AV/V as on CREMA-D (P(Neutral) 0.70 / 0.65 in V / AV;
  0.21 in A) but is still the worst-fitting model.

## D. Probing (Qwen2.5-Omni-7B, CREMA-D test actors) — `analysis_probe_qwen25_crema.md`
Linear probes (PCA-256 + softmax regression, trained on human vote proportions of 62 training actors):
- AV: probe on the final layer at the answer position −1.56 [−1.65, −1.48] vs zero-shot −3.28, calibrated −2.00,
  perception-only fine-tuned −1.63, one human from the others −1.47.
- A: audio encoder −1.69 (≈ fine-tuned −1.66); V: vision encoder −2.13 (weaker than calibration), rising to −1.87 by
  language-model layer 21. The information people use is decodable inside the model at the answer position; the
  zero-shot answer does not use it ("represented but not read out").

## E. Controls
- Shuffled-label control on EmotionTalk (6 shared emotions): AV −2.19, worse than zero-shot (−1.63); real perception-only
  training +0.18 to +0.22 over zero-shot.
- Baichuan conflict: face wins 0.38 (rule on own cues 0.35), voice 0.14 (0.15); dubbing control JSD 0.008.
