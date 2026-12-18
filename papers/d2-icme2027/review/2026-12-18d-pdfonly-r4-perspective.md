# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Open Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review (PDF only)

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 3 (Perspective, cross-disciplinary)

### Reviewer Identity *
Experimental psychologist working on multisensory cue integration and audio-visual emotion perception (unimodal/bimodal rating paradigms, FLMP and reliability-weighted models, cue-conflict designs). I can judge the psychophysical logic well. I am less expert on probing LLM hidden states and on LoRA fine-tuning details.

### Review Focus *
Whether comparing a model's answer distribution with population vote distributions, collected from different raters in each condition, supports claims about "single-cue judgement" and "combination". What the fitted human pooling rule can mean psychologically. Whether the terms used (single-cue judgement, read-out, combination/fusion, conflict) match the cue-integration literature. What the dubbed and degraded stimuli can show without human ratings. Whether the headline conclusions and the suggested remedy follow from the evidence. Broader implications and ethics.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [x] **Minor Revision**: the core analysis holds up. Several interpretive claims in the abstract, Sec. 5.3–5.4, the Discussion and the Conclusion need to be narrowed, and three cheap analyses on existing outputs are needed.
- [ ] **Major Revision**
- [ ] **Reject**

### Confidence Score *
3. Cue integration and the human-rating side are my core expertise. Probing and fine-tuning are adjacent to it.

### Summary Assessment *
The paper scores four open 7–8B omni-modal models against human vote distributions for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS clips. It uses a log-linear pooling rule fitted to the population's A/V/AV votes to split the model–human AV gap into a "single-cue" part (H − R) and a "combination" part (R − M). It finds that the single-cue part dominates (69–100%), mostly through the face, and that fine-tuning on vote distributions mainly closes the single-cue part. The paper is careful for a 6-page paper. It says explicitly that the rule describes the rater population and not an observer (l. 172–176). It also says that the 61–69% face-win rate on dubbed clips is a prediction and not a measurement (l. 285–287), and it reports many robustness variants.

