# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-17
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Journal-Fit Reviewer

### Reviewer Identity *
ICME Area Chair for multimedia affective computing. I handle audio-visual emotion recognition, multimodal LLM evaluation and human-label-variation submissions.

### Review Focus *
Whether the paper fits ICME, and how novel and significant a diagnostic paper with no new method is. Whether the claims in the title, abstract, introduction and conclusion match the evidence: 4 models, 2 acted datasets, and a fine-tuning test on 1 model and 1 dataset. Whether the main claim is clear and the 6 pages are used well.

---

## Overall Assessment *

### ICME Overall Score
**3 / 5 (borderline; leaning accept if the claims are narrowed)**. Reviewer confidence: **4 / 5**.

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** (for ICME's single-round process this reads as weak reject in its current form, and acceptable if the claim scoping below is done in the camera-ready)
- [ ] **Reject**

### Confidence Score *
4

### Summary Assessment *
The paper compares four open omni-modal LLMs against human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS clips. A cross-fitted log-linear "human pooling rule" splits the audio-visual gap (bits per vote) into a perception part and a combination part. The paper reports that perception accounts for 69–100% of the gap and that roughly two thirds of it comes from the face. In a LoRA test on Qwen2.5-Omni, training on single-cue votes improves AV judgements, while training on AV votes barely improves single-cue ones.

The topic fits ICME well. The idea of scoring against per-condition human distributions in a single information-theoretic unit is clean and reusable. The analysis is unusually careful for a 6-page paper: Shapley split, calibration, three combiners, shuffled controls, and actor-clustered bootstraps.

My concerns are about how far the claims reach. The AV-only adapter in Table 3 closes the AV gap without improving single-cue answers. This undercuts the reading of the "perception gap" as the bottleneck, and it contradicts the conclusion's advice to target "perception first". The "mostly the face" attribution partly reflects how strongly the human rule weights the face, not only worse face reading by the models. Two of the four models are partly degenerate ("Neutral" for nearly everything), which makes "consistent across four models" partly automatic. The framework is presented as new, although predicting bimodal from unimodal judgements is a classic cue-integration method (FLMP).

All of these can be fixed within 6 pages by rescoping the text and adding one or two analyses whose data the authors already have. Hence Major Revision.

---

## Strengths *

### S1: A well-posed diagnostic question with a clean, single-unit decomposition
Asking whether models depart from people in perceiving each cue or in combining them, and answering in bits per human vote with H/R/M predictors (Fig. 1, Eq. 3), gives an interpretable and additive split. This is a better evaluation target than majority-label accuracy and suits ICME's multimedia focus.
**Evidence Anchor**: `equation: Eq. (3) — total gap H − M split into perception gap H − R and combination gap R − M, Shapley-averaged over both orders`

### S2: Unusually thorough robustness for a short paper
The perception share is checked after calibration, in both decomposition orders, under three combiners (Table 2), with sampled answers rather than letter probabilities, with a high-letter-mass subset, and with a 10^-2 floor. Intervals are actor-clustered bootstraps. Sec. 5.2 also reports where the result weakens (network combiner on RAVDESS: 69–77%) instead of hiding it.
**Evidence Anchor**: `table: Table 2 — perception share 83–96% / 87–100% (log-linear) down to 74–84% / 69–77% (network)`

### S3: Uses per-condition human ratings that benchmarks usually throw away
Evaluating against vote distributions in each presentation condition, rather than one label per clip, is a concrete methodological message. The Discussion's call to benchmark builders to release per-modality vote distributions is useful and of interest to the ICME community.
**Evidence Anchor**: `text: §6 "encourage builders of multimodal emotion recognition benchmarks to collect several ratings per clip and to release the full vote distributions"`

### S4: Fine-tuning test has real controls
The LoRA test includes a shuffled-target control, majority-label training, three seeds, held-out actors, and a reverse-direction arm. This makes the "single-cue training helps AV" result more than an anecdote.
**Evidence Anchor**: `table: Table 3 — vote-distribution training −1.64 AV vs. calibrated zero-shot −2.00 and shuffled control −2.50`

---

## Weaknesses *

### W1: The AV-only adapter contradicts the reading of the perception gap as the bottleneck and the "perception first" recommendation
**Problem**: In Table 3, training on AV clips alone reaches −1.45 bits on AV. This is as good as full training and much better than single-cue training (−1.64), yet single-cue answers stay near the calibrated zero-shot level (A −1.97, V −2.03). So the AV gap can be closed almost entirely without improving "perception" as the paper operationalises it: answers to single-cue clips. After that adapter, the paper's own split would show a large perception gap next to a near-zero total gap, which implies a strongly negative combination gap. This means "perception gap" describes how the zero-shot models' AV answers relate to their single-cue answers. It does not show that single-cue perception is what limits AV performance. Despite this, the abstract says AV judgement "is thus limited mainly by perception", and the Conclusion advises that progress "should target perception first and fusion second".
**Evidence Anchor**: `table: Table 3 — "Trained on AV only (1 seed)" A −1.97, V −2.03, AV −1.45 vs. "vote distributions (3 seeds)" AV −1.64`
**Why it matters**: This is the paper's take-home claim and its practical remedy. A practitioner who has AV votes would, on this evidence, train on AV data, not single-cue data. The causal reading of the decomposition is not supported.
**Suggestion**: (a) Report the H/R/M split for the AV-only adapter: one extra row in the text or Table 3. (b) Say explicitly that the decomposition describes zero-shot models, and that single-cue answers on missing-modality inputs are a proxy for within-AV cue perception. (c) Rephrase the abstract and conclusion along these lines: "zero-shot models' AV errors are largely inherited from their single-cue judgements; single-cue votes are a useful extra training signal that improves both single-cue and AV judgements". Drop "target perception first" or limit it to the case where AV votes are unavailable.
**Severity**: Major
**Confidence**: 4 — core expertise: multimodal emotion evaluation; argument follows directly from Table 3 numbers

### W2: "Mostly the face" is confounded with the human rule's higher face weight
**Problem**: The face share (61–69%, Fig. 2c) comes from replacing one cue at a time inside the human pooling rule. People weight the face about 1.5 times the voice (Sec. 5.3), so swapping the face will move the prediction more even when the models read the two cues about equally badly. Table 1 does not show uniformly worse face reading. On CREMA-D, Qwen2.5-Omni is 1.76 bits below the human reference on A and 1.75 on V. Baichuan-Omni-1.5 is closer to people on V (−2.39 vs −1.54) than on A (−3.14 vs −1.78). On RAVDESS, MiniCPM-o 4.5 is worse on A than on V. Yet the text concludes the models "favour the face less than people mainly because they read it worse" (l. 49–50, 245–246).
**Evidence Anchor**: `table: Table 1 — CREMA-D Baichuan-Omni-1.5 A −3.14 vs V −2.39 (human ref −1.78 / −1.54); Qwen2.5-Omni A −3.54 / V −3.29`
**Why it matters**: "Stems mostly from the face" is in the abstract and is one of the two headline findings.
**Suggestion**: Report the per-cue gap independently of the rule, e.g. the per-condition shortfall from the human reference, already in Table 1, or the face share under equal weights. Then reword: "the face contributes most to the perception gap, partly because people rely on it most". One sentence plus one number fits the page limit.
**Severity**: Major
**Confidence**: 4 — follows from Table 1 and the reported weight ratio

### W3: Degenerate models make "consistent across four models" partly automatic, and stronger omni models are missing
**Problem**: MiniCPM-o 2.6 answers "Neutral" in every CREMA-D condition, and Baichuan-Omni-1.5 answers "Neutral" to nearly all CREMA-D voice-only clips (Sec. 5.1). For a model that gives nearly the same answer everywhere, M ≈ R almost by construction, so the combination gap is near zero and the perception share near 100%. Sec. 5.3 admits these models are uninformative for the combination tests, but Sec. 5.2, the abstract ("four open omni-modal models") and contribution (1) still count them as support. In addition, all models are at or below base rates in single-cue conditions (Table 1). When single-cue inputs are this poor, a perception-dominated split is the expected outcome, not a surprising one. Qwen3-Omni is cited [2] but not evaluated, and §6 notes all four models share Qwen-family LLMs. The title and abstract speak of "omni-modal models" in general.
**Evidence Anchor**: `text: §5.1 "MiniCPM-o 2.6 does so in every CREMA-D condition"`
**Why it matters**: The significance of a diagnostic paper rests on its generality. The finding may describe weak current open models rather than omni-modal models as a class.
**Suggestion**: (a) Report the main split excluding degenerate model–dataset pairs, or flag them in Fig. 2. (b) Add one stronger model, Qwen3-Omni (already cited), at least for the Table 1 / Fig. 2 numbers. (c) Scope the title and abstract to "current open omni-modal models", and state in the abstract that the models fall below base rates on single cues.
**Severity**: Major
**Confidence**: 4 — reasoning from the paper's own reported behaviour; adding a model is feasible within ICME space

### W4: The fine-tuning claims in the abstract outrun a one-model, one-dataset, partly one-seed test
**Problem**: The abstract presents "single-cue human votes improve both kinds of judgement" as a general finding, and the Conclusion states that "improving single-cue judgements carries over to audio-visual ones, but not the reverse". The evidence is one model (Qwen2.5-Omni) on one dataset (CREMA-D). The reverse-direction arm is a single seed, and its voice-only interval "reaches 32%". There is also a plausible alternative explanation for the asymmetry. Single-cue test inputs are missing-modality inputs, which an AV-trained adapter never sees. Poor transfer from AV to single-cue could therefore reflect input-format shift, not a causal ordering from perception to fusion.
**Evidence Anchor**: `text: §5.4 "This test used one seed, and the interval for the voice reaches 32%."`
**Why it matters**: The transfer asymmetry carries the causal story, and it is stated more strongly in the abstract and conclusion than the test supports.
**Suggestion**: Add "(one model, CREMA-D)" to the abstract sentence. Run the reverse arm with 3 seeds, which is cheap given that the forward arm already has 3. Discuss the input-format alternative in one sentence, and ideally test the AV-trained adapter on AV clips with one cue masked or degraded.
**Severity**: Major
**Confidence**: 4 — standard evaluation practice

### W5: Novelty of the "reusable diagnostic framework" is overstated relative to classic cue-integration work
**Problem**: Contribution (4) presents the framework as new. However, predicting bimodal responses from unimodal ones in the same participants' paradigm is the core of Massaro's FLMP. FLMP has been fitted to face–voice emotion data, including de Gelder & Vroomen's data, which the paper cites as [4]. The paper's related work discusses reliability weighting [5], [16] and recent VLM-as-Bayesian-observer work [17], [18], but not FLMP-style unimodal-to-bimodal prediction.
**Evidence Anchor**: `text: §1 "(4) We introduce a reusable diagnostic framework"`
**Why it matters**: For a diagnostic paper with no new method, originality comes from correct positioning. The real novelty is applying a human cue-integration analysis to omni-modal LLMs, in bits per vote, with a Shapley split and per-condition human distributions. That is a fair and sufficient claim, but it differs from the claim of a new framework.
**Suggestion**: Cite FLMP work on affect from face and voice (e.g. Massaro & Egan 1996, Psychon. Bull. Rev.) in "Cue combination". Rephrase (4) as an adaptation of human cue-integration analysis to model evaluation. This costs about 2 lines.
**Severity**: Minor
**Confidence**: 4 — adjacent field: psychophysics of cue integration; checked by topic search

### W6: The probe result is not evidence for the perception-vs-combination split
**Problem**: The supervised linear probes predict AV votes better than the zero-shot calibrated answer (Sec. 5.4). A supervised head trained on human votes is expected to beat a temperature+bias calibration. The shuffled-target control rules out capacity but not this comparison. The probes also target AV votes, so they do not separate single-cue perception from combination. The sentence "face-only votes are not decodable ... from mean-pooled vision-encoder features ... (all six model–dataset pairs with encoder features)" does not say which model lacks encoder features. The introduction nonetheless counts the probe result as pointing "the same way" (l. 51–52).
**Evidence Anchor**: `text: §5.4 "predict held-out actors' AV votes far better than the model's own calibrated answer"`
**Why it matters**: It is presented as corroborating evidence for the main claim, and it takes space that W1–W3 need.
**Suggestion**: Present the probes as showing that the vote information is linearly available at the final layer, and remove them from the list of evidence for the perception account in §1. Name the model without encoder features. Consider shortening this paragraph to make room for the W1/W3 additions.
**Severity**: Minor
**Confidence**: 4 — standard probing methodology

### W7: Page budget spent on peripheral analyses while central ones are compressed
**Problem**: The degraded-cue paragraph and Fig. 4c have no human ratings ("We have no human ratings of blurred faces"), and voice noise is described without numbers. Fig. 4b shows only two of the four models on CREMA-D, although the text discusses all four. In Fig. 4a, MiniCPM-o 2.6 is silently missing. Meanwhile, the AV-only adapter's split (W1) and a degeneracy-excluded summary (W3) are absent.
**Evidence Anchor**: `figure: Fig. 4(b)–(c) — only Qwen2.5-Omni and Baichuan-Omni-1.5 shown; (c) has no human comparison`
**Why it matters**: In a 6-page paper, space should go to the evidence behind the abstract's claims.
**Suggestion**: Move degraded cues to one sentence and drop Fig. 4c. Show all models in Fig. 4b, or state why two are omitted. Use the freed space for the analyses in W1–W3.
**Severity**: Minor
**Confidence**: 4 — presentation judgement

---

## Detailed Comments *

### Title & Abstract
- The title is accurate in spirit. However, "Omni-Modal Models" is broader than four open models that share a Qwen-family LLM (W3).
- The abstract's final sentence ("limited mainly by perception, and single-cue human votes improve both kinds of judgement") needs the scope qualifiers in W1 and W4. The abstract is otherwise well structured and gives the key numbers (69–100%).

### Introduction
- The question is crisp and well motivated, and Fig. 1 is an effective one-glance summary. The definition of "perception" as the whole path from cue to answer (l. 40–43) is honest. However, this definition is what makes the single-cue answer a proxy, which is the issue in W1. Say so here.
- Contributions (1)–(4) read well. (2) and (3) should state their model and dataset scope, and (4) should be repositioned (W5).

### Literature Review / Theoretical Framework
- Coverage of recent MLLM-emotion and label-variation work is adequate for ICME. FLMP / unimodal-to-bimodal prediction is missing (W5). Some recent omni-model emotion work (e.g. modality-ablation analyses in emotion-tuned omni models) could be cited in one line, to show that modality-ablation is common but not tied to human per-condition data.

### Methodology / Research Design
- The decomposition, cross-fitting over actors, and calibration before splitting are sound choices.
- The read-out puts 0.77 letter mass on Qwen2.5-Omni. State whether letter probabilities are renormalised.
- RAVDESS raters may have seen the same recording in several conditions (§6). This weakens the "independent groups" premise (l. 35) for that dataset. Mention it where the data are introduced, not only in the limitations.

### Results / Findings
- Table 1 and Table 2 are clear. Fig. 2 is effective.
- The numbers match across abstract, text and tables (69–100%; 83–100% log-linear; the 63% / 18% / −9% transfer figures are consistent with Table 3 within rounding).
- See W2 on the interpretation of the face share and W1 on Table 3.

### Discussion
- The limitations paragraph is candid but omits the two points that most limit generality: single-cue answers are near or below base rate, and the reverse-direction arm has one seed. The "route to improvement" paragraph needs the W1 qualification.

### Conclusion
- "Should target perception first and fusion second" over-infers given the AV-only adapter result (W1). Recommend a scoped rewording.

### References
- Recent arXiv references are numerous. This is acceptable for a fast-moving area, but the classic cue-integration literature is under-represented (W5).

---

## Questions for Authors *

1. What are H − R and R − M for the AV-only adapter in Table 3? If the combination gap becomes strongly negative, how do you reconcile this with the claim that AV judgement is "limited mainly by perception"?
2. What is the face share of the perception gap under equal cue weights (w_A = w_V), and how does each model's per-condition shortfall from the human reference compare between A and V?
3. What do the perception shares look like after excluding model–dataset pairs where single-cue answers are near-constant ("Neutral")? Did you try Qwen3-Omni or any stronger omni model?
4. How are single-cue clips presented to the models (silent video? blank frames? audio only?), and could input-format shift explain why AV-only training does not transfer to single-cue inputs?

---

## Minor Issues

### Language / Grammar
- p.1 l.45–50: "they favour the face less than people mainly because they read it worse": soften per W2.
- p.3 l.204: "where half of the raters nearly agree": unclear; state the agreement threshold.

### Citation Format
- [21], [22] are model cards, which is fine. Add access dates.

### Figures and Tables
- Fig. 2(c): state what the dotted 50% line denotes.
- Fig. 4(a): MiniCPM-o 2.6 omitted without a note in the caption.
- Table 3: state the number of test clips per condition (only AV appears to be 1,557).

### Layout
- Page 6 is references only. If ICME's limit counts references separately, the main-text space is tight but sufficient for the W1–W3 additions once Fig. 4c is cut.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 66 | Adequate | New application and unit; framework novelty overstated (W5) |
| Methodological Rigor (25%) | 72 | Strong | Careful controls; construct-validity gap in "perception" (W1) |
| Evidence Sufficiency (25%) | 60 | Adequate | 2 acted datasets, weak/degenerate models, 1-model fine-tuning (W3, W4) |
| Argument Coherence (15%) | 60 | Adequate | Conclusion contradicted by AV-only arm (W1); face claim confounded (W2) |
| Writing Quality (15%) | 80 | Strong | Clear, compact; some page budget misallocated (W7) |
| Significance & Impact (optional) | 65 | Adequate | Useful for ICME affective-computing audience if scoped |
| **Weighted Average** | 66 | **Major** | |

Sources consulted for literature positioning (topic search only):
- [FLMP fit to face–voice emotion data (Psychonomic Bulletin & Review)](https://link.springer.com/article/10.3758/BF03194976)
- [HumanOmni (modality ablations)](https://arxiv.org/pdf/2501.15111)
- [AV-EMO-Reasoning benchmark](https://arxiv.org/html/2510.07355v1)
