# Simulated peer review — round 1

Manuscript: "Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models" (v5, commit 9162946)
Venue: IEEE ICME 2027 (6 pages, double-blind). Mode: full (5 reviewers + editorial synthesis).
Provenance: all five reviewers ran on one model family (no cross-model track); errors may be correlated.
Reviewers worked from the manuscript; where a finding cites an existing result file, the file is named so the authors can check it.

---

## Reviewer 0 — Journal fit (ICME area chair, multimedia affective computing)

**Summary.** Uses per-condition human vote distributions (voice-only / face-only / audio-visual) to ask whether omni-modal
models depart from people in single-cue perception or in cue combination. Four models, three datasets, a one-unit
decomposition, three combination tests, probing, and a perception-only fine-tuning test.

**Strengths**
- S1. Clear, falsifiable question that ICME's multimedia audience will find useful. The framing "perception or fusion?" is crisp (Sec. I, Fig. 1).
- S2. Good use of an under-exploited resource: CREMA-D/RAVDESS per-condition ratings. Adding EmotionTalk gives one conversational dataset.
- S3. Goes beyond diagnosis with a causal test and a shuffled-label control (Table II). This raises it above a pure benchmark paper.
- S4. Writing and figures are clean; the colour semantics are consistent across figures.

**Weaknesses**
- W1 (major). The contribution hinges on the decomposition (Fig. 2). If it is sensitive to calibration, the headline changes (see the methodology reviewer). The paper must show the result survives calibrated single-cue inputs.
- W2 (minor). Only open 7B-class models, and all four sit on Qwen-family language models (Sec. VI). Reviewers will ask about GPT-4o / Gemini-class systems, or at least one non-Qwen backbone.
- W3 (minor). The density is high: many results are given in one sentence each (Sec. V-B). A reader cannot check the blur, noise or weak-cue claims without numbers or a supplement pointer.

**Fit:** good (multimedia + affective computing + human-centred evaluation). **Originality:** moderately high. **Recommendation signal:** borderline → weak accept after W1 is addressed.

---

## Reviewer 1 — Methodology (probabilistic evaluation, scoring rules, bootstrap)

**Summary of the method.** The score is the log-likelihood of human votes under the model's letter distribution. H, R and M
are three predictors of people's AV votes: the human log-linear rule applied to people's own A/V votes (H), to the model's
A/V (R), and the model's own AV answer (M). Perception part = H−R; combination part = R−M.

**Major issues**
- M1. **The decomposition mixes miscalibration with misperception.** Model letter distributions are sharp and
  miscalibrated. Calibration alone improves single-cue log-likelihood by about 1.3–1.5 bits/vote (Table II: zero-shot
  −3.48 → −2.04 on A). The log-linear rule was fitted on smoothed human vote proportions; applied to over-confident model
  distributions, it compounds that over-confidence, so R is penalised mechanically. "Perception > total gap" and "combination < 0" may
  therefore be partly an artefact of feeding out-of-distribution inputs to the rule.
  The authors' own results file (`training_free_qwen_crema.md`) gives, for Qwen2.5-Omni on CREMA-D:
  rule(calibrated A, calibrated V) −1.90 vs calibrated AV −1.98, and H −1.42.
  After calibration:
  - the perception part is 0.48 bits/vote;
  - the combination part becomes **+0.08** (positive), i.e. about 14% of the remaining gap.

  The qualitative conclusion (perception dominates) survives, but "the combination part is negative in all twelve cells" and "never adds to it"
  (abstract) do not. **Required:** report the decomposition with calibrated single-cue and AV inputs (fitted on training
  folds) for all 12 cells, and revise the wording.
- M2. **Read-out dependence.** The paper's own robustness check says the size of the combination result depends on the
  read-out (0.01 → 0.04–0.08 bits with sampled answers). Since the main claim is about relative sizes, show the
  decomposition under the sampled read-out for at least one model.
- M3. **Population rule versus observer rule.** H uses votes of *different* raters in A, V and AV. The fitted rule is a
  population-level mapping, not an individual's integration rule. This is acceptable as a predictive reference, but the
  text calls it "the rule people follow" (abstract, Sec. V-B). Wording should say "a rule that predicts people's AV votes
  from their single-cue votes".
- M4. **Multiple comparisons and missing intervals.**
  - Table I has no intervals.
  - Fig. 4b has no intervals.
  - The demographic analysis runs 28 comparisons without correction. The one "significant" result (MiniCPM-o 2.6, female speakers) would not survive a Bonferroni or Holm correction at 28 tests. Its interval [0.31, 0.86] suggests it might, so this must be checked and stated.
- M5. **Per-emotion conditioning on EmotionTalk.** The emotion grouping uses people's final AV label, which is derived from the same votes being scored. Clips labelled "Neutral" by people are by construction the clips where people's votes concentrate on Neutral, and the models over-answer Neutral. The near-zero perception part there is partly a selection effect. Say so, or group by an independent label.

