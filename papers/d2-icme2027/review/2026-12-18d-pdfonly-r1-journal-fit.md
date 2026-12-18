# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Open Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 (PDF-only review)

---

## Reviewer Information

### Reviewer Role *
Journal-Fit Reviewer

### Reviewer Identity *
ICME Area Chair for multimedia affective computing (audio-visual emotion recognition, multimodal LLM evaluation, human label variation).

### Review Focus *
Fit to ICME, novelty and significance of a diagnostic paper that proposes no new method, and whether the claims in the title, abstract, introduction and conclusion are supported by the models, datasets and experiments reported. Also clarity of the main claim and how well the evidence is presented within 6 pages.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision**
- [ ] **Reject**

**ICME overall score (1–5)**: 3 (borderline / weak accept if the claim scoping below is fixed)
**Reviewer confidence (1–5)**: 4

### Confidence Score *
4

### Summary Assessment *
The paper scores four open 7–8B omni-modal models (Qwen2.5-Omni, MiniCPM-o 4.5/2.6, Baichuan-Omni-1.5) against human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS. It uses a log-linear human pooling rule and three predictors (H, R, M) to split the audio-visual gap into a "single-cue" and a "combination" part. It reports that the single-cue part dominates (69–100%), mostly through the face, and that LoRA fine-tuning of Qwen2.5-Omni on vote distributions mainly closes the single-cue gap. The paper fits ICME well. The question is crisp, and the decomposition is a real contribution, since it turns per-condition ratings that already exist into a diagnostic that one-label benchmarks cannot give. The robustness work in Table 2 (both split orders, three combiners, calibration variants, option orders, sampled answers, frame rate) is unusually thorough for a 6-page paper. My concerns are about whether the claims match the evidence, not whether the core finding holds.
(i) The read-out localisation ("voice lost at the read-out, face not available in the frozen states") appears in the introduction and conclusion, but it rests on one unreported paragraph of linear probes that do not compare like with like.
(ii) The causal fine-tuning claim rests on one model and one dataset that share sentences and raters between training and test, and its key "any condition" result uses one seed.
(iii) "Consistent across four models" partly rests on two models that collapse to "Neutral". All four use Qwen-family language models, and the acted 12-sentence data limit the generality that the title implies.
These issues can be fixed within 6 pages by scoping the claims, adding one compact probe table, and running one cross-dataset fine-tuning test. Hence Major Revision.

---

## Strengths *

### S1: A clear, decision-relevant diagnostic question with a clean decomposition
The paper asks whether the model departs from people in judging each cue or in combining them, and why that decides the remedy. It answers with a counterfactual substitution (H, R, M, Fig. 1; Eq. 3) that splits the gap additively in one unit (bits per human vote) and averages both orders (a Shapley split). This turns per-condition human ratings, which few datasets have, into a reusable evaluation tool. That is a fitting kind of contribution for ICME's multimedia affective-computing track, even without a new model.
**Evidence Anchor**: `equation: Eq. (3) — H − M = (H − R) + (R − M), with Shapley averaging over both orders (Sec. 4.2)`

### S2: The main claim is unusually robust to analysis choices
Table 2 shows the single-cue share under both split orders, three combiners of growing flexibility, vote-like inputs, temperature-only calibration and recalibration after pooling. Sec. 5.2 adds sampled answers instead of letter probabilities, other option orders and a 6 fps frame rate. In every variant the single-cue part remains the larger one. The bound that even a 16-unit combiner fitted on the model's re-mapped cues gains at most 0.14 bits, against total gaps of 0.56–1.70, is a strong, simple argument against a "fusion is the problem" reading.
**Evidence Anchor**: `table: Table 2 — single-cue share ≥ 68% in every row, both datasets`

