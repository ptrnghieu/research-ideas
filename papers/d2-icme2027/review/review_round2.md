# Simulated peer review — round 2 (verification review)

Manuscript: v7 (ICME template, commit dec345c), against the round-1 roadmap in `review_round1.md`.
Mode: re-review, simplified. The formal re-review contract expects sidecar artefacts (author adjudication, patch chain, evidence bundle) that this project does not produce. Each roadmap item was therefore checked directly against the revised manuscript and, where a claim depends on numbers, against the result files in `pilots/d2-crema-d/results/`. No response letter exists, so the check is evidence-only.
Panel personas: frozen from round 1 (no new field analysis). One model family; errors may be correlated.

## 1. Traceability matrix (round-1 roadmap)

| # | Round-1 item | Source | What changed in v7 | Evidence checked | Verdict |
|---|---|---|---|---|---|
| 1 | Calibrated decomposition for all 12 cells; rewrite claims | DA-CRITICAL, R1-M1 | Sec. 4 adds cross-fitted calibration before decomposing. Fig. 2 now shows calibrated values. Abstract, Fig. 2 caption and Sec. 5.2 now say "at least 85%" and "combination at most 0.08 bits"; uncalibrated values are discussed as overstating perception. | `analysis_decomposition_calibrated.md`: acted 85–105%, EmotionTalk >100%; max combination +0.08 (Qwen2.5, CREMA-D and RAVDESS). Claims match. | **Resolved.** DA-CRITICAL closed. |
| 2 | Define "perception"; probes locate failure in read-out | R3-P1, DA | Sec. 1 defines perception as the path from one cue to the model's judgement. The probing paragraph ends "the failure lies after encoding, in how the language model reads out what it represents." | Text only. | **Resolved.** |
| 3 | Reframe blur around reliability shift; drop "failure vs people" | R3-P2, DA | Sec. 5.2 now says there are no human ratings of blurred faces and that the Neutral drift is not itself a deviation from people. | `analysis_perspectives_{qwen25,baichuan}.md`, see residual issue R2-1 below. | **Partly resolved — new factual problem.** |
| 4 | Temper scope ("open" models) | R2-D1, DA | Abstract, limitations and conclusion say "open omni-modal models"; limitations name proprietary systems and other backbones. Title unchanged. | Text only. | **Resolved** (title left as is; acceptable). |
| 5 | MER-line related work | R2-D2 | Three references added (MER 2023, MERBench, AffectGPT); all three verified against Crossref/arXiv. | `refs.bib` entries carry DOI/arXiv IDs. | **Resolved.** |
| 6 | Holm correction; EmotionTalk selection effect; RAVDESS rater overlap | R1-M4/M5, R2-d1 | Holm over 20 comparisons reported (none significant after calibration). Selection effect noted for EmotionTalk "Neutral". RAVDESS overlap restored to limitations. | `analysis_extra_calibrated.md`: smallest Holm-adjusted p = 0.675; 0 significant. Uncalibrated MiniCPM-o 2.6 effect correctly reported as vanishing. | **Resolved.** |
| 7 | Seed intervals; probe control; floor/letter-mass sensitivity | R1-m1–m4 | Table II caption gives seed spread and interval width. Shuffled-target probe reported at base rates (−2.51). Floor and letter-mass checks added to Sec. 5.4. | `analysis_probe_qwen25_crema_shuffled.md` (−2.51, confirmed). `analysis_sensitivity.md`: see residual issue R2-2. | **Partly resolved — one claim inaccurate.** |
| 8 | Decomposition under the sampled read-out | R1-M2 | Sec. 5.4: sampled answers 86% vs letter read-out 84% on the same 600 clips. | `analysis_decomposition_readout600_calibrated.md`: 86% / 84%. Confirmed. | **Resolved.** |
| 9 | Non-Qwen model; Chinese prompt | R2-D1, R2-d3 | Not done (GPU), declared in limitations. | — | **Deferred, disclosed.** |

## 2. Residual issues found during verification

