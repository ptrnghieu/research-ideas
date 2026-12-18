# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective, cross-disciplinary)

### Reviewer Identity *
Experimental psychologist working on multisensory cue integration (reliability weighting, causal inference) and audio-visual emotion perception.

### Review Focus *
Whether comparing a model with population-level vote distributions, collected from largely different raters per condition, supports the psychological reading the paper gives it. Whether the terms the paper borrows from the cue-integration literature (perception, combination, reliability weighting, certainty) mean the same thing here. What the dubbed and degraded stimuli, which have no human ratings, can and cannot show. Whether the conclusion "target perception first" follows from the evidence, and what the broader and ethical implications are.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [x] **Minor Revision**: the empirical work is sound, but several interpretive claims and terms need to be narrowed, and one cheap control analysis should be added
- [ ] **Major Revision**
- [ ] **Reject**

### Confidence Score *
4. The cue-integration and human-rating side is my core expertise. The model read-out, calibration and LoRA parts are adjacent to it, and for those I apply general standards.

### Summary Assessment *
The paper scores four open omni-modal models against human vote distributions from CREMA-D and RAVDESS. These datasets were rated separately in voice-only, face-only and audio-visual conditions. Using a log-linear pooling rule fitted to people, the paper splits each model's audio-visual gap into a "perception" gap (how each cue is judged on its own) and a "combination" gap (how the two are fused). The perception gap is 69–100% of the total and comes mostly from the face. Fine-tuning on vote distributions mainly repairs the single-cue judgement.

As a predictive decomposition, this is careful work. It uses an order-averaged Shapley split, calibration, three combiners, sampled-vote inputs, shuffled-target controls for both probes and fine-tuning, and it states its limitations honestly. Bringing per-condition human data into multimodal LLM evaluation is a real contribution.

My concerns are interpretive, and they affect the headline wording more than the numbers:
- The fitted rule is a population-level mapping between vote distributions. It is not a reliability-weighted observer, so "combine them as people do" and the "face-to-voice weight" comparisons over-read it.
- "Perception" in the paper means everything up to the reported answer. The paper's own probe results locate the failure in read-out, which psychology would call a decision or response stage. Yet the title and conclusion tell readers to target perception.
- The certainty comparison treats agreement between raters as if it were one observer's certainty. It also has no baseline for sampling noise from about 10 votes per clip.
- The human side of the conflict and blur tests is an extrapolation of a rule fitted only on congruent, unblurred clips.

All of these can be fixed within 6 pages by narrowing claims, renaming terms and adding one small analysis. Hence Minor Revision.

---

## Strengths *

### S1: The right human reference for a subjective, multisensory judgement
The paper scores models against full vote distributions, separately per presentation condition, instead of against a single majority label. This is the reference a perception scientist would choose. It is what makes the "where" question answerable at all, and the paper says so explicitly.
**Evidence Anchor**: `text: §1 l. 33–37 "the same clips were rated in three conditions ... Each condition gives a human vote distribution against which the model's answer distribution can be scored"`

### S2: The decomposition is tested against its obvious confounds
The split is order-averaged (Shapley). It is calibrated first, which addresses the problem that pooling over-confident answers would compound their errors. It is repeated with per-emotion and neural combiners that fit people better. It is also checked with vote-like sampled inputs and with temperature-only calibration. The perception share stays at or above 69% under every variant. Table 2 reports the shrinkage honestly (to 69–77% on RAVDESS with the network combiner) instead of hiding it.
**Evidence Anchor**: `table: Table 2 — perception share log-linear 83–96% / 87–100% vs. network 74–84% / 69–77%`

### S3: The conflict analysis compares each model with its own cues
The test asks whether a model's AV answer to dubbed clips follows from its own single-cue answers. Several rules are used, plus a within-actor shuffle baseline (75–86% vs. 38–69%). This is the right logic for asking whether a system's cue dominance is explained by unimodal discriminability rather than by a fusion bias. It parallels how dominance is analysed in human studies.
**Evidence Anchor**: `text: §5.3 l. 263–266 "the human rule on a model's own cues names the model's top emotion in 75–86% of pairs (38–69% after shuffling pairs within actors)"`

### S4: Limitations are stated where a psychologist would look for them
The paper says plainly that the rule is population-level, that RAVDESS raters can overlap across conditions, that no humans rated the dubbed or degraded clips, and that vote distributions reflect perceived rather than felt emotion and inherit rater biases.
**Evidence Anchor**: `text: §6 l. 350–353 "The human pooling rule describes people at the population level ... we have no human ratings of dubbed or degraded clips."`

