# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission (double-blind)
- **Review Date**: 2026-12-17
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role
Journal-Fit Reviewer (EIC role)

### Reviewer Identity
ICME Area Chair for multimedia affective computing. I handle audio-visual emotion recognition, multimodal LLM evaluation and human-centred multimedia papers, and I calibrate decisions against the ICME acceptance bar for 6-page papers.

### Review Focus
Fit to ICME and its readership; whether a purely diagnostic paper with no new method is novel and significant enough for ICME; whether the generality claimed in the abstract, introduction and conclusion is supported by two acted datasets and four open, Qwen-family models; how clearly the main claim and contributions come across; overall quality and presentation within 6 pages. I did not audit the statistics in depth. I spot-checked numbers against the authors' result files (analysis_decomposition_flex.md, analysis_round4_conflict.md, finetune/analysis_p1g.md, analysis_extra_calibrated.md).

---

## Overall Assessment

### Recommendation
- [ ] Accept
- [ ] Minor Revision
- [x] **Major Revision**: in ICME terms, **Borderline / Weak Accept (3 of 5)**. The paper can be accepted if the claims are scoped and the figure/text inconsistencies are fixed. These changes need no new experiments.
- [ ] Reject

**ICME-style scores (1 to 5)**: Relevance to ICME 4 · Novelty 3 · Technical quality 4 · Significance 3 · Clarity/presentation 3 · **Overall 3 (Borderline, leaning Weak Accept)** · Reviewer confidence 4.

### Confidence Score
4: mostly within my expertise (multimodal affective computing, MLLM evaluation). I have less depth in cue-combination psychophysics.

### Summary Assessment
The paper compares four open omni-modal models (Qwen2.5-Omni, MiniCPM-o 4.5/2.6, Baichuan-Omni-1.5) with human vote distributions that were collected separately for voice-only, face-only and audio-visual presentations in CREMA-D and RAVDESS. It splits the audio-visual gap to people (bits per vote) into a perception part and a combination part using a pooling rule fitted to people. Its main findings are: perception accounts for most of the gap (69 to 100% across combiners), mostly through the face; models weigh the cues like people but integrate them more weakly; and in a pre-registered LoRA experiment on Qwen2.5-Omni, single-cue training transfers to audio-visual judgement but not the reverse.

For ICME this is an unusually careful and well-controlled analysis paper. It uses calibration before the split, both decomposition orders, flexible combiners, shuffled-label controls, a reverse-transfer test and pre-registration. The question (perception or fusion?) matters to the multimedia community.

Its main weakness for an ICME audience is scope. The title, abstract and conclusion speak about "omni-modal models" and "human-like audio-visual emotion judgement" in general. The evidence comes from posed emotions by North American actors in two lab datasets, four models that all sit on Qwen-family LLMs, and a causal test on a single model, dataset and (for the reverse direction) seed. The Limitations paragraph never mentions acted stimuli. I also found a factual inconsistency between the conflict-test text and Fig. 3(b), and a contradiction in the Limitations about probing.

All of this can be fixed by scoping and editing within 6 pages. The core contribution is sound and fits ICME. Hence Major Revision, which I would treat as Borderline/Weak Accept at the AC meeting.

---

## Strengths

### S1: A question the ICME community actually needs answered, with an actionable answer
"Perception or fusion?" decides where engineering effort on omni-modal emotion models should go: better single-cue encoders and readout, or better fusion. Most MER papers only report accuracy against majority labels. This paper turns evaluation "from counting errors into locating them" and ends with a clear priority ("perception first and fusion second"). The audio-visual, multimodal-LLM angle is squarely within ICME's scope (multimedia affective computing, multimodal fusion, MLLM evaluation).
**Evidence Anchor**: `text: §1 "The answer decides the remedy, better single-cue perception or better fusion."`

### S2: The diagnostic is anchored in per-condition human data rather than majority labels
Using CREMA-D's and RAVDESS's separate A, V and AV rating pools as targets, scoring in bits per vote, and comparing against a leave-one-rater-out human reference is a principled use of human label variation. It also enables analyses that majority labels cannot support, such as certainty gain and conflict resolution. Fig. 1 explains the H/R/M decomposition in one glance, which is valuable for an ICME audience unfamiliar with cue-combination work.
**Evidence Anchor**: `figure: Fig. 1 — three predictors H, R, M and the perception/combination split`