### S3: Scoring against vote distributions, with honest reference points
The log-likelihood of votes is framed by base rates and a leave-one-rater-out human reference, which the paper explicitly calls "a noisy estimate, not an upper bound". Accuracy is reported alongside. Table 1 shows plainly that raw model answers fall below base rates, and the authors separate over-confidence (fixed by calibration) from systematic errors such as answering "Neutral" to nearly everything. This is a useful corrective for multimodal emotion recognition (MER) benchmarks that score against one label per clip.
**Evidence Anchor**: `table: Table 1 — grey cells below base rates; human reference −1.44 / −1.21 on AV`

### S4: An intervention, not only a correlation
The fine-tuning test (Sec. 5.4, Table 3) has a shuffled-target control, a majority-label comparison and three seeds for the main condition. Re-splitting the gap after training (single-cue gap 0.47 → 0.09 bits; combination gap unchanged at 0.04–0.06) tests the account directly rather than just restating it. Diagnostic papers rarely close the loop like this.
**Evidence Anchor**: `table: Table 3 — vote-distribution adapter AV −1.59 vs shuffled −2.34 vs zero-shot calibrated −2.00`

### S5: Good ICME fit and responsible framing
The topic (audio-visual emotion perception in omni-modal LLMs) sits squarely in ICME's multimedia and affective-computing scope. Licences, model IDs and an EU AI Act caveat on perceived vs felt emotion are stated. The "Discussion" turns the finding into a concrete recommendation for dataset builders: release per-modality vote distributions.
**Evidence Anchor**: `text: Sec. 6 "collect several ratings per clip and to release the full vote distributions, ideally for each modality separately"`

---

## Weaknesses *

