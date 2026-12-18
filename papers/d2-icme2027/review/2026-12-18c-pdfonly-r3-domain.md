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
Researcher in multimodal emotion recognition (MER challenges, MERBench, AffectGPT, Emotion-LLaMA) and in evaluating omni-modal LLMs.

### Review Focus *
How well the paper covers and positions itself against the literature, and whether its statements about related work are accurate. Whether the letter-probability read-out and the input recipes are fair to each model. Whether the choice of models and datasets supports conclusions stated about "omni-modal models" in general, and whether the domain statements are correct.

---

## Overall Assessment *

### Recommendation *
- [ ] **Accept**
- [ ] **Minor Revision**
- [x] **Major Revision**
- [ ] **Reject**

(For ICME, which has no second round: weak accept if the scoping and read-out issues below can be fixed in the camera-ready version, otherwise borderline.)

### Confidence Score *
4

### Summary Assessment *
The paper compares four open 7–8B omni-modal models with human vote distributions collected separately for voice-only, face-only and audio-visual presentations of CREMA-D and RAVDESS clips. Using a log-linear pooling rule fitted to people, it splits the audio-visual gap into a single-cue gap and a combination gap. It reports that the single-cue gap accounts for 69–100% of the total, that about two thirds of it comes from the face, that conflict behaviour follows from the models' own single-cue answers, and that LoRA training on vote distributions mainly repairs single-cue judgement.

From a MER perspective the framing is new and useful. Per-condition human vote distributions are an underused resource, and the paper uses them more carefully than most MLLM emotion benchmarks, which score against one label per clip. The analysis is careful, has many robustness checks, and is honest about what the dubbed-clip test can and cannot show.

My concerns are about scope and fairness rather than the decomposition itself:
- All four models share a Qwen-family language model, and none is emotion-tuned. Yet the title and conclusion speak of "omni-modal models", and Qwen3-Omni, which the paper itself cites, and the emotion-tuned models it cites (R1-Omni, Emotion-LLaMA, AffectGPT) are not evaluated.
- The central "mostly the face" result is confounded with very sparse frame sampling. At 1 fps a CREMA-D clip of about 2–3 s gives the model only two or three frames. The 6 fps check covers only Qwen2.5-Omni.
- The letter read-out is fragile for two of the four models (Neutral collapse, a 60–85% swing with option order).
- The related work misses the balanced-multimodal-learning line, which established modality imbalance on CREMA-D itself, and soft-label emotion recognition, the direct precedent for training on vote distributions.

These issues are fixable within 6 pages, mostly by rescoping the claims and adding one or two models and controls. Hence Major Revision.

---

## Strengths *

### S1: Per-condition vote distributions as the evaluation target
Scoring models against separate A, V and AV human vote distributions (in bits per vote, framed by a base-rate floor and a leave-one-rater-out human reference) is a real step beyond accuracy-against-majority-label. MER2023/2024, MERBench, EmoBench-M and AffectGPT's MER-UniBench all score against single labels. The paper's point that a fusion fault and a misread face look alike under one label is correct and important for the MER community.
**Evidence Anchor**: `text: §2 l.93–94 "Scored against one label, a fusion fault and a misread face look alike; Sec. 5.3 separates them."`

### S2: The decomposition survives many reasonable alternatives
The single-cue share is reported under both orders of the split (Shapley average), two calibration variants, vote-like inputs, R recalibrated after pooling, per-emotion weights and a 16-unit network combiner. A combiner fitted to a model's own re-mapped cues gains at most 0.14 bits. This closes off the obvious objection that the log-linear rule simply describes people poorly.
**Evidence Anchor**: `table: Table 2 — single-cue share 69–100% across all combiners (network: 74–84% CREMA-D, 69–77% RAVDESS)`

### S3: Careful, honest treatment of the conflict experiment
The authors state plainly that nobody rated the dubbed clips, so the 61–69% face-win figure is a prediction of the rule and not a measurement. They show that the models' low face-win rate is bounded by their face-only answers ("even always following its own face-only answer ... 18–42%"). This directly and fairly re-reads the "audio over-reliance" finding of CA-MER and EmoMM.
**Evidence Anchor**: `text: §5.3 l.284–286 "No people rated the dubbed clips, so the 61–69% is the rule's prediction, not a measurement."`