### S5: Controls for the probe and fine-tuning claims
The probes include a shuffled-target control (within 0.02 bits of base rates). The fine-tuning includes both a shuffled-target control and a majority-label comparison. These controls make "information is present but not read out" and "vote distributions help more than majority labels" credible.
**Evidence Anchor**: `table: Table 3 — shuffled targets −2.34 AV, majority labels −1.68, vote distributions −1.59`

---

## Weaknesses *

### W1: The human pooling rule is a population-level mapping, not cue integration in an observer, but it is described as "how people combine"
**Problem**: Each condition was rated by largely different raters, and each vote is one categorical choice. The A, V and AV distributions are therefore mixtures over raters of individual decisions. They are not single-observer likelihoods or posteriors. A log-linear pool of two mixtures is not, in general, the mixture of individual log-linear pools. Heterogeneity between raters (some voice-dominant, some face-dominant), response biases and plain sampling noise are all absorbed into w_A, w_V and b. The Introduction motivates the rule with reliability weighting [4], [5], [19] and frames R as what a model would answer "if it ... combined them as people do". Sec. 5.3 then interprets a face-to-voice weight ratio of 1.5 for people against 1.1–1.2 for models as a difference in weighting.

A further point: in a log-linear pool, reliability is already carried by the sharpness of p_A and p_V. Fixed weights fitted on top of that therefore measure a modality bias beyond reliability. They do not measure reliability weighting in the Ernst and Banks sense.
**Evidence Anchor**: `text: §1 l. 37–39 "A pooling rule fitted to people then lets us ask what a model would answer if it perceived each cue as it does but combined them as people do"`
**Why it matters**: The decomposition is valid as a predictive split. The psychological reading ("combination as people do", "favour the face less than people") is what cross-disciplinary readers will take away, and the data cannot license it at the individual level. That reading is also what makes the "fusion is fine" conclusion sound stronger than the evidence.
**Suggestion**:
- In §1, §4.2 and §6, call the rule a "population-level AV mapping" or "pooling rule". Reserve "combine as people do" for the population sense, and say once that w measures modality bias over and above the reliability implicit in distribution sharpness.
- Add one sentence noting that the log-linear pool is Massaro's multiplicative FLMP-type integration [7] with exponents. This links the rule to the human literature better than the Gaussian/Ernst–Banks citation does.
- Cost: about 3 lines.

**Severity**: Major
**Confidence**: 5 (core expertise: cue integration models)

### W2: "Perception" names a stage that the paper's own evidence excludes; title and conclusion point to the wrong remedy
**Problem**: The paper defines perception as "the whole path from the encoder to the answer". It then shows the following:
- The information people use is linearly decodable from the final layer, far better than the model's own answer.
- Face-only votes are decodable from the final layer but not from the vision encoder.
- The failure lies "after encoding, in how the language model reads out what it represents".
- Fine-tuning on AV clips alone repairs the A and V answers, and the encoders stay frozen throughout.
- The dominant errors are response biases ("Neutral" for nearly all clips).

In psychophysics, this pattern is a decision or report-stage deficit (criterion and response mapping), not a perceptual one. Yet the title says "Emotion Perception", and the abstract and conclusion say "limited mainly by perception" and "target perception first".
**Evidence Anchor**: `text: §5.4 l. 297–299 "The failure thus lies at least partly after encoding, in how the language model reads out what it represents."`
**Why it matters**: The paper's practical message is a route to improvement. An ML reader of "target perception first" will improve encoders or add visual pretraining. The evidence instead supports fixing the single-cue read-out and calibration of the language model, which is cheaper and different. The "perception versus combination" contrast is also exactly the stage distinction that the cue-integration literature treats carefully.
**Suggestion**:
- Rename the two terms "single-cue (unimodal) judgement gap" and "combination gap" throughout, including the abstract and Fig. 1. Change the conclusion to "target single-cue read-out first", citing §5.4.
- Consider "Judgement" in place of "Perception" in the title.
- This is a pure wording change, with no space cost.

**Severity**: Major
**Confidence**: 4 (core expertise for the stage distinction; adjacent for the probe methodology)

### W3: "Certainty" compares agreement between raters with one model's confidence, and has no sampling-noise baseline
**Problem**: In §5.1 and Fig. 4a, people "become more certain" with the face and are more certain with both cues on more than a third of clips (0.36), against 2–22% for models.

