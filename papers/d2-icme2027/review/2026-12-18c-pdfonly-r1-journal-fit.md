# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Open Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review (PDF only)

---

## Reviewer Information

### Reviewer Role *
Journal-Fit Reviewer

### Reviewer Identity *
ICME Area Chair for multimedia affective computing; reviews audio-visual emotion recognition, multimodal LLM evaluation and human-label-variation work.

### Review Focus *
Fit to ICME and significance of a diagnostic paper that proposes no new method; whether the claims in the title, abstract, introduction and conclusion are matched by the models, datasets and experiments actually reported; clarity of the main claim and contributions; presentation within 6 pages.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [x] **Minor Revision** — the core claim is supported. The read-out location claim and the scope of the fine-tuning claim must be brought in line with the evidence. No new large experiments are needed.
- [ ] **Major Revision**
- [ ] **Reject**

**ICME-style overall score**: 4 / 5 (accept). I would hold this at 4 only if W1 and W2 are fixed. Left as written, I would score it 3 (borderline).

### Confidence Score *
4

### Summary Assessment *
The paper compares four open 7–8B omni-modal models (Qwen2.5-Omni, MiniCPM-o 4.5/2.6, Baichuan-Omni-1.5) with per-condition human vote distributions (voice-only, face-only, audio-visual) on CREMA-D and RAVDESS. It splits the audio-visual gap to people, in bits per vote, into a single-cue part and a combination part using a log-linear human pooling rule. It reports that the single-cue part dominates (69–100% under three pooling rules), that it comes mostly from the face (61–69%), and that LoRA fine-tuning of Qwen2.5-Omni on human votes mainly reduces the single-cue gap. The question is a good fit for ICME: it is about audio-visual multimedia, affective computing and how multimodal foundation models should be evaluated. The decomposition is simple, uses one interpretable unit and can be reused, and the main claim is tested against a wide range of alternative analyses (split order, calibration variants, flexible combiners, frame rate, answer format, letter mass, option order). The main weakness concerns claims, not data. The introduction and conclusion state as fact where the failure sits ("voice lost at the read-out, face missing before it"), but this rests on a linear-probe comparison that appears only as ranges in one paragraph, with no table. For the face, it is a null result from mean-pooled features. The fine-tuning claim in the abstract also reads more generally than the evidence allows: one model, one dataset, and a one-seed audio-visual-only run that ends up exceeding the human reference. I recommend Minor Revision. The central finding stands, and both problems can be fixed by rewording plus one small table or test.

---

## Strengths *

### S1: The diagnostic question is well posed, and its answer points to a remedy
The paper asks whether models part from people "in judging each cue, or in combining the two", and notes that the answer decides between better single-cue judgement and better fusion. This is a question that single-label benchmarks cannot answer (Sec. 2 contrasts it with CA-MER/EmoMM, which attribute conflict errors to fusion). For ICME this is a useful contribution even though the paper proposes no model. It also challenges a published explanation (attention imbalance in fusion) with a cleaner experimental design.
**Evidence Anchor**: `text: Sec. 1, l.31–33 "The answer decides the remedy, better single-cue judgement or better fusion."`

### S2: A single scoring unit and an additive split make the result easy to read
Scoring in bits per human vote, with base-rate and human-reference anchors (Eq. 1), and the additive split H − M = (H − R) + (R − M) with a Shapley average over both orders (Eq. 3) give a compact, reusable framework. Fig. 1 explains it in one glance.
**Evidence Anchor**: `equation: Eq. (3) — total gap split into single-cue gap H − R and combination gap R − M`

### S3: The main claim is checked against a broad set of alternative analyses
Table 2 shows that the single-cue part stays the larger share across split order, vote-like inputs, temperature-only calibration, recalibration of R, and two more flexible combiners that fit people better (H rises from −1.42 to −1.35 on CREMA-D). The text adds checks on frame rate (6 fps), answer format, letter mass and the 10⁻² floor. An upper-bound test of fusion (best 16-unit combiner on re-mapped cues gains at most 0.14 bits against total gaps of 0.56–1.70) directly addresses the strongest alternative explanation.
**Evidence Anchor**: `table: Table 2 — network combiner row, 74–84% (CREMA-D) and 69–77% (RAVDESS) single-cue share`

