# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Journal-Fit Reviewer (ICME Area Chair, multimedia affective computing)

### Reviewer Identity *
Area Chair for multimedia affective computing at IEEE ICME. Works on audio-visual emotion recognition and evaluation of multimodal LLMs. Reads diagnostic and benchmark papers regularly; does not specialise in psychophysical cue-integration modelling.

### Review Focus *
Fit to ICME. Whether a diagnostic paper with no new method is novel and significant enough. Whether the claims in the title, abstract, contributions and conclusion match the evidence (models, datasets, experiments). How clearly the main claim and contributions are stated, and how well the paper is presented within 6 pages.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** (ICME-style overall score: **3 / 5, borderline, leaning accept if the claim-scope fixes below are made**)
- [ ] **Reject**

ICME-style score scale used: 5 = strong accept, 4 = accept, 3 = borderline / weak accept, 2 = weak reject, 1 = reject.

### Confidence Score *
4 (high confidence in audio-visual affective computing and MLLM evaluation; I did not re-derive the Shapley split or the probe details)

### Summary Assessment *
The paper asks where four open 7–8B omni-modal models (Qwen2.5-Omni, MiniCPM-o 4.5 and 2.6, Baichuan-Omni-1.5) part from people when they judge emotion from voice and face. It scores the models against per-condition human vote distributions from CREMA-D and RAVDESS (A, V and AV), in bits per vote. A log-linear pooling rule fitted to people splits the AV gap into a single-cue gap (H−R) and a combination gap (R−M). Four results support the main claim that the gap is mostly a single-cue gap, mostly from the face: the Shapley split (69–100% single-cue across rule variants), conflicting-cue dubbing tests, linear probes, and LoRA fine-tuning on human votes.

The question suits ICME well. The use of per-condition human ratings is new and useful for MLLM emotion evaluation, and the robustness work is unusually thorough for a 6-page paper (Table 2, calibration, two split orders, three combiners, option-order and read-out checks). Limitations are stated honestly.

The main problem is scope. Several headline statements go further than the evidence. The "read-out" localisation is stated as "mainly" in the Introduction and Discussion but as "at least partly" in Results. The framework is said to apply to "any multimodal model". The claim that fusion matters little under conflict rests on a test that the authors say cannot tell combination rules apart. The title and conclusion speak of omni-modal models in general, but all four models share Qwen-family backbones, both datasets use acted fixed sentences, and fine-tuning was run on one model and one dataset with no cross-dataset check. The story is also hard to follow on first reading: the reported share ranges (69–100%, 83–100%, 94–105%) are not reconciled, and the raw versus calibrated analyses switch between sections. Most of these fixes are wording changes plus one or two small experiments, so I recommend Major Revision, borderline accept.

---

## Strengths *

### S1: A new, well-motivated evaluation target for MLLM emotion judgement
The paper scores models against per-condition human vote distributions (A, V, AV) rather than one majority label. This turns "how often the model fails" into "where it fails". MLLM emotion evaluation needs this, and it is clearly set apart from single-label benchmarks [10]–[13] and from the fusion-imbalance accounts of CA-MER/EmoMM [14], [15], which the paper directly tests.
**Evidence Anchor**: `text: §2, l.87–88 "Scored against one label, a fusion fault and a misread face look alike; Sec. 5.3 separates them."`

### S2: Thorough robustness work for the main decomposition
Table 2 repeats the split under both Shapley orders, three combiners (log-linear, per-emotion weights, a 16-unit network), vote-like inputs, temperature-only calibration, and recalibration of R. Sec. 5.2 adds checks for sampled answers instead of letters, a high-letter-mass subset, probability floors, option orders and frame rate. The direction of the main finding (single-cue part > combination part) holds in every row.
**Evidence Anchor**: `table: Table 2 — single-cue share stays ≥ 68% in every row on both datasets`

### S3: An intervention, not only a correlational diagnosis
The LoRA study (Table 3) includes a shuffled-target control, a majority-label baseline, three seeds, and an AV-only adapter. The AV-only adapter improves single-cue answers it never saw (84% / 70% of the direct gains). That is a neat test of the claim that one shared single-cue judgement is the thing being repaired.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only" row: A −1.73, V −1.87 vs zero-shot −2.04, −2.02`

