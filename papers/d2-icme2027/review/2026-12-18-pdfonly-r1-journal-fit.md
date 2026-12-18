# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Journal-Fit Reviewer (Area Chair perspective)

### Reviewer Identity *
ICME Area Chair for multimedia affective computing, working on audio-visual emotion recognition and on evaluating multimodal LLMs.

### Review Focus *
Fit to ICME. Novelty and significance of a diagnostic paper that proposes no new method. Whether the claims in the title, abstract and conclusion match the evidence (models, datasets, experiments). How clearly the main claim and contributions are stated. Presentation within 6 pages.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision**
- [ ] **Reject**

**ICME-style overall score**: 3 / 5 (borderline; leaning accept if the claims are narrowed)
**Reviewer confidence**: 4 / 5

### Confidence Score *
4

### Summary Assessment *
The paper scores four open omni-modal LLMs (Qwen2.5-Omni, MiniCPM-o 4.5/2.6, Baichuan-Omni-1.5) against human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS. It uses a log-linear pooling rule fitted to people to split the model-human gap on AV clips into a "perception" gap and a "combination" gap, measured in bits per vote. It finds that perception accounts for 69–100% of the gap, mostly from the face. Conflict and degradation tests, linear probes and a LoRA fine-tuning experiment on Qwen2.5-Omni support this. The topic fits ICME well: audio-visual fusion in affective computing, and evaluation of omni-modal models. The idea of scoring models against per-condition human distributions is a real methodological contribution. The analysis is unusually careful, with calibration, Shapley ordering, three combiners, cluster bootstraps and a shuffled-label control. The main weakness is how far the headline reaches. "Perception" is defined to include the whole single-cue path up to the letter read-out, and the paper's own probes place the failure in the read-out. The scope is also narrow: four models with Qwen-family backbones, two acted English datasets, and fine-tuning tested on one model, one dataset and, for the key AV-only condition, one seed. The abstract and title still state the result as a general fact about omni-modal models. The 6-page presentation is also very dense. I recommend major revision. The fixes mostly involve wording, scope and reorganisation, plus one or two small experiments, and all fit within 6 pages.

---

## Strengths *

### S1: Strong fit to ICME and a well-posed diagnostic question
The paper asks whether model-human disagreement in audio-visual emotion judgement comes from single-cue perception or from fusion. That question is central to multimedia affective computing, and the answer tells researchers where to direct effort. It suits ICME's audio-visual and multimodal-LLM audience.
**Evidence Anchor**: `text: §1 l.29–33 "does it part from people in perceiving each cue, or in combining the two? The answer decides the remedy"`

### S2: Evaluation against per-condition human vote distributions, in a single unit
Scoring in bits per human vote, with base-rate and human-reference anchors, keeps the information that majority-label benchmarks discard. Splitting the gap in that same unit (Eq. 3, with a Shapley average over both orders) gives an interpretable decomposition that the paper reports with intervals. This is the paper's most reusable idea.
**Evidence Anchor**: `equation: Eq. (1) and Eq. (3) — S(p) in bits per vote; H−M = (H−R) + (R−M)`

### S3: Robustness work is thorough for a 6-page paper
The main result is checked after calibration, in both decomposition orders, under three combiners of increasing flexibility (Table 2), with free-text answers instead of letter probabilities, with temperature-only calibration, on high-letter-mass clips, and with a different probability floor. The paper also reports where the result weakens: on RAVDESS the perception share drops to 69–77% under the network combiner.
**Evidence Anchor**: `table: Table 2 — network combiner, RAVDESS share 69–77%`

### S4: The fine-tuning test has a proper control and asks a pointed question
A shuffled-target control and a majority-label comparison are included. The AV-only adapter improves voice-only and face-only judgement without ever seeing a single-cue clip. That is a neat test of the claim that the shared single-cue judgement is what changes.
**Evidence Anchor**: `table: Table 3 — Trained on AV only: A −1.73, V −1.87 vs zero-shot −2.04, −2.02`

### S5: Honest scoping of the human data
The paper states that the 61–69% face-win rate for people is a prediction, not a measurement, that the pooling rule describes the population rather than an individual, and that RAVDESS raters could see a clip in several conditions.
**Evidence Anchor**: `text: §5.3 l.257–258 "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement."`

---

## Weaknesses *

