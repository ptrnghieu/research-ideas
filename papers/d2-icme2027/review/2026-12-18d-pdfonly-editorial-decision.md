# Editorial Decision — D2 ICME 2027, manuscript v16.8 (commit fb36ce3), PDF-only panel, round 6

**Decision: MAJOR REVISION, borderline** — split panel: R2 Domain **Minor** (74), R3 Perspective **Minor** (72),
Journal-Fit Major 3/5 (was Minor 4/5), R1 Methodology Major; Devil's Advocate 0 CRITICAL (fourth round running).
All seats accept the core ordering (single-cue gap > combination gap in every variant, 68–118%). Recommendations
now oscillate between rounds (JF 3→4→3), a sign of reviewer noise around a borderline paper rather than new defects.

## Consensus
1. **Read-out localisation is the weakest claim — 4/5** (JF W1, R1 W1, R3 W3, DA M5). Voice: "decodable but unused",
   not "lost"; face: a null result from a probe that loses to the re-mapped answer on RAVDESS, and the best face gain
   (0.24) overlaps the voice range; frozen visual tokens evidently hold face information that fine-tuning recovers.
   Fix: demote it from abstract/intro/conclusion to a cautious observation in Sec. 5.4 (voice "decodable but unused";
   face "no linear probe recovers more"), or add a probe table with a capacity-matched probe.
2. **"Above all the face" needs both scales — 3/5** (R1 W4, R3 W4, DA M6). In bits the face dominates (people's
   information); relative to what each cue offers the voice is read worse (0–41% vs 26–56%).
3. **Fusion-small caveats — 3/5** (R1 W2, R3 W2, DA M2–M4): state the 0.14-bit bound's baseline (combiner fitted on the
   model's cues, vs Table 2's combiners fitted on people's cues); people's own AV benefit over face-only is small in
   these datasets (~0.10/0.22 bits), which caps any combination gap; report R − base and M − base.
4. **Fine-tuning = label conventions? — 4/5** (JF W2, R1 W5, R3 W7, DA M7). Fix (CPU): add a full K×K re-mapping of
   the zero-shot answers as a Table 3 row; if fine-tuning beats it clearly, the gain is more than label mapping.
   Majority labels already give most of the gain. GPU: RAVDESS transfer, AV-only seeds (prepared, not run).
5. **Scope — 3/5** (JF W3, R2 W1–W2): "posed, lexically neutral" in abstract/conclusion; Qwen-family only; title.

## Single-seat
- R2: Zhao et al. (Findings ACL 2026) visual-centric bias in Qwen2.5-Omni — check and discuss; "modality sabotage";
  silent-video input recipe and resolution; possible training exposure to CREMA-D/RAVDESS; Calm vs Neutral.
- R1: bootstrap refitting stated; calibrated per-condition scores; Fig. 3 uses raw answers; implementation details;
  rounding 0.32/0.14 vs Table 3 implied 0.31/0.15.
- R3: model probabilities vs noisy votes in Fig. 3a; terminology "combination" vs "fusion"; ethics (cultural specificity,
  licences of dubbed derivatives).

## Roadmap (final pass suggested; then freeze)
| # | Item | Work |
|---|---|---|
| 1 | Demote read-out localisation to Sec. 5.4 observation; reword voice/face | text |
| 2 | Face share on both scales (bits vs share recovered) | text |
| 3 | 0.14-bit bound baseline; human AV-benefit ceiling; R/M vs base | text (+CPU numbers exist) |
| 4 | K×K re-mapped zero-shot row in Table 3 | CPU + text |
| 5 | Scope: posed, lexically neutral; Qwen-family | text |
| 6 | Minor: bootstrap refit statement, rounding, Zhao et al. check | text |
| 7 | GPU (optional): extra model, RAVDESS transfer, seeds, fps for 1-fps models, free text | GPU |
