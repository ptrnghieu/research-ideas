# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-17
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 2 (Domain)

### Reviewer Identity *
Researcher in multimodal emotion recognition (MER challenge series, MERBench, AffectGPT, Emotion-LLaMA) and in evaluating omni-modal LLMs.

### Review Focus *
How the paper is positioned against recent MER and omni-LLM emotion work, and whether its related-work statements are accurate. Whether the letter-probability read-out and the model input recipes are fair, particularly for the single-cue conditions. Whether the chosen models and datasets support the general claims about "omni-modal models" and "the face".

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

### Confidence Score *
4

### Summary Assessment *
The paper scores four open omni-modal LLMs (Qwen2.5-Omni, MiniCPM-o 4.5/2.6, Baichuan-Omni-1.5) against human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS. It splits the audio-visual gap to people into a "perception" part (H−R) and a "combination" part (R−M) and reports that perception accounts for 69–100% of the gap, about two thirds of it from the face. LoRA fine-tuning of Qwen2.5-Omni on single-cue votes transfers to AV judgements, while AV-only training barely transfers back. Scoring models against per-condition vote distributions is, as far as I know, new for omni-modal LLMs. The diagnostic is well built and is checked in many ways (Shapley order, three combiners, calibration, sampled answers, letter-mass filtering). From a domain standpoint, three problems limit what the paper can claim. (i) The closest recent work on audio-visual conflict and modality reliance in emotion MLLMs is not discussed (CA-MER, AV-EMO-Reasoning, Omni-Emotion / Emotion-LLaMAv2), and one related-work statement about MER benchmarks is inaccurate. (ii) The paper does not say how single-cue inputs were presented to models trained mainly on AV data. A missing-modality artefact could therefore be counted as "perception", and the face result depends on frame-sampling and resolution details that are not reported. (iii) The models are not diverse: all four share Qwen-family backbones, two collapse to "Neutral", no emotion-tuned model is included, and Qwen3-Omni is cited but not evaluated. Together with two posed, acted datasets, this means the general claim about "omni-modal models" and "the face" is broader than the evidence. Most of these points can be fixed within 6 pages, but (ii) needs at least one control experiment. Hence Major Revision.

---

## Strengths *

### S1: Per-condition human vote distributions are a well-chosen and under-used evaluation target
MER benchmarks and challenges (MER2023/2024, MERBench, AffectGPT/OV-MER) score models against labels. The paper instead uses the A/V/AV vote distributions that CREMA-D and RAVDESS already provide, which lets it ask *where* a model departs from people rather than only *how often*. The method transfers to any dataset with per-condition ratings, and the closing call for benchmark builders to release per-modality vote distributions (l. 322–328) is a useful recommendation for the MER community.
**Evidence Anchor**: `text: §6 l. 323–325 "encourage builders of multimodal emotion recognition benchmarks to collect several ratings per clip and to release the full vote distributions"`

### S2: The combination analysis goes beyond "which modality wins"
Existing conflict benchmarks report which modality wins. This paper asks whether a model's conflict resolution follows from its *own* single-cue judgements under a human pooling rule. That question separates "reads the face badly" from "fuses the cues badly", which the current MER literature does not separate. The pair-level check with a within-actor shuffle baseline (75–86% vs 38–69%) is a sensible control.
**Evidence Anchor**: `text: §5.3 l. 247–249 "the rule on a model's own cues names the model's top emotion in 75–86% of pairs (38–69% after shuffling pairs within actors)"`

### S3: The read-out is reported honestly, with robustness checks
The paper reports the letter mass per model (0.77 for Qwen2.5-Omni), calibrates before splitting, and compares letter probabilities with sampled free-form answers on a subset. Many MLLM emotion papers do none of this.
**Evidence Anchor**: `text: §3 l. 112–113 "These letters carry most of the probability mass (0.77 on average for Qwen2.5-Omni, at least 0.96 for the others)"`

### S4: The fine-tuning experiment includes the right controls
Training on shuffled targets, majority labels and AV-only targets, and testing on held-out actors, turns the transfer claim into a falsifiable test instead of a demonstration.
**Evidence Anchor**: `table: Table 3 — shuffled −2.50, majority −1.72, vote distributions −1.64, AV-only −1.45 (AV column)`

---

## Weaknesses *

