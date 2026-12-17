# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-17
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective / Cross-disciplinary)

### Reviewer Identity *
Experimental psychologist working on multisensory cue integration (reliability weighting) and audio-visual emotion perception.

### Review Focus *
Whether comparing a model with population-level vote distributions, collected from different raters in each condition, supports claims about "perception", "combination", "certainty" and "conflict resolution" as the cue-integration literature uses these words. What the dubbed and blurred stimuli can show when no human ratings exist for them. Whether the conclusions and the proposed route to improvement follow from the evidence, and what the work implies more broadly, including ethics.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision**
- [ ] **Reject**

### Confidence Score *
4. The psychophysics and human-data questions are my core area. The LLM read-out, probing and LoRA details are adjacent to it.

### Summary Assessment *
The paper scores four open omni-modal models against human vote distributions for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS clips. It fits a log-linear "human pooling rule" mapping single-cue votes to AV votes, and uses it to split the model–human AV gap into a "perception" part and a "combination" part. The main finding is that most of the gap (69–100%) comes from single-cue judgement, above all of the face. A LoRA experiment then shows that single-cue training transfers to AV judgement, while AV training transfers much less to single-cue judgement. The idea of using per-condition human distributions as the reference is valuable. The empirical result that AV votes can be predicted almost to the human reference from single-cue votes (Table 2: H = −1.42 vs. −1.44) is itself interesting. My concerns are about interpretation, not arithmetic. (i) The pooling rule is a population-level statistical mapping between vote histograms. It is not an observer model, yet the text reads its weights, "certainty" and "conflict resolution" as if it were one. (ii) The main conflict result compares the models with a *predicted* human that was never measured on dubbed clips, and the blur result is judged against an unmeasured human norm. (iii) "Perception" as defined covers the whole path to the answer, and the probes place much of the failure at read-out. (iv) Table 3 does not support "perception first, fusion second" for the AV goal: AV-only training reaches the best AV score. Each of these can be fixed within six pages, mainly by recalibrating claims and adding one or two controls. Hence I recommend Major Revision.

---

## Strengths *

### S1: Per-condition human distributions as the reference
Scoring models against the vote distributions of voice-only, face-only and AV conditions, rather than against one majority label, uses the structure that emotion-perception research has long measured. It lets the authors ask *where* models differ from people. This is the right move, and it is under-used in multimodal ML evaluation.
**Evidence Anchor**: `text: §1 "Each condition gives a human vote distribution against which the model's answer distribution can be scored."`

### S2: The pooling rule predicts human AV votes about as well as other AV raters do
The log-linear rule applied to people's A and V votes reaches −1.42 bits on CREMA-D AV, against −1.44 for the leave-one-out human reference, and the network combiner reaches −1.35. At the population level, AV consensus is thus almost fully recoverable from single-cue consensus. This is a substantive empirical observation about human audio-visual emotion judgement. It deserves more weight than the paper gives it.
**Evidence Anchor**: `table: Table 2 — H = −1.42 / −1.39 / −1.35 (CREMA-D) vs. Table 1 human reference AV −1.44`

### S3: The decomposition is checked under several assumptions
The split is reported in both orders (Shapley average), after calibration, and under three combiners of increasing flexibility. The authors also report that the perception share falls to 69–77% on RAVDESS with the network combiner instead of hiding it. This openness about how much the pooling-rule assumption matters is to their credit.
**Evidence Anchor**: `table: Table 2 — network combiner share 74–84% (CREMA-D), 69–77% (RAVDESS)`

### S4: Linear probes separate representation from read-out
The probe analysis, with a shuffled-target control and encoder-vs-final-layer comparison, gives a concrete account of *where* in the model the single-cue failure lies. This makes the diagnosis actionable.
**Evidence Anchor**: `text: §5.4 "Probes trained on shuffled targets stay within 0.02 bits of the base rates, so probe capacity does not explain the gain."`

---

## Weaknesses *

