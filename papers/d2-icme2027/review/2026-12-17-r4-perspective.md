# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission (d2-icme2027)
- **Review Date**: 2026-12-17
- **Review Round**: Round 4 review (independent; no earlier review files were read)

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective)

### Reviewer Identity *
Experimental psychologist working on multisensory cue integration (Ernst & Banks reliability weighting, causal inference in cue combination) and audio-visual emotion perception (de Gelder & Vroomen, Collignon et al.). Reads the paper as a cross-disciplinary user of the psychophysics vocabulary it borrows.

### Review Focus *
Whether comparing one model with population-level vote distributions from different rater groups is a valid analogue of human cue integration, and what the "human pooling rule" can mean psychologically. Whether "perception", "weighting", "integration" and "certainty" are used as the cue-integration literature uses them, including the "weaker integration" reading. What the conflict (dubbed) and degraded-cue experiments, which have no human ratings, can show. The broader implications: the proposed remedy, the data recommendation, ethics, and whether "target perception first, fusion second" follows.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

(At a conference with only accept/reject, my signal is borderline accept *if* the reframing below is done. Without it, weak reject, because Contribution (2) and the conclusion wording would mislead readers in the cue-integration community.)

### Confidence Score *
4. Core expertise covers the psychophysics and the emotion-perception framing. For the LLM read-out and LoRA details I rely on general standards.

### Summary Assessment *
The paper scores four open omni-modal models against human vote distributions collected separately for voice-only, face-only and audio-visual presentations (CREMA-D, RAVDESS). It splits the gap to people on AV clips into a "perception" and a "combination" part using a log-linear pooling rule fitted to people. It reports that 69–100% of the gap is perceptual and mostly comes from the face, and that single-cue LoRA fine-tuning transfers to AV but not the reverse. The empirical core is careful: calibration before splitting, both orders of the split, flexible combiners, vote-matched inputs, cluster bootstraps, and pre-registered tests whose failures are reported honestly (P1a on CREMA-D, P1c). The decomposition result is credible as a *statistical* statement about where the model's predictions of population votes lose information.

The weakness is the psychological reading built on it. The pooling rule is a mapping between marginal vote distributions of different rater groups, not an observer's integration rule. Its free exponents are not reliability weights in the Ernst–Banks sense. Population "certainty" (vote entropy) and calibrated model entropy are not observer confidence. The "human-like weighting" claim is not discriminated from non-human rules (the authors' own rule comparison shows averaging, copying the face, or the ideal product fit some models as well). The conflict and blur experiments extrapolate a rule fitted on congruent natural clips to stimuli people never rated. The probes locate the failure after encoding, so the main bottleneck is closer to a read-out or decision stage than to "perception". Most fixes are wording changes plus one table of numbers the authors already have, so they fit in 6 pages.

---

## Strengths *

### S1: Condition-specific human distributions as the reference, not one majority label
Scoring against separate A, V and AV vote distributions is what psychophysics would demand, and it makes "where does the model diverge" a question that can be answered. This is the right design choice, and the call to release per-modality votes follows from it.
**Evidence Anchor**: `text: §1 "the same clips were rated by independent groups of people in three conditions: voice only (A), face only (V) and both (AV)"`

### S2: Rule-robustness and calibration controls taken seriously
The split is repeated after calibration, in both orders, with vote-matched inputs, and with per-emotion and neural combiners. It also reports honestly that the combination gap grows (up to 0.55 bits on RAVDESS) with a flexible combiner. This guards against the main way a decomposition like this can mislead: a poor combiner pushing the gap onto perception.
**Evidence Anchor**: `table: Table 2 — perception share 83–96% (log-linear) falls to 69–77% (network) on RAVDESS`

### S3: Pre-registration with reported failures
Reporting that MiniCPM-o 4.5 fails the conflict criterion on CREMA-D (0.31 vs 0.19), and that the blur-Neutral prediction is not observed, is good scientific practice. It makes the remaining claims more credible.
**Evidence Anchor**: `text: §5.3 "pre-registered rise not observed"`

