# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission (double-blind)
- **Review Date**: 2026-12-17
- **Review Round**: Round 2 review (independent; no other review file consulted)

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 1 (Methodology)

### Reviewer Identity *
A statistician who works on proper scoring rules, probabilistic calibration and evaluating models against soft (vote-distribution) labels.

### Review Focus *
I checked the scoring rule (bits per vote, the 1e-3 floor, the leave-one-out human reference). I checked whether the perception/combination split (Eq. 3, Shapley averaging, calibration and cross-fitting) is identified, and how robust it is to the pooling rule. I checked inference and pre-registration fidelity, and the probe, conflict, entropy and reverse-transfer tests. I compared every number I could against the analysis code in `pilots/d2-crema-d/src/` and the outputs in `pilots/d2-crema-d/results/`.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

### Confidence Score *
4. The scoring, calibration, decomposition and inference questions are my core area. The omni-model engineering details are outside it.

### Summary Assessment *
The paper scores four omni-modal models against per-condition human vote distributions (CREMA-D, RAVDESS) in bits per vote. It splits the audio-visual gap into a perception part H−R and a combination part R−M using a log-linear "human pooling rule". It reports that perception accounts for 69–100% of the gap, mostly from the face, and that the models "weigh cues as people do but integrate more weakly". LoRA fine-tuning of Qwen2.5-Omni is offered as causal evidence: single-cue training transfers to AV, and the reverse does not.

The measurement framework is careful in several places: cross-fitting over actors, cluster bootstrap, calibration before splitting, a Shapley average over both orders, flexible combiners, shuffled-target controls and a public-minded pre-registration. Almost all reported numbers match the outputs.

The headline "perception dominates" survives every variant I checked. The second contribution does not. The size, and even the sign, of the combination part depends on analyst choices (calibration, order, input representation, combiner). The authors' own noise-matched weight estimates contradict "weigh cues as people do" and "integrate more weakly" for several models. In addition, pre-registered scope (EmotionTalk) was dropped without disclosure, although its results run against three claims. The fresh pre-registered conflict test that failed is under-reported, and Table 1 rests on an improper floored score applied to uncalibrated answers.

All of this is fixable within 6 pages by reframing claim 2, adding one robustness table and disclosing the deviations. It needs re-review, hence Major Revision.

---

## Strengths *

### S1: Scoring against per-condition vote distributions in a single proper unit
The model is scored by the log-likelihood of every human vote (Eq. 1), which is a strictly proper local score when p is a genuine distribution. Two reference points frame it: base rates and a leave-one-rater-out human reference. Accuracy against a random rater is added as a second view. This is the right family of metric for soft labels, and much better than majority-label accuracy.
**Evidence Anchor**: `equation: Eq. (1) — S(p) = (1/n) Σ_k c_k log2 p_k, with base-rate and human-reference rows in Table 1`

### S2: Held-out construction of the human rule and calibration
The human pooling rule and the temperature+bias calibration are both fitted on the other folds, with 5-fold cross-fitting over actors. Intervals use a cluster bootstrap over actors. I confirmed this in `analyze_decomposition.py` (`calibrate_crossfit`, `ai.crossfit`) and in `analyze_integration.Boot`. H is therefore a genuinely out-of-sample predictor, not an in-sample fit.
**Evidence Anchor**: `text: §4.2 "fitted to people's votes with five-fold cross-fitting over actors"`

### S3: Robustness to the combiner family is actually tested, and the headline survives
Table 2 refits the split with per-emotion weights and a 16-unit MLP, both cross-fitted. The perception share stays ≥ 69% everywhere. All Table 2 cells match `analysis_decomposition_flex.md` exactly. The finding that more flexible combiners fit people better and increase the combination gap is reported honestly.
**Evidence Anchor**: `table: Table 2 — log-linear 83–96% / 87–100%, network 74–84% / 69–77%`

