# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective / Cross-disciplinary)

### Reviewer Identity *
Experimental psychologist working on multisensory cue integration and audio-visual emotion perception (unimodal/bimodal rating paradigms, conflict paradigms, Bayesian and FLMP-style integration models).

### Review Focus *
Whether it is valid to compare one model with population vote distributions that come from different raters in each condition, and what the fitted "human pooling rule" can mean psychologically. Whether the terms the paper uses (single-cue judgement, read-out, combination, conflict, certainty/agreement) match the cue-integration literature. What the dubbed and degraded stimuli can show when no humans rated them. Whether the conclusion ("limited mainly by how each cue is judged, not by how the cues are fused") and the suggested route to improvement follow from the evidence. Broader implications and ethics.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

### Confidence Score *
4 — the psychophysics, the cue-integration logic and the rating paradigms are my core expertise. My judgement of the LLM-internal analyses (probes, LoRA) uses general standards.

### Summary Assessment *
The paper scores four 7–8B omni-modal models against CREMA-D and RAVDESS vote distributions collected separately for voice-only, face-only and audio-visual presentations. It fits a log-linear "human pooling rule" to the population votes and splits the model-to-human gap on AV clips into a single-cue part (H−R) and a combination part (R−M). The single-cue part is 69–100% of the gap, mostly from the face. Dubbed-conflict and blur tests and a LoRA fine-tuning experiment are presented as further support. Using per-condition rating distributions as the reference is a good idea, and the authors are careful in many places: they calibrate before splitting, report both decomposition orders, try three combiners, and state that the dubbed-clip predictions are not measurements. From a cue-integration standpoint, however, the decomposition rests on an untested assumption. It treats the model's answer to a unimodal prompt as the cue evidence the model uses when both cues are present. Because of this, "single-cue gap" is partly fixed by definition: it absorbs prompt- and condition-specific read-out effects. Shares above 100% in Table 2 suggest this is happening. The pooling rule is fitted to mixtures of different raters, so it describes the rater population, not how a person integrates cues. Yet the text at times describes it as "how people combine the cues". Rater agreement is called "certainty". The conflict and blur tests have no human data, and the dubbed clips have unsynchronised lips, so they cannot bear on fusion in the psychological sense. The core empirical finding, that models misjudge the unimodal clips (especially faces), is solid. The causal reading ("not fusion") and the remedy need reframing and one or two added analyses that fit in 6 pages.

---

## Strengths *

### S1: The reference is the right kind of human data
Scoring models against vote distributions per presentation condition, rather than against one majority label, uses exactly the structure that the unimodal/bimodal rating paradigm was designed to expose. The paper also uses a proper scoring rule in a single interpretable unit (bits per vote), bracketed by base rates and a leave-one-rater-out human reference. This makes the per-condition comparisons in Table 1 meaningful and reusable.
**Evidence Anchor**: `equation: Eq. (1) and §4.1 — log-likelihood of votes in bits per vote, with base-rate and human-reference anchors`

### S2: Careful about confounds that would trivially favour the main claim
Pooling two over-confident distributions would inflate the single-cue gap. The authors see this and calibrate all three conditions before splitting, recalibrate R after pooling, and give vote-like inputs to the rule. They also report the Shapley average of both decomposition orders, and they show that more flexible combiners shrink the single-cue share on RAVDESS (to 69–77%) instead of hiding it.
**Evidence Anchor**: `table: Table 2 — rows "network, 16 units" (69–77% RAVDESS), "R recalibrated after pooling", "vote-like inputs to the rule"`

### S3: Plain statements about what the unrated stimuli can and cannot show
The paper says outright that the 61–69% human face-win rate on dubbed clips is a rule prediction, not a measurement. It also says it cannot tell whether people would drift to "Neutral" under blur. It names population-level pooling and cross-condition rater overlap in RAVDESS as limitations. This is better practice than in most model-vs-human emotion work.
**Evidence Anchor**: `text: §5.3 p. 4 "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement."`

