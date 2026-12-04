# Gap Scorecard: Can MLLMs track time-continuous *expressed* emotion trajectories?

| Field | Value |
|---|---|
| Date | 2026-12-04 |
| Scored by | Claude (first pass, needs your review) |
| Area | MER / MLLM / temporal dynamics (D4) |
| Status | scored → **refine** |

## 1. The gap in one sentence
New MLLM benchmarks test emotion dynamics through **discrete question answering** (did the
emotion change? what comes next?), but nobody has tested whether MLLMs can output
**time-continuous valence/arousal trajectories** for a person's expressed emotion. Dense
datasets with frame-level labels have existed for years.

## 2. Context
- **Problem:** emotions unfold continuously. Survey S1 calls for "dense temporal
  annotations" and emotion as a "continuous latent trajectory".
- **What exists today:**
  - QA-style dynamics benchmarks for MLLMs: EmoTrans (change detection, transition
    reasoning, next-emotion prediction).
  - Long-video benchmarks: LongEmo, AffectSeek, and DAR (viewer-centric, i.e. the emotion
    *evoked* in viewers).
  - Temporal grounding of emotion in audio (M-TAG).
  - Continuous group emotion, where an LLM baseline did *worse* than a temporal Transformer.
  - LLM-based utterance-level VAD on IEMOCAP.
- **What's missing:** frame-level, continuous trajectory prediction of **expressed**
  emotion by MLLMs, evaluated against established dense benchmarks, plus ways to make
  generative MLLMs produce smooth, time-aligned outputs.
- **Why it matters:** real applications (health, HCI, robots) need emotion *over time*,
  not one label per clip.

## 3. Search log (evidence for novelty)
| Date | Where | Query |
|---|---|---|
| 2026-12-04 | arXiv API (2025–26) | emotion + (temporal dynamics / trajectory / emotion change / shift / transition / temporal grounding) + LLM terms |
| 2026-12-04 | arXiv API | emotion + (long video / continuous / dense) + video + LLM terms |
| 2026-12-04 | arXiv API | (valence / arousal / emotion dynamics) + (continuous / frame-level / Aff-Wild2 / ABAW) + LLM terms |
| 2026-12-04 | arXiv API | (Aff-Wild2 / ABAW / SEWA / RECOLA / AFEW-VA) + LLM terms |
| 2026-12-04 | arXiv API | emotion + (change point / emotion shift / transition) + (video / multimodal / conversation) |
| 2026-12-04 | ACL Anthology (all venues, 2025–26; 33,669 papers with abstracts) | emotion terms + gap keywords + LLM/MLLM terms (+ multimodal terms), on title and abstract |
| 2026-12-04 | CVF open access: CVPR 2025, CVPR 2026, ICCV 2025 + all their workshops incl. ABAW (12,227 titles) | emotion/affect/sentiment/valence/expression in title → abstracts read for relevant hits |
| 2026-12-04 | ACM MM 2025–26 + ICASSP 2025–26 via OpenAlex (venue-filtered; ~11,400 titles) | 18 targeted queries (emotion + LLM/omni, distribution, ambiguity, disagreement, calibration, conflict, missing modality, bias, interpretability, probing, neurons, temporal, trajectory, continuous VA), abstracts read; plus full title scan |
| 2026-12-04 | Interspeech 2025–26 via ISCA archive (2,543 titles) | emotion/affect/paralinguistic + gap terms in title → abstracts read |

**Closest papers:**