### S4: Strong fit to ICME and honest limitations
Audio-visual affect, omni-modal models and human perception sit at the centre of ICME's multimedia scope. The Limitations paragraph names the main threats openly: Qwen-family backbones only, one fine-tuned model, acted fixed sentences, population-level pooling, and no ratings for the dubbed or degraded clips.
**Evidence Anchor**: `text: §6, l.379–381 "All four models are general-purpose open models built on Qwen-family language models, and fine-tuning was tested on one of them"`

---

## Weaknesses *

### W1: The "read-out" localisation is stated more strongly in the Introduction and Discussion than in Results
**Problem**: The Introduction and Discussion say the failure lies "mainly in the read-out, after encoding". Sec. 5.4, the only evidence for this, concludes only "at least partly after encoding". That evidence is a linear probe on mean-pooled vision-encoder features (a weak readout of spatio-temporal facial dynamics) compared with a probe on the final LLM layer at the answer position. The final-layer state has already seen the prompt and the option list, so it is not a clean "representation before read-out".
**Evidence Anchor**: `text: §1, l.41–42 "Sec. 5.4 locates the failure on this path mainly in the read-out, after encoding."`
**Why it matters**: The user-facing claim ("the bottleneck is the read-out") is the paper's most actionable message. As written, it rests on a probe comparison that cannot rule out weak encoder features with a poor pooling method.
**Suggestion**: Either (a) use the Sec. 5.4 wording everywhere: "at least partly after encoding" in §1 l.41–42, §6 l.358–359 and the abstract, or (b) add a stronger encoder probe, such as attention pooling or a small temporal pooling over frame tokens, together with a probe at an intermediate LLM layer before the prompt and options. Then report the curve of decodability by layer in one line or a small inset. Option (a) costs no space.
**Severity**: Major
**Confidence**: 4 — core expertise: probing of multimodal LLMs

### W2: Generality of the title and conclusion goes beyond the four models and two acted datasets
**Problem**: The title and conclusion speak of "omni-modal models", and contribution (4) says the framework "applies to any multimodal model and any dataset with per-condition ratings". The evidence covers four 7–8B open models that all use Qwen-family LLMs (§3, l.121–122) and two acted, fixed-sentence English datasets. Qwen3-Omni is cited [2] but not evaluated, and no proprietary or non-Qwen-backbone omni model appears.
**Evidence Anchor**: `text: §1, l.70–71 "it applies to any multimodal model and any dataset with per-condition ratings"`
**Why it matters**: An AC has to check that headline claims match the scope of the evidence. A single backbone family could share one read-out bias, such as the "Neutral" collapse seen in two of the four models, so the result may describe that family rather than omni-modal models in general.
**Suggestion**: Change "applies to any" to "can be applied to any" and state that it has been shown on four Qwen-family models. Add "open 7–8B" to the abstract's first claim, which is already partly done, and keep "For these models" in the conclusion. If compute allows, add one non-Qwen-backbone omni model, or Qwen3-Omni, on CREMA-D only, as one row in Table 1 and one bar in Fig. 2. A shortened title would also be more accurate, e.g. "…in Open Omni-Modal Models".
**Severity**: Major
**Confidence**: 5 — core expertise: AC-level claim-scope assessment

### W3: The conflict test cannot carry contribution (2) as currently worded
**Problem**: Contribution (2) states that "the fusion-specific part is small: even when voice and face conflict, the models' answers follow largely from their own single-cue judgements." Sec. 5.3 itself admits that the dubbing test cannot separate combination rules. Six different rules, from the human rule to "follow the face", all match the model's top answer in 64–97% of pairs. The two MiniCPM models are uninformative on CREMA-D. No human ratings exist for the dubbed clips, and lip-sync is broken. So the test shows that the models' AV answers can be predicted from their single-cue answers. It does not show that their fusion matches the human rule.
**Evidence Anchor**: `text: §5.3, l.291–292 "The test cannot single out a combination rule"`
**Why it matters**: The paper's main counter-claim to CA-MER/EmoMM [14], [15], that conflict failures come from misread cues rather than fusion, depends on this test. A low-power test that fails to detect a fusion fault is not evidence that the fault is absent.
**Suggestion**: Reword contribution (2) and §5.3 l.298–300 to "in conflicts, the models' AV answers are largely predictable from their single-cue answers; the test does not discriminate combination rules, and the low face-win rate follows from poor face-only readings (18–42% upper bound)". The "upper bound even if always following the face" argument (l.286–290) is the strongest part and should lead. Also report face-win rates on the subset of pairs where the model's face-only answer is correct. This conditional test separates "misread face" from "under-weighted face" directly and fits in one sentence or one extra bar in Fig. 4b.
**Severity**: Major
**Confidence**: 4 — core expertise: audio-visual emotion conflict benchmarks

