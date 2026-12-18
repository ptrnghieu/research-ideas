# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Open Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review (PDF only)

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 1 (Methodology)

### Reviewer Identity *
Statistician specialising in proper scoring rules, probabilistic calibration and evaluation against soft (vote-distribution) labels.

### Review Focus *
Whether the bits-per-vote score, its floor and the human reference are sound; whether the single-cue/combination split is identified (order, Shapley, calibration, pooling rule, input format); and whether the read-out, conflict and fine-tuning tests and their inference support the localisation claims. I also checked every number in the text against Tables 1-3 and Figs. 2-4.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — the core claim survives, but three secondary claims need re-analysis or rewording, and the paper should state which choices drive the headline percentages
- [ ] **Reject**

### Confidence Score *
4

### Summary Assessment *
The paper compares four open 7-8B omni-modal models with CREMA-D and RAVDESS vote distributions collected separately for voice-only, face-only and audio-visual presentation. It scores answers by log-likelihood per human vote and splits the AV gap with a log-linear pooling rule fitted to people: H - M = (H - R) + (R - M). It reports that the single-cue part dominates (69-100%), mostly from the face, and that LoRA fine-tuning on vote distributions mainly closes the single-cue part. Methodologically, this is a careful diagnostic paper. It uses cross-fitting over actors, calibrates before splitting, gives a Shapley average over orders, uses two more flexible combiners and checks the best-combiner headroom. I could reconcile almost all numbers in the text with the tables. The qualitative headline (the single-cue gap is larger than the combination gap) survives every alternative the authors report. Three things are weaker. First, the claim that the face fails "before the read-out, in how the frames are encoded" sits uneasily with the probe ranges the paper reports, and it is contradicted by the face-only gain from fine-tuning with frozen encoders. Second, the "human reference" is over-smoothed: H itself beats it, so it cannot support the claim that adapters "beat the human reference". Third, the size of the single-cue share depends on how the noisy human vote proportions enter the rule fitted on them, moving from 83-96% to 103-118% with vote-like inputs. Inference and reproducibility details are also thin. The fixes are mostly analyses the authors already have the pieces for, plus rewording, so I recommend Major Revision rather than rejection.

---

## Strengths *

### S1: The decomposition is set up and stress-tested well
Eq. 3 is an exact counterfactual split, and the authors acknowledge that it depends on order and report the Shapley average. They calibrate all three conditions before splitting, because pooling two over-confident answers would inflate R's error. They also check the reverse asymmetry ("R recalibrated after pooling"). Table 2 reports cue-first, rule-first, temperature-only, vote-like inputs and two more flexible combiners. The combiners are evaluated on how well they describe people, by their H, not only by the share they produce. This is the right way to check whether a conclusion follows from a model-specific assumption.
**Evidence Anchor**: `table: Table 2 — rows log-linear / per-emotion / network (H = -1.42/-1.39/-1.35 CREMA-D) and order/calibration rows`

### S2: The best-combiner headroom check answers the right question
The authors fit a 16-unit network to people's AV votes on the model's own (re-mapped) cues. It gains at most 0.14 bits against total gaps of 0.56-1.70 bits. This bounds what any fusion of the model's single-cue outputs could recover, so the argument does not depend only on the log-linear rule.
**Evidence Anchor**: `text: §5.2 "gains at most 0.14 bits over the human rule on those cues, against total gaps of 0.56–1.70 bits"`

### S3: The paper uses a proper score against soft labels and reports two references
The paper uses the log score of the vote counts, not majority accuracy. It reports base-rate and inter-rater references, grey-codes cells below the base rate and checks a 10^-2 floor. The distinction between raw and calibrated answers ("this is mostly over-confidence") is drawn correctly, and the accuracy panel is labelled as agreement with a random rater, which makes it comparable with the human reference.
**Evidence Anchor**: `table: Table 1 — base rates, human reference, grey cells, floor note in caption`