### W1: "Perception" in the title and abstract does not match what the evidence locates
**Problem**: The paper defines "perception" as the whole single-cue path "from the encoder to the answer" (l.40–42). Its own probes (§5.4) show that the information is linearly decodable from the final layer, and that face information is decodable from the final layer but not from the vision encoder. The paper concludes that the failure lies "in how the language model reads out what it represents". Despite this, the title ("Diagnosing ... Emotion Perception"), the abstract's last sentence ("limited mainly by perception") and the conclusion ("misread the individual cues") will be read by the ICME audience as a claim about sensory or encoder-level perception. The "perception gap" also includes everything specific to giving a model a single-cue input: a silent video fed to an omni model, an audio-only chat prompt that names the condition, and prompt-format effects.
**Evidence Anchor**: `text: §5.4 l.297–299 "The failure thus lies at least partly after encoding, in how the language model reads out what it represents."`
**Why it matters**: The main claim is what readers will cite. If "perception" is read in its usual sense, the paper appears to say "improve the encoders", while its own evidence says "improve single-cue read-out and alignment". The fine-tuning result agrees: only the LLM layers are trained, with the encoders frozen.
**Suggestion**: Rename the quantity throughout as a "single-cue judgement gap" (or "unimodal gap") versus a "fusion gap", and keep "perception" only in its operational definition. Adjust the title, for example "...Is the Gap in Reading Each Cue or in Combining Them?". In the abstract, replace "limited mainly by perception" with a sentence that names the read-out finding: "...limited mainly by how each cue is judged, a failure that lies largely after the encoders." This costs no space.
**Severity**: Major
**Confidence**: 4 — core expertise: multimodal emotion evaluation

### W2: Generality of the claim exceeds the model and dataset sample
**Problem**: The abstract and conclusion state the finding for "omni-modal models" in general. All four models are open, roughly 7B-scale, and built on Qwen-family language models (acknowledged in l.348–349). Qwen3-Omni [2] is cited but not evaluated. No emotion-tuned MLLM (e.g., Emotion-LLaMA [3], AffectGPT [12]) is included, although such models are the most relevant baseline for whether emotion-specific training changes the perception/combination split. Both datasets are acted, posed, English, single-speaker and studio-recorded. Naturalistic data are the setting where voice-face conflict and fusion matter most.
**Evidence Anchor**: `text: §6 l.348–349 "All four models are open models built on Qwen-family language models, and fine-tuning was tested on one of them."`
**Why it matters**: The significance claim, that the field should "target perception first and fusion second" (l.362–363), is a recommendation to the community. With one LLM family and posed data, the evidence supports only a narrower statement.
**Suggestion**: (a) Scope the abstract and conclusion explicitly: "four open 7B omni-modal models sharing Qwen-family backbones, on two acted datasets". (b) If possible, add Qwen3-Omni and one emotion-tuned MLLM as one row each in Table 1 and Fig. 2; this needs no new figure. (c) State in §6 that naturalistic data with per-condition ratings is the most important missing test, and say whether any such data exist.
**Severity**: Major
**Confidence**: 4 — core expertise

### W3: The fine-tuning claim in the abstract rests on one model, one dataset, and a single seed for the AV-only condition
**Problem**: The abstract claims that training "repairs mainly this single-cue judgement, whether the training clips are single-cue or audio-visual". The AV-only adapter, which is the evidence for the "whether ... audio-visual" part, is one seed (Table 3 caption). The perception-gap comparison it supports is 0.11 vs 0.09 bits (l.321–322), with no interval. All training and testing are in-domain on CREMA-D, using held-out actors from the same dataset. An alternative reading is generic domain adaptation to CREMA-D's speakers, sentences and label priors. Because "perception" covers the whole single-cue path (W1), any such adaptation would also appear as a reduction of the perception gap. The paper does not rule this out. The shuffled control rules out label frequencies only.
**Evidence Anchor**: `table: Table 3 caption — "other trained rows use one seed"; Trained on AV only (one seed)`
**Why it matters**: Contribution (3) is the only interventional evidence for the main claim, and the abstract presents it as general.
**Suggestion**: Run the AV-only adapter with three seeds and report intervals for the 0.11 vs 0.09 gap. Add a cross-dataset test: evaluate the CREMA-D-trained adapters on RAVDESS over the shared emotions, and report the perception and combination split there. If space is short, report these two numbers in the text and drop the "majority labels" row. In the abstract, write "in one model fine-tuned on CREMA-D".
**Severity**: Major
**Confidence**: 4 — core expertise

### W4: Table 1 and §5.1 headline uncalibrated scores, overstating "worse than base rates"
**Problem**: §5.1 states that every model "predicts people's votes worse than the base rates in at least one single-cue condition", using Table 1. Table 1 appears to report raw (uncalibrated) scores: Qwen2.5-Omni AV on CREMA-D is −3.26 in Table 1, matching "Zero-shot, raw" (−3.28) in Table 3 rather than calibrated zero-shot (−2.00). The decomposition, by contrast, is computed after calibration. A reader cannot tell how much of the "far below the human reference" message is overconfidence, which calibration largely removes, rather than wrong judgements.
**Evidence Anchor**: `table: Table 1 Qwen2.5-Omni CREMA-D AV −3.26 vs Table 3 "Zero-shot, raw" −3.28 and calibrated "Zero-shot" −2.00`
**Why it matters**: §5.1 frames the problem for the whole paper. Mixing raw scores in §5.1 with calibrated scores in §5.2 makes the claimed size of the gap ambiguous.
**Suggestion**: State in the Table 1 caption that the scores are raw. Add calibrated log-likelihoods, either as a second block or replacing the accuracy block, which repeats the message. Rephrase the base-rate sentence so that it refers to raw answers.
**Severity**: Minor
**Confidence**: 4 — direct reading of the tables

