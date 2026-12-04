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

**Closest papers:**

| Paper | What it does | Why it doesn't already fill the gap |
|---|---|---|
| Zhao et al., *Emotion Across Speech and Faces*, arXiv:2608.17102 (2026) | Finds emotion-sensitive neurons for speech and faces in 3 omni models; partly shared; causal ablation and steering | Studies each modality **separately**, not what happens when they **conflict** with text |
| Wang et al., *Read-Best Is Not Steer-Best*, arXiv:2609.22135 (2026) | Probing vs. steering layer mismatch in 3 omni models, using emotion as a testbed | About layer choice for steering, not conflict resolution |
| Xing et al., *Do Emotion Concepts Generalize Across ... Modalities ... in VLMs?*, arXiv:2609.34742 (2026) | Emotion vectors from text and images; partial cross-modal correspondence | Vision–text only; no audio; no conflict |
| Sun et al., *EmoMM / CHASE*, arXiv:2605.01024 (2026) | Detects conflicts and steers attention heads at inference time | Fix is head-level steering; no full mechanistic trace of *where* evidence is lost. **Closest competitor** |
| Cho & Park, *Cross-Modal Inconsistency through Representation Subspaces in Omni Models*, arXiv:2611.22619 (2026) | Representation subspaces that predict or cause cross-modal answer disagreement | General (not emotion); for semantically *equivalent* inputs, not conflicting ones |
| Peng et al., *Beyond the Transcript*, arXiv:2611.11573 (2026) | Audio LMs under-use the recording; linear probes suggest the information is present | Behavioural and probing only; not emotion conflict; no causal localisation |
| Shu et al., *Why Are Some Emotions Harder for LLMs?*, arXiv:2604.25866 (2026) | SAE causal features for emotion inference | Text-only |

## 4. Scores

| # | Criterion | Weight | Score (1–5) | Weighted | Justification / evidence |
|---|---|---|---|---|---|
| 1 | Gap is real (novelty) | 20 | 3 | 60 | The specific angle (conflict resolution) is open, but omni-emotion interpretability exploded in Aug–Nov 2026 and EmoMM is close |
| 2 | Significance | 20 | 4 | 80 | Named in the IJCAI-26 survey ("mechanism-level exploration") and S13; explains D3 |
| 3 | Technical insight | 15 | 5 | 75 | Mechanistic, causal and explanatory: the strongest "why" contribution of the four |
| 4 | Evaluability | 15 | 4 | 60 | Conflict benchmarks exist (CA-MER, EmoMM); success = causal recovery of the nonverbal-correct answer |
| 5 | Timeliness / scoop risk | 10 | 2 | 20 | Several groups are working on omni-model emotion internals right now |
| 6 | Pilot speed | 10 | 4 | 40 | Probing and logit-lens on one omni model under conflict is quick; patching takes longer |
| 7 | Feasibility | 10 | 4 | 40 | 7B omni models with activation hooks; Kaggle T4 memory is tight for audio+video, so Vast.ai is likely better |
| | **Total** | **100** | | **375** | |

**Final score = 375 / 100 = 3.75**

**Decision:** ☐ Pursue ☑ **Refine** ☐ Drop
→ High insight, but scoop risk is high. Could become the "why" half of a D2 or D3 paper.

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
- 2026-12-04: first scoring.
