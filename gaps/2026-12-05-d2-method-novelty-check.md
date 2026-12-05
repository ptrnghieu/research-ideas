# Novelty check: method options for D2 (2026-12-05)

Options checked (from the D2 method sketch):
- **Option 1, cue-combination account:** compare how humans and omni models combine voice and face
  evidence (reliability-weighted / Bayesian cue combination), and use learned cue weights to combine the
  model's own voice-only and face-only answers.
- **Option 2, fine-tuning to human vote spreads per input condition:** LoRA-tune an omni model so its
  answer distribution matches the human vote distribution for the version shown (A / V / AV).

## Search log

| Date | Where | Query |
|---|---|---|
| 2026-12-05 | arXiv API (2023–26), 12 queries, 386 unique papers | Option 1: (cue integration / cue combination / multisensory integration / ideal or Bayesian observer / reliability weighting / inverse effectiveness / superadditivity / McGurk) × (MLLM / omni / audio-visual LLM / VLM / audio LM); emotion × (modality or cue reliability / cue integration / cross-modal integration); uncertainty × modality integration × emotion. Option 2: (label distribution / soft labels / human label variation / annotator distribution / vote distribution) × MLLM; × emotion × (LLM / fine-tuning / LoRA); distributional or pluralistic alignment × emotion; modality-specific labels × emotion; speech-LLM soft labels; calibration × fine-tuning × emotion × annotators |
| 2026-12-05 | ACL Anthology 2025–26 (33,669 papers, title + abstract) | same keyword families, regex on title + abstract |
| 2026-12-05 | ACM MM + ICASSP 2025–26 (OpenAlex abstracts and ~11,400 titles), Interspeech 2025–26 (2,543 titles), CVPR 2025/26 + ICCV 2025 + workshops (12,227 titles) | same keyword families |
| 2026-12-05 | Web search (2 extended queries) | omni/audio-visual LLM emotion cue integration vs. human raters; fine-tuning audio-visual LLMs on per-modality human vote distributions |

## Option 1: closest papers

| Paper | What it does | Overlap with Option 1 |
|---|---|---|
| **Vision-Language Models Integrate Conflicting Evidence Like Biased Bayesian Observers**, arXiv:2610.19407 (Oct 2026) | Two-parameter Bayesian cue-combination model of how VLMs combine text and image; predicts preferences under unseen degradations; reconciles "text vs. vision dominance" reports | **The framing itself.** Vision + text, synthetic degradations, objective tasks, compared with an ideal observer, not with human data |
| **The Illusion of Grounding: Do VLMs Weigh Retrieved Text and Images Like an Ideal Observer?**, arXiv:2611.23127 (Nov 2026) | Ideal-observer predictions; measures text vs. image weights (Knowledge Inertia / Sensory Capture) in retrieval-augmented VLMs | Same framing; retrieval QA; no humans, no audio |
| **Where Should Language Sit in a Multimodal Model?**, arXiv:2609.07474 (Sep 2026) | Cue-conflict tests on 6 VLMs: cues weighted in reliability order at 11–82% of the ideal observer's slope | Same framing; vision + text and robot policies |
| **PI-MLLM**, arXiv:2610.28264 (Oct 2026) | Viewer-emotion labels under video-only, audio-only and audio-visual conditions (OSVD); Shapley attribution over modality coalitions to call audio-visual evidence synergistic or conflicting | Closest in emotion: per-condition labels and synergy/conflict. But *evoked* emotion on "oddly satisfying" videos, single expert labels (5-annotator check on 100 clips), no human-vs-model integration comparison |
| **AV-EMO-Reasoning**, arXiv:2510.07355 (2025) | Omni-model emotional reasoning benchmark with audio-visual cues | Behavioural evidence on audio-visual emotion; no cue-combination model, no human distributions |
| **LISTEN**, EACL 2026 | Audio LMs predict "neutral" when the words are neutral; lexical dominance | Supports our CREMA-D finding (words → Neutral); audio only |
| **Exploring Cross-Modal Interactions in Unimodal and Multimodal ER** (CAS 2026, UniC dataset) | Non-additive, asymmetric cross-modal effects; modality-specific annotations | Non-LLM fusion model |