### S4: The fine-tuning test includes controls, not just a gain
Fine-tuning includes a shuffled-target control, a majority-label comparison, three seeds for the main rows, calibration applied equally to all conditions, and a re-split of the gap on held-out actors (single-cue gap 0.47 → 0.09). Training on audio-visual clips only, which also improves voice-only and face-only answers, is an informative cross-condition result.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only" improves A (−2.04 → −1.73) and V (−2.02 → −1.87)`

### S5: Scope, limitations and ethics are stated honestly
The paper states that it proposes no new model and that the human reference is not an upper bound. It notes that the 61–69% face-win figure is a prediction, not a measurement, and that RAVDESS raters can overlap across conditions. It includes an ethics note on perceived vs. felt emotion and the EU AI Act. This is good practice for an evaluation paper.
**Evidence Anchor**: `text: Sec. 5.3, l.284–286 "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement."`

---

## Weaknesses *

### W1: The claimed location of the failure ("voice at the read-out, face before it") is stated more firmly than its evidence supports
**Problem**: The introduction (l.41–43, 53–55), Discussion (l.348–349) and Conclusion (l.384–385) state as an established finding that voice information is "encoded but lost at the read-out" and face information is "missing before it". The evidence is a single paragraph in Sec. 5.4 (l.304–317). It compares a linear probe on the final-layer state with a K×K re-mapping of the answer and reports only ranges ("seven of eight model–dataset pairs"; face −0.15 to 0.23 bits). There is no table, no per-model numbers, no statement of which pair fails, and no probe regularisation or capacity control. The face half of the claim is a negative result. It shows that a linear probe on mean-pooled vision-encoder features (pooled over all patches and frames) does no better than the answer, not that the information is absent. Mean pooling can wash out local, short-lived facial cues. The fine-tuning result also sits awkwardly with the claim. LoRA on the language-model layers only (encoders frozen) still improves face-only judgement by 0.21 bits (Table 3, V: −2.02 → −1.81). If the face information were missing before the language model, this would be unexpected unless the gain is label-convention learning. "Before the read-out, in how the frames are encoded or represented" (l.315–316) is also ambiguous: it covers both the vision encoder and the language-model layers.
**Evidence Anchor**: `text: Sec. 1, l.41–43 "Sec. 5.4 locates the failure on this path: for the voice at the read-out, for the face before it."`
**Why it matters**: This is the most specific mechanistic claim in the paper, and it shapes the take-home advice for model builders (fix the read-out vs. fix the visual encoder). An AC cannot check it from the PDF as written. If the face half is wrong, the practical recommendation changes.
**Suggestion**: (a) Add a compact table (about 8 rows × 3 columns: answer re-mapping, final-layer probe, encoder probe, for each model–dataset pair and cue), or at least name the failing pair and give per-cue means with bootstrap intervals. State the probe's regularisation and the number of training clips. (b) Weaken the face half in the introduction and conclusion to what was shown, e.g. "for the face, neither the final-layer state nor mean-pooled encoder features carry more linearly decodable information than the answer". Alternatively, add one positive control showing the information is recoverable from the frames at all, e.g. a linear probe on an off-the-shelf facial-expression model's features, or attention- or face-crop-pooled encoder features, on the same split. (c) Explain how the face-only gain from encoder-frozen LoRA fits with "missing before the read-out". If space is tight, move the 6-fps check into a footnote.
**Severity**: Major
**Confidence**: 4 — core expertise: multimodal model evaluation and probing

