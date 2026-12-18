# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Open Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 4 review (PDF only)

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective / Cross-disciplinary)

### Reviewer Identity *
Experimental psychologist working on multisensory cue integration and audio-visual emotion perception (incongruent face-voice paradigms, reliability weighting, FLMP versus weighted-averaging models, between- vs within-subject designs).

### Review Focus *
Whether comparing one model with population-level vote distributions from different raters per condition is valid, and what the fitted "human pooling rule" can mean psychologically. Whether the terms single-cue judgement, read-out, combination and conflict are used as the cue-integration literature uses them. What dubbed and degraded stimuli without human ratings can show. Whether the headline conclusions follow: the voice is lost at read-out, the face is missing before it, fusion is small, and the route to improvement is to fix single-cue judgement first. Broader implications and ethics.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

### Confidence Score *
4 — Mostly within my expertise (human cue integration, AV emotion perception). Less certain on details of LLM probing and LoRA training.

### Summary Assessment *
The paper scores four open 7–8B omni-modal models against human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS clips. It fits a log-linear pooling rule to people's A and V votes and splits the AV gap (in bits per vote) into a single-cue part and a combination part. It reports that the single-cue part dominates (69–100%), comes mostly from the face, and is what LoRA fine-tuning on human votes repairs. From a cue-integration standpoint, this is one of the more careful uses of per-condition human ratings I have seen in the ML literature. The authors explicitly state that the pooling rule describes a population, not an observer, and that the dubbed-clip human value is a prediction. The decomposition is also checked under several combiners, both orders and several calibrations. The decomposition result itself is well supported. My concerns are with the mechanistic and prescriptive conclusions built on it. (i) "The face is missing before the read-out" rests on a null from mean-pooled linear probes. Fine-tuning only the language layers, with the encoders frozen, still improves face-only judgement by about 0.21 bits, which sits uneasily with that claim. (ii) Population-level quantities (the pooling rule, the "certainty gain") are compared with one model's answer distribution as if both were observer-level quantities. (iii) The route to improvement is drawn from one model, one dataset, and raters and sentences shared between training and test. The core diagnostic survives, but the read-out localisation and the remedy claim need re-analysis or clearly weaker wording. Hence Major Revision.

---

## Strengths *

### S1: Distributional, per-condition scoring with explicit human and chance anchors
Scoring the model by the log-likelihood of the human votes in each presentation condition matches how perception researchers think about subjective categorisation. Framing it with both base rates and a leave-one-rater-out human reference (explicitly "not an upper bound") lets readers see how large the gaps are. Replacing one majority label with per-condition distributions is the main methodological contribution, and it carries over to other datasets.
**Evidence Anchor**: `text: §4.1, lines 160–165 "the human reference is a noisy estimate, not an upper bound"`

### S2: Correct psychological reading of the pooling weights
The authors avoid a common error. They state that, because different raters voted in each condition, the rule describes the rater population. They also state that its weights are not reliability weights, because each cue's reliability is already expressed in its distribution. This matches the FLMP view, in which a weight of 1 is already the "optimal" product, and is more careful than much prior work.
**Evidence Anchor**: `text: §4.2, lines 172–176 "this human pooling rule describes the rater population, not a single observer"`

### S3: Rule-independent argument for the conflict result
The bound that "even always following its own face-only answer would let the face win in only 18–42% of pairs" makes the claim that the models favour the face less because they read it worse independent of any assumed human rule and of the missing human ratings. This is the right logic for an incongruence paradigm without human data.
**Evidence Anchor**: `text: §5.3, lines 286–290 "even always following its own face-only answer would let the face win in only 18–42% of pairs"`

### S4: Breadth of robustness checks on the decomposition
The single-cue share was checked under both split orders, two more flexible combiners (per-emotion weights and a 16-unit network), vote-like inputs, temperature-only calibration, recalibration of R, sampled answers, option orders and a 6 fps input. Taken together, the checks make the qualitative claim (single-cue part > combination part) hard to explain away as an artefact of the log-linear rule.
**Evidence Anchor**: `table: Table 2 — single-cue share 69–100% across combiners, orders and calibrations`

### S5: Condition-transfer test of the fine-tuning
An adapter trained only on AV clips improves voice-only and face-only answers (84% and 70% of the direct-training gains). Together with the shuffled-target control and the comparison with majority labels, this is a meaningful test that the shared component being repaired is common to all conditions.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only" A −1.73, V −1.87 vs. zero-shot −2.04, −2.02`

---

## Weaknesses *

