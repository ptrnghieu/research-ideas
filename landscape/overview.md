# Research Landscape: MER, Sentiment, Affective (M)LLMs, Multimodal Learning

**Date:** 2026-12-04
**Purpose:** Find promising research directions by reading what recent surveys say is still open.
**Next step:** pick 2–3 directions → check novelty against recent papers → score with
[`criteria/gap-rubric.md`](../criteria/gap-rubric.md).

> **Important:** these directions come from surveys published 2024–2026. Surveys lag behind
> the field, so some of these gaps may already be partly filled. **Novelty has not been checked yet.**
> That's the job of the next step (search log + closest papers in each scorecard).

---

## 1. How this was done

1. **Search:** the arXiv API (title and abstract search for "survey" / "review" + topic
   keywords), the OpenAlex API (to include journals like IEEE TAC and Information Fusion), and
   web search. Filtered to surveys published 2024 or later.
2. **Selection:** 15 surveys covering the three chosen areas, all with open full text.
3. **Reading:** full text downloaded. For each survey I read the abstract, the
   taxonomy/framing, and the **challenges / future directions / conclusion** sections closely.
4. **Synthesis:** the directions in §4 are the ones **several surveys point to independently**.
   Ideas raised by only one survey are listed separately in §5.

---

## 2. Surveys read

Metadata checked against arXiv / OpenAlex / IJCAI records.

### A. Multimodal emotion recognition (MER) and sentiment

| ID | Survey | Year / venue | Focus |
|---|---|---|---|
| **S1** | Shou, Y. et al. *Multimodal Large Language Models Meet Multimodal Emotion Recognition and Reasoning: A Survey.* arXiv:2509.24322 | 2025, preprint | MLLMs for MER: taxonomy (frozen vs. tuned), datasets, benchmark results |
| **S2** | Zhang, H., Wu, D. et al. *Multimodal Emotion Recognition with Large Language Models.* IJCAI-26 Survey Track | 2026, IJCAI | "MER-with-LLMs" paradigm: data augmentation, affective representation, affective reasoning |
| **S3** | Wu, C. et al. *Multimodal Emotion Recognition in Conversations: A Survey of Methods, Trends, Challenges and Prospects.* arXiv:2505.20511 | 2025, preprint | Emotion recognition in conversation (MERC) |
| **S4** | Hu, G. et al. *Recent Advances in Multimodal Affective Computing: An NLP Perspective.* arXiv:2409.07388 | 2024 (rev. 2026), preprint | Multimodal sentiment analysis (MSA), MERC, multimodal aspect-based sentiment (MABSA), multi-label emotion (MMER) |
| **S5** | Yang, H. et al. *Large Language Models Meet Text-Centric Multimodal Sentiment Analysis: A Survey.* arXiv:2406.08068 | 2024; Sci. China Inf. Sci. 2025 | LLMs for multimodal sentiment |
| **S6** | Ma, F. et al. *Generative Technology for Human Emotion Recognition: A Scope Review.* arXiv:2407.03640 | 2024; Information Fusion | Generative models (GAN, diffusion, LLM) for emotion recognition |

### B. Affective LLMs / MLLMs

| ID | Survey | Year / venue | Focus |
|---|---|---|---|
| **S7** | Zhang, Y. et al. *Affective Computing in the Era of Large Language Models: A Survey from the NLP Perspective.* arXiv:2408.04638 | 2024; Knowledge-Based Systems 2026 | Instruction tuning, prompting, RL for affective understanding and generation |
| **S8** | Hegde, K. & Jayalath, H. *Emotions in the Loop: A Survey of Affective Computing for Emotional Support.* arXiv:2505.01542 | 2025, preprint | Emotional-support applications and their limits |
| **S9** | Wang, J. Y. et al. *A Survey on Human-Centric LLMs.* arXiv:2411.14491 | 2024, preprint | Emotional intelligence, cultural competence, social cognition of LLMs |
| **S10** | Ji, S. et al. *WavChat: A Survey of Spoken Dialogue Models.* arXiv:2411.13577 | 2024, preprint | Speech LLMs; paralinguistic (emotion, style) understanding and generation |

### C. General multimodal learning

| ID | Survey | Year / venue | Focus |
|---|---|---|---|
| **S11** | Wu, R. et al. *Deep Multimodal Learning with Missing Modality: A Survey.* arXiv:2409.07825 | 2024; TMLR 2026 | Missing modalities |
| **S12** | Zhang, Q. et al. *Multimodal Fusion on Low-quality Data: A Comprehensive Survey.* arXiv:2404.18947 | 2024; Information Fusion 2026 | Noisy, incomplete, imbalanced, quality-varying data |
| **S13** | Bai, Z. et al. *Hallucination of Multimodal Large Language Models: A Survey.* arXiv:2404.18930 | 2024, preprint | MLLM hallucination: causes, metrics, mitigation |
| **S14** | Li, S. & Tang, H. *Multimodal Alignment and Fusion: A Survey.* arXiv:2411.17040 | 2024; IJCV 2026 | Alignment and fusion techniques |
| **S15** | Li, Y. et al. *Perception, Reason, Think, and Plan: A Survey on Large Multimodal Reasoning Models.* arXiv:2505.04921 | 2025, preprint | Multimodal reasoning, RL, omni-modal models |

