# ICME 2027 paper: outline and figure plan (draft v2, 2026-12-14: "perception first" framing)

**Deadline:** 30 Dec 2026 (AoE) · **Length:** 6 pages including references · **Review:** double-blind
**Type:** diagnostic paper with a causal test (not a method paper). Fixing perception is the follow-up paper.
**Status:** numbers marked ⏳ wait for the round-3 runs (vastai/README.md §6).

## Working titles
1. *It's the Cues, Not the Combination: Diagnosing Omni-Modal Models against Human Per-Condition Emotion Judgements*
2. *Perception, Not Integration: Where Omni-Modal Models Diverge from Human Emotion Judgements*

## Research question
When omni-modal models judge emotion from voice and face, where do they part from people: in reading each cue, or in
combining them? Reference: human votes collected separately for voice-only, face-only and voice+face versions of the
same clips.

## One-sentence claim
Omni-modal models' emotion judgements diverge from human vote distributions mainly because they **misread the single
cues**: given their own voice-only and face-only readings, they combine the two close to the human rule, and training
on single-cue clips alone improves their never-trained voice+face judgements.

## Contributions
1. **A human-referenced diagnostic** for audio-visual emotion: per-condition human vote distributions as the reference,
   noise ceilings, a noise-matched cue-combination fit, and a decomposition of the model-human gap into *perception*
   (single-cue answers), *wrong cue weights* and *non-integration*. (Prior cue-combination work on VLMs compares models
   with an ideal observer, not with people, and covers image + text only.)
2. **Findings across models and datasets** (Qwen2.5-Omni, MiniCPM-o 4.5 ✅; Qwen3-Omni, MiniCPM-o 2.6, Baichuan-Omni-1.5 ⏳;
   CREMA-D, EmotionTalk ✅, RAVDESS ⏳):
   - perception fails everywhere: worse than base rates with single cues, emotion blind spots, the reversed uncertainty
     pattern (people become more certain when the face is added, models do not);
   - combination given the model's own cues is near-human (excess 0.008-0.02 bits vs a human floor of ~0.13), robust to
     the combination rule, and the missing voice+face gain is inherited from the single cues under every rule;
   - the gap is not explained by weak cues: it persists on clips where people agree and at strong acting intensity.
   - ⏳ direct tests of combination: conflicting cues and degraded cues (does combination stay near-human?).
3. **A causal test:** perception-only fine-tuning (voice-only and face-only clips; language-model layers only, encoders
   frozen) improves the never-trained voice+face judgement (+0.36 bits/vote over calibrated zero-shot, 3 seeds,
   pre-registered; transfers to EmotionTalk); ⏳ shuffled-label control. Breakdown of the perception gap: a large part
   is label bias (fixed by calibration), the rest is how the language model reads its encoders (fixed by fine-tuning
   with frozen encoders); ⏳ probing.

## Abstract sketch (~150 words; finalise last)
Omni-modal models are increasingly used to read emotion from voice and face, but where do their judgements part from
people's? We compare five omni models with human vote distributions collected separately for voice-only, face-only
and audio-visual presentations of the same clips, on acted (CREMA-D, RAVDESS) and conversational (EmotionTalk) speech.
Models diverge from people in every condition and show the opposite uncertainty pattern: people become more certain
when the face is added, models do not. A noise-matched cue-combination analysis locates the gap in single-cue
perception: given their own voice-only and face-only judgements, models combine the two close to the human rule, and
the missing audio-visual gain is inherited from the single cues. Fine-tuning on single-cue clips only, with frozen
encoders, improves audio-visual judgements by 0.36 bits per vote over calibration, without audio-visual training. ⏳

## Set aside (not part of the main claim)
- MiniCPM-o 4.5 on EmotionTalk: its voice+face answer mostly copies its face answer (combination excess 0.13). Mention
  as a model-specific exception in results; in conversation, the human combination rule also describes people poorly.
- Training-free composition (calibrated single cues + human rule): works on CREMA-D only; at most a sentence.

## Follow-up paper (after ICME)
Fixing perception with cheap single-modality emotion data (speech-emotion and facial-expression corpora) and testing
whether voice+face judgements improve without audio-visual labels.

## Page budget (6 pages incl. ~0.7 page references)
| § | Section | Pages | Content |
|---|---|---|---|
| 1 | Introduction | 0.7 | Problem (subjective, multimodal emotion; models used as annotators/assistants); question (perception vs combination); human per-condition votes as the reference; contributions; Fig. 1 |
| 2 | Related work | 0.5 | (a) MLLM emotion benchmarks and modality bias; (b) human label variation and distribution alignment; (c) cue combination in multimodal models; (d) per-condition labels |
| 3 | Data, models, read-out | 0.7 | CREMA-D (7,442 clips, ~10 independent raters per condition); EmotionTalk test split (1,929 clips, 5 annotators per condition, 7 emotions); 4 models; letter-probability read-out with shuffled options; standard vs cue prompt; content-free calibration |
| 4 | Diagnostic framework | 0.8 | Log-likelihood of human votes (proper scoring); noise ceilings (split-half, leave-one-rater-out); matched sampling; cue-combination fit (log-linear pooling); integration discrepancy and its decomposition; "human rule on model inputs" test; training-free composition |
| 5 | Results | 1.9 | 5.1 mismatch (Tab. 1); 5.2 perception vs combination (Fig. 2, Fig. 3); 5.3 causal test: perception-only fine-tuning (Tab. 2) + EmotionTalk transfer; 5.4 robustness (prompt, calibration, read-outs ⏳) |
| 6 | Discussion, limitations | 0.35 | Acted vs conversational data; 4 speakers in the EmotionTalk test split; letter read-out; conversational AV not a pooling of A and V even for humans |
| 7 | Conclusion | 0.15 | |

