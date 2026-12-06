# Gap Scorecard: Do omni models combine voice and face like people do? (D2, reframed 2026-12-05)

| Field | Value |
|---|---|
| Date | 2026-12-04 |
| Scored by | Claude (first pass, needs your review) |
| Area | MER / MLLM / subjectivity (D2, overlaps D3) |
| Status | scored → **refine** (reframed 2026-12-05 after pilot, full run and method novelty check) |

## 1. The gap in one sentence
**Reframed (2026-12-05):** Recent work models how vision-language models combine text and image evidence
(Bayesian / ideal-observer cue combination), but compares them with an *ideal* observer, not with people,
and covers no voice + face, subjective task. Nobody has tested whether omni models combine voice and face
**the way humans do on the same stimuli** (per-condition human vote distributions), nor trained them to.
Our CREMA-D results show two separate failures: cue weighting (fixable by prompting) and the
integration benefit (not fixable by prompting).

*Original framing (2026-12-04):*
Recent work checks whether *speech* LLMs match the spread of human emotion judgements, but
nobody has tested whether *audio-visual* MLLMs match human judgement distributions **under
the same modality condition** (audio-only vs. video-only vs. both). That would show whether
models are uncertain for the same reasons humans are.

## 2. Context
- **Problem:** emotion labels are subjective. Raters disagree, and *how much* they disagree
  depends on which cues they get (a voice alone is more ambiguous than voice + face).
  Majority-vote labels throw this information away.
- **What exists today:**
  - Speech-only distribution work: VoxEmo shows zero-shot speech LLMs align with human
    label distributions. Other work uses audio-language models to add synthetic annotations.
  - MLLMs that output distributions or calibrated confidence: UEmo-D1, DSPO (images only),
    EmoCaliber (cited in the IJCAI-26 survey).
  - Non-LLM continuous-affect models that predict annotator spread.
- **What's missing:** a test of **audio-visual** MLLMs against human distributions, with
  the modality condition matched between humans and models.
- **Why it matters:**
  - It tells us if model "uncertainty" means the same thing as human uncertainty, which
    matters for safe deployment.
  - It shows *which modality* drives disagreement for models versus humans.
  - It links D2 (subjectivity) with D3 (modality reliance).

## 3. Search log (evidence for novelty)
| Date | Where | Query |
|---|---|---|
| 2026-12-04 | arXiv API (2025–26) | emotion + (subjectivity / annotator disagreement / label distribution / soft labels) + LLM terms |
| 2026-12-04 | arXiv API | emotion + (calibration / uncertainty / confidence) + LLM terms |
| 2026-12-04 | arXiv API | emotion + (perspectivist / pluralistic / vote distribution / disagreement) + (multimodal / speech / video) |
| 2026-12-04 | arXiv API | (CREMA-D / MSP-IMPROV / MSP-Podcast) + LLM terms + (distribution / ambiguity / soft label) |
| 2026-12-04 | arXiv API | emotion + (audio-only / visual-only) + human raters + LLM terms |
| 2026-12-04 | ACL Anthology (all venues, 2025–26; 33,669 papers with abstracts) | emotion terms + gap keywords + LLM/MLLM terms (+ multimodal terms), on title and abstract |
| 2026-12-04 | CVF open access: CVPR 2025, CVPR 2026, ICCV 2025 + all their workshops incl. ABAW (12,227 titles) | emotion/affect/sentiment/valence/expression in title → abstracts read for relevant hits |
| 2026-12-04 | ACM MM 2025–26 + ICASSP 2025–26 via OpenAlex (venue-filtered; ~11,400 titles) | 18 targeted queries (emotion + LLM/omni, distribution, ambiguity, disagreement, calibration, conflict, missing modality, bias, interpretability, probing, neurons, temporal, trajectory, continuous VA), abstracts read; plus full title scan |
| 2026-12-04 | Interspeech 2025–26 via ISCA archive (2,543 titles) | emotion/affect/paralinguistic + gap terms in title → abstracts read |
| 2026-12-04 | ACL Anthology | emotion + (CREMA-D / MSP-IMPROV / MSP-Podcast / annotator disagreement / label distribution / soft label / ambiguous emotion), no LLM filter |