### S4: Conflict analysis rules out a fusion-only account of the low face-win rate
Even a policy of always following the face-only answer would let the face win in only 18–42% of pairs. This upper bound is a simple and convincing way to show that the models' face-only judgements, not their weighting, limit how often the face's emotion wins. It is the most psychologically informative result in §5.3.
**Evidence Anchor**: `text: §5.3 p. 4 "even always following its own face-only answer would let the face win in only 18–42% of pairs"`

### S5: Controlled fine-tuning with appropriate controls
The LoRA experiment holds out actors and includes a shuffled-target control and a majority-label comparison. The cross-condition transfer result (AV-only training improves voice-only and face-only answers by 84%/70% of direct training) fits a shared single-cue judgement stage.
**Evidence Anchor**: `table: Table 3 — "shuffled targets (control)" −2.34 AV vs. "Trained on AV only" A/V −1.73/−1.87`

---

## Weaknesses *

### W1: The unimodal-prompt answer is assumed to be the cue evidence the model uses under AV input; the decomposition cannot test this, and the data hint that it fails
**Problem**: In human cue integration, unimodal conditions estimate each cue's likelihood under the assumption that the sensory evidence for a cue is the same whether or not the other cue is present. That assumption is defensible for a fixed perceptual system. For an LLM, the voice-only condition differs from the AV condition in the input stream, the prompt wording ("Listen to this audio clip…") and the answer context. Any distortion specific to the unimodal prompt (for example, Baichuan answering "Neutral" to nearly all CREMA-D voice-only clips) is therefore counted as "single-cue gap", even if the model uses the voice correctly when it also sees the face. Single-cue shares above 100% (cue-first 94–105% on RAVDESS; vote-like inputs 103–118%) imply negative combination gaps: M beats the human rule applied to the model's own unimodal answers. That pattern is what one expects if the unimodal answers understate the cue evidence available under AV input. The authors themselves say the single-cue gap "covers the whole path … to the answer". So the headline partly restates Table 1's A and V columns rather than separating perception from fusion.
**Evidence Anchor**: `table: Table 2 — "cue-first order only" 94–105% (RAVDESS) and "vote-like inputs to the rule" 103–118% (CREMA-D)`
**Why it matters**: The paper's main causal claim ("limited mainly by how each cue is judged, not by how the cues are fused") depends on R being a faithful proxy for what enters fusion. If it is not, part of what is called single-cue gap is condition-specific read-out, and the remedy may differ.
**Suggestion**: (a) Rename the quantity to state what it measures: the "unimodal-response gap", i.e., the gap to people that remains when the model's unimodal answers are pooled like people's. Say in the abstract that it includes prompt and answer-format effects. (b) Add a within-AV probe of per-cue evidence that needs no unimodal prompt: query the AV clip with a neutral, condition-agnostic prompt for A and V clips, or ask under AV input "what emotion does the voice express?" and "…the face?" (the standard selective-attention instruction from de Gelder & Vroomen-style paradigms). Report the split with these per-cue answers on a 600-clip subset. (c) Report per-model combination gaps with their sign, and discuss negative values explicitly. This fits in one table row and a paragraph.
**Severity**: Major
**Confidence**: 4 — core expertise: unimodal/bimodal paradigm logic; adjacent for LLM prompting

