# Gap Scorecard: "Encoded but ignored": where omni models lose nonverbal emotion evidence

| Field | Value |
|---|---|
| Date | 2026-12-04 |
| Scored by | Claude (first pass, needs your review) |
| Area | MLLM / omni models / mechanistic interpretability (D5, overlaps D3) |
| Status | scored → **refine** |

## 1. The gap in one sentence
Omni models encode emotion from voice and face (probes can read it out), yet often ignore
it when the words point elsewhere. Nobody has traced, mechanistically, **where between
encoding and answer the nonverbal emotion evidence gets overridden**, or shown a causal fix
based on that location.

## 2. Context
- **Problem:** emotion MLLMs fail under text–nonverbal conflict (sarcasm, masked feelings),
  and we don't know whether the cue is never perceived or perceived and then discarded.
- **What exists today:**
  - Text-LLM emotion mechanisms: SAEs, dissociation of affect reception, attention heads.
  - **Omni-model emotion mechanisms (very recent):** shared emotion neurons across speech
    and faces; emotion vectors across modalities in VLMs; probing vs. steering layers.
  - Head-level attention steering under conflict (EmoMM's CHASE).
  - Evidence that probes find acoustic information that the output doesn't use.
- **What's missing:** a layer-by-layer causal account of **conflict resolution** for
  emotion. Where does the text-driven answer win? Which components carry the suppressed
  nonverbal signal?
- **Why it matters:** it explains the modality-bias contradictions (D3) and points to
  targeted fixes instead of trial-and-error steering.

## 3. Search log (evidence for novelty)
| Date | Where | Query |
|---|---|---|
| 2026-12-04 | arXiv API (2025–26) | emotion + (interpretability / mechanistic / probing / activation patching / steering / SAE / heads) + LLM terms |
| 2026-12-04 | arXiv API | emotion + (probing / interpretability / mechanistic / logit lens / heads / SAE) + (omni / audio-visual / audio language model / VLM / MLLM) |
| 2026-12-04 | ACL Anthology (all venues, 2025–26; 33,669 papers with abstracts) | emotion terms + gap keywords + LLM/MLLM terms (+ multimodal terms), on title and abstract |
| 2026-12-04 | CVF open access: CVPR 2025, CVPR 2026, ICCV 2025 + all their workshops incl. ABAW (12,227 titles) | emotion/affect/sentiment/valence/expression in title → abstracts read for relevant hits |
| 2026-12-04 | ACM MM 2025–26 + ICASSP 2025–26 via OpenAlex (venue-filtered; ~11,400 titles) | 18 targeted queries (emotion + LLM/omni, distribution, ambiguity, disagreement, calibration, conflict, missing modality, bias, interpretability, probing, neurons, temporal, trajectory, continuous VA), abstracts read; plus full title scan |
| 2026-12-04 | Interspeech 2025–26 via ISCA archive (2,543 titles) | emotion/affect/paralinguistic + gap terms in title → abstracts read |

**Closest papers:**

| Paper | What it does | Why it doesn't already fill the gap |
|---|---|---|
| Zhao et al., *Emotion Across Speech and Faces*, arXiv:2608.17102 (2026) | Finds emotion-sensitive neurons for speech and faces in 3 omni models; partly shared; causal ablation and steering | Studies each modality **separately**, not what happens when they **conflict** with text |
| Wang et al., *Read-Best Is Not Steer-Best*, arXiv:2609.22135 (2026) | Probing vs. steering layer mismatch in 3 omni models, using emotion as a testbed | About layer choice for steering, not conflict resolution |
| Xing et al., *Do Emotion Concepts Generalize Across ... Modalities ... in VLMs?*, arXiv:2609.34742 (2026) | Emotion vectors from text and images; partial cross-modal correspondence | Vision–text only; no audio; no conflict |
| Sun et al., *EmoMM / CHASE*, arXiv:2605.01024 (2026) | Detects conflicts and steers attention heads at inference time | Fix is head-level steering; no full mechanistic trace of *where* evidence is lost. **Closest competitor** |
| Cho & Park, *Cross-Modal Inconsistency through Representation Subspaces in Omni Models*, arXiv:2611.22619 (2026) | Representation subspaces that predict or cause cross-modal answer disagreement | General (not emotion); for semantically *equivalent* inputs, not conflicting ones |
| Peng et al., *Beyond the Transcript*, arXiv:2611.11573 (2026) | Audio LMs under-use the recording; linear probes suggest the information is present | Behavioural and probing only; not emotion conflict; no causal localisation |
| **Liang et al., *Encoded but Not Express: Probing Subtle Speech-Conditioned Emotion in LALMs*, AACL-IJCNLP 2026** | Audio LMs encode fine-grained vocal emotion in hidden states but use it weakly | **Essentially the "encoded but ignored" finding, for audio.** Not about conflict or video |
| **Jo et al., *Where Does the Sound Go? Tracing Acoustic Information Loss in Audio-Conditioned LLMs*, Findings of EMNLP 2026** | Traces acoustic info (incl. emotion) through encoder → projector → LM layers; probes recover it at the last layer while answers trail by up to 83 points | Localises the loss for **audio** (incl. emotion); not audio-visual conflict |
| Zhao, Schuller & Sisman, *Discovering and Causally Validating Emotion-Sensitive Neurons in LALMs*, ACL 2026 | Causal emotion neurons in Qwen2.5-Omni, Kimi-Audio, Audio Flamingo 3 | Audio only; no conflict |
| Chen et al., *CREMA-ASIS*, Findings of EMNLP 2026 | Layer-wise analysis of modality dominance under audio–text incongruity | Audio + text only; probing, not causal patching |
| Huang et al., *Layer Roles Matter*, ACM MM 2026 | Finds separable layer roles in emotion MLLMs (stabilising unimodal vs. integrating cross-modal) and uses them to fix imbalance | Another layer-level analysis of multimodal emotion processing; further narrows the open space |
| Shu et al., *Why Are Some Emotions Harder for LLMs?*, arXiv:2604.25866 (2026) | SAE causal features for emotion inference | Text-only |

## 4. Scores

| # | Criterion | Weight | Score (1–5) | Weighted | Justification / evidence |
|---|---|---|---|---|---|
| 1 | Gap is real (novelty) | 20 | 2 | 40 | **Lowered after wider search.** "Encoded but weakly used" is already shown for audio (Liang et al., AACL 2026; Jo et al., EMNLP Findings 2026), and layer-wise dominance under audio–text conflict exists (CREMA-ASIS). Only the **audio-visual (video + voice vs. words)** conflict mechanism is still open |
| 2 | Significance | 20 | 4 | 80 | Named in the IJCAI-26 survey ("mechanism-level exploration") and S13; explains D3 |
| 3 | Technical insight | 15 | 4 | 60 | Still mechanistic and causal, but the headline finding is now expected from the audio papers, so less surprising |
| 4 | Evaluability | 15 | 4 | 60 | Conflict benchmarks exist (CA-MER, EmoMM); success = causal recovery of the nonverbal-correct answer |
| 5 | Timeliness / scoop risk | 10 | 2 | 20 | Several groups are working on omni-model emotion internals right now |
| 6 | Pilot speed | 10 | 4 | 40 | Probing and logit-lens on one omni model under conflict is quick; patching takes longer |
| 7 | Feasibility | 10 | 4 | 40 | 7B omni models with activation hooks; Kaggle T4 memory is tight for audio+video, so Vast.ai is likely better |
| | **Total** | **100** | | **340** | |

**Final score = 340 / 100 = 3.40** (was 3.75 before the ACL/CVF search)

**Decision:** ☐ Pursue ☑ **Refine** ☐ Drop
→ The audio version is taken. Best used as a **small explanatory part** of D2 (e.g. explaining a mismatch with human judgements), not as a stand-alone paper.

## 5. Evaluation plan (if pursued)
- **Benchmarks:** CA-MER and EmoMM conflict subsets; constructed text–nonverbal conflicts on MELD and IEMOCAP.
- **Metrics:** layer-wise probe accuracy for nonverbal emotion vs. output accuracy (the
  "encoding–use gap"); patching recovery rate; accuracy after targeted intervention.
- **Baselines:** CHASE (EmoMM), MoSEAR attention reallocation (CA-MER), random-direction steering controls.

## 6. Pilot idea
- **Smallest experiment:** with one omni model, probe each layer for the
  *nonverbal-signalled* emotion on conflict clips, and compare with what the model outputs.
- **If it works:** a clear gap where probes decode the nonverbal emotion well in middle
  layers but the output follows the text. That localises the override.
- **If it fails:** probes can't decode the nonverbal emotion either, so the problem is
  perception, not integration. Still informative, and it changes the direction.
- **Where to run:** Vast.ai (24–48 GB GPU). **Rough time:** 2–3 weeks.

## 7. Risks and open questions
- Very fast-moving area; EmoMM or the 2608.17102 authors may extend to conflicts.
- Interpretability tooling for omni models (audio and video token handling) is less mature.

## 8. Notes / revision history
- 2026-12-04: first scoring (3.75).
- 2026-12-04: rescored to 3.40 after the ACL Anthology search found 3 close audio-LM papers (AACL 2026, EMNLP Findings 2026, ACL 2026).
- 2026-12-04: ACM MM / ICASSP / Interspeech added *Layer Roles Matter* (ACM MM 2026). **Score unchanged (3.40)**; confirms this is best kept as a small part of D2.
