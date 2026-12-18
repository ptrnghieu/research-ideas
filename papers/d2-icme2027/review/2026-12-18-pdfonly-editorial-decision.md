# Editorial Decision — D2 ICME 2027, manuscript v16.3 (commit 4fcc9c7), PDF-only panel

Reviewers saw only the submission PDF. Reports: `2026-12-18-pdfonly-r{1..5}-*.md`. One model family (correlated errors).

**Decision: MAJOR REVISION, trending positive** — ICME-equivalent borderline-to-weak-accept (JF 3/5 "leaning accept if
claims are narrowed"). Change from round 2 (v16.2): Perspective moved Major → Minor; Domain "Major, leaning positive";
Methodology confirms all text numbers match Tables 1–3 and Figs. 2–4 within rounding. **No Devil's Advocate CRITICAL.**

| Seat | Recommendation | Score / confidence |
|---|---|---|
| Journal-Fit | Major (leaning accept if narrowed) | 3/5, conf. 4 |
| R1 Methodology | Major | 68/100, conf. 4 |
| R2 Domain | Major, leaning positive | ~72/100, conf. 4 |
| R3 Perspective | **Minor** | conf. 4 |
| Devil's Advocate | 0 CRITICAL, 5 MAJOR, 9 MINOR | — |

## Consensus issues

1. **"Perception" names a read-out problem — 4/5** (JF #1, R3 W2, R2 W4, DA M1). The paper's own evidence (probes,
   frozen encoders, AV-only adapter repairing A and V, "Neutral" bias) places the failure after encoding; the title,
   abstract and "target perception first" read as encoder perception. DA: a shared read-out error falls into the
   perception term by construction. Fix: rename to "single-cue judgement gap" (or "read-out"), retitle; optionally
   redo the split with probe read-outs per condition (DA M1, CPU).
2. **Scope beyond the sample — 4/5** (JF #2, R2 W2–W3, R3 minor, DA minor). Four ~7B Qwen-family general models, no
   emotion-tuned model, Qwen3-Omni not run, two posed English datasets, fine-tuning on one model/dataset, AV-only one
   seed. Fix: scope abstract/conclusion; optional GPU: Qwen3-Omni or an emotion-tuned model, AV-only seeds, RAVDESS
   transfer of the CREMA-D adapters.
3. **Fine-tuning split incomplete / mixed orders — 3/5** (R1 W4, DA M2–M3, JF #3). AV-only combination ≈ −0.13 not
   reported; contribution (3) mixes Shapley and cue-first numbers; "all conditions" text (−0.03 = total gap) vs implied
   combination ≈ −0.12. Fix (CPU, numbers exist in `analysis_review3.md` §A): one small split table for all Table 3
   rows in one order; state the AV-specific gain (AV-only beats the human reference).
4. **Conflict test cannot discriminate rules — 3/5** (R1 W5, DA M4, R3 W4). Fix: add "follow voice / follow face /
   follow more confident cue" baselines (CPU) or narrow contribution (2) to "the models' AV answers are predictable from
   their own single-cue answers"; say how dubbed audio was aligned; drop "favour the face less than people" in the intro.
5. **Human reference, floor, zero counts unspecified; H beats the reference on RAVDESS — 3/5** (R1 W3, DA minor,
   R2 W7). Fix: define the LOO reference and smoothing, zero-count handling in Eq. 2, fix "four to nine" vs "about ten".
6. **Face share may reflect the input recipe (1–2 fps silent video) — 2/5** (R2 W1, DA M5). Fix: state as limitation;
   optional GPU frame-rate/face-crop ablation on Qwen2.5-Omni.

## Single-seat issues
- R1 W1: recalibrate R after pooling (same calibration budget as M) — CPU. R1 W6: intervals on shares; small cluster count.
- R3 W1: the pooled rule is Massaro's multiplicative model with exponents; weights measure modality bias, not
  reliability weighting. R3 W3: "certainty" = rater agreement; add a resampling baseline.
- R2 W5: state CA-MER's fusion-side account (token/attention imbalance) and that §5.3 tests it; cite AV-EMO-Reasoning,
  EmoMM, EmoBench-M / MME-Emotion / OV-MER; AffectGPT ICML 2025 version.
- R2 W4: permuted option order / free-form check for the Neutral-collapsing models.
- JF: Table 1 is raw — say so and add calibrated rows; compress §5 robustness variants into one table (~15 lines saved).
- R3: ethics (EU AI Act limits on emotion recognition); blur entropy check.

## Roadmap
| # | Item | Work | Blocks |
|---|---|---|---|
| 1 | Rename "perception gap" → single-cue judgement gap; title; conclusion | text + figures | yes (author decision) |
| 2 | Scope wording in abstract/conclusion | text | yes |
| 3 | Fine-tuning split table, one order | CPU (done) + text | yes |
| 4 | Conflict baselines (voice/face/confident) or narrow claim; dubbing alignment | CPU + text | yes |
| 5 | Define reference, smoothing, zero counts; vote counts | text | yes |
| 6 | Recalibrate R after pooling | CPU | advised |
| 7 | Related work (CA-MER mechanism, AV-EMO-Reasoning, EmoMM, …) | text | advised |
| 8 | Table 1 calibrated rows; §5 robustness table | text | advised |
| 9 | Limitations: input recipe, Massaro framing, ethics | text | advised |
| 10 | GPU: Qwen3-Omni / emotion-tuned model; AV-only seeds; RAVDESS transfer; frame-rate ablation | GPU | optional |
