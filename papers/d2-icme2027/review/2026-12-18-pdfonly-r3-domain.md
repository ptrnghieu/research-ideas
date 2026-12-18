# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 2 (Domain)

### Reviewer Identity *
I work on multimodal emotion recognition (MER challenge series, MERBench, AffectGPT/OV-MER, Emotion-LLaMA) and on evaluating omni-modal LLMs. I know CREMA-D and RAVDESS, their rating protocols, and the usual input recipes of Qwen-Omni, MiniCPM-o and Baichuan-Omni well.

### Review Focus *
I look at how the paper is positioned in the MER/MLLM literature and whether its related-work statements are accurate. I also look at whether the letter-probability read-out and per-model input recipes are fair, whether the model and dataset choices support the general claims, and whether the domain statements are correct.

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
The paper scores four open omni-modal LLMs (Qwen2.5-Omni, MiniCPM-o 4.5/2.6, Baichuan-Omni-1.5) against human vote distributions collected separately for voice-only, face-only and audio-visual presentations in CREMA-D and RAVDESS. It uses a log-linear human pooling rule and a Shapley split to divide the AV gap into a "perception" gap and a "combination" gap. It finds that the perception gap is 69–100% of the total and comes mostly from the face. LoRA fine-tuning on vote distributions, from either single-cue or AV clips, mostly repairs the single-cue judgement. From the MER side this is a well-made and original use of a resource the community has largely ignored (per-modality rating distributions). It is much more informative than another single-label accuracy table, and the robustness checks (pooling rules, split order, calibration, probability floor, sampled answers) are unusually thorough for a 6-page paper.

The domain weaknesses fall on the headline claims rather than the machinery:
- The "mostly the face" finding is confounded by the input recipe: 1–2 frames per second on 2–4 s clips is 2–8 frames, while raters watched full-rate video.
- No emotion-tuned model (Emotion-LLaMA, AffectGPT, R1-Omni/HumanOmni) and no Qwen3-Omni (cited as [2]) is tested, so "omni-modal models" really means "four Qwen-backbone general models".
- Two posed, North-American, lab-recorded datasets cannot support the unqualified conclusion in the abstract.
- The paper does not engage CA-MER's competing account of audio over-reliance (token imbalance, i.e. a fusion-side cause).

All of these can be fixed within 6 pages with one ablation and some rescoping. Hence Major Revision, leaning positive.

---

## Strengths *

### S1: The right data for a question the MER literature cannot answer
Using per-condition rating distributions (A, V, AV) from CREMA-D and RAVDESS to score MLLMs is new for multimodal LLM evaluation. MER benchmarks (MER2023/24, MERBench, AffectGPT/OV-MER, CA-MER) score against one label or label set per clip. Prior use of CREMA-D's per-modality ratings ([18]) was for training speech emotion recognisers, not for diagnosing multimodal models. The paper positions this correctly and turns it into a single-unit decomposition.
**Evidence Anchor**: `text: §2 "Per-modality ratings of CREMA-D have been used to train speech emotion recognisers [18], but not to diagnose multimodal models"`

### S2: Scoring in bits per human vote with base-rate and human references
Table 1 reports both log-likelihood and "agreement with a random rater", against base rates and a leave-one-rater-out human reference. This exposes failures that accuracy against the intended label would hide, for example the CREMA-D voice-only condition, where models do no better than the most common answer. The paper also states honestly that the human reference is not an upper bound.
**Evidence Anchor**: `table: Table 1 — CREMA-D A column, models −3.14 to −4.37 vs base rate −2.27; accuracy 43–46% vs base 44%`

### S3: Robustness of the split to the combiner and to the read-out
The authors test the most obvious objection, that a mis-specified log-linear pool inflates the perception gap, with per-emotion and neural combiners (Table 2). They also check sampled one-word answers against letter probabilities and high-letter-mass subsets (§5.2 Robustness). The combination gap does grow on RAVDESS (up to 0.55 bits), and the paper reports this rather than hiding it.
**Evidence Anchor**: `table: Table 2 — network combiner, RAVDESS perception share 69–77% vs 87–100% log-linear`