| Paper | What it does | Why it doesn't already fill the gap |
|---|---|---|
| **Abdelfattah et al., *OSMO: Open-vocabulary Self-eMOtion Tracking*, CVPR 2026** | Egocentric (smart-glasses) emotion **timelines**; a large multimodal model (OSIRIS) tracks emotion over time using personal history | Close: continuous tracking with an LMM. Differs: **egocentric self-emotion**, categorical/open-vocabulary timelines, not frame-level valence/arousal of a filmed person |
| **Guo et al., *EmoS*, ACL 2026** | Benchmark with a 2-hour streaming-monologue subset capturing emotion evolution and turning points; MLLMs fine-tuned on it | Segment-level evolution and turning points, not dense continuous VA; small streaming set |
| Ryumina et al., *Adaptive Multimodal Fusion for VA Estimation in-the-Wild*, CVPR 2026 ABAW workshop | Uses Qwen3-VL-4B to extract behaviour descriptions as one input to a VA regressor (Mamba) | MLLM only as a **feature extractor**, not end-to-end trajectory prediction |
| Pinitas & Maglogiannis, *LaScA*, CVPR 2026 ABAW workshop | LLM-generated feature descriptions to model affective dynamics | Lightweight, LLM used offline; not an MLLM predicting trajectories |
| Tamir et al., *Multimodal Emotion Diarization*, Interspeech 2025 | Segments audio into time-continuous emotion states (text + audio, WavLM/EmoBERTa) | Non-LLM, categorical segments, no video |
| Xiang et al., *Revisiting Delay Compensation in Continuous Emotion Recognition*, Interspeech 2026 | Handles annotation lag in time-continuous emotion labels | Non-LLM; but a **practical issue** any MLLM trajectory study must handle |
| Hu et al., *EmoTrans*, arXiv:2604.23348 (2026) | MLLM benchmark: emotion change detection, state ID, transition reasoning, next-emotion prediction (1,000 clips, QA format) | **Discrete QA**, not continuous trajectories |
| Zhang et al., *DAR*, arXiv:2607.10238 (2026) | Dense, event-aligned affect transitions with causal chains; DAR-R1 model | **Viewer-centric** (evoked emotion), categorical segments |
| Zhang et al., *LongEmo*, arXiv:2609.40079 (2026) | Long-video emotion benchmark plus a memory-augmented agent | Episodic QA over long videos, not continuous signals |
| Zhang et al., *AffectSeek*, arXiv:2605.05640 (2026) | Localise affective moments in long videos from vague queries | Moment retrieval, not trajectories |
| Mohamed et al., *M-TAG*, arXiv:2609.32804 (2026) | Temporal affective grounding of speech spans in audio LMs | Audio only; categorical spans |
| Iwata et al., *Continuous Group Emotion*, arXiv:2609.11164 (2026) | 1-second-resolution group valence/arousal; LLM baseline worse than temporal Transformer | Group-level, non-MLLM method; supports that MLLMs struggle here |
| Hu & Choi, *Beyond Text: LLM-Based Dimensional Emotion Evaluation*, arXiv:2609.39072 (2026) | LLM VAD prediction on IEMOCAP, with audio described in text | Utterance-level, text LLM, not continuous video |
| Jung et al., *Distance-aware Soft Prompt Guidance for VA Estimation*, arXiv:2603.13415 (2026) | CLIP-style VLM prompts for continuous VA regression | Contrastive VLM, not a generative MLLM; no trajectory reasoning |

## 4. Scores

| # | Criterion | Weight | Score (1–5) | Weighted | Justification / evidence |
|---|---|---|---|---|---|
| 1 | Gap is real (novelty) | 20 | 3 | 60 | **Lowered after wider search.** OSMO (CVPR 2026) already does LMM-based emotion *tracking over time* (egocentric), and EmoS (ACL 2026) covers streaming evolution. Frame-level VA trajectories of a filmed person by an MLLM remain open, but the gap is narrower |
| 2 | Significance | 20 | 4 | 80 | S1 calls this "critical yet underexplored"; S3, S11 and S7 back it |
| 3 | Technical insight | 15 | 3 | 45 | Needs a real method idea (e.g. how a generative model outputs time-aligned continuous values) to go beyond "MLLMs do badly" |
| 4 | Evaluability | 15 | 4 | 60 | Established dense benchmarks and metrics (CCC). Access needs academic agreements (Aff-Wild2, SEWA, RECOLA) |
| 5 | Timeliness / scoop risk | 10 | 3 | 30 | Several groups converging (OSMO, EmoS, EmoTrans, DAR); ABAW teams already plug MLLMs into VA pipelines |
| 6 | Pilot speed | 10 | 3 | 30 | Long videos with dense outputs are heavier; dataset access requests add delay |
| 7 | Feasibility | 10 | 3 | 30 | Long video plus audio in MLLMs is memory-heavy; probably Vast.ai, not Kaggle |
| | **Total** | **100** | | **335** | |

**Final score = 335 / 100 = 3.35** (was 3.65 before the ACL/CVF search)

**Decision:** ☐ Pursue ☑ **Refine** ☐ Drop
→ Good novelty, but slower and heavier. The main issue is feasibility and access, not the idea.

## 5. Evaluation plan (if pursued)
- **Benchmarks:** Aff-Wild2 (VA track), SEWA, RECOLA. Check access terms first.
- **Metrics:** CCC for valence and arousal; plus change-point F1 for detecting emotion shifts.
- **Baselines:** ABAW challenge winners (specialist temporal models), CLIP-based VA
  (Jung et al. 2026), zero-shot omni MLLMs.

## 6. Pilot idea
- **Smallest experiment:** on ~50 RECOLA or Aff-Wild2 clips, ask an omni MLLM for VA
  values every second, using sliding windows. Compute CCC against the gold trajectories.
- **If it works (as a gap):** the MLLM gets reasonable averages but misses the
  *dynamics* (low CCC, lagging or flat trajectories). That motivates a method.
- **If it fails (as a gap):** MLLMs already track trajectories well. Unlikely, given
  the group-emotion result.
- **Where to run:** Vast.ai. **Rough time:** 2–4 weeks, including dataset access.

## 7. Risks and open questions
- Dataset access and licences (EULAs) may take weeks.
- Generative decoding is a poor fit for continuous regression; may need a regression
  head (cf. the discriminative read-out on Qwen2.5-Omni, arXiv:2606.05713).

## 8. Notes / revision history
- 2026-12-04: first scoring (3.65).
- 2026-12-04: rescored to 3.35 after the CVF/ACL search found OSMO (CVPR 2026), EmoS (ACL 2026) and MLLM-feature VA pipelines at ABAW 2026.
- 2026-12-04: ACM MM / ICASSP / Interspeech found no MLLM work on frame-level VA trajectories. **Score unchanged (3.35).**
