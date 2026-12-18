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
Whether the bits-per-vote score, the human reference and the log-linear pooling rule identify a "single-cue gap" and a "combination gap" that mean what the paper says they mean; whether the read-out, conflict and fine-tuning tests and their controls support the mechanistic claims in the abstract and conclusion; and whether inference and reporting allow the numbers to be checked and reproduced from the paper alone.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

### Confidence Score *
4 — scoring rules, calibration, decomposition and inference are my core expertise; the model-internals part (probes, LoRA) is adjacent.

### Summary Assessment *
The paper scores four open 7–8B omni-modal models against separate human vote distributions for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS clips. It uses a log score in bits per vote, and splits the audio-visual gap H − M into a single-cue part (H − R) and a combination part (R − M) through a population-level log-linear pooling rule fitted to people. Its main result is that the single-cue part dominates (69–100%). Supporting analyses cover a probe-versus-re-mapping read-out test, a dubbed-conflict test and a LoRA fine-tuning test on Qwen2.5-Omni. The design is unusually careful for a 6-page paper. The score is proper and the right unit. Calibration comes before pooling. The split is averaged over both orders. Eight alternative analyses are reported in Table 2, and almost every number I checked against Tables 1–3 and Figs. 2–3 agrees. The headline claim, that most of the gap arises before combination, survives every variant the authors report, and I believe it.

The problems lie in what is built on top of it. The read-out test cannot carry the claim that face information "is not available in the frozen model's states". The "best combiner" bound looks inconsistent with the flexible-rule row of Table 2. The pooling rule's weights are fitted on noisy 6–12-vote inputs and then applied to noise-free model distributions. The information-recovered numbers show that the voice, not the face, is read relatively worse. And the fine-tuning test does not show that vote distributions specifically matter. These points need re-analysis and rewording in the abstract and conclusion rather than new experiments, but they change the mechanistic story, so I recommend Major Revision.

---

## Strengths *

### S1: A proper score in a single, interpretable unit, with two honest reference points
Eq. (1) is the log score of the observed votes, a strictly proper scoring rule against the vote distribution. Every result is in the same unit (bits per vote), so the gap decomposition is additive and comparable across models, conditions and datasets. The paper frames the score with base rates and a leave-one-rater-out human reference, and it states explicitly that the reference is "a noisy estimate, not an upper bound". This is borne out in Table 3, where the fine-tuned model (−1.44) beats the reference (−1.47). Table 1 adds accuracy against a random rater as a readable companion. I verified the information figures in Sec. 5.2 against Table 1 (face 0.99 vs voice 0.49 bits on CREMA-D; 1.54 vs 1.22 on RAVDESS); all four match.
**Evidence Anchor**: `text: §4.1 "the human reference is a noisy estimate, not an upper bound"`

### S2: Calibration before splitting, with the obvious objections pre-empted
The authors recognise that pooling two over-confident distributions compounds their errors and would inflate the single-cue gap, so they calibrate each condition out-of-fold before splitting. They then check the asymmetry this could create: R is recalibrated after pooling (83–95% / 86–99%), calibration is restricted to temperature only, and the decomposition is run with both orders and their Shapley average. This is the right set of controls for a decomposition of this kind.
**Evidence Anchor**: `table: Table 2 — rows "cue-first order only", "rule-first order only", "temperature-only calibration", "R recalibrated after pooling"`

### S3: The single-cue-dominance claim is robust to the pooling family
The split is repeated with per-emotion weights and a 16-unit network fitted to people, and both describe people's AV votes better than the log-linear rule (H = −1.39 and −1.35 vs −1.42 on CREMA-D). The single-cue share stays the larger part in every row (minimum 68–69%). The paper also reports where the more flexible rule moves mass into the combination gap (RAVDESS, up to 0.55 bits) instead of hiding it.
**Evidence Anchor**: `table: Table 2 — network, 16 units: 74–84% (CREMA-D), 69–77% (RAVDESS)`