### W2: The population-level pooling rule is described as how people integrate cues, which it cannot be
**Problem**: The A, V and AV distributions come from largely different raters. A vote distribution of, say, 60/40 can mean each rater is uncertain, or that 60% of raters are confident of one emotion and 40% of another. Log-linear pooling of two mixtures is not the mixture of individual log-linear integrations: the product of mixtures differs from the mixture of products. Eq. (2) therefore describes a statistical mapping between population histograms. It is not an integration rule for any observer. §4.2 says so correctly, but §5.2 and §6 then read the rule psychologically ("part of how people combine the cues is not log-linear"; "how they combine cues"). The face-to-voice weight ratio of 1.5 is likewise interpreted as people's cue weighting. With these data it also reflects between-rater heterogeneity and differences between the rater pools of each condition.
**Evidence Anchor**: `text: §5.2 p. 3 "part of how people combine the cues is not log-linear, and the models do not reproduce it"`
**Why it matters**: The "combination gap" is defined relative to this rule. If the rule is a population-histogram mapping, then the combination gap measures distance from that mapping, not from human integration. Readers from psychology will read "combination" as integration in the observer.
**Suggestion**: Use consistent wording throughout, e.g., "population pooling map" instead of "how people combine", and drop the psychological reading of the 1.5 weight ratio, or qualify it in one sentence. Where CREMA-D allows it, check robustness by restricting to rater subsets that saw a clip in only one condition (or report the proportion of overlap). If the per-rater IDs support it, fit the rule using only raters who contributed to all three conditions across clips. State in §4.2 that model outputs are compared with a population distribution, so the model is scored as a "population simulator", not as an observer.
**Severity**: Major
**Confidence**: 5 — core expertise: aggregate vs. individual integration models

### W3: "Certainty" and "certainty gain" conflate rater agreement with observer certainty, and the human-vs-model comparison is noise-asymmetric
**Problem**: §5.1 and Fig. 4a compare "share of clips more certain with both cues than with the better one alone": 0.36 for people against 0.03–0.22 for models. For people, "certainty" is agreement among about 10 raters (a different set per condition). That is a noisy sample, and the noise alone will make AV look "more certain" than the better single cue on some clips by chance. Model distributions are deterministic. The metric is also not defined (entropy? maximum probability?), and Fig. 4a uses raw, over-confident model answers, whereas the decomposition uses calibrated ones. In the integration literature, a bimodal gain means reduced variance or increased precision within an observer. Between-rater agreement is a different construct.
**Evidence Anchor**: `figure: Fig. 4a — "share of clips more certain with both cues", people 0.36 vs. models 0.03–0.22, raw answers`
**Why it matters**: The certainty-gain finding is one of the paper's clearest "models differ from people" results. Sec. 5.3 also uses it to argue that the missing gain is lost in single-cue answers. Without a sampling-matched comparison, the size of the human gain is unknown.
**Suggestion**: Define the certainty measure. Compute the human gain with a sampling null: resample each condition's votes from a common distribution with the observed counts, or split-half the raters. Then compare it with model answers sampled to each clip's vote count, as was already done for the split ("vote-like inputs"). Call it "agreement gain" for people. One sentence and updated bars in Fig. 4a suffice.
**Severity**: Major
**Confidence**: 4 — core expertise: rating-paradigm statistics

### W4: The dubbed and blurred stimuli cannot support claims about fusion as people do it
**Problem**: (i) The dubbed clips put a voice onto a face without lip resynchronisation. People would detect the temporal and visemic mismatch. In the causal-inference view of multisensory perception, detected incongruence lowers the probability of a common cause, and integration drops. So a rule fitted to congruent clips is the wrong prediction for people on these stimuli, and the 61–69% human face-win "prediction" is an extrapolation of unknown validity. (ii) The paper itself reports that the conflict test "cannot single out a combination rule": six rules, including each model's own, name the model's top emotion in 64–97% of pairs. A test that cannot discriminate between combination rules cannot show that "what is specific to fusion is small". It only shows that fusion is not identifiable here. (iii) For blur, the result runs against the paper's own classification. A reliability-sensitive integrator should down-weight a degraded face. MiniCPM-o 4.5's face answers become *more* certain under blur, and its AV answer "does not shift towards the voice". In Bayesian cue-integration terms, this is a failure to represent cue reliability, which concerns how cues are weighted. The paper files it as a single-cue failure.
**Evidence Anchor**: `text: §5.3 p. 4 "The test cannot single out a combination rule"`
**Why it matters**: §5.3 is presented as converging evidence for the "fusion is small" conclusion (Contribution 2). Without human ratings, and with incongruent asynchronous stimuli, it can show internal consistency of the models but not distance from people's fusion.
**Suggestion**: Reframe §5.3 as tests of the models' *internal* consistency (does each model's AV answer follow from its own unimodal answers?). Remove the human-rule bars from Fig. 4b, or move them to the text with an explicit "extrapolated, incongruent stimuli" caveat. Cite the conflict literature, which has human data on incongruent emotional voice–face pairs (e.g., de Gelder & Vroomen 2000 [4], already cited; Massaro & Egan [7]), and note that those used synchronised or still faces. For blur, state that the result shows a failure to track reliability and that this bears on weighting. Ideally, collect a small human rating set on, e.g., 100 dubbed and 100 blurred clips (online, around 10 raters each). This is cheap and would turn §5.3 from prediction into measurement.
**Severity**: Major
**Confidence**: 5 — core expertise: conflict paradigms and causal-inference models