### W2: The fine-tuning claim in the abstract and conclusion reads more generally than the evidence supports
**Problem**: The abstract says that training on human votes "repairs mainly this single-cue judgement, whether the clips are single-cue or audio-visual", and contribution (3) says this "test[s] this account". The evidence comes from one model (Qwen2.5-Omni), one dataset (CREMA-D), and train and test sets that share CREMA-D's 12 sentences and its rater pool. The audio-visual-only and all-condition adapters are a single seed for the AV-only row. The AV-trained adapters reach −1.44 bits against a human reference of −1.47 (Table 3), and their combination gap is negative (−0.11 to −0.13). This is consistent with the explanation the authors give in the limitations: the model is learning the dataset's rater conventions. That explanation would equally explain why any training condition lowers the "single-cue gap". As run, the experiment does not separate better cue judgement from learning the rater pool's label prior and conventions.
**Evidence Anchor**: `text: Sec. 6, l.373–374 "part of its gain may be learning the raters' label conventions rather than better cue judgement"`
**Why it matters**: Contribution (3) is presented as the causal test of the account. If the gain is mainly convention learning, the test does not support the claim that single-cue judgement is the bottleneck.
**Suggestion**: Scope the abstract and conclusion explicitly ("for Qwen2.5-Omni on CREMA-D"). Add one cheap cross-dataset test: apply the CREMA-D adapters to RAVDESS on the six shared emotions, with no further training, and report the A/V/AV scores and the re-split. If the single-cue gap shrinks there too, the convention explanation is much weaker. If not, say so. Report seeds for the AV-only row, or mark it as exploratory in the abstract.
**Severity**: Major
**Confidence**: 4 — core expertise: affective computing datasets and fine-tuning evaluation

### W3: The headline 69–100% range leaves out results that fall below it
**Problem**: The abstract gives the single-cue share as "69–100% … after calibration and under three pooling rules". The same paper reports results that fall outside this range: rule-first order alone 68–94% (Table 2), and 60–85% for Baichuan-Omni-1.5 when the answer options are presented in different orders (l.259–260). Shares above 100% (up to 105% and 118%, Table 2) are not explained; they mean the combination gap is negative.
**Evidence Anchor**: `text: Sec. 5.2, l.259–260 "but ranges over 60–85% for Baichuan-Omni-1.5"`
**Why it matters**: The qualitative claim (single-cue part is the larger part) survives every check, but a precise range in the abstract that excludes the paper's own lower values is something a careful reader or AC will spot.
**Suggestion**: State the claim qualitatively in the abstract ("the larger part in every analysis, 60–100% across all checks"), or give the exact conditions behind the quoted range. Add one sentence explaining shares above 100% (negative combination gap: the model fuses better than the human rule applied to its own cues).
**Severity**: Minor
**Confidence**: 5 — directly checkable in the PDF

