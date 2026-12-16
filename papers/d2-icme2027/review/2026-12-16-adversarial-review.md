---
title: "Adversarial Review — Through Human Eyes and Ears (v8)"
role: adversarial
date: 2026-12-16
manuscript: papers/d2-icme2027/main.tex
reporting_standard: reproducibility audit + statistical validity (computational / ML evaluation)
---

## Summary

The paper scores four open omni-modal models against per-condition human vote distributions (A, V, AV) on CREMA-D, RAVDESS and EmotionTalk (ET). It splits the AV log-likelihood gap into perception (H−R) and combination (R−M) and concludes that "the bottleneck is perception, not fusion". Probes and a pre-registered perception-only LoRA test support this. The numbers I checked match the result files. The code has no fold leakage for calibration or the human rule. The weak points are inferential:

- The decomposition is one path through a non-additive comparison, and it treats H and R asymmetrically.
- The paper's own weight estimates show that CREMA-D combination is *not* human-like.
- The fine-tuning test cannot tell the two hypotheses apart, and its residual points to fusion.
- The ET intervals rest on 4 speakers in 2 sessions.
- The "human ceiling" is not a ceiling.

Line numbers below refer to main.tex.

## Major Issues

**M1. The decomposition is path-dependent, and its reference treats H and R differently (Sec. 4, l. 144–152; Fig. 2; abstract l. 36–38).**
- H−R / R−M is one ordering of two substitutions. The other path, H → H′ (the model's own cross-fitted rule applied to people's A, V votes) → M, is never computed. The two paths agree only if perception and combination do not interact.
- The paper already uses a symmetric (Shapley) split for voice versus face (analyze_extra.py l. 3–7) but not for the main split.
- The human rule is fitted on add-0.5-smoothed vote proportions from about 10 votes (5 on ET) (analyze_decomposition.py l. 47–54; `ai.smooth`). Their weights are attenuated by sampling noise; the authors' own note in analyze_integration.py says so ("weights from vote counts are shrunk towards 0 … errors-in-variables").
- H feeds the rule exactly the input type it was trained on. R feeds it noise-free, calibrated model probabilities clipped at 1e-4. Part of H−R is therefore a mismatch between training and test inputs, not misperception. Calibration (temperature plus bias) does not remove this.
- The effect should be largest where votes are fewest. It is: ET has 5 votes over 7 classes, so smoothing adds 3.5 pseudo-votes to 5 real ones, and ET is exactly where perception share is 151–319% and R−M is −0.24 to −0.45 (analysis_decomposition_calibrated.md).

*Fix (CPU, existing outputs).*
- Report the Shapley average of the two paths for the 12 cells.
- Recompute R with matched-sample model A/V "votes" that use the same n and smoothing as people (the integration analysis already does this, analyze_integration.py §5).
- Add one table row or a sentence in the Fig. 2 caption. If the share stays ≥80%, the claim survives; say so.

**M2. On ET, "combination never exceeds 0.08 bits" hides combination effects as large as the total gap (abstract l. 37–38; l. 209–211; Fig. 2 caption l. 201–202).**
- Calibrated ET gives R−M = −0.37, −0.45, −0.24 and −0.35, against total gaps of 0.26, 0.21, 0.48 and 0.51.
- Per emotion (analysis_extra_calibrated.md §2, ET), the combination component reaches −1.45 to −2.67 bits and almost cancels perception of +1.65 to +2.92. On Neutral both components flip sign.
- A component that is never positive but often larger in magnitude than the gap does not show that combination is "not the source". It shows that the human rule does not describe what these models do on ET.
- "The models combine their cues better than the human rule would" (l. 211) is one reading. Another: on conversational speech, the words (present in A and AV, absent in V) make the log-linear pool of A and V a poor counterfactual.

*Fix.*
- Report |R−M| next to the signed value.
- Restrict "at most 0.08 bits" to the acted datasets.
- State that on ET the decomposition is not interpretable as shares (replace "exceeds the whole gap"; drop 240–319% from any text).

**M3. The paper's own weight estimates contradict "the form of combination is human-like on CREMA-D" (l. 215–222; abstract l. 38 "follows people's rule even under conflicting cues").**

On CREMA-D the face/voice weight ratio (matched sampling, model minus humans) differs from people's for all three "human-like" models (integration_*_crema.md §2):

