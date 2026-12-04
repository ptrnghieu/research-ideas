# Gap Scorecard: Why do studies disagree on which modality emotion MLLMs over-rely on?

| Field | Value |
|---|---|
| Date | 2026-12-04 |
| Scored by | Claude (first pass, needs your review) |
| Area | MER / MLLM / missing and conflicting modalities (D3) |
| Status | scored → **refine** (or merge into D2/D5) |

## 1. The gap in one sentence
Recent benchmarks report **contradictory** modality biases in emotion MLLMs: over-reliance
on audio, collapse of video, dominance of text, or video as the most important modality.
Nobody has explained *what decides* which modality a model relies on.

## 2. Context
- **Problem:** to fix modality bias, we first need to know where it comes from. The
  contradictory findings suggest it depends on the model family, the dataset, or how the
  conflict is constructed, not on one universal "bias".
- **What exists today:** many 2025–26 benchmarks and fixes for conflict and missing
  modalities (see table): EmoMM, CA-MER, MIME, controlled omni audits, incongruence scores,
  HumDial-EIBench, EmoRouter.
- **What's missing:** a controlled study that separates **model bias** from **dataset
  informativeness**, using the same conflict protocol across many models and datasets.
- **Why it matters:** methods tuned to one benchmark's bias may hurt elsewhere.

**The contradictions found:**
- Han et al. (CA-MER): emotion MLLMs **over-rely on audio** during conflicts.
- Sun et al. (EmoMM): MLLMs **marginalise video** ("Video Contribution Collapse").
- Wang et al. (HumDial-EIBench): audio LMs show **severe text dominance** in conflicts.
- Han et al. (MER-OV benchmark, arXiv:2512.20938): **video is the most critical** modality.
- Chen et al. (CREMA-ASIS, Findings of EMNLP 2026): audio LMs are **dominated by the words**.
- Zhao et al. (EmoOmni, Findings of ACL 2026): omni models suffer **"modality collapse"** onto one dominant modality.

## 3. Search log (evidence for novelty)
| Date | Where | Query |
|---|---|---|
| 2026-12-04 | arXiv API (2025–26) | emotion + (missing / incomplete modality) + LLM terms |
| 2026-12-04 | arXiv API | emotion + (modality conflict / modality bias / text dominance / modality reliance / language prior) + LLM terms |
| 2026-12-04 | arXiv API | emotion + (incongruent / mismatch / sarcasm) + multimodal + LLM terms |
| 2026-12-04 | ACL Anthology (all venues, 2025–26; 33,669 papers with abstracts) | emotion terms + gap keywords + LLM/MLLM terms (+ multimodal terms), on title and abstract |
| 2026-12-04 | CVF open access: CVPR 2025, CVPR 2026, ICCV 2025 + all their workshops incl. ABAW (12,227 titles) | emotion/affect/sentiment/valence/expression in title → abstracts read for relevant hits |
| 2026-12-04 | ACM MM 2025–26 + ICASSP 2025–26 via OpenAlex (venue-filtered; ~11,400 titles) | 18 targeted queries (emotion + LLM/omni, distribution, ambiguity, disagreement, calibration, conflict, missing modality, bias, interpretability, probing, neurons, temporal, trajectory, continuous VA), abstracts read; plus full title scan |
| 2026-12-04 | Interspeech 2025–26 via ISCA archive (2,543 titles) | emotion/affect/paralinguistic + gap terms in title → abstracts read |

**Closest papers:**