### S4: Causal test with a reverse-direction control
Single-cue vs AV-only fine-tuning, with a shuffled-target control, is a real intervention rather than a correlational claim. In psychology terms it is a transfer design with the right counter-condition.
**Evidence Anchor**: `table: Table 3 — AV-only row (−1.97/−2.03/−1.45) vs A+V row (−1.67/−1.83/−1.64)`

### S5: The degraded-face finding is interpreted with appropriate nuance for the model side
The observation that blur makes the models' face answers *more* certain and more "Neutral", while the fitted face weight falls, separates likelihood-based reliability from a post-hoc weight adjustment. That separation is exactly what a cue-integration researcher would look for. (See W6 on what it cannot show without human data.)
**Evidence Anchor**: `text: §5.3 "reading it as a calm face rather than as weak evidence"`

---

## Weaknesses *

### W1: "Human-like weighting" is not discriminated from non-human combination rules
**Problem**: Contribution (2) and §5.3 claim the models "weigh voice against face as people would". The evidence is (i) that the human rule applied to the model's own cues fits the model's AV about as well as it fits people (rule-fit discrepancy within 0.02 bits), and (ii) that it predicts face-wins under conflict. Neither test is compared against alternative rules. The authors' own rule comparison (results/analysis_rules.md) shows that for Qwen2.5-Omni the ideal-observer product rule fits the model *better* than the human rule (excess −0.022 vs 0.008). For MiniCPM-o 4.5, the fitted averaging rule (excess 0.005) and "copy the face answer" (0.004) fit as well as or better than the human log-linear rule (0.018). On people, averaging and "more confident cue" fit clearly worse. If non-integrating rules describe a model as well as the human rule does, the data do not show human-like weighting. They show that the AV answer is roughly predictable from the single-cue answers under many rules. Further, the paper itself reports different fitted weights (face-to-voice ratio 1.1–1.2 vs 1.5 for people), which is the opposite of weighting "as people do".
**Evidence Anchor**: `text: §5.3 "The models thus weigh the cues as people would, given what they perceive in each cue"`
**Why it matters**: This is one of four stated contributions and is phrased in the cue-integration vocabulary, where "weighting" has a specific meaning. A psychologist reading it would expect a test showing that the human rule beats alternatives *for the model*.
**Suggestion**: Add a 6-row column to Table 2, or a sentence, reporting model excess under product, averaging, more-confident-cue and face-only rules (numbers already exist). Then restate the claim as "the models' AV answers are about as predictable from their own single-cue answers as people's are, under multiplicative rules", and drop "as people would" unless the human rule wins. In the conflict test, report the face-win share predicted by averaging and face-only rules next to the human rule (Fig. 3b), so readers can see whether the test separates rules.
**Severity**: Major
**Confidence**: 5 — core expertise: cue-combination model comparison

### W2: The pooling exponents are not reliability weights, and "weighting"/"integration" are used in two incompatible senses
**Problem**: Related Work invokes Ernst & Banks: reliability weighting, which "for Gaussian likelihoods ... is a log-linear pool". In that model, reliability lives in the *width of each cue's likelihood*. The optimal pool multiplies the likelihoods with unit exponents (w_A = w_V = 1), and the weights on the means fall out of the variances. In Eq. (2), w_A and w_V are free exponents fitted on top of distributions that already carry their own reliability. They therefore measure departure from optimal product combination, not reliability weighting. The paper then uses the w-ratio (1.5 for people, 1.1–1.2 for models; 1.03→0.65 under blur) as if it were cue reliance. It also uses "integration strength" for something closer to w_A + w_V (sharpening beyond the inputs). The results file states the right benchmark explicitly ("fitted weights on the model's own degraded answers stay roughly constant" for a reliability-weighting observer). By that benchmark, Qwen's weights changing under voice noise (1.03→1.41) is *not* what a reliability-weighting observer would do, yet §5.3 says "as a reliability-weighting observer would".
**Evidence Anchor**: `equation: Eq. (2) — free exponents w_A, w_V fitted to people, read in §5.3 as reliability weights`
**Why it matters**: The paper's interpretive layer (Contribution 2, the conflict and degradation paragraphs, the Conclusion) depends on these words meaning what readers in multisensory research think they mean.
**Suggestion**: In §4.2 add two sentences: "Each single-cue distribution already reflects that cue's reliability; under ideal (product) combination w_A = w_V = 1. The fitted exponents therefore capture extra emphasis on a cue beyond its reliability (their ratio) and over- or under-sharpening (their sum)." Use "cue emphasis" for the ratio and "integration strength" only for the sum. In §5.3, rephrase the voice-noise sentence: reliance on the face rises, as reliability weighting predicts, but the fitted exponents also shift, so the shift is not carried by the model's single-cue likelihoods alone. Report that the product rule fits people almost as well as the fitted rule (0.137 vs 0.127 JSD). That is an interesting near-ideal-observer finding for people, and it costs one sentence.
**Severity**: Major
**Confidence**: 5 — core expertise: Ernst–Banks MLE integration