---

## 3. The big picture (in plain words)

1. **Paradigm shift.** MER is moving from small task-specific models (one model per dataset
   and label set) to **MLLMs that recognise *and explain* emotions** (S1, S2, S7).
   Examples: Emotion-LLaMA, AffectGPT, R1-Omni.
2. **But MLLMs are still weak at emotion.** Several studies find that, zero-shot, MLLMs do
   much worse on MER than on other multimodal tasks (S2). Fine-tuned LLMs are sometimes
   still behind older fully fine-tuned models (S7).
3. **Training is moving from SFT to RL** (supervised fine-tuning to reinforcement learning),
   as in general reasoning. S2 notes RL helps on average but makes results less stable on some tasks.
4. **The hard problems are the same as before, now in a new setting.** Asynchronous
   modalities, missing or noisy modalities, subjective labels and cultural variation were
   open before LLMs. They are still open, and MLLMs bring new ones: hallucinated emotion
   explanations, opaque reasoning and poor evaluation.
5. **Evaluation is a weak spot everywhere.** Accuracy and F1 on fixed label sets can't
   assess open-ended emotion explanations (S2, S7, S13).

---

## 4. Candidate research directions

Each direction is backed by at least two surveys. "First impression" is a rough guess
only. The real score comes later, with evidence, using the rubric.

### D1. Grounded emotion reasoning: stopping MLLMs from hallucinating emotions
**The problem:** MLLMs give fluent explanations ("she looks angry because her voice rises")
that may not match the actual audio or video. This is *emotion hallucination*.
- S2: lists "sentiment hallucination" as an unsolved issue, with benchmarks starting to
  appear (e.g. EmotionHallucer).
- S13: the core of multimodal hallucination is *cross-modal consistency*; benchmarks
  aren't standardised; mitigation is empirical with little understanding of why it works.
- S1: MLLM alignment is "coarse and modality-specific" and misses fine affective cues
  (micro-expressions, prosody).
- S7: chain-of-thought follows human *logical* reasoning, which "conflicts with the unique
  mechanisms of human emotion generation" and adds noise.

**Possible angles:** cue-level verification (does each cited cue exist in the input?),
cue-grounded rewards for RL, and contrastive decoding against a modality-removed input.
**First impression:** high significance, good evaluability (MER2023/24, MERR-style
explanation data, emerging hallucination benchmarks), pilot-able with open 7B MLLMs.

### D2. Subjectivity-aware and calibrated emotion recognition
**The problem:** emotion labels are subjective. Annotators disagree, and one "correct"
label is often wrong in principle. Models should express uncertainty and allow several
valid readings.
- S2: "subjectivity-embraced framework" is a named open direction: how to define
  open-vocabulary emotions, how to *evaluate* open-ended interpretations, how to build
  subjectivity-rich data. Confidence calibration (e.g. EmoCaliber) is described as a new baseline.
- S3: inconsistent labelling across datasets and cultures hurts generalisation.
- S7: current metrics can't measure LLM affective ability; evaluation is "an urgent problem".

**Possible angles:** training on annotator distributions instead of majority labels,
calibration of MLLM emotion confidence, and evaluation metrics for open-vocabulary emotion
sets.
**First impression:** strong significance and timely, but evaluation design is itself part
of the research (risky but publishable).

### D3. Missing, noisy and conflicting modalities in the MLLM era
**The problem:** real data often lacks a modality (no face visible, bad audio), or the
modalities disagree (sarcasm, masking a feeling). Older robust-fusion methods weren't built
for MLLMs.
- S11: explicitly calls for "detailed analysis and benchmarks ... to evaluate the
  performance of MLLMs on missing modality problems". Also open: *when* to reconstruct a
  missing modality versus ignore it.
- S12: dynamic (quality-aware) fusion has "great potential" in foundation models.
- S3: modality conflict and uncertainty-aware fusion "need further exploration".
- S5: visual modality contributes little in multimodal sentiment (text dominates).

**Possible angles:** a missing/conflicting-modality benchmark for emotion MLLMs, measuring
modality reliance (do omni models actually use audio and video?), and uncertainty-aware
modality weighting inside MLLMs.
**First impression:** very evaluable (MOSI/MOSEI, IEMOCAP, MELD, CH-SIMS), quick to pilot.
Risk: robust MSA under missing modalities is a crowded area *before* MLLMs; the MLLM angle
needs to be the clear contribution.

### D4. Temporal emotion dynamics in long videos and conversations
**The problem:** emotions change over time (rising tension, lingering sadness), and cues
arrive at different times in each modality. Most models classify fixed windows or single
utterances.
- S1: "critical yet underexplored". It calls for emotion *trajectories*, time-warping
  alignment, state-space models, and **dense temporal annotations**.
- S3: modalities are asynchronous; long-range context in conversations is still hard.
- S11: missing modalities in *streaming* data are barely studied, and sentiment is named
  as an example.
