# Fine-tuning plan: teaching an omni model to combine voice and face like people do (D2 method)

| Field | Value |
|---|---|
| Date | 2026-12-05 |
| Gap | [D2, reframed](../gaps/2026-12-04-d2-modality-conditioned-disagreement.md) · [method novelty check](../gaps/2026-12-05-d2-method-novelty-check.md) |
| Evidence it builds on | [full analysis](d2-crema-d/results/analysis_full.md) · [cue-combination analysis](d2-crema-d/results/integration_qwen_crema.md) |
| Status | **on hold, rationale weakened (2026-12-05).** The integration discrepancy analysis shows Qwen's missing AV gain on CREMA-D comes from its single-cue answers, not from the combination step; MiniCPM-o on EmotionTalk does combine cues with non-human weights. Redesign after MiniCPM-o/CREMA-D and Qwen/EmotionTalk. |

## 1. Goal in plain words
The analysis found two failures in Qwen2.5-Omni on CREMA-D:
1. **Cue weighting:** the model trusts the voice (mostly the words) as much as the face; humans trust the
   face ~1.5× more. A prompt fixes this.
2. **Integration benefit:** humans become *more certain* with voice + face than with the better single cue
   on 36% of clips; the model on 10–15%. A prompt does **not** fix this.

The method should fix (2) without breaking anything else: train the model so that its answer spread
matches human vote spreads **for each version** (A / V / AV), and so that its voice + face answer
**combines its own voice-only and face-only evidence the way humans combine theirs**.

## 2. Method

### 2a. What is trained
- Model: **Qwen2.5-Omni-7B** (thinker only), the model with the full analysis behind it.
  MiniCPM-o stays an analysis-only second model (its code needs an older library and hand-made GPU splitting).
- **LoRA** adapters on the language model's attention and MLP layers (rank 16, to start). Vision and
  audio encoders frozen.
- Read-out = the same as in the analysis: probabilities of the option letters at the first answer
  token. Training changes this distribution directly. The option order is **shuffled per example**
  (all 720 orders possible) so the model can't learn letter positions.

### 2b. Loss (per clip; all three versions of a clip in the same batch)
**L = L_dist + λ · L_int**

- **L_dist (distribution term):** for each version m ∈ {A, V, AV},
  KL(human votes for m, smoothed ‖ model answer distribution for m). Smoothing: add 0.5 to each count
  (the same as in the analysis), because ~10 votes give zeros that aren't real zeros.
  *This alone is the "plain distribution fine-tuning" baseline (SHALA-LLM / Video2Reaction style).*
- **L_int (integration term, the new part):**
  KL( pool(p_A, p_V) ‖ p_AV ), where p_A, p_V are the model's own voice-only and face-only answers
  (no gradient through them) and **pool** is the human cue-combination rule
  log p = w_A·log p_A + w_V·log p_V + b, with w_A, w_V, b **fitted on the training actors' human votes only**.
  In words: "combine your own single-cue evidence the way people combine theirs."