## Figures and tables
- **Fig. 1 (concept, ~⅓ column):** voice → perception, face → perception, combination → AV judgement; human per-condition
  votes as the reference at each stage; where the gap sits (perception) highlighted.
- **Tab. 1 (main mismatch, 4 models × 2 datasets):** JSD gap above the noise ceiling (A/V/AV), log-likelihood vs base
  rates, entropy pattern (A→AV drop: humans vs model), AV-gain share.
- **Fig. 2 (decomposition):** stacked bars per model × dataset: excess integration discrepancy split into wrong weights
  and non-integration, next to the perception gap (single-cue log-likelihood gap to humans). Key visual of the paper.
- **Fig. 3 (gain and weights):** left: AV-gain share — humans, model actual, human rule on model inputs (shows the gain is
  inherited from single cues); right: face/voice weight ratio humans vs models per dataset (direction flips on EmotionTalk).
- **Tab. 2 (causal test, CREMA-D test actors):** zero-shot, + calibration, training-free, perception-only fine-tuning,
  all-versions fine-tuning, majority labels; A / V / AV log-likelihood; human leave-one-out ceiling; EmotionTalk transfer
  column ⏳.

## Results already available (sources in `pilots/d2-crema-d/results/`)
- Mismatch, 2 models × 2 datasets: `analysis_full.md`, `analysis_minicpm_crema.md`, `analysis_minicpm_et.md`,
  `analysis_qwen_et.md`; summary `summary_models_datasets.md`.
- Combination analysis: `integration_*.md` (cue weights, discrepancy decomposition, "rule on model inputs").
- Training-free composition: `training_free_*.md` (CREMA-D: +0.08 / +0.02 bits over calibrated AV; EmotionTalk: fails).
- Controls (cue prompt, no-Neutral options, text-only, content-free inputs): `analysis_control50.md`.

## Done since v1
- Fine-tuning, 3 seeds + majority labels: `finetune/analysis_finetune_round2.md`.
- Read-out robustness (word, verbal): `analysis_readouts.md`. Mismatch and reversed uncertainty pattern robust;
  "near-human combination" is read-out-dependent in magnitude (word read-out: excess 0.04–0.08 bits) — phrase carefully.

- "CREMA-D cues are too weak" objection: `analysis_cue_strength.md`. On clips where people nearly agree, and at high
  acting intensity, the models' gap to people stays (1.3–2.1 bits) or widens; one sentence + footnote in §5.1 or §6.

## Still to come
- Round 3 (vastai/README.md §6): Qwen3-Omni, MiniCPM-o 2.6, Baichuan-Omni-1.5 on 3 datasets; RAVDESS for all; shuffled-label
  control; EmotionTalk fine-tuning; probing; Qwen3-Omni fine-tuning; Qwen2.5-Omni-3B. Limitation to state: all five models
  use Qwen-family language models (four on Qwen2.5-7B); they differ mainly in audio/vision encoders.


## Related work to cite (from the novelty checks; verify each before submission)
- Cue combination in multimodal models: arXiv:2610.19407 (biased Bayesian observers), arXiv:2611.23127 (ideal observer,
  retrieval-augmented VLMs), arXiv:2609.07474 (cue conflict vs ideal observer).
- Modality bias in emotion MLLMs / audio LMs: EmoMM (arXiv:2605.01024), CA-MER (arXiv:2508.01181), LISTEN (EACL 2026),
  CREMA-ASIS (Findings of EMNLP 2026), AV-EMO-Reasoning (arXiv:2510.07355), Layer Roles Matter (ACM MM 2026).
- Human label variation / distributions: VoxEmo (arXiv:2603.08936), SHALA-LLM (arXiv:2606.05376), "LLMs capture labels,
  not uncertainty" (arXiv:2604.27345), AmbER2 (ICASSP 2026), MoLD (Interspeech 2026), Video2Reaction (arXiv:2607.06875).
- Per-condition labels: PI-MLLM (arXiv:2610.28264), VAEmotionLLM/ArtEmoBenchmark (arXiv:2511.12077), UniC (CAS 2026).
- Mechanisms: Represented but Ignored (arXiv:2608.19211), Liang et al. (AACL 2026), Jo et al. (Findings of EMNLP 2026).
- Datasets and models: CREMA-D (Cao et al. 2014), EmotionTalk (arXiv:2505.23018), Qwen2.5-Omni, MiniCPM-o 4.5,
  Qwen3-Omni, MiniCPM-o 2.6, Baichuan-Omni-1.5 technical reports; RAVDESS (Livingstone & Russo 2018).

## Double-blind and submission checklist
- No author names, no link to `ptrnghieu/research-ideas`; code/data links via an anonymous mirror (e.g. anonymous GitHub).
- Consider making the repository private during review.
- IEEE conference template, 6 pages incl. references; abstract 100–150 words; one primary subject area in CMT
  (candidate: multimodal affective computing / human-machine interaction).
- Check ICME 2027 policy on AI-assisted writing and disclose as required.
- Licences: CREMA-D (ODbL), EmotionTalk (CC BY-NC-SA 4.0, non-commercial; cite and respect).