### S4: The fine-tuning test has a shuffled-label control, a majority-label comparison, seeds, and a re-split on held-out actors
Training on A and V only improves AV by 0.40–0.42 bits over calibrated zero-shot, with three seeds differing by at most 0.02 bits. The shuffled-target control (−2.34 AV) rules out generic adaptation. Re-splitting on the 19 test actors shows the single-cue gap falling from 0.47 to 0.09 bits while the combination gap stays at 0.04–0.06. I checked this arithmetic against Table 3: −2.00 − (−1.47) = 0.53 ≈ 0.47 + 0.06, and −1.59 − (−1.47) = 0.12 ≈ 0.09 + 0.04.
**Evidence Anchor**: `table: Table 3 — rows "shuffled targets (control)", "vote distributions (3 seeds)"`

### S5: The conflict-test conclusion is drawn with appropriate restraint
The authors say plainly that the 61–69% face-win figure for people is "the rule's prediction, not a measurement". They show that the models' low face-win rate does not depend on the rule (18–42% even when the model always follows its own face-only answer). They also concede that "the test cannot single out one rule". This is a correct reading of a low-power test.
**Evidence Anchor**: `text: §5.3 "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement"`

---

## Weaknesses *

### W1: The read-out test cannot establish that face information "is not available in the frozen model's states", and the face/voice dichotomy is not clean in the paper's own numbers
**Problem**: The method compares a linear probe on hidden states with a full-matrix re-mapping of the model's answer on held-out actors. There are three problems with drawing the dichotomy from it.
(a) A softmax probe on the final state contains the re-mapping of the letter logits as a special case. A probe that loses to the re-mapping out of sample ("negative on RAVDESS") is therefore estimation-limited: thousands of state dimensions times K classes, fitted on roughly 1,000 RAVDESS training clips, with no regularisation reported. A null from such a probe is not evidence that the information is absent.
(b) The face result is not actually null. The text says no layer holds more than the re-mapped answer, but in the same sentence reports a probe advantage of up to 0.24 bits. That is the same size as the voice advantages taken as proof of a read-out loss (0.20–0.39), and larger than the eighth voice pair (0.08).
(c) "Mean-pooled vision-encoder features" average away the spatial and temporal structure that facial expression lives in, so their weakness says little about the encoder.
That fine-tuning the language layers improves face answers by 0.21 bits is consistent with non-linear or position-distributed face information that a linear probe at the answer position cannot reach. It does not show the information is absent.
**Evidence Anchor**: `text: §5.4 "no layer of the frozen models holds linearly more than the re-mapped answer (at most 0.24 bits, for the model that calls nearly every face"`
**Why it matters**: The voice/face dichotomy appears in the Introduction, the Discussion and the Conclusion as a finding ("face information is not available in the frozen model's states"). It is the paper's only claim about where on the path each cue fails. As stated, it is not supported by the analysis.
**Suggestion**:
- Report the eight voice and eight face probe-minus-re-map differences with actor-cluster bootstrap intervals in a compact 2×8 table (it fits in the space of the Fig. 3c panel).
- State the probe's regulariser and how it was chosen on the training actors.
- Add one non-linear probe (a small MLP) and an attention-pooled or per-frame encoder probe for the face.
- Rephrase the conclusion as "linearly decodable at the answer position for the voice, not detectably so for the face".
- Treat MiniCPM-o 2.6's 0.24-bit face advantage explicitly, not as an exception folded into a parenthesis.
**Severity**: Major
**Confidence**: 4 — core expertise in estimation and held-out model comparison; probing practice is adjacent

### W2: The "best combiner gains at most 0.14 bits" bound appears inconsistent with the network row of Table 2 and is not a bound
**Problem**: On RAVDESS, Table 2's network rule improves H only slightly (−1.00 vs −1.05), yet the text says the single-cue gap "shrinks by about 0.3 bits". Since the single-cue gap is H − R, the network rule fitted to people and applied to the model's cues must raise R by roughly 0.3–0.35 bits over the log-linear rule on the same cues. Yet Sec. 5.2 reports that a 16-unit network fitted directly to people's AV votes on the model's own (re-mapped) cues gains at most 0.14 bits over the human rule on those cues. A network fitted on the model's cues should do at least as well as one fitted on people's cues and transferred, so the two numbers conflict. The only visible differences are the re-mapping step and possibly the Shapley averaging. Separately, one 16-unit network's held-out gain is an estimate from one function class, not an upper bound; "bounds late combination" overstates it.
**Evidence Anchor**: `text: §5.2 "gains at most 0.14 bits over the human rule on those cues, against total gaps of 0.56–1.70 bits. This bounds late combination"`
**Why it matters**: The 0.14-bit figure is in Contribution (2) and the Introduction as the main evidence that the fusion-specific part is small. If transferring a flexible human rule to model cues already recovers about 0.3 bits, the combination headroom on RAVDESS is larger than claimed. It is also of the same order as the up-to-0.55-bit combination gap that Table 2 itself reports.
**Suggestion**:
- Reconcile the two analyses in one sentence, stating the baseline each gain is measured against: log-linear human rule on calibrated cues, or on re-mapped cues.
- Report the best-combiner gain per dataset and model with intervals.
- Compare the gain to the combination gap, not the total gap.
- Replace "bounds" and "at most" with "an estimated gain of".
**Severity**: Major
**Confidence**: 4 — the inconsistency is arithmetic on the reported numbers; its resolution may lie in undocumented details

