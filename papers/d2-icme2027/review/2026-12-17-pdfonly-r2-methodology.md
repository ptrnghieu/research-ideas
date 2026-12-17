# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-17
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 1 (Methodology)

### Reviewer Identity *
Statistician specialising in proper scoring rules, probabilistic calibration and evaluation against soft (vote-distribution) labels.

### Review Focus *
Whether the bits-per-vote score, the human reference and the probability floor are sound; whether the perception/combination split is identified (order, Shapley, calibration before splitting, choice of combiner); and whether the inference, probes, conflict test and fine-tuning test (controls, reverse direction) support the claims as worded. I checked every number in the text against Tables 1-3 and Figs. 2-4.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

### Confidence Score *
4

### Summary Assessment *
The paper scores four open omni-modal models against human vote distributions collected separately for voice-only, face-only and audio-visual presentations (CREMA-D, RAVDESS), using log-likelihood in bits per vote. It splits the audio-visual gap to people into a perception gap and a combination gap using a log-linear pooling rule fitted to people, and reports that perception accounts for 69-100% of the gap, mostly from the face. Probes, a dubbed-conflict test and a LoRA fine-tuning test with a reverse-direction arm support this account. The framework is the paper's strongest contribution: scoring against per-condition vote distributions is a proper, well-motivated choice, and it already includes several checks I would have asked for (Shapley averaging, calibration before splitting, vote-like inputs, flexible combiners, shuffled-target controls). However, the split is less well identified than the text says. The AV calibration (temperature plus per-emotion bias fitted to people's AV votes) gives the model's own AV answer free parameters that can absorb combination errors. The text says the perception gap "barely moves" under flexible combiners, but Table 2 shows the RAVDESS share falling from 87-100% to 69-77%. The human reference is biased low by the 1e-3 floor, so the pooled human predictor and the fine-tuned model both beat it. The conflict test has no human data on dubbed clips and no alternative-rule baseline. The fine-tuning asymmetry is a single seed and is partly expected by design. Most of these can be fixed within six pages, mainly by rewording claims and adding a few analyses. Hence Major Revision.

---

## Strengths *

### S1: A proper scoring rule against soft labels, compared on the same clips
Eq. 1 is the log score of the observed votes. Because all predictors are scored on the same clips and votes, differences in bits per vote are differences in KL divergence from the empirical vote distribution, and the irreducible vote entropy cancels. This is the right unit for an additive decomposition (Eq. 3) and is much more informative than majority-label accuracy, which the paper also reports for readers.
**Evidence Anchor**: `equation: Eq. (1) and Eq. (3) — S(p) in bits per vote; H − M = (H − R) + (R − M)`

### S2: Several identification threats are anticipated and tested
The authors average both orders (Shapley), calibrate before splitting because pooling over-confident answers inflates the perception gap, give the human rule vote-like inputs (models' answers sampled to each clip's vote count, which addresses errors-in-variables asymmetry between noisy human inputs and smooth model inputs), and repeat the split with two more flexible combiners. They report the least favourable range (69-100%) in the abstract instead of the most favourable.
**Evidence Anchor**: `text: §4.2 "pooling two over-confident answers compounds their errors, which would inflate the perception gap"`

### S3: Controls are present for both probes and fine-tuning
Shuffled-target probes stay within 0.02 bits of the base rates; the fine-tuning test has a shuffled-target control, a majority-label arm and a reverse-direction arm, and uses actor-disjoint splits (62/10/19 = 91 actors, consistent with CREMA-D). Arithmetic in §5.4 matches Table 3: 0.36 bits over calibration (-2.00 to -1.64), 63% of the full-training AV gain (0.36/0.56), 18% of the voice gain (0.07/0.37).
**Evidence Anchor**: `table: Table 3 — rows "shuffled targets (control)", "majority labels", "Trained on AV only (1 seed)"`

### S4: Inference respects clustering by actor, and the subgroup analysis is corrected
Intervals are cluster bootstraps over actors, cross-fitting is done over actors, and the 20 demographic comparisons are Holm-corrected. This is the right unit of resampling for datasets with 24-91 speakers.
**Evidence Anchor**: `text: §4.1 "Intervals are 95% cluster bootstraps over actors."`

---

## Weaknesses *

