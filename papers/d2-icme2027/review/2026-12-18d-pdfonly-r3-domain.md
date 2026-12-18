# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Open Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review (PDF only)

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 2 (Domain)

### Reviewer Identity *
Researcher in multimodal emotion recognition (MER challenge series, MERBench, AffectGPT, Emotion-LLaMA line) and in the evaluation of omni-modal LLMs.

### Review Focus *
Literature coverage and positioning, including whether related-work statements are accurate. Whether the letter-probability read-out and the per-model input recipes are fair. Whether the choice of models and datasets supports conclusions that the paper states in general terms, and whether its domain statements are correct.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [x] **Minor Revision** — Minor revisions needed, no re-review after revision
- [ ] **Major Revision**
- [ ] **Reject**

### Confidence Score *
4

### Summary Assessment *
The paper compares four open 7–8B omni-modal LLMs (Qwen2.5-Omni, MiniCPM-o 4.5 and 2.6, Baichuan-Omni-1.5) with human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS. It scores letter-probability read-outs in bits per human vote. A log-linear pooling rule is fitted to people, and the audio-visual gap to people is split into a single-cue part and a combination part. The paper reports that the single-cue part dominates (69–100%), that about two thirds of it comes from the face, that answers to conflicting clips follow from the models' single-cue answers, and that LoRA fine-tuning on human votes mainly repairs single-cue judgement.

From the domain side this is a useful contribution. Per-condition human distributions in CREMA-D and RAVDESS are known in the speech-emotion community but rarely used to diagnose MLLMs. The read-out is handled with more care than is usual in MER-LLM evaluation: probability mass on the answer letters is reported, the paper checks option order and sampled one-word answers, and it calibrates before splitting the gap. The main weaknesses concern scope rather than correctness:
- Both datasets are posed, use lexically neutral sentences and are probably familiar to these models.
- All four models share a Qwen-family backbone, and none is emotion-tuned.
- The claims that the face carries most information and that work should target cue judgement first are therefore narrower than the Discussion and Conclusion suggest.
- Related work misses recent contrary or closely related findings on modality dominance in Qwen2.5-Omni and on diagnosing unimodal errors.

All of these can be fixed with rewording and a few short additions within 6 pages, so I recommend Minor Revision.

---

## Strengths *

### S1: Use of per-condition human vote distributions as the target
Most MER-LLM benchmarks (MER2023–2025, MERBench, EmoBench-M, AV-EMO-Reasoning) score models against a single label or label set. This paper instead scores against separately collected A, V and AV human distributions, which lets it ask where a divergence arises, not only whether one occurs. This is a real methodological addition for this field, and Sec. 6's call for benchmark builders to release per-modality vote distributions is well placed.
**Evidence Anchor**: `text: §2 p.2 "separate distributions per condition let us locate where a divergence arises"`

### S2: Read-out reported transparently and checked for robustness
The paper reports the probability mass on the answer letters for each model (0.77 for Qwen2.5-Omni, at least 0.96 for the others). It checks sampled one-word answers against letter probabilities (86% vs 84% single-cue share), two further option orders, and a different probability floor. It calibrates with temperature and per-emotion bias before pooling. Most published omni-model emotion evaluations do none of these checks.
**Evidence Anchor**: `text: §5.2 p.3 "With sampled one-word answers instead of letter probabilities (Qwen2.5-Omni, 600 CREMA-D clips), the single-cue share is 86%"`

### S3: The conflict analysis separates "misreads the face" from "under-weights the face"
CA-MER and similar work attribute audio over-reliance under conflict to fusion or attention imbalance. The paper's dubbing test shows that, even if a model always followed its own face-only answer, the face would win in only 18–42% of pairs. A face-misreading explanation is therefore enough to account for the low face-win rate. This finding matters directly for the attention-rebalancing remedies proposed in that literature.
**Evidence Anchor**: `text: §5.3 p.4 "even always following its own face-only answer would let the face win in only 18–42% of pairs"`

### S4: Fine-tuning test includes appropriate controls
The fine-tuning test uses held-out actors, a shuffled-target control, a majority-label comparison and three seeds. The paper also states openly that the fine-tuning gains may partly reflect learning CREMA-D raters' label conventions.
**Evidence Anchor**: `table: Table 3 — shuffled targets −2.20/−2.38/−2.34 vs vote distributions −1.66/−1.81/−1.59`

---

## Weaknesses *