### S4: Controlled fine-tuning with appropriate controls
The fine-tuning test uses held-out actors, a shuffled-target control, a majority-label comparison and three seeds. The cross-condition transfer result (AV-only training recovers 84%/70% of the single-cue gains) is a neat, falsifiable test of the account.
**Evidence Anchor**: `table: Table 3 — AV-only adapter: A −1.73, V −1.87 vs. zero-shot −2.04/−2.02; shuffled control −2.20/−2.38`

---

## Weaknesses *

### W1: The claims are general, but the models are one family and none is emotion-tuned
**Problem**: The title, abstract and conclusion speak of "omni-modal models" ("For these models ... limited mainly by how each cue is judged"; "progress ... should target how each cue is judged first"). Yet all four models are 7–8B, general-purpose and built on Qwen-family language models (§3, §6). Two of the four collapse to "Neutral" on CREMA-D, so the informative tests (Fig. 4a, 4b) rest mainly on two models. The paper cites, but does not evaluate:
- Qwen3-Omni [2], an open, newer and stronger omni model.
- Emotion-tuned omni and audio-visual models: R1-Omni [14] (built on HumanOmni), Emotion-LLaMA [3] and AffectGPT [12].

The emotion-tuned models are exactly the cases where single-cue judgement might already be repaired by emotion supervision, which is the paper's own proposed remedy.
**Evidence Anchor**: `text: §3 l.128–130 "All four are general-purpose models of 7–8B parameters built on Qwen-family language models; none is tuned for emotion."`
**Why it matters**: Without an emotion-tuned model, the paper cannot tell whether the face bottleneck is a property of omni models or of general-purpose instruction tuning. That distinction is the main question a MER reader will ask. With only one language-model family, the "fusion second" prescription cannot be generalised either.
**Suggestion**:
- Add at least one emotion-tuned open model with audio and video input (R1-Omni, or HumanOmni-7B, which has a face-specific branch) and Qwen3-Omni-30B-A3B. Even CREMA-D alone, with the Fig. 2 split, would do.
- If space or compute does not allow this, rescope the title, abstract and conclusion to "four general-purpose Qwen-based open omni models", and move the "fusion second" prescription to the Discussion as a hypothesis.
- One row per model in Fig. 2 costs little space.
**Severity**: Major
**Confidence**: 5 — core expertise: MLLM emotion evaluation