### W3: A population-level pooling rule over different rater groups is not an observer's integration rule; "certainty" is agreement, not confidence
**Problem**: Each condition is voted by a different set of raters (in RAVDESS partly the same raters, see W7). The "human pooling rule" maps the *marginal* A-vote and V-vote distributions to the marginal AV-vote distribution. It cannot tell apart (a) every rater integrating both cues, (b) a mixture of raters each relying on one cue, and (c) shared response biases that differ by condition (e.g. more "Neutral" use with silent faces). Agreement among AV raters exceeding agreement in the better single-cue group is suggestive of integration at the population level, but it is not an observer-level measurement. Likewise, "people become more certain when they see the face" refers to vote entropy, i.e. inter-rater consensus, which mixes within-observer noise with between-observer differences in category criteria. On the model side, "certainty" is the entropy of a softmax distribution after temperature and bias are fitted to the human votes. That entropy reflects how informative the model's answer is about the votes, not the model's own internal confidence. The paper mentions the population caveat once (§4.2, §6), but the Introduction, §5.1 and Conclusion use observer language throughout ("people ... weigh the two cues", "how certain people are").
**Evidence Anchor**: `text: §6 "Such data reveal how certain people are and how they combine cues"`
**Why it matters**: The paper's analogue to human cue integration is valid only at the level of "a population-level mapping between per-condition vote distributions". Claims about how *people* (as observers) combine cues are not licensed by this design. The comparison remains meaningful as a benchmark, but it needs to be described as such.
**Suggestion**: Define once in §4.2: "certainty = entropy of the vote distribution (consensus among raters), or of the model's calibrated answer distribution". Replace "people weigh/integrate" with "the people-level rule weights/sharpens" in §1, §5.3, §6, Conclusion. Add one sentence on the alternative population account (a mixture of raters who each rely on one cue). The fitted averaging (linear-pool) rule in analysis_rules.md already fits people clearly worse than the log-linear rule (JSD 0.173 vs 0.127), which is evidence *against* a pure mixture account and worth reporting.
**Severity**: Major
**Confidence**: 5 — core expertise: psychophysical measurement

### W4: "Weaker integration" is entangled with calibration and sits awkwardly with the "missing gain lies in the single cues" claim
**Problem**: §5.3 states two things about the same data. On raw answers, the rule applied to the models' own A and V "reproduces their missing certainty gain ... so the gain is lost in the single-cue answers, not in the combination". After calibration, "the AV answer of every model ... is less certain than the human pooling rule predicts from the same model's single-cue answers". The raw results file shows the same direction on raw answers too (e.g. Qwen CREMA-D entropy 0.88 model vs 0.53 rule). So on raw answers the gain *share* is reproduced but entropy is not, and the two statements need reconciling. After calibration, each condition's temperature is fitted to that condition's human votes, so the calibrated AV entropy is set largely by how *discriminative* the AV answer is, not by how strongly the model internally fused the cues. "Less certain than the rule predicts" may therefore mean "the AV answer carries less information about the votes than a human-like combination of its single-cue answers would", which is the combination gap restated, not a separate integration mechanism. The sentence "behaves partly as if it had received weaker evidence" is the right psychological reading only if entropy reflects the model's internal evidence. Calibration removes exactly that.
**Evidence Anchor**: `text: §5.3 "so the gain is lost in the single-cue answers, not in the combination"`
**Why it matters**: "Weaker integration" is the paper's characterisation of the fusion-specific deficit (Contribution 2, Conclusion). As written, a reader cannot tell whether it is a property of the model's fusion or of the calibration.
**Suggestion**: Report the entropy excess on both raw and calibrated answers (one line each; numbers exist in analysis_choice_vs_certainty*.md). State that the *gain-share* count is reproduced while the *continuous* entropy excess is not, and that the two are compatible because the gain share is a thresholded count dominated by the flat single-cue answers. Replace "behaves partly as if it had received weaker evidence" with "its AV answer is flatter than its own single-cue answers would imply under the people-level rule (raw and calibrated)". Call it "under-sharpening" rather than "weaker integration", or define integration strength as w_A + w_V (see W2).
**Severity**: Major
**Confidence**: 4 — core expertise on the psychological reading; calibration mechanics are adjacent