### S4: Conflict test that separates the readout account from a fusion bias
The dubbed-clip analysis (§5.3, Fig. 4b) shows that the models' low face-win rate (17–38%) follows from their own single-cue answers under four different combination rules. This is a sharper test than CA-MER-style conflict accuracy against one label. The paper is also explicit that the human 61–69% is a model prediction, not a measurement.
**Evidence Anchor**: `figure: Fig. 4(b) — model's own answer 0.33/0.38 vs human rule on model cues 0.34/0.35 vs on people 0.61`

### S5: Fine-tuning test with appropriate controls
The intervention in Table 3 has a shuffled-target control, a majority-label comparison, three seeds and an AV-only arm. The AV-only arm improves single-cue answers it never saw, which supports the claim that a shared single-cue read-out is what changes. The majority-label row is also useful to the MER community, which mostly trains on single labels.
**Evidence Anchor**: `table: Table 3 — AV-only training: A −1.73, V −1.87 vs zero-shot −2.04/−2.02`

---

## Weaknesses *

### W1: "Mostly the face" is confounded by sparse frame sampling
**Problem**: Frames are sampled at 2 fps (Qwen2.5-Omni) or 1 fps (others). CREMA-D clips are about 2–3 s and RAVDESS speech clips about 3–4 s, so the models see roughly 2–8 frames. Human face-only raters saw the full-rate video. Facial expressions of emotion are dynamic: apex frames, onsets and mouth movements matter. A face-perception gap is exactly what aggressive temporal subsampling would produce. CREMA-D videos are also low-resolution (480×360) with a non-cropped face, and the vision encoders downsample further. The frozen-encoder probe in §5.4 uses mean-pooled features, which also discards temporal dynamics.
**Evidence Anchor**: `text: §3 "frames are sampled at 2 per second for Qwen2.5-Omni and 1 per second for the others, as in their recipes"`
**Why it matters**: The face accounts for 61–69% of the perception gap (Fig. 2c), and the conclusion says progress should "target perception first", above all the face. If much of this comes from the published recipe's frame budget, the diagnosis is about the input pipeline, not the models' face reading. That would be a different (still useful) message.
**Suggestion**: Run one ablation on Qwen2.5-Omni (and ideally Baichuan), V and AV conditions, CREMA-D test actors. Increase the frame rate (for example 4–8 fps, or all frames up to the context limit) and/or add a face-cropped input. Report the change in the V-condition score and the face share of the perception gap; one row in Table 1 or a sentence in §5.2 is enough. Rephrase "as in their recipes" as a deliberate choice and state the frame count per clip. For the encoder probe, use attention or temporal pooling, or say that mean pooling is a lower bound.
**Severity**: Major
**Confidence**: 4 — core expertise: video MER input pipelines

### W2: Model set excludes emotion-tuned and current-generation omni models
**Problem**: All four models are general-purpose and, by the authors' account, built on Qwen-family LLMs. No emotion-tuned MLLM is evaluated, although the paper cites Emotion-LLaMA [3] as the representative of "strong emotion recognition", and AffectGPT [12] exists. R1-Omni and HumanOmni are also absent; they are omni models trained specifically on emotion (RLVR on MAFW/DFEW-style data). Qwen3-Omni is cited [2] but not tested. Emotion-LLaMA in particular uses dedicated facial encoders (MAE/VideoMAE features), which directly tests the face-perception account.
**Evidence Anchor**: `text: §3 "We study Qwen2.5-Omni-7B (Qwen2.5-Omni) [1], MiniCPM-o 4.5 [24], MiniCPM-o 2.6 [9], [25] and Baichuan-Omni-1.5 [8]"`
**Why it matters**: The title and abstract claim results about "omni-modal models". Single-label emotion supervision is the obvious remedy the MER community already applies. Table 3 shows that majority-label training helps substantially, so whether existing emotion-tuned models already close the perception gap decides whether the paper's diagnosis is new news.
**Suggestion**: Add at least one emotion-tuned model, preferably R1-Omni/HumanOmni (omni, open) or Emotion-LLaMA, and Qwen3-Omni, even on CREMA-D only, as rows in Table 1 and Fig. 2. If that is impossible, rename the scope ("four general-purpose open omni-modal models") in the title or abstract. Then explicitly frame the majority-label row of Table 3 as a proxy for MER-style training.
**Severity**: Major
**Confidence**: 4 — core expertise: MER MLLMs