### W5: "Read-out" localisation rests on a weak encoder baseline and an overloaded term
**Problem**: "Read-out" means two things in the paper: in §3, reading option-letter probabilities at the first answer token; in §5.4 and §6, "how the language model reads out what it represents". The localisation evidence is that face-only votes are not decodable from *mean-pooled* vision-encoder features but are decodable from the final LLM layer. Mean pooling over frames discards temporal dynamics that matter for dynamic facial expression. The final layer has had the whole LLM stack to aggregate across frames. The comparison therefore confounds the processing stage with the capacity of the aggregation step. In addition, the probes predict AV votes from the AV final layer (as described), which does not localise a *single-cue* deficit.
**Evidence Anchor**: `text: §5.4 p. 5 "face-only votes are not decodable beyond the calibrated answer from mean-pooled vision-encoder features (a simple probe)"`
**Why it matters**: The abstract and Discussion say the failure lies "mainly in how the language model reads out", and the coordinator-level message of the paper hinges on this. In cognitive science, "read-out" means decoding a decision from a represented population code. The claim here is at most that the information is linearly available at the final layer but not expressed in the answer token distribution.
**Suggestion**: Use one term ("answer extraction" for §3; "decoding gap" or "expression gap" for §5.4). Add a stronger encoder probe, such as attention pooling or a per-frame probe followed by max/mean of logits, or concatenate a few temporal statistics. If face-only votes still are not decodable from the encoder, the claim stands. Otherwise soften it to "the information is linearly present in the final layer but not expressed in the answer". Report probes per condition (A-only input → A votes, V-only input → V votes) to tie the probe to the single-cue gap.
**Severity**: Major
**Confidence**: 3 — adjacent field: probing methodology judged by general standards

### W6: The suggested route to improvement may be dataset adaptation rather than better cue judgement
**Problem**: The remedy tested is LoRA on CREMA-D vote distributions, evaluated on held-out CREMA-D actors who speak the same 12 sentences with the same posed-emotion protocol and the same rater pool. Gains of 0.4 bits can come from learning this dataset's label usage and rater conventions, for example how CREMA-D raters use "Neutral" or how these actors pose anger. That is distinct from "repairing single-cue judgement" in any general sense. That AV-only training transfers to A and V clips also fits a shared dataset-specific response mapping. AV-trained adapters beat the human reference (−1.44 vs. −1.47), but the human reference is noisy (5–11 other raters), so this shows only that a smoothed population predictor can outperform a small-sample one.
**Evidence Anchor**: `text: §6 p. 6 "Supervision with human vote distributions repairs the shared single-cue judgement whether it comes from voice-only, face-only or audio-visual clips"`
**Why it matters**: The conclusion tells model builders where to invest ("how each cue is judged first and fusion second"). If the gain is dataset adaptation, the practical recommendation does not follow.
**Suggestion**: Add a cross-dataset test with the existing adapters: train on CREMA-D, evaluate on RAVDESS, mapping the six shared emotions. Report the single-cue/combination split there. This fits in one row of Table 3. Also remove the "beats the human reference" phrasing or qualify it with the reference's noise.
**Severity**: Major
**Confidence**: 4 — core expertise: generalisation across posed emotion corpora