### W1: Dataset choice limits the "mostly the face" and "voice" conclusions to posed, lexically neutral speech
**Problem**: CREMA-D and RAVDESS are both acted, studio-recorded portrayals of a few fixed, emotionally neutral English sentences, with frontal, exaggerated faces. In this setting the face is by construction the stronger cue: the CREMA-D authors' own validation shows higher visual-only than audio-only recognition, and the paper confirms 0.99 vs 0.49 bits. On in-the-wild MER data (MER2023–2025, MELD, the MERBench datasets) the acoustic and lexical channels are often at least as informative as the face, and omni models lean heavily on the words [20]. Here the "voice" condition removes the lexical channel entirely. The finding that two thirds of the gap comes from the face, and the advice to target cue judgement first, may therefore reverse on natural conversational data. The Limitations section mentions this only in one sentence. The Abstract, Contributions and Conclusion state the finding without the qualifier.
**Evidence Anchor**: `text: §6 p.6 "Both datasets show actors portraying emotions in a few fixed English sentences, and the face's share of the gap may depend on this."`
**Why it matters**: Practitioners will read the conclusion "progress ... should target how each cue is judged first and fusion second" as general guidance for omni-model emotion recognition. The evidence supports it only for posed, lexically neutral data.
**Suggestion**: Qualify the Abstract's last sentence and the Conclusion with "on posed, lexically neutral portrayals". In Sec. 6, state explicitly that the lexical channel is absent by design, and that on natural data the voice path includes words, so the face/voice split and the "voice lost at read-out" finding may differ. If any dataset with per-modality ratings of spontaneous speech is available, name it as the target for future work. Otherwise, state that the absence of such data is the main obstacle.
**Severity**: Major
**Confidence**: 5 — core expertise: MER datasets and modality contributions

### W2: Model set is homogeneous, and emotion-tuned omni models are missing
**Problem**: All four models are general-purpose 7–8B models on Qwen-family language models. The paper cites Qwen3-Omni [2], R1-Omni [14] and Emotion-LLaMA [3] but evaluates none of them. It also omits the emotion-tuned Qwen2.5-Omni derivatives of 2025–2026, for example EmoOmni (Findings of ACL 2026, built on Qwen2.5-Omni-7B) and HumanOmni/R1-Omni. These are the models a practitioner would actually use for emotion. If emotion tuning already closes the single-cue gap but leaves a combination gap, the paper's recommendation would be reversed for exactly the models that matter most to this audience. Contribution 1 is phrased as a property of "omni-modal models".
**Evidence Anchor**: `text: §3 p.2 "All four are general-purpose models of 7–8B parameters built on Qwen-family language models; none is tuned for emotion."`
**Why it matters**: With a single backbone family, the "consistent across four models" result is weaker evidence than four independent architectures would provide. Without an emotion-tuned model, it is unclear whether the finding still holds once a model has been trained on emotion data.
**Suggestion**: Add at least one emotion-tuned omni model, such as R1-Omni or an EmoOmni-style Qwen2.5-Omni derivative, ideally with a non-Qwen backbone. Report the split as one more row in Fig. 2 or Table 2; the letter read-out already supports this. If space or compute does not allow it, state in the Abstract and Contributions that the result holds for general-purpose, Qwen-based open models, and add a Limitations sentence on emotion-tuned models.
**Severity**: Major
**Confidence**: 4 — core expertise: omni-modal emotion models

### W3: Related work omits contrary and closely related findings on modality dominance
**Problem**: Related work states that CA-MER and EmoMM find such models "over-rely on audio or neglect video". Other recent work on the same model reports a visual-centric bias. Zhao et al., "Beyond Modality Collapse: Taming Guided Modality Entropy for Omni-modal Emotion Reasoning" (Findings of ACL 2026), report that vanilla Qwen2.5-Omni-7B relies disproportionately on visual cues. This paper's own face-win rates of 18–38% for Qwen2.5-Omni point the other way, so the difference needs reconciling, probably through differences in datasets or prompts. Zhang, Liang et al., "When One Modality Sabotages the Others: A Diagnostic Lens on Multimodal Reasoning" (NeurIPS 2025 workshop), is also missing. It diagnoses confident unimodal errors that override fusion on MER, MELD and IEMOCAP, which is conceptually very close to this paper's claim that answers follow the single-cue readings. The MER2024/2025 challenges and the open-vocabulary track (OV-MER) are also absent, although [10] is cited. Finally, the speech-emotion literature on training with the full distribution of ratings (e.g., the "every rating matters" line on aggregation) is not cited, even though Sec. 5.4 trains on vote distributions.
**Evidence Anchor**: `text: §2 p.2 "CA-MER [16] and EmoMM [17] find that such models over-rely on audio or neglect video when the cues conflict"`
**Why it matters**: Positioning the work as resolving "fusion fault vs misread face" requires engaging with the closest prior diagnostic work and with the evidence that points the other way. Without it, the novelty claim of contribution (4) is overstated.
**Suggestion**: Add 2–3 sentences and references. Cite Zhao et al. (ACL Findings 2026) and explain how the two results relate: dominance under conflict on natural data vs on dubbed posed clips. Cite the modality-sabotage paper and say what the human-referenced, information-theoretic split adds. Cite one distribution-label SER training reference for Sec. 5.4. Two lines in Sec. 1 can be cut to make room.
**Severity**: Major
**Confidence**: 4 — core expertise: literature checked by topic search

