# Peer Review Report

## Manuscript Information
- **Title**: Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Omni-Modal Models
- **Manuscript ID**: Anonymous ICME 2027 submission
- **Review Date**: 2026-12-18
- **Review Round**: Round 1 review

---

## Reviewer Information

### Reviewer Role *
Peer Reviewer 2 (Domain)

### Reviewer Identity *
Researcher in multimodal emotion recognition (MER challenges, MERBench, AffectGPT/OV-MER, Emotion-LLaMA) and evaluation of omni-modal LLMs.

### Review Focus *
Whether the paper is positioned correctly against current MER and omni-LLM work, and whether its related-work statements are accurate. Whether the letter-probability read-out and the per-model input recipes are fair enough to support a claim about *where* models fail. Whether the choice of models and datasets supports conclusions phrased about "omni-modal models".

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision** — Substantial revisions needed, re-review required after revision
- [ ] **Reject**

(In ICME's accept/reject terms: borderline. I lean towards accept if the read-out confound and model-coverage issues below are addressed or the claims are scoped to match.)

### Confidence Score *
4

### Summary Assessment *
The paper compares four open 7–8B omni-modal LLMs with per-condition human vote distributions on CREMA-D and RAVDESS. It scores each model in bits per human vote and splits the audio-visual gap into a single-cue part and a combination part, using a log-linear pooling rule fitted to people. Its main finding is that 69–100% of the gap is single-cue and mostly comes from the face. Conflict tests (dubbed clips), linear probes and LoRA fine-tuning on human votes are presented as corroborating evidence. From a MER perspective, the question is timely and the framing is novel. Recent conflict benchmarks (CA-MER, EmoMM) blame fusion and attention imbalance, and this paper gives a falsifiable alternative. Using per-modality crowd ratings as a diagnostic is a genuinely useful idea that the MER community has under-exploited. The robustness checks on the decomposition itself are unusually thorough. The domain-level weaknesses are in what the evidence licenses:
- All four models share a Qwen-family LLM backbone, and two of them collapse to "Neutral".
- The paper cites Qwen3-Omni but does not evaluate it, and it tests no emotion-tuned or proprietary model.
- The claim that the failure lies "in the read-out" is confounded with the authors' own first-token letter-probability interface, which is known to diverge from generated answers.
- Three of the four models see a face clip of about 2.5 s as only two or three frames.
- The related work understates what AV-EMO-Reasoning already measures, and it misses work (e.g. LISTEN) that offers an alternative explanation for the voice-only "Neutral" collapse.

None of these is fatal, but the title and conclusion generalise beyond the tested set. I recommend major revision.

---

## Strengths *

### S1: Per-condition human vote distributions used as a diagnostic, not just a target
MER benchmarks (MER2023/24/25, MERBench, EmoBench-M, AV-EMO-Reasoning) score models against one label or label set per clip. This paper uses the A/V/AV crowd-rating design of CREMA-D and RAVDESS, which exists in the original datasets but is almost never used in MER evaluation, to ask *where* a model departs from people. Expressing every comparison in bits per vote, with base-rate and leave-one-rater-out references, makes the models, conditions and datasets directly comparable. The framework transfers to any dataset with per-condition ratings.
**Evidence Anchor**: `text: §1 "scoring them against per-condition human vote distributions and splitting the gap to people into a single-cue and a combination part in a single unit"`

### S2: Direct, testable counterpoint to the fusion-centric account in recent conflict benchmarks
CA-MER [14] and EmoMM [15] attribute audio over-reliance under conflict to attention imbalance in fusion. The paper shows that even a rule that always follows the model's own face-only answer would let the face win in only 18–42% of conflict pairs. On this evidence, the low face-win rate is largely a face-reading problem and not a weighting problem. This is a substantive, falsifiable contribution to an active debate in the MER community.
**Evidence Anchor**: `text: §5.3 "even always following its own face-only answer would let the face win in only 18–42% of pairs"`

### S3: The decomposition result is robust to analysis choices
The single-cue share holds under both Shapley orders, per-emotion weights, a 16-unit network combiner, vote-like inputs, temperature-only calibration and recalibration after pooling. Table 2 makes the range visible instead of reporting one favourable number. The paper also reports where the result weakens: RAVDESS with the flexible combiner (69–77%), and Baichuan under reordered options (60–85%).
**Evidence Anchor**: `table: Table 2 — single-cue share ranges across eight alternative analyses`

### S4: Fine-tuning experiment has the right controls
The fine-tuning experiment includes a shuffled-target control, a majority-label comparison, held-out actors, three seeds, and a cross-condition transfer test (AV-only training improving A and V). Together these make the "repairs single-cue judgement" claim more than a correlation.
**Evidence Anchor**: `table: Table 3 — shuffled targets −2.34 vs vote distributions −1.59 vs AV-only training −1.44 on AV`

### S5: Sensible dataset choice for isolating paralinguistic cues
In both corpora, actors speak a fixed set of lexically neutral sentences. This removes most lexical emotion information, so the voice-only condition measures prosody rather than transcription. That property matters for omni-LLMs, which are known to lean on lexical content.
**Evidence Anchor**: `dataset: CREMA-D — "12 emotionally neutral sentences in six emotions" (§3)`

---

## Weaknesses *

### W1: Model set too narrow for the title's generalisation: one LLM family, Qwen3-Omni cited but not tested, no emotion-tuned or proprietary model
**Problem**: All four models are 7–8B models built on Qwen-family language models (§3, §6). Two of them (MiniCPM-o 2.6 and Baichuan-Omni-1.5) are close to degenerate on CREMA-D voice-only, answering "Neutral" to nearly all clips, and §5.3 sets them aside as uninformative for several tests. Qwen3-Omni [2], the strongest current open omni model and the successor of the main model, is cited but not evaluated. No emotion-tuned model is tested, such as Emotion-LLaMA [3], AffectGPT [12], or R1-Omni/HumanOmni (RL-tuned omni emotion models evaluated on RAVDESS). Yet the paper's central prescription is that emotion-targeted training should fix single-cue judgement. Whether existing emotion-tuned omni models already close the single-cue gap, or whether they move the gap into combination, is exactly the test that would confirm or refute the prescription "at scale" (§6, line 367).
**Evidence Anchor**: `text: §6 "All four models are general-purpose open models built on Qwen-family language models, and fine-tuning was tested on one of them and one dataset"`
**Why it matters**: The title ("Omni-Modal Models"), abstract and conclusion state the finding as a property of omni-modal models. The evidence covers effectively two informative models from one backbone family. Shared-backbone effects (e.g. a "Neutral" prior inherited from the Qwen LLM) cannot be separated from architecture-general behaviour.
**Suggestion**: Add Qwen3-Omni (A3B active parameters, so inference cost is comparable) and at least one emotion-tuned model with an omni input (R1-Omni/HumanOmni, or Emotion-LLaMA in its AV setting) on CREMA-D. Report only the Fig. 2 split; one extra row in Fig. 2 fits the page budget. If that is not possible, change the title and abstract to "four Qwen-based open omni-modal models" and move the scope statement from §6 to the abstract.
**Severity**: Major
**Confidence**: 5 — core expertise: omni-LLM emotion evaluation

### W2: The "read-out" localisation is confounded with the authors' own read-out protocol
**Problem**: Every model distribution is the renormalised probability of option letters at the first answer token. For Qwen2.5-Omni only 0.77 of the mass falls on the letters (§3). For instruction-tuned LLMs, first-token letter probabilities are documented to disagree with the generated text answer (Wang et al., "My Answer is C", Findings ACL 2024; "Look at the Text", COLM 2024). Option order changes Baichuan's single-cue share from 60% to 85% (§5.2). The paper then concludes that the failure lies "mainly in the read-out, after encoding" (§1, §5.4, §6), on the evidence that a supervised linear probe on the final hidden state beats the calibrated letter distribution. Part of that gap may therefore be a gap between the hidden state and *this evaluation interface*, not the model's natural answering behaviour. The robustness check with sampled one-word answers covers one model, one dataset and 600 clips.
**Evidence Anchor**: `text: §3 "We read the probability of each option letter at the first answer token. These letters carry most of the probability mass (0.77 on average for Qwen2.5-Omni"`
**Why it matters**: "Read-out" is one of the paper's headline localisations. If the letter interface itself depresses the face-only answers, the prescription would be "evaluate differently", not "train the read-out".
**Suggestion**: (i) Extend the sampled free-form check (generated emotion word mapped to the label set, as in AffectGPT/OV-MER-style evaluation) to all four models on the 600-clip subset. Report the face-only score and the single-cue share in one sentence per model. (ii) In §5.4, separate "the letter read-out we use" from "the model's read-out". (iii) Cite the first-token-versus-text literature. These changes cost about three lines.
**Severity**: Major
**Confidence**: 4 — core expertise: LLM evaluation protocols for emotion

### W3: 1 fps sampling leaves two or three face frames per clip for three of the four models
**Problem**: MiniCPM-o 4.5, MiniCPM-o 2.6 and Baichuan-Omni-1.5 are given 1 frame per second (§3). CREMA-D clips are about 2–3 s long, so these models see two or three frames of a *speaking* face. Facial expression during speech is dynamic and partly masked by articulation, so expression must be integrated over time. The paper's frame-rate control (6 fps versus 2 fps, face share 66% versus 67%) covers only Qwen2.5-Omni, the one model that already gets 2 fps. "Mostly the face" is the second headline claim, and it is most exposed to this input confound for the other three models.
**Evidence Anchor**: `text: §5.2 "shown six frames per second instead of two, Qwen2.5-Omni's face share on 600 clips is 66% (67% at two)"`
**Why it matters**: The "published recipe" choice keeps each model faithful to its defaults, which is fair. But it means that the face gap measures the recipe together with the model. The conclusion that the face is misread "after encoding" (§5.4) cannot be drawn for the 1-fps models without a denser input.
**Suggestion**: Repeat the 600-clip frame-rate control for MiniCPM-o 4.5 and Baichuan at 2–4 fps (both accept multi-frame input) and report the face share. Alternatively, state explicitly that the face finding for those models is conditional on their 1-fps recipe. One sentence in §5.2 suffices for either option.
**Severity**: Major
**Confidence**: 4 — core expertise: video-LLM input recipes

### W4: Related work misstates or understates closely related benchmarks, and misses an alternative explanation for the voice "Neutral" collapse
**Problem**: (a) AV-EMO-Reasoning [13] is described only as benchmarking "audio-visual dialogue". Per its own description, it already scores omni-LLMs under audio-only, video-only, AV and AV-conflict conditions. The novelty is therefore not per-condition *model* evaluation but per-condition *human* references and the decomposition, and the paper should say so. (b) The paper claims that challenges and benchmarks [10]–[12] say "how often a model fails but not where". This overstates the case: MER2023 has a modality-robustness track and MERBench reports unimodal and multimodal ablations. (c) Missing: LISTEN ("Do Audio LLMs Really LISTEN, or Just Transcribe?", EACL 2026). LISTEN shows that audio LLMs default to "neutral" when lexical content is neutral. This is precisely the CREMA-D setting (lexically neutral sentences), and it offers a ready explanation for the Baichuan and MiniCPM-o 2.6 voice-only "Neutral" collapse reported in §5.1. Also missing are EmoBench-M (MLLM emotional intelligence versus humans), R1-Omni, and soft-label/distributional SER work beyond [18]–[20].
**Evidence Anchor**: `text: §2 "evaluate such models against one label or label set per clip, which says how often a model fails but not where"`
**Why it matters**: Accurate positioning is needed for reviewers to judge novelty. The lexical-dominance account (c) predicts the voice-side gap independently of the paper's read-out account, and the paper should engage with it.
**Suggestion**: Rewrite lines 79–91 in about four lines. State what AV-EMO-Reasoning and MERBench already do, then state the delta: human per-condition references and decomposition into one unit. Cite LISTEN in the §5.1 discussion of the "Neutral" collapse. Add EmoBench-M and R1-Omni to the first paragraph.
**Severity**: Major
**Confidence**: 5 — core expertise: MER benchmarks literature

### W5: Posed, English, basic-category datasets limit what the "face" conclusion can say about MER in the wild
**Problem**: Both datasets contain posed, studio-lit, frontal faces of actors producing 6–8 basic categories in fixed English sentences. Current MER practice (MER2024/25, MAFW, DFEW, AffectGPT/OV-MER) is in-the-wild and increasingly open-vocabulary. The paper's limitation paragraph notes the fixed-sentence issue, but the abstract and conclusion do not. "The face" is the component most affected: posed faces are the easiest case for face reading, yet models fail there. The finding could plausibly look different on naturalistic faces, where the human face-only signal is also weaker. RAVDESS intensity levels (normal/strong) are available but unused. They would directly test the claim that the gap is "not confined to ambiguous clips" (§5.2).
**Evidence Anchor**: `dataset: CREMA-D and RAVDESS — posed actors, fixed English sentences, 6/8 basic emotions (§3, §6)`
**Why it matters**: Readers from MER will ask whether a single-cue-dominant gap is a property of the models or of the acted-corpus regime.
**Suggestion**: (i) Report the RAVDESS single-cue gap split by intensity (one sentence). (ii) Mention GEMEP's core set as a third corpus with audio-only, video-only and AV ratings (Bänziger et al., 2012), noting whether per-clip votes are available. (iii) Add one clause to the abstract scoping the result to acted corpora.
**Severity**: Minor
**Confidence**: 4 — core expertise: MER datasets

### W6: Headline ranges mix informative and degenerate models
**Problem**: The abstract's "69–100%" and §5.2's "83–100%" include MiniCPM-o 2.6, which answers "Neutral" in every CREMA-D condition, and Baichuan, which answers "Neutral" for voice-only. For such models, the single-cue gap is close to the total by construction, because their AV answer is also "Neutral". The paper reports 88–100% for "the two models that do not collapse" only for one sub-result, and §5.3 drops the collapsed models from several tests.
**Evidence Anchor**: `text: §5.1 "MiniCPM-o 2.6 does so in every CREMA-D condition, whatever the order of the options"`
**Why it matters**: The ranges overstate how many models independently support the conclusion.
**Suggestion**: In the abstract and in Fig. 2, separate the informative models (Qwen2.5-Omni, MiniCPM-o 4.5) from the collapsed ones. Visual hatching for the collapsed models in Fig. 2 would suffice. This also strengthens the case for adding models (W1).
**Severity**: Minor
**Confidence**: 4 — core expertise: evaluation reporting

### W7: Probe-versus-answer comparison is not a like-for-like test of "read-out"
**Problem**: In §5.4, a linear probe *trained on held-out votes* is compared with the zero-shot answer adjusted only by temperature and per-emotion bias. The probe is in-domain supervised learning, so it would beat any zero-shot read-out even for a model whose read-out works well. The shuffled-target control rules out capacity but not supervision. The encoder-versus-final-layer contrast for the face uses mean-pooled vision features, which is a weak probe for dynamic faces (the paper acknowledges this).
**Evidence Anchor**: `text: §5.4 "The failure thus lies at least partly after encoding, in how the language model reads out what it represents"`
**Why it matters**: The probe-versus-answer comparison carries the "read-out" claim, together with W2.
**Suggestion**: Compare the probe with a matched supervised baseline on the *output* side, e.g. the LoRA model of Table 3, or a linear map from the 6–8 letter logits fitted on the same data. Alternatively, soften "mainly in the read-out" in §1 and §6 to "at least partly after encoding", which is what §5.4 actually supports.
**Severity**: Minor
**Confidence**: 3 — adjacent field: probing methodology

---

## Detailed Comments *

### Title & Abstract
- The title promises a statement about omni-modal models in general. The evidence covers four Qwen-backbone 7–8B models, two of them degenerate (W1, W6). The scope should be added to the abstract.
- The abstract is clear about the two gaps. It should say "on acted corpora" and "letter-probability answers".

### Introduction
- The diagnostic question (single-cue judgement versus fusion) is well motivated and clearly tied to a remedy.
- Line 25: "they weigh the two cues by how reliable each is [4],[5]". This is fine for the human literature. Lines 166–168 later say that the fitted weights are *not* reliability weights, and the introduction could flag that distinction.

### Literature Review / Theoretical Framework
- See W4. The human cue-integration framing (Massaro and Egan; de Gelder and Vroomen; Collignon et al.) is appropriate and rarely seen in MER papers, which is a strength.
- Line 103: "for Gaussian likelihoods this is a log-linear pool". The Gaussian cue-combination result applies to continuous estimates. For categorical emotion posteriors, the log-linear pool is better justified directly as a weighted FLMP, so I suggest dropping the Gaussian clause.
- I checked the recent arXiv references [15]–[17] and [22], plus [14] and [20]: titles and identifiers resolve. MERBench [11] is listed as TPAMI 2026; please confirm the volume and pages.

### Methodology / Research Design
- Read-out and recipe fairness: W2, W3.
- Qwen2.5-Omni requires its specific system prompt for audio output and handles audio-in-video through a flag. Please state the settings for the silent face-only clip (whether the audio track is omitted or set to silence). For the other models, state whether the AV condition interleaves audio per frame (MiniCPM-o) or concatenates the streams (Baichuan).
- The prompt names the condition ("Listen to this audio clip..."). This is reasonable, but it is a potential cue to the model's prior. A sentence confirming that the AV prompt does not privilege either modality would help.

### Results / Findings
- §5.1, Neutral collapse: link to LISTEN (W4c).
- §5.3, dubbed conflicts without lip re-synchronisation: models may detect the audio-visual mismatch itself. Human conflict studies (de Gelder and Vroomen) used synchronised or static stimuli. Please note this when contrasting with CA-MER, whose conflicts are naturalistic.
- Fig. 4 shows only CREMA-D, and RAVDESS appears only in text. This is acceptable for space reasons.

### Discussion
- The call to release per-modality vote distributions is valuable and well argued.
- The EU AI Act statement is accurate (Art. 5 prohibits emotion recognition in workplaces and education).
- "The natural next step is to test this at scale and on other architectures". Existing emotion-tuned omni models already make a cheap first step possible (W1).

### Conclusion
- "should target how each cue is judged first and fusion second" is reasonable for the tested models. Without W1 and W2, it over-generalises.

### References
- The references are recent and mostly well chosen. Missing: LISTEN, EmoBench-M, R1-Omni, and the first-token-versus-text literature (W2, W4).

---

## Questions for Authors *

1. When the face-only answers are generated as free text and mapped to labels, rather than read as letter probabilities, does the face-only score of MiniCPM-o 4.5 and Baichuan-Omni-1.5 improve enough to change the face share or the single-cue share?
2. Does the single-cue share hold for a non-Qwen or emotion-tuned omni model (e.g. R1-Omni/HumanOmni, or Qwen3-Omni as the strongest open omni model)? If an emotion-tuned model has a small single-cue gap, does its residual gap move into combination?
3. For the 1-fps models, what are the face-only score and the face share at 2–4 fps on the 600-clip subset?
4. CREMA-D is distributed with 7,442 clips. Which clip was excluded, and why?

---

## Minor Issues

### Language / Grammar
- Line 104: "generalises Massaro's multiplicative model [7] by an exponent per cue". Clarify that w_A = w_V = 1 recovers FLMP.
- Line 239: the heading "Strong emotions, clear clips" is ambiguous. The paragraph says that the gap is *largest* for anger and surprise.

### Citation Format
- [26], [27]: model cards are acceptable. Add the MiniCPM-o technical report if one exists.

### Figures and Tables
- Fig. 2: mark the collapsed models visually (W6).
- Table 1: the grey cells are hard to see in print. Consider adding an asterisk.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition human references plus decomposition is new to MER and omni-LLM evaluation |
| Methodological Rigor (25%) | 66 | Adequate | Decomposition is robust; read-out and frame-rate confounds remain (W2, W3) |
| Evidence Sufficiency (25%) | 58 | Adequate | Four models from one backbone family, two degenerate; acted corpora only |
| Argument Coherence (15%) | 72 | Strong | Clear story; "read-out" and "omni-modal models" claims run ahead of the evidence |
| Writing Quality (15%) | 78 | Strong | Dense but precise |
| Literature Integration (optional) | 60 | Adequate | Good human-perception grounding; MER benchmark positioning inaccurate; LISTEN, EmoBench-M, R1-Omni missing |
| Significance & Impact (optional) | 72 | Strong | Directly informs the fusion-versus-perception debate in MER |
| **Weighted Average** | 69 | **Major** | |