### W7: Posed, prototypical stimuli limit the face-dominance and "single-cue first" conclusions
**Problem**: Both datasets use actors posing prototypical emotions on fixed neutral sentences. Posed faces are known to be clearer than posed voices, which favours face dominance in people. Spontaneous expressions are subtler and more often incongruent across channels, so the human pooling weights and the relative role of fusion could differ substantially. The Limitations section mentions this for the face share but not for the main single-cue vs. combination conclusion. In naturalistic settings, voice–face integration is where most of the ambiguity is resolved.
**Evidence Anchor**: `text: §6 p. 6 "Both datasets show actors portraying emotions in a few fixed English sentences, and the face's share of the gap may depend on this."`
**Why it matters**: The title and conclusion state a general claim about "human-like audio-visual emotion judgement".
**Suggestion**: Extend the limitation to the main claim and scope the conclusion to "posed, congruent, acted stimuli". Name a corpus with per-modality ratings of spontaneous speech as the needed test. If none exists, say that, as part of the call to benchmark builders in §6.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W8: Ethics coverage is thin for manipulated likenesses and for rater populations
**Problem**: The paper creates dubbed audio-visual composites of identifiable actors (voice of one emotion on another face) and blurred faces. It does not discuss whether the dataset licences and the original consent cover such manipulations and their redistribution with released per-clip outputs. RAVDESS is CC BY-NC-SA, so derivatives must be shared alike and remain non-commercial. Rater demographics, culture and language are not described, although the paper's target is "people". The authors fit models to those raters' biases and recommend this as the route to improvement.
**Evidence Anchor**: `absence: §3 Reproducibility and §6 Discussion — expected a statement on consent/licence for manipulated actor likenesses and on rater demographics; checked §3, §5.3, §6`
**Why it matters**: Manipulating identifiable faces and voices is sensitive. "Human-like" here means "like a specific crowd-sourced US population".
**Suggestion**: Add two sentences: one on licence/consent compliance for dubbed/blurred derivatives (and that they will not be redistributed, or will be under the same licence), and one describing the rater pools and the cultural scope of "people".
**Severity**: Minor
**Confidence**: 4 — core expertise: research ethics in emotion-perception studies

---

## Detailed Comments *

### Title & Abstract
- "Through Human Eyes and Ears" suggests human perception is modelled. The paper models population vote histograms. Consider a title such as "Diagnosing … against per-modality human vote distributions".
- The abstract's final sentence ("limited mainly by how each cue is judged, not by how the cues are fused") is stronger than the evidence (W1, W4). A scoped version would be: "most of the gap appears already in the models' unimodal answers".

### Introduction
- Lines 22–25 say listeners "weigh the two cues by how reliable each is". Lines 166–168 then say the fitted weights are "not reliability weighting". Reconcile these, e.g., "reliability is carried by each distribution's sharpness; the weights capture residual population-level emphasis".
- The question "judging each cue, or combining the two?" is well posed. Making it answerable requires that the unimodal answer be the cue's contribution to fusion (W1). State that assumption here.

### Literature Review / Theoretical Framework
- The log-linear pool as a generalised FLMP with per-cue exponents is a fair description. Note, though, that FLMP was fitted to individual participants' response proportions in factorial designs, not to cross-rater histograms.
- Missing: the causal-inference account of multisensory integration (e.g., Körding et al., 2007), which is directly relevant to the dubbed stimuli (W4). Also missing is the evidence that facial configurations are not reliable indicators of felt emotion (e.g., Barrett et al., 2019), which would support the "perceived, not felt" sentence.

### Methodology / Research Design
- Eq. (2): state the fitting loss (vote-weighted cross-entropy?) and whether b is per emotion. Report the fitted wA, wV for people and models in a small table or footnote, together with whether wA+wV exceeds 1. Values above 1 imply sharpening, which bears directly on the "certainty gain" discussion.
- The rater-assignment protocol matters for W2. In CREMA-D, how many raters contributed to more than one condition of the same clip? In RAVDESS, how often was the same recording seen twice? Memory or carry-over in RAVDESS could inflate apparent AV "integration" in people.
- CREMA-D also collected intensity ratings. Intensity could separate "misread category" from "under-read intensity" (the Neutral collapse), which is useful for the face story.