### W1: The text says the perception gap "barely moves" under flexible combiners; Table 2 shows it does
**Problem**: Under the network combiner, H improves by only 0.05 bits on RAVDESS (-1.05 to -1.00) and M is unchanged, so the total gap H − M grows by about 0.05 bits. If the combination gap grows to 0.55 bits (from at most 0.22 under log-linear, Fig. 2b), the perception gap must fall by roughly 0.3 bits or more. Table 2 confirms this: the RAVDESS perception share falls from 87-100% to 69-77%, and the CREMA-D share from 83-96% to 74-84%.
**Evidence Anchor**: `text: §5.2 "The perception gap barely moves, but the combination gap grows, most on RAVDESS (up to 0.55 bits)"`
**Why it matters**: This sentence is the paper's main defence against the objection that the log-linear rule favours perception. The data show the opposite: the better the combiner describes people, the larger the combination share. That trend, not one point estimate, is the robustness result readers need. A 6-31 point drop in share is not robustness.
**Suggestion**: Replace the sentence with the absolute perception and combination gaps per combiner (add two columns to Table 2, or per-model values with intervals), and state the trend plainly: the perception share decreases as the combiner fits people better, but stays above 69%. Also say whether the network's extra combination gap might come from extrapolation, since it was trained on vote frequencies quantised to ~10 votes and is then applied to continuous model distributions.
**Severity**: Major
**Confidence**: 5 — core expertise: arithmetic of additive decompositions

### W2: Calibrating the AV answer against people's AV votes absorbs part of the combination gap
**Problem**: All three conditions are calibrated with temperature and per-emotion bias fitted to people's votes in that condition. For M, this gives the model's own AV answer a free per-emotion AV offset and temperature, learned from human AV votes. R gets the same correction only on its inputs, plus the human rule's own intercept b. Any AV-specific bias or sharpness error in the model's fusion (for example, a systematic drift toward "Neutral" when both cues are present, or missing certainty gain) is therefore partly removed from M before R − M is computed.
**Evidence Anchor**: `text: §4.2 "We therefore calibrate all three conditions of each model (temperature and per-emotion bias [23], fitted on the other folds) before splitting."`
**Why it matters**: The headline "small combination gap" is measured after a supervised AV correction that targets exactly the kind of error a fusion deficit would produce. Calibration is large here. Qwen2.5-Omni's AV score moves from -3.26 (Table 1) to about -2.00 (Table 3, test actors). That is more than twice the gap being decomposed (about 0.55 bits, Fig. 2a). So the split describes a post-hoc corrected residual, which the abstract does not make clear.
**Suggestion**: Report the split under (i) calibration of A and V only, with M calibrated by temperature only, and (ii) temperature-only calibration in all conditions. If the combination share stays small, the claim is much stronger. In the abstract and §5.1, say that most of the raw divergence in Table 1 is removed by calibration, and that the split concerns what remains.
**Severity**: Major
**Confidence**: 5 — core expertise: recalibration and score decomposition

### W3: The human reference is biased low by the 1e-3 floor, so it cannot anchor comparisons
**Problem**: The reference predicts each rater from the empirical frequencies of the other four to nine raters, floored at 1e-3. Any vote for an emotion no other rater chose costs about 10 bits, which dominates the average. Two results in the paper show the bias: the pooled human predictor H, built from *different* raters' A and V votes, beats the AV human reference by 0.16 bits on RAVDESS (Table 2: -1.05 vs Table 1: -1.21), and the fine-tuned model (-1.44) beats it on the CREMA-D test actors (-1.47). The paper does say the reference is "not an upper bound", but it is still used as the yardstick in §5.1 ("far below the human reference") and Table 3.
**Evidence Anchor**: `table: Table 1 — Human reference AV RAVDESS −1.21 vs Table 2 log-linear H RAVDESS −1.05`
**Why it matters**: A reference that a cross-condition predictor beats by 0.16 bits measures the floor, not human agreement. Distances "to people" in Table 1 are inflated by an unknown amount that differs by dataset (vote counts differ), so cross-dataset comparisons are affected too.
**Suggestion**: Replace the floored leave-one-out frequencies with a Dirichlet-smoothed leave-one-out predictive (concentration chosen by cross-validation over actors), or a split-half estimate corrected for vote count. Report the reference under 1e-2 and 1e-3 floors. One extra row in Table 1 would do.
**Severity**: Major
**Confidence**: 5 — core expertise: log scores with sparse counts