### W3: Conclusions are generalised beyond two posed, lab-recorded datasets
**Problem**: CREMA-D and RAVDESS are acted, frontal, studio-recorded and North-American English, with lexically neutral scripted sentences (12 and 2 sentences). In such data, exaggerated posed faces are highly informative, which is why the human rule weights the face at 1.5× the voice. In in-the-wild MER data (MER2023/24, MAFW, MELD-style TV clips), audio and text are often the more informative cues, and the MER literature, including MERBench, reports that. The abstract nevertheless closes with the general statement that human-like AV emotion judgement "is thus limited mainly by perception". The Limitations section names model family and population-level pooling, but not dataset ecology.
**Evidence Anchor**: `text: Abstract "Human-like audio-visual emotion judgement is thus limited mainly by perception."`
**Why it matters**: Readers from the MER community will reasonably ask whether "face perception is the bottleneck" transfers to the in-the-wild settings where omni models are actually deployed. The face dominance of the human rule is itself a property of posed datasets.
**Suggestion**: Qualify the abstract and conclusion ("on posed, lab-recorded audio-visual speech"). Add one sentence to §6 on dataset ecology: posed vs spontaneous, no lexical content, North-American raters (both datasets also have demographically narrow rater pools). If space allows, report AV-only scoring on an in-the-wild set with multiple annotators to show the models' AV gap is not specific to posed data.
**Severity**: Major
**Confidence**: 4 — core expertise: MER datasets