### W3: The human pooling rule is fitted on noisy, smoothed 6–12-vote inputs and then applied to noise-free model distributions (errors-in-variables)
**Problem**: The rule is fitted with add-0.5-smoothed empirical A and V vote distributions from about 10 raters as inputs, so its weights (wV = 0.94, wA = 0.63) absorb attenuation from input sampling noise and shrinkage from the smoothing. Their size and their ratio therefore partly reflect how noisy each condition's votes are, not only "how strongly the population's AV votes follow each cue". Applying these weights to smooth calibrated model distributions in R compares unlike inputs. The authors' own check shows that this matters: when the model's answers are sampled to each clip's vote count ("vote-like inputs"), the single-cue share rises to 103–118% and 98–112%. The combination gap thus changes sign depending on the input noise model. The face share also depends on the fitted weights: it drops from 61–69% to 54–63% with one shared weight.
**Evidence Anchor**: `table: Table 2 — "vote-like inputs to the rule" 103–118% (CREMA-D), 98–112% (RAVDESS)`
**Why it matters**: The direction of the main conclusion survives, but neither the size or sign of the combination gap nor the face/voice weight comparison is identified separately from the input noise. The Sec. 4.2 interpretation of the weights is stronger than the data support.
**Suggestion**:
- Make the vote-like analysis (equal noise on both sides) a co-primary analysis.
- Report the combination gap in bits under both input models rather than as a share.
- Fit the rule with a measurement-error correction (for example, a split-half reliability correction, or a Dirichlet-multinomial latent rule), or report wA and wV refitted with inputs subsampled to fewer votes so the attenuation trend is visible.
- Soften the Sec. 4.2 sentence on what the weights measure.
**Severity**: Major
**Confidence**: 5 — core expertise: measurement error in regression on estimated probabilities

### W4: The information-recovered comparison shows the voice, not the face, is read relatively worse, which contradicts "above all the face"
**Problem**: The face share of the single-cue gap (61–69%) is, by the authors' own account, driven by people having more face information. Relative to what each cue offers, the models recover 26–56% of face information but only 0–41% of voice information. Fine-tuning also improves the voice more than the face (0.38 vs 0.21 bits, Table 3). In absolute bits the face contributes more to the gap, but in efficiency terms the voice is the worse-read cue. The Conclusion ("misread the individual cues, above all the face") and Contribution (1) ("concentrated in the face") invite the reading that the models are worse at faces. In addition, the denominator (the human reference minus base rates) comes from a leave-one-out estimate with add-0.5 smoothing over 6–8 categories from 5–11 votes. That shrinkage penalises concentrated (face, AV) distributions more than diffuse (voice) ones, so the denominator, and hence the ratios, depend on the smoothing constant. The computation of "information recovered" is also not defined, and no per-model values or intervals are given.
**Evidence Anchor**: `text: §5.2 "the models recover 26–56% of people's face information and 0–41% of their voice information"`
**Why it matters**: This decides whether the remedy is better face reading or better use of both cues in proportion to their information, which is the very question the paper says "decides the remedy".
**Suggestion**:
- Define information recovered as an equation.
- Report it per model and dataset with paired bootstrap intervals for face minus voice.
- Show sensitivity of the human reference to the smoothing constant (0.1 / 0.5 / 1), or use a Dirichlet-multinomial estimate of the per-clip distribution.
- Reword the abstract, Contribution (1) and the Conclusion to say "most of the gap in bits comes from the face, because people extract more from it; relative to what each cue offers, the voice is recovered less well".
**Severity**: Major
**Confidence**: 5 — core expertise: log-score information measures and their estimators