### S3: The robustness work is unusually thorough for a 6-page paper
The headline survives calibration, both decomposition orders, two more flexible combiners (Table 2), a sampled-answer readout, a filter on letter mass and a different probability floor. I checked Table 2 against analysis_decomposition_flex.md and the share ranges match (log-linear 83 to 96% / 87 to 100%; network 74 to 84% / 69 to 77%). The abstract honestly reports the weakest number (69%) rather than the best.
**Evidence Anchor**: `table: Table 2 — perception share 69–100% across three combiners and two datasets`

### S4: The paper includes a causal intervention, a reverse-direction control and pre-registration
Most diagnostic MLLM papers stop at correlation. Here the authors fine-tune on single-cue votes and show AV gains of 0.34 to 0.37 bits over calibration across three seeds. They add a shuffled-target control, compare majority labels with vote distributions, and test the reverse direction (AV-only training recovers 18% / −9% of the single-cue gains). This moves the paper from "an analysis" to "an analysis with a tested remedy", which is what makes a diagnostic paper defensible at ICME. Table 3 matches finetune/analysis_p1g.md.
**Evidence Anchor**: `table: Table 3 — AV −1.64 (single-cue training) vs −2.00 calibrated zero-shot; AV-only adapter A −1.97, V −2.03`

### S5: The negative results are reported honestly
The paper reports the MiniCPM-o 4.5 exception in the conflict test, the pre-registered blur rise that did not appear for MiniCPM-o 4.5, the one-seed status and wide interval of the reverse-transfer test, and the cases where the test is uninformative because models collapse to "Neutral". This makes the paper more credible.
**Evidence Anchor**: `text: §5.3 "MiniCPM-o~4.5 already calls 79\% of sharp faces ``Neutral'', so blur cannot raise this further (pre-registered rise not observed)"`

---

## Weaknesses

### W1: The paper claims generality that its evidence does not support (models, data, causal test)
**Problem**: The title, abstract ("Human-like audio-visual emotion judgement is thus limited mainly by perception"), contribution (1) and the conclusion ("open omni-modal models misread the individual cues ... Progress towards human-like audio-visual emotion judgement should therefore target perception first") are stated as general facts about omni-modal models. The evidence has three limits:
- **Models**: four open models that all use Qwen-family LLMs (admitted in §6). There is no proprietary model and no non-Qwen backbone. Qwen3-Omni is cited in §1 and §2 but not evaluated.
- **Data**: two datasets of posed emotions by actors (CREMA-D: 12 sentences; RAVDESS: 2 sentences), all North American English, in lab conditions.
- **Causal claim**: the "Causally" sentence in the abstract rests on one model (Qwen2.5-Omni), one dataset (CREMA-D), in-domain test actors, and a single seed for the reverse direction.
**Evidence Anchor**: `text: Abstract "Human-like audio-visual emotion judgement is thus limited mainly by perception, and single-cue human votes, far easier to collect, offer a practical remedy."`
**Why it matters**: ICME reviewers from the MER/in-the-wild community will first ask whether this holds for spontaneous, conversational, multilingual video (MER, MELD, CMU-MOSEI style) and for stronger models. Posed portrayals tend to make facial expressions prototypical and exaggerated. That can raise the share of the gap that comes from the face and change how people combine cues. If the paper claims more than it shows, a borderline paper can be rejected.
**Suggestion**: Scope the claims without new experiments:
- Abstract: "...on two acted audio-visual datasets" and "for four open, Qwen-based omni-modal models".
- Replace "Causally, fine-tuning..." with "In a pre-registered fine-tuning experiment on one model, ...".
- Conclusion: "In the models and acted data we study, ...".
- Optionally narrow the title subtitle, e.g. "...in Open Omni-Modal Models on Acted Speech".
This costs at most 3 to 4 lines.
**Severity**: Major
**Confidence**: 5 (core expertise: MER datasets and MLLM evaluation)

### W2: Limitations omit the acted, lab-recorded nature of the data
**Problem**: The Limitations paragraph lists three limits: Qwen-family models with one model for fine-tuning, population-level pooling with RAVDESS rater overlap, and no human ratings for degraded cues. It says nothing about the stimuli being posed portrayals by actors with few lexical variants, nor about why the authors did not use in-the-wild data. As far as I can tell, in-the-wild data is not used because almost no in-the-wild corpus has separate A/V/AV vote distributions. That is a real constraint and also an argument for the authors' call to release such data.
**Evidence Anchor**: `absence: §6 Discussion and Limitations — expected a statement that both datasets are acted/posed, lab-recorded, English, with few sentences, and why in-the-wild corpora could not be used; checked Abstract, §1, §3 Datasets, §6, §7`
**Why it matters**: For an ICME area chair this is the most predictable objection. Leaving it out makes the paper look unaware of it.
**Suggestion**: Add one sentence to §6, e.g. "Both datasets contain posed portrayals by North American actors with few sentences; spontaneous expressions may be less face-dominated, and we know of few in-the-wild corpora with per-condition votes, which is why we call for them in the paragraph above." This fits in two lines.
**Severity**: Major
**Confidence**: 5 (core expertise)