### W1: Closest recent work on audio-visual conflict and modality reliance in emotion MLLMs is missing
**Problem**: Related Work cites general MER benchmarks [9]–[11] and two VLM ideal-observer papers [17], [18]. It does not cite the work closest to §5.3 and to the "mostly the face" result: (a) CA-MER, "Benchmarking and Bridging Emotion Conflicts for Multimodal Emotion Reasoning" (ACM MM 2025, arXiv 2508.01181), which builds video- versus audio-aligned conflict subsets and reports that MLLMs over-rely on audio in conflicts; (b) AV-EMO-Reasoning (arXiv 2510.07355), which evaluates omni-modal LLMs in audio-only, visual-only, AV and conflict conditions; (c) Omni-Emotion (arXiv 2501.09502) and Emotion-LLaMAv2 (arXiv 2601.16449), which argue that generic vision encoders in emotion MLLMs miss fine-grained facial cues and add explicit face modelling. The paper's findings (the face wins in only 18–38% of conflict pairs, and the face drives about two thirds of the perception gap) largely agree with these works. However, the manuscript presents them without that context, and the novelty statement "These studies use one presentation condition" (l. 89) does not hold for (b).
**Evidence Anchor**: `absence: §2 Related Work — expected discussion of MLLM audio-visual emotion-conflict / modality-reliance benchmarks (CA-MER, AV-EMO-Reasoning) and face-specific emotion MLLMs (Omni-Emotion, Emotion-LLaMAv2); checked §1, §2, §5.3, §6, reference list`
**Why it matters**: The paper's added value is that it explains *why* models favour the voice: they resolve conflicts as people would given their own cue readings, but read the face worse. This contribution is clearer and stronger when set against prior reports that models "over-rely on audio". Without that comparison, reviewers in the MER community will read the conflict result as a replication and the novelty claim as overstated.
**Suggestion**: Add 3–4 sentences to §2 that cite these works and state the difference: they score against single labels and report which modality wins, whereas this paper conditions on the model's own single-cue judgements and scores against human distributions. In §5.3, add one sentence noting that the low face-win rate agrees with CA-MER, and that the paper's analysis attributes it to perception rather than fusion. Correct or narrow the "one presentation condition" sentence.
**Severity**: Major
**Confidence**: 5 — core expertise: MER / emotion MLLM benchmarks

### W2: How single-cue inputs were presented is not described, so a missing-modality artefact can be counted as "perception"
**Problem**: The perception gap H−R is computed from the models' voice-only and face-only answers. Omni-modal models are trained mostly on natural AV or on separate audio and image/video data. How a "face-only" clip is presented (silent video track, video with audio stripped, prompt telling the model there is no audio) and how a "voice-only" clip is presented (audio alone, or audio with black or static frames) changes the model's answer distribution, often strongly. The paper says only "each with its published input recipe (frame rate, interleaving of audio and video, chat template and system prompt)". It does not say what the single-cue inputs looked like, what the prompt said, or whether the instructions differed between conditions. MiniCPM-o 2.6 answers "Neutral" in every CREMA-D condition, and MiniCPM-o 4.5 calls 79% of sharp faces "Neutral" (l. 262). Both are typical symptoms of input problems, such as too few frames, low resolution or the face being cropped out, rather than of perception in the sense the paper intends.
**Evidence Anchor**: `text: §3 l. 105–108 "each with its published input recipe (frame rate, interleaving of audio and video, chat template and system prompt)"`
**Why it matters**: The headline claim, that the gap is a perception gap concentrated in the face, rests on the single-cue answers. If the face-only condition is out of distribution for these models (silent video), or under-sampled (CREMA-D clips are about 2–3 s at 480×360, and a 1–2 fps recipe gives only a handful of low-resolution frames), then part of what is labelled "perception of the face" is really the input regime. The §1 definition of perception as "the whole path from one cue to the model's judgement" takes in this artefact without separating it out. For a reader in the MER field, that changes the remedy: "feed faces properly" is not the same as "train better face perception".
**Suggestion**: (1) In §3, state exactly how A-only and V-only clips were passed to each model: frames per second, number of frames per clip, input resolution, whether the face was cropped, what fills the missing track, and the prompt wording per condition. (2) Add one control on one model, for example Qwen2.5-Omni on CREMA-D. Either present V-only clips with a neutral or noise audio track (or A-only clips with a static neutral face), or raise the frame rate or resolution, and report how the face share of the perception gap changes. A sentence plus one number in §5.2 "Robustness" is enough. (3) In the limitations, say that "perception" includes how each cue is presented to the model.
**Severity**: Major
**Confidence**: 4 — core expertise: omni-LLM evaluation; direction of the effect is not certain without the authors' inputs