From a cue-integration viewpoint, the main contribution holds up as a statistical decomposition. Several interpretive steps go further than the design allows:
- Model output probabilities (one system's uncertainty) are compared with population vote spread (between-rater heterogeneity plus noise) as if they were the same kind of quantity. This affects especially the "certainty gain" test in Fig. 3a.
- The size of the combination gap is bounded by how little people themselves gain from AV on these posed datasets. This ceiling is never reported.
- "Voice lost at read-out" and "face information not available in the frozen states" are stated more strongly than a linear probe against a K×K re-map can support.
- "Face dominates because it carries most of people's information" is true in absolute bits. In relative terms, the models read the voice worse.
- The fine-tuning remedy has not been separated from learning the raters' label conventions.

All of these can be fixed by rewording and by analyses on outputs the authors already have. Hence Minor Revision.

---

## Strengths *

### S1: Per-condition human distributions are used as the reference, not a majority label
Scoring models against separate A, V and AV vote distributions is the right psychophysical design to ask *where* a model departs from people. The authors point out that a fusion fault and a misread face look the same under one-label scoring (l. 92–94). This is a real methodological advance over the conflict benchmarks they cite.
**Evidence Anchor**: `text: §2, l. 93–94 "Scored against one label, a fusion fault and a misread face look alike; Sec. 5.3 separates them."`

### S2: The pooling rule is interpreted correctly at the population level
The authors do not read the fitted weights as observer reliability weights. They state that reliability is already carried by each cue's distribution and that the rule describes the rater population. This is the correct reading of a log-linear pool fitted across different rater samples, and it is rarer than it should be even in the psychology literature.
**Evidence Anchor**: `text: §4.2, l. 172–176 "this human pooling rule describes the rater population, not a single observer; its weights measure how strongly the population's AV votes follow each cue"`

### S3: The robustness of the split is tested broadly and reported honestly
The split is tested with both decomposition orders, a Shapley average, two more flexible combiners, vote-like inputs, a different calibration, recalibration of R, sampled answers, option order and frame rate. The paper also reports where the combination gap grows (RAVDESS, flexible combiners: up to 0.55 bits) instead of hiding it.
**Evidence Anchor**: `table: Table 2 — single-cue share 68–118% across eight analysis variants, H for three combiners`

### S4: Claims about the stimuli without human ratings are stated with restraint
For the dubbed and blurred stimuli, the paper states that it has no human ratings, that the human-rule face-win rate is a prediction, and that the test cannot single out one rule.
**Evidence Anchor**: `text: §5.3, l. 285–287 "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement."`

### S5: The fine-tuning test is controlled and supports the "single-cue first" account
The test includes a shuffled-target control, majority-label training and three seeds. The cross-condition transfer result is the most convincing evidence that a shared, cue-level judgement is what changes: training on AV only improves A and V answers by 84% and 70% of the direct gains.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only" A −1.73, V −1.87 vs zero-shot −2.04, −2.02`

---

## Weaknesses *

### W1: Model probabilities and population vote spread are compared as if they were the same quantity, which affects the "certainty gain" test
**Problem**: A model's output distribution expresses one system's uncertainty. A vote distribution expresses between-rater heterogeneity (individual differences in thresholds, label use, attention) plus each rater's sampling noise, estimated from 6–12 votes. Log-likelihood scoring (Eq. 1) handles this mismatch reasonably, since calibration maps the model onto the vote scale. Fig. 3a does not handle it. Fig. 3a compares the "share of clips more certain with both cues" for people (0.36), computed from noisy ~10-vote samples from different raters, with the same share computed from noiseless model probabilities. With ~10 votes per condition, the comparison "AV more concentrated than the better single cue" has a large sampling component of its own. The 0.36 may be partly noise, and the model's 0.05–0.22 is not on the same footing. Table 2 shows that the input noise level matters: with vote-like inputs, the single-cue share moves to 103–118%.
**Evidence Anchor**: `figure: Fig. 3a — "people 0.36" vs model 0.05–0.22, people's from vote counts, models' from probabilities`
**Why it matters**: Fig. 3a is used to argue that the models' combination looks like people's ("predicts a certainty gain as small as theirs"). If the human baseline is inflated or deflated by sampling, that inference is not secure. More generally, readers from my field will ask what kind of quantity "the model's distribution" is in psychological terms.
**Suggestion**: Recompute Fig. 3a with the models' answers sampled to each clip's vote count (the procedure already used for Table 2), and add a null for people: resample AV votes from the better single-cue distribution at the observed n and report the resulting share. Add one sentence in §4.1 that names the mismatch explicitly (one system's probability vs a population's response frequencies) and says that calibration is what makes them comparable.
**Severity**: Major
**Confidence**: 4. Core expertise: psychophysical rating data and sampling noise.

### W2: The combination gap is bounded by a small human AV benefit, and this ceiling is never reported
**Problem**: On these posed datasets, people gain little from adding the voice to the face. The human reference rises from −1.54 (V) to −1.44 (AV) on CREMA-D, a gain of about 0.10 bits, and from −1.43 to −1.21 on RAVDESS, about 0.22 bits. Collignon et al. and de Gelder & Vroomen obtained clear bimodal benefits only when the cues were made less reliable. With exaggerated, highly readable faces and lexically neutral sentences, little multisensory gain is left to reproduce. A small R − M is therefore partly a property of the stimulus set. It is not evidence that combination is unimportant for audio-visual emotion judgement in general. The Discussion and Conclusion generalise: "progress ... should target how each cue is judged first and fusion second".
**Evidence Anchor**: `table: Table 1 — Human reference V −1.54 / AV −1.44 (CREMA-D); V −1.43 / AV −1.21 (RAVDESS)`
**Why it matters**: The second headline claim, that fusion is small, and the suggested route to improvement both depend on this ceiling.
**Suggestion**: Report the human multisensory benefit (H, or the human reference, vs the best single-cue predictor) next to the combination gap in Fig. 2 or in the text, so readers can see how much room there was. In §6, limit the "fusion second" conclusion to stimulus sets where one cue nearly saturates. Name datasets with less redundant cues (spontaneous speech, low-intensity expressions) as the case where the ordering could reverse.
**Severity**: Major
**Confidence**: 4. Core expertise: multisensory gain and inverse effectiveness.

### W3: "Voice lost at read-out" and "face information not available in the frozen states" are stronger than a linear probe against a K×K re-map supports
**Problem**:
- **Voice.** A linear probe trained on the final-layer state (d×K parameters) beats a K×K re-map of the model's answer by 0.20–0.39 bits. This shows the information is *linearly decodable but unused by the model's own answer*. "Lost" suggests destruction. The authors' own citation [19] calls the same pattern "represented but ignored". In signal-detection terms, this may also be partly a criterion/prior effect: the models default to "Neutral" on lexically neutral sentences, as the authors note themselves (l. 95–98). It need not be a loss of sensitivity.
- **Face.** "No layer ... holds linearly more than the re-mapped answer" shows the absence of *linearly decodable* information in *mean-pooled or answer-position* states. It does not show that the information is unavailable. Non-linearly coded, temporally distributed or token-local face information would pass this test. The LoRA result (+0.21 bits on V) is compatible with the language layers making existing token-level information accessible. "Not made available in the frozen model's states" is a reasonable reading but should be marked as one. The abstract-level and conclusion-level statements are categorical.
**Evidence Anchor**: `text: §7, l. 390–392 "voice information is lost at the read-out, face information is not available in the frozen model's states"`
**Why it matters**: The user-facing message of the paper (the abstract, the Conclusion and the remedy) rests on this distinction. Readers in cognitive science will take "read-out" in its decoding sense and "not available" as an absence claim.
**Suggestion**:
- Reword to: "voice information is linearly decodable from the answer-position state but not used by the model's answer"; "face information is not linearly decodable from the frozen model's pooled or answer-position states."
- If space allows, add one small non-linear probe (e.g., a 1-hidden-layer MLP) or a probe on per-frame visual tokens, as one row in the text. The 16-unit network code already exists.
- Define "read-out" once in §3 as the map from the answer-position state to the option-letter logits.
**Severity**: Major
**Confidence**: 3. Adjacent field: probing; the decoding-vs-availability logic is core to my field.

### W4: "Face dominates because it carries most of people's information" holds in absolute bits, but relatively the voice is read worse
**Problem**: The face share of the single-cue gap (61–69%) is explained by the face carrying more human information (0.99 vs 0.49 bits over base rates on CREMA-D). The same paragraph reports that models recover 26–56% of face information but only 0–41% of voice information. Relatively, the voice is misread more. The Conclusion's "misread the individual cues, above all the face" therefore depends on the scale used. Two further issues:
- "Information over base rates" uses condition-specific base rates. On CREMA-D, the voice-only raters' base rate is far more concentrated (−2.27 vs −2.53 bits), which reflects heavy "Neutral" responding by people in the voice-only condition. So the low human voice information partly reflects a human response prior. It is not purely cue content.
- Add-0.5 smoothing on 5–11 votes shrinks sharp (face, AV) distributions more than flat ones. This affects the face/voice comparison of the human reference.
**Evidence Anchor**: `text: §5.2, l. 241–243 "the models recover 26–56% of people's face information and 0–41% of their voice information"`
**Why it matters**: Practitioners will read "fix the face first". The data equally support "the voice is the worse-read cue per bit available". Which one is the better target depends on the stimulus set (the authors already note it may depend on the fixed sentences, l. 381–383).
**Suggestion**: State both scales side by side in §5.2 and in the Conclusion ("most of the gap in bits is in the face, because people get more from the face; relative to what each cue offers, the voice is read worse"). Replace "because" with "consistent with". Add one sentence noting that human voice-only raters on CREMA-D also lean towards "Neutral", which parallels the models' behaviour and makes the voice baseline itself partly a response-prior effect.
**Severity**: Major
**Confidence**: 4. Core expertise: unimodal emotion-rating data (CREMA-D voice-only agreement is known to be low).

### W5: The dubbed-clip test shows the models are internally consistent, not that their combination is human-like; the cue-integration framing of conflict needs care
**Problem**:
- The human pooling rule was fitted on *congruent* clips and is then applied to *categorically incongruent* clips (anger voice on a happy face) whose lips are not re-synchronised (the voice is cut or padded). In the human literature, large categorical conflicts and audio-visual asynchrony change integration in kind: observers may attribute the cues to separate causes (causal-inference models) or show stronger dominance and lower confidence. A log-linear rule fitted on congruent clips has no term for this. The 61–69% human "prediction" is therefore an extrapolation outside the rule's fitted range, possibly with the wrong functional form.
- What the test does show is model-internal: the model's AV answer is predictable from its own A and V answers. That is a valuable finding.
- The "several rules name the top emotion in 64–97% of pairs" result needs a trivial baseline: "always the more confident single cue" or "always the voice". Without it, the reader cannot tell how diagnostic 64–97% is.
- In psychophysics, "cue conflict" usually means small, controlled discrepancies used to estimate weights. Categorical incongruence is a different paradigm (cf. de Gelder & Vroomen [4]). The paper uses "conflict" for the latter without saying so.
**Evidence Anchor**: `text: §5.3, l. 277–278 "the voice starts with the video and is cut or padded to its length, without re-synchronising the lips"`
**Why it matters**: The claim "under conflict the answers follow largely from their own single-cue judgements" holds, but Fig. 3b's blue bars ("human pooling rule on people's votes") invite a model-vs-people comparison that the design cannot support.
**Suggestion**:
- In Fig. 3b, label the blue bars as "extrapolated" or move them to the text.
- Rephrase the section's claim as one about self-consistency.
- Add the trivial-baseline agreement rates in one sentence.
- Add a sentence on asynchrony and causal inference as reasons why people may not follow the rule on these clips.
- Use "incongruent" (or "categorical conflict") consistently.

A small human rating set of the dubbed clips (e.g., 100 pairs × 10 raters) would turn this into a real comparison and is affordable. I would welcome it but do not require it for a 6-page paper.
**Severity**: Minor
**Confidence**: 5. Core expertise: audio-visual emotion conflict paradigms.

### W6: The degraded-face result contributes little without human data
**Problem**: Without human data, "a blurred face is increasingly judged Neutral" cannot be called a failure. Human observers also drift towards "neutral" or low-intensity labels when facial detail is degraded. The paragraph and Fig. 3c take space without supporting any claim.
**Evidence Anchor**: `figure: Fig. 3c — share of 'Neutral' face-only answers rising from ~0.55 to ~0.77 with blur σ, no human comparison`
**Why it matters**: This takes space from analyses that bear on the claims (W1, W2, W7).
**Suggestion**: Drop Fig. 3c and keep one sentence for the noise/blur result. Alternatively, recast it as a test of whether the models' AV answers shift towards the voice as the face degrades (inverse effectiveness). That is the cue-integration question, and it can be answered from the models' own A/V/AV answers alone.
**Severity**: Minor
**Confidence**: 4. Core expertise.

### W7: The remedy has not been separated from learning raters' label conventions
**Problem**: Training and test share CREMA-D's sentences and rater pool (acknowledged, l. 378–380). The fine-tuning gain is compared with *temperature + per-emotion-bias* calibration, not with the full K×K re-map per condition used as the baseline in §5.4. A K×K re-map fitted on training actors captures much of "how this rater pool uses the labels". The voice-only gain from fine-tuning (−2.04 → −1.66, ~0.38 bits) is about as large as the probe-over-re-map gain on frozen states (0.20–0.39). So part of what is called "repairing single-cue judgement" may be learning the response mapping. That is a criterion change, not a perceptual one in psychological terms.
**Evidence Anchor**: `table: Table 3 — "Zero-shot" (temperature and per-emotion bias calibration) is the only calibrated baseline; no full-matrix re-map row`
**Why it matters**: The Discussion presents fine-tuning on human votes as "a route to improvement" for judging each cue. If most of the gain is label-convention learning, it will not transfer to other rater populations or cultures.
**Suggestion**: Add a "zero-shot + K×K re-map per condition" row to Table 3, and report the single-cue gap after it. If space allows, also evaluate the A+V adapter zero-shot on RAVDESS (with the emotion mapping), which has different raters. In §6, say that transfer to other rater pools remains untested.
**Severity**: Major
**Confidence**: 3. Adjacent field: fine-tuning; the criterion-vs-sensitivity logic is core.

### W8: Terms are not used consistently with the cue-integration literature
**Problem**:
- "Combination" and "fusion" are used interchangeably. "Fusion" also names architectural fusion (attention over audio and video tokens, l. 89–92), but R − M is a *behavioural* deviation from a population rule. A model whose single-cue answers already pass through the same language layers can have architectural fusion problems that R − M does not detect.
- "Single-cue judgement" bundles encoding, decoding and response bias into one term.
- l. 38–39 says R is what the model would answer "if it ... combined them as people do". That contradicts the population-level caveat in §4.2: people as individuals were never observed combining.
- "Integration", the standard term in my field, is not used.
**Evidence Anchor**: `text: §1, l. 37–39 "what a model would answer if it judged each cue as it does but combined them as people do"`
**Why it matters**: Readers from psychology will over-read "combined as people do" as individual-level integration. Readers from ML will read "fusion gap" as an architecture diagnosis.
**Suggestion**:
- Define once (§4.2): "combination gap = behavioural deviation of the model's AV answer from the population rule applied to its own single-cue answers; it is silent on where in the architecture the cues meet."
- Use "combination" throughout and reserve "fusion" for architecture.
- Change l. 38–39 to "combined them as the rater population's AV votes follow its A and V votes".
**Severity**: Minor
**Confidence**: 5. Core expertise.

### W9: Ethics and implications are covered too briefly for a paper that proposes training on crowd votes
**Problem**: The ethics paragraph (l. 371–374) is appropriate but misses three points specific to this work:
1. The paper recommends training models to reproduce US/Canadian crowd raters' perceptions of posed North-American English actors. Perceived-emotion norms differ by culture and by the demographics of rater and actor (CREMA-D was designed with demographically diverse actors and raters, and rater–actor effects have been reported on it).
2. The dubbed stimuli combine identifiable actors' faces with voices expressing other emotions, which is a derivative manipulation of identifiable people. RAVDESS's CC BY-NC-SA licence constrains releasing such derivatives and the adapters.
3. "Human-like" is the target throughout. The paper should say that matching a population's distribution, including its biases, is a choice of evaluation target and not a neutral good.
**Evidence Anchor**: `text: §6, l. 371–374 "Vote distributions describe perceived, not felt, emotion, and they carry the biases of their raters"`
**Why it matters**: The paper's practical recommendation is to fine-tune on vote distributions. Its scope should be stated alongside it.
**Suggestion**: Add two sentences: one on cultural and demographic specificity, with the remedy untested across rater populations; one on releasing the derived dubbed stimuli and adapters only under the datasets' licences.
**Severity**: Minor
**Confidence**: 4. Core expertise: emotion-perception research ethics.

### W10: The headline range does not cover all robustness variants
**Problem**: The abstract and contribution (1) give 69–100% "under three pooling rules" and claim the result holds "in both orders". In Table 2, the rule-first order alone goes down to 68%, and vote-like inputs go to 103–118%. A combination gap below zero under vote-like inputs is itself informative: it means the sign of R − M depends on the noise level of the inputs.
**Evidence Anchor**: `table: Table 2 — "rule-first order only 68–94%"; "vote-like inputs to the rule 103–118%"`
**Why it matters**: This is a small precision issue, but it bears on W1: the magnitude of the combination gap is not a stable psychological quantity.
**Suggestion**: Give the full range over all variants once in §5.2 (e.g., "68–118% across all variants"). Add one sentence noting that with noise-matched inputs the combination gap is zero or negative.
**Severity**: Minor
**Confidence**: 4. Applying general standards to the reported table.

---

## Detailed Comments *

### Title & Abstract
- "Through Human Eyes and Ears" fits the paper. The last sentence of the abstract ("limited mainly by how each cue is judged, not by how the cues are fused") should be limited to these datasets/models (see W2) and should use "combined" (see W8).

### Introduction
- The motivation (human label variation, per-condition structure) is persuasive to a psychologist. l. 23–25 cites [4],[5] for reliability weighting. Note that those studies manipulated reliability within subjects. Here reliability can only be inferred from population spread, which the paper later acknowledges.

### Literature Review / Theoretical Framework
- The claim that a log-linear pool generalises Massaro's FLMP with an exponent per cue is correct. Two points from the FLMP debate are worth acknowledging: FLMP fits were usually within-subject, and averaging across observers can make non-multiplicative individual behaviour look multiplicative. Causal-inference models (Körding et al., 2007) are the natural reference for the incongruent clips (W5).

### Methodology / Research Design
- Shapley averaging over orders, cross-fitting over actors and cluster bootstraps over actors are all appropriate.
- Clarify whether the face/voice split of the single-cue gap ("replacing one cue at a time") is also order-averaged.
- RAVDESS: a rater could see the same recording in several conditions (acknowledged). Carry-over makes the conditions non-independent and probably inflates the human rule's fit there.

### Results / Findings
- §5.1: The "Neutral" collapse of Baichuan-Omni-1.5 and MiniCPM-o 2.6 on CREMA-D voice parallels the human voice-only raters' more concentrated base rate (W4). This parallel is worth one sentence.
- §5.3: See W5–W6.
- §5.4: The cross-condition transfer is the strongest result. The AV-trained adapter's negative combination gap (−0.11 to −0.13) is about as large as the residual single-cue gap (0.08–0.11). After training, then, combination is no longer secondary. Say so; it does not undermine "single-cue first".

### Discussion
- The recommendation that benchmark builders release per-modality vote distributions is the most useful practical message for both communities. I support it strongly.
- "Route to improvement" should be qualified by W2 and W7.

### Conclusion
- It over-infers in three places: "lost", "not available" (W3), "above all the face" (W4) and "fusion second" (W2). The fixes are wording changes.

### References
- Coverage of the human cue-integration literature is thin: Ernst & Banks, Massaro & Egan, Collignon, de Gelder & Vroomen. Adding a causal-inference reference and one on cultural variation in emotion perception would anchor W5 and W9.

---

## Questions for Authors *

1. With noise-matched inputs (models' answers sampled to each clip's vote count, and a resampling null for people), what is the share of clips "more certain with both cues" for people and for each model (Fig. 3a)?
2. How large is the human multisensory benefit (H, or the human reference, vs the best single-cue predictor) on each dataset? How does it compare with the combination gaps in Fig. 2?
3. After a full K×K re-map per condition fitted on training actors, how much of the fine-tuning gain in Table 3 remains, particularly for the voice?
4. Does a non-linear probe, or a probe on per-frame visual tokens rather than pooled or answer-position states, recover face information from the frozen models?

---

## Minor Issues

### Language / Grammar
- l. 38–39: "combined them as people do". See W8.
- l. 239: "because people draw most of their information from the face". Use "consistent with".

### Citation Format
- [7] is cited both for the cue-integration analysis (l. 68) and for the FLMP (l. 111). Cite Massaro's FLMP monograph or an FLMP paper for the model and [7] for the voice–face application.

### Figures and Tables
- Fig. 3b: distinguish the extrapolated human-rule bars visually (hatching) from the measured bars.
- Fig. 2c: the legend markers "(c) CREMA-D / (c) RAVDESS" are confusing in the shared legend.
- Table 1: state in the caption that the base rates are condition-specific.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Bringing the per-condition cue-integration analysis to omni-modal models is new and useful |
| Methodological Rigor (25%) | 70 | Adequate | Split is careful; noise-mismatch (W1), missing ceiling (W2), weak fine-tuning baseline (W7) |
| Evidence Sufficiency (25%) | 68 | Adequate | Main claim well supported; read-out/availability and conflict claims under-supported |
| Argument Coherence (15%) | 70 | Adequate | Caveats in §4.2 and §5.3 are not carried through to the Abstract and Conclusion |
| Writing Quality (15%) | 76 | Strong | Dense but clear; terminology drifts (W8) |
| Significance & Impact (optional) | 74 | Strong | Benchmark recommendation is valuable across fields; remedy's scope unclear (W2, W7, W9) |
| **Weighted Average** | 72 | **Minor** | |