### W3: The conflict-test text contradicts Fig. 3(b), and the figure shows only two models
**Problem**: §5.3 says the rule on people's votes predicts the face to win in 61 to 69% of pairs, "against 19–31% for the models". Fig. 3(b), which the text cites for this test, shows CREMA-D face-win shares of 0.33 (Qwen2.5-Omni) and 0.38 (Baichuan-Omni-1.5), both outside that range. In the authors' own analysis_round4_conflict.md, the 0.19 to 0.31 range covers only the round-4 pre-registered cells (RAVDESS ×4 plus MiniCPM-o 4.5 on CREMA-D), not the two cells plotted. In addition:
- Fig. 3(b) omits MiniCPM-o 4.5, the one exception the text discusses.
- Fig. 3(b) omits all RAVDESS results; the caption says "RAVDESS results in the text".
- The text claims "all four models on RAVDESS and three of four on CREMA-D", but the figure shows two.
**Evidence Anchor**: `figure: Fig. 3(b) — model face-win shares 0.33 and 0.38 vs. text §5.3 "against 19--31\% for the models"`
**Why it matters**: This is a visible factual mismatch in a headline result of contribution (2), and readers will spot it. It also leaves the reader unable to verify the "three of four / four of four" claim from the paper.
**Suggestion**:
- Correct the range to "19–38%".
- Redraw Fig. 3(b) as one compact dot plot with all 8 model×dataset cells: model vs. rule-on-own-cues vs. rule-on-people. This takes the same space as the current panel.
- Alternatively, add a 3-row inline table.
- Per the authors' result file, the three CREMA-D passes were known before pre-registration and the one new CREMA-D test failed. State this in one clause so the paper is consistent with its pre-registration framing elsewhere.
**Severity**: Major
**Confidence**: 5 (verified against the result file)

### W4: The Limitations contradict §5.4 on probing
**Problem**: §6 says "fine-tuning and probing were tested on one of them", but §5.4 reports linear probes "for all four models on both datasets" and encoder probes for "all six model–dataset pairs".
**Evidence Anchor**: `text: §6 "All four models are open models built on Qwen-family language models, and fine-tuning and probing were tested on one of them."`
**Why it matters**: A reviewer can read this either as the probing claims being overstated or as the limitations being careless. Either reading costs credibility.
**Suggestion**: Change to "fine-tuning was tested on one of them".
**Severity**: Minor
**Confidence**: 5 (direct reading)

### W5: The novelty of the "reusable diagnostic framework" is overstated relative to what is new
**Problem**: Contribution (4) presents the framework as a contribution in its own right. Its parts are known: a log-linear (reliability-weighted) cue pool, a counterfactual swap of inputs and combiner, and a Shapley average over the two orders. What is new is applying them to omni-modal models against per-condition human votes, plus the causal follow-up. The paper also states it "applies to any multimodal model and any dataset with per-condition ratings", but that class of datasets is very small and the paper does not name others.
**Evidence Anchor**: `text: §1 "(4)~We introduce a reusable diagnostic framework ... it applies to any multimodal model and any dataset with per-condition ratings."`
**Why it matters**: ICME reviewers judge diagnostic papers on whether the insight is new and actionable, not on whether the tooling is new. Overselling the framework invites a "this is a standard decomposition" objection. The stronger case is S1 and S4: the finding plus the tested remedy.
**Suggestion**: Merge (4) into the lead-in ("We use a simple decomposition ...") and present three contributions: finding, fusion characterisation, causal remedy. That saves about 2 lines. Add one sentence in §2 that explicitly credits the decomposition's ingredients (cue-combination literature and Shapley attribution) and states the novel element.
**Severity**: Minor
**Confidence**: 4 (adjacent: venue norms for analysis papers)