### W3: Model choice does not support claims about "omni-modal models" in general
**Problem**: All four models are built on Qwen-family language models (as the paper acknowledges, l. 330). Two of them, MiniCPM-o 2.6 and Baichuan-Omni-1.5, collapse to "Neutral" on much of CREMA-D, so the combination tests in §5.3 cannot be run for them (l. 230–232, 250–251). As a result, the "unaltered clips" and pair-level results rest on effectively two models. Qwen3-Omni is cited as an omni-modal model [2] but not evaluated, although it is the obvious current open model in the family. No emotion-tuned MLLM (Emotion-LLaMA [3], AffectGPT [11]) is evaluated either, although these are the models the MER community would expect, and their face- and AU-oriented training bears directly on the "mostly the face" claim.
**Evidence Anchor**: `text: §6 l. 329–331 "All four models are open models built on Qwen-family language models, and fine-tuning was tested on one of them."`
**Why it matters**: The title, abstract and conclusion speak of "omni-modal models". If the face deficit comes from shared backbones or shared vision encoders (for example SigLIP-type encoders without face-specific training), it is a property of one model lineage, not of the class. An emotion-tuned model is the natural test of whether the perception gap closes with emotion-specific training, which is the remedy the paper proposes.
**Suggestion**: Either (a) add Qwen3-Omni and one emotion-tuned AV model (Emotion-LLaMA or AffectGPT; letter read-out is possible for both) to Table 1 and Fig. 2, or (b) narrow the claims in the title, abstract and conclusion to "four open Qwen-family omni-modal models". Option (b) costs no space. Also mark the two collapsed models in Fig. 2 so readers can see that their splits are dominated by a constant answer.
**Severity**: Major
**Confidence**: 5 — core expertise: emotion MLLMs

### W4: Posed, acted datasets with neutral sentences limit the "face" conclusion
**Problem**: CREMA-D and RAVDESS contain posed expressions by actors, with lexically neutral sentences (CREMA-D) or two fixed sentences (RAVDESS), frontal faces and studio conditions. On such data people are much more accurate from the face than from the voice (Table 1: human reference V > A on both datasets). The human pooling rule therefore gives the face weight 1.5, and the face naturally dominates the perception gap. In naturalistic MER data (MER2023/24, MAFW, DFEW, MELD), faces are often small, occluded or turned away, and much of the emotional information sits in speech content, which these datasets remove by design. The paper presents "mostly the face" and "perception first" as general conclusions without this qualification.
**Evidence Anchor**: `text: §7 l. 342–344 "progress towards human-like audio-visual emotion judgement should target perception first and fusion second"`
**Why it matters**: The practical recommendation is aimed at model builders whose target data is naturalistic. Whether the face-dominated perception gap holds there is untested, and the posed and exaggerated facial displays in the datasets make the face an unusually reliable cue for people.
**Suggestion**: Add one sentence to the limitations: both datasets are posed and lexically neutral, so the face/voice split and the combination weights reflect that regime, and naturalistic MER corpora lack per-modality vote distributions. In §1 or §7, state the conclusion as conditional on this setting. A short note that the lexical channel, which omni-LLMs can exploit, is absent by design would also help readers in the field.
**Severity**: Minor
**Confidence**: 5 — core expertise: MER datasets