### W4: The combination analysis is informative for only part of the models and data, but its section title and the conclusion state it in general
**Problem**: The Sec. 5.3 title and the conclusion ("Their answers to conflicting cues follow from those readings") present the combination result as general. The unaltered-clip test is informative only for 2 of 4 models and only on CREMA-D; on RAVDESS "all models depart further from people" (l.271–272), and no number is given. Fig. 4 shows different model subsets in each panel (3, 2 and 2 models) without saying why. "Both models" (l.297) is not defined in the text. The conflict test "cannot single out one rule" (l.294–295), and MiniCPM-o 4.5 on CREMA-D is an exception (0.31 vs. 0.19).
**Evidence Anchor**: `text: Sec. 5.3, l.271–272 "on RAVDESS all models depart further from people"`
**Why it matters**: Contribution (2), that the fusion-specific part is small, rests mainly on the Sec. 5.2 upper-bound test, which is solid. The Sec. 5.3 tests are presented as further support, yet on RAVDESS they partly point the other way.
**Suggestion**: Report the RAVDESS unaltered-clip JSD numbers in one sentence. Say in the Fig. 4 caption which models are shown and why. Phrase the conflict result as "consistent with" rather than "follow from". Name the two models in l.297.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W5: The "single-cue judgement" measured is behaviour on single-cue inputs, not the per-cue processing inside the audio-visual pass. This should be said once, plainly
**Problem**: R applies the human rule to the model's answers on silent video and audio-only input. Inside an audio-visual forward pass the model may process each cue differently, since silent video is an unusual input for these models. The single-cue gap therefore also includes a mismatch between how the model handles an input with one cue removed and how it handles the same cue inside an AV clip. The introduction partly covers this ("covers the whole path from one cue to the model's judgement", l.40–41), but the conclusion's wording "misread the individual cues" suggests an internal per-cue reading.
**Evidence Anchor**: `text: Sec. 3, l.131–133 "a face-only clip as the silent video, and an AV clip as the video with its sound"`
**Why it matters**: The behavioural claim and its practical advice ("target how each cue is judged first") depend on this interpretation. A reader from the fusion literature [16], [17] will raise it.
**Suggestion**: Add one sentence in Sec. 4.2 or Sec. 6 stating that the decomposition is behavioural and that the single-cue gap includes how the model treats unimodal inputs. The AV-only adapter's gains on unimodal inputs (Table 3) are partial evidence that the same judgement is shared, and can be cited for this.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W6: Section 5 is dense; the key mechanism result is in the wrong section and many figures are given only in running text
**Problem**: The read-out probe analysis ("Where the cues fail") sits under the heading "5.4. Fine-tuning repairs single-cue judgement", although it is not about fine-tuning. Many quantitative claims appear only in prose: probe gains, RAVDESS conflict numbers, option-order results, the 6-fps check, and "half of the raters nearly agree" (l.247, which is not defined). The section headings themselves (5.1–5.4) are clear, but within them the reader has to collect numbers from long sentences.
**Evidence Anchor**: `text: Sec. 5.4 heading "Fine-tuning repairs single-cue judgement" followed by l.304 "Where the cues fail."`
**Why it matters**: For a 6-page diagnostic paper, the reader must be able to tie each contribution to one table or figure. At present contribution (1)'s location claim and parts of (2) cannot be checked this way.
**Suggestion**: Split Sec. 5.4 into "5.4 Where the cues fail" and "5.5 Fine-tuning". Make room for the W1 table by shrinking Fig. 3 (one row) or moving the Table 1 accuracy block into one sentence, since it adds little beyond the log-likelihood block. Define "nearly agree" (l.247) precisely.
**Severity**: Minor
**Confidence**: 5 — presentation judgement

---

## Detailed Comments *

### Title & Abstract
- The title is accurate and memorable. "Open Omni-Modal Models" is broader than the sample: four 7–8B models, all built on Qwen-family language models (l.128–129). The abstract does say "four open 7–8B", which partly covers this. Consider "...in Four Open Omni-Modal Models" or keep the title and make the conclusion's "for such models" explicit about the Qwen family.
- The abstract leaves out the read-out location claim, which the introduction and conclusion feature prominently. Either the abstract and conclusion should match, or (as I recommend, W1) the claim should be softened everywhere.
- The fine-tuning sentence needs its scope stated (W2). The 69–100% range needs fixing (W3).

### Introduction
- Motivation and question are clear and well suited to ICME. The four contributions are well delimited. Contribution (4) ("reusable diagnostic framework") is reasonable, but its reuse depends on per-condition ratings, which few datasets have. The Discussion's call to benchmark builders is a good place to make this point.
- l.53–55 repeats the read-out claim as an established finding; see W1.

### Literature Review / Theoretical Framework
- The positioning against CA-MER and EmoMM (fusion explanation) and against audio-LLM prosody under-use is well targeted and gives the paper a clear claim of novelty. The link to cue-integration psychology (Massaro, Ernst & Banks) is appropriate. The paper correctly notes that its pooling weights are population-level and not reliability weights (l.172–176), which avoids an over-reading reviewers would otherwise raise.
- Several citations are 2026 preprints. That is fine for a fast-moving area, but please check the bibliographic details (e.g. [18]) at camera-ready.