| Model | Face/voice weight ratio | Model − humans |
|---|---|---|
| Humans | 1.50 | — |
| Qwen2.5-Omni | 1.08 | −0.42 [−0.51, −0.33] |
| MiniCPM-o 4.5 | 1.23 | −0.27 [−0.36, −0.17] |
| Baichuan-Omni-1.5 | 6.97 | +5.58 [+4.27, +7.34] |

- Total weights also differ (MiniCPM-o 4.5 +0.78; Baichuan −0.53).
- The authors' own read-out note says: "face/voice weights near 1 vs humans 1.5" (analysis_readouts.md, Reading).
- The JSD-based integration discrepancy (≤0.02 bits) is small because it has no power when the single-cue answers vary little. Baichuan answers "Neutral" to nearly all voice-only clips (l. 161–162), so any w_A predicts the same AV. MiniCPM-o 2.6 is excluded for this reason (l. 217–218); Baichuan should be too.

*Fix.*
- Replace "follow people's rule" / "the form of combination is human-like" with "the human rule, applied to the model's own cues, predicts its AV answer about as well as it predicts people's; the fitted weights nonetheless differ (face/voice ratio 1.1–1.2 vs 1.5)".
- Exclude or flag Baichuan on CREMA-D.
- This costs about one sentence.

**M4. The combination claim's dependence on the read-out is known but not reported (Sec. 5.4, l. 329–333).**
- analysis_readouts.md, "Not fully robust", says that under the sampled-word read-out the discrepancy exceeds its noise floor by 0.04–0.08 bits, against 0.008 with letters. It concludes: "Report it as read-out-dependent in magnitude."
- The paper reports only the robust part (86% vs 84%). The calibrated word read-out also has a combination component of 0.12 [0.07, 0.17] (analysis_decomposition_readout600_calibrated.md). That exceeds the abstract's "at most 0.08".

*Fix.* Add one clause to l. 331–333: "…though the combination component rises to 0.12 bits and the integration discrepancy exceeds its noise floor by 0.04–0.08 bits under sampled answers."

**M5. The fine-tuning test cannot separate the hypotheses, and its residual points towards fusion (Sec. 5.3, l. 285–298; Table 2; abstract l. 39–40; Contribution 3, l. 82).**
- If AV depends on A and V through any reasonable fusion, better single-cue judgement predicts better AV under the perception hypothesis and under a fusion-limited one alike. Meeting the pre-registered criterion is therefore expected under both. The criterion (plan, "Pre-registered criterion") tests transfer, not where the bottleneck sits.
- The discriminating evidence is in the paper's own table:
  - Training with AV clips adds 0.20 bits [0.16, 0.24] beyond perception-only training (−1.44 vs −1.64; finetune/analysis_finetune_round2.md). That is about a third of the post-calibration gain, and it is obtainable only from AV examples.
  - The AV-gain share stays at 0.21–0.23 after perception-only training. It reaches the human 0.36–0.37 only with AV training.
- Both results show that a fusion-specific deficit remains once perception improves.
- The shuffled-label control (one seed) rules out label frequencies. It does not rule out generic domain adaptation to CREMA-D (actors, recording set-up, 12 sentences, answer format with soft targets).

*Fix.*
- Rewrite "The bottleneck is perception, not fusion" (l. 40) and the conclusion (l. 354–355) as "perception is the larger bottleneck; a smaller fusion-specific deficit (≈0.2 bits; no AV-gain recovery) remains".
- If GPU time allows, run the reverse control: an AV-only adapter, testing whether it improves A and V by a similar amount. That would show whether transfer is directional.

**M6. The ET intervals and cross-fitting ignore the true cluster structure (l. 133; analyze_integration.py `load`, groups for ET; analysis_finetune_round2.md "84 dialogues").**
- The ET test split has 1,929 clips from 84 dialogues but only 4 speakers and 2 conversation groups (checked in data/emotiontalk_votes.csv: speakers 2, 13, 20, 21; groups 2).
- Bootstrap and 5-fold cross-fitting use dialogues as units, so the same speakers appear in the training folds for calibration and the human rule. The intervals treat 84 dialogues as independent although at most 4 are.
- All ET intervals are therefore anti-conservative: the Fig. 2 ET bars, the negative combination intervals, and the "transfers zero-shot to EmotionTalk" intervals (+0.18 to +0.22 bits).

*Fix.*
- Cross-fit with leave-one-speaker-out.
- Report a speaker-level bootstrap, or call ET intervals "dialogue-level, conditional on 4 speakers".
- Move the ET disclaimer from the limitations (l. 345–346) into the Fig. 2 caption.