### W5: Novelty of the "reusable framework" contribution is overstated, and directly related benchmarks are missing
**Problem**: Contribution (4) claims a "reusable diagnostic framework ... applies to any multimodal model and any dataset with per-condition ratings". The framework is a log-likelihood score plus a cue-integration decomposition adapted from Massaro & Egan [7]. Its reusability is bounded by the scarcity of datasets with per-condition vote distributions, and the paper names only CREMA-D and RAVDESS. Related work also omits recent omni-model emotion benchmarks that evaluate audio-only, visual-only, AV and conflict conditions, for example AV-EMO-Reasoning (arXiv 2510.07355) and EmoMM (ACL Findings 2026, conflict and missing-modality subsets). Without these, the novelty boundary against "audio-only / visual-only / conflict" evaluation is not drawn. The difference that remains is scoring against per-condition human distributions and decomposing the gap, which is a real difference.
**Evidence Anchor**: `text: §1 l.68–70 "it applies to any multimodal model and any dataset with per-condition ratings"`
**Why it matters**: For a diagnostic paper with no new method, the novelty case has to be stated precisely, or ACs will read it as "another conflict benchmark".
**Suggestion**: Add the two benchmarks to §2 in two sentences, stating that they score against single labels per condition and do not decompose the gap. Reword contribution (4) to say the framework requires per-condition human distributions, which exist for few datasets. Merge it into contribution (1) to free space. The paper's own call to collect such data (§6) then becomes the significance statement.
**Severity**: Minor
**Confidence**: 3 — literature checked by topic search only

### W6: Combination evidence is thin for two of four models and for RAVDESS, yet stated generally
**Problem**: The "conflicts follow the models' own cues" result (§5.3, contribution 2) is uninformative for Baichuan-Omni-1.5 and MiniCPM-o 2.6 on unaltered clips (l.243–245). It cannot separate the rules for the two MiniCPM models on CREMA-D conflict pairs (l.267–269). On RAVDESS "all models depart further from people" (l.245–246), and the network combiner raises the combination gap to 0.55 bits there (l.202). Fig. 4(b) shows only two models. Contribution (2) nevertheless says "the fusion-specific part is small" without qualification.
**Evidence Anchor**: `text: §5.3 l.243–246 "answer “Neutral” to too many single-cue clips for this test to be informative, and on RAVDESS all models depart further from people."`
**Why it matters**: The two-part story depends on combination being shown to be small, not only on it being smaller than perception.
**Suggestion**: Qualify contribution (2) and the conclusion: "for the two models whose single-cue answers are informative, on CREMA-D". Report the RAVDESS combination gap under the network combiner in the abstract range, or state "combination reaches up to 0.55 bits on RAVDESS". Add a one-line table of face-win rates for all four models and both datasets in place of the two-model bar chart.
**Severity**: Minor
**Confidence**: 4

### W7: Density hurts clarity; the main message is buried under robustness numbers
**Problem**: §5 packs a large number of percentage ranges, often overlapping ones, into running text. Examples: 83–100%, 88–100%, 85–105%, 69–100%, 61–69%, 54–63%, 86% vs 84%, 87–102%, and ≥89%. Many have no intervals, and Fig. 2 is the only figure with error bars for the split. The abstract uses 69–100%, the minimum over all combiners, while §5.2 leads with 83–100%. Shares above 100% are not explained for a general reader. §5.4 is titled "Fine-tuning repairs single-cue judgement" but opens with probing.
**Evidence Anchor**: `text: §5.2 l.186–191 "the perception gap accounts for 83–100% ... (cue-first order: 85–105%)"`
**Why it matters**: ICME readers and reviewers skim. The central result should be recoverable from one table or figure, with robustness moved to a compact table.
**Suggestion**: Put all robustness variants into one compact table (rows: variant; columns: perception share per dataset, with CI). This removes about 15 lines of prose. Explain once that a share above 100% means a negative combination gap. Split §5.4 into "Probing" and "Fine-tuning" subsections. Use one consistent headline range in the abstract, introduction and conclusion, and say which combiner it refers to.
**Severity**: Minor
**Confidence**: 4

---

## Detailed Comments *

