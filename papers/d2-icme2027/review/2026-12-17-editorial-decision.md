# Editorial Decision — D2 ICME 2027, manuscript v16 (commit 9f1a8c3)

**Decision: MAJOR REVISION** (ICME-equivalent: borderline; weak accept if the revision below is made, weak reject as is)

Panel (independent, no cross-reading; all five on one model family, so errors may be correlated):

| Seat | Report | Recommendation | Confidence |
|---|---|---|---|
| Journal-Fit (ICME Area Chair) | 2026-12-17-r1-journal-fit.md | Major (borderline, leaning weak accept; 3/5) | 4 |
| R1 Methodology (scoring rules, calibration) | 2026-12-17-r2-methodology.md | Major | 4 |
| R2 Domain (MER, omni-LLM evaluation) | 2026-12-17-r3-domain.md | Major | 4 |
| R3 Perspective (multisensory cue integration) | 2026-12-17-r4-perspective.md | Major | — |
| Devil's Advocate | 2026-12-17-r5-devils-advocate.md | 1 CRITICAL, 9 MAJOR, 5 MINOR | — |

## What the panel agrees is strong

- The question and the measurement idea: scoring models against separate voice-only, face-only and audio-visual vote
  distributions in one unit (JF, R1 S1, R2, R3).
- **The headline finding survives every variant the reviewers checked**: perception exceeds combination under raw and
  calibrated answers, both orders, vote-matched inputs and three combiners (R1 summary, DA "Observations": calibration
  lowers the perception share rather than manufacturing it; raw shares 114–168%).
- Controls: shuffled-target probes and fine-tuning, reverse-direction test, flexible combiners; honest reporting of
  failed pre-registered predictions (P1c, MiniCPM-o 4.5 conflict) (JF, R1 S4–S5, R3).
- Table 2 and Table 3 numbers match the result files (JF, R1).

## Devil's Advocate CRITICAL issue — adjudication

**C1. EmotionTalk was pre-registered and analysed, then removed from the paper without disclosure.**
Verified by the synthesizer: `pilots/2026-12-16-d2-round4-preregistration.md` line 5 commits to report "the outcome
whichever way it falls"; line 7 scopes Tier 0 as "4 models x 3 datasets"; line 28 includes EmotionTalk probes. The
removal (commit 9f1a8c3) followed the EmotionTalk probe results (ce04962), and the paper does not mention the dataset.
Corroborated independently by R1 W4 (same finding, plus: single-cue fine-tuning does not beat calibration on
EmotionTalk, +0.01/−0.03/−0.02 bits) and partly by JF #2 and R2 #3 (posed-data limitation removed; EmotionTalk still in
refs.bib).
**Status: VALIDATED.** It blocks acceptance until resolved. Note that EmotionTalk does *not* overturn the headline
(DA: Shapley perception share 70–141% there); the problem is disclosure, not the result. Resolution options (author's
choice): (a) one to three sentences in §6 stating that a third, conversational dataset was pre-registered and analysed,
why it is excluded, and what it showed; or (b) restore it. Omitting it entirely is not an acceptable resolution under
the pre-registration the paper itself invokes.

## Consensus issues (raised independently by ≥ 2 seats)