### W4: Floor and zero-count handling for the human inputs to the pooling rule are unspecified, and floor sensitivity is checked only for the base-rate comparison
**Problem**: Eq. 2 takes log p_A and log p_V. For people, these are vote frequencies from about ten raters, so many entries are zero. The paper does not say how log(0) is handled when fitting the rule or computing H (floor, smoothing, or something else). The 1e-2 floor check in §5.2 covers only the grey cells of Table 1, not the shares, the face share or Table 2.
**Evidence Anchor**: `absence: §4.2 and §5.2 (Robustness) — expected the treatment of zero vote counts in log p_A, log p_V and floor sensitivity of the perception share; checked §4.1, §4.2, §5.2, Table 1 and Table 2 captions`
**Why it matters**: With a hard floor, the fitted weights w_A, w_V and the score of H depend directly on the floor value, because floored inputs sit at log2(1e-3) ≈ −10. Both H and R (via the weights) enter both terms of the split.
**Suggestion**: State the smoothing used for human input distributions. Report the perception share and face share under at least two floors or smoothing strengths (one sentence plus a range).
**Severity**: Major
**Confidence**: 4 — core expertise; severity depends on the unstated choice

### W5: The conflict test has no human ground truth and no alternative-rule baseline, so it cannot show combination "as people would"
**Problem**: (a) No people rated the dubbed clips. The "human" prediction (face wins in 61-69% of pairs) extrapolates a log-linear rule fitted on congruent clips to incongruent inputs it never saw, although §5.2 shows this rule describes even congruent clips imperfectly. (b) Agreement between "the human rule on the model's own cues" and the model's AV answer is not specific to the human rule. Almost any monotone combiner of the model's own A and V answers would predict the model's AV top emotion better than a rule fed with people's votes. The relevant comparison is the human weights against equal weights, the model's own fitted weights (face/voice 1.1-1.2) and a "more confident cue wins" rule. (c) The shuffled-pairs baseline reaches 69%, against 75-86% for the human rule, and is not given per model.
**Evidence Anchor**: `text: §5.3 "Given what they perceive in each cue, the models thus resolve conflicts largely as people would"`
**Why it matters**: This is the evidence for contribution (2). As designed, the test shows that the model's AV answer is predictable from its own single-cue answers, which supports a small R − M. It does not show that the model's weighting is human-like, and the model's own fitted face-to-voice ratio (1.1-1.2 against 1.5) suggests it is not.
**Suggestion**: Add one row or panel to Fig. 4b with face-win rates and top-emotion agreement for equal weights, the model's own fitted weights, and a max-confidence rule, with per-model shuffled baselines and intervals. Reword the claim as "predictable from its own single-cue answers by a reliability-weighted pool", and state that people's behaviour on conflicting clips is predicted, not measured.
**Severity**: Major
**Confidence**: 5 — core expertise: evaluation design and baselines

### W6: The reverse-direction test has a single seed, an asymmetry that is partly expected by design, and does not support "perception first" for the AV target
**Problem**: (a) The reverse arm (AV only) has one seed, and the voice interval reaches 32%. (b) Training on AV clips can improve the AV score through whichever cue is easiest, typically the face, without improving voice-only read-out. Training on A and V clips forces both read-outs. Asymmetric transfer is therefore expected even if fusion were the bottleneck, so it does not discriminate between the two accounts. (c) For the AV target, AV-only training (-1.45) beats single-cue training (-1.64) by 0.19 bits, and single-cue training recovers 63% of the full AV gain. This sits uneasily with the conclusion that progress "should target perception first and fusion second". (d) The trained rows are not calibrated, whereas the zero-shot comparison is "+ calibration". The shuffled control (-2.50 AV) is worse than calibrated zero-shot (-2.00), so it does not control for adaptation to the CREMA-D label space.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only (1 seed)" AV −1.45 vs "vote distributions (3 seeds)" AV −1.64`
**Why it matters**: Contribution (3) and the practical conclusion rest on this test.
**Suggestion**: Run three seeds for the AV-only arm. Calibrate every trained row on the validation actors, as for zero-shot. Add a matched-budget arm (AV clips, same number of gradient steps and examples as the A+V arm) so that data quantity is equal. In §5.4 and §7, state that for the AV score AV supervision is more efficient when AV votes exist, and that single-cue votes are the cheaper and more transferable signal. Abstract line 17-18 and §6 line 318 ("improves only the latter") also overstate: AV-only training improves A by 0.07 bits.
**Severity**: Major
**Confidence**: 4 — core expertise for design; fine-tuning dynamics adjacent