### Results / Findings
- §5.1: "they gain certainty … on only 2–22% of clips" — see W3. The 2–22% range is also not matched to Fig. 4a (0.03–0.22, three models only).
- §5.2 "Strong emotions, clear clips": the observation that the gap persists on high-agreement clips is important. Give the number of such clips and the definition of "nearly agree".
- §5.3: The JSD "within 0.02 bits" for unaltered clips is the most relevant evidence for "the model combines like the population rule". Give the absolute JSD values for both people and models.

### Discussion
- The recommendation to release per-modality vote distributions is valuable and the most durable contribution. I would make it more prominent.
- "combining the conditions also removes the small fusion remainder" — a negative cue-first combination gap after AV training means the model's AV now beats the human rule on its own cues. That outcome is equally consistent with the rule being a poor reference (W2) and does not show that fusion was repaired.

### Conclusion
- Over-infers in the ways noted in W1, W4 and W6. Scope to the tested models, posed stimuli and the population-level reference.

### References
- Several 2026 arXiv references ([15]–[19], [22], [23]) are central to positioning. Peer-reviewed cue-integration sources (causal inference, Ernst & Banks is present) would strengthen the psychological framing.

---

## Questions for Authors *

1. Under AV input, if you ask each model what the voice expresses and what the face expresses (or query with condition-neutral wording), do these per-cue answers differ from the voice-only and face-only answers? If you redo the split with them, how much of the single-cue share remains?
2. For the people's "certainty gain" (0.36), what is the value expected from sampling noise alone with ~10 different raters per condition? And what certainty measure is used?
3. Do the CREMA-D-trained adapters reduce the single-cue gap on RAVDESS (shared emotions), and by how much compared with CREMA-D test actors?
4. What are the fitted wA, wV (and their sum) for people and for each model? Do they change if the rule is fitted only on clips without cross-condition rater overlap?

---

## Minor Issues

### Language / Grammar
- p. 1 l. 41–42: "Sec. 5.4 locates the failure on this path mainly in the read-out" — "read-out" is undefined at this point and differs from §3's use (W5).
- p. 4 l. 259–260: "Fig. 4 uses the models' raw answers" — say why raw rather than calibrated, given the calibration argument in §4.2.

### Citation Format
- [16] "B. Nuchged" and several 2026 arXiv IDs: verify author names and identifiers.

### Figures and Tables
- Fig. 4b shows only two models on CREMA-D. Give RAVDESS numbers in a compact form rather than only "in the text".
- Fig. 2c: label the x-axis "face share of single-cue gap" and add a 50% reference annotation.
- Table 1: the "Accuracy" subheading mixes "agreement" and "accuracy". Pick one term.

### Layout
- Fig. 1's "human pooling rule" box for R could read "same human rule" to stress that only the inputs differ.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 74 | Strong | Per-condition human distributions as a reference for omni-modal models is new and useful |
| Methodological Rigor (25%) | 60 | Adequate | Good calibration and robustness work; core identification assumption (W1) and population-level rule (W2) unaddressed |
| Evidence Sufficiency (25%) | 60 | Adequate | Unimodal misreading well shown; "not fusion" and remedy under-supported (W4, W6) |
| Argument Coherence (15%) | 64 | Adequate | Terms (read-out, certainty, combination) shift meaning; conclusions stronger than §4.2's own caveats |
| Writing Quality (15%) | 76 | Strong | Dense but clear; honest caveats |
| Literature Integration (optional) | 62 | Adequate | Missing causal-inference account and conflict-paradigm data |
| Significance & Impact (optional) | 70 | Strong | Call for per-modality vote releases is valuable for the field |
| **Weighted Average** | 65.6 | **Major** | |