### W5: The fine-tuning test does not isolate learning from human vote distributions, and the post-training combination gap is not diagnostic
**Problem**: First, majority labels already deliver most of the gain: AV −1.68 vs −1.59 for votes, and A −1.70 vs −1.66. So the evidence is that task supervision on CREMA-D repairs single-cue judgement. Vote distributions add 0.04–0.09 bits, with no interval for that difference. Second, the attribution to "cue judgement" rather than CREMA-D rater conventions rests only on the shuffled control. Calibration removes marginal conventions, but not condition-specific conventions shared by train and test raters, which the Limitations themselves acknowledge. Third, once the model is trained on AV votes, M is fitted to the target directly. A negative combination gap (−0.11 to −0.13) then reflects AV-specific supervision, not human-like fusion, so the Discussion's "combining the conditions also removes the small fusion remainder" misreads the quantity. A minor arithmetic point: from Table 3, the AV-only adapter's gains are 0.31 and 0.15 bits (82% and 71%), not 0.32 and 0.14 (84% and 70%). The text presumably uses unrounded values. The AV-only combination gap implied by Table 3 is −1.47 + 1.44 − 0.11 = −0.14, just outside the stated −0.11 to −0.13. The AV-only arm has one seed.
**Evidence Anchor**: `table: Table 3 — "majority labels" −1.70 / −1.85 / −1.68 vs "vote distributions (3 seeds)" −1.66 / −1.81 / −1.59`
**Why it matters**: The abstract says "training on human votes repairs mainly this single-cue judgement". The data support "supervised fine-tuning on CREMA-D", not the specific role of vote distributions.
**Suggestion**:
- Report the vote-minus-majority difference with an actor-bootstrap interval.
- Rephrase the abstract and Contribution (3) as "supervised fine-tuning (vote distributions slightly better than majority labels)".
- Drop or requalify "removes the small fusion remainder".
- If space permits, add one cross-dataset transfer cell (train on CREMA-D, test on RAVDESS, zero-shot calibrated) as a test of convention learning.
- Give the AV-only arm three seeds, or state that it has one in the abstract-level claims.
- State on which actors the post-hoc calibration of the fine-tuned models was fitted (validation actors?).
**Severity**: Major
**Confidence**: 4 — core expertise in controls and inference; LoRA training details adjacent