### W1: A population-level mapping between vote histograms is read as an observer's cue combination
**Problem**: Eq. (2) is fitted to the vote distributions of *different* groups of raters in each condition. The paper says so (l. 141–143), but then uses the fitted rule as if it described how a perceiver combines cues. It speaks of models resolving conflicts "as people would", of a face-to-voice "weight ratio" of 1.5 for people, and of reliability weighting (l. 91–93, 256–257). Three things break this reading. (a) A vote histogram mixes perceptual uncertainty within a rater, differences between raters (thresholds, response biases, label use) and response noise. It is not a likelihood. (b) Even if every rater performed a reliability-weighted product of likelihoods, the *average* of the resulting categorical choices is not in general a log-linear pool of the average single-cue choices. Aggregation does not commute with the pool. (c) In the Gaussian case the paper cites [16], reliability enters through the width of each likelihood, and the optimal pool of likelihoods has unit weights. Fitted w_A, w_V ≠ 1 thus measure departures from that product (sharpening or flattening of consensus), not "reliability weights". Comparing a model's ratio of 1.1–1.2 with people's 1.5 therefore says little about relative cue reliance in the psychophysical sense.
**Evidence Anchor**: `text: §2 "for Gaussian likelihoods this is a log-linear pool of the cues."`
**Why it matters**: The paper's account (contribution 2, §5.3, Conclusion) rests on this observer reading. Read as a statistical predictor, which is what was actually fitted, the decomposition remains useful. But "combines as people do" becomes "is predicted from its own single-cue outputs by the same mapping that predicts human AV consensus from human single-cue consensus". That is a much weaker statement.
**Suggestion**: In §2 and §4.2, state that the rule is a population-level predictor and not an integration model. Explain that its weights are not reliability weights in the sense of [16] (for an optimal product of likelihoods, w = 1), and rename "weight ratio" to something like "relative pooling exponent". Replace "resolve conflicting voice and face largely as people would" (l. 48, 244–245, 314, 339) with wording about the mapping. As a cheap check, report the fitted w_A, w_V for people and say whether they exceed 1. A ~3-line simulation would also show how much (b) alone can produce: individual Bayesian raters with heterogeneous criteria, aggregated, then fitted with Eq. (2).
**Severity**: Major
**Confidence**: 5 — core expertise: cue-integration models

### W2: The conflict comparison is with an unmeasured human
**Problem**: No human rated the dubbed clips. The claim that people would let the face win in 61–69% of pairs is the rule's extrapolation, from a fit to *congruent* clips (where voice and face mostly point to the same emotion) to *incongruent* ones. Pooling exponents fitted on congruent stimuli are weakly identified for the conflict regime, because the two cues are correlated in the training data. Behavioural studies of incongruent face–voice emotion ([4], [5]) show that visual dominance depends strongly on emotion pair and stimulus quality. Dubbed clips also add an audio-visual asynchrony: the same sentence spoken with a different emotion has a different duration and prosody-linked articulation. Human observers detect this, and it is known to reduce integration. The rule cannot model it.
**Evidence Anchor**: `text: §5.3 "Applied to people's votes, the rule predicts the face to win in 61–69% of pairs, against 18–38% for the models."`
**Why it matters**: The sentence "they favour the face less than people mainly because they read it worse" (l. 49–50, 245–246) is presented as a finding about models vs. people. It is a finding about models vs. a model of people, in a regime the model of people was not fitted on. The pair-level test only shows that each model's AV output follows from its own single-cue outputs (self-consistency). The shuffled baseline of 38–69% shows this test is easy for models that give similar answers to many pairs.
**Suggestion**: Report the dubbed-clip results as model self-consistency, and label the human prediction as an extrapolation in the text and in Fig. 4b ("predicted people", not "people"). Report how many CREMA-D/RAVDESS training clips have incongruent single-cue plurality labels, to show how much conflict the rule saw when fitted. Remove "face wins as people would" from the abstract-level claims unless a small human rating of a subset of dubbed pairs (even ~100 pairs) can be added.
**Severity**: Major
**Confidence**: 5 — core expertise: audio-visual emotion conflict paradigms

### W3: The blurred-face result is judged against a norm that was not measured
**Problem**: The paper says that the models read a blurred face "as a calm face rather than as weak evidence" and contrasts this with a reliability-weighting observer. Human observers also shift towards "neutral" as facial detail degrades: low-spatial-frequency faces lose the cues that tell expressions apart, and a forced-choice task with a Neutral option attracts uncertain responses. Without human ratings of the blurred clips, it is unknown whether the models' drift is non-human. The authors admit there are no human ratings (l. 264–265) but keep the interpretation. Similarly, a drop in the fitted exponent (Qwen 1.03 → 0.65) is not the reliability-weighting prediction under W1: under optimal integration the *likelihood* flattens and the weight stays fixed.
**Evidence Anchor**: `text: §5.3 "reading it as a calm face rather than as weak evidence"`
**Why it matters**: The blur test is the only reliability manipulation in the paper. It is the closest thing to a cue-integration experiment, and its interpretation sets the paper's narrative about how models treat unreliable cues.
**Suggestion**: Reword it as an observation about the models (blur increases Neutral responses in the face-only condition and changes the fitted exponent). Drop the contrast with human behaviour, or cite human data on blurred or low-pass-filtered facial expressions showing that humans do *not* drift to neutral. Also say explicitly that changes in the exponent and changes in single-cue sharpness are different routes to down-weighting.
**Severity**: Minor
**Confidence**: 4 — core expertise; relevant human blur data not checked in detail

