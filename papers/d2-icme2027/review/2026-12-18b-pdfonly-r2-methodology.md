# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 1 (Methodology)

### Reviewer Identity *
Statistician specialising in proper scoring rules, probabilistic calibration and evaluation against soft (vote-distribution) labels.

### Review Focus *
Whether the bits-per-vote score, the probability floor and the human reference are sound. Whether the single-cue/combination split is identified, given the order dependence, the Shapley averaging and the calibration done before splitting. Also the population log-linear pooling rule and its robustness table, the inference, and the controls behind the probe, conflict and fine-tuning tests. All numbers were cross-checked between the text, Tables 1–3 and Figs. 2–4.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision**
- [ ] **Reject**

### Confidence Score *
4

### Summary Assessment *
The paper scores four 7–8B omni-modal models against human vote distributions collected separately for voice-only (A), face-only (V) and audio-visual (AV) presentations of CREMA-D and RAVDESS clips. It uses a per-vote log score. It splits the AV gap to people, H − M, into a "single-cue gap" (H − R) and a "combination gap" (R − M) using a population-level log-linear pool fitted to people. It reports that the single-cue part dominates (69–100%), mostly from the face, and that LoRA fine-tuning on vote distributions mainly repairs single-cue judgement.

The evaluation design is unusually careful for this venue. It uses a proper score against soft labels, base-rate and human references, calibration before splitting, both orders of the split, three combiners and several robustness checks. The reported numbers are largely consistent across text, tables and figures.

However, the split is weakly identified in three ways:
- The combination gap is capped by how informative the model's single-cue answers are, and no null model or oracle combiner shows what values the split can take.
- The Shapley-averaged "single-cue gap" depends on the model's own AV answer. As a result, the fine-tuning result that AV-only training drives the single-cue gap to 0.01 bits appears to be largely a consequence of how the split is built.
- The human A/V inputs to H are noisy, the human reference is heavily smoothed, and some RAVDESS raters appear in more than one condition. These asymmetries can inflate the single-cue gap.

The "read-out" localisation rests on a probe comparison that is not like-for-like. The fine-tuning test does not separate the paper's account from generic task adaptation.

The headline direction is probably right, given how large the single-cue bars in Fig. 2 are. But the shares, the read-out claim and the fine-tuning interpretation need re-analysis, which justifies Major Revision.

---

## Strengths *

### S1: A proper scoring rule against per-condition vote distributions, with two reference points
Eq. (1) is the log score of a random rater's vote. It is strictly proper for the per-clip vote distribution and is expressed in an interpretable unit (bits per vote). It is framed by base rates and a leave-one-rater-out human reference, and reported alongside an agreement-with-random-rater accuracy (Table 1). This is the right target for a subjective task, and it is what allows the gap to be split additively at all.
**Evidence Anchor**: `equation: Eq. (1) — S(p) = (1/n) Σ_k c_k log2 p_k, with base-rate and human-reference rows in Table 1`

### S2: Calibration before splitting, both orders of the split, and R recalibrated after pooling
The authors correctly note that pooling two over-confident distributions compounds miscalibration and would inflate H − R. They calibrate all three conditions on held-out folds and report the cue-first order, the rule-first order and their Shapley average. They also report a variant in which R gets the same post-hoc correction as M (Table 2). This anticipates the most obvious objection to the decomposition.
**Evidence Anchor**: `text: §4.2 "pooling two over-confident answers compounds their errors, which would inflate the single-cue gap"`

### S3: Robustness beyond one pooling rule, reported with direction
Table 2 refits two more flexible combiners: per-emotion weights and a 16-unit network. Both fit people better than the log-linear rule (H = −1.39/−1.35 vs −1.42 on CREMA-D), and the paper reports honestly that on RAVDESS the combination gap grows to up to 0.55 bits. Reporting a result that moves against the thesis adds credibility.
**Evidence Anchor**: `table: Table 2 — rows "per-emotion weights" and "network, 16 units", share 69–77% on RAVDESS`

### S4: A rule-free bound in the conflict test
The observation that a model following only its own face-only answer would let the face win in only 18–42% of dubbed pairs is an elegant bound that does not depend on any rule. It supports "they read the face worse" without assuming a fusion model. The paper is also explicit that the 61–69% for people is a prediction, not a measurement.
**Evidence Anchor**: `text: §5.3 "even always following its own face-only answer would let the face win in only 18–42% of pairs"`