**Closest papers:**

| Paper | What it does | Why it doesn't already fill the gap |
|---|---|---|
| Zhang et al., *VoxEmo*, arXiv:2603.08936 (2026) | SER benchmark for speech LLMs; distribution-aware soft-label protocol; finds speech LLMs align with human distributions | **Speech only**; no visual modality, no modality-conditioned comparison |
| Zhang et al., *Scaling Ambiguity*, arXiv:2601.14620 (2026) | Audio-language models generate synthetic annotations to improve label distributions (IEMOCAP, MSP-Podcast) | Speech only; uses models to *produce* labels, not to test alignment per modality |
| Yu et al., *Disentangling Reasoning in LALMs for Ambiguous Emotion Prediction*, arXiv:2603.08230 (2026) | Ambiguous emotion prediction with audio-language models | Speech only |
| Wu et al., *UEmo-D1*, arXiv:2611.24481 (2026) | MER decision model outputting calibrated distributions over options across 6 MER tasks | Distributions over *candidate options*; no human-distribution comparison per modality condition |
| Ye et al., *DSPO*, arXiv:2609.36775 (2026) | RL with a context-grounded emotion distribution prior (VAD) for subjective emotion reasoning | Images only; distribution prior is built, not compared with human raters |
| Bellver-Soler et al., *ASOM*, arXiv:2610.22401 (2026) | Small model trained on listener vote distributions; ALMs are poorly calibrated | Speech only; not an MLLM study |
| Pinitas & Maglogiannis, *Beyond the Mean*, arXiv:2604.07198 (2026; CVPR 2026 ABAW workshop) | Predicts annotator distribution (Beta) for continuous affect on SEWA/RECOLA | Not LLM-based; continuous affect only |
| Chen et al., *When Vocal Tone and Literal Meaning Diverge (CREMA-ASIS)*, Findings of EMNLP 2026 | Builds an audio–text incongruity set from CREMA-D (synthesised speech); finds audio LMs follow the words | Uses CREMA-D for **incongruity**, not human **vote distributions**; no visual modality |
| **Wu et al., *AmbER2: Dual Ambiguity-Aware Emotion Recognition*, ICASSP 2026** | Models **rater** ambiguity and **modality** ambiguity together (speech + text), trained to match label distributions on IEMOCAP/MSP-Podcast | Closest in spirit, but a **non-LLM training method**, speech + text only, no comparison of an MLLM with human distributions per modality condition. Limits how novel a D2 *method* add-on can be |
| **Shi, Li & Toda, *MoLD: Modality-Specific Label Distributions*, Interspeech 2026** | Trains MER with modality-specific label distributions on EmotionTalk (has separate audio, video, text labels) | Non-LLM method; uses per-modality labels as training signal, doesn't test MLLM alignment with humans. **Points to EmotionTalk as a second dataset for D2** |
| Hong et al., *AER-LLM*, ICASSP 2025 | Text LLMs (zero/few-shot) for ambiguous emotion recognition | Text only |
| Halim et al., *Token-Level Logits Matter*, Interspeech 2025 | Speech foundation models: emotion distributions from token logits are better than generated text | Speech only; a useful **method** for D2 (read distributions from logits) |
| Tatsumi et al., *Universality of SER in Humans and Speech LMs*, Interspeech 2026 | Compares 101 human listeners with speech LMs on cross-language emotion; different error patterns | Human–model comparison, but speech only, accuracy/confusions, not per-modality distributions |
| Lin et al., *LLM-MC-Affect*, ACL 2026 | Samples an LLM many times (Monte Carlo) to estimate emotion distributions and ambiguity | Text only; useful **method** for getting distributions from generative models |