### W5: Conflict stimuli: people's behaviour is extrapolated, not measured, and causal-inference breakdown is ignored
**Problem**: "Applied to people's votes, the rule predicts the face to win in 61–69% of pairs." That is a prediction from a rule fitted on congruent, natural clips, applied to source clips' votes. No person rated the dubbed stimuli. The human literature on incongruent emotional voice–face pairs (de Gelder & Vroomen 2000; Collignon et al. 2008) shows face dominance with cross-modal bias, but also shows that at large discrepancies observers stop fusing (causal inference: Körding et al. 2007; segregation when cues are judged to come from different sources). Dubbing a different emotional take onto the same sentence also introduces lip–voice asynchrony, because emotional speech differs in duration and rhythm. That asynchrony is a strong cue to segregation for people. So the human "face wins 61–69%" figure is a model-of-people, not people, and the true human value could be quite different. The paper's phrasing "The models thus weigh the cues as people would ... they favour the face less because they read it worse" turns this extrapolation into a behavioural comparison.
**Evidence Anchor**: `text: §5.3 "Applied to people's votes, the rule predicts the face to win in 61--69\% of pairs"`
**Why it matters**: The conflict paradigm is the classic test of weighting in the cue-integration literature. Without human data it tests only internal consistency of the model (its AV is predictable from its A, V), which is useful but is not a comparison with people.
**Suggestion**: (i) Label the human bar in Fig. 3b "rule on people's single-cue votes (no human ratings of dubbed clips)". (ii) Add one sentence noting that people may segregate rather than fuse strongly conflicting or asynchronous cues, so the rule's prediction is an upper bound on human fusion. (iii) Report the audio–video duration mismatch of dubbed pairs (or restrict to pairs within, e.g., 10% duration) to show asynchrony does not drive the model result. (iv) In §6, list "no human ratings of dubbed clips" next to "no human ratings of degraded cues" (only the latter is listed).
**Severity**: Major
**Confidence**: 5 — core expertise: audio-visual emotion conflict paradigms

### W6: Degraded-face results cannot be called a model failure without human data; humans also drift to "Neutral" with blurred faces
**Problem**: §5.3 interprets the blur result as the model "reading it as a calm face rather than as weak evidence". For human observers, reducing the visibility of facial expressions (blur, low spatial frequency, short exposure) commonly shifts responses toward the neutral category and lowers confidence. A neutral-default response bias under uncertainty is a well-known human pattern. The model's specific signature, *more confident* face answers under blur (Qwen entropy 0.72→0.47; MiniCPM-o 4.5 0.74→0.37), is the genuinely non-human-like part, since a calibrated observer should become less certain. The paper notes the absence of human ratings but still frames the Neutral drift itself as the problem.
**Evidence Anchor**: `text: §5.3 "both models increasingly judge it ``Neutral'' (Fig.~\ref{fig:tests}c), reading it as a calm face rather than as weak evidence"`
**Why it matters**: The diagnostic framework's value is that it compares with people. Where people were not measured, the claim should rest on internal-consistency criteria (confidence should fall as stimulus quality falls), not on an assumed human response.
**Suggestion**: Re-centre the paragraph on the confidence signature: "Under blur the models' face answers become *more* certain while their accuracy falls. A reliability-sensitive observer's confidence would fall. Whether people also drift towards 'Neutral' is untested." Show face-answer entropy vs blur sigma in Fig. 3c (it is in the results files), alongside or instead of the Neutral share.
**Severity**: Minor
**Confidence**: 4 — core expertise in face-emotion perception; specific human blur–Neutral rates vary by study

