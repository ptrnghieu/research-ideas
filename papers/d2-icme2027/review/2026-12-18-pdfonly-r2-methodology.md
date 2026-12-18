# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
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
Whether the bits-per-vote score, the probability floor and the human reference are sound; whether the perception/combination split is identified (calibration, order, Shapley averaging, the population-level log-linear pooling rule and the flexible-combiner check); and whether the inference, the probe controls, the conflict-test baselines and the fine-tuning controls support the stated conclusions. I also checked every number in the text against Tables 1-3 and Figs. 2-4.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

### Confidence Score *
4 — The scoring, calibration and decomposition questions are my core expertise. The omni-model internals (the read-out and the probe positions) are adjacent to it.

### Summary Assessment *
The paper scores four open omni-modal models against human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS clips. It uses a log score in bits per vote, and it splits the audio-visual gap H − M into a perception part (H − R) and a combination part (R − M) using a log-linear pooling rule fitted to people. Its central claim is that 69-100% of the gap is perception, mostly from the face. Probes, a dubbed-conflict test and a LoRA fine-tuning test on Qwen2.5-Omni support this claim. The evaluation design is unusually careful for this venue: it uses a proper scoring rule on soft labels, per-condition references, cross-fitting over actors, a two-order Shapley split, flexible-combiner checks and shuffled-target controls. Most numbers in the text match the tables and figures. The headline share is not yet identified well enough to carry the weight placed on it, for four reasons. First, calibration is asymmetric: M is recalibrated directly on AV votes, but R is not recalibrated after pooling. Second, the human rule is applied to model inputs that lie outside the region it was fitted on, and the share falls as the combiner becomes more flexible (to 69-77% on RAVDESS, with a 0.55-bit absolute combination gap). Third, the conflict test cannot tell combination rules apart and lacks trivial baselines. Fourth, the fine-tuning test leaves out the combination change of the AV-only adapter and has no cross-dataset control. Also, the human reference and the 10^-3 floor are under-specified, and several conclusions about "no difference" rest only on non-significance. All of these can be fixed within six pages with re-analysis rather than new data collection, so I recommend Major Revision.

---

## Strengths *

### S1: A proper scoring rule against full vote distributions, kept separate for each condition
Eq. (1) is the multinomial log score of the votes. It is strictly proper, so it rewards matching the full distribution of people's judgements rather than only the plurality label. The score is reported against two anchors: base rates and a leave-one-out human reference. Because A, V and AV have separate distributions, a divergence can be traced to a condition, which a single-label benchmark cannot do. The accuracy panel in Table 1 ("agreement with a random rater") is a well-chosen companion metric that readers can interpret directly.
**Evidence Anchor**: `equation: Eq. (1) — S(p) = (1/n) Σ_k c_k log2 p_k, the log-likelihood of the votes in bits per vote`

### S2: The decomposition is cross-fitted, averaged over both orders and stress-tested against alternative combiners
The pooling rule and the calibration are both fitted out-of-fold over actors. The split averages both orders (a two-player Shapley value), and the cue-first order is also reported (85-105%). The authors re-run the split with per-emotion weights and with a 16-unit network, both of which fit people better (Table 2). Feeding the rule "vote-like" sampled model inputs addresses the mismatch between noisy human inputs and noise-free model inputs. Together these checks are the right way to probe whether the split is identified.
**Evidence Anchor**: `table: Table 2 — log-linear / per-emotion / network combiners with H and perception-share ranges for both datasets`

### S3: Controls are included where they are most often omitted
Probes are compared with shuffled-target probes, which stay within 0.02 bits of the base rates. The fine-tuning test includes a shuffled-target adapter and a majority-label adapter (Table 3). The conflict test compares against a baseline that shuffles pairs within actors. The demographic comparisons use Holm correction. The paper also states that "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement", which is an honest caveat that is often left out.
**Evidence Anchor**: `table: Table 3 — "shuffled targets (control)" row −2.20/−2.38/−2.34 vs. vote-distribution row −1.66/−1.81/−1.59`

### S4: Internal numerical consistency is good
I checked the following and found them consistent within rounding. The accuracy ranges in §5.1 (19-46% and 56-79%) match Table 1. The shares in §5.2 match Fig. 2(a)-(b) bar lengths (e.g. Baichuan CREMA-D ≈0.54/0.65 ≈ 83%) and Table 2. The face share of 61-69% matches Fig. 2c. The AV fine-tuning gain of 0.41 bits over calibration matches Table 3. The transfer ratios of 84% and 70% follow from Table 3. The Fig. 3 per-emotion means average back to the overall RAVDESS gap (≈1.46 bits).
**Evidence Anchor**: `table: Table 3 — AV −2.00 → −1.59 (0.41 bits); AV-only adapter A −1.73, V −1.87 vs. single-cue adapter −1.66, −1.81`