**M7. The ET transfer claim has no calibrated baseline (l. 297 "transfers zero-shot to EmotionTalk").**
- On CREMA-D the pre-registration requires beating *calibrated* zero-shot because calibration alone recovers 1.28 bits.
- On ET the transfer is compared only with uncalibrated zero-shot (+0.18 to +0.22). Calibrated zero-shot on ET already gains 0.28 bits for Qwen (calibrated M −1.59 vs raw −1.87, analysis_decomposition*.md), on 7 classes rather than 6. So the transfer gain is within what calibration alone delivers.

*Fix.* Compare against calibrated zero-shot on the same 6 classes, or delete the clause; it costs no space.

**M8. The "human ceiling" is not a ceiling (Table 1, l. 131, 172, 184; probe l. 278–279; l. 297 "reaches the human ceiling").**
- The leave-one-rater-out predictor (add-0.5 smoothing, n−1 votes) is beaten by:
  - H (−1.42 vs −1.44, CREMA-D; training_free_qwen_crema.md);
  - all three all-versions adapters (−1.43/−1.44 vs −1.47).
- It is a noisy human baseline, not an upper bound. "Almost at the human ceiling" for the probe (−1.56 vs −1.47) and "reaches the human ceiling" therefore overstate how close the models are.

*Fix.* Rename it "human leave-one-out reference" in Table 1, Table 2 and the text. Optionally add H as the stronger reference; there is room in the Table 1 row label.

**M9. The probe claim "facial information becomes decodable only within the language model" may be an artefact of pooling (l. 280–282).**
- Vision-encoder features are a mean over all tokens of all frames (extract_features.py l. 8, 47–49), reduced to 256 PCs (analyze_probe.py `Prep`). The LM feature is the answer-position state, which is attention-pooled.
- Mean-pooling patches discards the spatial configuration of the face. The vision probe (−2.13) is *worse than calibrated zero-shot* (−2.01), which suggests the representation was degraded.
- The same asymmetry may drive "face contributes two thirds" being "in agreement with the probes" (l. 268–269).

*Fix.* Either probe an attention-pooled or per-frame-concatenated vision representation, or weaken the sentence to "is not linearly decodable from mean-pooled encoder features".

**M10. Count mismatch in the Fig. 4a caption (l. 259, "face is the larger source in 10 of 12").**
- analysis_extra_calibrated_voiceface.csv gives face > voice in 11 of 12 cells. Only Baichuan on ET has voice > face.
- MiniCPM-o 4.5 on ET is a tie (face 0.331 vs voice 0.329) and is presumably not counted.

*Fix.* "in 11 of 12 (one tie)", or "in 10 of 12, with one tie". Minor in substance, but it is a mismatch with the result file.

## Minor Issues

- **m1. Intervals ignore uncertainty from fitting (l. 133; analyze_integration.py `Boot`).** Calibration and the human rule are fitted once. The bootstrap resamples only the scored clips. Say "conditional on the fitted rule", or refit inside the bootstrap for the 12 headline cells (CPU).
- **m2. Clusters in CREMA-D are crossed.** Actors × 12 sentences; the bootstrap clusters only on actors. Sentence effects are probably small, but state it.
- **m3. The human rule is misspecified even for people.** Applied to people's A and V votes, it gives an AV-gain share of 0.25 against people's actual 0.36 (integration_*_crema.md §6). "The missing gain is inherited from the single cues" (l. 219) is relative to a rule that itself misses about 30% of the human gain. Add a clause.
- **m4. AV-gain shares depend on matched sampling (l. 167, "2–22%").** With exact probabilities, MiniCPM-o 4.5 gains on 0.39 of clips, *more* than people's 0.36 (integration_minicpm_crema.md §1). State that "2–22%" is vote-matched.
- **m5. Conflict test (l. 235–239; Fig. 3b).**
  - People never rated dubbed clips. The "human rule on people's votes" extrapolates a rule fitted on natural clips.
  - About half of the model's AV answers are neither the voice's nor the face's emotion (0.51; analysis_perspectives_qwen25.md).
  - The dubbing artefact alone produces a JSD of 0.070 against originals, the same size as the fit (0.067).
  - Only Qwen and Baichuan were tested. Name them in the caption and drop "as people would" (l. 239) in favour of "as the human rule predicts".