### W4: "Certainty" is consensus among raters, and the superadditivity claim needs a sampling null
**Problem**: For people, "more certain" means a more concentrated vote histogram across about ten different raters, i.e., higher consensus. For the models, it means a more concentrated output distribution of one system. These are different quantities. In addition, with about ten votes per condition, entropy estimates are noisy, so "AV more concentrated than the better single cue" will hold on a fair share of clips by chance alone. The 36% figure for people (Fig. 4a) has no null.
**Evidence Anchor**: `text: §5.1 "on more than a third of clips they are more certain with both cues than with the better one alone"`
**Why it matters**: The low "certainty gain" of models compared with people is one of the paper's headline contrasts (Fig. 4a), and the paper uses it to argue that the gain is "lost in the single-cue answers".
**Suggestion**: Use "consensus" (or "vote concentration") for people throughout, and note that it differs from the confidence of an individual observer. Add a resampling null: draw ten votes from a pooled or smoothed distribution per clip and condition, and report how often AV > best single cue arises by chance. One sentence and one number are enough.
**Severity**: Minor
**Confidence**: 4 — core expertise: measurement of perceptual uncertainty

### W5: "Perception gap" mostly measures read-out, by the paper's own probes
**Problem**: "Perception" is defined to include everything from encoder to answer. The probes then show that the information about human votes is present in the final layer, that voice votes are as decodable from the audio encoder as from the final layer, and that the failure "lies at least partly after encoding, in how the language model reads out". To a psychologist, "perception gap … stems mostly from the face" means that sensory encoding of faces is deficient. The paper's evidence instead points to a decision or response-mapping deficit, at least for voice.
**Evidence Anchor**: `text: §1 "By perception we mean the whole path from one cue to the model's judgement of it, from the encoder to the answer"`
**Why it matters**: The title, abstract and conclusion ("misread the individual cues") will be read outside ML as a claim about sensory encoding. The cognitive-science framing in §2 invites that reading.
**Suggestion**: Rename to "single-cue judgement gap" (or "unimodal gap") throughout, keeping the definition. In the abstract, add one clause saying that probes find the information decodable, so that the deficit lies largely in read-out. This costs no space and makes the claim match its evidence.
**Severity**: Minor
**Confidence**: 4 — terminology at the boundary of both fields