1. **Claim (2), "weigh the cues as people do, but integrate more weakly", is not supported as stated.**
   (R1 W2, W3; R3 W1, W3, W4; DA M5; JF #3.)
   - Weighting: the noise-matched weight fits differ from people in 7/8 cells (verified:
     `integration_minicpm_crema.md` ratio −0.27 [−0.36, −0.17]); other rules (product, averaging, copy-face) fit the
     models as well or better (R3, `analysis_rules.md`); P1a has no shown power to reject a non-human rule (R1 W3).
   - Integration: the same fits give MiniCPM-o 4.5 a *larger* total weight than people (+0.78, verified), and Fig. 3a
     shows the models gaining certainty more often than the rule predicts. The entropy test compares a calibrated AV
     answer with an un-recalibrated pooled prediction, so it has no valid null (R1 W2, R3 W3).
   - Fix: restate claim (2) as what is shown — given their own cues, aggregate face-win rates in conflicts match the
     human rule, and the combination part is small — or redo the entropy test with both sides recalibrated before
     keeping "weaker integration". Report the weight table.
2. **The combination gap is not identified; only perception dominance is** (R1 W1, DA M3). Its sign flips with raw vs
   calibrated answers, vote-matched inputs and order (Baichuan 0.01 vs 0.21). Fix: a compact robustness line/table with
   rule-first shares (68–95%) and the interaction term; calibrate R symmetrically with M; word the combination result as
   "small, sign specification-dependent".
3. **Scope and generality are overclaimed** (all five seats). Two posed English datasets with fixed sentences; four 7–8B
   open models on Qwen-family LLMs; fine-tuning on one model, one dataset, reverse test one seed. Fix: scope the title
   or abstract wording, restore a limitation on posed stimuli, replace "Causally" with "In a controlled fine-tuning
   test", say why Qwen3-Omni / emotion-tuned models were not run.
4. **"Practical remedy … far easier to collect" is unsupported** (JF #5, R3 W9, DA M9, R2 minor). Table 3: AV-only
   training reaches −1.45, better than single-cue training (−1.64). Fix: reframe as "single-cue votes improve both kinds
   of judgement; AV votes improve only one", drop "far easier".
5. **Pre-registration fidelity** (R1 W4, DA C1/M6, JF #3): besides C1, state that the CREMA-D conflict results for
   Qwen/Baichuan/MiniCPM-o 2.6 predate the pre-registration and the one fresh CREMA-D test failed; disclose the P1g
   amendment (same verdict under both criteria); label the decomposition as exploratory.
6. **Number and text mismatches** (R1 W7, JF #3–#4, R2):
   - models' face-win share is 18–38%, not 19–31% (Fig. 3b shows 0.33, 0.38);
   - §6 still says probing was tested on one model (contradicts §5.4);
   - "perception gap barely moves" — drops ~20% on RAVDESS under the network combiner;
   - "1.3–2.1 bits" is a raw zero-shot gap, not the perception gap;
   - "within 0.02 bits" (unaltered clips) is a JSD;
   - Fig. 3 caption promises error bars that (a)/(b) lack; Fig. 3b omits MiniCPM-o 4.5;
   - Fig. 2c uses the cue-first split, caption says Shapley.
7. **"Perception" is so broad it is nearly tautological, and the probes point to read-out** (DA M2, R3 W8). Fix: name
   the bottleneck "single-cue judgement (read-out)", not encoder perception, in the conclusion.
8. **Face share partly reflects people's 1.5× face weight in the rule** (R1 W10, DA M1). Fix: one sentence, or report
   the share under equal weights.
9. **Probe vs calibration capacity is asymmetric** (R1 W8, DA M7). Fix (CPU): add a full linear map on the model's own
   output probabilities (matrix scaling) as a baseline.
10. **Reverse-direction test confounded by target shift and one seed** (R1 W6, DA M4, R3). Fix (CPU): recalibrate the
    AV-only adapter's A and V outputs on training actors before computing ratios; label it a single-seed pilot.

## Single-seat issues worth acting on

- R1 W5: the 1e-3 floor clips without renormalising (improper; verified in `training_free.py:68`); Table 1 "below base
  rates" is mostly miscalibration — all calibrated models beat base rates; unstated add-0.5 smoothing in the human
  reference; "four to nine votes" should be "five to eleven" on CREMA-D; RAVDESS rater overlap may inflate H.
- R2 #1: frame sampling (1 fps for three models, first frame at onset) may drive the face deficit; state frames per
  clip; one ablation if feasible.
- R2 #4: related work misdescribes MER benchmarks ("one label per clip") and misses close work (Chou et al. 2024
  "Stimulus Modality Matters" on per-modality CREMA-D labels; AV-EMO-Reasoning; EmoOmni / modality-collapse work;
  CH-SIMS; Chou & Lee soft labels).
- R2 #5: read-out under-reported (three option orders averaged, prompt, thinking mode off).
- R3 W5–W6: dubbed and blurred stimuli have no human ratings; people may stop fusing conflicting cues (causal
  inference); add to limitations.
- R3 W7: Introduction says "independent groups" of raters, contradicting the RAVDESS overlap limitation.
- R3 W10: short ethics note (perceived vs felt emotion, rater bias).
- R1 W9: bootstrap does not refit rule/calibration; "no demographic difference" is absence of evidence.

## Revision roadmap (priority order; immutable core — author triage to be recorded separately)

| # | Item | Source | Work | Blocks acceptance |
|---|---|---|---|---|
| 1 | Resolve C1: disclose (or restore) EmotionTalk per pre-registration | DA C1, R1 W4 | text, 2–3 sentences | **yes** |
| 2 | Restate claim (2); report weight table; fix or drop entropy test (recalibrate both sides) | R1 W2–W3, R3 W1/W3–W4, DA M5 | CPU + text | yes |
| 3 | Combination-gap robustness line/table; symmetric calibration of R | R1 W1, DA M3 | CPU + text | yes |
| 4 | Fix all number/text mismatches (item 6 above) | R1 W7, JF, R2 | text/figure | yes |
| 5 | Scope claims; restore posed-data limitation; drop "Causally"; reframe remedy | all seats | text | yes |
| 6 | Disclose pre-registration details (CREMA-D pre-known, P1g amendment, decomposition exploratory) | R1 W4, DA M6, JF | text | yes |
| 7 | Matrix-scaling baseline for probes | R1 W8, DA M7 | CPU | no (strongly advised) |
| 8 | Recalibrate AV-only adapter outputs before reverse ratios | R1 W6, DA M4 | CPU | no (strongly advised) |
| 9 | Proper ε-mixture floor; state smoothing; vote counts | R1 W5 | CPU + text | no |
| 10 | Related work + MER description; read-out details; frame rate statement | R2 | text | no |
| 11 | "Perception" → "single-cue judgement/read-out" in conclusion; face-share caveat | DA M1–M2, R3 W8, R1 W10 | text | no |
| 12 | Limitations: no human ratings of dubbed/blurred clips; ethics note; "independent groups" fix | R3 | text | no |
| 13 | Optional new experiments: frame-rate ablation; Qwen3-Omni or an emotion-tuned model; cross-dataset adapter test; more AV-only seeds | R2, JF, R1 | GPU | no |

Items 1–12 need no GPU. Page budget: items 2, 3 and 7 add about 6–10 lines; trimming §5.3 "Degraded cues" and the
demographic sentence would compensate.