### S5: Controls for the probe and fine-tuning
Shuffled-target probes stay within 0.02 bits of the base rates. Fine-tuning includes a shuffled-target arm, a majority-label arm and three seeds for the main arms, and Table 3 states that all trained rows are calibrated alike. These are the right first controls. My concerns below are about what they do not rule out.
**Evidence Anchor**: `table: Table 3 — "shuffled targets (control)" −2.20/−2.38/−2.34 vs zero-shot calibrated −2.04/−2.02/−2.00`

---

## Weaknesses *

### W1: The split cannot detect a fusion failure in a model whose single-cue answers are uninformative (no null model or oracle combiner)
**Problem**: The combination gap R − M only measures how M departs from the human rule applied to the model's own cue answers. Consider a model that ignores its input and outputs base rates in all three conditions. Then R is close to M (pooling base rates gives roughly base rates), so the combination gap is near 0 and the split reports about 100% single-cue gap. The split therefore cannot show a fusion failure in a model that reads the cues poorly. "Single-cue share is high" is partly what one expects for any weak model, not evidence that fusion is fine. The paper's own data illustrate this: MiniCPM-o 2.6, which answers "Neutral" in every CREMA-D condition, gets one of the highest single-cue shares (about 93% in Fig. 2a). Separately, the human rule is fitted to human-scale inputs and may be the wrong combiner for model-scale inputs. No analysis shows how much an oracle combiner fitted to the model's A/V answers could recover.
**Evidence Anchor**: `figure: Fig. 2(a) — MiniCPM-o 2.6, which "does so [answers Neutral] in every CREMA-D condition", shows single-cue ≈0.63 vs combination ≈0.04 bits`
**Why it matters**: Contribution (2), "the fusion-specific part is small", and the conclusion that fusion should come second both rely on the combination gap being informative about fusion quality.
**Suggestion**: In about four table rows, add:
- (a) the split for two null predictors: base rates in all conditions, and "AV answer = own A answer";
- (b) an oracle combiner R* = log-linear rule fitted to map the model's calibrated A/V answers onto people's AV votes (cross-fitted). Report H − R* as the part no fusion of these readings could recover, and R* − M as the fusion headroom.

Report the gaps in absolute bits with intervals rather than as shares.
**Severity**: Major
**Confidence**: 5 — core expertise: decomposition of scoring-rule gaps

### W2: The Shapley-averaged "single-cue gap" depends on the model's own AV answer, so the fine-tuning numbers partly reflect how the split is built
**Problem**: The Shapley single-cue gap is ½[(H − R) + (H′ − M)]. Its rule-first term involves M, the model's own AV answer. Improving M alone therefore shrinks the reported "single-cue gap" even when the A/V answers do not change. Table 3 shows this happening:
- The A+V-trained adapter (A −1.66, V −1.81) has a single-cue gap of 0.10 bits.
- The A+V+AV adapter has almost identical single-cue scores (A −1.66, V −1.82) but a single-cue gap of 0.01.
- The AV-only adapter has worse single-cue answers (−1.73/−1.87) than the A+V adapter, yet the smaller gap (0.01 vs 0.10).

H on the test actors is not reported, but the paper's own numbers imply it is about −1.46: zero-shot M = −2.00 plus a total gap of 0.48 + 0.06. On that basis, the AV-only adapter has total gap ≈ −0.02 and cue-first combination gap ≈ −0.12 (reported −0.11 to −0.13). Its cue-first single-cue gap is then ≈ +0.10, the same as the A+V adapter. The 0.01 is the average of roughly +0.10 and −0.08. The paper's statement that AV training "repairs the same judgement" down to 0.01 bits is therefore largely a product of how the split is built. The underlying data actually show an AV-specific (fusion) gain of about 0.12 bits, comparable to the remaining single-cue gap.
**Evidence Anchor**: `text: §5.4 "its single-cue gap falls to 0.01 bits (0.01 also when trained on all three conditions)"`
**Why it matters**: Contribution (3) and the Discussion ("combining the conditions also removes the small fusion remainder") rest on this number. It also bears on the main split: the large gap between cue-first and rule-first ranges in Table 2 (85–98% vs 68–94% on CREMA-D) shows a sizeable interaction, which Shapley averaging hides.
**Suggestion**:
- For every fine-tuned arm, report H on the test actors and both orders.
- Base the single-cue claim on the cue-first quantity H − R (a function of the A/V answers only) together with the direct A/V scores.
- In the main analysis, report the interaction term (the difference between the two orders) alongside the Shapley value.
- Rephrase §5.4 and the Discussion accordingly.