### W1: "Face information is missing before the read-out" rests on a null result and conflicts with the fine-tuning gain on the face
**Problem**: The face localisation is inferred because (a) a linear probe on the final-layer state at the answer position adds little (−0.15 to 0.23 bits), and (b) linear probes on *mean-pooled* vision-encoder features do no better than the answer. Mean pooling over 1–2 fps frames discards exactly the temporal dynamics of facial expression (onset, apex) that human observers use. A null from a linear probe on such features does not show that the information is absent from the encoder output. Section 5.4 also reports that LoRA on the *language-model layers only, encoders frozen*, raises face-only log-likelihood from −2.02 to −1.81 (Table 3). If the face information were missing before the read-out, a language-side adapter could not recover about 0.21 bits of clip-specific face information beyond calibration. The two findings need to be reconciled. Either the information is present in the encoder tokens but not linearly decodable after mean pooling, or the gain is not face information (see W5).
**Evidence Anchor**: `text: §5.4, lines 313–316 "mean-pooled vision-encoder features do no better than the answer: the face information is missing before the read-out"`
**Why it matters**: The voice/face dissociation ("lost at read-out" vs. "missing before it") is repeated in the Introduction (lines 41–43, 53–55), the Discussion (lines 348–349) and the Conclusion (lines 384–385), and it is what tells practitioners whether to fix encoders or decoders. As stated, it is stronger than the evidence.
**Suggestion**: Within the page budget: (1) Probe per-frame or per-token vision features, e.g. attention pooling or max over frames, not only the mean. (2) Add a positive control: a probe on an off-the-shelf facial-expression encoder applied to the *same* sampled frames, which shows whether the 1–2 fps frames carry the information at all. (3) Report the final-layer probe for the fine-tuned model as well. If these remain null, keep the claim but word it as "not linearly decodable from pooled encoder features" and explain the LoRA face gain. Otherwise revise the dissociation throughout. This can replace a sentence or two in §5.4 plus one table row.
**Severity**: Major
**Confidence**: 4 — adjacent field (representational read-out logic is shared with neuroscience decoding; LLM specifics less so)

### W2: A population-level pooling rule is used as "how people combine", and is applied to a single system's uncertainty
**Problem**: The rule maps the population's A vote distribution and V vote distribution, from different raters, onto the population's AV vote distribution. If raters are heterogeneous (some follow the face, some the voice, or individual raters each integrate log-linearly with different weights), the AV population distribution is a *mixture* of individual outcomes. A log-linear pool of the marginals does not in general equal the mixture of individual log-linear pools. The fitted rule therefore mixes integration within observers with heterogeneity between observers, and the paper's own finding that a network beats the log-linear rule by about 0.05 bits (about 0.3 bits of single-cue share on RAVDESS) is consistent with that. The model's p_A and p_V, by contrast, are one system's answer probabilities. Applying a rule fitted to between-rater spread to one system's uncertainty (R) is not "combining them as people do" (lines 38–39) in any observer-level sense. Calibration and the vote-like-input check (shares of 103–118%) help but do not settle this.
**Evidence Anchor**: `text: §1, lines 37–39 "A pooling rule fitted to people then lets us ask what a model would answer if it judged each cue as it does but combined them as people do"`
**Why it matters**: The combination gap is defined relative to this rule. Its psychological meaning, and the claim that fusion is "small", depend on whether the rule is an integration rule or a description of population mixing. Readers from the cue-integration field will read "combined as people do" as an observer-level claim.
**Suggestion**: (1) Fit a linear opinion pool (a mixture of p_A and p_V, the classic "switching" or probability-matching alternative to integration) next to the log-linear pool and report which fits people's AV votes better. This one row in Table 2 directly tests integration against population mixing, and its result should be stated. (2) Report the fitted w_A, w_V (see W8). (3) Reword lines 37–39, 51–52 and 390–391 as "combined them with the population-level mapping that relates people's A and V votes to their AV votes".
**Severity**: Major
**Confidence**: 5 — core expertise: cue integration models and aggregation