### W6: Inference is under-specified and largely absent for the claims made with ranges
**Problem**: Intervals are "95% cluster bootstraps over actors". However:
- It is not stated whether calibration, the five-fold cross-fitted pooling rule, the Shapley average and the probes are refitted inside each bootstrap resample. If they are not, the intervals are too narrow.
- RAVDESS has only 24 clusters, where percentile cluster-bootstrap intervals are known to under-cover.
- Most claims are stated as ranges over four models of point estimates with no intervals: every Table 2 share, the 61–69% face share, the 26–56% / 0–41% recovery, the 0.14-bit gain, the JS divergence "within 0.02 bits", and the face-win "within 0.06".
- Fig. 2c's caption promises error bars, but none are visible on the face-share markers, so the claim that the face share exceeds 50% for "every model and dataset" cannot be checked.
- Shares become unstable when the total gap is small; they exceed 100% in several rows and are undefined in Table 3, where the total gap is −0.03.
- With 4 models × 2 datasets × about 10 analyses, statements of the form "for every model" are multiple simultaneous claims, with no acknowledgement of multiplicity.
**Evidence Anchor**: `text: §4.1 "Intervals are 95% cluster bootstraps over actors."`
**Why it matters**: A reader cannot tell which "for every model" claims are statistically supported, especially on RAVDESS.
**Suggestion**:
- State in one sentence that every fitted component is refitted per resample, and use BCa or a wild cluster bootstrap for RAVDESS.
- Report gaps in bits with intervals in Table 2 (for example, the minimum single-cue share's lower bound per row) instead of point-estimate share ranges.
- Make the Fig. 2c error bars visible.
- Add one sentence noting that the "every model" claims are descriptive and not multiplicity-adjusted, or use simultaneous (max-t) intervals across the eight model–dataset cells.
**Severity**: Major
**Confidence**: 5 — core expertise: resampling inference

### W7: Calibrated per-condition scores, the main input to the decomposition, are not reported
**Problem**: Every decomposition and recovery result uses calibrated answers, but Table 1 shows only raw scores. The text asserts that "after calibration every model reaches or beats the base rates in every condition" with no numbers. Without calibrated A, V and AV scores, the reader cannot check the information-recovered percentages, the single-cue gap sizes in Fig. 2, or the claim itself.
**Evidence Anchor**: `absence: §5.1 and Table 1 — expected calibrated per-condition log-likelihoods for each model; checked Table 1, Table 2, Fig. 2, §5.1–5.2`
**Why it matters**: The quantities the main claims rest on cannot be verified from the paper.
**Suggestion**: Replace the accuracy block of Table 1, which is less informative under a proper score and could move to one sentence, with calibrated log-likelihoods for the same 4×6 cells.
**Severity**: Minor
**Confidence**: 5 — direct check of the reported tables

### W8: The conflict and certainty tests use raw answers, against the paper's own argument for calibrating first
**Problem**: Sec. 4.2 argues that pooling over-confident answers compounds errors, so calibration must come first. Sec. 5.3 and Fig. 3, however, apply the human rule to raw answers. The "certainty gain" in Fig. 3a also compares raw model entropies with entropies of ~10-vote empirical human distributions, which are noisy and biased toward higher entropy, so "more certain with both cues" is not like-for-like between models (0.05–0.22) and people (0.36). The conflict-test agreement criterion ("within 0.06") is arbitrary and has no interval. The test also has little power to discriminate between rules, as the authors concede. Finally, the human rule is fitted on congruent clips and extrapolated to incongruent dubbed clips, which lie outside its support.
**Evidence Anchor**: `text: §5.3 "Fig. 3 uses the models' raw answers on CREMA-D."`
**Why it matters**: Sec. 5.3 is offered as independent support that the combination gap is small. As run, its comparisons do not support quantitative conclusions about fusion.
**Suggestion**:
- Rerun Fig. 3a–b on calibrated answers, or justify using raw ones.
- Compute the people's certainty gain on vote-like (equally subsampled) inputs.
- Add bootstrap intervals to Fig. 3a–b.
- Report the voice-noise result that is currently asserted without a number ("Noise in the voice makes the models rely more on the face").
**Severity**: Minor
**Confidence**: 4 — core expertise in calibration; the stimulus manipulation is adjacent

### W9: Reproducibility from the paper alone is incomplete for the fitted components
**Problem**: Code is promised on acceptance, but several procedures that determine the numbers are not specified:
- the calibration objective and the data it is fitted on, especially for the fine-tuned models;
- whether the 10⁻³ floor is followed by renormalisation, and whether clip scores are averaged per clip or per vote;
- how base rates are estimated (in-fold or out-of-fold);
- how the face share of the single-cue gap is computed (one replacement order, or a Shapley average over the two cues);
- the re-mapping and probe fitting (regulariser, layer selection);
- the network combiners' training;
- the LoRA rank, learning rate and epochs;
- the exact prompt wording.
**Evidence Anchor**: `absence: §3–§5.4 — expected calibration objective, floor renormalisation, face-share order, probe regularisation and LoRA hyperparameters; checked §3, §4.1–4.2, §5.2, §5.4, table captions`
**Why it matters**: Several of the issues above (W1, W2, W4) cannot be resolved by a reader without these details.
**Suggestion**: Add a compact "Implementation details" paragraph of about eight lines. The space can come from shortening Related Work. Put the prompt in a footnote.
**Severity**: Minor
**Confidence**: 5 — direct check of the text

---

## Detailed Comments *

### Title & Abstract
- "69–100% under three pooling rules" is accurate for the three rules, but the full range over all reported variants is 68–118%. Report the minimum across all variants (68%, rule-first order), or say "at least two thirds".
- The abstract's two mechanistic statements need requalification per W4 and W5: "mostly through the face" (in bits, because people extract more from the face) and "training on human votes repairs..." (supervised fine-tuning; vote distributions are only marginally better than majority labels).

### Introduction
- The question of single-cue versus combination is well posed, and Fig. 1 is clear.
- The read-out dichotomy in lines 49–53 is stated as a finding; see W1.

### Methodology / Research Design
- Eq. (1) is proper; the floor of 10⁻³ makes it technically improper for floored forecasts but is harmless for the calibrated analyses. State whether renormalisation follows.
- Eq. (2): the population-level interpretation is correctly stated. The errors-in-variables issue is W3.
- Eq. (3) with a Shapley average is correct for two "players". The order disagreement (85–98% vs 68–94% on CREMA-D) implies a non-trivial interaction term, which deserves one sentence and its size in bits.

### Results / Findings
- Numbers checked and consistent:
  - Table 1 against the base-rate and greyness statements in §5.1;
  - accuracy ranges 19–46% and 56–79%;
  - the information figures 0.99/0.49 and 1.54/1.22;
  - the 83–100% and 88–100% shares against Fig. 2 and Table 2;
  - combination gap ≤ 0.22 (Baichuan, RAVDESS);
  - total gaps 0.56–1.70;
  - the 0.40–0.42 gain;
  - the 0.47 → 0.09 single-cue gap;
  - the 0.21-bit face gain;
  - 62/10/19 = 91 actors and 1,557 test clips.
- Minor mismatches: 0.32/0.14 and 84%/70% versus 0.31/0.15 and 82%/71% implied by Table 3; the AV-only combination gap of −0.14 implied by the table versus the stated range of −0.11 to −0.13.
- The 6-fps check reports only that the face share is unchanged. The more relevant statistic is whether the face-only score improves with more frames.

### Discussion
- "Combining the conditions also removes the small fusion remainder" (W5). A negative R − M after AV training means the model's AV answer has learned something the human rule on its cues lacks; it does not mean fusion became human-like.
- The limitations paragraph is candid about sentences and raters shared between training and test, and about RAVDESS raters seeing the same recording in more than one condition. The second also matters for Eq. (2), because inputs and target are then not independent across conditions. Say whether this biases wA and wV upward on RAVDESS.

### Conclusion
- Over-infers on the read-out location (W1) and on "above all the face" (W4). The core sentence, "should target how each cue is judged first and fusion second", is supported.

### References
- Outside my focus. Several references are recent preprints; no comment on their content.

---

## Questions for Authors *

1. How do you reconcile the RAVDESS network row of Table 2 (single-cue gap shrinks by about 0.3 bits while H improves by 0.05) with the "at most 0.14 bits" gain of a network fitted to people's AV votes on the model's own re-mapped cues? Against which baseline is each gain measured?
2. Are calibration, the cross-fitted pooling rule, the Shapley average and the probes refitted inside each cluster-bootstrap resample? With what interval method on RAVDESS's 24 actors?
3. What are the per-pair face probe-minus-re-map differences with intervals, and how is the probe regularised? Does a non-linear or attention-pooled probe recover the 0.21 bits that LoRA fine-tuning recovers for the face?
4. With the rule fitted on inputs subsampled to, say, 5 votes, how do wA, wV and the combination gap change? This would show how much of the rule reflects input noise rather than population cue use.

---

## Minor Issues

### Language / Grammar
- §5.4, lines 312–314: "no layer ... holds linearly more than the re-mapped answer (at most 0.24 bits ...)" is self-contradictory. Say "at most 0.24 bits more".
- §5.1, line 195: "on RAVDESS in all of them" should be "in all three conditions".

### Figures and Tables
- Fig. 2c: the caption promises error bars that are not visible.
- Fig. 3a–b: no intervals. Fig. 3a omits MiniCPM-o 2.6 without saying why in the caption.
- Table 2: add a column with the combination gap in bits, since shares above 100% and near-zero totals are hard to read.

### Layout
- Space for the added details can come from Related Work (about 10 lines could be cut) and the accuracy block of Table 1.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition soft-label decomposition applied to omni-modal models is new and reusable |
| Methodological Rigor (25%) | 64 | Adequate | Proper score, calibration-before-split and robustness grid are good; errors-in-variables in the rule, an underpowered read-out null, unspecified bootstrap |
| Evidence Sufficiency (25%) | 62 | Adequate | Headline supported; mechanistic, fusion-bound and vote-specific claims are not |
| Argument Coherence (15%) | 66 | Adequate | The face-centred framing conflicts with the recovery numbers; the bound conflicts with Table 2 |
| Writing Quality (15%) | 80 | Strong | Dense but precise; numbers are almost all consistent |
| **Weighted Average** | 68.6 | **Major** | Core claim stands; secondary claims need re-analysis and rewording |