### W7: "Independent groups" in the Introduction contradicts the RAVDESS limitation
**Problem**: §1 says the clips "were rated by independent groups of people in three conditions". §6 says "in RAVDESS a rater could see the same recording in more than one condition". In RAVDESS, raters seeing the AV version after the A or V version carry memory of their earlier judgement. This inflates the apparent predictability of AV votes from single-cue votes and makes the human rule partly reflect consistency of responding rather than integration. For CREMA-D, the paper does not say whether the same raters contributed to several conditions (on different clips), which affects how condition-specific response biases are interpreted.
**Evidence Anchor**: `text: §6 "in RAVDESS a rater could see the same recording in more than one condition"`
**Why it matters**: The independence of the rater groups is the premise that makes the human rule a population-level analogue of integration (W3). It differs between the two datasets, which may contribute to RAVDESS's larger combination gap and its larger entropy excess.
**Suggestion**: In §3, state the rater structure per dataset in one sentence (CREMA-D: are raters disjoint per condition or only per clip?; RAVDESS: same raters across conditions, with or without order counterbalancing). Remove "independent" from §1 or qualify it. If RAVDESS order information is available, report the rule fit on AV votes given *before* the single-cue votes.
**Severity**: Minor
**Confidence**: 4 — dataset protocol details recalled, not re-verified

### W8: "Perception" names a stage the probes place after encoding: the bottleneck is closer to read-out/decision
**Problem**: The paper defines "perception" as "the whole path from one cue to the model's judgement of it, from the encoder to the answer". It then finds that "face-only votes are not decodable beyond the calibrated answer from mean-pooled vision-encoder features, but are from the final layer". It concludes "The failure thus lies at least partly after encoding, in how the language model reads out what it represents". In psychology, and in most multimodal ML, a failure where the information is represented but not reported is a decision or read-out failure, not a perceptual one. The fine-tuning fix also confirms this: LoRA on language-model layers with frozen encoders. So the title ("Diagnosing ... Perception"), the term "perception gap", and the conclusion "target perception first" point readers to the encoders, whereas the evidence points to the stage that maps single-cue representations to labels. (The vision-encoder probe is also mean-pooled, which weakens the "not decodable" claim for the encoder.)
**Evidence Anchor**: `text: §5.4 "The failure thus lies at least partly after encoding, in how the language model reads out what it represents"`
**Why it matters**: The paper's practical message is about *where to intervene*. A reader taking "perception first" literally would retrain encoders, which the paper's own evidence suggests is not where the problem is.
**Suggestion**: Rename the quantity "single-cue (judgement) gap" vs "combination gap", or keep "perception gap" but in the Conclusion write "target single-cue judgement (the read-out from representations to labels) first, fusion second". Note that the encoder probe uses mean pooling, which may understate encoder information.
**Severity**: Major
**Confidence**: 4 — core expertise on perception/decision distinction; probe details adjacent

### W9: The conclusion and the "practical remedy" overstate what the fine-tuning shows
**Problem**: (a) Table 3 shows that AV-only training reaches −1.45 on AV, equal to full training (−1.44) and to the human reference (−1.47), whereas single-cue training reaches −1.64 (63% of the AV gain). For the stated goal, human-like AV judgement, AV supervision is the more effective route in this experiment. Single-cue supervision is better only if one also wants human-like single-cue judgements, or if single-cue votes are cheaper. (b) The cost claim "Human votes on voice-only and face-only clips are far easier to collect than audio-visual ones" is asserted without support. Rating a 2–3 s voice-only clip takes about the same rater time as rating an AV clip, and covering both cues needs *two* sets of ratings per clip instead of one. Single-cue ratings may help when single-cue material is more abundant (e.g. audio-only corpora), but that is a different argument. (c) "target perception first, fusion second" rests on one model (Qwen2.5-Omni), one dataset (CREMA-D), and a reverse-direction test with one seed.
**Evidence Anchor**: `table: Table 3 — AV-only training −1.45 on AV vs single-cue training −1.64; full −1.44`
**Why it matters**: The abstract and Conclusion end on the remedy, so it is the take-home message.
**Suggestion**: Rewrite the remedy as: "single-cue human votes transfer to AV judgements and also make single-cue judgements human-like, which AV-only supervision does not; where single-cue data are more available (e.g. audio-only corpora), they are a useful source". Drop "far easier to collect" unless supported by a cost argument or citation. Qualify the Conclusion: "In the model we fine-tuned, improving single-cue judgements carried over to audio-visual ones ...".
**Severity**: Major
**Confidence**: 4 — the logic is general; the data-cost claim is outside my core field but the rater-time argument is standard