### S4: The fine-tuning test has the right baselines and controls
The authors compare against calibrated zero-shot answers, not only raw ones, so the gain is not just calibration. They add a shuffled-target control, which comes out worse than calibrated zero-shot (-2.34 vs -2.00 AV), and a majority-label arm. They use held-out actors and three seeds. The test is also discriminating: training on A and V only improves AV by about 0.41 bits, and training on AV only improves A and V. A fusion-bottleneck account would not predict either result.
**Evidence Anchor**: `table: Table 3 — rows "shuffled targets (control)", "majority labels", "vote distributions (3 seeds)", "Trained on AV only"`

### S5: The text matches the tables
I recomputed the derived numbers in the text and they hold within rounding:
- AV gain over calibration: -2.00 to -1.59 = 0.41, reported as "0.40-0.42".
- AV-only adapter, voice-only and face-only gains: 0.31 and 0.15, reported as 0.32 and 0.14.
- Share of the direct-training gain: 0.31/0.38 is about 84% and 0.15/0.21 about 70%.
- Accuracy ranges: 19-46% for models and 56-79% for the human reference.
- "Below base rates on RAVDESS in all conditions" holds.
- Face share: 61-69% in Fig. 2c.
- Total gaps: 0.56-1.70 in Figs. 2a-b.
- Zero-shot split on the test actors: 0.47 + 0.06 = 2.00 - 1.47.
**Evidence Anchor**: `table: Table 3 vs §5.4 lines 324-345 and Table 1 vs §5.1 lines 192-205`

---

## Weaknesses *

### W1: The face localisation ("missing before the read-out, in how the frames are encoded") is not supported, and the paper's own fine-tuning result contradicts it
**Problem**: Sec. 5.4 concludes that voice information is "encoded but lost" at the read-out while face information is "missing before the read-out". There are three problems with this.
- **The probe ranges overlap.** The voice probe gain is 0.20-0.39 bits, and only seven of eight pairs are reported, with the eighth not given. The face probe gain is -0.15 to 0.23 bits. A face gain of 0.23 bits lies inside the voice range, so the two cues are not cleanly separated. No intervals are given for any probe gain.
- **The encoder-side probe is weak.** The evidence for "encoded" failure is a linear probe on mean-pooled vision-encoder features from 1-2 fps frames. Mean pooling discards the temporal and spatial structure that facial expression relies on. A null result from that probe shows only that this summary is not linearly informative, not that the encoder lacks the information.
- **Fine-tuning contradicts the encoder claim.** The LoRA adapters train only language-model layers with frozen encoders, yet they raise calibrated face-only log-likelihood from -2.02 to -1.81, 0.21 bits. That is about as large as the voice probe gain. If the frame encodings lacked the face information, a frozen-encoder adapter could not recover it. So the information is in the encoder outputs, at least as far as LM layers can use it non-linearly. Alternatively, the gain is learned label convention, which the Limitations already concede.
**Evidence Anchor**: `text: §5.4 "the face information is missing before the read-out, in how the frames are encoded or represented"`
**Why it matters**: This localisation appears in the Introduction (lines 41-43 and 52-55), the Discussion (lines 348-349) and the Conclusion (lines 384-385) as a finding, and it points to a remedy (better visual encoders). The evidence supports a weaker statement: the face is not linearly decodable at the answer position or from mean-pooled encoder features.
**Suggestion**: Any one of the following fits in the page budget.
- (a) Probe the per-frame or per-patch vision tokens with attention pooling, or with a small MLP, instead of mean pooling. Report bootstrap intervals for every probe-minus-answer difference, including the eighth voice pair.
- (b) Report the face-only gain of a frozen-encoder adapter next to the probe result and reconcile them.
- (c) Otherwise, reword to "the face information is not linearly available at the answer position or in mean-pooled encoder features", and drop "in how the frames are encoded" from the Introduction, Discussion and Conclusion.
**Severity**: Major
**Confidence**: 4 — core expertise: evaluation of probes and read-out comparisons