This fits within the existing Table 3 by adding two columns.
**Severity**: Major
**Confidence**: 4 — core expertise; the test-actor H is inferred from reported numbers, so the authors should confirm it

### W3: Noisy human references, heavy smoothing and rater overlap bias the comparison toward a large single-cue gap
**Problem**: Three related issues.
- (i) The human reference uses add-0.5 smoothing on 5–11 other votes (CREMA-D, 6 classes) or 4–9 votes (RAVDESS, 8 classes). That is 3–4 pseudo-counts against as few as 4 real votes, so the reference is heavily shrunk toward uniform. It is beaten by H, a cross-condition prediction from different raters (CREMA-D −1.42 vs −1.44; RAVDESS −1.05 vs −1.21, and −1.00 with the network). It is also beaten by the fine-tuned model (−1.44 vs −1.47). The reference therefore anchors neither the "far below people" framing nor any ceiling.
- (ii) H's inputs are noisy, smoothed finite-sample vote vectors, whereas R's inputs are exact model probabilities. The pooling weights are fitted on noisy inputs (errors-in-variables attenuation) and then applied to inputs with a different noise structure. The "vote-like inputs" row (103–118%) shows that the shares respond strongly to this.
- (iii) In RAVDESS a rater could see the same recording in more than one condition. Rater-specific information in the A/V votes then improves H but cannot improve R, which inflates H − R specifically.
**Evidence Anchor**: `text: §6 "in RAVDESS a rater could see the same recording in more than one condition"`
**Why it matters**: The single-cue gap is measured against H. If H is improved by information unavailable to any model, such as same-rater leakage, part of the "single-cue gap" is unrecoverable by construction.
**Suggestion**:
- Replace the add-0.5 reference with a Dirichlet-multinomial leave-one-out predictor whose concentration is fitted by maximum likelihood, or report its sensitivity to the smoothing constant.
- Report the fraction of RAVDESS AV votes from raters who also rated the same clip in A or V, and recompute H and the split without them, or at least bound the effect.
- Promote the "vote-like inputs" analysis from a robustness row to a stated symmetric-noise variant of the main estimate.
**Severity**: Major
**Confidence**: 5 — core expertise: evaluation against soft labels

### W4: The "read-out, after encoding" localisation rests on comparisons that are not like-for-like
**Problem**: The paper argues the failure lies in the read-out from two comparisons. Neither is like-for-like:
- (a) A supervised linear probe on the final layer, with thousands of parameters fitted to AV votes, beats the model's answer after temperature-plus-per-emotion-bias calibration, which has K+1 parameters. Some advantage is expected from supervision alone. The shuffled-target control shows the probe does not memorise noise, but not that the comparison is matched in supervision.
- (b) Face-only votes are decodable from the final layer but not from mean-pooled vision-encoder features. Mean pooling over frames and patches discards the spatial information that facial expression needs, while the final-layer probe sees a representation that has attended over all tokens. The voice comparison does not say whether the audio encoder was pooled the same way.

Given the authors' own account, a natural check is also missing: recompute the split with probe-based distributions, or a richer calibration such as a full K×K affine map on logits, for all three conditions. If the single-cue share collapses under a richer read-out, that would support the read-out claim directly. If it does not, the claim needs revising.
**Evidence Anchor**: `text: §5.4 "face-only votes are not decodable beyond the calibrated answer from mean-pooled vision-encoder features (a simple probe)"`
**Why it matters**: The Introduction (l. 41–42), Discussion (l. 358–359) and abstract framing localise the bottleneck in the read-out. The evidence supports "linearly decodable at the final layer", not "the encoder is fine".
**Suggestion**:
- Use an attention-pooled or per-frame probe on the vision encoder with the same supervision and regularisation as the final-layer probe.
- Report the same pooling for the audio encoder.
- Add a matrix-calibration baseline between "calibrated answer" and "probe".
- Recompute the split with the probe outputs.

