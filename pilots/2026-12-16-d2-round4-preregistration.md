# D2 round 4: pre-registered predictions (written 2026-12-16, before any round-4 run)

Scope: claim map items C4 (combination close to people's), C5 (information present but unused), and C6 direction test,
extended to more models and datasets ("tier 0 + tier 1"). Predictions and decision rules are fixed here; the paper
reports the outcome whichever way it falls.

## Tier 0 (CPU): combination on natural clips, 4 models x 3 datasets
- **P0a.** The human pooling rule applied to each model's own A and V answers reproduces the model's AV-gain share within
  0.07 (absolute) in at least 9 of the 12 cells. This criterion counts towards "missing gain is inherited from the
  single cues".
- **P0b.** The rule-fit discrepancy excess (model minus people, JSD bits) is ≤ 0.03 on CREMA-D for models with informative
  single-cue answers, and larger (> 0.05) on RAVDESS for every model (expected from Table 2).
- **Reading.** If P0b fails on CREMA-D, Sec. 5.3 is weakened to "combination differs from people's but explains a smaller
  part of the gap than perception".

## Tier 1 (GPU)
### Conflicting cues: 4 models x {CREMA-D, RAVDESS}
- **P1a.** For each model and dataset, the human pooling rule applied to the model's own single-cue answers predicts the
  share of dubbed pairs won by the face within 0.06 of the model's actual share.
- **P1b.** Applied to people's single-cue votes, the rule predicts a face share at least 0.15 higher than the model's
  actual share (models favour the face less than people would).
- **Decision.** The claim "models resolve conflicts as people would, given their own cues" is kept for a dataset only
  if P1a holds for at least 3 of the 4 models there.

### Degraded face: MiniCPM-o 4.5, CREMA-D
- **P1c.** The share of "Neutral" face-only answers rises from no blur to σ = 8 (interval of the difference excludes 0).

### Probes: 4 models x {CREMA-D, RAVDESS} (actor splits); EmotionTalk by leave-one-speaker-out within the test split
- **P1d.** For each model and dataset, a linear probe on the final-layer state at the answer position predicts held-out
  people's AV votes better than the model's calibrated AV answer (interval of the difference excludes 0).
- **P1e.** A shuffled-target probe stays within 0.05 bits of the base rates (capacity control).
- **P1f (exploratory, no decision attached).** Face information is better decodable from the language model than
  from mean-pooled vision-encoder features.
- **Decision.** "The information is present but unused" is stated generally only if P1d holds in at least 6 of the 8
  model-dataset cells for CREMA-D and RAVDESS; otherwise it is stated per model.

### AV-only adapter control: Qwen2.5-Omni, CREMA-D, seed 0
- **P1g (direction test).** Training on AV clips only improves AV (by construction). The question is whether it
  improves A and V by as much as single-cue training improves AV (+0.36 bits over calibrated zero-shot).
  - If the A and V gains over calibrated zero-shot are each ≥ 0.30 bits: transfer is symmetric, and the paper must say
    that single-cue training is not specifically about perception.
  - If they are < 0.15 bits: transfer is directional (from single cues to AV), which supports the perception account.
  - In between: report as partial.

## Note added 2026-12-16 (before any GPU run)
The CREMA-D conflict results for Qwen2.5-Omni, Baichuan-Omni-1.5 and MiniCPM-o 2.6 existed before this file was
written (re-analysed with analyze_conflict.py: P1a and P1b hold for all three). They are therefore not tests of P1a/P1b.
The new tests are MiniCPM-o 4.5 on CREMA-D and all four models on RAVDESS. Tier 0 (P0a, P0b) was computed after this
file was committed: P0a met (9/12 cells), P0b met on CREMA-D and RAVDESS (`d2-crema-d/results/analysis_tier0.md`).

## Amendment to P1g (2026-12-16, decided by the author BEFORE the AV-only adapter's test results exist)
**Reason.** A dry run of the analysis, which used an existing adapter as a stand-in, showed a flaw in the absolute
thresholds. Direct single-cue training itself improves V by only +0.17 to +0.18 bits over calibrated zero-shot. The
pre-registered "≥ 0.30 on both A and V" (symmetric) was therefore almost unreachable for V. That biased the test towards
"not symmetric", i.e. in favour of the paper's claim.

**New criterion (replaces the thresholds above).** Transfer is measured relative to direct training on the target
condition:
- forward ratio = AV gain of the single-cue adapters ÷ AV gain of the all-condition adapters (means over 3 seeds;
  known: about 0.64);
- reverse ratio (A) = A gain of the AV-only adapter ÷ A gain of the single-cue adapters (mean over 3 seeds); same for V.

Decision:
- both reverse ratios ≥ 0.50: **symmetric** (the paper must say single-cue training is not specifically about
  perception);
- both ≤ 0.25: **directional** (supports the perception account);
- otherwise: **partial**.

All ratios are reported with 95% cluster-bootstrap intervals (same resampled actor sets for numerator and denominator).
The V ratio is noisy, because its denominator is small.