### W5: Letter read-out: option order and label set relative to the human task are not reported
**Problem**: The read-out takes first-token probabilities over option letters. Two points that matter for fairness are not reported. First, whether option order or letter assignment was fixed or permuted across clips; MLLMs have strong letter and position priors. Second, whether the option list matched what the human raters saw in each dataset (wording, the inclusion of "Neutral" and "Calm" in RAVDESS, and any "other / none" option). The per-emotion bias calibration [23] absorbs a constant label prior, but not an interaction between position and content. For Qwen2.5-Omni, 23% of the probability mass is off the letters, and the paper does not say whether the letter probabilities were renormalised. The free-form check covers only one model and 600 clips.
**Evidence Anchor**: `text: §3 l. 109–111 "Each clip is shown with the emotion options labelled by letters, and the model is asked for a letter."`
**Why it matters**: Single-cue answers enter both the perception and the combination estimates. A position bias that differs between conditions (because the inputs differ) would appear as a perception difference.
**Suggestion**: In §3, add one sentence stating the option wording, that it matches the raters' options, whether order was fixed or permuted, and that letter probabilities were renormalised. If order was fixed, report the perception share under two or three permutations for one model; one number is enough.
**Severity**: Minor
**Confidence**: 4 — core expertise: LLM evaluation of emotion; exact effect size unknown

### W6: Related-work statements are inaccurate or overstated
**Problem**: (a) "Challenges and benchmarks for multimodal emotion recognition [9]–[11] evaluate such models against one label per clip". AffectGPT / MER-UniBench [11] use open-vocabulary, multi-label emotion sets and include fine-grained and descriptive evaluation, so "one label per clip" is not accurate for [11]. (b) "Audio-language models are known to under-use prosodic information that their encoders represent [12]" rests on a single recent preprint; "known" is stronger than one study supports. (c) The soft-label and rater-disagreement literature in speech emotion recognition is missing: Chou and Lee's work on distribution and all-inclusive label aggregation on MSP-Podcast, and AmbER2. Only LLM-specific papers are cited for "human label variation".
**Evidence Anchor**: `text: §2 l. 79–80 "Challenges and benchmarks for multimodal emotion recognition [9]–[11] evaluate such models against one label per clip"`
**Why it matters**: Mischaracterising the benchmark literature exaggerates the gap the paper fills and will be noticed by MER reviewers. Leaving out the SER soft-label literature makes the distributional scoring look newer than it is.
**Suggestion**: Rephrase (a) as "against one or a few labels per clip, without per-modality human distributions". Change (b) to "have been shown to". Add one sentence with one or two citations from the SER soft-label literature.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W7: The fine-tuning remedy is shown on one model and one dataset, but the abstract states it generally
**Problem**: The abstract and §6 say that single-cue human votes "improve both kinds of judgement". The evidence is one model (Qwen2.5-Omni), one dataset (CREMA-D, with held-out actors from the same corpus), and a single seed for the reverse direction. There is no cross-corpus test (for example, train on CREMA-D and test on RAVDESS), although the data are at hand. The AV-only adapter also reaches the same AV score as full training (−1.45 vs −1.44) and does better than single-cue-only training (−1.64). For practitioners whose target is AV judgement, AV votes are therefore the more efficient signal. The text says this in §5.4 but does not carry it into the abstract.
**Evidence Anchor**: `table: Table 3 — AV column: A+V only −1.64; AV only (1 seed) −1.45; A, V and AV −1.44`
**Why it matters**: Domain readers will take the abstract as a data-collection recommendation. Its scope should match the evidence.
**Suggestion**: In the abstract and conclusion, add "on CREMA-D with Qwen2.5-Omni". If space allows, add one row evaluating the CREMA-D-trained adapters on RAVDESS AV clips; the emotion sets overlap in 6 of 8 classes.
**Severity**: Minor
**Confidence**: 4 — core expertise; the cross-corpus result could go either way

---

## Detailed Comments *

### Title & Abstract
- The title promises a diagnosis "in omni-modal models". Given W3, the scope is four Qwen-family open models; consider "in open omni-modal models".
- The abstract is clear. The fine-tuning sentence should say which model and dataset it covers (W7).

### Introduction
- Good motivation, and the question (perception vs fusion) is crisp. Defining "perception" as the whole path from cue to answer (l. 40–43) is honest, but given W2 it should say explicitly that this path includes how a single cue is presented to the model.

### Literature Review / Theoretical Framework
- See W1 and W6. The cue-combination framing (reliability weighting [16], [5]) is appropriate. For categorical distributions, the log-linear pool is better motivated as a product of experts / naive-Bayes combination of conditionally independent cues. The "Gaussian likelihoods" argument (l. 93) concerns continuous estimates and is only a loose analogy here.
- The VLM ideal-observer papers [17], [18] are good context. The emotion-MLLM conflict papers are the more direct comparison.