### W2: The "human reference" is a heavily smoothed, downward-biased estimate, and H beats it, so claims made relative to it are not interpretable
**Problem**: The human reference predicts each rater from 4-11 other raters with add-0.5 smoothing over 6 or 8 categories. That is 3-4 pseudo-counts against 4-11 real votes, a strong shrinkage toward uniform that the authors did not tune. Two results show how far this sits below an achievable reference.
- The human pooling rule H, which predicts AV votes from a different rater pool's A and V votes, scores -1.42 on CREMA-D and -1.05 on RAVDESS.
- The "human reference" for the same AV votes scores -1.44 and -1.21 (Table 1).
Cross-condition prediction beats within-condition inter-rater prediction by 0.16 bits on RAVDESS, which is implausible for a meaningful reference. Sec. 5.4 then reads the fine-tuned adapters as beating "the human reference (-1.44 vs. -1.47)". In Table 3 the same value, -1.47, is labelled "Human reference" but is also given as H on the test actors (line 330). It is unclear which quantity it is.
**Evidence Anchor**: `table: Table 1 AV human reference -1.44/-1.21 vs Table 2 H (log-linear) -1.42/-1.05; Table 3 "Human reference -1.47" vs §5.4 "H = -1.47"`
**Why it matters**: The reference frames the main "far below people" statement and the fine-tuning conclusion ("combining the conditions also removes the small fusion remainder", "beat ... the human reference"). An estimator whose value depends on an arbitrary smoothing constant cannot serve as a level of human performance. The authors already say it is "not an upper bound". The problem is that it is not a meaningful lower bound either.
**Suggestion**: Replace add-0.5 with a Dirichlet-multinomial leave-one-out predictive, with the concentration fitted by cross-validation over actors, or report a split-half noise-ceiling estimate. State explicitly which quantity Table 3's "-1.47" is. If it is H, call it H. Drop "beat the human reference" unless it holds against the tuned reference with an interval. This costs one sentence and one recomputed row.
**Severity**: Major
**Confidence**: 5 — core expertise: soft-label evaluation and noise ceilings

### W3: The pooling rule is fitted on noisy vote proportions but applied to model probabilities, and this asymmetry moves the headline share by about 20 points
**Problem**: The human rule (Eq. 2) is regressed on add-0.5-smoothed vote proportions from about 10 votes per clip and condition. Its regressors carry multinomial sampling noise, so the fitted wA and wV are attenuated (errors-in-variables) and b absorbs the smoothing. The rule is then applied to calibrated model probabilities, which have no such noise (R), and to the human proportions on which it was fitted (H). The inputs to H and R therefore differ in noise as well as in who produced them. The paper's own check shows the effect is large: with "vote-like inputs to the rule" the single-cue share becomes 103-118% (CREMA-D) and 98-112% (RAVDESS), against 83-96% and 87-100% in the main analysis. The authors list this only as a robustness row. Together with the rule-first order (68-94%) and the option-order check for Baichuan-Omni-1.5 (60-85%, Sec. 5.2), the share spans about 60-118% depending on analysis choices. The abstract and Contribution 1 report 69-100%.
**Evidence Anchor**: `table: Table 2 — "vote-like inputs to the rule 103–118% / 98–112%" vs "log-linear rule (main) 83–96% / 87–100%"`
**Why it matters**: The qualitative conclusion survives, since the single-cue part is always the larger. But the percentages are presented as measurements, and what they actually measure depends on a modelling choice the paper does not justify. A reader cannot tell whether "83%" or "110%" is closer to the truth.
**Suggestion**: Either fit the human rule with a measurement-error model, treating A and V votes as multinomial draws from latent pA and pV (a hierarchical Dirichlet-multinomial or a simple EM, cheap at this scale), or give an argument for which input format matches the latent quantity. Then:
- report the full range over all analyses (about 60-118%) in the abstract, or state the abstract's range with its conditions;
- add per-model intervals for the share to Table 2;
- report per-model cue-first and rule-first shares. The table ranges imply that on CREMA-D one model moves by about 30 points between orders, because a model at 68% rule-first must be at about 98% cue-first to average at least 83%.
**Severity**: Major
**Confidence**: 4 — core expertise: measurement error in regression and calibration