---

## Weaknesses *

### W1: Calibration before splitting favours M over R and inflates the perception share
**Problem**: Each condition is calibrated (temperature plus per-emotion bias) against human votes in that condition. M, the model's own AV answer, therefore receives about 7-9 free parameters fitted directly to the AV target. R is the human rule applied to calibrated A and V answers, and it is never recalibrated on AV votes after pooling. Because the two predictors get different amounts of fitting to the AV target, R − M (the combination gap) shrinks and H − R grows. The temperature-only variant (87-102%) uses the same unequal treatment, so it does not address this.
**Evidence Anchor**: `text: §4.2 p.2 "We therefore calibrate all three conditions of each model (temperature and per-emotion bias [26], fitted on the other folds) before splitting."`
**Why it matters**: The headline quantity is a ratio of gaps, and a calibration step that helps only one of the two predictors moves that ratio in the direction of the claim.
**Suggestion**: Give the two predictors the same parameter budget. Either (a) also apply a cross-fitted temperature plus bias to R on AV votes, or (b) calibrate M using only the A and V calibration maps. Report the split both ways in Table 2 (one extra column). Also report the split with no calibration at all.
**Severity**: Major
**Confidence**: 5 — core expertise: recalibration and comparison of probabilistic forecasts

### W2: The perception gap is not identified separately from how the combiner extrapolates, and the share falls as the combiner becomes more flexible
**Problem**: The pooling rule, and especially the network combiner, is fitted on people's A and V vote distributions. These are sparse, coarse distributions with about ten votes and many zeros. The rule is then applied to model answers, which are calibrated but differently shaped, often near-collapsed onto "Neutral", and outside the region the rule was fitted on. H − R therefore mixes "worse cues" with "how the combiner behaves on unfamiliar inputs". Table 2 shows the share is sensitive to the combiner: on RAVDESS it falls from 87-100% (log-linear) to 69-77% (network), while the combination gap rises to as much as 0.55 bits. The trend suggests that a still more flexible human combiner could lower the share further, so 69% is not a demonstrated lower bound. The "vote-like inputs" check is reported only for the log-linear rule.
**Evidence Anchor**: `text: §5.2 p.3 "on RAVDESS it shrinks by about 0.3 bits and the combination gap grows (up to 0.55 bits)"`
**Why it matters**: The abstract's "69–100%" and the conclusion's "fusion explains a much smaller part" depend on this split. An absolute combination gap of 0.55 bits on RAVDESS is about as large as the entire CREMA-D total gap (≈0.55-0.65 bits, Fig. 2a), so "much smaller" holds only in relative terms.
**Suggestion**: (i) Run the vote-like-input check for all three combiners, and report how much of the model-input distribution lies inside the human-input support (e.g. the distribution of input entropies for people and for models). (ii) Report absolute combination gaps with CIs in Table 2, not only share ranges. (iii) Add a more flexible combiner, or a learning curve of H against combiner capacity, to show whether the share has levelled off. (iv) Restate the conclusion as "perception is the larger part, and the absolute fusion gap reaches 0.55 bits on RAVDESS".
**Severity**: Major
**Confidence**: 4 — core expertise: identification and extrapolation of decompositions

### W3: The human reference and the 10^-3 floor are under-specified, and a fine-tuned model scores better than the reference
**Problem**: The paper does not say how the leave-one-out human reference turns four to nine other votes into a probability vector (raw frequencies, additive smoothing, or the 10^-3 floor). It also does not say how the zeros in people's A and V vote distributions are handled inside log p_A and log p_V in Eq. (2), whether p is renormalised after flooring, or how clip scores are averaged when n varies. With ~10 votes and unsmoothed frequencies, the reference is dominated by the floor penalty (log2(10^-3) ≈ −10 bits). The A+V+AV adapter (−1.44) and the AV-only adapter (−1.44) both score better than the reference (−1.47, Table 3). This confirms the reference is not a ceiling, but the text still uses it as one ("far below the human reference"). The 10^-2 robustness check covers only the base-rate comparisons in Table 1, not the split.
**Evidence Anchor**: `text: §4.1 p.2 "The human reference is a noisy estimate from four to nine votes, not an upper bound."`
**Why it matters**: The scale of every gap, and the H term in the split, depend on these choices. Without them the scores cannot be reproduced.
**Suggestion**: State the estimator exactly. Prefer a Dirichlet-smoothed leave-one-out reference with the concentration chosen by cross-validation, or a split-half noise ceiling with a correction for sample size. Apply the same smoothing to the human inputs of Eq. (2). Report the perception share at floors of 10^-2 and 10^-4 (one line in the Robustness paragraph). Rephrase "far below the human reference" as a comparison with a noisy benchmark.
**Severity**: Major
**Confidence**: 5 — core expertise: log-score evaluation against finite vote samples

