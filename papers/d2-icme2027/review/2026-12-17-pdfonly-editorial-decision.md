# Editorial Decision — D2 ICME 2027, manuscript v16.2 (commit 5fbf36b), PDF-only panel

Reviewers saw only the submission PDF (no repository, data, code or earlier reviews), as real ICME reviewers would.
Reports: `2026-12-17-pdfonly-r{1..5}-*.md`. All five run on one model family (correlated-error caveat).

**Decision: MAJOR REVISION** — ICME-equivalent: borderline (3/5); weak accept if items A–C below are resolved.

| Seat | Recommendation | Score / confidence |
|---|---|---|
| Journal-Fit (ICME AC) | Major | 3/5, conf. 4 |
| R1 Methodology | Major | 67.4/100, conf. 4 |
| R2 Domain | Major | 72/100, conf. 4 |
| R3 Perspective | Major | 67/100, conf. 4 |
| Devil's Advocate | 0 CRITICAL, 8 MAJOR, 7 MINOR | — |

**Devil's Advocate CRITICAL issues: none.** The DA states the core claim survives: Qwen2.5-Omni, which does not
collapse to "Neutral", still has a perception share of about 85% on CREMA-D.

## Agreed strengths
Scoring against per-condition human vote distributions in one unit; applying the human rule to the model's own cues to
separate "reads a cue badly" from "fuses badly"; human rule predicts people's AV votes about as well as other raters
(−1.42 vs −1.44); openly reported robustness checks (Shapley, calibration, vote-like inputs, three combiners);
controlled probes and fine-tuning; the call to release per-modality vote distributions. Numbers are consistent across
abstract, text and tables apart from the items in D (JF).

## Consensus issues

**A. Table 3 undercuts "perception first" and "single-cue votes improve both kinds of judgement" — 5/5 seats**
(JF W1, R1 #5, R2 W7, R3 W6, DA M4). Training on AV clips alone reaches −1.45 on AV, better than single-cue training
(−1.64) and about equal to full training (−1.44), while leaving single-cue judgements almost unchanged. So the AV gap can
be closed without better single-cue judgement; the shown asymmetry is only about transfer *back* to single cues.
Fix: (i) restate the recommendation as the data show it — single-cue supervision improves single-cue *and* AV judgement;
AV supervision improves AV only, so a model trained that way still misjudges each cue; (ii) report the split for the
AV-only adapter (JF; CPU, existing outputs) — it shows whether AV training closes the gap through a negative
combination term rather than through perception; (iii) limit "limited mainly by perception" to the zero-shot models.

**B. "Mostly the face" may be produced by the human rule's 1.5× face weight — 3/5** (JF W2, R1 #6, DA M2). Table 1:
Qwen's raw voice and face gaps are equal (1.76 vs 1.75); Baichuan and MiniCPM-o 4.5 fit people's face votes better than
their voice votes. Fix (CPU): report the face share under equal rule weights, or the per-condition shortfall from the
human reference after calibration; soften the sentence if it changes.

**C. "Resolve conflicts as people would" is not tested against alternatives and has no human data on dubbed clips — 3/5**
(R1 #4, R3 W2, DA M7). The 61–69% "people" bar is the rule extrapolated, not measured; the model's own fitted face
weight (1.1–1.2; Baichuan 2.64) differs from people's (1.5); the shuffled baseline already reaches 38–69%. Fix: label the
human bar "predicted"; add an equal-weights rule (and the model's own rule) as baselines (CPU); restate as "consistent with
the model's own single-cue answers combined by the human rule", not "as people would".

**D. Internal inconsistencies — R1, DA, R3**
- §5.2 says the perception gap "barely moves" under flexible combiners; Table 2 shows the RAVDESS share falling from
  87–100% to 69–77% (≈0.3 bits). (R1 #1, DA M3)
- Introduction says conditions were rated by "independent groups"; Limitations say RAVDESS raters could see a recording
  in several conditions. (DA minor, R3 W9)
- Face-to-voice ratio 1.03 (blur paragraph, Qwen full clips) vs 1.1–1.2 (unaltered clips) without explanation. (R1)
- §5.4 arithmetic: remainders 0.10 + 0.02–0.04 vs a further 0.20 gain. (R1)
- Fig. 4b shows only two models. (DA M7, JF W6)

**E. Scope and model set — 4/5** (JF W3–W4, R2 W3, DA M1/M8, R3 W7). Four Qwen-family models, two collapse to
"Neutral" (and give the 100% end of the range), Qwen3-Omni cited but not run, no emotion-tuned model, fine-tuning on one
model/dataset, reverse test one seed. Fix: report the non-degenerate models' share separately; narrow "omni-modal models"
to the models tested; R2 W4 and R3 W7 ask for a limitation on posed stimuli (author has declined to mention this; record
as a known reviewer risk).

**F. "Perception" is mostly read-out — 3/5** (DA M6, R3 W5, JF W6). The probes locate the failure in the language
model's read-out. Fix: name the gap "single-cue judgement gap" (or define perception explicitly as judgement of a single
cue) and keep the probe result as the mechanism.

## Single-seat issues worth acting on
- R1 #2: calibration fitted to AV votes may absorb fusion errors; report the split with temperature-only AV calibration (CPU).
- R1 #3: human reference biased by the 10⁻³ floor (H beats it by 0.16 bits on RAVDESS); state how zero counts enter Eq. 2.
- R2 W2/W5: describe single-cue inputs (what replaces the missing track, frames, resolution, prompts), option order and
  letter renormalisation; optional control with denser frames (GPU).
- R2 W1/W6, JF W5: related work — CA-MER (ACM MM 2025), AV-EMO-Reasoning, Omni-Emotion, Emotion-LLaMAv2, Massaro & Egan
  (FLMP, 1996), Chou & Lee soft labels; correct "one label per clip" for AffectGPT; soften "these studies use one
  presentation condition".
- R3 W1/W4: call the rule a population-level predictor; "certainty" is rater agreement; R3 W8: short ethics note.
- R1 minor: intervals for shares and Tables 1–3.

## Revision roadmap

| # | Item | Seats | Work |
|---|---|---|---|
| 1 | Reframe the remedy and "perception first" around Table 3 (A-i, A-iii) | 5/5 | text |
| 2 | Split for the AV-only adapter (A-ii) | JF | CPU |
| 3 | Face share under equal rule weights (B) | 3/5 | CPU |
| 4 | Conflict baselines: equal weights, model's own rule; label human bar "predicted" (C) | 3/5 | CPU + text |
| 5 | Fix inconsistencies D | 3/5 | text (+ check §5.4 numbers) |
| 6 | Non-degenerate share reported separately; scope wording (E) | 4/5 | text |
| 7 | "Single-cue judgement gap" naming (F) | 3/5 | text |
| 8 | Temperature-only AV calibration split | R1 | CPU |
| 9 | Input/read-out description; related work; population-level wording; ethics note | R2, R3, JF | text |
| 10 | Optional GPU: 2 more AV-only seeds; Qwen3-Omni or an emotion-tuned model; denser-frame control | JF, R1, R2 | GPU |

Items 1–9 need no GPU. Page budget: items 2–4 and 8 add roughly 6–8 lines; Fig. 3c (blur) and the demographic sentence
are candidates to cut (JF W7).