**Minor issues**
- m1. Fine-tuning: report seed-level intervals in Table II (only the mean of 3 seeds is given). State the learning-rate and step-selection protocol.
- m2. The probe uses PCA-256 + softmax on 62 training actors. Report a probe on shuffled labels or on a random-init model to bound probe capacity.
- m3. Letter mass ≥ 0.74 means up to 26% of the mass is off-letter. State whether renormalisation affects the result (e.g. restrict to clips with mass ≥ 0.9).
- m4. The 10⁻³ probability floor matters for collapsed models (MiniCPM-o 2.6). Show that the ordering of models is unchanged with a 10⁻² floor.

**Recommendation signal:** major revision (M1 is decisive; it is fixable with existing results on CPU).

---

## Reviewer 2 — Domain (speech/video emotion recognition, CREMA-D, RAVDESS, MER)

**Strengths:** sensible datasets; the per-condition human ratings are used properly; the EmotionTalk extension is welcome.

**Major issues**
- D1. **Model coverage.**
  - All four models build on Qwen-family LLMs. Without a non-Qwen backbone or a proprietary model (GPT-4o audio/video, Gemini), "omni-modal models" in the title over-generalises.
  - At minimum, temper the title and abstract to "open omni-modal models".
  - Better: add one model on a different backbone, even on a subset.
- D2. **Missing related work.** The MER benchmark line (MER2023/MER2024 challenges, MERBench, AffectGPT by Lian et al.) and recent omni-modal emotion benchmarks are not cited. They evaluate exactly these models on emotion and should be positioned against. (Authors should verify the exact references.)
- D3. **Acted data with neutral sentences.** Two of three datasets cannot use lexical content, which disadvantages LLM-based models by design. The weak-cue check helps, but the per-emotion results (largest losses on anger/disgust/fear/surprise in acted data) could also reflect prototypical over-acted expressions that models were not trained on. Discuss.

**Minor issues**
- d1. RAVDESS: the earlier draft noted that a rater could see the same recording in more than one condition. This limitation has disappeared from Sec. VI but still applies, and it affects H on RAVDESS.
- d2. The EmotionTalk test split has 4 speakers; the speaker-level conclusions in Fig. 4b for EmotionTalk should be hedged.
- d3. Chinese-language prompting for the Mandarin dataset is not reported; an English prompt on Mandarin speech is a plausible confound for EmotionTalk.

**Recommendation signal:** weak accept / minor-to-major revision.

---

## Reviewer 3 — Cross-disciplinary perspective (cognitive science of multisensory integration)

**Major issues**
- P1. **"Perception" is used in a non-standard sense.** In multisensory research, "perception" of a cue is the sensory estimate. Here, two findings point elsewhere:
  - the probes show the information is linearly present in the representations;
  - fine-tuning with frozen encoders fixes much of the gap.

  Both point to the *read-out/decision* stage of the language model, not sensory encoding. The paper's own evidence localises the failure to "single-cue judgement" (mapping representations to an answer), not to perception in the encoder sense. The title and framing ("Diagnosing ... Perception") risk a reviewer saying the evidence contradicts the claim. **Suggestion:** define "perception" explicitly as single-cue judgement (the full pipeline from input to single-cue answer). Then state that the probes narrow the failure further to the read-out within that pipeline. This makes the story stronger, not weaker.
- P2. **Blur test lacks a human baseline.** People shown a blurred face may also answer "Neutral" more often. Without human ratings under blur, "a degraded face read as a calm face" cannot be called a failure relative to people. Either reframe as "models do not treat blur as reduced reliability (the AV answer does not shift to the voice)", which is the actual combination test, or cite human data on degraded faces.
- P3. Link the log-linear pool to reliability-weighted (Bayesian) integration explicitly: with Gaussian-like likelihoods, log-linear weights correspond to inverse-variance weighting. One sentence would connect the paper to the Ernst & Banks framework it cites.

**Practical implication (positive).** The finding that single-cue training transfers to AV is useful. Single-modality emotion data are plentiful, which offers a data-efficient route; the discussion could make this concrete.

**Recommendation signal:** minor revision.

---

## Reviewer 4 — Devil's Advocate

**Strongest counter-argument (≈250 words).**
The central result is that perception (H−R) exceeds the whole gap and combination (R−M) is negative in all twelve cells.
Consider an alternative account in which models perceive reasonably but are simply over-confident in single-cue conditions:

- Their A and V distributions are sharper than people's.
- A log-linear pool, with weights fitted on people's soft vote proportions, multiplies two sharp distributions.
- The pooled R is then even sharper and pays heavy log-loss whenever the top answer is wrong.
- The model's own AV answer is less extreme than this product, so R−M < 0 follows almost automatically.

Under this account, "perception exceeds the total gap" is largely a statement about calibration, and the decomposition would produce the same pattern for any over-confident system, whatever its true combination behaviour. The authors' own training-free results support this:

- With calibrated single cues, the human rule on the model's cues no longer loses to the model's AV answer; it slightly beats calibrated AV (+0.08 bits).
- So the combination part turns positive.