### W1: The read-out localisation is a headline claim, but its evidence is unreported and confounded
**Problem**: The introduction (l. 49–53) and conclusion (l. 390–392) state as findings that "voice information is lost at the read-out" while "face information is not available in the frozen model's states". The only evidence is one paragraph in Sec. 5.4 ("Where the cues fail") with no table or figure, no per-model numbers apart from ranges, and no intervals. The comparison is also not like with like. A linear probe over the full hidden state (thousands of dimensions, trained on people's votes) is compared with a K×K re-mapping of the model's own answer (at most 64 parameters). A probe win of 0.20–0.39 bits can reflect capacity and supervision rather than "information present but lost". The face claim also rests on a null result for linear probes: "no layer … holds linearly more". It is then contrasted with a fine-tuning gain of 0.21 bits. However, fine-tuning also improves the voice by about 0.38 bits (Table 3: −2.04 → −1.66), so the gain does not separate the two cues as the narrative implies. The token positions and pooling used for the layer-wise face probes are not stated.
**Evidence Anchor**: `text: Sec. 5.4 "the voice information is encoded but lost when the answer is formed" and "no layer of the frozen models holds linearly more than the re-mapped answer"`
**Why it matters**: This is where the paper says the single-cue failure happens (the read-out vs the representation), and it is the most likely takeaway for readers interested in remedies. As written, it is the least supported claim in the paper, yet it is promoted to the conclusion.
**Suggestion**: (a) Add a compact table: probe vs re-mapped answer, per cue × model × dataset, with bootstrap intervals and the probed layer/position. (b) Control capacity, for example with a probe on a low-rank (rank-K) projection, or a probe trained on the same number of clips but with shuffled states. Alternatively, report the probe's gain relative to a probe on the encoder features of a randomly initialised model. (c) Close the loop for the voice: replace the model's A answers by the probe's outputs and report how much of the voice part of the single-cue gap disappears. (d) Otherwise, demote both statements in the introduction and conclusion to "linear probes suggest …" and move the paragraph out of "Fine-tuning repairs single-cue judgement" into its own short subsection.
**Severity**: Major
**Confidence**: 4 — core expertise: probing / MLLM evaluation

### W2: The causal claim about fine-tuning is broader than one model × one dataset with shared sentences and raters
**Problem**: The abstract ("training on human votes repairs mainly this single-cue judgement, whether the clips are single-cue or audio-visual"), contribution (3) and the conclusion generalise from LoRA on Qwen2.5-Omni trained and tested on CREMA-D. CREMA-D has 12 sentences and a shared crowd-rater pool. The limitations themselves concede that "part of its gain may be learning the raters' label conventions". The "whether … single-cue or audio-visual" clause depends on the AV-only adapter, which is a single seed (Table 3). The fine-tuned AV score (−1.44) slightly exceeds the human reference on the same test actors (−1.47). That is consistent with learning rater conventions or label priors rather than better perception.
**Evidence Anchor**: `table: Table 3 — "Trained on AV only" row is one seed; AV −1.44 vs human reference −1.47`
**Why it matters**: The prescriptive conclusion ("progress … should target how each cue is judged first and fusion second") rests on this experiment. A convention-learning explanation would predict the same pattern of results, so the test cannot yet tell the two accounts apart.
**Suggestion**: Within the current page budget: (a) evaluate the CREMA-D-trained adapters zero-shot on RAVDESS, mapping the shared six emotions, and re-split the gap. Transfer across actors, sentences and raters is the direct test of "better cue judgement". (b) Run 2 more seeds for the AV-only adapter. (c) If transfer is weak, rephrase the abstract to "on CREMA-D, training on human votes reduces mainly the single-cue gap".
**Severity**: Major
**Confidence**: 4 — core expertise: MER evaluation

### W3: The models and data do not support the generality the title and abstract imply
**Problem**: The title says "Open Omni-Modal Models" and the abstract says "For these models, human-like audio-visual emotion judgement is limited mainly by how each cue is judged". All four models are 7–8B general-purpose models on Qwen-family language models (Sec. 3). Qwen3-Omni is cited [2] but not evaluated. Two of the four models degenerate: MiniCPM-o 2.6 answers "Neutral" in every CREMA-D condition, and Baichuan-Omni-1.5 does so on nearly all voice-only clips (Sec. 5.1). For a model whose single-cue answers are constant, a large single-cue gap is close to true by construction. So "consistent across the four models" (l. 43) partly counts degenerate cases. Both datasets are acted, with a few fixed English sentences, and the limitations say the face share "may depend on this".
**Evidence Anchor**: `text: Sec. 5.1 "MiniCPM-o 2.6 does so in every CREMA-D condition, whatever the order of the options"`
**Why it matters**: ICME readers will read the title as a statement about the class of omni-modal models. The evidence covers one family, one scale and two posed datasets, and two of the four models contribute little independent evidence.
**Suggestion**: (a) Scope the title and abstract, e.g. "… in Four Open 7–8B Omni-Modal Models on Acted Speech". (b) Report the headline range for the two non-collapsing models as the primary number (the paper already gives 88–100%) and label the other two as degenerate cases. (c) Add one model from a different language-model family or scale, e.g. Qwen3-Omni-30B-A3B or a non-Qwen omni model, even on a 600-clip subset as used for the other robustness checks. (d) Note explicitly that in-the-wild MER data lack per-condition ratings, so the claim cannot yet be tested there.
**Severity**: Major
**Confidence**: 4 — core expertise: omni-modal MLLM benchmarking

### W4: The headline range in the abstract is selected from Table 2 without saying so
**Problem**: The abstract reports "69–100% under three pooling rules". The text of Sec. 5.2 reports 83–100% for the main rule. Table 2 contains values outside 69–100%: 68% (rule-first order, CREMA-D) and 103–118% (vote-like inputs). The table explains that shares above 100% mean the model's AV answer beats the rule on its own cues, i.e. a negative combination gap. The abstract range is therefore one slice (Shapley split × three combiners), and a reader cannot tell this.
**Evidence Anchor**: `table: Table 2 — rule-first order only 68–94% (CREMA-D); vote-like inputs 103–118%`
**Why it matters**: The abstract is the claim most readers check. A selectively chosen range invites the suspicion that the numbers were cherry-picked, even though the full table actually strengthens the claim.
**Suggestion**: State in the abstract: "83–100% with the log-linear rule and at least 68% in every variant we tried (Table 2)", or define the slice explicitly ("under the Shapley split with three pooling rules").
**Severity**: Minor
**Confidence**: 5 — direct reading of the manuscript

### W5: The combination analyses switch from calibrated to raw answers and from 4 models to 2–3, which weakens the "conflicts follow own cues" claim
**Problem**: Sec. 5.2 works with calibrated answers. Sec. 5.3 and Fig. 3 use raw answers on CREMA-D only. Fig. 3a omits MiniCPM-o 2.6, Fig. 3b shows two models, and Fig. 3c shows two models. Raw answers are strongly over-confident (Table 1), so almost any combiner applied to them will name the arg-max of the sharper cue. This alone could produce the "64–97% … AV answers follow largely from the single-cue answers" result, and the paper admits that "the test cannot single out one rule". In addition, no humans rated the dubbed clips, and the voice is not lip-synchronised, which may make the face less credible to the model.
**Evidence Anchor**: `text: Sec. 5.3 "Fig. 3 uses the models' raw answers on CREMA-D" and "the test cannot single out one rule"`
**Why it matters**: Contribution (2) ("under conflict the answers follow largely from the single-cue judgements") is listed as a main finding, yet its evidence is the weakest-controlled part of the results.
**Suggestion**: Repeat the conflict test with calibrated answers (one sentence and one number per model). Give a chance baseline for the 64–97% agreement, i.e. the agreement with a rule that ignores one cue. Then either demote contribution (2) to supporting evidence or merge it into contribution (1). This also frees space for W1(a).
**Severity**: Minor
**Confidence**: 4 — applying general evaluation standards

### W6: The paper is dense and some structure works against the main message
**Problem**: Many results are given only as ranges in running text: probe gains, face-information recovery of 26–56% and 0–41%, per-emotion results, robustness. The probe analysis sits under a heading about fine-tuning (Sec. 5.4). Fig. 2(c)'s legend entries are labelled "(c) CREMA-D", "(c) RAVDESS". The four-item contribution list overlaps with the abstract and the first paragraph of Sec. 1 almost sentence by sentence (e.g. "at most 0.14 bits" appears three times on page 1).
**Evidence Anchor**: `text: Sec. 1 "Even the best combiner we could fit to a model's own cues gains at most 0.14 bits"`
**Why it matters**: A diagnostic paper's value is in how easily readers can extract and reuse the numbers. At present, key numbers are hard to find, and page 1 spends space on repetition.
**Suggestion**: Cut the intro paragraph l. 43–55 to two sentences, since the contribution list repeats it. Use the freed space for the probe table (W1) and a one-line per-emotion summary. Give "Where the cues fail" its own subsection (5.4), with fine-tuning in 5.5. Clean up the Fig. 2 legend.
**Severity**: Minor
**Confidence**: 5 — presentation

---

## Detailed Comments *

### Title & Abstract
- The title is attractive but over-general; see W3. "Open Omni-Modal Models" should be scoped to the four 7–8B models and to acted data.
- The abstract is well structured (question → measure → split → result → intervention). The "69–100%" range should be defined (W4). The final sentence is acceptable because of "For these models", but the abstract should mention that fine-tuning used one model on one dataset.

### Introduction
- The motivation is strong and well suited to ICME: one-label benchmarks cannot say why a model disagrees with people.
- The research question is crisp. The single-cue gap is defined as covering "the whole path from one cue to the model's judgement". This definition is good, but it makes "single-cue" a wide bucket (encoder, connector, language model, read-out, calibration). The paper should say plainly that the result is about where the gap arises relative to fusion, and that it is not a component-level localisation. Only Sec. 5.4 attempts that, and W1 applies to it.

### Literature Review / Theoretical Framework
- The positioning against CA-MER and EmoMM ("scored against one label, a fusion fault and a misread face look alike") is the sharpest novelty argument. It could be made more explicit: these works conclude that the problem is fusion, and this paper suggests that their conflict results are also consistent with poor single-cue reading. That is a significant, ICME-relevant point.
- The link to Massaro's FLMP and reliability weighting is appropriate. The paper also correctly notes that population-level weights are not reliability weights.

### Methodology / Research Design
- Letter-probability read-out: Qwen2.5-Omni puts only 0.77 of its mass on the letters. The sampled-answer check (Sec. 5.2) is reassuring.
- The decomposition assumes that a model's answer on an isolated cue reflects how it judges that cue inside an AV clip. For people this assumption is standard. For models, modality-dropout effects (e.g. a silent video is out of distribution) could inflate the single-cue gap. The AV-only adapter improving A/V answers is indirect support. One sentence on this assumption would help (see Q2).
- RAVDESS raters could see the same recording in several conditions (limitations). This makes the human A, V and AV distributions non-independent there, and should be flagged where RAVDESS results differ (e.g. the larger combination gaps with flexible combiners).

### Results / Findings
- Sec. 5.1–5.2 are convincing. Fig. 2 is clear.
- Sec. 5.3: see W5. Sec. 5.4: see W1 and W2.

### Discussion
- The limitations are candid, which is to the authors' credit. However, the discussion repeats the read-out localisation as settled (l. 353–355) while the limitations do not mention the probe-capacity caveat.

### Conclusion
- It over-infers in two places: the read-out claim (W1) and the prescriptive "should target … first" (W2/W3). It should be hedged to the evidence.

### References
- Many references are 2026 arXiv preprints (e.g. [17], [19], [21], [23], [26], [27]). I could not confirm several of them in Crossref, which indexes arXiv poorly. The authors should check identifiers and add venues where they exist. [11] (MERBench, TPAMI 2026) and [13] (ACM MM 2026) should have volume/page details if they are available.

---

## Questions for Authors *

1. If you replace each model's voice-only answers with the held-out linear probe's predictions and recompute H − R, how much of the voice part of the single-cue gap closes? Does a probe with capacity matched to the K×K re-mapping still win?
2. How do you rule out that a silent video or an audio-only clip is out of distribution for these models, so that their single-cue answers understate how they use each cue inside AV clips? Is the face share of the gap similar if you instead use the model's AV answer with one modality masked (e.g. AV with the audio muted to silence)?
3. Do the CREMA-D-trained adapters transfer to RAVDESS (shared emotions), and does the single-cue gap shrink there too? This separates better cue judgement from learning rater conventions.
4. Why was Qwen3-Omni, which you cite, not evaluated? Would a non-Qwen language-model backbone be feasible on the 600-clip subset?

---

## Minor Issues

### Language / Grammar
- l. 43–55 and the contribution list repeat each other almost verbatim; condense.
- l. 208 "the two models that do not collapse to 'Neutral'" should name the two models.

### Citation Format
- arXiv-only references: add venues where published; double-check IDs (see References above).

### Figures and Tables
- Fig. 2: the legend labels "(c) CREMA-D", "(c) RAVDESS" should be "CREMA-D (c)", or the marker shapes should be explained in the caption.
- Fig. 3(b): the RAVDESS and MiniCPM-o 4.5 values are only in the text; add them as bars or as a footnote row.
- Table 2: the "H" column is blank for the order and calibration variants. Mark it "same as main" or "—" to avoid confusion.
- Table 3: state the number of test clips per condition (only the AV count, 1,557, is given) and give intervals for the AV-only row.

### Layout
- Equation (3)'s underbrace labels are very small at print size.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 72 | Strong | A new, reusable decomposition for MLLM emotion diagnosis; no new model, which is appropriate for a diagnostic paper |
| Methodological Rigor (25%) | 68 | Adequate | Main split very robust; probe and fine-tuning tests under-controlled (W1, W2) |
| Evidence Sufficiency (25%) | 62 | Adequate | Four models, but two degenerate and all from one family; one model/dataset for the intervention (W2, W3) |
| Argument Coherence (15%) | 70 | Strong | Clear question → answer; conclusion goes beyond the evidence on read-out and prescription |
| Writing Quality (15%) | 68 | Adequate | Precise but dense; repetition on p. 1; key numbers only in running text |
| Significance & Impact (optional) | 74 | Strong | Recasts the "fusion problem" narrative in recent MER-LLM work; useful for dataset builders |
| **Weighted Average** | **67** | **Major** | |