### W7: "Mostly the face" may reflect the rule's face weight, not worse face reading
**Problem**: The face share (61-69%) is obtained by replacing one cue at a time inside the human rule, whose face weight is 1.5 times its voice weight. An equal misreading of the two cues would then put about 60% of the gap on the face. Raw single-cue gaps in Table 1 do not show worse face reading: for Qwen2.5-Omni on CREMA-D, the A gap is 1.76 bits and the V gap 1.75. For Baichuan-Omni-1.5, the V gap (0.85) is smaller than the A gap (1.36). The order of replacement in the one-cue-at-a-time split (and whether it is also Shapley-averaged) is not stated, and the error bars in Fig. 2c are not visible.
**Evidence Anchor**: `figure: Fig. 2c — face share 61–69% for every model and dataset`
**Why it matters**: The claim that the models "favour the face less than people mainly because they read it worse" depends on this attribution.
**Suggestion**: Report calibrated per-condition single-cue gaps (one extra block in Table 1, or a sentence). Give the face share normalised by the rule weights, or the share obtained by replacing each cue in a rule with equal weights. State the order of replacement and Shapley-average it.
**Severity**: Major
**Confidence**: 4 — core expertise for the decomposition logic; depends on unreported calibrated single-cue scores

### W8: Numbers in §5.4 and §5.3 do not reconcile
**Problem**: (i) After single-cue training, perception ≈ 0.10 and combination 0.02-0.04 bits give a total of about 0.12-0.14 bits. Yet adding AV clips "gains a further 0.20 bits and removes both remainders" (Table 3: -1.64 to -1.44). A 0.20 gain cannot close a 0.12-0.14 gap unless H on the test actors differs from what Fig. 2a implies (about -1.45). (ii) Qwen2.5-Omni's face-to-voice weight ratio is 1.03 on sharp faces in the blur analysis but 1.1-1.2 in the unaltered-clip analysis. (iii) "Improves only the latter" (§6) vs Table 3 A: -2.04 to -1.97.
**Evidence Anchor**: `text: §5.4 "single-cue training cuts the perception gap on the test actors from 0.48 to about 0.10 bits, while the combination gap stays at 0.02–0.04 bits"`
**Why it matters**: Small inconsistencies make it hard to check the decomposition, which is the paper's main tool.
**Suggestion**: Report H, R and M for the test actors in Table 3 (one column). Say whether the trained models were calibrated before splitting. State which data and calibration state the 1.03 and 1.1-1.2 ratios refer to.
**Severity**: Minor
**Confidence**: 4 — arithmetic checked from the reported numbers

### W9: Inference is thin where the claims are strongest
**Problem**: Shares (83-100%, 69-100%, 61-69%) are reported as ranges over models without intervals. Tables 1-3 carry no intervals. The fine-tuning test uses 19 test actors, so the cluster bootstrap has 19 clusters, and the percentile bootstrap undercovers at that size. It is not stated whether the pooling rule and calibration are refitted within each bootstrap replicate. No multiplicity adjustment is applied across the many per-model/per-dataset statements ("intervals excluding zero", "for all four models on both datasets").
**Evidence Anchor**: `absence: §4.1, Table 2, Table 3 — expected intervals on perception shares and Table 3 scores, and whether the bootstrap refits rule and calibration; checked §4.1, §5.2, §5.4, all table and figure captions`
**Why it matters**: Without intervals on the shares, "for every model" statements cannot be distinguished from noise, especially on RAVDESS (24 actors).
**Suggestion**: Add intervals to the shares in Table 2 (or report the lower bound of the minimum). Use a BCa or studentised cluster bootstrap and say that the rule and calibration are refitted per replicate. Add intervals to the Table 3 rows used in claims.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W10: Probes are compared with a much weaker read-out, and the encoder probe for the face is weakened by mean pooling
**Problem**: A linear probe on a 3,000+-dimensional final layer, trained on AV votes, is compared with a calibrated answer that has about seven parameters. The shuffled-target control rules out memorisation, but not the point that the probe is simply a better-trained read-out head, which is what the comparison shows. The face-encoder probe uses mean-pooled frame features, which discard temporal dynamics, while the audio side is decodable "as from the final layer". This asymmetry could produce the conclusion that face information emerges only after encoding.
**Evidence Anchor**: `text: §5.4 "face-only votes are not decodable beyond the calibrated answer from mean-pooled vision-encoder features"`
**Why it matters**: The conclusion that "the failure lies at least partly after encoding" rests on a negative result from a deliberately weak probe.
**Suggestion**: Add an attention-pooled or per-frame-max probe on vision-encoder features, or state the pooling limitation next to the conclusion. Report the probe's regularisation and dimensionality.
**Severity**: Minor
**Confidence**: 4 — core expertise for probe controls