The real decomposition after calibration is roughly 86% perception, 14% combination. Perception still dominates, so the thesis is rescued in a weaker form. But the abstract's "never adds to it", the Fig. 2 caption ("combination component is negative"), and the inference that "the models' own combination partly compensates" are artefacts of an uncalibrated read-out. A second, weaker counter-argument: the probes and the frozen-encoder fine-tuning locate the failure in the language model's read-out, so "perception" in the title is the wrong level of description (see P1).

**Issues**

| Severity | Issue | Location | Fix |
|---|---|---|---|
| CRITICAL | Decomposition confounds over-confidence with misperception; "combination never adds / is negative" does not hold after calibration (+0.08 for Qwen2.5 on CREMA-D) | Abstract; Sec. IV; Fig. 2; Sec. V-B "One unit" | Add calibrated decomposition for all 12 cells (CPU, existing outputs); rewrite claims as "perception accounts for most (x–y%) of the gap" |
| MAJOR | "Perception" vs read-out: own evidence (probes, frozen-encoder FT) localises failure after encoding | Title, Sec. I, V-B probing | Define terms; reframe as single-cue judgement, with read-out as the locus |
| MAJOR | Blur conclusion has no human reference | Sec. V-B "Degraded cues", Fig. 3c | Reframe to the reliability-shift test or obtain human data |
| MAJOR | Generalisation to "omni-modal models" from four Qwen-backbone open models | Title, abstract | Temper scope or add a non-Qwen model |
| MINOR | Demographic result reported without multiplicity correction | Sec. V-B | Apply Holm correction; report |
| MINOR | Per-emotion EmotionTalk grouping uses the outcome labels | Fig. 4b | Note selection effect |
| MINOR | Fig. 3 tests only CREMA-D and two or three models | Fig. 3 | State the scope in the caption and text, or add RAVDESS |

**Ignored alternative explanations**
- Calibration/temperature (above).
- Prompt-format effects on single-cue vs AV inputs (AV inputs are longer, which may soften distributions).
- Training-data exposure: AV emotion data in pre-training may be richer than single-cue data, so AV answers benefit from memorised patterns.

**Observations (non-defects).** The shuffled-label control is well designed and closes the most obvious objection to the fine-tuning result. The conflicting-cue test (Fig. 3b) is the paper's most convincing piece of evidence about combination.

---

## Editorial decision (synthesis)

**Decision: Major revision** (for a conference: borderline, likely weak accept if the CRITICAL issue is fixed before submission).

**Consensus**
- The question is valuable and well posed.
- The datasets are used well.
- The fine-tuning test with the shuffled control is a strength.
- The conflict test is convincing. (R0, R2, R3, DA)

**DA CRITICAL adjudication: VALIDATED.** The authors' own result file confirms that the combination part becomes positive (+0.08 bits) after calibration for Qwen2.5-Omni on CREMA-D. The core thesis (perception dominates) survives at roughly 86% of the gap, but three claims must change:
- the abstract wording;
- the Fig. 2 caption;
- the "compensates" interpretation.

Independently raised by R1 (M1), so the finding is corroborated.

**Disagreements and arbitration**
- R3 says "perception" is the wrong word, while R0 and R2 accept it. Arbitration: keep the title term, but define it in Sec. I/IV as single-cue judgement and present the probes as narrowing the locus to the read-out. This costs little and pre-empts the objection.
- R2 wants a non-Qwen model; R0 rates it minor. Arbitration: temper wording now. Adding a model is optional and depends on budget.

### Revision roadmap (ordered by impact on acceptance)

| # | Item | Source | Effort | Needs GPU? |
|---|---|---|---|---|
| 1 | Calibrated decomposition for all 12 cells (contextual/temperature calibration fitted on training folds); update Fig. 2 (show raw and calibrated, or calibrated only with raw in text); rewrite the abstract, Fig. 2 caption and Sec. V-B claims as "perception accounts for most of the gap" | DA-CRITICAL, R1-M1 | ½–1 day | No |
| 2 | Define "perception" as single-cue judgement; present probing + frozen-encoder FT as locating it in the read-out | R3-P1, DA | 1 h writing | No |
| 3 | Reframe the blur result around the reliability shift (AV not moving to the voice); drop "failure relative to people" for Neutral answers without human blur data | R3-P2, DA | 30 min | No |
| 4 | Temper scope: "open omni-modal models" in the abstract (and possibly the title); keep the Qwen-backbone limitation | R2-D1, DA | 15 min | No |
| 5 | Add MER-line related work (MER2023/2024, MERBench, AffectGPT, omni-modal emotion benchmarks), verified via lookup | R2-D2 | 1 h | No |
| 6 | Holm correction for demographics; note the EmotionTalk per-emotion selection effect; restore the RAVDESS rater-overlap limitation | R1-M4/M5, R2-d1 | 30 min | No |
| 7 | Seed intervals in Table II; probe control (shuffled labels); floor/letter-mass sensitivity in a footnote | R1-m1–m4 | ½ day | No (existing features are in scratch only; re-extraction would need GPU) |
| 8 | Decomposition under the sampled read-out (600-clip subset) | R1-M2 | ½ day | No (existing samples) |
| 9 | Optional: one non-Qwen backbone model; Chinese prompt on EmotionTalk | R2-D1, R2-d3 | 1 GPU session | Yes |