For people, certainty is the entropy of a vote distribution across different raters, so it measures agreement. For a model, it is the entropy of one system's output distribution. These are different quantities: a population of fully confident raters who disagree has high entropy.

There is also a noise problem. With about 10 votes per condition from different raters, the event "AV entropy < min(A entropy, V entropy)" happens by chance on a non-trivial share of clips, even if the AV distribution were identical to the better cue. The 0.36 has no null. The model numbers are computed from smooth probabilities, which have no such noise.
**Evidence Anchor**: `figure: Fig. 4a — "people 0.36" dashed line vs. model bars 0.03–0.22, share of clips more certain with both cues`
**Why it matters**: Fig. 4a is used to argue that the models' "missing certainty gain" is lost in single-cue answers. It is also the paper's closest point of contact with the classic multisensory-enhancement finding. If the human 0.36 is partly sampling noise and the model numbers are not, the comparison is biased in an unknown direction.
**Suggestion**:
- Call the human quantity "agreement".
- Compute the human share against a resampling null: draw n_AV votes from the better single-cue distribution and recompute the share.
- Compute the model shares with answers sampled to each clip's vote counts, as already done in §5.2 for the split.
- Report both in Fig. 4a or in one sentence. This is a cheap analysis on existing data.

**Severity**: Major
**Confidence**: 4 (core expertise: rating-data analysis; adjacent for exact vote counts per clip)

### W4: The human side of the conflict test extrapolates a fusion rule outside its domain, where human observers are known to stop fusing
**Problem**: The rule was fitted only on congruent clips. On dubbed clips it predicts a face win for people in 61–69% of pairs. The paper correctly says this is a prediction. Still, §5.3 and §6 conclude that models "favour the face less than people mainly because they read it worse", and that what is specific to fusion is small "even under conflict".

Two things break the extrapolation:
1. Under large cross-modal discrepancy, human observers infer separate causes and partially segregate the cues (causal-inference models, e.g., Körding et al., 2007). A fusion rule fitted on congruent stimuli cannot represent this.
2. Dubbing a different take of the same sentence introduces lip–voice asynchrony, which people notice and which itself lowers binding.