### W4: Inference: few clusters, raters ignored as a cluster, ranges without intervals, and no multiplicity control
**Problem**: The intervals are percentile cluster bootstraps over actors: 24 actors on RAVDESS, 19 test actors in the fine-tuning test. Percentile intervals under-cover at these cluster counts. Votes are also clustered by rater, since crowd raters rate many clips, and resampling only actors ignores that crossed dependence. The paper does not say whether calibration, the five-fold pooling rule and the combiners are refitted inside each bootstrap replicate. If they are not, the intervals omit fitting uncertainty. Most of the robustness evidence (Table 2, the face share, the option-order check, the probe gains and the 600-clip subsets) is reported as point ranges over models, with no intervals and no correction across the many comparisons. The fine-tuning claim "with intervals excluding zero" rests on three seeds and one AV-only seed.
**Evidence Anchor**: `text: §4.1 "Intervals are 95% cluster bootstraps over actors."`
**Why it matters**: The "within 0.06", "within 0.02 bits" and "at most 0.14 bits" statements, and the claim that the face share is stable at 66% vs 67%, are only interpretable with uncertainty. With 24 clusters, small differences may not be distinguishable from zero.
**Suggestion**: State that all fitted stages are refitted per replicate. Use a two-way (actor x rater) bootstrap, or at least report sensitivity to rater clustering, since CREMA-D provides rater IDs. Use BCa or studentised intervals for RAVDESS. Give intervals on the Table 2 shares and the probe gains, and note how many comparisons were made. A sentence and an extra column suffice.
**Severity**: Minor
**Confidence**: 4 — core expertise: resampling inference

### W5: The conflict test cannot identify the fusion rule, and Fig. 4 does not fully match the text
**Problem**:
- **The test cannot single out a rule.** The authors concede this ("the test cannot single out one rule"). "Several rules" name the model's top emotion in 64-97% of pairs, and those rules are not specified. The dubbed clips are also out of distribution: lips are not re-synchronised, so the face channel itself is altered.
- **Fig. 4b omits two models.** It shows only Qwen2.5-Omni and Baichuan-Omni-1.5, while the text discusses all four, including the MiniCPM-o 4.5 exception (0.31 vs 0.19).
- **Baichuan's status is inconsistent.** Sec. 5.3 says Baichuan-Omni-1.5's "Neutral" answers make the unaltered-clip test uninformative, yet Baichuan appears in Fig. 4a and 4b.
- **"Reproduces" overstates the fit.** Fig. 4a says the rule "reproduces" the models' low certainty gain. The rule gives 0.05/0.03/0.15 against the models' 0.09/0.06/0.22, which is roughly half.
- **The certainty-gain comparison is unequal.** People's 0.36 is computed from about 10 noisy votes per condition, while the models' values come from exact probabilities.
**Evidence Anchor**: `figure: Fig. 4a bars 0.09/0.05, 0.06/0.03, 0.22/0.15 and Fig. 4b showing only two models`
**Why it matters**: The conflict test supports "face-only answers rarely name the face's emotion", which is a single-cue statement. It does not support claims about the models' fusion weights. The figure and text should not imply more.
**Suggestion**: Name the "several rules". Show all four models in Fig. 4b or say why two are omitted. Either drop Baichuan from Fig. 4a or remove the "uninformative" remark. Replace "reproduces" with "predicts a similarly low gain". Compute people's certainty gain with the same smoothing as the models', or note the asymmetry. Better still, report each model's own fitted rule H′ (wA, wV) next to the human weights. That is a direct estimate of fusion, and the paper already computes H′ for the rule-first order.
**Severity**: Minor
**Confidence**: 4 — core expertise: identification and test design

### W6: The fine-tuning control does not separate clip-level judgement from emotion-level label conventions
**Problem**: The shuffled-target control destroys all clip information, so it shows only that per-clip information is needed. It does not show that the gain comes from better cue judgement rather than from learning CREMA-D's portrayed-emotion-to-vote mapping. One example of such a mapping is how often raters call an angry portrayal "disgust". Raters and sentences are shared between training and test, which the Limitations acknowledge. Recalibrating with a per-emotion bias does not remove this, because the mapping is conditional on the portrayed emotion.
**Evidence Anchor**: `text: §6 "part of its gain may be learning the raters' label conventions rather than better cue judgement"`
**Why it matters**: The claim that training "repairs single-cue judgement" needs the gain to depend on the clip, not on the category.
**Suggestion**: Add one control arm in which each clip's target is replaced by the mean vote distribution of training clips with the same portrayed emotion. This keeps the conventions and removes the clip-specific signal. Report how much of the 0.41-bit AV gain survives. It is one extra row in Table 3.
**Severity**: Minor
**Confidence**: 4 — core expertise: experimental controls for soft-label training