### W11: The paper cannot be reproduced from the text
**Problem**: Missing: the prompt and option-letter order (and whether it is permuted, given letter position bias), the objective used to fit Eq. 2 (cross-entropy on vote counts?), whether b is a per-emotion vector, how H′ (the model's own rule) is fitted, the calibration fitting details, the number of samples for the "sampled one-word answers" check, LoRA rank, learning rate and epochs, how dubbed pairs were time-aligned, noise and blur levels, and probe regularisation. The "certainty" measure (entropy? max probability?) behind "more certain with both cues" is not defined.
**Evidence Anchor**: `absence: §3–§5 — expected definitions of certainty, rule-fitting objective, H′ fitting, prompt/letter permutation and training hyperparameters; checked §3 (Read-out, Reproducibility), §4, §5.3, §5.4, captions`
**Why it matters**: The paper presents the framework as reusable (contribution 4), so its definitions must be complete.
**Suggestion**: Add a compact "Implementation" paragraph (about 8 lines) in §4. Define certainty in §5.1. Promising code on acceptance does not substitute for the definitions.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W12: Exclusion criteria for the combination tests are ad hoc, and Fig. 4 shows a subset of models
**Problem**: Baichuan-Omni-1.5 and MiniCPM-o 2.6 are excluded from the unaltered-clip test for answering "Neutral" too often, but MiniCPM-o 4.5, which calls 79% of sharp faces "Neutral", is kept. Fig. 4b shows only Qwen2.5-Omni and Baichuan-Omni-1.5; the exception (MiniCPM-o 4.5, 0.31 vs 0.19) appears only in the text. Fig. 4 uses raw answers, whereas §4.2 argues that raw over-confident answers distort pooling, and the certainty-gain result (Fig. 4a) depends directly on temperature.
**Evidence Anchor**: `figure: Fig. 4b — only Qwen2.5-Omni and Baichuan-Omni-1.5 shown; Fig. 4a — no bar for the rule applied to people's votes`
**Why it matters**: Without a stated criterion, the choice of shown models looks selective. "Reproduces their low gain" (0.05 vs 0.09, 0.03 vs 0.06, 0.15 vs 0.22: the rule under-predicts by about 40% in each case) needs the people baseline: does the log-linear rule on people's own A and V votes reproduce people's 0.36?
**Suggestion**: State a numeric informativeness criterion (for example, entropy of the single-cue answer distribution across clips). Show all included models in Fig. 4b. Add the rule-on-people bar to Fig. 4a. Repeat 4a with calibrated answers, or explain why raw answers are appropriate there.
**Severity**: Minor
**Confidence**: 4 — core expertise

---

## Detailed Comments *

### Title & Abstract
- The 69-100% range correctly reports the least favourable combiner. The abstract should add that the split is computed after calibration fitted to human votes, which removes most of the raw divergence (W2).
- "Training on audio-visual clips barely improves single-cue ones" is accurate. The discussion's "improves only the latter" is not (W6, W8).

### Introduction
- The question is clear and well motivated. Contribution (1) says the result holds "in both orders of the decomposition", but only the Shapley average and the cue-first order (85-105%) are reported. Report the rule-first order as well, or reword.
- A share above 100% (cue-first, up to 105%) means a negative combination gap, so the model's own fusion beats the human rule on its own cues. Say this explicitly. It is informative.

### Methodology / Research Design
- Scoring: see S1, W3 and W4. Differences in log score are the right quantity. The absolute values in Table 1 are dominated by the floor for collapsed models (for example MiniCPM-o 2.6 V, -6.27). A bounded proper score (Brier or spherical) as a secondary check would show the ranking does not hinge on the floor.
- Population-level pooling: the authors correctly limit the interpretation to the population level. Weights fitted on vote frequencies from about ten raters are attenuated by measurement error in the inputs. The vote-like-inputs check addresses this asymmetry for R (S2). A sentence saying so would help readers.
- Identification: see W1, W2 and W7. The decomposition is algebraically sound. What is fragile is the choice of reference combiner and calibration, and the paper should present the share as a function of both.

### Results / Findings
- Table 1 statements check out: below base rates in at least one single-cue condition for every model and in all RAVDESS conditions; accuracy 19-46% vs 56-79%; CREMA-D voice-only accuracy 43-46% vs base 44%.
- Fig. 2 matches the text: combination gap at most about 0.22 (Baichuan-Omni-1.5, RAVDESS); face share 61-69%.
- Fig. 3 matches the text (CREMA-D anger largest; RAVDESS happy smallest, surprise and disgust largest).
- The sentence "on CREMA-D clips where half of the raters nearly agree, ... stay 1.3–2.1 bits per vote below the other half" is hard to parse. Say which predictor, which subset of clips, and below what.

### Discussion
- The limitations paragraph is honest about the Qwen-family backbones and the RAVDESS rater overlap. Add: no human ratings of conflicting clips (W5), the single-seed reverse arm (W6), and calibration fitted to the evaluation target (W2).
- "Training on both matches the better of the two in every condition" holds within 0.01 bits (Table 3).

### Conclusion
- "Progress ... should target perception first and fusion second" over-reaches for the AV target, given that AV supervision is the most efficient route to the AV score (W6). A version conditioned on data availability is supported.

### References
- Outside my focus; several 2026 arXiv citations are recent and could not be checked from the PDF alone.

---

## Questions for Authors *

1. How do the perception and combination gaps change if M is calibrated by temperature only (no per-emotion AV bias fitted to people's AV votes) while A and V are calibrated as now?
2. How are zero vote counts handled in log p_A and log p_V when fitting Eq. 2 and computing H, and how do the perception share and face share change under a different floor or Dirichlet smoothing?
3. In the conflict test, what face-win rates and top-emotion agreement do equal weights, each model's own fitted weights and a max-confidence rule give? Do the human weights fit the models' AV answers better than these alternatives?
4. With three seeds and calibration of the trained rows, does the AV-only arm still recover less than about 20% of the voice-only gain? How does it compare with a single-cue arm matched for training budget?

---

## Minor Issues

### Language / Grammar
- §5.2, lines 204-206: the "half of the raters nearly agree ... below the other half" sentence is ambiguous.
- §5.3, line 257: "both models" refers to Qwen2.5-Omni and Baichuan-Omni-1.5 without naming them first.

### Citation Format
- None within my focus.

### Figures and Tables
- Fig. 2c: the caption mentions error bars, but none are visible on the face-share markers.
- Table 2: add per-model values or intervals, and absolute gaps alongside shares.
- Table 3: add a "calibrated" indicator for the trained rows, and the H/R/M split for the test actors.
- Fig. 4a legend lists "human pooling rule on people's votes", but panel (a) has no such bar.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 76 | Strong | Per-condition soft-label scoring and a perception/combination split in one unit is new for omni-modal models |
| Methodological Rigor (25%) | 62 | Adequate | Many checks anticipated; calibration-before-split, floor and conflict baselines weaken identification |
| Evidence Sufficiency (25%) | 64 | Adequate | Main split robust in direction, magnitude combiner-dependent; reverse arm single seed |
| Argument Coherence (15%) | 66 | Adequate | "Barely moves" contradicts Table 2; "perception first" over-reaches vs Table 3 |
| Writing Quality (15%) | 72 | Strong | Clear and compact; several definitions missing |
| **Weighted Average** | 67.4 | **Major** | |