### W2: The "mostly the face" and "face missing before the read-out" claims are confounded with sparse frame sampling and low-resolution video
**Problem**: Frames are sampled at 1 fps for three of the four models and 2 fps for Qwen2.5-Omni. CREMA-D clips are short (a few seconds) and low-resolution, so MiniCPM-o and Baichuan see roughly two or three frames, often the neutral onset frame. The only check is Qwen2.5-Omni at 6 fps on 600 clips. The face-share result (61–69%) and the probe result ("mean-pooled vision-encoder features do no better than the answer") could therefore reflect the input recipe and not the visual encoders. The abstract states that the gap "stems mostly from the face" without this caveat.
**Evidence Anchor**: `text: §3 l.133–135 "frames are sampled at 2 per second for Qwen2.5-Omni and 1 per second for the others, as in their recipes"`
**Why it matters**: This is the paper's most actionable claim for model builders ("the face fails before the read-out"). If denser sampling or face cropping recovers much of the face gap, the diagnosis changes from "encoder" to "recipe". Following the published recipe is a defensible default, but it is not the same as measuring the model's capacity to read faces. Human face-only raters saw the full video.
**Suggestion**:
- Repeat the face-share and vision-probe analyses at a higher frame rate (e.g. 4–6 fps, within each model's context limit) for at least MiniCPM-o 4.5 and Baichuan-Omni-1.5. Report the number of frames per clip.
- Add a reference visual probe: features from an off-the-shelf facial-expression model (e.g. one trained on AffectNet or DFEW) on the same frames, mapped linearly to people's V votes. This separates "information absent from the sampled frames" from "information lost by the omni model's vision encoder".
- One sentence plus one table row suffices.
**Severity**: Major
**Confidence**: 4 — core expertise: audio-visual MER pipelines; the effect size of the frame-rate change is not known to me

### W3: The letter-probability read-out is fragile for two of four models, and its fairness is not established
**Problem**:
- Baichuan-Omni-1.5 answers "Neutral" to nearly all CREMA-D voice-only clips, and MiniCPM-o 2.6 does so in every CREMA-D condition "whatever the order of the options".
- For Baichuan the single-cue share ranges over 60–85% across option orders.
- Letters carry only 0.77 of Qwen2.5-Omni's first-token mass.
- The free-generation check (sampled one-word answers) is run only on Qwen2.5-Omni, the model with the healthiest read-out.

MCQ letter scoring is known to suffer letter and position bias in Qwen-family models. A Neutral collapse that does not depend on option order could equally be a prompt or read-out effect, e.g. the condition-naming prompt ("Listen to this audio clip...") combined with neutral lexical content. Free-form answers mapped to labels (the MERBench/AffectGPT practice) might avoid it.
**Evidence Anchor**: `text: §5.2 l.258–260 "the single-cue share stays at 93–99% for MiniCPM-o 2.6 but ranges over 60–85% for Baichuan-Omni-1.5"`
**Why it matters**:
- The 69–100% headline range and the per-emotion pattern (Fig. 3: smallest gap for Neutral, which is the collapse target) partly reflect how the answers are read out, not only how the cues are judged.
- Calibration (per-emotion bias) partially absorbs the collapse, but cannot recover information a collapsed distribution no longer carries.
- The paper's own §5.4 says the voice information is "lost at the read-out". That is consistent with a format effect specific to letter MCQ.
**Suggestion**:
- Extend the sampled free-text robustness check (with label mapping) to Baichuan-Omni-1.5 and MiniCPM-o 2.6 on the same 600 clips, and report the single-cue share.
- Report the letter mass for every model and condition, not only overall.
- Either exclude MiniCPM-o 2.6 from the headline range or report the range with and without it. The paper already partly does this in §5.2 l.208; make it the default in the abstract.
**Severity**: Major
**Confidence**: 4 — core expertise: LLM emotion evaluation protocols

### W4: Missing literature on modality imbalance on CREMA-D itself
**Problem**: The related work frames modality imbalance only through recent MLLM benchmarks (CA-MER, EmoMM). It omits the balanced-multimodal-learning line, which uses CREMA-D as its main testbed and repeatedly reports an under-optimised visual branch in jointly trained audio-visual models. Examples are OGM-GE (Peng et al., CVPR 2022) and its TPAMI extension, PMR, AGM and MMPareto. There are also recent counter-reports that the visual branch is the stronger unimodal branch on CREMA-D.
**Evidence Anchor**: `absence: §2 Related Work — expected the balanced multimodal learning / modality-imbalance literature that uses CREMA-D (OGM-GE and successors); checked §2, §6, reference list [1]–[32]`
**Why it matters**:
- These works make the opposite methodological move: they blame fusion or joint optimisation for the weak visual branch. Engaging with them would sharpen the paper's central single-cue-versus-fusion claim.
- Reviewers from the ICME multimedia community will expect this connection, since CREMA-D is that literature's standard benchmark.
**Suggestion**: Add two sentences and two or three citations in §2 under "Cue combination" or "Emotion in multimodal LLMs". Contrast their training-time imbalance with the paper's inference-time diagnosis.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W5: Missing precedent for training on vote distributions (soft labels in emotion recognition)
**Problem**: §5.4 presents training on human vote proportions as soft targets (and its advantage over majority labels) as a test of the paper's account. Soft-label and distribution-learning training of emotion recognisers has a long history. Examples are Fayek et al. (IJCNN 2016) on soft labels versus ensembles, Ando et al. on soft-target training, and Chou and Lee's "every rating matters" line on SER, of which only [23] is cited. Related work cites [22] (SHALA-LLM) and [23] but not this line.
**Evidence Anchor**: `text: §5.4 l.329 "majority labels help less than vote distributions"`
**Why it matters**: Without this precedent, readers may credit the majority-versus-distribution result as novel. It is a known effect. The novelty here lies in the cross-condition transfer and the gap split.
**Suggestion**: Add one sentence and one or two citations in §2 "Human label variation". Reword §5.4 so that the contribution is the transfer and decomposition result.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W6: The datasets support claims only about acted, lexically neutral, frontal, short clips
**Problem**: CREMA-D and RAVDESS are acted, posed, frontal recordings of fixed, emotionally neutral sentences. This shapes both cues:
- The voice channel carries no lexical cue, which is the known weak spot of audio LLMs that default to "neutral" when the words are neutral ([19], cited by the authors).
- Faces are posed and studio-lit.

The Limitations section acknowledges actors and fixed sentences, but the abstract and conclusion do not. The paper also says "as CREMA-D and RAVDESS do" when it urges per-modality releases, but does not mention that naturalistic MER resources with unimodal annotations exist. CA-MER is built on MER-style TV and movie clips with unimodal and multimodal annotations. Such data would allow at least a majority-label check of the face-versus-voice split on in-the-wild data.
**Evidence Anchor**: `text: §6 l.375–377 "Both datasets show actors portraying emotions in a few fixed English sentences, and the face's share of the gap may depend on this."`
**Why it matters**: The MER community's main targets (MER2023–2025, MAFW, DFEW, MELD) are naturalistic, with lexical content and non-frontal faces. A face-dominant single-cue gap on posed data may not transfer. With natural speech, the voice gap could well dominate through lexical reliance.
**Suggestion**:
- Put "acted" in the abstract or title qualifier.
- In §2 or §6, note naturalistic datasets that carry unimodal labels (e.g. the CA-MER subsets) as the next test.
- If space allows, report the face-only versus voice-only accuracy split of one model on such a set as a sanity check.
**Severity**: Minor
**Confidence**: 4 — core expertise: MER datasets

### W7: Some characterisations of related work are imprecise, and several key citations are very recent preprints
**Problem**: §2 says CA-MER and EmoMM "attribute this to fusion: an imbalance between audio and video tokens in attention". CA-MER (MoSEAR) proposes modality-specific experts plus attention reallocation and evaluates on naturalistic MER-derived data with textual and contextual cues. The paper's dubbed, lexically neutral CREMA-D conflicts are a different regime, so the implied contradiction ("Sec. 5.3 separates them") should be stated as complementary, not corrective. In addition:
- [18], [20]–[22], [25] and [26] are 2026 arXiv preprints, and parts of §2 rest heavily on them. They resolve, but none is peer-reviewed.
- MERBench [11] is cited as TPAMI 2026; please confirm the venue.
**Evidence Anchor**: `text: §2 l.90–93 "and attribute this to fusion: an imbalance between audio and video tokens in attention, which they correct by steering attention"`
**Why it matters**: Positioning against CA-MER and EmoMM is the paper's main contrast with the MER-MLLM literature. Overstating the disagreement invites pushback from those communities.
**Suggestion**: Reword §2 to say that both sets of findings can coexist: models under-use video in conflicts, and this paper shows that on acted clips this follows mainly from weak face judgement. Mark preprints consistently.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W8: Possible tension between "reliability weighting" in the Introduction and the Method's disclaimer
**Problem**: The Introduction and §2 motivate the pooling rule with reliability-weighted cue integration ([4], [5], [24]). §4.2 then states that the fitted weights are "not reliability weighting". The domain framing is fine, but a reader may take the weights as an estimate of reliability weighting. Fig. 2c also reports that "the human rule weighs the face more", which reads as a reliability statement.
**Evidence Anchor**: `text: §4.2 l.174–176 "its weights measure how strongly the population's AV votes follow each cue, not reliability weighting"`
**Why it matters**: This is a clarity issue for affective-science readers. It does not affect the results.
**Suggestion**: Add one clause in the Introduction (l.25) or §2 (l.110) saying that the rule is used descriptively and not as a test of optimal integration.
**Severity**: Minor
**Confidence**: 4 — adjacent field: human cue-integration literature

---

## Detailed Comments *

### Title & Abstract
- The title and abstract generalise to "open omni-modal models". Please add "general-purpose" or "Qwen-based", and "acted" (W1, W6).
- The abstract's 69–100% range mixes healthy and collapsed models. Give the range for the two non-collapsing models as well.

### Introduction
- The diagnostic question is clear and well motivated. The point that the single-cue gap covers the whole path "from the encoder to the answer" is useful and should be kept.

### Literature Review / Theoretical Framework
- Coverage of MLLM emotion benchmarks (MER, MERBench, AffectGPT, EmoBench-M, R1-Omni, AV-EMO-Reasoning, CA-MER, EmoMM) is good and current.
- Missing: the balanced multimodal learning literature on CREMA-D (W4); soft-label training in SER (W5); HumanOmni or emotion-specialised omni models as evaluation candidates (W1); other omni-model modality-reliance evaluations (e.g. OmniBench-style analyses of audio versus vision reliance).
- The gap argument against single-label benchmarks is sound.

### Methodology / Research Design
- Read-out: see W3. Please state the exact prompts for each condition, and for AV whether the prompt mentions both cues. State whether the system prompt required by Qwen2.5-Omni for audio output, or MiniCPM-o's omni mode, was used. All of these affect how the models treat audio.
- Input: see W2. Please also state whether face-only video was given through the video path or as an image list for each model, and the resolution.
- RAVDESS: dropping "none of these" votes changes the distribution. Report how often it was chosen per condition.

### Results / Findings
- Fig. 3: the smallest gap for Neutral coincides with the models' Neutral bias. Please comment on this.
- Fig. 4a/b show only the two or three models for which the test is informative. Say so in the caption.
- Table 1: the accuracy definition ("share of raters who chose the model's top answer") is appropriate and welcome for MER readers.

### Discussion
- The recommendation to release per-modality vote distributions is valuable. Mention MER-style naturalistic resources with unimodal annotations as partial existing examples.
- The EU AI Act note is apt.

### Conclusion
- "should target how each cue is judged first and fusion second" is stronger than the evidence from one model family on acted data. Soften it (W1, W6).

### References
- Several 2026 arXiv preprints. Those I spot-checked resolve, e.g. [17] EmoMM, [18] and [26]. Check the venue years for [11] and [13].

---

## Questions for Authors *

1. How many frames does each model actually receive per CREMA-D face-only clip at the recipe frame rate? Does the face share or the vision-probe result change for MiniCPM-o 4.5 or Baichuan-Omni-1.5 at 4–6 fps?
2. Does an emotion-tuned omni model (R1-Omni/HumanOmni, or Emotion-LLaMA) show the same single-cue/face-dominated split, or has emotion supervision already closed much of the face gap?
3. With free-form answers mapped to labels, does Baichuan-Omni-1.5 or MiniCPM-o 2.6 still collapse to "Neutral" on CREMA-D voice-only clips? What single-cue share results?
4. What exact prompt was used in each condition? Does naming the condition ("Listen to this audio clip") change the answers relative to a condition-neutral prompt?

---

## Minor Issues

### Language / Grammar
- §3 l.145–146: the model identifiers render with spaces in place of underscores ("MiniCPM-o-4 5", "MiniCPM-o-2 6"). Use \texttt and escape the underscore.
- Abstract l.11–12: "after calibration and under three pooling rules" reads ambiguously. Consider "after calibration, under each of three pooling rules".

### Citation Format
- [29] and [30] cite model cards. Also cite the MiniCPM-o technical report if one exists.
- [18]: check the author-name spelling.

### Figures and Tables
- Fig. 2c: the legend markers "(c) CREMA-D" and "(c) RAVDESS" sit in the shared legend. Consider a panel-local legend.
- Fig. 4: say in the caption why MiniCPM-o 4.5 is absent from (b) and MiniCPM-o 2.6 from all panels.

### Layout
- None.

---

## Dimension Scores *

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 78 | Strong | Per-condition human distributions plus the single-cue/combination split is new for MLLM emotion evaluation |
| Methodological Rigor (25%) | 66 | Adequate | Decomposition robust; read-out fragility and frame sampling under-controlled |
| Evidence Sufficiency (25%) | 60 | Adequate | One model family, no emotion-tuned model, acted data only |
| Argument Coherence (15%) | 76 | Strong | Clear chain from diagnosis to fine-tuning test |
| Writing Quality (15%) | 78 | Strong | Dense but precise |
| Literature Integration (optional) | 62 | Adequate | MLLM-MER benchmarks well covered; misses CREMA-D modality-imbalance and soft-label SER lines |
| Significance & Impact (optional) | 72 | Strong | Useful diagnostic for MER benchmark design |
| **Weighted Average** | 70 | **Major** | |