- **R2-1 (MAJOR, claim accuracy) — blur: "audio-visual answers do not shift to the voice" is true for Baichuan-Omni-1.5 but not for Qwen2.5-Omni.**
  Sec. 5.2 "Degraded cues" says: "the models do not [lean on the voice] … their audio-visual answers follow these answers rather than shifting to the voice." The perspective results show:
  - **Qwen2.5-Omni:** the face-to-voice weight ratio of its own fitted combination falls from 1.03 [0.94, 1.15] (natural clips) to 0.65 [0.58, 0.71] at σ = 8. So Qwen2.5 does down-weight the blurred face. The share of AV answers closer to the face barely moves (0.53 → 0.49, intervals overlap).
  - **Baichuan-Omni-1.5:** the ratio stays flat (2.64 → 2.53) and AV answers stay close to the face (0.84 → 0.82).

  So the strong statement holds for one model only. Fix: say that both models' face-only answers drift towards "Neutral"; that Baichuan does not reweight; and that Qwen2.5 partly does, by reducing the weight of the blurred face. Either way the Neutral drift in the face-only judgement is a perception effect, which is what the paragraph needs to support. CPU only; numbers already exist.
- **R2-2 (MINOR, claim accuracy) — letter-mass robustness: "changes the calibrated perception share by at most four points" is not what `analysis_sensitivity.md` shows.**
  Changes on the acted datasets reach 7 points (Qwen2.5 RAVDESS 94% → 101%). On EmotionTalk the change reaches 18 points (MiniCPM-o 4.5, 319% → 337%), but there all shares exceed 100%. The conclusion holds; the number is wrong. Suggested wording: "…leaves the calibrated perception share at or above 89% on the acted datasets and above 100% on EmotionTalk."
- **R2-3 (MINOR) — Fig. 3 and the "Do models combine like people?" paragraph still use uncalibrated answers.**
  This is defensible: AV-gain shares and conflict outcomes are about answer shape and argmax, which calibration hardly changes. But one sentence should say so, so a reader does not think Fig. 2 and Fig. 3 rest on different inputs without reason.
- **R2-4 (MINOR) — Table I still uses the 10⁻³ floor and is uncalibrated.**
  Its shading ("below base rates") is floor-dependent for one AV cell (Qwen2.5 RAVDESS AV rises above the base rate with a 10⁻² floor). The single-cue statements in the text are unaffected. Either note this in the caption or limit the shading to the single-cue columns.

No new CRITICAL issues. The template conversion was checked as well:
- 6/6 pages, US Letter, all fonts embedded;
- "Anonymous ICME Submission" printed; PDF metadata anonymous;
- the abstract has 132 words.

## 3. Devil's Advocate (round 2)

**Strongest remaining counter-argument.** The perception share is now computed after a calibration that is itself fitted to human votes. A sceptic could say that calibration hands the model part of the human answer distribution (per-emotion bias), so the remaining perception gap is a conservative lower bound rather than an estimate. The paper's claim, though, is the *ratio* of perception to combination. Calibration is applied to all three of the model's conditions, so both R and M receive the same help. The ratio is therefore not biased towards perception by this step. If anything, calibration shrinks the perception part (from >100% to 85–105%). **Adjudication: not an issue; optionally one clause in Sec. 4 ("calibration is applied to every condition, so it favours neither component").**

The blur issue (R2-1) is the only place where the text says more than the data support.

## 4. Editorial decision (round 2)

**Decision: Minor revision.** The round-1 DA-CRITICAL item is resolved and verified against the result files, as are all other non-deferred items. Before submission, fix two text claims: R2-1 (blur, Qwen2.5 reweights) and R2-2 (letter-mass number). R2-3 and R2-4 are one-sentence clarifications. All four are text edits backed by existing CPU results; no new experiments are needed.

| # | Fix | Effort |
|---|---|---|
| R2-1 | Rewrite the blur sentences per model (numbers in `analysis_perspectives_*.md`) | 15 min |
| R2-2 | Replace "at most four points" with the correct statement | 5 min |
| R2-3 | One sentence: Fig. 3 uses raw answers; gain and argmax are calibration-insensitive | 5 min |
| R2-4 | Caption note or restrict shading in Table I | 5 min |