### W7: Reproducibility details that are cheap to add are missing
**Problem**: The paper does not report:
- the fitted weights wA, wV and b, for people or for H′;
- the calibration parameterisation, and whether the floor is applied before or after renormalisation;
- whether S is averaged per clip and then over clips, or pooled over votes, which weights clips with 6 or 12 votes differently;
- the training, regularisation and cross-fitting of the 16-unit combiner and of the headroom network;
- probe regularisation and model selection;
- the form of the "full matrix" re-mapping;
- LoRA rank, learning rate and epochs;
- the prompt text;
- how the 600-clip subsets were drawn;
- how a "share" is aggregated (ratio of means or mean of ratios).
The calibrated per-condition scores behind "after calibration every model reaches or beats the base rates" are not shown either.
**Evidence Anchor**: `absence: §3-§5 — expected fitted pooling weights, calibrated per-condition scores, probe/combiner/LoRA hyperparameters, share aggregation; checked §3, §4.1-4.2, §5.1-5.4, Tables 1-3, figure captions`
**Why it matters**: The headline share depends on the rule weights (Sec. 5.2: with one shared weight the face share falls from 61-69% to 54-63%). Without them, and without the calibrated scores, the analysis cannot be reproduced from the paper, and the release is promised only "on acceptance".
**Suggestion**: Add calibrated rows to Table 1, or a column per condition. Add one line with wA, wV for people and for each model's H′. Add a compact implementation paragraph or footnote. The paper's "Strong emotions" paragraph is the easiest place to free the space.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W8: The score definition and the floor are under-specified
**Problem**: Flooring at 10^-3 without renormalising makes the score improper. With renormalising, it is a mixture with uniform. The paper does not say which. The raw scores in Table 1 are dominated by the floor. MiniCPM-o 2.6's -6.27 bits on CREMA-D V implies that many votes hit the floor: log2(10^-3) is about -9.97. The 10^-2 check covers only the comparisons with the base rate, not the split or the face share.
**Evidence Anchor**: `equation: Eq. (1) — "with probabilities floored at 10−3" (floor/renormalisation unspecified)`
**Why it matters**: Raw scores and the Sec. 5.2 claim of "1.3-2.1 bits" for "clear clips" are raw-answer, floor-dominated numbers. Readers may read them as judgement quality.
**Suggestion**: State that the floor is a mixture with uniform (epsilon = 10^-3 x K) and renormalised. Confirm that the calibrated split and face share are unchanged at 10^-2, which takes one sentence. Clarify the "clear clips" paragraph: which halves are compared, and against what?
**Severity**: Minor
**Confidence**: 5 — core expertise: proper scoring rules

### W9: The face share is driven partly by the rule's weight on the face, and its order dependence is not stated
**Problem**: The face share is computed by "replacing people's judgement of one cue at a time". This is again order-dependent, and the paper does not say whether it uses a Shapley average. It also inherits the human rule's larger face weight: with a shared weight it falls to 54-63%. The direct evidence that the face is *judged* worse, the per-condition calibrated gap to people in the V vs A condition, is not shown. Only Table 3's zero-shot calibrated Qwen row lets one infer it: V gap about 0.48 vs A gap about 0.26, using Table 1's whole-set references.
**Evidence Anchor**: `text: §5.2 "with one shared weight for both cues the face share falls to 54–63%, still the larger part"`
**Why it matters**: Without the per-condition gaps, "mostly the face" could reflect that people's AV votes depend more on the face rather than that the face is misread more.
**Suggestion**: State that the face share is a two-player Shapley value. Report per-condition calibrated gaps (V vs A) for every model, with intervals.
**Severity**: Minor
**Confidence**: 4 — core expertise

---

## Detailed Comments *

### Title & Abstract
- The abstract's "69-100% ... after calibration and under three pooling rules" is accurate for the pooling-rule rows of Table 2 only. Elsewhere the paper reports 60% (option order, Baichuan-Omni-1.5), 68% (rule-first) and 118% (vote-like inputs). Qualify the range or report the full span (W3).