### W3: The "certainty gain" compares population agreement with model confidence
**Problem**: Fig. 4a states that people have an AV certainty gain (0.36 of clips) that the models lack. For people, "more certain" can only mean that the AV vote distribution is more peaked, i.e. raters *agree* more, because each condition has different raters. For a model it is the peakedness of one softmax. These are different quantities. Plug-in entropy (or peakedness) estimated from 6–12 votes is also biased by the number of votes, which differs between clips and conditions, and the paper does not say how it handles this. The Introduction makes the same slip: "people who only hear a voice are less certain than people who also see the face".
**Evidence Anchor**: `figure: Fig. 4a — "share of clips more certain with both cues", people 0.36 vs. models 0.06–0.22`
**Why it matters**: This is offered as evidence that the human rule "reproduces their missing certainty gain", one of the supports for the claim that the models' combination follows their own cues.
**Suggestion**: Call it "agreement" for people, state how it is computed, and compute it on vote-matched subsamples (equal n per condition) or with a bias-corrected entropy. Compare it with model answers sampled to the same n (the vote-like inputs already used in Table 2). One sentence and a footnote fit.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W4: The dubbed "conflict" stimuli are an extrapolation that human cue-integration theory predicts may break
**Problem**: The pooling rule is fitted only on congruent clips. Applying it to dubbed pairs, where the lips are not re-synchronised, extrapolates outside the fitted range. Causal-inference accounts of multisensory perception (e.g., Körding et al., 2007) predict that observers who detect a mismatch in timing or articulation may treat the cues as separate sources and stop integrating. The face-win rate people would give could then differ markedly from 61–69%. The paper correctly calls 61–69% a prediction, but Fig. 4b puts it as a blue bar next to measured model bars, which visually invites a human–model comparison. "Conflict" in this literature also usually means incongruent but synchronous, natural-looking stimuli (e.g., de Gelder & Vroomen [4]), which is not what was built here.
**Evidence Anchor**: `text: §5.3, lines 275–277 "the voice starts with the video and is cut or padded to its length, without re-synchronising the lips"`
**Why it matters**: The paper's own logic means the conflict test supports only a within-model claim ("AV answers follow largely from the single-cue answers"). It says nothing about divergence from people. Readers may take the opposite message from Fig. 4b.
**Suggestion**: Draw the human-rule bar in Fig. 4b differently (hatched or outlined, labelled "rule extrapolation, not measured"). In §5.3, state that the rule was fitted on congruent clips and that desynchronised lips may change human integration. Call the stimuli "dubbed incongruent clips". Cite the published human incongruent-AV emotion data [4], [5] for the qualitative direction (face dominance under incongruence) rather than relying on the rule.
**Severity**: Minor
**Confidence**: 5 — core expertise: incongruent AV emotion paradigms

### W5: The prescribed route to improvement goes beyond the evidence
**Problem**: The Discussion and Conclusion say that progress "should target how each cue is judged first and fusion second". The evidence for this is one model, one dataset and one training scheme. That scheme adapts only the language layers, the very component the paper says is *not* where the face fails (W1). Training and test share CREMA-D's 12 sentences and its crowd raters. The authors acknowledge that part of the gain may be rater label conventions (lines 372–374). Calibration absorbs per-emotion priors, but it does not absorb clip-type conventions of this rater pool (e.g., how these raters label a given actor's "disgust" face). The test that would separate "better cue judgement" from "learned CREMA-D conventions" is transfer to a dataset with different raters, and it is not reported.
**Evidence Anchor**: `text: §7, lines 390–391 "progress towards human-like audio-visual emotion judgement should target how each cue is judged first and fusion second"`
**Why it matters**: Contribution (3) and the take-home message for practitioners rest on this. The diagnostic ordering (single-cue > combination) is supported. The claim that this ordering tells you what to train first, and that LM-side fine-tuning fixes it, is not.
**Suggestion**: Add one row: the CREMA-D-trained adapter evaluated zero-shot (after the same calibration) on RAVDESS A/V/AV, using the decomposition already in place. RAVDESS has different raters, sentences and actors. If the single-cue gap still shrinks there, the remedy claim is much stronger. If not, word the conclusion as "within-dataset fine-tuning on human votes reduces mainly the single-cue gap". Also state that whether encoder-side training is needed for the face was not tested.
**Severity**: Major
**Confidence**: 4 — methodological logic is core expertise; LoRA specifics adjacent