## 4. Scores

**Rescored 2026-12-05 for the reframed gap:**

| # | Criterion | Weight | Score (1–5) | Weighted | Justification / evidence |
|---|---|---|---|---|---|
| 1 | Novelty | 20 | 4 | 80 | Human-referenced voice + face cue combination and integration-aware tuning not found (see the [method novelty check](2026-12-05-d2-method-novelty-check.md)); but the cue-combination lens for VLMs (Sep–Nov 2026) and distribution fine-tuning (SHALA-LLM, Video2Reaction) are close neighbours |
| 2 | Significance | 20 | 4 | 80 | Explains *why* models' uncertainty differs from humans'; ties D2 and D3 together |
| 3 | Technical insight | 15 | 4 | 60 | Dissociation of cue weighting vs. integration benefit, shown on 7,441 clips with human-matched noise; a method target that prompting cannot reach |
| 4 | Evaluability | 15 | 4 | 60 | CREMA-D per-condition votes; EmotionTalk per-condition labels (5 annotators); second model running |
| 5 | Timeliness / scoop risk | 10 | 2 | 20 | Three cue-combination papers on VLMs in three months; an audio-visual extension is an obvious next step for those groups |
| 6 | Pilot speed | 10 | 4 | 40 | Analysis is done and reusable; the fine-tuning method needs new training runs |
| 7 | Feasibility | 10 | 4 | 40 | LoRA on a 7B omni model is tight on Kaggle T4s (4-bit, short clips) |
| | **Total** | **100** | | **380** | |

**Final score = 3.80** (was 3.95).

**Rescored 2026-12-06 after the fine-tuning test: 4.20 → pursue.** Insight 4 → 5 (decomposition plus a causal test that
met its pre-registered criterion), evaluability 4 → 5 (4 models × 2 datasets, noise-matched statistics), feasibility 4 → 5
(runs on one 32 GB GPU in hours). Novelty 4, significance 4, timeliness 2, pilot speed 4 unchanged.
(80 + 80 + 75 + 75 + 20 + 40 + 50 = 420.) Higher insight, lower timeliness and feasibility. Moves to **pursue** if
MiniCPM-o and EmotionTalk show the same two failures and a first fine-tuning run improves the integration benefit.

*Original scores (2026-12-04):*

| # | Criterion | Weight | Score (1–5) | Weighted | Justification / evidence |
|---|---|---|---|---|---|
| 1 | Gap is real (novelty) | 20 | 4 | 80 | No audio-visual, modality-matched study found. But speech-only versions exist (VoxEmo), so the step is specific, not huge |
| 2 | Significance | 20 | 4 | 80 | Named open direction in the IJCAI-26 survey ("subjectivity-embraced framework") and S7 (evaluation); trust/calibration matters |
| 3 | Technical insight | 15 | 3 | 45 | As a pure evaluation study it's an analysis paper. Becomes a 4 if it adds a method (e.g. modality-conditioned distribution training) |
| 4 | Evaluability | 15 | 4 | 60 | CREMA-D has ratings in audio-only, visual-only and audio-visual conditions; IEMOCAP and MSP-IMPROV have multiple evaluators. Metrics: JS divergence, entropy correlation, ECE |
| 5 | Timeliness / scoop risk | 10 | 3 | 30 | Very active area (VoxEmo, UEmo-D1, DSPO in 2026). The audio-visual extension is an obvious next step for those groups |
| 6 | Pilot speed | 10 | 5 | 50 | Zero-shot inference with an open omni model (e.g. Qwen2.5-Omni-7B) on CREMA-D; no training needed |
| 7 | Feasibility | 10 | 5 | 50 | Public data and open models; modest compute |
| | **Total** | **100** | | **395** | |

**Final score = 395 / 100 = 3.95**