### W4: The fine-tuning test omits the AV-only adapter's combination change, mixes split orders and has no cross-dataset control
**Problem**: (a) For the AV-only adapter only the cue-first perception gap (0.11) is given. From Table 3, its AV score (−1.44) is better than the test-actor H implied by the single-cue adapter (−1.59 + 0.10 + 0.03 ≈ −1.46). Its combination gap is therefore about −0.13, a change of roughly −0.19 bits from +0.06. On that reading, about a third of its 0.56-bit AV gain is in the combination term, which weakens "rather than fusion". (b) The paper compares 0.11 (cue-first) with 0.09 (cue-first), while the 0.48 → 0.10 figure uses an unstated order, and contribution (3) mixes them ("about 0.1 bits"). (c) For an adapter trained on A and V votes, the fall in H − R is close to guaranteed: it is trained to make its A and V answers match the inputs of H, on the same dataset and the same raters. The shuffled-target and majority-label controls do not separate dataset-specific label and rater adaptation from better single-cue perception. Note that majority labels alone already give 0.32 of the 0.41-bit AV gain. (d) Only one seed is used for the AV-only adapter, and there are no intervals for the AV-only versus single-cue contrast.
**Evidence Anchor**: `text: §5.4 p.5 "Its perception gap (cue-first split) falls to 0.11 bits, against 0.09 for the single-cue adapter."`
**Why it matters**: Contribution (3) and the abstract's claim that fine-tuning "repairs mainly this single-cue judgement" rest on this test.
**Suggestion**: Report the full Shapley split (perception, combination, total, with CIs) for every row of Table 3, which needs three extra columns. Evaluate the CREMA-D adapters zero-shot on RAVDESS, scoring A, V and AV with a split, to show the repair is not specific to the dataset. Add a control that permutes vote distributions within the intended emotion. Run three seeds for the AV-only adapter.
**Severity**: Major
**Confidence**: 4 — core expertise: controls for supervised transfer; the arithmetic is inferred from Table 3

### W5: The conflict test cannot tell combination rules apart and lacks trivial baselines
**Problem**: Every rule (human, shared-weight, unweighted product, model-own) predicts a face-win rate of 17-38%. This shows the face-win rate depends on the cues and not on the rule, which means the test cannot discriminate between rules. It cannot show that fusion is human-like. The pair-level check uses a shuffled-within-actor baseline of up to 69%, against 75-86% for the human rule, a margin as small as about 6 points for some models. It is not compared with simple rules such as "follow the voice's top answer", "follow the face's top answer" or "follow the more confident cue". Given prior evidence of audio over-reliance [13], "follow the voice" may come close to 75%. The conflict test uses raw answers while the split uses calibrated answers, and the human rule's 61-69% prediction is an extrapolation to incongruent stimuli, which are outside the congruent clips it was fitted on.
**Evidence Anchor**: `text: §5.3 p.4 "the human rule on a model's own cues names the model's top emotion in 75–86% of pairs (38–69% after shuffling pairs within actors)"`
**Why it matters**: Contribution (2), that "the fusion-specific part is small", relies mainly on this test.
**Suggestion**: Report the pair-level match for each model against the voice-only, face-only and max-confidence baselines, with bootstrap CIs. Rerun on calibrated answers. Report the log score of each rule's prediction against the model's AV distribution, not only top-1 match. State clearly that the test checks whether the model's fusion is self-consistent, not whether it is human-like.
**Severity**: Major
**Confidence**: 4 — core expertise: baselines for predictive checks