### W6: Degraded-cue results without human baselines cannot be read as departures from people, and the voice-noise result is not shown
**Problem**: A blurred face drifting to "Neutral" is what one would expect from human observers too: degraded facial evidence lowers categorisation confidence and shifts responses to the neutral or default category. The paper admits it cannot tell. It then calls the drift "a change in single-cue judgement, which reweighting can only partly offset". That is true by construction and gives no human comparison. The opposite manipulation, where voice noise makes the models "rely more on the face", is the textbook signature of reliability weighting. It is a *human-like* behaviour, yet it is stated without numbers or a figure and is not discussed as such.
**Evidence Anchor**: `text: §5.3, lines 296–297 "Noise in the voice makes the models rely more on the face"`
**Why it matters**: This evidence speaks against a purely "non-human fusion" story and supports the paper's thesis (fusion is not the main problem). Not reporting it under-uses the paper's best evidence on fusion, while the blur result uses space without diagnostic value.
**Suggestion**: Report the voice-noise result quantitatively (one sentence: face-win rate or face-weight change against SNR) and frame it as qualitative reliability weighting. Shorten the blur paragraph to the observation alone, or drop panel 4c in favour of a voice-noise panel.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W7: Fitted pooling weights are never reported
**Problem**: Line 237 states that the human rule "weighs the face more than the voice", but w_A, w_V and their intervals are not given for either dataset or combiner. With reliability already in the distributions (W2/S2), weights different from 1 are the psychologically informative part. For example, w_V > 1 would indicate visual dominance beyond reliability, and w_A + w_V > 1 super-additive sharpening. The face-share analysis also depends on these weights (54–63% with a shared weight).
**Evidence Anchor**: `absence: §4.2 and §5.2 — expected numeric w_A, w_V of the human pooling rule per dataset; checked §4.2, §5.2, Table 2, Fig. 2 caption`
**Why it matters**: Without them, readers cannot relate the population rule to known human results (visual dominance in AV emotion [4], [5], [7]) or judge how far R depends on extreme weights.
**Suggestion**: Add w_A, w_V (with bootstrap intervals) for both datasets to Table 2's first row or the text, plus the model-fitted rule weights used for H′.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W8: Terminology partly departs from cue-integration usage
**Problem**: (a) The Introduction says listeners "weigh the two cues by how reliable each is" [4], [5], but §4.2 correctly says the fitted weights are not reliability weights. The reader gets two framings. (b) "Single-cue judgement" covers encoding *and* decision (lines 39–41), whereas in psychophysics "unimodal estimate" and "decision/read-out" are kept separate. The paper then uses "read-out" for one sub-stage, so "the single-cue gap" and "the read-out" are not at the same level. (c) "Conflict" (see W4). (d) "Certainty" for population agreement (see W3). (e) Line 110 says the log-linear pool follows "for Gaussian likelihoods". Gaussian likelihoods belong to continuous estimation (Ernst & Banks [24]), while this is a categorical task. The log-linear pool is better motivated directly as a weighted FLMP.
**Evidence Anchor**: `text: §1, lines 24–25 "they weigh the two cues by how reliable each is"`
**Why it matters**: The paper explicitly adapts human cue-integration analysis (contribution 4), so its vocabulary should match the field it borrows from. Otherwise psychologists will misread the claims.
**Suggestion**: Add a two-line terminology box or footnote: single-cue judgement = encoding + read-out of one cue, read-out = mapping from the final state to the answer, combination = the mapping from the two single-cue distributions to the AV distribution, incongruent = dubbed. Align line 24 with §4.2 and replace the Gaussian motivation with a weighted-FLMP one.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W9: The ethics and broader-implications paragraph is thin for a paper that trains models to imitate raters
**Problem**: The paper states that vote distributions describe perceived emotion and carry rater biases, and it cites the EU AI Act. It does not say who the raters were (CREMA-D crowd raters, RAVDESS raters) or report whether the gap differs across actor demographic groups. Both datasets also use posed prototypical portrayals, and the validity of reading emotion from facial configurations is contested in psychology (e.g., Barrett et al., 2019, Psychological Science in the Public Interest). Fine-tuning "towards human-like" judgement means fine-tuning towards a specific rater pool's conventions about specific actors.
**Evidence Anchor**: `text: §6, lines 365–368 "Vote distributions describe perceived, not felt, emotion, and they carry the biases of their raters"`
**Why it matters**: The paper recommends that benchmark builders collect such data and that models be trained on it. The rater-population dependence of "human-like" should be explicit.
**Suggestion**: Add one or two sentences: name the rater pools; report the single-cue gap split by actor sex (the actors are already the bootstrap clusters, so this is cheap); state that "human-like" here means matching these rater pools' perceived-emotion labels of posed portrayals; cite the facial-expression validity debate.
**Severity**: Minor
**Confidence**: 4 — adjacent: affective science ethics

---

## Detailed Comments *

### Title & Abstract
- "Through Human Eyes and Ears" suggests observer-level human perception. The comparison is with population vote distributions; the abstract should say "rater populations" once.
- The abstract leaves out the read-out/encoder dissociation that the Introduction and Conclusion stress. Given W1 that may be wise, but the paper should be consistent about how central the claim is.

### Introduction
- The question (fault in judging each cue or in combining them?) is clear and well motivated, and the remedy logic is explicit.
- Lines 22–25 mix population disagreement with individual certainty and reliability weighting (W3, W8).
- Contribution (4) is fair but should note the population-level caveat in the contribution itself.