- Why L_int adds something L_dist can't:
  - L_dist only matches each version separately; it never tells the model how AV should relate to *its own* A and V.
  - **L_int needs no human labels for the clip** (only the model's own answers and the human rule), so
    it can also be applied to unlabelled audio-visual clips. That's a semi-supervised variant (ablation A3).

### 2c. Ablations
| ID | Variant | Question it answers |
|---|---|---|
| A1 | λ = 0 (L_dist only) | Is the integration term needed? (= baseline B4) |
| A2 | λ ∈ {0.25, 0.5, 1, 2} | How sensitive is it? (chosen on validation actors) |
| A3 | L_int on extra unlabelled clips (EmotionTalk train split, no labels used) | Does the label-free term transfer? |
| A4 | Gain hinge instead of L_int: penalise H(AV) > min(H(A), H(V)) when A and V agree | Is the human rule needed, or just "be sharper when cues agree"? |
| A5 | Pool with ideal-observer weights (w_A = w_V = 1) instead of human weights | Human-like vs. "optimal" combination |
| A6 | Hard majority labels instead of vote distributions | Do vote distributions matter? |

## 3. Data and splits
- **CREMA-D**: 91 actors (48 male, 43 female, age 20–74), 76–82 clips each, ~10 votes per clip per version.
- **Actor-disjoint split**, fixed seed, balanced by sex and age: **61 train / 10 validation / 20 test actors**
  (~5,000 / 820 / 1,640 clips). The 62-s clip `1064_IEO_DIS_MD` stays excluded.
- Each clip contributes 3 training examples (A, V, AV) → ~15,000 examples per epoch.
- The 12 sentences appear in every split (unavoidable in CREMA-D; they're emotionally neutral, so this is
  a minor leak, and the zero-shot EmotionTalk test is the real out-of-domain check).
- **Final numbers: 5-fold cross-validation over actors** (each actor tested once), for the best variant and
  the main baselines only. Development on the single split above.

## 4. Baselines
| ID | Baseline | Training? |
|---|---|---|
| B0 | Zero-shot, standard prompt | none |
| B1 | Zero-shot, cue prompt ("ignore the words…") | none |
| B2 | Cue prompt + contextual calibration (silence / grey video) — best training-free result so far | none |
| B3 | Post-hoc calibration fitted on training actors (per-version temperature + per-emotion bias, as in arXiv:2604.27345) | tiny |
| B4 | Plain distribution fine-tuning (L_dist only, = A1) | LoRA |
| B5 | Majority-label fine-tuning (= A6) | LoRA |
| B6 (optional) | Small classifier on frozen encoder features trained on vote distributions (non-LLM, AmbER2 / MoLD style) | small |

B3 matters: if simple calibration closes most of the gap, fine-tuning isn't worth claiming.

## 5. Evaluation (test actors; same metrics and noise rules as the analysis)
- **Main:** log-likelihood of the human votes per version (bits per vote).
- **Integration:** AV-gain share and cue weights (w_V / w_A, w_A + w_V) with matched sampling, vs. humans.
- Distance to the human noise ceiling (split-half JSD), clip-level entropy correlation vs. human reliability,
  accuracy and agreement with the human majority.
- 95% intervals: cluster bootstrap over test actors (and over folds for the cross-validated results).
- **Transfer, zero-shot: EmotionTalk test split** (1,929 clips). It has 7 emotions; CREMA-D training has 6, so
  evaluate on the 6 shared emotions (Surprise votes removed, distributions renormalised) and report how many
  clips that affects.
- **Side-effect check:** accuracy of the fine-tuned model on EmotionTalk *text-only* and on a small sample of a
  general audio-visual question-answering set (e.g. 200 items), to show nothing else broke.

## 6. Success criteria (fixed before training)
Compared with B4 (plain distribution fine-tuning), on CREMA-D test actors, the method succeeds if:
1. the AV-gain share moves closer to humans, with the 95% interval of the improvement excluding 0; **and**
2. log-likelihood is not worse than B4 by more than 0.05 bits per vote in any version; **and**
3. on EmotionTalk zero-shot, log-likelihood is better than B0 (and not worse than B4).

If (1) fails, the paper becomes the analysis plus a negative method result (integration isn't learned from
this data), which is still reportable but weaker.

## 7. Compute

**Measured (inference, T4 ×2, fp16):** 0.44 s (A), 0.94 s (V), 1.21 s (AV) per forward pass; ~180 / 600 / 680 tokens.

**Training estimate:** forward + backward ≈ 3× a forward pass, plus extra forwards for p_A and p_V in L_int.

| Option | Setup | Per epoch (~15,000 examples) | Notes |
|---|---|---|---|
| Kaggle T4 ×2 | 4-bit weights (QLoRA), LoRA in fp32, gradient checkpointing; **encoder outputs computed once and cached** | ~6–10 h | Fits only ~1 epoch per 12-h session; fp16 training can be unstable; slow for many variants |
| Vast.ai A100 80 GB (or H100) | bf16, no quantisation | ~1–1.5 h | ~3 epochs ≈ 4 h per run; ~10–15 runs (variants, λ sweep, 5 folds) ≈ 50 GPU-h. At typical A100 prices that's very roughly $50–100; check current prices |

Caching encoder outputs (one inference pass over all clips, saved to disk) is worth doing either way: encoders
are frozen, and it removes the vision/audio cost from every training step.

## 8. Steps
| # | Step | Where | Rough time |
|---|---|---|---|
| 1 | Fix the actor split; fit the human pooling rule (w_A, w_V, b) on training actors; save both | CPU (here) | 0.5 day |
| 2 | Training code: LoRA on the thinker, letter read-out, shuffled options, L_dist + L_int; test end to end with the tiny random model (as for the notebooks) | here | 2–3 days |
| 3 | Cache encoder outputs for all CREMA-D clips × 3 versions | GPU | ~3–4 h |
| 4 | B3 (post-hoc calibration) and B4 (plain distribution fine-tuning) | GPU | 1 run |
| 5 | Method with λ chosen on validation actors; ablations A3–A6 | GPU | 5–8 runs |
| 6 | Evaluation on test actors + zero-shot EmotionTalk + side-effect check | GPU + CPU | 1–2 days |
| 7 | 5-fold cross-validation for the final method and B3 / B4 | GPU | ~10–15 runs |

## 9. Risks
- **Small, acted dataset**: 61 training actors and 12 sentences; overfitting is likely. Mitigations: actor-disjoint
  test, early stopping on validation actors, small LoRA rank, EmotionTalk transfer test.
- **Noisy targets** (~10 votes): smoothing, and the noise-matched evaluation from the analysis.
- **The pooling rule is fitted to noisy human data** (weights shrunk by sampling noise). Fit it on training actors only;
  A5 (ideal-observer weights) checks how much the exact weights matter.
- **fp16 training on T4** may diverge; bf16 on A100 avoids this.
- **Scoop risk** stays high (see the scorecard); the analysis can be written up in parallel with training.

## 10. Decisions for you
1. **Compute:** Kaggle only (slow, fewer variants, possibly a smaller study) or **Vast.ai for training**
   (roughly $50–100 for the full set of runs; you rent and pay)?
2. **Scope:** full plan including 5-fold cross-validation, or a lighter first round (single split; B3, B4 and the method only) and decide after?
3. **Semi-supervised variant (A3):** include it in the first round, or later?

## Update 2026-12-06: perception-only test (replaces the integration-aware objective)
The integration discrepancy analysis showed that, on CREMA-D, the gap is in the single-cue answers, not the combination.
The fine-tuning test is now **perception-only**: LoRA on A and V versions only (soft human-vote targets, shuffled options),
selection on validation A+V, and the question is whether the never-trained AV answer improves on test actors (and
zero-shot on EmotionTalk, 6 shared emotions). Baselines: plain fine-tuning on A+V+AV, majority labels, the training-free
method and post-hoc calibration. Code: `d2-crema-d/src/finetune.py` (tested end to end with a tiny model); jobs in
`d2-crema-d/vastai/README.md` §5.

Pre-registered criterion: on the 19 test actors, the perception-only adapter improves the log-likelihood of human AV
votes over zero-shot and over post-hoc calibration of the AV answer, with the 95% interval (cluster bootstrap over actors)
excluding 0.

Targets (changed 2026-12-06, before any real training): raw human vote proportions, no add-0.5 smoothing. Cross-entropy is linear in the target, so ~10-vote proportions are unbiased on average; smoothing would add ~3 pseudo-votes per clip and teach the model to be less certain than people. Majority-label baseline: ties share the mass equally.

Adapter selection (changed 2026-12-06, before F2 started): each run keeps the adapter with the best validation log-likelihood summed over the versions it trains on — perception-only (F1): A+V (AV never looked at); all versions (F2): A+V+AV, so the baseline is selected as fairly as the method.

## Result, round 1 (2026-12-06)
Pre-registered criterion **met** (seed 0): see `d2-crema-d/results/finetune/analysis_finetune_round1.md`.

## Result, round 2 (2026-12-07)
Criterion met in **all three seeds** (AV, perception-only − calibrated zero-shot: +0.37, +0.36, +0.34; spread ≤ 0.03 bits). Perception-only reaches 64% of the all-versions AV gain beyond calibration without AV training; majority labels are worse than vote distributions; EmotionTalk transfer holds in all seeds and is at least as good as all-versions training. See `d2-crema-d/results/finetune/analysis_finetune_round2.md`. Read-out robustness: `d2-crema-d/results/analysis_readouts.md`.