### W6: Table 3 does not support "perception first, fusion second" for AV judgement
**Problem**: In Table 3, training on AV clips alone gives AV −1.45. Training on A and V gives AV −1.64, and training on all three gives −1.44. For the stated goal, "human-like audio-visual emotion judgement", AV-only training is therefore far better than single-cue training and as good as full training. The asymmetry the paper emphasises concerns transfer *back* to single-cue conditions. It shows that AV training does not help unimodal judgement, not that unimodal training is the better route to AV judgement. The reverse test uses one seed, and its interval for the voice reaches 32%. The whole experiment is within one dataset (held-out actors, same sentences, same emotion set, same raters' population), so "transfer" may partly reflect dataset-specific priors that any CREMA-D training would learn. The shuffled-target control only partly addresses this.
**Evidence Anchor**: `text: §7 "progress towards human-like audio-visual emotion judgement should target perception first and fusion second."`
**Why it matters**: This is the paper's practical recommendation, and it carries into the abstract ("single-cue human votes improve both kinds of judgement"). As written, the conclusion inverts what the AV column of Table 3 shows.
**Suggestion**: Restate the recommendation as what the data show. Single-cue votes improve both single-cue and AV judgement. AV votes improve AV judgement as much as or more than single-cue votes, but not single-cue judgement. Training on both is best everywhere. Drop "perception first and fusion second", or condition it on the goal of robustness when a cue is missing. Run the AV-only arm with three seeds (the other arms have them). If any cross-dataset run is feasible (train CREMA-D, test RAVDESS on the shared emotions), report it. Otherwise list within-dataset transfer as a limitation in §6.
**Severity**: Major
**Confidence**: 4 — design logic is core; LoRA specifics adjacent

### W7: Conclusions are stated in general terms but rest on posed, English, North-American actors and forced choice
**Problem**: Both datasets contain posed portrayals by actors, judged in forced choice among 6–8 categories with a Neutral option. Posed expressions are more prototypical, and their face–voice relationship differs from spontaneous speech. The abstract and conclusion generalise to "human-like audio-visual emotion judgement", and the introduction frames the task as judging "how a speaker feels", which neither the stimuli (portrayals) nor the votes (perceived emotion) measure.
**Evidence Anchor**: `text: §1 "increasingly used to judge how a speaker feels"`
**Why it matters**: For readers outside ML, the difference between expressed, perceived and felt emotion is basic, and the face-dominance finding may not hold for spontaneous material, where the voice often carries more.
**Suggestion**: Replace "how a speaker feels" with "what emotion a speaker expresses" or "perceived emotion". In §6, add one sentence restricting the scope to posed portrayals rated in forced choice by Western crowd raters.
**Severity**: Minor
**Confidence**: 5 — core expertise: emotion stimulus sets

### W8: No ethics or broader-impact statement, although the paper recommends training on human emotion votes
**Problem**: The paper recommends fitting models to human vote distributions. Those distributions carry raters' stereotypes, e.g., associations between actor sex or race and perceived anger or fear, which are documented in emotion-perception research. The fairness check (l. 206–208) tests whether the *gap* differs across actor groups. It does not test whether the human targets themselves are biased, which fine-tuning on votes would then reproduce. The paper also says nothing about the contested validity and regulatory status of automatic emotion recognition (e.g., EU restrictions on its use in workplaces and education), or about the use of identifiable actors' faces and voices to make dubbed stimuli.
**Evidence Anchor**: `absence: §6 Discussion and Limitations — expected an ethics/broader-impact note on rater bias in vote targets, use limits of emotion recognition, and dubbed-stimulus creation; checked §1, §3 (Reproducibility), §5.2 (Strong emotions, all speakers), §6, §7`
**Why it matters**: "Human-like" is presented as the target. If the human target includes demographic bias, the proposed remedy spreads it. ICME reviewers increasingly expect this to be addressed.
**Suggestion**: Add 3–4 sentences to §6: human-like ≠ unbiased; vote targets may encode rater stereotypes (optionally one check of whether human votes differ by actor sex/race for the same portrayed emotion); the scope is perceived emotion in research data, not deployment for inferring internal states; and dubbed stimuli were created only for analysis, within the dataset licences.
**Severity**: Minor
**Confidence**: 4 — core expertise on rater bias; regulatory detail adjacent

### W9: RAVDESS does not meet the different-raters premise, and the effect on the split is not assessed
**Problem**: The paper notes that in RAVDESS "a rater could see the same recording in more than one condition". Carry-over (remembering the AV version when rating face-only, or vice versa) would make single-cue votes more AV-like. That would inflate how well H predicts AV votes and could change the pooling exponents. RAVDESS is also where the perception share drops most under flexible combiners (69–77%), and where "all models depart further from people".
**Evidence Anchor**: `text: §6 "in RAVDESS a rater could see the same recording in more than one condition."`
**Why it matters**: Half of the evidence comes from RAVDESS, and its human reference for the decomposition may be contaminated in the direction that makes cue combination look simpler.
**Suggestion**: State what fraction of RAVDESS rater–recording pairs overlap across conditions, if the release allows, and whether the split changes when only first exposures are used. If not possible, add one sentence on the expected direction of the bias.
**Severity**: Minor
**Confidence**: 3 — depends on rater-level details of RAVDESS that I have not verified

---

## Detailed Comments *

### Title & Abstract
- "Through Human Eyes and Ears" and "Emotion Perception" promise a perceptual account. Given W5, "Diagnosing audio-visual emotion judgement" would be more accurate.
- The abstract's last sentence ("limited mainly by perception") should say that it is single-cue judgement, read out from representations that contain the information (W5). The fine-tuning sentence should mention that AV training is as effective for AV (W6).

### Introduction
- The motivation (majority labels discard the structure of disagreement) is clear and persuasive.
- l. 24–26: "people who only hear a voice are less certain than people who also see the face" — this refers to consensus across groups, not individual certainty (W4).

### Literature Review / Theoretical Framework
- §2 "Cue combination" cites Ernst & Banks [16] and Collignon et al. [5]. The link from Gaussian reliability weighting to a log-linear pool with free exponents on *categorical vote histograms* needs one clarifying sentence (W1). Literature on face–voice incongruence beyond [4] and on degraded facial expressions would support W2/W3 framing.

### Methodology / Research Design
- The scoring rule (bits per vote, floored, cluster bootstrap over actors) is sound and well chosen.
- The pooling rule has an intercept b and is cross-fitted over actors. Please report the fitted w_A, w_V for people (W1).
- Calibrating before the split is sensible. Note in passing that the human single-cue votes are not "calibrated" in a comparable way, which is fine but should be said.

### Results / Findings
- §5.1: "do no better than always giving the most common answer" on CREMA-D voice-only. Since humans also do poorly there (56% vs. 44% base), CREMA-D voice-only is a weak condition in general. This is worth saying.
- §5.2: the share falls notably with the network combiner on RAVDESS (69–77%). The abstract's "69–100%" covers this, but the text should say that the "perception" share depends on how flexible the rule is, which is itself evidence that combination is not trivial.
- §5.3: see W2/W3. The statement that only training with AV clips removes the fusion-specific part (l. 253–254) is consistent with Table 3 but sits uneasily with the conclusion (W6).

### Discussion
- The recommendation to release per-modality vote distributions is excellent and well argued. It is probably the paper's most durable contribution for the community.
- Limitations list three items. Posed stimuli (W7), unmeasured human behaviour on dubbed clips (W2), within-dataset fine-tuning (W6) and rater bias (W8) should be added. This needs about 4 lines.

### Conclusion
- "they resolve conflicting cues largely as people would" and "should target perception first and fusion second" over-infer (W1, W2, W6).

### References
- Several 2026 arXiv preprints are cited ([12]–[15], [17], [18]). These are acceptable, but the cue-integration grounding rests on [4], [5], [16] only. One reference on aggregation of individual judgements versus population distributions would help.

---

## Questions for Authors *

1. What are the fitted w_A and w_V of the human pooling rule (not only their ratio), and are they above 1? If so, how do you interpret sharpening of consensus beyond the product of the single-cue distributions?
2. On the congruent training clips, how often do the human A and V plurality labels disagree? This tells how much conflict the rule saw before you applied it to the dubbed pairs.
3. Given that AV-only training reaches −1.45 on AV against −1.64 for single-cue training (Table 3), in what sense should progress "target perception first"? Is the recommendation conditional on wanting good single-cue behaviour as well?
4. Can you report a sampling null for the "more certain with both cues" statistic (Fig. 4a) given about ten votes per condition?

---

## Minor Issues

### Language / Grammar
- Use one term ("perceived emotion" / "emotion judgement") consistently. "Judge how a speaker feels" (l. 21) and "emotion perception" (title) suggest different constructs.
- l. 49–50 and l. 245–246 repeat the same sentence almost word for word.

### Citation Format
- [12] author name "Nuchged" looks unusual; please check.

### Figures and Tables
- Fig. 4b: label the light-blue bar "rule on people's single-cue votes (predicted; no human AV ratings of dubbed clips)".
- Fig. 4c: add the AV-condition shift, or a pointer to the exponent numbers in the text, so the reader sees the combination consequence of blur.
- Table 3: the AV-only row is the best AV result besides full training. Consider highlighting it as well, so the table does not suggest a stronger conclusion than its numbers.

### Layout
- None of note.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition human distributions plus a single-unit decomposition is new for omni-modal models |
| Methodological Rigor (25%) | 62 | Adequate | Scoring and robustness checks are careful; the observer reading of a population rule, the unmeasured human on dubbed/blurred clips and the one-seed reverse test are weak points |
| Evidence Sufficiency (25%) | 60 | Adequate | Decomposition well supported as a statistical split; conflict, blur and remedy claims under-supported |
| Argument Coherence (15%) | 60 | Adequate | Conclusion's "perception first" conflicts with Table 3's AV column; "perception" vs. read-out tension |
| Writing Quality (15%) | 80 | Strong | Clear and compact; terminology needs alignment with cue-integration usage |
| Significance & Impact (optional) | 72 | Strong | Call to release per-modality vote distributions is valuable; ethics framing missing |
| **Weighted Average** | 67 | **Major** | |