### W4: The fine-tuning remedy is tested on one model and one dataset, with no transfer test
**Problem**: All of §5.4's training results (Table 3) use Qwen2.5-Omni on CREMA-D. The held-out actors still speak the same 12 sentences and come from the same rater pool. The AV-trained adapter even beats the human reference (−1.44 vs −1.47). That fits learning CREMA-D's rater label priors, for example its strong "Neutral" usage, as well as it fits repairing a general single-cue judgement. Calibration with a per-emotion bias already uses human votes, so the zero-shot vs trained comparison is between two kinds of supervised mapping.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only" AV −1.44 vs "Human reference" −1.47; all rows Qwen2.5-Omni on CREMA-D`
**Why it matters**: The conclusion recommends a direction for the field ("should target how each cue is judged first"). That recommendation needs some evidence that the repair is not dataset-specific.
**Suggestion**: Evaluate the CREMA-D-trained adapters zero-shot on RAVDESS (on the six shared emotions, with calibration fitted on RAVDESS folds) and add one row to Table 3. If transfer holds, the claim becomes much stronger. If not, state that the remedy is dataset-specific. Also hold out sentences, not only actors, if the split allows.
**Severity**: Major
**Confidence**: 4 — core expertise: MLLM fine-tuning for affect

### W5: The reported single-cue shares are hard to reconcile, and the share metric needs a clearer reading
**Problem**: The abstract reports 69–100%, §5.2 says 83–100% (88–100% for the non-collapsing models), Table 2 gives 83–96% / 87–100% for the main rule, and the cue-first and vote-like rows exceed 100% (up to 118%) without explanation. Shares above 100% mean a negative combination gap, i.e. the model's own fusion beats the human rule applied to its cues, which goes against the "fusion is a second obstacle" reading in §6. In the rule-first order, the model's fusion is replaced by a log-linear fit H′ to its behaviour, so any non-log-linear part of the model's fusion is attributed to the cue part. Finally, when single-cue answers are worse than base rates (Table 1), a high single-cue share is expected almost by construction, so the share mixes "where the gap is" with "how much room each part has".
**Evidence Anchor**: `table: Table 2 — "cue-first order only" 94–105% (RAVDESS); "vote-like inputs to the rule" 103–118% (CREMA-D)`
**Why it matters**: Readers, including this AC on first reading, struggle to extract one clear number for the main claim, and the >100% values look like errors unless explained.
**Suggestion**: (a) Use one headline range consistently: the Shapley main range in the abstract, plus "≥ 69% under all variants". (b) Add one sentence explaining what >100% means. (c) Report absolute bits for the combination gap next to the shares (Fig. 2 already shows them, so say so in the text). Add one sentence noting that the combination gap is measured given the model's poor cues, and that the rule-first order (68–94%) is the better estimate of what fusion would cost if the cues were human-like.
**Severity**: Major
**Confidence**: 4 — adjacent field: applying general standards for decomposition analyses

### W6: The main story is dense and hard to grasp on first reading
**Problem**: The paper explains the core idea once, abstractly (§1 l.37–42, Fig. 1), then moves into numbers. Terms such as "single-cue judgement", "read-out", "pooling rule" and "combination gap" are used before a concrete example is given. The Introduction already includes result details (conflict face-win, probes, fine-tuning) that are repeated in the contributions, Results and Discussion, and the claim/evidence mapping is never shown in one place. A reader who is not a cue-integration specialist, which describes most of the ICME audience, has to rebuild the argument alone.
**Evidence Anchor**: `text: §1, l.37–39 "A pooling rule fitted to people then lets us ask what a model would answer if it judged each cue as it does"`
**Why it matters**: Even a correct diagnostic paper has little impact if the audience cannot restate its claim. ICME reviewers outside the subfield will score clarity strictly.
**Suggestion**: Replace the second Introduction paragraph of results (l.43–54) with a 3-line worked example built on one CREMA-D clip. For instance: people's voice votes are mostly Sad, their face votes mostly Angry, and their AV votes favour Angry. The model reads the voice as Neutral and the face as Neutral, so even a human-like fusion of its readings gives Neutral. That is the single-cue gap. Then add a compact claim→evidence list (C1: Fig. 2/Table 2; C2: Fig. 4b; C3: §5.4 probes; C4: Table 3). The space saved from l.43–54 covers this.
**Severity**: Minor
**Confidence**: 5 — core expertise: ICME presentation standards