### W4: Fairness of the input recipe for face-only and AV conditions is under-specified
**Problem**: Three points need detail:
- **Video input.** Face-only clips are given as "silent video". For models whose recipe interleaves audio and video (Qwen2.5-Omni's audio-in-video option, MiniCPM-o's omni streaming), it is unclear whether a silent audio track is passed in or audio is disabled, and the choice can change how the visual tokens are processed.
- **Frame count.** At 1 fps, a CREMA-D clip of about 2–3 s gives the three non-Qwen models only 2–3 frames. That is a very small sample of a dynamic facial expression. The face-share robustness check at 6 fps covers Qwen2.5-Omni only, the one model already sampled at 2 fps.
- **Resolution and crop.** Resolution and face cropping are not reported.

A large part of the headline face gap may therefore come from the input pipeline rather than from the model's face judgement.
**Evidence Anchor**: `text: §3 p.2 "frames are sampled at 2 per second for Qwen2.5-Omni and 1 per second for the others, as in their recipes"`
**Why it matters**: The paper's central domain claim is that models misread the face. If the frame budget or a silent audio track limits face reading, the remedy would be a different input recipe rather than better single-cue judgement.
**Suggestion**:
- State exactly how a silent video is passed to each model: audio flag, empty track or no track.
- Report the number of frames per clip and the input resolution.
- Repeat the 6 fps check for at least one 1 fps model, preferably MiniCPM-o 4.5 or Baichuan-Omni-1.5, on the same 600 clips.

One sentence and one number in §5.2 would cover this.
**Severity**: Major
**Confidence**: 4 — core expertise: omni-model input pipelines

### W5: Possible training-data exposure to CREMA-D and RAVDESS is not discussed
**Problem**: CREMA-D and RAVDESS are among the most widely used SER and AV-emotion corpora and often appear in audio- and omni-model instruction-tuning mixtures. The paper does not discuss whether any of the four models saw these clips or their majority labels during training. Exposure would push the models towards majority labels and make them over-confident, which matches the pattern in Table 1. It would also change how the "voice information lost at the read-out" finding should be read.
**Evidence Anchor**: `absence: §3 and §6 — expected a statement on whether the evaluated models' training data include CREMA-D/RAVDESS; checked §3 Models, §3 Reproducibility, §6 Limitations`
**Why it matters**: Contamination would mean the paper partly measures memorised majority labels, not cue judgement. That bears on whether the results generalise to unseen clips.
**Suggestion**: Check the technical reports and model cards for these corpora and add one sentence per model to §3. If the information is unknown, say so in Limitations.
**Severity**: Minor
**Confidence**: 3 — adjacent: training mixtures are partly undocumented

### W6: Comparing the log-linear pool with reliability-weighted cue combination needs care
**Problem**: The statement "for Gaussian likelihoods this is a log-linear pool of the cues" carries over Ernst–Banks, which concerns continuous estimates, to categorical emotion judgements. For independent cues and a single Bayesian observer, the optimal combination has unit weights; reliability is already in the likelihoods, as §4.2 itself notes. The free exponents fitted here therefore describe a population-level, non-normative mapping. That is fine, but §2 currently implies the pool follows from reliability weighting. In RAVDESS, the same rater could also rate a recording in more than one condition, which breaks the "different raters" premise for that dataset.
**Evidence Anchor**: `text: §2 p.2 "for Gaussian likelihoods this is a log-linear pool of the cues, which generalises Massaro's multiplicative model [7] by an exponent per cue"`
**Why it matters**: This is a statement about the domain theory. Readers from the affective-science side may take the fitted weights to be reliability weights, which §4.2 says they are not.
**Suggestion**: Reword §2 to say that the log-linear pool generalises Massaro's FLMP with per-cue exponents and is used descriptively. Drop the Gaussian clause or move it into §4.2's caveat.
**Severity**: Minor
**Confidence**: 4 — core expertise: cue-integration models of emotion perception

### W7: Domain caveats on the label sets are missing
**Problem**: CREMA-D and RAVDESS contain emotions that are easy to confuse:
- In CREMA-D, raters choose "Neutral" very often in the voice-only condition (base-rate accuracy is 44%). The Baichuan-Omni-1.5 and MiniCPM-o 2.6 "Neutral" collapse is therefore partly human-like, and it is not obviously an error of the same kind as on the face.
- RAVDESS includes Calm next to Neutral, and two intensity levels for every emotion except Neutral. The per-emotion results ("largest for disgust and surprise on RAVDESS") may be driven by these artefacts of the label set.