### W10: No ethics or broader-impact statement for machine emotion judgement
**Problem**: The paper motivates the work with models that "judge how a speaker feels". The data, however, are *perceived* emotions of *posed* portrayals by actors, with fixed categories. The gap between perceived expression and felt emotion is a central point in the affective-science literature (e.g. Barrett et al. 2019, "Emotional expressions reconsidered"). Aligning models with crowd votes also imports raters' biases. CREMA-D raters were a specific (US crowd) population, and rater perception of emotion is known to vary with the actor's ethnicity and gender. "None of 20 comparisons survives Holm correction" is absence of evidence with unreported power, not evidence of fairness. Emotion recognition is also a regulated use in some jurisdictions (e.g. the EU AI Act restricts it in workplaces and education). None of this is discussed.
**Evidence Anchor**: `absence: §6 Discussion and Limitations — expected an ethics/broader-impact note on felt vs perceived emotion, rater bias and deployment; checked §1, §3, §6, §7`
**Why it matters**: ICME reviewers increasingly expect this, and the paper's recommendation (train models to match crowd votes at scale) has direct social consequences.
**Suggestion**: Change "judge how a speaker feels" to "judge which emotion a speaker expresses" (§1, abstract). Add 2–3 sentences in §6: the target is perceived emotion in posed speech; matching crowd votes reproduces the crowd's biases, including demographic ones the subgroup test lacks power to rule out (give the minimum detectable difference); and deployment for inferring internal states is contested and regulated.
**Severity**: Minor
**Confidence**: 4 — adjacent field: affective science and research ethics

---

## Detailed Comments *

### Title & Abstract
- "Through Human Eyes and Ears" and "Diagnosing ... Perception" promise an observer-level comparison. The design gives a population-level one (W3), and the bottleneck it finds is in the read-out (W8). Consider "Single-cue judgement, not fusion: diagnosing audio-visual emotion judgement in omni-modal models against per-condition human votes."
- Abstract, "single-cue human votes, far easier to collect, offer a practical remedy": see W9.

### Introduction
- "people who only hear a voice are less certain than people who also see the face, and they weigh the two cues by how reliable each is". The cited works support this for individual observers in lab settings. Add "in laboratory studies" so the reader does not take it as something shown in the present data.
- "independent groups": see W7.

### Literature Review / Theoretical Framework
- The cue-combination paragraph should add causal inference (Körding et al. 2007), which is directly relevant to the conflict test (W5), and clarify the unit-exponent ideal (W2).
- The vision-language Bayesian-observer works are a good anchor. The point that "for a subjective task there is no ideal answer" is fair, but the product rule is still a meaningful normative benchmark, and it fits people almost as well as the fitted rule (analysis_rules.md). Saying so would strengthen the paper.

### Methodology / Research Design
- Floor of 1e-3 and a check at 1e-2: fine.
- The human reference from 4–9 votes is correctly described as not an upper bound. Note that H (−1.42 on CREMA-D AV) slightly exceeds the human reference (−1.44), which readers will find surprising; one clause explaining it (H uses ~20 single-cue votes, the reference ≤9 AV votes) would help.
- Calibrating per condition to human votes: necessary for the split, but see W4 for its effect on any "certainty" reading.