- S7: real-time affective computing needs cross-modal synchronisation.

**Possible angles:** emotion-trajectory prediction instead of per-clip labels, temporally
grounded explanations ("the shift happens at 0:12 when..."), and long-context MLLMs for
conversation emotion.
**First impression:** high significance; the main barrier is evaluation, since densely
annotated data is scarce. That makes a dataset or benchmark contribution possible, but slow.

### D5. Mechanistic understanding of emotion in MLLMs
**The problem:** we don't know *where* or *how* MLLMs represent emotion, or why reasoning
improves recognition.
- S2: "mechanism-level exploration" is a named direction: which parameters drive emotion
  perception, and why affective reasoning helps recognition.
- S13: hallucination fixes lack mechanistic understanding.
- S7: CoT may conflict with how emotions actually arise.

**Possible angles:** probing and activation patching to find emotion features in omni
models, testing whether reasoning steps are causally used (faithfulness), and steering
emotion features.
**First impression:** clearly novel and cheap in compute (analysis of open models).
Top-venue fit is good if the findings are surprising and actionable.

### D6. Reinforcement learning for affective reasoning
**The problem:** RL with verifiable rewards works for maths and code, but emotion has no
single verifiable answer.
- S2: the trend is SFT → RL, but RL causes performance fluctuation on some emotion tasks.
- S15: scaling RL to more modalities and reasoning tasks is a key next step.
- S7: lists open challenges for RL on affective objectives.

**Possible angles:** reward design for subjective labels (links to D2), cue-grounded
rewards (links to D1), and stabilising RL for emotion tasks.
**First impression:** timely but **crowded and fast-moving** (R1-style emotion models are
appearing quickly). High scoop risk unless combined with D1 or D2.

### D7. Paralinguistic and omni-modal emotion understanding
**The problem:** speech carries emotion (tone, prosody), but pipelines that transcribe
speech to text lose it. End-to-end spoken and omni models are new and poorly evaluated on
emotion.
- S10: ASR-based systems lose paralinguistic info, and "limited research" exists on
  generating acoustically appropriate responses to the user's emotional state.
- S15: omni-modal benchmarks show models do much worse when they must combine
  modalities than with a single one.
- S1: omni models (e.g. Qwen2.5-Omni, R1-Omni, HumanOmni) are now evaluated on emotion
  benchmarks such as MME-Emotion.

**Possible angles:** do omni models actually use prosody, or just the words? (Links to D3.)
Emotion-appropriate spoken responses.
**First impression:** significant and growing; strong link to D3 (modality reliance).

### D8. Cross-cultural and multilingual emotion recognition
**The problem:** most data is English or Chinese and culture-specific, and emotional display
rules differ by culture.
- S3, S7, S9, S2 all name it: culture-adaptive training, bias, uneven performance across languages.

**First impression:** high significance, but **data access is the main barrier**.
Feasibility depends on finding suitable multilingual multimodal datasets.

---

## 5. Single-survey ideas (lower confidence)

- **Unified models across affective tasks and granularities** (S4, S2): one model for
  sentiment, conversation emotion, aspect sentiment and emotion causes.
- **Generative data augmentation and synthesis for emotion data** (S6, S7, S15),
  especially synthetic data aligning three or more modalities.
- **New modalities** (S3, S4): gaze, physiology, haptics.
- **Agentic emotion understanding** (S2): emotion-aware agents that plan and use tools.
- **Efficient adaptation** (S1, S3, S7): PEFT, MoE and adapters for emotion MLLMs.
  Useful, but usually seen as incremental at top venues.

---

## 6. Where directions overlap

```
        D5 Mechanistic ──explains──► D1 Grounding ◄──reward── D6 RL
                                        ▲
        D2 Subjectivity ──reward────────┘
                                        │
   D7 Omni/paralinguistic ──modality reliance── D3 Missing/conflicting modalities
                                        │
                                  D4 Temporal dynamics
```

The strongest papers often sit at an intersection, for example D1 + D5 ("we find
*where* emotion hallucination comes from, and fix it"), or D3 + D7 ("omni models ignore
prosody when text is present").

---

## 7. Suggested next step

**My suggestion for the first deep checks:** **D1 (grounding)**, **D3 (modality reliance /
conflict)** and **D5 (mechanistic)**:
- Each is backed by 3+ surveys.
- Each can be piloted on open MLLMs with Kaggle or Vast.ai GPUs and public benchmarks.
- None needs new data to start.

For each chosen direction:
1. Search recent papers (2025–2026) for the closest existing work.
2. Fill in a scorecard in [`gaps/`](../gaps/) with the search log.
3. Score with the rubric → pursue / refine / drop.

---

## 8. Limits of this scan

- Covers 15 open-access surveys. Some relevant paywalled surveys were **not read**, e.g.
  *A Survey of Cutting-edge Multimodal Sentiment Analysis* (ACM Computing Surveys, 2024).
- For each survey I read the framing and the challenges/future sections closely, not every
  methods section.
- The newest survey here is from 2026, but most are 2024–2025. Recent papers may already
  address some gaps.