### W6: The "practical remedy" framing overstates the data-collection advantage
**Problem**: The abstract and §6 present single-cue votes as "far easier to collect" and a "practical remedy". Table 3 shows that an AV-only adapter reaches AV −1.45, close to full training (−1.44) and better than single-cue training (−1.64). Single-cue training recovers 63% of the AV gain. So for the AV task, single-cue votes are a partial substitute, not the best option. "Far easier to collect" is asserted with no supporting argument. Each A or V rating still needs a separate rater pool and stimulus preparation.
**Evidence Anchor**: `table: Table 3 — AV: single-cue training −1.64 vs AV-only training −1.45 vs all conditions −1.44`
**Why it matters**: ICME readers who build systems will read "practical remedy" as a recommendation to collect single-cue labels instead of AV labels. The data support that single-cue labels help both single-cue and AV judgements, while AV labels help only AV. That is a sound but different recommendation.
**Suggestion**:
- Rephrase the abstract's last sentence, e.g. "single-cue human votes improve both single-cue and audio-visual judgements, whereas audio-visual votes improve only the latter".
- Either justify "far easier" in one clause (e.g., it reuses existing unimodal corpora) or drop it.
**Severity**: Minor
**Confidence**: 4 (core expertise in annotation practice)

### W7: Within 6 pages, the results section is overloaded and some claims lack displayed evidence
**Problem**: §5 packs about 15 distinct sub-findings into short bolded paragraphs. Several are stated without numbers or a figure:
- "Noise in the voice makes the models rely more on the face" has no number and no figure.
- The demographic analysis is summarised as "none of 20 comparisons survives Holm correction" without saying which model or condition.
- RAVDESS combination tests are reduced to "on RAVDESS all models depart further from people".
Fig. 3 shows different model subsets in each panel (3, 2 and 2 models), which makes cross-panel reading hard. The paper reads as dense and expert-oriented, and the main message risks getting lost for an ICME generalist.
**Evidence Anchor**: `text: §5.3 "Noise in the voice makes the models rely more on the face, as a reliability-weighting observer would."`
**Why it matters**: Clarity is scored at ICME. A dense results section with unsupported side claims lowers the clarity score and gives reviewers targets that have nothing to do with the main claim.
**Suggestion**:
- Cut or move to the released supplement the side analyses that do not bear on the three contributions: voice-noise, demographics, the "strong emotions" paragraph beyond one sentence, and the sampled-answer robustness detail. Each removed claim can be replaced by "see supplementary material" if ICME allows it.
- Use the freed space for the W1/W2 scoping sentences and the corrected Fig. 3(b).
- Add a one-sentence "takeaway" at the start of each §5 subsection.
**Severity**: Minor
**Confidence**: 4 (venue presentation norms)

### W8: The choice of models is not justified
**Problem**: The paper evaluates Qwen2.5-Omni but not its successor Qwen3-Omni, which it cites twice. It gives no reason for excluding stronger or proprietary systems, presumably because the readout needs logits, but this is not stated. Since all four models share Qwen-family LLMs, the "consistent across four models" claim is weaker evidence of generality than it sounds.
**Evidence Anchor**: `text: §3 "We study Qwen2.5-Omni-7B (Qwen2.5-Omni) \cite{xu2025qwen25omni}, MiniCPM-o~4.5 ..., MiniCPM-o~2.6 ... and Baichuan-Omni-1.5"`
**Why it matters**: ICME reviewers expect state-of-the-art baselines or a reason for leaving them out. Without a stated selection criterion, "four models agree" may be read as four close relatives agreeing.
**Suggestion**: Add one sentence in §3 giving the selection criteria (open weights, first-token letter probabilities, joint audio-visual input, fits the compute budget) and why Qwen3-Omni and API models were excluded. Soften "consistent across four models" to "across four open models with Qwen-family backbones".
**Severity**: Minor
**Confidence**: 4

---

## Detailed Comments

### Title & Abstract
- The title is attractive, but "Omni-Modal Models" is broader than the evidence (W1).
- The abstract is clear and quantitative. The numbers (69 to 100%) are the conservative ones, which is good. "Causally" and "a practical remedy" need scoping (W1, W6).
- The abstract states neither that the datasets are acted nor that the causal test uses one model.

### Introduction
- The motivation (majority labels discard human disagreement; the answer decides the remedy) is crisp and suits ICME.
- The definition of "perception" as the whole path from cue to judgement is important and stated early, which is good.
- The contributions list mixes findings and a framework; restructure as suggested in W5.