### S4: Controls that rule out trivial explanations
The paper includes shuffled-target probes (within 0.015 bits of base rates in all 8 cells, against a pre-registered 0.05), a shuffled-target fine-tuning control, a majority-label baseline, calibrated zero-shot as the baseline for the fine-tuning criterion, and a shuffled-within-actor baseline for per-pair conflict agreement. Each addresses a real alternative explanation.
**Evidence Anchor**: `text: §5.4 "Probes trained on shuffled targets stay within 0.02 bits of the base rates"`

### S5: Negative and failed pre-registered outcomes are partly reported
P1c (blur raises "Neutral" for MiniCPM-o 4.5) failed and is reported as such. The single MiniCPM-o 4.5 conflict exception is named, and the P1g interval reaching 32% is disclosed.
**Evidence Anchor**: `text: §5.3 "(pre-registered rise not observed)"`

---

## Weaknesses *

### W1: The combination gap is not identified to within its own magnitude. Its size and sign depend on analyst choices.
**Problem**: Eq. 3 defines R as a counterfactual: the human rule applied to the model's cues. That counterfactual is sensitive to choices the paper treats as robustness checks, not as identification problems. From the authors' outputs:
- **Calibration.** With raw answers the cue-first perception share is 114–168% on CREMA-D/RAVDESS, i.e. a *negative* combination gap. Calibration turns it positive (`analysis_sensitivity.md` §2; `finetune/analysis_finetune_decomp.md`, zero-shot raw: perception 2.62, combination −0.81).
- **Order.** For Baichuan the combination gap is 0.01 (cue-first) vs 0.21 (rule-first) on CREMA-D, and 0.05 vs 0.39 on RAVDESS (`analysis_decomposition_robust.md`). The rule-first perception share is 68–95%. The paper reports only the cue-first range (85–105%) and the Shapley mean. The interaction term (path-1 minus path-2 perception, up to 0.34 bits) is never shown.
- **Input representation.** With vote-matched inputs the combination gap becomes −0.19 to −0.44 for every model. The paper summarises this as "only raises the perception share".
- **Combiner.** With the MLP the combination gap grows to 0.35–0.55 on RAVDESS.