### Literature Review / Theoretical Framework
- Good use of Massaro & Egan [7], de Gelder & Vroomen [4] and Collignon et al. [5]. Missing are causal inference / unity assumption for incongruent stimuli (Körding et al., 2007, PLoS ONE) and the linear-vs-multiplicative (averaging vs. FLMP) model-comparison tradition. Both bear on W2 and W4.
- The gap argument against CA-MER/EmoMM (fusion fault vs. misread face looking alike under one label) is well made and is the paper's sharpest positioning.

### Methodology / Research Design
- Between-subjects conditions: the design is acknowledged. In RAVDESS some raters saw the same recording in several conditions (line 378). Carry-over across conditions breaks the independence the per-condition comparison assumes, and the authors should say whether those raters can be identified and excluded.
- Scoring a single model distribution against a vote distribution is reasonable as a "population-mimic" criterion. The paper should state explicitly that a model which is correct on the plurality but confident is penalised by design, which explains much of Table 1's raw results (calibration later fixes them).
- The probe design (§5.4) needs the controls in W1.

### Results / Findings
- §5.2 is convincing at the level of the decomposition. Shares above 100% (Table 2: 103–118%, 94–105%) mean a negative combination gap and should get one explanatory clause.
- The sentence "on CREMA-D clips where half of the raters nearly agree, the raw answers ... stay 1.3–2.1 bits per vote below the other half" (lines 246–249) is hard to parse. Say what "half" refers to (clips split at the median agreement?).
- §5.3 face-win logic (S3) is the strongest psychological argument in the paper. The conflict bar comparison needs re-styling (W4).

### Discussion
- "Combining the conditions also removes the small fusion remainder" (lines 355–356) rests on a negative cue-first combination gap for one model and dataset. Keep it, but scope it to that case.
- The recommendation to release per-modality vote distributions is valuable and well argued.

### Conclusion
- The ordering "single-cue first, fusion second" is supported as a diagnosis. As a training recipe it is supported only within one dataset (W5). The read-out/encoder sentence needs to follow the outcome of W1.

### References
- Several 2026 arXiv entries; fine for the venue. Adding Körding et al. (2007) and an averaging-vs-FLMP reference would strengthen the cue-integration framing at no cost in space beyond two lines.

---

## Questions for Authors *

1. Fine-tuning only the language-model layers (encoders frozen) improves face-only log-likelihood by about 0.21 bits over calibrated zero-shot. How does this fit with "the face information is missing before the read-out"? Have you probed frame- or token-level vision features (not mean-pooled) or a dedicated facial-expression encoder on the same frames?
2. What are the fitted w_A and w_V of the human rule on each dataset? Does a linear opinion pool (mixture of p_A and p_V) fit people's AV votes better or worse than the log-linear pool?
3. In Fig. 4a, how is "more certain" computed for people, given different raters and vote counts per condition? Does the 0.36 survive vote-matched subsampling?
4. Does the CREMA-D-trained adapter reduce the single-cue gap on RAVDESS (different raters, actors and sentences)? Which RAVDESS raters saw a recording in more than one condition, and does excluding them change the split?

---

## Minor Issues

### Language / Grammar
- Line 246–249: rewrite the "half of the raters nearly agree ... other half" sentence.
- Line 110: "for Gaussian likelihoods" — see W8(e).

### Citation Format
- [29], [30]: underscores in model names render as spaces ("MiniCPM-o-4 5"); same in lines 145–146.

### Figures and Tables
- Fig. 2 legend: "(c) CREMA-D (c) RAVDESS" reads oddly; use "Face share: CREMA-D / RAVDESS".
- Fig. 4b: distinguish the rule-on-people bar as an unmeasured prediction (W4).
- Table 2: explain shares above 100%.
- Table 3: add the face-only (V) human reference row value for the test actors so the remaining face gap is visible.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 76 | Strong | Per-condition human distributions as a diagnostic for omni-modal models is new and transferable |
| Methodological Rigor (25%) | 66 | Adequate | Decomposition robust; probe nulls and population-vs-observer issues weaken mechanistic claims |
| Evidence Sufficiency (25%) | 64 | Adequate | Diagnosis well supported; read-out localisation and remedy under-supported; no human data for manipulations |
| Argument Coherence (15%) | 70 | Adequate | Tension between face "missing before read-out" and LM-side face gains |
| Writing Quality (15%) | 76 | Strong | Dense but clear; some terminology slippage |
| Literature Integration (optional) | 70 | Adequate | Good core cue-integration citations; causal inference and averaging models missing |
| Significance & Impact (optional) | 72 | Strong | Useful framing for benchmark builders; prescriptive message needs scoping |
| **Weighted Average** | 69.4 | **Major** | |