**Decision:** ☐ Pursue (≥ 4.0) ☑ **Refine (3.0–3.9)** ☐ Drop (< 3.0)
→ Just below the "pursue" line. Adding a method contribution (insight 3 → 4) lifts it to 4.10.

## 5. Evaluation plan (if pursued)
- **Benchmarks:** CREMA-D (main: per-rater votes under A / V / AV; the 12 fixed sentences
  keep the words similar, which isolates nonverbal cues); **EmotionTalk** (Chinese, interactive,
  separate audio / video / text labels; check whether per-annotator labels are released);
  IEMOCAP and MSP-IMPROV (multi-evaluator labels).
- **Metrics:** Jensen–Shannon divergence to human vote distributions; correlation between
  model entropy and human entropy; expected calibration error (ECE); all **per modality condition**.
- **Baselines:** zero-shot omni MLLMs (verbalised probabilities vs. token-probability
  read-out); a supervised soft-label classifier; VoxEmo's prompt-ensemble protocol.

## 6. Pilot idea
- **Smallest experiment:** run one open omni MLLM on ~500 CREMA-D clips in A, V and AV
  modes. Read emotion distributions from token probabilities. Compare with human votes
  per mode.
- **Expected if the idea works:** a clear, systematic mismatch, e.g. the model is
  over-confident on audio-only clips where humans are most divided, or its uncertainty
  doesn't drop when video is added the way human uncertainty does.
- **Expected if it fails:** model and human distributions match well in every condition.
  That makes it a weaker "negative" paper, and we'd move on.
- **Where to run:** Kaggle (T4/P100, 7B model in 4-bit) or Vast.ai.
- **Rough time:** 1–2 weeks.

## 7. Risks and open questions
- ~~Verify CREMA-D details and licence~~ **Checked 2026-12-04:** ODbL licence; per-rater labels public for all 3 modes; ~10 raters per clip per mode. Human labels are noisy (split-half entropy correlation 0.29–0.45), so use noise ceilings. See the [pilot plan](../pilots/2026-12-04-d2-crema-d-pilot-plan.md).
- Acted data (CREMA-D, IEMOCAP) may not reflect spontaneous emotion.
- How to get reliable distributions from generative MLLMs (token probabilities vs. sampling vs. verbalised).
- Scoop risk from groups working on VoxEmo-style benchmarks.