### Methodology / Research Design
- Fairness of the input recipe (W2) and of the read-out (W5) are the main domain issues.
- The RAVDESS caveat (the same raters across conditions, l. 332–333) is important for the human pooling rule. It would help to say whether it biases the human weights, for example by making AV votes depend on earlier A or V exposure.

### Results / Findings
- Table 1 is informative. The accuracy rows are a helpful bridge to the MER audience.
- Fig. 4 shows only two or three models per panel. The caption should say why (collapse to "Neutral").
- The probe result (l. 268–282), that face votes are decodable from the final layer but not from mean-pooled vision-encoder features, fits a "read-out, not encoding" account. Mean pooling over frames is a weak probe of a vision encoder for faces, though (expression is local and brief). A per-frame or attention-pooled probe would make "the failure lies at least partly after encoding" more convincing. At minimum, mention the pooling caveat.

### Discussion
- The recommendation to release per-modality vote distributions is valuable. The discussion should engage with CA-MER and AV-EMO-Reasoning (W1).
- The limitations should add the posed-data and input-presentation caveats (W2, W4).

### Conclusion
- "Target perception first" is supported within the tested regime. Narrow it as in W3 and W4.

### References
- I checked [10], [12]–[15], [17] and [18] against arXiv and Crossref; titles, identifiers and years match. [10] MERBench is the 2026 TPAMI version.
- The reference list is short. Room exists for the 4–6 additions suggested in W1 and W6.

---

## Questions for Authors *

1. How exactly were voice-only and face-only clips given to each model: what fills the missing track, how many frames per clip at what resolution, whether the face was cropped, and was the prompt identical across conditions? Did you check whether the face share of the perception gap changes when face-only clips carry a neutral audio track or are sampled more densely?
2. Was option order fixed across clips? Did the option list (wording, presence of "Neutral" / "Calm", any "none of these" option) match what CREMA-D and RAVDESS raters saw? Were letter probabilities renormalised over the options?
3. Why were Qwen3-Omni and an emotion-tuned model (Emotion-LLaMA or AffectGPT) not included? If you have even partial results, does an emotion-tuned model show a smaller face perception gap?
4. Does the CREMA-D-trained single-cue adapter improve AV log-likelihood on RAVDESS?

---

## Minor Issues

### Language / Grammar
- l. 3–4: "where do their judgements part from people's?" Idiomatic, but "diverge from" is clearer for an international audience.
- l. 253–254: "only training that includes audio-visual clips removes it". Table 3 shows A+V+AV reaching −1.44, but the claim that the combination gap is "removed" is stated only in the text; give the number.

### Citation Format
- [8] is the MiniCPM-V paper, cited for MiniCPM-o 2.6 together with the model card [22]; acceptable, but cite [22] first.
- [21], [22]: model-card references are fine; add access dates.

### Figures and Tables
- Fig. 2: mark the models whose answers collapse to "Neutral", since their decompositions are not comparable.
- Fig. 2(c): the x-axis starts at 40%; state in the caption that 50% means voice and face contribute equally.
- Table 2: state that the H column is model-independent (it is the human-only combiner), to avoid confusion with the H predictor in Fig. 1.

### Layout
- Fig. 4 legend entries "human pooling rule on people's votes" and "people" are easy to confuse; the dashed line could be labelled "people (observed)".

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | First per-condition distributional diagnosis of omni-LLM emotion judgement; novelty partly overstated without CA-MER / AV-EMO-Reasoning |
| Methodological Rigor (25%) | 68 | Adequate | Many robustness checks; single-cue input presentation and option order unreported |
| Evidence Sufficiency (25%) | 62 | Adequate | Two models usable for combination tests; one model and one dataset for fine-tuning; posed data only |
| Argument Coherence (15%) | 80 | Strong | Clear question, decomposition and narrative |
| Writing Quality (15%) | 80 | Strong | Dense but precise |
| Literature Integration (optional) | 55 | Weak | Misses the closest MER conflict/modality work and SER soft-label work; one inaccurate statement |
| Significance & Impact (optional) | 72 | Adequate | Useful diagnostic and data recommendation for the MER community |
| **Weighted Average** | 72 | **Major** | Fixable mostly in text; W2 needs one control |