One extra row in a small table, plus two sentences.
**Severity**: Major
**Confidence**: 4 — core expertise in calibration and probe controls; less so in vision-encoder specifics

### W5: The fine-tuning test does not separate "single-cue judgement is the bottleneck" from generic task adaptation
**Problem**: The prediction tested is that training on single-cue clips improves AV. Generic adaptation predicts the same outcome: learning the label set, the CREMA-D actors and sentences, the letter format, and a better label prior than per-emotion bias calibration provides. Several observations fit generic adaptation:
- Majority-label training already gives about 80% of the AV gain (−1.68 vs −1.59, from −2.00).
- AV-only training improves A and V.
- Every arm improves every condition ("Training in any condition improves all three").

The arms that would discriminate between the accounts (AV-only, majority labels) have one seed. The shuffled control only rules out "any LoRA update helps", and it actually does worse than zero-shot.
**Evidence Anchor**: `table: Table 3 — "majority labels" AV −1.68 vs "vote distributions (3 seeds)" −1.59 vs zero-shot −2.00; caption "Training in any condition improves all three"`
**Why it matters**: Contribution (3) is presented as a test of the account. As designed, it would come out the same if the account were false.
**Suggestion**: Add a cue-specific prediction test: train on A only and report V and AV; train on V only and report A and AV. Check whether the change in M after training matches the change predicted by R, that is, whether the human rule applied to the retrained A/V answers predicts the new AV score. Run AV-only and majority-label arms with three seeds. Soften "repairs mainly this single-cue judgement" to what the data show.
**Severity**: Major
**Confidence**: 4 — core expertise in experimental controls

### W6: The combination tests (Fig. 4) use raw answers, an undefined "certainty" measure and weak chance baselines
**Problem**:
- §5.3 and Fig. 4 use raw, uncalibrated answers, unlike the split.
- "More certain" is not defined (entropy? max probability?). It is compared between exact model probabilities and noisy ~10-vote human distributions from different raters, which are not commensurable.
- The JS comparison ("within 0.02 bits of people's") has the same asymmetry, because JS to an empirical distribution is inflated by sampling noise.
- The claim that the rule "reproduces" the models' certainty gain is generous: Fig. 4a shows 0.05 vs 0.09, 0.03 vs 0.06 and 0.15 vs 0.22, a 30–50% relative shortfall.
- In the conflict test, the shuffled-pair baseline is already 38–69% against 64–97% for the rules. Ranges over models overlap and no per-model or chance-corrected figures are given.
**Evidence Anchor**: `figure: Fig. 4(a) — model's own 0.09/0.06/0.22 vs human rule on model's cues 0.05/0.03/0.15`
**Why it matters**: These tests are the main independent support for contribution (2).
**Suggestion**:
- Use calibrated answers.
- Define certainty, and compare like with like, for example by sampling model votes to each clip's n.
- Report per-model agreement with a chance correction (κ against the shuffled-pair baseline), or the log-likelihood of the model's AV answer under each candidate rule.
- Replace "reproduces" with the numbers.
**Severity**: Major
**Confidence**: 4 — core expertise

### W7: Inference is under-specified: intervals for shares, refitting inside the bootstrap, few clusters
**Problem**:
- Shares are ratios with no intervals (Table 2 gives only ranges over models).
- It is not stated whether calibration, the pooling rule and the cross-fitting folds are refitted within each cluster-bootstrap replicate. Resampling actors with replacement while keeping actor-wise folds risks duplicated actors appearing across folds.
- RAVDESS has only 24 clusters, for which percentile bootstrap coverage is poor.
- Many robustness variants are summarised by point ranges with no adjustment for multiplicity, and fine-tuning intervals rest on 19 test actors.
**Evidence Anchor**: `text: §4.1 "Intervals are 95% cluster bootstraps over actors."`
**Why it matters**: The headline difference (single-cue bars of about 0.5–1.5 bits vs combination bars of at most 0.22 in Fig. 2) is large enough to survive. Secondary claims "for every model" (face share 61–69%, per-emotion ordering in Fig. 3, the 0.10 vs 0.01 contrast) are not.
**Suggestion**:
- State that all fitted components are refitted per replicate, with folds drawn within the resample.
- Give per-model intervals for the share and the interaction term.
- Use a BCa or studentised bootstrap for RAVDESS.
- Label robustness rows as descriptive.