### Title & Abstract
- The title is attractive, but "Emotion Perception" promises more than the evidence shows (W1). The abstract is well structured, but it needs (i) scoping (four Qwen-backbone models, acted data), (ii) a hedge on the one-model fine-tuning result, and (iii) a note that the failure lies largely after the encoders.

### Introduction
- The motivation is clear and persuasive. The definition of "perception" is given at l.39–42 but is easy to miss; it should come before Fig. 1 and appear in its caption. The four contributions overlap: (1) and (4) can merge, and (2) needs the qualifier from W6.

### Literature Review / Theoretical Framework
- Cue-combination grounding ([4], [5], [7], [19]) is apt. Missing: recent omni/MLLM AV-emotion benchmarks with single-modality and conflict conditions (W5). [18] used per-modality CREMA-D ratings for training. The distinction drawn from it is fine.

### Methodology / Research Design
- The letter read-out with renormalisation is reasonable, but Qwen2.5-Omni puts only 0.77 of its mass on the letters. The free-text check covers 600 clips for one model only.
- The human reference rests on 4–9 votes and is noisy. The fine-tuned AV score (−1.44) slightly exceeds it (−1.47), which should be commented on, since it implies the reference is not a ceiling. The paper says so in §4.1 but not at Table 3.
- Calibration is fitted on other folds, which is good. The paper should state whether the pooling rule and the calibration share folds.

### Results / Findings
- Results are aligned with the research question. Fig. 2 is the key figure and works well. Fig. 3 is clear. Fig. 4(b) shows two of four models. Table 1's grey shading is useful, but the table mixes raw and calibrated framing (W4).

### Discussion
- The limitations are listed honestly but too briefly. Acted/posed data and single-language data should be added. The recommendation to benchmark builders (collect per-condition distributions) is a valuable and fitting ICME message.

### Conclusion
- "For such models" (l.361) is the right hedge. Apply it to the abstract too. "Perception first and fusion second" should become "single-cue judgement/read-out first" (W1).

### References
- Recent and relevant. Several 2026 arXiv preprints are cited, which is acceptable. Add the missing benchmarks (W5). [11] lists TPAMI 2026; check the volume and pages.

---

## Questions for Authors *

1. If "perception" is replaced by "single-cue read-out" throughout, does any claim in the paper change? If not, would you accept retitling to avoid implying encoder-level perception?
2. Do the CREMA-D-trained adapters reduce the perception gap on RAVDESS (shared emotions)? This would separate a repaired single-cue judgement from in-domain adaptation.
3. What are the seed-to-seed variability and interval of the AV-only adapter's perception gap (0.11 vs 0.09 bits)?
4. Why was Qwen3-Omni, which you cite, not evaluated? Would an emotion-tuned MLLM change the split, given that its training targets the read-out you identify?

---

## Minor Issues

### Language / Grammar
- l.9–10: hyphenation "com-bination" across the abstract column is fine in print, but check the camera-ready.
- l.233–234: "Fig. 4 uses the models' raw answers on CREMA-D." The orphaned "D." on its own line wastes a line.

### Citation Format
- [24], [25]: model cards with underscores rendered as spaces ("MiniCPM-o-4 5"). Escape the underscores.
- l.126–127: Hugging Face IDs show the same underscore loss.

### Figures and Tables
- Fig. 2 legend: "(c) CREMA-D / (c) RAVDESS" markers are confusing. Use "CREMA-D (filled), RAVDESS (open)".
- Fig. 2(c) has no error bars, although the caption says error bars are 95% intervals.
- Table 3: add the perception and combination gaps as two extra columns, so the key §5.4 numbers (0.48 → 0.10) appear in a table.

### Layout
- Page 3's single-line orphan; §5.4 needs subsection headings.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 70 | Strong | Per-condition human-distribution scoring with a gap decomposition is new for omni-models; framework novelty overstated (W5) |
| Methodological Rigor (25%) | 72 | Strong | Calibration, Shapley, three combiners, controls; fine-tuning under-replicated (W3) |
| Evidence Sufficiency (25%) | 58 | Adequate | One LLM family, two acted datasets, one-seed key condition (W2, W3, W6) |
| Argument Coherence (15%) | 60 | Adequate | "Perception" label conflicts with read-out finding (W1) |
| Writing Quality (15%) | 62 | Adequate | Precise but overly dense; numbers buried in prose (W7) |
| Significance & Impact (optional) | 68 | Strong | Useful message for ICME affective-computing community and dataset builders |
| **Weighted Average** | **65** | **Major** | ICME overall 3/5 (borderline), confidence 4/5 |

Related-literature check (topic search only):
- [AV-EMO-Reasoning](https://arxiv.org/html/2510.07355v1)
- [EmoMM](https://arxiv.org/pdf/2605.01024)
- [CA-MER](https://arxiv.org/abs/2508.01181v1)