### Methodology / Research Design
- The design (per-condition human distributions, cross-fitted pooling rule, cluster bootstrap over actors, calibration before splitting) is sound for the claim. Questions of method detail (probe capacity, calibration-fitting folds for the fine-tuned models, renormalisation over letters for Qwen2.5-Omni with 0.77 mass) are mainly for the methodology reviewer. The letter-mass check (l.254–255) partly addresses the last of these.

### Results / Findings
- Sec. 5.1–5.2 strongly support the main claim. Sec. 5.3 supports it, with the caveats in W4. Sec. 5.4 mixes two kinds of evidence (W1, W6).
- Fig. 2 is clear. In panel (c), filled and open markers for the two datasets are hard to tell apart when printed; consider adding the actual values next to the markers or a second marker shape. Fig. 3 is informative but takes up a lot of space.

### Discussion
- l.355 says combining the conditions "also removes the small fusion remainder". With a single-seed AV-containing run that exceeds the human reference, this should be stated as a possibility rather than a result (W2).
- The recommendation to release per-modality vote distributions is valuable and suits ICME's dataset/benchmark audience.

### Conclusion
- "the voice is encoded but lost at the read-out, the face is missing before it" over-states the evidence (W1). "Fusion second" is reasonable as advice for this model family.

### References
- The format is IEEE-consistent. Key psychology sources and recent MLLM-emotion benchmarks are present.

---

## Questions for Authors *

1. In the probe analysis (Sec. 5.4), which model–dataset pair fails the voice comparison? What are the probe's regularisation and training-set size? Does a probe on face-localised or attention-pooled vision features (or an off-the-shelf facial-expression model) beat the answer on face-only clips? This decides whether "missing before the read-out" holds.
2. If encoder-frozen LoRA improves face-only judgement by about 0.21 bits, where in the language model is that face information recovered, if the face information is missing before the read-out?
3. Do the CREMA-D adapters reduce the single-cue gap on RAVDESS (six shared emotions) without further training? This is the most direct test separating better cue judgement from learning CREMA-D's rater conventions.
4. Which analyses give single-cue shares above 100%, and should those be read as the model fusing better than the human rule applied to its own cues?

---

## Minor Issues

### Language / Grammar
- l.247: "half of the raters nearly agree" — define this (e.g. inter-rater agreement ≥ x in a split-half).
- l.297: "both models" — name them.
- l.183: define H′ in one more clause (the model's AV answers pooled from people's votes with the model's fitted rule).

### Citation Format
- [29], [30]: underscores in Hugging Face URLs are rendered as spaces ("MiniCPM-o-4 5"); the same happens in the text at l.145–146 ("o-4 5", "o-2 6", "Omni-1d5").

### Figures and Tables
- Fig. 4: state in the caption why different models appear in panels (a), (b) and (c).
- Table 1: the grey shading and the accuracy block can be reduced to free space (see W6).
- Table 3: mark single-seed rows visually (e.g. †).

### Layout
- The paper uses all 6 pages including references. Check the ICME 2027 policy on whether references count towards the limit; if they do not, the extra space should go to the W1 table.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 74 | Strong | Applying the human cue-combination split to omni-modal models is new and challenges the prevailing fusion explanation; no new model |
| Methodological Rigor (25%) | 76 | Strong | Many robustness checks; the probe analysis is under-specified |
| Evidence Sufficiency (25%) | 68 | Adequate | Main claim well supported; read-out location and fine-tuning scope thinner than stated |
| Argument Coherence (15%) | 74 | Strong | Clear single question and answer; Sec. 5.4 mixes two arguments |
| Writing Quality (15%) | 70 | Adequate | Precise but dense; many numbers only in prose |
| Significance & Impact (optional) | 72 | Strong | Actionable for MLLM builders and benchmark designers in affective multimedia |
| **Weighted Average** | 72 | **Minor** | ICME overall 4/5, confidence 4 |