One sentence plus intervals in Table 2.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W8: The headline range is narrower than the reported analyses support
**Problem**: The abstract gives 69–100%. The paper's own analyses range from 60% (Baichuan, other option orders, §5.2) and 68% (rule-first order, Table 2) up to 105–118% (cue-first on RAVDESS; vote-like inputs). In §5.2, "(69–100%)" is attached to "the most flexible combiner", but that row is 74–84% / 69–77%.
**Evidence Anchor**: `text: Abstract "accounts for 69–100% of the total, after calibration and under three pooling rules"`
**Why it matters**: Readers will take the abstract range as the full uncertainty envelope.
**Suggestion**: State the main-analysis range and the full envelope across variants, and fix the attribution in l. 227–229.
**Severity**: Minor
**Confidence**: 5 — direct check of reported numbers

### W9: The floored score and the comparison of raw scores with references are under-specified
**Problem**: It is not stated whether probabilities are renormalised after the 10⁻³ floor. Without renormalisation, the score is not a proper score of a distribution. Raw scores in Table 1 are dominated by the floor (≈10 bits per missed vote). The human reference uses add-0.5 smoothing, whereas the models use the floor, so the two are regularised differently. Clips are weighted equally rather than votes, which is not stated. The probability floor applied to model inputs in Eq. (2), where log p = −∞ is possible, is also not stated.
**Evidence Anchor**: `equation: Eq. (1) — "with probabilities floored at 10−3"`
**Why it matters**: This affects the interpretation of Table 1 and of the "below base rates" claims, though it is partly addressed by the 10⁻² check.
**Suggestion**: One sentence each: floor-then-renormalise, the input floor used for Eq. (2), and the clip weighting. Make it explicit that the calibrated scores, not the raw ones, are the substantive comparison.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W10: The face-share split is order-dependent, and the face condition is confounded with silent-video input
**Problem**: "Replacing people's judgement of one cue at a time" is again order-dependent, and the paper does not say whether it is Shapley-averaged. The V condition is silent video, which for audio-centric omni models may be an out-of-distribution input format rather than a test of face reading. The 6-fps check addresses frame rate, not silence.
**Evidence Anchor**: `text: §5.2 "Replacing people's judgement of one cue at a time with the model's splits the single-cue gap between the cues (Fig. 2c)."`
**Why it matters**: "Mostly the face" is a headline claim.
**Suggestion**: State that the face share is Shapley-averaged over the two replacement orders. As a control, give the V condition with a neutral or silent audio track, or with low-level noise.
**Severity**: Minor
**Confidence**: 3 — the silent-video point is partly outside my core expertise