- **m6. Weak-cue check (l. 249–252).** It uses uncalibrated answers from two models only (analysis_cue_strength.md). The intensity claim "people's accuracy rises far more than the models'" is false for MiniCPM-o 4.5 on AV: +0.32 (0.07 → 0.39) against people's +0.30. Restrict it to A and V, or to Qwen.
- **m7. Per-emotion claim (l. 271, "Only for neutral clips is the combination component comparable").** It is also comparable for Happy on RAVDESS: Qwen 0.30 (+0.27), Baichuan 0.46 (+0.36). Also on ET (see M2).
- **m8. Table 2.** The "a+v+av" row is seed 0 only (−1.66/−1.82/−1.43); the three-seed means are −1.66/−1.84/−1.44. The shuffled and majority-label rows are single-seed. State "seed 0" for these rows.
- **m9. Rater independence (l. 57, Fig. 1 caption "independent groups").** To my knowledge, CREMA-D raters each judged clips in all three modalities (different clips). The groups are therefore not independent populations. RAVDESS overlap is already acknowledged (l. 348). Verify and reword as "separate ratings per condition".
- **m10. Calibration citation.** Zhao et al. (2021) is label-free contextual calibration. The method here is supervised temperature plus bias. Cite Guo et al. (2017, temperature scaling), or say "following" rather than attributing.
- **m11. Missing sources.**
  - Massaro's fuzzy logical model of perception (e.g. Massaro & Egan, 1996, audiovisual emotion), which *is* a multiplicative/log-linear pooling account of audio-visual emotion judgement and is the natural citation for the rule.
  - A reference for path-dependent (Shapley/Oaxaca-type) decompositions, if M1 is adopted.
  - These can replace one of the two 2026 VLM-observer citations if space is tight.
- **m12. Letter mass (l. 122).** "On average 0.77 for Qwen2.5-Omni" is the CREMA-D value; RAVDESS is 0.79 and ET 0.80. Say "0.77–0.80".

## Editorial

- Abstract l. 37–38: "combination adds at most 0.08 bits per vote" reads as a gain. Say "costs at most 0.08 bits on acted data".
- l. 64–65 and l. 62: "nearly all of it" conflicts with "at least 85%". Use the number.
- l. 66–67: "the information is encoded but not used" is too strong for a linear probe trained on 62 actors. Use "linearly decodable".
- The `\note` macro (l. 7) is unused; remove it before submission.
- Space for the fixes: shorten the Robustness floor sentence (l. 334–336), which duplicates the Table 1 caption.

## Methodological Assessment

Reproducibility and leakage audit (code read):

| Check | Verdict | Evidence |
|---|---|---|
| Human rule cross-fitted, no test-fold leakage | Pass | `ai.crossfit` fits on `~test`, applies to `test`; folds by actor/dialogue, seed 1 |
| Calibration fitted on training folds only | Pass | `calibrate_crossfit` fits `calib_fit(model[m][~test], human[m][~test])`; same folds as the rule |
| Calibration uses human votes of the evaluated condition | Pass, with a note | M is calibrated against human AV votes from other folds; R's rule likewise. This is fair, but both inherit dataset-level priors |
| Fine-tuning split / adapter selection | Pass | 62/10/19 actors; selection on A+V validation only; pre-registered criterion recorded before training (plan, 2026-12-06) |
| Probe split / control | Pass | Fixed actor split; L2 chosen on validation; shuffled-target control at base rates |
| Speaker leakage on ET | **Fail** | Folds and bootstrap by dialogue; 4 speakers shared across folds (M6) |
| Bootstrap includes fitting variance | Fail (minor) | Rule and calibration fitted once (m1) |
| Same-input comparability H vs R | **Concern** | Smoothed noisy votes vs noise-free probabilities (M1) |
| Multiple comparisons | Pass where applied | Holm over 20 demographic tests; the headline 12 cells are descriptive |
| Number fidelity | Pass except one count | See the spot-check table |

Spot-check of numbers against result files:

| Paper claim (line) | Result file | Match |
|---|---|---|
| ≥85% perception share; combination ≤0.08 (l. 37, 209–210) | analysis_decomposition_calibrated.md (85%; max +0.08) | Yes |
| Table 1 Qwen CREMA-D A −3.54; Baichuan ET V −1.95 | analysis_sensitivity.md §1 | Yes |
| Probe −1.56, calibrated −2.00, ceiling −1.47, shuffled −2.51 (l. 278–280) | analysis_probe_qwen25_crema{,_shuffled}.md | Yes |
| Fine-tuning gains 0.34–0.37; shuffled 0.86 worse; two thirds (l. 290–296) | finetune/analysis_finetune_round2.md, round3_control.md (0.86 = 2.50 − 1.64; 64%) | Yes |
| Table 2 three-seed means −1.67/−1.83/−1.64 | round2 (means −1.667/−1.827/−1.643) | Yes (a+v+av row is seed 0; m8) |
| Sampled-word 86% vs letter 84% (l. 331–332) | analysis_decomposition_readout600_calibrated.md | Yes |
| Integration discrepancy ≤0.02 above the floor (l. 216–217) | integration_*_crema.md §5 (0.008/0.017/0.011) | Yes |
| Blur ratios 1.03→0.65; 2.64→2.53 (l. 245–246) | analysis_perspectives_{qwen25,baichuan}.md | Yes |
| 1.3–2.1 bits on high-agreement clips (l. 250–251) | analysis_cue_strength.md (1.31–2.11) | Yes (uncalibrated, 2 models; m6) |
| Face larger in 10 of 12 (l. 259) | analysis_extra_calibrated_voiceface.csv | **No: 11/12, one tie (M10)** |
| Holm: none of 20 (l. 273–274) | analysis_extra_calibrated.md §3 | Yes |

Citation spot-check (5): Peng & Nuchged 2026 (arXiv 2608.19211), Barua et al. 2026 (2610.19407), Inoshita et al. 2026 (2604.27345), R M & Chandel 2026 (2611.23127) and Collignon et al. 2008 (Brain Res.) all resolve to records with matching titles.
- Collignon et al. 2008 does report reliability-dependent weighting of AV emotion, so the attribution at l. 50/102 is sound.
- Zhao et al. 2021 is cited for a different calibration method than the one used (m10).

## Falsification Test

Pre-registered (plan, update 2026-12-06): "on the 19 test actors, the perception-only adapter improves the log-likelihood of human AV votes over zero-shot and over post-hoc calibration of the AV answer, with the 95% interval … excluding 0."

- **Result:** met in all three seeds (+0.37 [0.33, 0.40], +0.36 [0.32, 0.39], +0.34 [0.29, 0.38] over calibration). It was reported honestly, the criterion was fixed before training, and the targets/selection changes were logged before any real run. Credit is due.
- **But:** this criterion can falsify "single-cue training does not transfer to AV". It cannot falsify "fusion is a bottleneck". A model limited by fusion would also improve on AV when its inputs improve.
- **What would discriminate:** whether the residual (all-versions − perception-only) is about zero. It is 0.20 bits [0.16, 0.24], and the AV-gain share stays far from human. On this test the strong form of the abstract's thesis ("perception, not fusion") is **partly falsified**. The weak form ("perception is the larger lever") **survives**.
- **Recommendation:** state the criterion verbatim in the paper (one sentence) and add the residual as the test of the fusion account.

## Evidence Grading — "Perception accounts for ≥85% of the AV gap; combination ≤0.08 bits"

- **Support:** Moderate on the acted datasets (consistent across 4 models, survives calibration, letter-mass filtering and the sampled read-out). Weak on ET (M1, M2, M6).
- **Threats:** path dependence and the H/R input asymmetry (M1); the word read-out gives 0.12 bits (M4).
- **Status:** retain, scoped to acted data, with a Shapley/matched-input check.

## Evidence Grading — "Models combine like people (CREMA-D, also under conflict)"

- **Support:** Weak. The JSD fit is close, but the fitted weights differ significantly from people's for all three models (M3).
- **Threats:** low power with degenerate cues (Baichuan); no human data on conflict stimuli (m5); read-out dependence (M4).
- **Status:** downgrade to "the human rule applied to the model's own cues predicts its AV answer".

## Evidence Grading — "The bottleneck is perception, not fusion" (abstract, conclusion)

- **Support:** Moderate for "perception is the larger bottleneck". Not supported for "not fusion".
- **Threats:** a 0.20-bit AV-only residual and unrecovered AV gain after perception-only training (M5); the "ceiling" is not a ceiling (M8); probe pooling (M9).
- **Status:** rewrite as a ratio claim.

**Overall recommendation (adversarial):** Major revision before submission. All required fixes except the optional reverse-transfer control are CPU-only or text-only, and fit within the 6-page limit if l. 334–336 and one VLM-observer citation are cut.