### Results / Findings
- §5.1, certainty paragraph: state that the AV-gain shares for the models are vote-matched (the results files say they are; the text does not). Otherwise readers will suspect a sampling artefact, since a 10-vote distribution can exceed the better cue's certainty by chance.
- §5.2 "Mostly the face" (61–69%): good, and psychologically plausible, because the face dominates for posed expressions. It could be linked to the human face-to-voice ratio of 1.5.
- §5.3: see W1, W2, W4, W5, W6.
- Fig. 3a mixes raw answers; Fig. 2 and the "weaker integration" paragraph use calibrated answers. Mark this in the caption.

### Discussion
- The limitations paragraph is honest but incomplete: add "no human ratings of dubbed clips" (W5), the population-level caveat stated as a limit on *interpretation* rather than a fact (W3), and the single-model fine-tuning.
- The data recommendation (multi-annotator, per-modality votes) is the most valuable broader implication and is well put. It could go further: per-rater IDs and *within-rater* designs (the same rater judging A, V and AV on different clips) would allow an observer-level test of integration. That is exactly what the present data cannot do, and it would directly answer W3.

### Conclusion
- "They weigh the cues as people would but integrate them more weakly": see W1, W2, W4. Suggested replacement: "Given their own single-cue answers, their audio-visual answers are about as predictable as people's, but flatter than a people-level rule predicts."
- "target perception first, fusion second": see W8 and W9.

### References
- Consider adding Körding et al. 2007 (causal inference), Alais & Burr 2004 or Ernst & Bülthoff 2004 for reliability weighting beyond the haptic–visual case, and Barrett et al. 2019 for the perceived/felt distinction. Each costs one line.

---

## Questions for Authors *

1. For each model, under which combination rule (product, averaging, more-confident-cue, face-only, fitted log-linear) is the model's AV best predicted from its own A and V, and does the human-fitted rule ever win? If not, what exactly does "weighs the cues as people would" assert?
2. Is the "weaker integration" entropy excess present on raw (uncalibrated) answers for all eight model–dataset cells, and how do you reconcile it with the statement that the rule reproduces the missing certainty gain on raw answers?
3. In CREMA-D, did individual raters contribute votes in more than one condition (on different clips)? In RAVDESS, was the order of conditions per rater recorded, and does the rule fit differ for AV votes given before vs after the single-cue votes?
4. What is the audio–video duration mismatch of the dubbed pairs, and does the conflict result hold on pairs with small mismatch?

---

## Minor Issues

### Language / Grammar
- §1: "accumulate evidence more weakly" is sequential-sampling vocabulary (drift rate), which the models' single-pass read-out does not have. Use "sharpen less".
- §5.3: "as a reliability-weighting observer would": qualify (W2).
- §6: "how certain people are" → "how much raters agree".

### Citation Format
- de Gelder & Vroomen (2000) is cited for "less certain" with voice only; that study is primarily about cross-modal bias in conflicting pairs. Cite it in §5.3 (conflict) as well, where it is most relevant.

### Figures and Tables
- Fig. 3b: label the human bar as a rule prediction, not human data (W5).
- Fig. 3c: add face-answer entropy under blur (W6).
- Table 2: one extra row or footnote with model excess under alternative rules (W1).

### Layout
- Remove the `\note` macro definition before submission (unused, but flagged as an author note in the source).

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition human distributions plus a perception/combination split in one unit is new for omni-modal models |
| Methodological Rigor (25%) | 70 | Adequate | Statistical controls strong; psychological validity of the rule and of conflict/blur comparisons weak |
| Evidence Sufficiency (25%) | 66 | Adequate | Decomposition well supported; weighting and integration claims under-supported (W1, W4, W5); fine-tuning on one model |
| Argument Coherence (15%) | 62 | Adequate | Raw vs calibrated tension (W4); "perception" vs read-out (W8); remedy vs Table 3 (W9) |
| Writing Quality (15%) | 80 | Strong | Clear and compact; terminology borrowed from psychophysics used loosely |
| Significance & Impact (optional) | 74 | Strong | Data recommendation is valuable; remedy and ethics need reframing |
| **Weighted Average** | **70** | **Major** | Core result sound; interpretive layer needs revision, which fits in 6 pages |