### Literature Review
- It is short but well targeted: MLLM emotion, human label variation, cue combination. MER benchmarks are cited, which signals awareness of the ICME/MM community.
- Missing for an ICME audience: one sentence on in-the-wild audio-visual emotion corpora and why they cannot be used (no per-condition votes). This also strengthens the call to action in §6.
- Many references are 2026 arXiv preprints. That is acceptable for a fast-moving area, but the authors should check that each one exists and is cited accurately before camera-ready.

### Methodology
- The method is appropriate for the question. Statistical depth is outside my focus; I note only that calibration before the split is a thoughtful choice.
- §3 Reproducibility: good. Licences and checkpoints are named.

### Results
- Table 1 and Table 2 are clear. Greying cells that fall below the base rates is effective.
- Fig. 2 is the paper's best figure: one glance gives the main claim.
- Fig. 3 has inconsistent model subsets per panel and the numeric mismatch in (b) (W3).
- Fig. 4 is fine. If space is needed, it could shrink or move to the supplement.

### Discussion
- The call to release per-modality vote distributions is a valuable community contribution and suits ICME. Keep it.
- The Limitations are incomplete (W2) and contain an error (W4).

### Conclusion
- It over-generalises (W1). It would be strong if scoped.

### References
- IEEE style is correct. MiniCPM-o model cards are cited as URLs, which is acceptable.

---

## Questions for Authors

1. Are you aware of any audio-visual emotion corpus with spontaneous or in-the-wild speech that has separate A, V and AV human ratings? If none exists, will you state this explicitly as the reason for restricting the study to acted data?
2. Why was Qwen3-Omni (cited in §1 and §2) not evaluated? Do the main split (Table 2) and the face share hold for it?
3. In the conflict test, which of the CREMA-D results in Fig. 3(b) were pre-registered and which were known beforehand, and what range of model face-win shares covers all eight model×dataset cells?
4. Does single-cue fine-tuning on CREMA-D transfer to RAVDESS AV judgements? If you have this number, even one sentence would greatly strengthen the generality of the remedy.

---

## Minor Issues

### Language / Grammar
- §5.2 "Strong emotions, all speakers": the sentence "smallest for neutral expressions (happy ones on RAVDESS)" is hard to parse. Suggest "smallest for neutral expressions on CREMA-D and for happy ones on RAVDESS".
- §5.2: "clips where half of the raters nearly agree ... stay 1.3–2.1 bits per vote below the other half" is unclear. Define the split (e.g., the low-entropy half of clips).
- §4.1: "a noisy estimate from four to nine votes" contrasts with "about ten ratings per clip" in §3. Explain briefly (leave-one-out, missing ratings).

### Citation Format
- Line 9 defines `\note`, labelled "remove before submission". It is unused, but remove it anyway.

### Figures and Tables
- Fig. 3: show the same model set in each panel, or state in the caption why some models are missing.
- Table 3: the "Trained on AV only" row is derived as "calibrated zero-shot + gain" (per the source comment). That is fine, but say "1 seed" consistently in the caption.
- The Fig. 2(c) x-axis starts at 40%. Consider marking the 50% line in the caption ("dotted: equal split").

### Layout
- The paper is exactly 6 pages including references. Any added scoping text needs matching cuts (see W7).

---

## Dimension Scores

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 66 | Adequate | The question and the per-condition human comparison are new for omni-modal models; the decomposition tools are standard; the causal follow-up adds value |
| Methodological Rigor (25%) | 80 | Strong | Calibration, both orders, flexible combiners, controls, pre-registration; one-model causal test |
| Evidence Sufficiency (25%) | 64 | Adequate | Strong within scope; scope (2 acted datasets, 4 Qwen-family models) is narrower than the claims; Fig. 3(b) mismatch |
| Argument Coherence (15%) | 74 | Strong | Clear storyline; over-generalised conclusion; Limitations contradiction |
| Writing Quality (15%) | 68 | Adequate | Precise but very dense; some side claims lack displayed evidence |
| Significance & Impact (optional) | 70 | Adequate | Actionable for MLLM builders and dataset curators if scoped honestly |
| **Weighted Average** | **70.5** | **Major Revision (ICME: Borderline / Weak Accept)** | |

**Fit verdict**: The paper is in scope for ICME. A diagnostic paper without a new model is acceptable at ICME when it gives an actionable, tested insight, and this paper does so through the fine-tuning transfer experiment. Whether it is accepted depends on how honestly it scopes its claims to acted data and Qwen-family open models, and on fixing the Fig. 3(b) / text inconsistency. Both can be done within the 6-page limit.
