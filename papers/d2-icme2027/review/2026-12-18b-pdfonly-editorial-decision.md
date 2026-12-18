# Editorial Decision — D2 ICME 2027, manuscript v16.5 (commit 48407f7), PDF-only panel, round 4

**Decision: MAJOR REVISION — borderline, leaning accept if claims are scoped** (JF 3/5; R2 "lean accept if W1–W3
addressed or claims scoped"). No Devil's Advocate CRITICAL (second round running). Scores have plateaued
(64–69/100 across rounds 3–4): remaining issues are mostly wording/scope, one CPU analysis, and experiments the author
chose not to run.

| Seat | Recommendation | Score |
|---|---|---|
| Journal-Fit | Major (borderline, leaning accept) | 3/5, 64.5 |
| R1 Methodology | Major | conf. 4 |
| R2 Domain | Major (lean accept if scoped) | 69 |
| R3 Perspective | Major (was Minor in round 3) | 65.6 |
| Devil's Advocate | 0 CRITICAL, 7 MAJOR, 8 MINOR | — |

## Consensus
1. **"Mainly in the read-out" is overclaimed — 5/5.** Sec. 5.4 supports "at least partly after encoding"; the
   encoder probe is mean-pooled and supervised probes are compared with zero-shot answers. Fix (text): use "at least
   partly after encoding" everywhere.
2. **A small combination gap is nearly guaranteed when single cues are weak — 3/5** (R1 W1, DA M1 = strongest
   counter-argument, JF W5). Fix (CPU): null-predictor baseline and an oracle combiner fitted on the model's own A, V
   to human AV votes (fusion headroom given the model's cues); give the combination gap in absolute bits; explain shares
   > 100% and give the full range.
3. **Shapley single-cue gap of the AV-trained adapters (0.01) is an averaging artefact — 2/5** (R1 W2, DA M2). Fix
   (text, numbers exist in analysis_review4.md §A): report H on test actors (−1.47) and cue-first values
   (single-cue 0.09 / AV-only 0.11 / all 0.08).
4. **Scope — 4/5**: title "Omni-Modal Models", contribution (4) "any multimodal model"; four Qwen-family 7–8B models.
   Fix (text): scope title/abstract/contribution; optional GPU: one non-Qwen model.
5. **Fine-tuning may be dataset/label-convention adaptation — 4/5** (JF W4, R1 W5, R3 W6, DA M5). Fix: GPU E2
   (CREMA-D adapters on RAVDESS) — prepared, not run; otherwise state as limitation and acknowledge the alternative.
6. **"Certainty" undefined, raw answers in Fig. 4a, no noise baseline — 2/5** (R3 W3, R1 W6). Fix: define, or cut the
   certainty-gain claim.

## Single-seat
- R2 W4: related work — LISTEN (EACL 2026: audio LLMs default to "neutral" with neutral words), AV-EMO-Reasoning
  already has A/V/AV/conflict conditions, EmoBench-M, R1-Omni; soften "not where" for MER2023/MERBench.
- R2 W2–W3: free-text read-out for all four models; 2–4 fps for the 1-fps models (GPU).
- R3 W1: model's unimodal answers may not be its fused cue evidence; R3 W2: pooling rule is population-level, not
  "how people combine"; R3 minor: consent/licences of manipulated clips.
- R1: bootstrap refit of calibration/rule; floor renormalisation; RAVDESS rater overlap inflating H.
- DA M7: no fusion-side intervention (e.g. attention steering) to show the diagnosis changes practice.

## Roadmap
| # | Item | Work |
|---|---|---|
| 1 | "at least partly after encoding" throughout | text |
| 2 | Null baseline + oracle combiner; absolute combination gap; explain >100%, full range | CPU + text |
| 3 | Fine-tune split: H on test actors, cue-first values | text |
| 4 | Scope title / abstract / contribution 4 | text |
| 5 | Limitation + alternative (label conventions) for fine-tuning | text |
| 6 | Define "certainty" or cut | text |
| 7 | Related work (LISTEN, AV-EMO-Reasoning accuracy, EmoBench-M, R1-Omni) | text (verify refs) |
| 8 | Population-level wording of the rule | text |
| 9 | GPU (optional): E2 RAVDESS transfer; non-Qwen model; free-text read-out; 2–4 fps for 1-fps models | GPU |