### W7: Sec. 5.3 uses raw answers while the decomposition uses calibrated answers
**Problem**: The main split (§5.2, Fig. 2, Table 2) uses calibrated answers, but the combination tests in §5.3 and Fig. 4 use raw answers. The paper does not say why, or whether the §5.3 conclusions survive calibration. Calibration changes certainty, which the AV-gain test in Fig. 4a measures directly.
**Evidence Anchor**: `text: §5.3, l.259 "Fig. 4 uses the models' raw answers"`
**Why it matters**: The certainty-gain conclusion ("the gain is lost in the single-cue answers, not in the combination") may be affected by over-confidence, which the authors elsewhere identify as the main reason raw answers fall below base rates.
**Suggestion**: Add one sentence giving the Fig. 4a/b numbers for calibrated answers, or justify using raw answers. The top-1 face-win metric is calibration-invariant except for the per-emotion bias, so say that explicitly.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W8: "Mostly the face" partly depends on human weights and on how much room each cue leaves
**Problem**: The face share (61–69%) falls to 54–63% with one shared weight, so part of it comes from the human rule's face weight (ratio 1.5). People are also far better than base rates on faces (CREMA-D accuracy 64% vs 26%) than on voices (56% vs 44%; Table 1), so the face simply leaves more room. The paper acknowledges the acted-dataset dependence (§6 l.383–384), but the abstract states "stems mostly from the face" without qualification.
**Evidence Anchor**: `table: Table 1 — Accuracy, CREMA-D: Human reference A 56 vs base 44; V 64 vs base 26`
**Why it matters**: A reader may take this as a general statement that omni models' vision side is weak for emotion, whereas it may reflect how informative the face is in these acted datasets.
**Suggestion**: In §5.2 "Mostly the face", add one sentence that normalises the face share by each cue's human headroom (human minus base rate, per cue). In the abstract, write "mostly from the face on these acted datasets".
**Severity**: Minor
**Confidence**: 4 — core expertise

---

## Detailed Comments *

### Title & Abstract
- The title promises more generality than the evidence supports (W2). The phrase "Through Human Eyes and Ears" is apt and memorable.
- The abstract is accurate and appropriately hedged ("For these models"). However, "69–100%" differs from the §5.2 headline (W5), and "stems mostly from the face" needs the dataset qualifier (W8). The read-out claim does not appear in the abstract, which is good, but it does appear as "mainly" in the Introduction and Discussion (W1).

### Introduction
- The question ("judging each cue, or combining the two?") is clear and well motivated, and its practical consequence ("The answer decides the remedy") is stated. This is the paper's best framing and should be the reader's anchor.
- The contributions list overlaps heavily with the paragraph before it. Contribution (4) overclaims (W2), and contribution (2) relies on a non-discriminating test (W3).

### Literature Review / Theoretical Framework
- Positioning against CA-MER [14] and EmoMM [15] is the key novelty argument and is made well. The log-linear generalisation of Massaro's FLMP [7] is appropriate.
- Chou et al. [20] used CREMA-D per-modality ratings for training. The distinction ("not to diagnose multimodal models") is reasonable but should be one sentence clearer about what is new: the decomposition, not the data.
- A large share of the references are 2026 arXiv preprints ([15]–[19], [22], [23]). That is acceptable for a fast-moving area, but the camera-ready should update them to published versions where available.