The dubbed-clip evidence therefore supports a model-internal claim (the AV answer follows from the model's own cues). It does not support a model-versus-human claim about conflict. The 22–51% agreement of the human-rule prediction with model answers likewise compares against an unmeasured quantity.
**Evidence Anchor**: `text: §5.3 l. 257–258 "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement."`
**Why it matters**: "Even when voice and face conflict" is Contribution (2) and recurs in the Discussion and Conclusion. As written, it reads as a human comparison.
**Suggestion**:
- Restate Contribution (2) as: "under conflict, each model's AV answer is predicted by its own single-cue answers". Drop or hedge "favour the face less than people".
- State how the dubbed audio was aligned to the video (trimming, time-stretching, onset alignment).
- Cite the existing human conflict data qualitatively. De Gelder and Vroomen [4] and Massaro and Egan [7] used incongruent face–voice pairs and found face dominance with voice influence. Say whether the predicted 61–69% is in line with those data.
- Mention causal inference as a reason the rule may overestimate fusion under conflict.
- If feasible for the camera-ready version, a crowd rating of about 100 dubbed pairs × 10 raters would turn the prediction into a measurement. This is not required for acceptance if the claims are narrowed.

**Severity**: Major
**Confidence**: 5 (core expertise: audio-visual conflict paradigms)

### W5: "Neutral" under blur is not necessarily non-normative
**Problem**: The paper says that a blurred face judged "Neutral" is read "as a calm face rather than as weak evidence".

In a forced-choice task with a Neutral option, weaker visual evidence flattens the likelihood. The posterior then regresses toward the prior, and both the response prior and the human base rates favour Neutral. A Bayesian observer with weaker evidence would therefore also give more "Neutral" answers. The two accounts make different predictions about the face-only distribution:
- Weak evidence predicts higher entropy.
- A "calm face" reading predicts sharper Neutral answers.

The paper reports sharpening only for MiniCPM-o 4.5. Fig. 4c shows only the share of top answers for Qwen2.5-Omni and Baichuan-Omni-1.5.

Human data on degraded faces also exist. Collignon et al. [5] degraded the visual stream and found that observers shift weight to the voice. The paper cites this work but does not use it as a qualitative benchmark. The voice-noise result ("as a reliability-weighting observer would") is stated without numbers, SNRs or a figure, and the "600 clips" are not described.
**Evidence Anchor**: `text: §5.3 l. 273–275 "both models increasingly judge it 'Neutral' (Fig. 4c), reading it as a calm face rather than as weak evidence"`
**Why it matters**: The blur result is offered as a case where the models depart from reliability weighting. Without an entropy check it does not separate a miscalibrated criterion from normative prior regression.
**Suggestion**:
- Report the mean entropy of face-only answers against σ for each model, as one line or one added panel series.
- Give the noise SNRs and the face-weight change for the voice-noise case in one sentence.
- Say how the 600 clips were selected.
- Compare qualitatively with Collignon et al.'s human visual-degradation result.

**Severity**: Minor
**Confidence**: 4 (core expertise: degraded-cue paradigms)

### W6: How zero vote counts enter the human log-linear pool is not stated
**Problem**: Human A and V distributions come from about 10 votes, so many emotions have zero counts. In a log-linear pool, log 0 vetoes a category in the AV prediction unless the counts are smoothed. The floor of 10⁻³ is stated for the score in Eq. (1), but no smoothing is stated for the inputs of Eq. (2). The H predictor, and so every perception gap, depends on this choice. Notably, H (−1.42 on CREMA-D) is better than the human reference (−1.44). This shows how much H depends on treating noisy, sparse votes.
**Evidence Anchor**: `equation: Eq. (2) — log p_A, log p_V applied to people's vote proportions; smoothing not specified (§4.2)`
**Why it matters**: Different smoothing changes how sharp the human inputs are, and therefore the fitted weights and the size of H − R.
**Suggestion**: State the smoothing (for example, an additive prior on the counts), and report in one sentence that the perception share is stable under a second choice.
**Severity**: Minor
**Confidence**: 3 (adjacent: general modelling standards; the authors may handle this already)

### W7: The fine-tuning remedy is shown on one model, one dataset, 12 sentences; "repairs single-cue judgement" also fits learning the dataset's response mapping
**Problem**: The AV-only adapter improves A and V answers. The paper reads this as repairing a "shared single-cue judgement". An equally simple account is that the adapter learns CREMA-D's label prior and the actors' expression style, and suppresses the Neutral response bias. Both are shared across conditions, and neither is perceptual. Test actors speak the same 12 sentences in the same recording setup, and RAVDESS is not used for fine-tuning or for transfer. The Discussion nonetheless presents this as "a route to improvement".
**Evidence Anchor**: `text: §6 l. 332–334 "Supervision with human vote distributions repairs the shared single-cue judgement whether it comes from voice-only, face-only or audio-visual clips"`
**Why it matters**: The suggested route is a central practical claim. The evidence supports "within-dataset calibration of the read-out", not a general improvement in emotion judgement.
**Suggestion**:
- Evaluate the CREMA-D adapter zero-shot on RAVDESS (on the six shared emotions), even for one seed. This is one table row.
- Alternatively, restate the remedy as within-dataset and connect it explicitly to the read-out account of W2.

**Severity**: Minor
**Confidence**: 3 (adjacent: fine-tuning methodology)

### W8: No ethics statement on facial emotion recognition; "human-like" means "like this crowd"
**Problem**: The paper fine-tunes a model to infer emotion from faces and voices, and it encourages more such benchmarks. It does not discuss the following:
- Regulatory restrictions on emotion recognition. For example, the EU AI Act restricts it in workplaces and education.
- That the target is the vote distribution of a particular crowd judging North American English actors' posed expressions. Its cultural specificity bounds what "human-like" can mean.
- That the null result on actor sex, age and race (none of 20 comparisons survives Holm) has limited power with 91 actors. It is absence of evidence and is reported without effect sizes.

The Discussion's note on perceived versus felt emotion and rater bias is good but brief.
**Evidence Anchor**: `text: §5.2 l. 218–220 "It also does not differ reliably with the actor's sex, age group or race (none of 20 comparisons survives Holm correction)."`
**Why it matters**: ICME readers may deploy such diagnostics and fine-tuning. A reader could take the demographic null as evidence of fairness.
**Suggestion**:
- Add 2–3 sentences to §6 covering:
  - intended use (diagnosis of perceived emotion, not inference of internal states);
  - rater-population and cultural specificity;
  - applicable regulatory limits.
- Report the largest demographic difference with its interval, so readers can judge the null.

**Severity**: Minor
**Confidence**: 4 (core expertise: emotion-perception research ethics and rating populations)

---

## Detailed Comments *

### Title & Abstract
- "Emotion Perception" and "limited mainly by perception" conflict with the read-out localisation in §5.4 (see W2).
- The abstract is otherwise clear and quantitative.
- "69–100%" correctly includes the flexible combiners.

### Introduction
- The motivation is persuasive and the diagnostic question is well posed.
- Line 22–25 ("people who only hear a voice are less certain ... they weigh the two cues by how reliable each is [4], [5]") cites individual-level findings. The paper's own data are population-level, so this framing should be marked as motivation, not as what is measured (W1).

### Literature Review / Theoretical Framework
- Missing are causal inference in multisensory perception (Körding et al., 2007; Shams and Beierholm) and Massaro's FLMP as the multiplicative integration model behind [7]. Both are directly relevant to the conflict test and to the log-linear rule (W1, W4).
- The Gaussian/log-linear link in l. 96 holds for continuous estimates. For categorical judgements, FLMP is the closer human precedent.

### Methodology / Research Design
- The predictive decomposition is well constructed, and cross-fitting over actors is appropriate.
- The population-versus-individual issue (W1) and the zero-count smoothing (W6) should be explicit.
- RAVDESS rater overlap across conditions is acknowledged. A sentence on its likely direction would help: overlap should make H look better, and so inflate the perception gap.

### Results / Findings
- §5.1: the certainty versus agreement comparison needs a noise baseline (W3). The "Neutral" collapse is a response bias and is worth naming as such.
- §5.2: the robustness checks are thorough. "Mostly the face" survives the equal-weight check (54–63%), which is good.
- §5.3: the conflict test is convincing for the model-internal claim and not for the model-versus-human claim (W4). The voice-noise result needs numbers (W5).
- §5.4: the probe evidence is strong and is the key to a correct interpretation (W2).

### Discussion
- The "route to improvement" outruns the one-model, one-dataset evidence (W7).
- The limitations paragraph is honest, but it should say what each limitation does to the conclusions, not only list them.

### Conclusion
- "Target perception first and fusion second" should become "target single-cue read-out first". This is also more actionable.

### References
- Coverage of the ML side is current. The cue-integration side is thin (see above).

---

## Questions for Authors *

1. How are zero vote counts handled when people's A and V distributions enter the log-linear pool (Eq. 2)? How much does the perception share change under a different smoothing?
2. How often is "AV more certain than the better single cue" expected by chance, given about 10 votes per condition from different raters? What are the model shares when their answers are sampled to the same vote counts?
3. How were the dubbed voice and the face video aligned in time, and how large is the remaining lip–voice asynchrony? Do the predicted 61–69% face wins for people agree with the incongruent-pair results in [4] and [7]?
4. Under blur, does the entropy of Qwen2.5-Omni's and Baichuan-Omni-1.5's face-only answers rise (weak evidence) or fall (a "calm face" reading)?

---

## Minor Issues

### Language / Grammar
- l. 40–42: "the whole path from the encoder to the answer" should be defined before the abstract uses "perception".
- l. 213: "smallest for neutral expressions (happy ones on RAVDESS)" is hard to parse. Fig. 3 shows Happy as smallest on RAVDESS; state that directly.

### Citation Format
- [24] and [25] contain URLs with underscores rendered as spaces ("MiniCPM-o-4 5").

### Figures and Tables
- Fig. 4a: label the human quantity "agreement" and add the noise baseline (W3).
- Fig. 4c: add an entropy series or a second axis (W5).
- Table 1: state the number of votes per clip used for the human reference in the caption.

### Layout
- The Fig. 2 legend uses "(c) CREMA-D" and "(c) RAVDESS" as marker labels. "CREMA-D" and "RAVDESS" alone would be clearer.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 80 | Strong | Bringing per-condition human cue-integration data into omni-modal evaluation is new and useful |
| Methodological Rigor (25%) | 72 | Adequate | Strong robustness work. The population-level rule, certainty noise and zero-count handling need attention |
| Evidence Sufficiency (25%) | 68 | Adequate | The model-internal claims are well supported. The human-comparison claims for conflict and blur rest on extrapolation |
| Argument Coherence (15%) | 65 | Adequate | "Perception" conclusion conflicts with the paper's own read-out evidence |
| Writing Quality (15%) | 82 | Strong | Dense but precise; limitations are stated openly |
| Literature Integration (optional) | 62 | Adequate | Causal inference and FLMP are missing on the human side |
| Significance & Impact (optional) | 75 | Strong | Reusable diagnostic; the call for per-modality vote releases is valuable |
| **Weighted Average** | 73 | **Minor Revision** | Mainly interpretive fixes plus one cheap control analysis, all within 6 pages |