### Introduction
- The question is well posed, and Fig. 1 is clear. The read-out localisation sentence (lines 41-43, 52-55) states more than Sec. 5.4 supports (W1).

### Literature Review / Theoretical Framework
- The motivation for the log-linear pool (Gaussian likelihoods, generalising Massaro) is fine. The text correctly notes that the weights are not reliability weights at the population level.

### Methodology / Research Design
- Eq. 1 and the references: see W2 and W8.
- Eq. 2: the errors-in-variables issue (W3). The weights are not reported (W7).
- Eq. 3 with the Shapley average and calibration before splitting is sound in design. Report per-order values per model (W3).
- Cross-fitting over actors is appropriate. State whether bootstrap replicates refit every stage (W4).

### Results / Findings
- Sec. 5.1: the calibrated per-condition scores are claimed but not shown (W7).
- Sec. 5.2: the numbers agree with Fig. 2 and Table 2. Write "88-100% for the two models that do not collapse" so that it names the models.
- Sec. 5.3: see W5.
- Sec. 5.4: the probe test needs intervals, the eighth voice pair, a stronger encoder probe and reconciliation with the frozen-encoder fine-tuning gain (W1). The fine-tuning arithmetic checks out. For the AV-only adapter, -1.44 - (-1.47) = 0.03 total, and 0.03 - 0.11 = -0.14 combination gap, slightly outside the reported "-0.11 to -0.13". Please confirm this is rounding.

### Discussion
- "Combining the conditions also removes the small fusion remainder" rests on a negative combination gap measured against an H estimated from 19 test actors, and on the over-smoothed reference (W2). Soften it, or add an interval.
- The Limitations are candid about population-level pooling, rater conventions and RAVDESS rater overlap. Add measurement error in the rule's inputs (W3).

### Conclusion
- "The face is missing before it [the read-out]" should be reworded unless W1 is resolved.

### References
- Not my focus. Several 2026 arXiv items are cited as primary evidence for related claims ([18] for the prosody "represented but ignored" parallel). That is fine for context only.

---

## Questions for Authors *

1. Are calibration, the five-fold pooling rule, the combiners and the headroom network refitted inside each bootstrap replicate, and is the headroom network cross-fitted over actors?
2. What are wA and wV for people and for each model's own fitted rule H′? Does the models' face weight differ from people's?
3. Is Table 3's "Human reference -1.47" the leave-one-out reference or H on the test actors? How does the conclusion "beats the human reference" change under a Dirichlet-multinomial reference with fitted concentration?
4. How large is the face-only gain of a frozen-encoder LoRA adapter, relative to the probe gain on attention-pooled vision tokens? Is that consistent with "missing ... in how the frames are encoded"?

---

## Minor Issues

### Language / Grammar
- Line 207-208: "(88–100% for the two models that do not collapse to 'Neutral')" — name the two models.
- Lines 246-249: "clips where half of the raters nearly agree ... stay 1.3–2.1 bits per vote below the other half" is hard to parse. Say which quantity is compared with which.

### Citation Format
- No issues within my focus.

### Figures and Tables
- Fig. 2c: the caption promises 95% intervals, but none are visible on the face-share markers.
- Fig. 4c / Sec. 5.3: "Noise in the voice makes the models rely more on the face" has no figure or number. Add one number.
- Table 2: add per-model values or intervals in place of cross-model ranges, at least for the main row.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition vote distributions plus a counterfactual pooling split is a new and reusable diagnostic |
| Methodological Rigor (25%) | 66 | Adequate | Split well designed and stress-tested; reference, errors-in-variables and probe localisation weak (W1-W3) |
| Evidence Sufficiency (25%) | 68 | Adequate | Core claim well supported; face localisation and "beats human reference" not supported |
| Argument Coherence (15%) | 72 | Strong | Consistent story; one internal tension (frozen-encoder face gain vs encoder-level failure) |
| Writing Quality (15%) | 74 | Strong | Dense but precise; several details missing for reproduction |
| **Weighted Average** | 71 | **Major** | Core survives; secondary claims need re-analysis or rewording |