### W6: The inference does not match the claims: no intervals on shares, few clusters, and equivalence claimed from non-significance
**Problem**: The paper gives no CIs for the perception shares (Table 2, the abstract's 69-100%), the face shares, the "within 0.02/0.06" agreement claims or the conflict-test rates. The cluster bootstrap over 24 RAVDESS actors, and over 19 test actors in §5.4, has few clusters, and it is not stated whether each bootstrap replicate refits the pooling rule and the calibration. "None of 20 comparisons survives Holm correction" is used to claim the gap "does not differ reliably" with sex, age or race, which treats absence of evidence as evidence of absence. No multiplicity control covers the many range statements.
**Evidence Anchor**: `text: §5.2 p.3 "It also does not differ reliably with the actor's sex, age group or race (none of 20 comparisons survives Holm correction)."`
**Why it matters**: The ranges are presented as robust facts, but their uncertainty is unknown, especially on RAVDESS.
**Suggestion**: Bootstrap the share itself, with the rule and calibration refitted in each replicate, and add CIs to Table 2 and Fig. 2c. Fig. 2c's caption mentions error bars, but none are visible. Use a percentile-t or wild-cluster bootstrap for 19-24 clusters. Replace the demographic sentence with the largest observed difference and its CI, or with an equivalence test against a stated margin.
**Severity**: Major
**Confidence**: 5 — core expertise: resampling inference and multiplicity

### W7: The probe comparison is unequal, and the encoder control is confounded by pooling
**Problem**: A supervised linear probe trained on AV votes is compared with a zero-shot answer calibrated with about 7 parameters. A gain from supervised training is expected and does not by itself show a read-out failure. The shuffled-target control only rules out the probe memorising noise. The encoder comparison uses mean-pooled vision features but the token at the answer position for the final layer, which is a confounded contrast. Only "six model–dataset pairs with encoder features" are covered, and the excluded pairs are not named. Also, face votes are not decodable from the encoder but are decodable from the final layer. That pattern is evidence that encoding is weak for faces, not only the read-out, yet the paper concludes that the failure lies "after encoding".
**Evidence Anchor**: `text: §5.4 p.4 "face-only votes are not decodable beyond the calibrated answer from mean-pooled vision-encoder features"`
**Why it matters**: The Introduction's claim that §5.4 "locates the failure ... mainly in the read-out" rests on this comparison.
**Suggestion**: Compare the probes against a matched supervised baseline. One option is a probe on an emotion-agnostic model or a randomly initialised encoder, in the style of control tasks. Another is the fine-tuned read-out. Use the same pooling (attention-pooled or mean-pooled) at both layers. Probe A and V votes from single-cue inputs as well, and report all eight pairs or explain the missing two.
**Severity**: Minor
**Confidence**: 4 — adjacent field: probing methodology

### W8: Reproducibility from the paper alone is limited
**Problem**: The paper leaves out the following: the exact prompt and the letter order, and whether the order was permuted (it is fixed, so letter-position bias is confounded with per-emotion bias); how the dubbed clips were made and aligned; the blur kernel and the noise levels (the voice-noise result has no numbers or figure); the LoRA rank, learning rate and epochs; the probe regularisation; the network training settings; the number of bootstrap replicates; and how scores are weighted across clips. Code is promised only "on acceptance".
**Evidence Anchor**: `text: §5.3 p.4 "Noise in the voice makes the models rely more on the face, as a reliability-weighting observer would."`
**Why it matters**: The diagnostic framework is offered as reusable (contribution 4), but without these details it cannot be re-implemented.
**Suggestion**: Add a compact "Implementation details" paragraph or footnote with these items, give numbers for the voice-noise test, and run one permuted-letter-order check on the 600-clip subset.
**Severity**: Minor
**Confidence**: 5 — core expertise: reproducibility of evaluation pipelines

### W9: Models that collapse to "Neutral" are pooled into the headline ranges and confound the per-emotion result
**Problem**: MiniCPM-o 2.6 answers "Neutral" in every CREMA-D condition, and Baichuan does so on voice-only clips. For such models both R and M are close to constant, so R − M is pinned near zero and the share is close to 100% by construction. They are nevertheless included in the 83-100% range. The finding that the gap is "smallest for neutral expressions" on CREMA-D (Fig. 3) is likewise expected from models that answer Neutral. The inclusion criterion is also inconsistent: MiniCPM-o 4.5, which calls 79% of sharp faces Neutral, is kept as informative in §5.3, while Baichuan and MiniCPM-o 2.6 are excluded for the same behaviour.
**Evidence Anchor**: `text: §5.1 p.3 "MiniCPM-o 2.6 does so in every CREMA-D condition."`
**Why it matters**: Degenerate cases inflate the headline range and the per-emotion pattern.
**Suggestion**: Lead with the 88-100% range for the non-collapsing models, state one rule for deciding which models are informative, and show Fig. 3 excluding the models that collapse.
**Severity**: Minor
**Confidence**: 4 — core expertise: degenerate-forecast effects on decompositions

---

## Detailed Comments *

### Title & Abstract
- The abstract's "69–100% ... under three pooling rules" is accurate, since the lower end is the network combiner on RAVDESS. It should add that the absolute combination gap reaches 0.55 bits there (W2).

### Introduction
- Contribution (1) says the result holds "in both orders", but only the cue-first order (85-105%) and the Shapley average are reported. Report the rule-first order explicitly.
- Contribution (3), "0.48 to about 0.1 bits whether...", combines a figure from an unstated split order with cue-first figures (W4).

### Methodology / Research Design
- Eq. (2) is a population-level pool fitted across different raters. This is acknowledged, and the authors correctly avoid treating it as an observer model.
- Human A and V inputs are noisy (~10 votes), which attenuates the fitted weights (errors-in-variables). The vote-like-input check is the correct response and should be extended to all combiners (W2).
- For the face share in Fig. 2c, the paper does not say whether it is order-averaged (replacing V first versus A first). Please state this.
- The read-out renormalises letter probabilities, but only 0.77 of the mass falls on the letters for Qwen2.5-Omni. The paper should report whether the share changes when clips are weighted by letter mass, beyond the top-half check it already gives.

### Results / Findings
- Table 1 reports raw (uncalibrated) scores. 23 of the 24 model log-likelihood cells fall below the base rates, which mostly reflects over-confidence combined with the floor. Add the calibrated scores, which the split uses, as a second block, or give them in the text.
- §5.1 states that "most models are less certain with both cues than with the voice alone", but no number or figure supports it. Fig. 4a shows only three models, while the text gives 2-22%; the 2% value presumably belongs to MiniCPM-o 2.6, which is not plotted.
- The sentence "on CREMA-D clips where half of the raters nearly agree, the raw answers ... stay 1.3–2.1 bits per vote below the other half" is hard to parse. It also uses raw answers whereas the rest of the section uses calibrated ones.
- The face-to-voice weight ratio for Qwen2.5-Omni is 1.1-1.2 on unaltered clips but 1.03 on the 600-clip blur subset ("none"). Please explain the difference.

### Discussion
- "Combining the conditions also removes the small fusion remainder (Table 3)": Table 3 contains no gaps. Either add the gaps to the table (W4) or cite the text instead.
- The limitations section is honest, but it should also note that the conclusions are relative shares (W2) and that the human reference is not a ceiling (W3).

### Conclusion
- "Fusion explains a much smaller part of the gap" is too strong for RAVDESS under the network combiner (W2).

### References
- Outside my focus.

---

## Questions for Authors *

1. If R is recalibrated on AV votes with the same temperature and bias budget as M, cross-fitted, what are the perception shares under each combiner (W1)?
2. Exactly how are the human reference and the human A and V inputs to Eq. (2) smoothed or floored, and how do the shares change with floors of 10^-2 and 10^-4 (W3)?
3. What are the Shapley perception, combination and total gaps for every row of Table 3, in particular the AV-only and A+V+AV adapters, and how do the CREMA-D adapters score on RAVDESS (W4)?
4. In the conflict test, how often does the model's AV top answer equal its own voice-only top answer, its face-only top answer, or the top answer of its more confident cue (W5)?

---

## Minor Issues

### Language / Grammar
- §5.2 "Strong emotions, all speakers": the heading suggests intensity levels, but no intensity analysis is reported.

### Citation Format
- Outside my focus.

### Figures and Tables
- Fig. 2c: the caption says there are error bars, but none are visible on the face-share markers.
- Fig. 4b plots only two models, while the text gives figures for all four. Add the other two or say they are omitted.
- Table 2: add CIs and absolute gaps.
- Table 3: say whether the "Human reference" row uses the same 19 test actors. Its −1.47 differs from Table 1's −1.44, and §5.4's probe paragraph also quotes −1.47.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Applying cue-combination analysis to omni-model evaluation against per-condition votes is new and useful |
| Methodological Rigor (25%) | 62 | Adequate | Careful design, but the split is not yet identified (W1, W2), and the conflict and fine-tuning tests lack key controls (W4, W5) |
| Evidence Sufficiency (25%) | 60 | Adequate | Many checks, but no CIs on the shares, few clusters, and the AV-only split is missing |
| Argument Coherence (15%) | 72 | Strong | Consistent narrative, though relative shares are presented as absolute conclusions |
| Writing Quality (15%) | 74 | Strong | Dense but precise. Implementation details are missing |
| **Weighted Average** | 68 | **Major** | |