A further structural asymmetry: M is calibrated on human AV votes (K free parameters fitted to the target condition), whereas R receives no post-pooling recalibration. In path 2, the model's AV process is represented by M in one order but by its log-linear approximation (H′) in the other. The "combination factor" is therefore not the same object in the two orders. It absorbs the residual of the model's own log-linear fit.
**Evidence Anchor**: `table: analysis_decomposition_robust.md — Baichuan CREMA-D combination path 1 0.01 vs path 2 0.21; vote-matched combination −0.19 to −0.44 for all eight cells`
**Why it matters**: The perception-dominance claim survives every variant. Claim (2), "a smaller, fusion-specific deficit", and the sentence "This is the fusion-specific deficit that the combination gap measures" do not: the combination gap's sign is not stable.
**Suggestion**: (i) Replace the single "cue-first: 85–105%" sentence with a compact robustness table, or one extra column in Table 2: perception share under raw / calibrated × cue-first / rule-first / vote-matched, with the interaction term. Reported as ranges, this fits in ~4 lines. (ii) Make the calibration symmetric: also recalibrate the pooled prediction R (temperature+bias, cross-fitted on AV votes), so M and R receive the same post-hoc AV correction. (iii) Use a full 2×2 design ({human, model cues} × {human rule, model's fitted rule}) and report the model's own-rule residual separately. (iv) Restate claim (2) as "the combination part is small and its sign depends on specification", unless (ii)/(iii) stabilise it.
**Severity**: Major
**Confidence**: 5 — core expertise: decomposition/counterfactual scoring

### W2: "Weigh the cues as people do, but integrate more weakly" conflicts with the authors' own noise-matched weight estimates
**Problem**: The authors' own outputs disagree with this claim in three ways.
- **Weighting.** The direct, noise-matched fit of Eq. 2 to each model (`integration_*.md`, §2, "Model (matched) − humans") gives face/voice weight-ratio differences from people of −0.42 [−0.51, −0.33] (Qwen, CREMA-D), −0.27 (MiniCPM-o 4.5, CREMA-D), +5.58 (Baichuan, CREMA-D), +12.3 (Baichuan, RAVDESS), +1.8 and +1.3 (MiniCPM-o 2.6). Only one of 8 cells (MiniCPM-o 4.5, RAVDESS) includes zero. The paper does report Qwen/MiniCPM-o 4.5's ratio 1.1–1.2 vs 1.5 ("rely less on the face"), yet the abstract and conclusion still say they weigh cues "as people would".
- **Integration strength.** The same fit gives total weight differences of +0.78 [0.71, 0.85] and +0.38 [0.29, 0.46] for MiniCPM-o 4.5 (CREMA-D, RAVDESS) and +0.52 for MiniCPM-o 2.6 (CREMA-D). These models integrate *more* strongly than people, which contradicts "every model on every dataset" integrating more weakly.
- **Certainty gain.** Fig. 3a (raw, noise-matched) shows each model gaining certainty *more* often than the human rule predicts from its own cues (0.09 vs 0.05; 0.06 vs 0.03; 0.22 vs 0.15). That is the opposite direction to "less certain than the rule predicts".

The "weaker integration" evidence (0.10–0.36 bits of entropy, `analysis_choice_vs_certainty_calibrated.md`) compares a *calibrated* M with an *uncalibrated* pooled prediction of calibrated cues. Log-loss calibration of a less accurate predictor raises its entropy, and the pooled prediction is never recalibrated. The test therefore has no valid null: entropy(M) > entropy(rule) is expected even under exact human-like pooling if the AV answer is less accurate than the pooled cues.
**Evidence Anchor**: `text: §5.3 "the AV answer of every model on every dataset is less certain than the human pooling rule predicts"`
**Why it matters**: This is contribution (2) and half of the Conclusion. Three measures of the same construct disagree in direction, and the paper reports the one with no valid null.
**Suggestion**: (i) Report the noise-matched w_A+w_V and w_V/w_A for all 8 cells, people vs model (one small table or Fig. 3 panel). (ii) Redo the entropy test with both sides recalibrated on AV votes (cross-fitted), or test via log-likelihood: does sharpening M by one cross-fitted temperature toward the rule improve its score? (iii) Rephrase claim (2) per model: Qwen2.5-Omni and Baichuan integrate more weakly, while MiniCPM-o 4.5 does not on the weight measure. Drop "as people would" from the abstract and conclusion, or qualify it as "given their own cues, aggregate face-win rates match the human rule".
**Severity**: Major
**Confidence**: 4 — core expertise: calibration and cue-combination estimation

### W3: The conflict test (P1a) has low discriminating power, and the figure omits the one fresh test that failed
**Problem**: (a) P1a compares *aggregate* face-win shares, using a tolerance of 0.06 on a point estimate, with no equivalence test. Two values sit at 0.052 and 0.053. There is no demonstration that rules with *different* weights fail it. Because the model's own cues already encode its reading of each cue, almost any monotone pooling of its own A and V answers will be closer to its AV answer than the rule applied to people's votes. The comparison "own cues 75–86% vs people's votes 22–51%" therefore does not isolate the weighting. (b) On CREMA-D, three of the four models counted toward "3 of 4" were analysed before the pre-registration (its "Note added 2026-12-16"). MiniCPM-o 2.6 passes trivially because it answers Neutral to nearly everything (face share 0.18 vs 0.17; per-pair agreement 0.99 vs shuffled 0.99). The only fresh CREMA-D test (MiniCPM-o 4.5) failed. Fig. 3b shows only Qwen and Baichuan, the two pre-known passes. (c) Per-pair agreement is raw percent agreement: the shuffled baseline is a sensible chance level, but Cohen's κ would be the standard chance-corrected statistic.
**Evidence Anchor**: `figure: Fig. 3b — only Qwen2.5-Omni and Baichuan-Omni-1.5 shown; MiniCPM-o 4.5 (0.31 vs 0.19, the failed fresh test) absent`
**Why it matters**: The "weigh as people would" claim rests on this test. Its pass rate on CREMA-D carries almost no new evidence.
**Suggestion**: Add a power check that fits in one sentence: rerun P1a with the human rule's w_V/w_A replaced by 1.0 (equal weights) and by the model's own fitted ratio, and report whether those also pass within 0.06. If they do, the test cannot distinguish human-like weighting. Show all models in Fig. 3b, or at least MiniCPM-o 4.5. State in the text that the CREMA-D Qwen/Baichuan/MiniCPM-o 2.6 results predate the pre-registration. Report κ alongside the shuffled baseline.
**Severity**: Major
**Confidence**: 4 — core expertise: hypothesis-test design

### W4: Undisclosed deviation from the pre-registered scope, and an incomplete description of the pre-registration
**Problem**: The round-4 pre-registration fixes decisions over "4 models × 3 datasets": P0a counts 12 cells including EmotionTalk. The fine-tuning update of 2026-12-06 states the test as an AV gain on test actors "and zero-shot on EmotionTalk". The paper drops EmotionTalk without mention. On that dataset the outputs run against three claims:
- the cue-first combination gap is negative for all models (perception share 151–319%);
- P1d probes fail in 4/4 cells;
- single-cue fine-tuning does not beat calibrated zero-shot (+0.01, −0.03, −0.02 bits; `finetune/analysis_finetune_decomp.md`).

Without EmotionTalk, P0a is 6/8 rather than 9/12. P1g's criterion was amended after a dry run. The amendment was made before results and is documented, and the original thresholds would have given the same "directional" verdict (A +0.07, V −0.02, both < 0.15), but the paper says only "its criterion was fixed before the run". The main analysis (the perception/combination split, including calibration, Shapley averaging, the 1e-4 input clip and the add-0.5 smoothing) is not pre-registered, yet contribution (3) leads with "pre-registered". The pre-registration is not available to reviewers.
**Evidence Anchor**: `absence: §4, §5.4 and §6 — expected disclosure that EmotionTalk was pre-registered and analysed but excluded, and of the P1g amendment; checked abstract, §3 Datasets, §5.3, §5.4, §6 Limitations, table/figure captions`
**Why it matters**: Dropping a pre-registered dataset whose results are unfavourable is a selective-reporting risk. The practical-remedy claim in the abstract ("single-cue human votes ... offer a practical remedy") was tested out of domain and did not beat calibration.
**Suggestion**: In ≤ 3 sentences in §6, state that a third, non-acted dataset was pre-registered and analysed, give the reason for exclusion and summarise its results: combination part negative, probes underpowered (2 training speakers), fine-tuning transfer no better than calibration. Say that P1g was amended before results and that both criteria give the same verdict. Label the decomposition analyses as exploratory, not pre-registered. Provide an anonymised, time-stamped copy of the pre-registration (e.g. an anonymous OSF or 4open link). Soften "practical remedy" to "in-domain remedy".
**Severity**: Major
**Confidence**: 5 — core expertise: pre-registration and reporting standards

### W5: The floored score is improper, and Table 1's "below base rates" is mostly a calibration statement
**Problem**: (a) `ll()` in `training_free.py` computes `np.clip(p, 1e-3, 1)` without renormalising, so the effective "distribution" can sum to more than 1. The resulting score is not proper and caps the loss of over-confident errors. (b) Table 1 uses *raw* answers. The floor moves cells by up to 1.76 bits (MiniCPM-o 2.6 CREMA-D V: −6.27 → −4.51 at 1e-2), and the model ranking changes for CREMA-D A and RAVDESS A (`analysis_sensitivity.md`: "Ordering of models unchanged: … NO"). After the paper's own calibration, every model beats the base rates by a wide margin: Qwen CREMA-D A/V/AV −2.07/−1.98/−1.98 vs base −2.27/−2.53/−2.53. "Every model lies far below the human reference … worse than the base rates" is therefore largely a statement about miscalibration, not perception. (c) The leave-one-out human reference smooths the other raters with add-0.5 (`analyze_full.py`, `ll_loo`), which the paper does not state. With 4–11 other votes and K = 6–8, the reference is sensitive to the smoothing constant. The text says "four to nine votes", but CREMA-D clips have 6–12 ratings, so 5–11 others. (d) H on RAVDESS (−1.05) beats the LOO reference (−1.21) by 0.16 bits, whereas on CREMA-D they almost coincide (−1.42 vs −1.44). This is consistent with the rater overlap across conditions in RAVDESS (the paper's own limitation) inflating H, and therefore the RAVDESS perception gap.
**Evidence Anchor**: `table: Table 1 — raw model rows vs. base rates; analysis_sensitivity.md floor 1e-3 → 1e-2 shifts up to 1.76 bits and changes model order on A`
**Why it matters**: The scoring rule is the paper's foundation. The rhetorical opening (§5.1) conflates calibration with perception, and the RAVDESS magnitudes may be inflated.
**Suggestion**: Use a proper ε-mixture, p′ = (1−ε)p + ε/K, instead of clipping, and state ε. Add one "calibrated" row per model to Table 1, or say in one sentence that all calibrated models beat the base rates. State the LOO smoothing constant and give the sensitivity for one alternative (e.g. 0.1). Fix "four to nine" to "five to eleven" (CREMA-D) and "four to nine" (RAVDESS). For RAVDESS, either restrict H to raters who did not see the clip in A/V, or report how many AV raters overlap and give the gap with and without them.
**Severity**: Major
**Confidence**: 5 — core expertise: proper scoring rules

### W6: The reverse-direction test is confounded by condition-specific target shift and rests on one seed
**Problem**: The AV-only adapter is trained to output people's *AV* vote distributions, which are more certain and more face-weighted than A votes (human entropy 1.24/1.03/0.95 bits for A/V/AV). Applied to A-only input, it is scored against *A* votes, a different target distribution. A lack of reverse "transfer" is therefore expected from target mismatch alone, even if the adapter improved perception. The forward direction does not suffer from this to the same degree. The gains are measured against calibrated zero-shot, but the AV-only adapter's own A and V outputs are not recalibrated to the A/V vote distributions on training actors. There is one seed, and the A-ratio interval [0.03, 0.32] crosses the pre-registered 0.25 threshold. The V-ratio denominator is small (0.18 bits), so its interval runs from −0.44 to 0.25. Majority-label and shuffled rows in Table 3 are also single-seed (seed 0), which the table does not say.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only (1 seed)" A −1.97, V −2.03 vs. calibrated zero-shot −2.04, −2.01`
**Why it matters**: Contribution (3) and the abstract's "Causally … barely improves single-cue ones" depend on this asymmetry.
**Suggestion**: Recalibrate every adapter's A and V outputs (temperature + per-emotion bias fitted on the 62 training actors) before computing the reverse ratios. This is CPU-only and uses existing outputs. Run two more AV-only seeds, or present the test explicitly as a single-seed pilot in the abstract. Mark the seeds of all Table 3 rows. Replace "Causally" in the abstract with "In a controlled fine-tuning test".
**Severity**: Major
**Confidence**: 4 — core expertise: evaluation design; adjacent: fine-tuning practice

### W7: Number mismatches and inaccurate summaries of the outputs
**Problem**: I checked the paper's numbers against the outputs. Most match; these do not:
1. §5.3: "against 19–31% for the models" (face wins). The outputs give 0.18–0.38: Baichuan CREMA-D 0.38, Qwen CREMA-D 0.33, MiniCPM-o 2.6 CREMA-D 0.18 (`conflict_*_crema.md`). Fig. 3b itself shows 0.33 and 0.38.
2. §5.2: "The perception gap barely moves" under flexible combiners. On RAVDESS the Shapley perception gap drops by 0.22–0.30 bits (e.g. Qwen 1.25 → 1.03, MiniCPM-o 4.5 1.44 → 1.14), about 20%.
3. §5.2: "giving the human pooling rule vote-like inputs … only raises the perception share" omits that the combination gap turns negative (−0.19 to −0.44) in all 8 cells.
4. §5.2, "Strong emotions, all speakers": the 1.3–2.1 bits figure comes from *raw zero-shot* total log-likelihood vs the other half of raters (`analysis_cue_strength.md`), not from the calibrated perception gap that the paragraph is about.
5. §5.3: "within 0.02 bits of people's" refers to a JSD excess (0.008, 0.017), not to log-likelihood bits. The unit is ambiguous next to the bits-per-vote scale used everywhere else.
6. Fig. 3 caption: "Error bars: 95% intervals", but panels (a) and (b) have none.
7. Fig. 2 caption says "Shapley split" for all panels, but panel (c) is computed from the cue-first perception gap (`analysis_extra_calibrated.md` §1).
8. §5.2 Robustness: the "86% vs 84%" readout comparison is cue-first, whereas the headline is Shapley.
**Evidence Anchor**: `text: §5.3 "the rule predicts the face to win in 61–69% of pairs, against 19–31% for the models"`
**Why it matters**: Item 1 is a factual error in a key comparison. Items 2–4 overstate robustness.
**Suggestion**: Correct item 1 to "18–38%". Replace "barely moves" with "drops by up to 0.3 bits on RAVDESS". Add "and the combination part turns negative" to item 3. Use calibrated perception-gap numbers for the clear-clip check, or relabel them as raw. Write "JSD" in item 5. Fix both figure captions. Use the Shapley split consistently, or say which split each number uses.
**Severity**: Minor (item 1 alone is factual; together they mislead on robustness)
**Confidence**: 5 — directly verified against output files

### W8: The probe comparison has asymmetric capacity, and the RAVDESS probe split is small
**Problem**: The probe is a 256-PC softmax regression (≈ 256×K weights, L2 tuned on validation actors) trained on AV votes. It is compared with a K-parameter recalibration of the answer. The shuffled-target control shows the probe does not overfit noise, but it does not show that information is "unused". A K×K affine recalibration of the answer logits (matrix scaling) might close much of the gap. On RAVDESS the probe split is 16/2/6 actors (`analyze_probe.py`), so L2 is chosen on 2 actors, and the cluster bootstrap over 6 test actors gives unreliable percentile intervals. Encoder-vs-final-layer (P1f) compares mean-pooled encoder features with a contextualised answer-position state. The L2 for vision features was at the grid's strongest value (0.1), which suggests that feature dimensionality, not information content, limits the encoder probe.
**Evidence Anchor**: `text: §5.4 "Linear probes on each model's frozen final layer … predict held-out actors' AV votes far better than the model's own calibrated answer"`
**Why it matters**: The claim that the failure lies "after encoding, in how the language model reads out" rests on these comparisons.
**Suggestion**: Add a matrix-scaling (or answer-logit multinomial regression) baseline. If the probe beats it, "unused" is justified. For RAVDESS, use leave-k-actors-out cross-validation over all 24 actors instead of one 6-actor test set, or report a wild/jackknife interval. Extend the L2 grid, or use the same PCA dimension and pooling for encoder and LM features. Present P1f as exploratory, as pre-registered.
**Severity**: Minor
**Confidence**: 4 — core expertise: model evaluation; adjacent: representation probing

### W9: Intervals ignore estimation uncertainty in the rule and in calibration, and the demographic "no difference" is absence of evidence
**Problem**: The cluster bootstrap resamples per-clip score differences with the cross-fitted rule and calibration held fixed (`ai.Boot.ci_mean`). Neither the rule nor the calibration is refitted per replicate, and the single random fold assignment (seed 1) is not varied. Raters are crossed with clips, but only actors are clustered. In §5.2, "does not differ reliably with sex, age or race (none of 20 comparisons survives Holm)" uses Holm on 20 strongly correlated tests (same actors, four models). This is conservative, and failing to reject is not equivalence: female actors have a larger perception gap in 4/4 models (+0.03 to +0.07; Baichuan p = 0.034 unadjusted).
**Evidence Anchor**: `text: §5.2 "none of 20 comparisons survives Holm correction"`
**Why it matters**: The intervals are probably slightly too narrow for the small combination components, and the demographic claim is stronger than the evidence.
**Suggestion**: Refit the rule and calibration inside each bootstrap replicate for the decomposition (cheap: L-BFGS on ≤ 7.4k×8), or at least vary the fold seed and report the spread. For demographics, pool across models (one mixed model, or average the difference across models) and report the CI for the largest contrast, e.g. "sex difference 0.05 [x, y] bits; we cannot exclude effects of this size".
**Severity**: Minor
**Confidence**: 4 — core expertise: resampling inference

### W10: The "mostly the face" split is partly driven by people's face weight in the rule
**Problem**: Fig. 2c swaps one cue at a time *under the human rule*, which weights the face about 1.5× the voice (w_V 0.94 vs w_A 0.63 on CREMA-D). An equal per-cue misperception therefore shows up larger in the face share. The paper does not separate "the model reads faces worse" from "people's AV votes depend more on faces".
**Evidence Anchor**: `figure: Fig. 2c — face share 61–69% (matches analysis_extra_calibrated_voiceface.csv)`
**Why it matters**: The claim "concentrated in the face" is a headline in the abstract and contributions.
**Suggestion**: Add a weight-free check in one sentence: calibrated single-cue gaps to the human reference per condition. For Qwen CREMA-D this gives A −2.07 vs −1.78 (0.29) and V −1.98 vs −1.54 (0.44), which supports the claim, so stating it costs little and removes the confound.
**Severity**: Minor
**Confidence**: 4 — core expertise: attribution methods

### W11: Reproducibility details missing from the paper
**Problem**: The paper does not state any of the following: the add-0.5 vote smoothing for rule inputs and its absence for targets; the 1e-4 clipping and renormalisation of model inputs to the rule; the LOO smoothing; the calibration parameterisation (inverse temperature + K−1 biases, inputs clipped at 1e-6); PCA-256 and the L2 grid; the MLP's L2 = 1e-3 and 500 iterations; the RAVDESS 16/2/6 probe split; the number of bootstrap replicates (1,000/2,000); the fold seed; and the prompt text. Code is promised only "on acceptance", and nothing is available to reviewers.
**Evidence Anchor**: `absence: §3 Reproducibility and §4 Method — expected smoothing constants, input clipping, calibration form, probe/MLP hyperparameters and an anonymous code link; checked §3, §4, all captions, footnotes`
**Why it matters**: Several of the choices above (W1, W5) move the results. Readers cannot reproduce or stress-test the split without them.
**Suggestion**: Add a 4–5 line "Implementation details" paragraph, or move them to supplementary material, and provide an anonymous repository link now.
**Severity**: Minor
**Confidence**: 5 — directly verified in code

---

## Detailed Comments *

### Title & Abstract
- "69–100% … after calibration and under three pooling rules" is accurate for the Shapley split. Add "for acted speech". Replace "Causally" with a less loaded phrase (W6). Restrict "practical remedy" to in-domain (W4).

### Introduction
- "even when the two cues conflict" should be qualified given W3. "The information people use is linearly decodable" overstates P1d, which shows the probe beats a K-parameter recalibration (W8).

### Literature Review / Theoretical Framework
- §2 says that for Gaussian likelihoods reliability weighting is a log-linear pool. Note that the fitted weights from ~10-vote proportions are attenuated (errors-in-variables). The authors' code says so (`analyze_integration.py` §2 note), but the paper does not.

### Methodology / Research Design
- **Eq. 1.** Proper only before flooring (W5). The per-clip averaging (equal clip weight rather than equal vote weight) should be stated.
- **Eq. 2–3.** The human rule is a population-level description fitted on noisy, add-0.5-smoothed inputs and applied to exact model distributions. After calibration, 0–18% of model input entries fall below the smallest smoothed human input probability (my check on the calibrated outputs: e.g. 17–18% for Qwen and MiniCPM-o 2.6 on RAVDESS). So extrapolation is limited but not absent, and it matters most for the MLP combiner. Report this support check.
- **Shapley.** With two factors the Shapley average is just the mean of the two orders. Its value lies in reporting both orders and the interaction (W1). Hiding the interaction in an average removes the information a reader needs.
- **Calibration.** A sound choice for comparing perception, but it changes the combination sign (raw shares 114–168%). Report both, and recalibrate R as well (W1).

### Results / Findings
- I verified Table 1 (all log-likelihood and accuracy cells), Table 2 (all cells), Table 3 (all cells, via `analysis_p1g.md` gains), the probe ranges (0.33–0.46, 0.56–0.92, −1.56 vs −2.00, human −1.47), the P1g ratios (63%, 18% [3, 32], −9%), the per-pair agreement ranges (75–86%, 38–69%, 22–51%), the face shares (61–69%), the entropy differences (0.10–0.12, 0.20–0.36), the fine-tuned decomposition (0.48 → ~0.10; 0.02–0.04), the cue-first range (85–105%), the Holm result and the readout robustness. All match, except the items in W7.
- Fig. 3a should include "human rule applied to people's own A and V" (0.25 in `integration_qwen_crema.md` §6), so the reader sees that the rule itself under-reproduces people's 0.36 gain.

### Discussion
- The limitations should add: both datasets are acted, with fixed sentences; a third, natural dataset was analysed and excluded (W4); all fine-tuning evidence is in-domain; and the combination part is specification-dependent (W1).

### Conclusion
- "They weigh the cues as people would but integrate them more weakly" needs rewriting per W2. "Target perception first" is supported.

### References
- Outside my focus. The calibration reference (zhao2021calibrate) is appropriate for the bias+temperature form. A standard proper-scoring reference (e.g. Gneiting & Raftery 2007) would support Eq. 1.

---

## Questions for Authors *

1. Recalibrate R (the pooled prediction) on AV votes with the same cross-fitted temperature+bias used for M. What are the combination gaps and the entropy difference of §5.3? Does any model still show "weaker integration"?
2. Does P1a pass if the human rule's face/voice ratio is replaced by 1.0, or by each model's own fitted ratio? If yes, what does P1a test?
3. In RAVDESS, what fraction of AV raters of a clip also rated the same clip in A or V? How do H and the RAVDESS perception gap change if those raters are excluded?
4. What are the reverse transfer ratios after recalibrating the AV-only adapter's A and V outputs on training actors?

---

## Minor Issues

### Language / Grammar
- §5.2 "Strong emotions, all speakers": the heading claims more than the Holm test shows (W9).
- §5.3: "rule-fit discrepancy" is introduced without definition. Define it as the JSD excess.

### Citation Format
- No issues noted within my focus.

### Figures and Tables
- Fig. 3 caption error bars (W7.6). Fig. 3b should include all models. Fig. 3a should include the rule-on-people reference.
- Table 3: mark seeds for the shuffled and majority rows.
- Table 1 caption: say the model rows are raw (uncalibrated) answers.

### Layout
- The macro `\note` is defined but unused; it can be removed before submission.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition soft-label decomposition is a novel, reusable diagnostic |
| Methodological Rigor (25%) | 62 | Adequate | Careful cross-fitting and controls; combination part not identified; improper floor; weak P1a |
| Evidence Sufficiency (25%) | 60 | Adequate | Perception claim well supported; integration and direction claims under-supported; dropped dataset |
| Argument Coherence (15%) | 64 | Adequate | Claim 2 contradicts own weight estimates; robustness overstated in places |
| Writing Quality (15%) | 80 | Strong | Clear, compact; a few unit and caption errors |
| **Weighted Average** | 67 | **Major Revision** | |