| Paper | What it does | Why it doesn't already fill the gap |
|---|---|---|
| Sun et al., *EmoMM*, arXiv:2605.01024 (2026) | Benchmark with aligned, conflict and missing subsets; finds video collapse; head-level attention steering (CHASE) | One benchmark and protocol; doesn't explain why other studies find other biases |
| Han et al., *CA-MER / MoSEAR*, arXiv:2508.01181 (2025) | Conflict benchmark; finds audio over-reliance; balancing experts + attention reallocation | Opposite finding to EmoMM; no cross-study reconciliation |
| Kim et al., *When Audio and Video Mislead*, arXiv:2611.11987 (2026) | Controlled audit of 3 omni models on MELD/IEMOCAP: add, remove or replace A/V | Very close in method; focuses on whether A/V help or harm, not on what determines reliance |
| Jing & Laban, *Incongruence-Aware Evaluation*, arXiv:2610.40883 (2026) | Continuous text–audio incongruence score; incongruence raises error odds in audio LLMs | Audio + text only; no video |
| Jia et al., *MIME*, arXiv:2611.30288 (2026) | Fine-grained incomplete-modality benchmark; models over-depend on faces | Missingness only; adds another bias claim (face dependence) |
| Peng et al., *Beyond the Transcript*, arXiv:2611.11573 (2026) | Measures how much the recording adds beyond its transcript, for 19 audio LMs | General audio tasks, not emotion-specific conflict |
| Zhao et al., *Beyond Modality Collapse (EmoOmni)*, Findings of ACL 2026 | Guided reasoning tokens + entropy-based RL to stop omni models collapsing onto one modality | A training fix; doesn't explain why different studies find different dominant modalities |
| Chen et al., *CREMA-ASIS*, Findings of EMNLP 2026 | Audio–text incongruity dataset; layer-wise modality dominance in audio LMs | Audio + text only |
| Huang et al., *Layer Roles Matter*, ACM MM 2026 | Two failure modes of modality imbalance in emotion MLLMs (unimodal over-reliance vs. weak cross-modal use); layers play separate roles; adaptive layer fix | Close: diagnoses imbalance inside MLLMs. Doesn't reconcile cross-benchmark contradictions |
| Corrêa et al., *Emotion Recognition in SLMs on Emotionally Incongruent Speech*, ICASSP 2026 | 4 spoken LMs rely mainly on the words, not the voice | Audio + text only; one more "text dominance" result |
| Zhao et al., *Beyond Semantic Dominance (CogAudio-LLM)*, Interspeech 2026 | Lexically identical, multi-emotion data (LIME-440K) to break text dominance | Training fix, audio only |
| Ryu et al., *Modality Importance is Not Static*, Interspeech 2026 | Modality importance changes over time in a conversation (IEMOCAP) | Non-LLM; supports "reliance depends on context" |
| Wang et al. *CACR* and Qiu et al. *HyperEF*, CVPR 2026 | Conflict-aware reconstruction / missing-modality recovery for sentiment and conversation emotion | Non-LLM fusion models |
| Zheng et al., *MLLMs are Deeply Affected by Modality Bias*, arXiv:2505.18657 (2025) | Position paper on causes of modality bias (data, backbone imbalance) | General MLLMs, not emotion; no controlled emotion study |

## 4. Scores

| # | Criterion | Weight | Score (1–5) | Weighted | Justification / evidence |
|---|---|---|---|---|---|
| 1 | Gap is real (novelty) | 20 | 2 | 40 | Area is crowded (7+ close 2025–26 papers). Only the "reconcile contradictions" angle is open, and Kim et al. 2026 is close in method |
| 2 | Significance | 20 | 4 | 80 | Strongly backed by surveys (S3, S11, S12) and the contradiction itself is a real problem |
| 3 | Technical insight | 15 | 3 | 45 | An explanatory analysis; insight depends on finding a clean causal factor |
| 4 | Evaluability | 15 | 5 | 75 | Benchmarks exist: CA-MER, EmoMM, MIME, MELD, IEMOCAP, MOSEI |
| 5 | Timeliness / scoop risk | 10 | 2 | 20 | Several groups published in this exact space in Oct–Nov 2026 |
| 6 | Pilot speed | 10 | 5 | 50 | Inference-only on existing benchmarks |
| 7 | Feasibility | 10 | 5 | 50 | Public data and open models |
| | **Total** | **100** | | **360** | |

**Final score = 360 / 100 = 3.60**

**Decision:** ☐ Pursue ☑ **Refine** ☐ Drop
→ Not strong enough on its own because the area is crowded. Better used **inside D2**
(modality-conditioned human comparison) or **D5** (mechanistic explanation of the bias).

## 5. Evaluation plan (if pursued)
- **Benchmarks:** CA-MER, EmoMM, MIME; MELD and IEMOCAP with constructed conflicts.
- **Metrics:** per-modality reliance (accuracy shift when a modality is removed or
  replaced), and conflict-following rate.
- **Baselines:** results reported in EmoMM, CA-MER and Kim et al. 2026.

## 6. Pilot idea
- **Smallest experiment:** run 3 omni models on the CA-MER and EmoMM conflict subsets with
  one shared protocol. Check whether the "dominant modality" flips with dataset or with model.
- **If it works:** the bias flips predictably (e.g. with dataset audio quality or video
  token count). That's a clear explanatory result.
- **If it fails:** biases are stable per model, so the contradiction is just model choice.
  Small contribution.
- **Where to run:** Kaggle or Vast.ai. **Rough time:** 1–2 weeks.

## 7. Risks and open questions
- High scoop risk; must move fast or merge with D2/D5.
- Benchmark access and licences (CA-MER, EmoMM release status) need checking.

## 8. Notes / revision history
- 2026-12-04: first scoring.
- 2026-12-04: wider search (ACL + CVF) added 4 more close papers and **two more contradictory findings** (text dominance, modality collapse). Strengthens the "reconcile" motivation but confirms crowding. **Score unchanged (3.60).**
- 2026-12-04: ACM MM / ICASSP / Interspeech added 4 more close papers (incl. *Layer Roles Matter*, ACM MM 2026). Even more crowded. **Score unchanged (3.60).**