## 8. Notes / revision history
- 2026-12-04: first scoring. This gap absorbs part of D3 (modality reliance).
- 2026-12-04: wider search (ACL Anthology + CVF). No paper comparing audio-visual MLLMs with human vote distributions per modality condition was found. **Score unchanged (3.95).**
- 2026-12-04: ACM MM, ICASSP and Interspeech search. Core gap (MLLM vs. human distributions, per modality condition, audio-visual) **still not found**. But AmbER2 (ICASSP 2026) and MoLD (Interspeech 2026) already model rater + modality ambiguity in non-LLM models, so a method add-on must go beyond them (e.g. MLLM-specific). **Score unchanged (3.95).** New dataset option: EmotionTalk.
- 2026-12-04: pilot plan drafted ([link](../pilots/2026-12-04-d2-crema-d-pilot-plan.md)).
- 2026-12-04: smoke pilot (50 clips): the model is over-confident and Neutral-biased, least uncertain with voice only (opposite of humans), and leans on the face less than humans (48% vs. 72%). Early support for the gap; see [analysis](../pilots/d2-crema-d/results/analysis_smoke50.md).
- 2026-12-04: control run: the mismatch is not just a Neutral/prompt artefact. Even with a cue prompt, calibration, or no Neutral option, the model stays well above the human noise ceiling and under-hears Anger/Disgust in the voice. See [control analysis](../pilots/d2-crema-d/results/analysis_control50.md).
- 2026-12-05: full CREMA-D run (7,441 clips, Qwen2.5-Omni-7B). Even with a cue prompt and calibration, the model predicts human votes worse than base rates, and its clip-level uncertainty barely tracks humans' (entropy correlation ≤0.36 vs. human reliability 0.45–0.61). Near-zero probability for acted Anger, Fear and Sad; uncertainty rises with intensity while humans' falls. See [full analysis](../pilots/d2-crema-d/results/analysis_full.md).
- 2026-12-05: novelty check for the method options ([details](2026-12-05-d2-method-novelty-check.md)). The cue-combination lens for MLLMs was published for vision + text in Sep–Nov 2026 (arXiv:2610.19407, 2611.23127, 2609.07474); fine-tuning LLMs on human label distributions exists for text/speech (SHALA-LLM) and video (Video2Reaction). Still open: comparing model vs. *human* voice + face integration on the same stimuli, and integration-aware fine-tuning with per-condition targets. Score unchanged until the method is chosen.
- 2026-12-05: reframed as "do omni models combine voice and face like people do?" and rescored 3.80. Cue-combination analysis on Qwen + CREMA-D: humans weight the face 1.5× the voice and gain certainty from two cues on 36% of clips; the model weights cues equally (fixed by the cue prompt) and gains on only 10–15% (not fixed). See [integration analysis](../pilots/d2-crema-d/results/integration_qwen_crema.md).
- 2026-12-05: fine-tuning plan drafted ([link](../pilots/2026-12-05-d2-finetune-plan.md)).
- 2026-12-05: MiniCPM-o 4.5 on EmotionTalk (test split). Core mismatch replicates (3/4 rules; far above the noise ceiling; wrong uncertainty pattern; worse than base rates with single cues; Anger/Disgust/Fear blind spots). The integration-benefit failure does **not** replicate, but EmotionTalk is a weak test (humans near-unanimous, gain on only 8% of clips). Cue-weighting direction reverses vs. Qwen/CREMA-D. Fine-tuning plan on hold until MiniCPM-o/CREMA-D and Qwen/EmotionTalk separate model from dataset. See [full](../pilots/d2-crema-d/results/analysis_minicpm_et.md) and [integration](../pilots/d2-crema-d/results/integration_minicpm_et.md) analyses.
- 2026-12-05: added the integration discrepancy measure. **Correction:** Qwen's missing AV gain on CREMA-D is not a combination failure — the human rule applied to the model's own single-cue answers gives even less gain (5% vs 9% actual; humans 36%); the deficit is in the single-cue judgements. MiniCPM-o on EmotionTalk does deviate in combination (wrong weights + some non-integration). Integration-aware fine-tuning is on hold; the evidence currently points to single-cue perception/calibration as the main failure.
- 2026-12-05: MiniCPM-o 4.5 on CREMA-D (7,441 clips). Replicates Qwen: core mismatch (3/4 rules, worse than base rates, strong Neutral bias and blind spots), and the missing AV gain again comes from single-cue judgements, not combination (human rule on model inputs 3% vs actual 6%; excess discrepancy 0.017 bits). Cross-run summary: [summary_models_datasets.md](../pilots/d2-crema-d/results/summary_models_datasets.md).
- 2026-12-06: Qwen2.5-Omni on EmotionTalk completes the 2×2. Single-cue failures everywhere; combination near the human rule on CREMA-D for both models; on EmotionTalk combination weights diverge in opposite directions (Qwen voice-heavy, MiniCPM-o face-heavy), and human AV votes there are not well described by pooling A and V. See [summary](../pilots/d2-crema-d/results/summary_models_datasets.md).
- 2026-12-06: perception-only fine-tuning (Qwen2.5-Omni, CREMA-D, 19 test actors) met the pre-registered criterion: AV +1.65 bits over zero-shot, +0.37 over calibration, +0.29 over the training-free method, without AV training; ~89% of the gain of training on all versions; transfers to EmotionTalk beyond calibration. Rescored 4.20 → pursue (ICME 2027). See [round-1 analysis](../pilots/d2-crema-d/results/finetune/analysis_finetune_round1.md).