### W4: Fairness of the first-token letter read-out is shown for only one model and one prompt
**Problem**: The read-out is the probability of the option letter at the first answer token, with a fixed emotion order. For Qwen2.5-Omni only 0.77 of the mass falls on the letters. The paper states that the failure lies "mainly in the read-out" (§5.4), and that two models collapse to "Neutral" on CREMA-D. Together these suggest that the measured single-cue answers may be sensitive to the prompt and to option order. The sampled-answer check covers one model on 600 clips. Per-emotion calibration absorbs a constant position bias, because the order is fixed. It does not test whether the collapses to "Neutral" or the low face certainty are artefacts of the letter-format prompt. Recent MER evaluation (AffectGPT, OV-MER) favours free-form or open-vocabulary answers for exactly this reason.
**Evidence Anchor**: `text: §3 "lists the dataset's emotions in a fixed order, labelled by letters; the model is asked for a letter"`
**Why it matters**: "Perception gap" is defined as everything from encoder to answer. If prompt format drives a large part of it (for example MiniCPM-o 2.6's "Neutral" answers), a reader could mistake an evaluation-protocol effect for a model property, and the "perception first" recommendation would be misdirected.
**Suggestion**: Report two cheap controls, even in one sentence each:
- (a) a permuted or reversed option order for all four models on a subset;
- (b) the sampled-answer or verbalised-distribution check for MiniCPM-o 2.6 and Baichuan, the collapsing models.

State where Qwen's missing 0.23 mass goes, for example emotion words or "The". Also consider renaming "perception gap" to "single-cue judgement gap" in the title or abstract. The paper's own §5.4 says the information is decodable and the failure is in read-out. For MER readers, "perception" suggests the encoders, which §5.4 argues against for voice.
**Severity**: Major
**Confidence**: 4 — core expertise: MLLM evaluation protocols

### W5: Related work does not engage the competing fusion-side account of conflict behaviour
**Problem**: §2 summarises CA-MER [13] only as showing that models "over-rely on audio when voice and face conflict". CA-MER, and follow-ups reporting the same audio bias, attribute it largely to an imbalance in audio and video token counts and attention, which is a fusion and attention cause. They propose attention reallocation (MoSEAR) as the fix. That is precisely the alternative this paper rejects in §5.3, and the paper's own finding (favouring the face less because of reading it worse) is the opposite causal story. Related diagnostic work on "modality sabotage" in MER (Zhang et al., 2025, on MER/MELD/IEMOCAP) and the large MLLM emotion benchmarks (EmoBench-M, MME-Emotion, OV-MER) are not cited. The statement that MER benchmarks say "how often a model fails but not where" also overlooks MERBench's unimodal/multimodal ablations and MER2023's modality-robustness track.
**Evidence Anchor**: `text: §2 "CA-MER [13] shows that such models over-rely on audio when voice and face conflict, judged against a single label."`
**Why it matters**: The paper's strongest contribution to MER is to adjudicate between "read the face worse" and "attend to the face less". Without stating that CA-MER proposes the latter, a reader cannot see that the paper offers evidence against an existing fusion-side explanation.
**Suggestion**: Rewrite the CA-MER sentence in 2–3 lines: state their token-imbalance and attention explanation and the attention-reallocation remedy, and say that §5.3 tests it. Cite one MER modality-diagnostic paper (for example the modality-sabotage work) and one recent MLLM emotion benchmark. Soften "but not where" to "against a single label, which cannot separate per-cue misreading from fusion". This fits within existing space by trimming the cue-combination paragraph.
**Severity**: Minor
**Confidence**: 5 — core expertise: MER literature

### W6: Missing relation to soft-label and distributional emotion evaluation in affective computing
**Problem**: The "human label variation" paragraph cites NLP work [6], LLM work [15]–[17] and one ICASSP paper [18]. It omits the established affective-computing literature that trains and evaluates against rating distributions or soft labels (for example the work of Chou and Lee on using every rating and minority views, and soft-label and label-distribution learning for speech emotion recognition on MSP-Podcast and IEMOCAP).
**Evidence Anchor**: `absence: §2 Human label variation — expected citations to soft-label / distributional SER evaluation in affective computing; checked §2, §4.1, §6, reference list`
**Why it matters**: The ICME/affective-computing audience will see the bits-per-vote score as an instance of known distributional evaluation. Positioning it there makes the novelty clearer: per-condition distributions and the decomposition, not distributional scoring itself.
**Suggestion**: Add one sentence with 1–2 citations, and say explicitly that the novelty is per-condition scoring plus the split.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W7: Dataset descriptions omit protocol details that matter for the human reference
**Problem**: §3 does not say:
- whether raters could choose options beyond the listed emotions. I believe the RAVDESS validity task offered a "none of these" type option. If so, how were such votes handled, given that the model is forced to choose among the 8 emotions?
- how CREMA-D's intensity levels and the RAVDESS two intensities enter the analysis;
- that RAVDESS has only two sentences and that CREMA-D raters rated across modalities.

The 7,441-clip CREMA-D count (7,442 released) is also not explained. The human reference uses "four to nine votes", but §3 says about ten. Explain the discrepancy (leave-one-out and missing ratings).
**Evidence Anchor**: `dataset: CREMA-D / RAVDESS — rating response options and intensity levels not described in §3`
**Why it matters**: Response-set mismatches between raters and models directly bias the log-likelihood score and the base rates.
**Suggestion**: Add 2–3 lines to §3 on response options, vote handling and intensity; give the per-clip vote count range per dataset and condition.
**Severity**: Minor
**Confidence**: 3 — recollection of the RAVDESS protocol, to be confirmed by the authors

---

## Detailed Comments *

### Title & Abstract
- The title promises "perception", while §5.4 locates the failure "mainly in the read-out". The paper explains its definition (encoder to answer), but MER readers will read "perception" as encoder-level. Consider "single-cue judgement" or add a qualifier (see W4).
- The final abstract sentence over-generalises from two posed datasets and four Qwen-backbone models (W2, W3).

### Introduction
- The motivation is clear and the diagnostic question (perceive vs combine) is well posed. Contribution (4), a reusable framework, is fair, and the framework is indeed dataset-agnostic, given per-condition ratings.

### Literature Review / Theoretical Framework
- The cue-combination framing (Massaro & Egan, Collignon et al., de Gelder & Vroomen) is appropriate and accurately summarised. The log-linear pool as the Gaussian-likelihood optimum is a correct statement.
- The CA-MER summary is accurate as far as it goes but leaves out the fusion-side explanation the paper contradicts (W5). Missing: modality-diagnostic MER work, recent MLLM emotion benchmarks (EmoBench-M, MME-Emotion, OV-MER), emotion-specific omni models (R1-Omni/HumanOmni), and SER soft-label work (W6).
- AffectGPT [12] was published at ICML 2025; cite the venue rather than arXiv.

### Methodology / Research Design
- Per-model "published recipes" are the right default for fairness, but frame budget is the main domain confound for the face claim (W1).
- The letter read-out with per-condition temperature plus bias calibration is reasonable. Calibration fitted on other folds is good practice. Prompt and order sensitivity remain untested for 3 of 4 models (W4).
- Naming the condition in the prompt ("Listen to this audio clip ...") is sensible. Please give the exact face-only prompt, and say whether models were told the video is silent; MiniCPM-o's omni streaming mode receives silent audio otherwise.

### Results / Findings
- Table 1 is the most valuable table for the MER community. The finding that models do no better than the majority answer on CREMA-D voice-only clips is striking and worth stating in the abstract.
- The finding that models are *less* certain with both cues than with voice alone on CREMA-D (§5.1) is interesting. It would be worth checking whether it persists at higher frame rates (W1).
- The degraded-face result (blur turns faces "Neutral") matches a known neutral-default behaviour of MLLMs on faces. It supports the face-reading account, but has no human baseline, as acknowledged.

### Discussion
- The call for benchmark builders to release per-modality vote distributions is well taken and the most actionable message for MER challenge organisers.
- Limitations should add dataset ecology (posed, lab, English) and frame budget.

### Conclusion
- "Target perception first and fusion second" is supported for these models, datasets and recipes. It needs the scope qualifiers above.

### References
- The citations I checked (MERBench TPAMI 2026; CA-MER; [14], [15], [16], [18], [20] on arXiv/ICASSP) resolve to real works whose titles match the claims attributed to them. Many key comparisons rest on 2026 arXiv preprints; acceptable for a fast-moving area.

---

## Questions for Authors *

1. How do the V-condition score and the face share of the perception gap change for Qwen2.5-Omni if you raise the frame rate (for example to 4–8 fps or all frames) or give a face-cropped video?
2. Did the human rating tasks in CREMA-D and RAVDESS offer any response outside the listed emotions (for example "none of these"), and if so how were such votes treated in Eq. (1) and the base rates?
3. Does an emotion-tuned omni model (R1-Omni/HumanOmni or Emotion-LLaMA) show the same perception-dominated split, or does MER-style single-label training already close most of the face gap?
4. For MiniCPM-o 2.6 and Baichuan-Omni-1.5, does the "Neutral" collapse on CREMA-D persist with a permuted option order or free-form answers?

---

## Minor Issues

### Language / Grammar
- §1 l.40–42: the definition of "perception" as "the whole path from the encoder to the answer" should also appear in the abstract.

### Citation Format
- [12] AffectGPT: cite the ICML 2025 version.
- [24], [25]: model cards are acceptable, but give access dates.

### Figures and Tables
- Fig. 2(c): mark which models collapse to "Neutral", since their face shares are less interpretable.
- Fig. 4 covers only CREMA-D; one RAVDESS number per panel in the caption would help.
- Table 1: state the per-clip vote range used for the human reference in the caption.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 80 | Strong | First use of per-condition rating distributions to decompose MLLM AV emotion errors |
| Methodological Rigor (25%) | 68 | Adequate | Split and robustness strong; frame-rate and prompt-format confounds untested |
| Evidence Sufficiency (25%) | 62 | Adequate | 4 Qwen-backbone general models, 2 posed datasets; no emotion-tuned model |
| Argument Coherence (15%) | 75 | Strong | Consistent story; "perception" vs "read-out" terminology slightly at odds |
| Writing Quality (15%) | 80 | Strong | Dense but clear; well-structured for 6 pages |
| Literature Integration (optional) | 62 | Adequate | Misses CA-MER's competing explanation, MER diagnostic work, SER soft-label work |
| Significance & Impact (optional) | 72 | Strong | Actionable for MER benchmark builders |
| **Weighted Average** | 72 | **Major (leaning positive)** | |