**Not found:** a comparison of how an audio-visual (voice + face) model combines cues **against how
humans combine them on the same stimuli**, using per-condition human vote distributions; or a measure of
the "audio-visual gain" (certainty when both cues are present vs. the better single cue) for MLLMs vs. humans.

**Verdict: novelty moderate (3/5, was hoped 4).** The cue-combination *lens* for MLLMs was published
in Sep–Nov 2026 (vision + text). What stays new: (1) voice + face in omni models, (2) a subjective
task, and above all (3) **human integration as the reference** (those papers compare with an ideal
observer, not with people). The paper must cite 2610.19407 / 2611.23127 / 2609.07474 up front and frame
the contribution as "do models integrate like *people* do", not "a Bayesian account of MLLMs".

## Option 2: closest papers

| Paper | What it does | Overlap with Option 2 |
|---|---|---|
| **SHALA-LLM**, arXiv:2606.05376 (Jun 2026) | RL that trains LLMs directly on annotator label distributions (ChaosNLI, GoEmotions, MSP-Podcast); up to 62% lower JS distance | **Training on human label distributions, incl. emotion.** Not audio-visual, no per-condition targets |
| **Video2Reaction**, arXiv:2607.06875 / 2609.01816 (2026) | LoRA-tuned VLMs predict audience-reaction distributions from video | Distribution targets in a video LLM; *evoked* emotion, no per-condition labels |
| **LLMs Capture Emotion Labels, Not Emotion Uncertainty**, arXiv:2604.27345 (Apr 2026) | Zero-shot LLMs diverge from human emotion distributions; fine-tuning closes the gap; post-hoc calibration −14% | Same problem statement in text |
| **VoxEmo**, arXiv:2603.08936; **ASOM**, arXiv:2610.22401 | Speech LLMs vs. human distributions; small model trained on vote distributions | Speech only |
| **AmbER2** (ICASSP 2026), **MoLD** (Interspeech 2026) | Rater + modality ambiguity; modality-specific label distributions | Non-LLM |
| **PI-MLLM** (2610.28264), **VAEmotionLLM / ArtEmoBenchmark** (arXiv:2511.12077) | MLLMs evaluated or trained with audio-only / visual-only / audio-visual inputs | Per-condition inputs, but single labels or VA targets, not per-condition human vote distributions |

**Not found:** fine-tuning an audio-visual omni model to match **per-condition** (A / V / AV) human vote
distributions, or training with a cross-condition term (e.g. AV should combine A and V the way humans do).

**Verdict: novelty low-to-moderate as a stand-alone method (2–3/5).** "Fine-tune on human vote
distributions" is now done for text/speech LLMs (SHALA-LLM) and video LLMs (Video2Reaction). It becomes
defensible only if the objective is tied to the integration finding (per-condition targets plus a
cross-condition consistency term), i.e. as the method half of Option 1.

## Side finding for Option 3 (mechanistic "encoded but ignored")
**Represented but Ignored: A Causal Account of Prosodic Underuse in Audio-Language Models**,
arXiv:2608.19211 (Jun 2026): prosody is decodable in late LLM states but under-used; single-layer
interventions recover it. Together with the AACL / EMNLP 2026 papers already in the D5 scorecard, the
audio-only mechanistic story is taken; only the audio-visual, per-condition-distribution angle remains.

## Recommendation
Combine Options 1 and 2 into one contribution: **"Do omni models combine voice and face like people do?"**
- Analysis (Option 1): human vs. model cue combination on the same stimuli (CREMA-D; EmotionTalk and
  MiniCPM-o when they finish), with the VLM cue-combination papers as the framing to build on.
- Method (Option 2, narrowed): integration-aware fine-tuning, with per-condition distribution targets plus
  a cross-condition term, compared with plain distribution fine-tuning (SHALA-LLM / Video2Reaction-style)
  as the key baseline.
