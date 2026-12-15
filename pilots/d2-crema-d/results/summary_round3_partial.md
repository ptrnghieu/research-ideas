# Round 3, first results (machine X, partial; 2026-12-15)

Files: `finetune/analysis_finetune_round3_control.md`, `analysis_{minicpm26,baichuan}_crema.md`,
`integration_{minicpm26,baichuan}_crema.md`, `analysis_perspectives_{qwen25,minicpm26,baichuan}.md` (Baichuan: blur 8
partial, conflict pairs not yet run).

## 1. Shuffled-label control (Qwen2.5-Omni-7B, 19 test actors): the causal claim holds
- Trained on A + V with each clip given another clip's votes, the model learns only the overall label frequencies: the
  same top answer on every test clip, near-flat spread (2.45 of 2.58 bits). AV −2.50, worse than calibration (−2.00).
- Real perception-only training − shuffled control, AV: +0.87 [0.77, 0.96], +0.86, +0.84 (seeds 0-2); A +0.53-0.54;
  V +0.67-0.68. The fine-tuning gain is not answer format or label frequency: it comes from the clips' content.

## 2. New models on CREMA-D: perception fails, combination given own cues is near-human (where measurable)
| | Log-lik. A / V / AV (base rates −2.27 / −2.53 / −2.53) | Combination excess (bits; Qwen2.5 0.008, MiniCPM-o 4.5 0.018) | Face/voice weight (humans 1.5) |
|---|---|---|---|
| Baichuan-Omni-1.5 | −3.14 / **−2.39** / −2.65 | **0.011 [0.006, 0.016]** | 7.0 |
| MiniCPM-o 2.6 | −4.08 / −6.27 / −6.11 | degenerate (answers collapse, see below) | 3.2 |
- **Baichuan**: almost deaf to vocal emotion (voice-only answer "Neutral" on 97% of clips; 0% correct on high-intensity
  clips, people 55%); its face reading is the best of all models so far (beats base rates, 39% correct on high-intensity
  faces, people 73%). Given its own readings it combines like people (excess 0.011), with a heavy face weighting.
- **MiniCPM-o 2.6**: answers "Neutral" on 97-99% of clips in every version, even strongly acted ones (5-9% correct on
  high-intensity clips); letter mass ≈ 1 and its free-text answers also say "neutral", so this is the model, not the
  read-out. An extreme perception failure; its combination measures are uninformative (nearly constant outputs).
  To confirm on stronger stimuli: its RAVDESS run (strong intensity, 720p) is coming.

## 3. Cue reliability (Qwen2.5, Baichuan; MiniCPM-o 2.6 degenerate)
- **Voice noise:** the voice-only answer gets less certain (Qwen entropy 0.59 → 1.28 bits at 0 dB) and the AV answer
  shifts towards the face (closer to face 0.53 → 0.69-0.74; Baichuan 0.84 → 0.95), as people's would.
- **Face blur:** the face-only answer gets *more* certain, towards "Neutral" (Qwen: top = Neutral 54% → 77% at the
  strongest blur; Baichuan 58% → 73%), so the AV answer does not shift towards the voice. A degraded face is read as a
  calm face, not as missing information: a perception failure (no reliability signal), not a combination failure.

## 4. Conflicting cues (Qwen2.5, 1,020 pairs; MiniCPM-o 2.6 degenerate; Baichuan pending)
- Which cue wins in the dubbed AV: model face 0.33 / voice 0.16 / other 0.51; the human rule applied to the model's own
  single-cue answers predicts 0.34 / 0.15 / 0.50, almost exactly. Applied to people's votes it predicts face 0.61.
- JSD(model AV, human rule on its own cues) = 0.067 in conflict vs 0.058 on natural clips: combination stays near-human
  even when the cues disagree; the gap to people again comes from the single-cue readings.
- Dubbing control (same emotion, different takes): JSD to the original AV 0.070; mismatched lips alone change little.