### Methodology / Research Design
- Scoring by log-likelihood in bits per vote, with base-rate and leave-one-rater-out references, is sound and well explained. The note that the human reference is "not an upper bound" is appreciated.
- The letter read-out loses 23% of probability mass for Qwen2.5-Omni. The sampled-answer check (§5.2 Robustness) addresses this adequately.
- Calibration (temperature + per-emotion bias) uses human votes. This should be stated as a light supervised step when comparing against fine-tuning (W4).

### Results / Findings
- Table 1 and Fig. 2 are clear. Table 2 is information-dense but lacks intervals. One sentence giving the widest CI on the share would help.
- The option-order sensitivity for Baichuan-Omni-1.5 (60–85% share) is an important caveat, currently buried at the end of §5.2. Mention it in the Limitations.
- The §5.4 probe result is interesting but over-interpreted (W1). The fine-tuning result is the strongest support for the main claim (S3) but has limited scope (W4).

### Discussion
- The call to release per-condition vote distributions is a valuable, practical message for the ICME/benchmark community.
- The ethics note (EU AI Act, perceived vs felt emotion) is appropriate and brief.
- "mainly in how the language model reads out what it represents" (l.359) should be softened (W1).

### Conclusion
- "should target how each cue is judged first and fusion second" is a reasonable recommendation, provided the scope is stated (W2, W4).

### References
- The format is consistent. Some entries have non-standard author strings (e.g. [16], [23]); check them against their sources for the camera-ready.

---

## Questions for Authors *

1. In the rule-first order, any part of the model's fusion that the log-linear fit H′ does not capture is attributed to the single-cue part. How large is that residual, i.e. how well does H′ predict the model's own AV answers (bits per vote), on each dataset?
2. On dubbed pairs where the model's face-only top answer is the face's emotion, how often does the face win in the model's AV answer, compared with the human rule's prediction? This separates a misread face from an under-weighted face directly.
3. Do the CREMA-D-trained LoRA adapters improve RAVDESS scores (shared emotions) without retraining? If not, how should the conclusion's recommendation be read?
4. Why does §5.3 use raw rather than calibrated answers, and does the Fig. 4a certainty-gain finding hold after calibration?

---

## Minor Issues

### Language / Grammar
- p.1 l.47–49: "their face-only answers so rarely name the face's emotion that the face can win only in a minority of conflicts" — this is result detail in the Introduction and could be cut to save space for W6.
- p.3 l.174–176: "This order replaces the cues first. The reverse order replaces the rule first" — a short parenthetical formula (H−R vs H−H′) would help.

### Citation Format
- The camera-ready should replace preprints with published versions where available ([14] is already ACM MM 2025; check the others).

### Figures and Tables
- Fig. 2(c): the legend markers "(c) CREMA-D / (c) RAVDESS" sit in the shared top legend and are easy to misread. Move them into panel (c).
- Fig. 4(b): show the RAVDESS bars, or say clearly that only the CREMA-D models with informative answers are plotted.
- Table 2: explain the >100% entries in the caption (W5).
- Table 3: the highlighted row is good. Add the single-cue/combination gap values (0.48→0.10, 0.06→0.03; 0.01) as two columns so readers do not have to look for them in the text.

### Layout
- The paper fits 6 pages with references, and the figure density is high but legible. Fig. 4's legend line is long and wraps poorly at print size.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 70 | Strong | New use of per-condition human ratings to locate MLLM failures; the decomposition adapts known cue-integration analysis |
| Methodological Rigor (25%) | 70 | Strong | Extensive robustness checks and controls; split-order/residual and raw-vs-calibrated issues (W5, W7) |
| Evidence Sufficiency (25%) | 60 | Adequate | 4 Qwen-family models, 2 acted datasets, fine-tuning on 1 model/1 dataset; conflict test low-power (W2–W4) |
| Argument Coherence (15%) | 62 | Adequate | Claims stronger in Intro/Discussion than in Results (W1, W3) |
| Writing Quality (15%) | 60 | Adequate | Precise but dense; main story hard to reconstruct (W6) |
| Literature Integration (optional) | 72 | Strong | Good positioning against CA-MER/EmoMM and cue-combination literature |
| Significance & Impact (optional) | 68 | Adequate | Useful diagnostic and data-release message for ICME; impact limited by scope |
| **Weighted Average** | **64.5** | **Major Revision** | ICME overall 3/5 (borderline), confidence 4 |