### W11: The analysis cannot be reproduced from the paper alone
**Problem**: Several components are underspecified:
- the calibration objective and parameterisation;
- the fitting objective for Eq. (2) and the dimension of b;
- how H′ (the model's own rule) is fitted, and its goodness of fit;
- network regularisation;
- the definition of "certainty";
- probe layer, pooling, regularisation and evaluation split;
- LoRA rank, learning rate and epochs;
- how the 1,020/1,008 dubbed pairs and the 600-clip subsets were selected;
- the voice-noise levels, for which no numbers are given at all.

Code release is promised only on acceptance.
**Evidence Anchor**: `absence: §3–§5 — expected fitting objectives for calibration/Eq. (2)/H′, probe and LoRA hyper-parameters, pair-selection and noise levels; checked §3, §4.1–4.2, §5.2–5.4, captions of Tables 1–3 and Figs. 2–4`
**Why it matters**: A diagnostic framework presented as reusable (contribution 4) needs to be re-implementable.
**Suggestion**: A compact "Implementation details" paragraph of about 8 lines, made possible by trimming §6. Provide an anonymised code link for review.
**Severity**: Minor
**Confidence**: 5 — direct check

---

## Detailed Comments *

### Title & Abstract
- The abstract states the claims clearly. The 69–100% range should either be the main-analysis range or the full envelope (W8). "Training on human votes repairs mainly this single-cue judgement" overstates what Table 3 can show (W2, W5).

### Introduction
- The diagnostic question (single-cue vs fusion) is well posed and the remedy framing is useful. The read-out localisation in l. 41–42 should be weakened until W4 is addressed.

### Literature Review / Theoretical Framework
- The log-linear pool is correctly motivated as a generalisation of Massaro's multiplicative model, and the population-level caveat (l. 165–169) is appropriate. One gap: a log-linear pool of population marginals is not a model of any individual. When the weights are interpreted as "how strongly AV votes follow each cue", they are confounded with how sharp the inputs are (the face-to-voice ratio of 1.5 vs 1.1–1.2).

### Methodology / Research Design
- Score: see S1 and W9.
- Split: see W1–W3.
- Calibration: temperature plus per-emotion bias is a minimal family. If model errors are systematic confusions, as with Neutral collapse, a richer calibration could move the split (W4).
- Inference: see W7.

### Results / Findings
- **Internal consistency, checked against tables and figures:**
  - Table 1 claims (below base rates, "on RAVDESS in all of them", 19–46% vs 56–79%, CREMA-D A accuracy ≈ base 44%) are consistent.
  - Fig. 2 bars reproduce the 83–100% and "≤ 0.22 bits, largest for Baichuan" statements.
  - Fig. 2c is consistent with 61–69%.
  - Fig. 3 is consistent with the emotion ordering.
  - Fig. 4b is consistent with 18–38% vs 61%.
  - The fine-tuning gain of 0.40–0.42 matches −1.59 vs −2.00.
- **Small discrepancies:**
  - AV-only gains computed from Table 3 are 0.31 and 0.15, against 0.32 and 0.14 in the text, presumably rounding.
  - The probe paragraph quotes a human reference of −1.47, which is the Table 3 test-actor value, while Table 1 gives −1.44 for all actors. Is the probe evaluated on the 19 fine-tuning test actors or on five folds?
  - The "Strong emotions" paragraph switches to raw answers, and "clips where half of the raters nearly agree … below the other half" is unclear.

### Discussion
- The limitations paragraph is candid. Add the identification limit in W1: the split cannot show a fusion failure in a model whose cue answers carry little information. Also add the rater-overlap bias (W3).

### Conclusion
- "Fusion second" should be qualified by the fine-tuning finding of a roughly 0.12-bit AV-specific gain (W2).

### References
- Not my focus. Several 2026 arXiv citations; no methodological concern.

---

## Questions for Authors *

1. What is H on the 19 test actors, and what are the cue-first and rule-first single-cue gaps for each fine-tuned arm in Table 3? In particular, is the AV-only adapter's cue-first single-cue gap about 0.10 bits, as the reported numbers imply?
2. What does the split give for a base-rate (input-ignoring) predictor, and what is the fusion headroom R* − M when an oracle log-linear combiner is fitted from each model's calibrated A/V answers to people's AV votes?
3. In RAVDESS, what fraction of AV votes come from raters who also rated the same recording in A or V, and how do H and the single-cue share change when those votes are excluded?
4. Are the calibration, the pooling rule (including H′) and the cross-fitting folds refitted inside each cluster-bootstrap replicate? How are duplicated actors handled across folds?

---

## Minor Issues

### Language / Grammar
- l. 243: "clips where half of the raters nearly agree" — rephrase, for example as "the half of clips with the highest rater agreement", and say what "below the other half" compares.
- l. 268–269: replace "reproduces their missing certainty gain" with the numbers.

### Citation Format
- No issues within my remit.

### Figures and Tables
- Fig. 4 caption: error bars appear only in (c). Add intervals to (a) and (b), or say why they are omitted.
- Table 2: add per-model intervals, or at least the interaction term (cue-first minus rule-first).
- Table 3: add an H row (test actors) and a column with the split for each arm.

### Layout
- §6 has room to trade a few lines for an "Implementation details" paragraph (W11).

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 76 | Strong | Per-condition soft-label scoring plus a cue-integration split is a new diagnostic for omni-modal models |
| Methodological Rigor (25%) | 60 | Adequate | Careful calibration and robustness checks, but the split is weakly identified (W1–W3) and the probe and fine-tuning controls do not discriminate (W4, W5) |
| Evidence Sufficiency (25%) | 62 | Adequate | Headline direction well supported by Fig. 2; read-out and fine-tuning claims over-reach |
| Argument Coherence (15%) | 70 | Adequate | Coherent narrative; the Shapley 0.01 result and "reproduces" claims are overstated |
| Writing Quality (15%) | 74 | Strong | Dense but clear; implementation details missing |
| **Weighted Average** | 67 | **Major** | |