The paper does not discuss either point.
**Evidence Anchor**: `table: Table 1 — CREMA-D A base-rate accuracy 44% vs models 43–46%`
**Why it matters**: These caveats affect how the per-emotion and "Neutral collapse" observations should be read.
**Suggestion**: Add one sentence noting the Calm/Neutral confusion and the voice-only "Neutral" prior in CREMA-D. Optionally, report the RAVDESS split separately for normal and strong intensity in one line.
**Severity**: Minor
**Confidence**: 4 — core expertise: CREMA-D/RAVDESS annotation

---

## Detailed Comments *

### Title & Abstract
- The title is accurate. The Abstract's final sentence ("For these models, ... limited mainly by how each cue is judged") is properly hedged by "for these models", but it should also mention posed data (W1).

### Introduction
- The motivation is clear and the question is well posed. Contribution (4), which presents the framework as reusable for "any dataset with per-condition ratings", is fair. Such datasets are rare, and naming them would help.

### Literature Review / Theoretical Framework
- See W3 for missing work. All cited works I checked by title exist with the stated titles (EmoMM, CA-MER, "Represented but ignored", the VLM biased-Bayesian-observer paper, and the ICASSP 2025 "Stimulus modality matters" paper).
- [24] (Chou et al.) is the closest prior use of CREMA-D per-modality ratings. The distinction drawn (training vs diagnosis) is accurate.
- See W6 on the theoretical framing.

### Methodology / Research Design
- For an LLM evaluation, the read-out is about as fair as it can be: letters, renormalisation, and calibration fitted on other folds. Qwen2.5-Omni's 0.23 of probability mass falling outside the letters should be described briefly (what are those tokens?), since renormalising can hide a systematic refusal or a different answer format.
- The prompt names the condition ("Listen to this audio clip"). It would help to say whether results change if the condition is not named.
- See W4 on input recipes.

### Results / Findings
- The results are clearly presented. Table 2 is dense but useful.
- §5.4's claim that face information "is not made available in the frozen model's states" relies on linear probes. A non-linear probe would make it stronger, but this is a point for the methodology reviewer.

### Discussion
- The EU AI Act remark is broadly correct: emotion recognition in workplaces and education is prohibited, with medical and safety exceptions. "Prohibited, with narrow exceptions" would be more precise than "restricted".
- The Limitations section is honest. It should add emotion-tuned models (W2), contamination (W5) and the absence of the lexical channel (W1).

### Conclusion
- "progress ... should target how each cue is judged first" should be scoped to the models and data tested (W1, W2).

### References
- References are recent and appropriate. [11] MERBench is listed as TPAMI 2026; check that the volume and page details are final. [13] EmoBench-M is listed at ACM MM 2026; check the venue.

---

## Questions for Authors *

1. How is a face-only ("silent video") clip passed to Qwen2.5-Omni and to MiniCPM-o: with the audio-in-video flag off, with a silent track, or without a track? How many frames does a typical CREMA-D clip contribute at 1 fps, and at what resolution?
2. Does the single-cue-dominant split, and the face share, hold for an emotion-tuned omni model such as R1-Omni or a Qwen2.5-Omni emotion derivative?
3. Were CREMA-D or RAVDESS (audio or video) part of any evaluated model's training data, according to their reports?
4. How do you reconcile your low face-win rates for Qwen2.5-Omni with recent reports of a visual-centric bias in the same model on natural MER data?

---

## Minor Issues

### Language / Grammar
- p.2 l.146: "Baichuan-Omni-1d5" is the Hugging Face repository name and is correct as written, but readers may take it for a typo; set it in monospace.

### Citation Format
- [9] (the MiniCPM-V paper) is cited for MiniCPM-o 2.6 together with the model card [31]. Clarify which describes the omni model.

### Figures and Tables
- Fig. 3 leaves out MiniCPM-o 2.6, and MiniCPM-o 4.5 appears in panel (a) but not in (b). One line in the caption explaining why would help.
- Fig. 2(c): the legend markers are hard to tell apart in greyscale.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition human targets and the single-cue/combination split are new for omni-model MER |
| Methodological Rigor (25%) | 74 | Strong | Careful read-out and calibration; input-recipe details and frame budget unclear |
| Evidence Sufficiency (25%) | 66 | Adequate | Two posed datasets and four same-family models limit generality |
| Argument Coherence (15%) | 80 | Strong | Claims mostly scoped; Conclusion slightly over-generalises |
| Writing Quality (15%) | 80 | Strong | Dense but clear |
| Literature Integration (optional) | 64 | Adequate | Misses contrary modality-dominance evidence and the closest diagnostic work |
| Significance & Impact (optional) | 72 | Strong | Useful for benchmark design; practical impact depends on generalisation |
| **Weighted Average** | 74 | **Minor** | |
