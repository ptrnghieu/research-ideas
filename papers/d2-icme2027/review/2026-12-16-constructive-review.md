---
title: "Constructive Review — Through Human Eyes and Ears (v8)"
role: constructive
date: 2026-12-16
manuscript: papers/d2-icme2027/main.tex
reporting_standard: reproducibility audit (computational / ML evaluation)
---
## Summary

The paper asks whether omni-modal models depart from people in judging each cue ("perception") or in combining voice and face ("combination"). It uses per-condition human vote distributions (A / V / AV) on CREMA-D, RAVDESS and EmotionTalk, a one-unit decomposition H−M = (H−R) + (R−M), three tests of combination, linear probes, and a pre-registered perception-only fine-tuning test with a shuffled-label control. The design is clever and the resource use is careful, and on CREMA-D the evidence is strong. The weakest point is also the most important one. The decomposition credits the gap to perception by a single, asymmetric path through a human rule, and that rule does not describe people well on EmotionTalk. The fine-tuning test, as framed, shows that single-cue training transfers. It does not yet show that combination is fine. Both can be fixed with analyses of outputs that already exist (CPU only). That would turn a convincing CREMA-D story into a convincing general one.

Every number below was checked against `pilots/d2-crema-d/results/`. Most numbers match exactly. Three text claims overgeneralise beyond their result files (see Major 5).

## Major Issues

**M1. The decomposition takes one asymmetric path, so "perception ≥ 85%" depends on that path.** (Sec. 4 "Perception versus combination", ll. 144–152; Fig. 2; abstract l. 36–38)
The split runs H → R → M: first the cues are swapped (keeping the human rule), then the rule is swapped. The other path (keep people's cues, swap in the *model's* combination rule) is never computed. With non-linear pooling, the two orders can give different shares. Fig. 4a already uses a symmetric split for voice vs face. The reader will ask why perception vs combination does not get the same treatment.
*Fix (CPU, existing outputs):* fit each model's own log-linear rule (w_A^m, w_V^m, b^m) on its calibrated A, V → AV answers. These fits already exist as the "model's own best rule" in `integration_*.md`. Apply it to people's A and V votes to get H′. Report the Shapley average of the two paths: perception = ½[(H−R) + (H′−M)], combination = ½[(R−M) + (H−H′)]. If the share stays ≥ 80% on the acted datasets, the headline becomes much harder to attack. One sentence plus one extra marker per bar in Fig. 2 is enough. To pay for the space, cut the uncalibrated sentence in Sec. 5.2 (ll. 211–213), which is now superseded.

**M2. On EmotionTalk the human rule does not fit people, so the ">100% perception" and "models combine better than the human rule" readings are not interpretable as stated.** (Sec. 5.2 ll. 209–211; Fig. 2 caption ll. 201–202; Fig. 4b ll. 269–272)
`summary_models_datasets.md` (row "Human rule on *human* A, V vs. human leave-one-out") shows H = −1.33 against a human leave-one-out of −1.14 on EmotionTalk. The rule loses 0.19 bits even on people's own votes. The authors' own note reads: "the cue-combination account fits controlled stimuli, not conversational ones". The calibrated combination components on EmotionTalk are large and negative (−0.24 to −0.45, `analysis_decomposition_calibrated.md`). Per emotion they nearly cancel the perception component (Qwen2.5 Sad: perception 2.83, combination −2.67; `analysis_extra_calibrated.md` §2). This means R is a poor counterfactual there. It does not mean the models are better combiners. The paper currently presents EmotionTalk as *extra* support ("exceeds the whole gap").
*Fix:* (a) Add H and the human ceiling as two reference ticks in Fig. 2, or one clause in its caption: "H matches the human ceiling on CREMA-D (−1.42 vs −1.44) but not on EmotionTalk (−1.33 vs −1.14), where the pooling rule misdescribes people". (b) Re-word the EmotionTalk claims. Say that the single-cue judgements alone, pooled by the human rule, fall 0.63–0.86 bits short of H. Say that the decomposition cannot assign the EmotionTalk gap reliably. Drop "better than the human rule would". (c) The best-own-rule analysis in M1 also gives an "optimal combiner of the model's cues" reference, R*. Then R*−M is a cleaner measure of combination inefficiency on EmotionTalk. Note that on RAVDESS, H (−1.05) is *better* than the leave-one-out ceiling (−1.21). Link this to the rater-overlap limitation (l. 347–348) in one clause. It is probably the explanation.

**M3. The fine-tuning test shows transfer from single-cue training. It does not yet tie the gain to the decomposition, and two observations point the other way.** (Sec. 5.3 ll. 284–298; Table 2)
(i) Training on AV clips adds another 0.20 bits beyond perception-only (−1.64 → −1.43/−1.44; `analysis_finetune_round2.md`). That is 2.5× the largest calibrated combination component reported for this model and dataset (0.08). With AV training, the AV-gain share also rises from 0.22 to 0.37, the human value. A reader will ask whether combination-specific learning explains part of that 0.20.
(ii) "It also doubles the audio-visual gain" (l. 297) is not specific to perception: the shuffled-target control raises the AV-gain share *more* (0.27 vs 0.22; `analysis_finetune_round3_control.md`, combination table).
*Fix (CPU, existing `ft_*_crema_test.csv`):* run the Sec. 4 decomposition on the test actors for zero-shot+calibration, perception-only (3 seeds) and all-versions. If perception-only shrinks H−R while R−M stays near zero, the causal claim and the diagnostic meet. This is the single most persuasive addition the paper could make. Also say in one clause what the extra 0.20 bits from AV training consists of. Drop or qualify the "doubles the gain" sentence. Space: Table 2 has room for one more column, "perception H−R", in place of the A column, which can move into the text.

**M4. "Human ceiling" is exceeded by a model, so it should not be called a ceiling.** (Sec. 4 ll. 130–131; Table 1; Table 2 last two rows; l. 297 "reaches the human ceiling"; l. 279 "almost at the human ceiling")
All-versions fine-tuning scores −1.43 against a "ceiling" of −1.47. Leave-one-rater-out with ~9 raters and a 10⁻³ floor is a noisy, unsmoothed estimator, so a model that learns the population distribution can beat it. Readers from the human-label-variation community will notice.
*Fix:* rename it "human reference (one rater predicted from the others)" throughout and say once why it can be exceeded. Optionally add a smoothed version (+0.5, as already used in `analysis_cue_strength.md`) to show how far the true ceiling may lie. This is a text-only change.

**M5. Number spot-check: three text claims overgeneralise beyond their result files.**
- l. 269–270 "the loss is smallest for neutral and happy expressions": on CREMA-D, happy is the *second-largest* perception loss for MiniCPM-o 2.6 (0.70) and exceeds disgust for MiniCPM-o 4.5 (0.50 vs 0.46) and Baichuan (0.51 vs 0.54 is close). The claim holds on RAVDESS. *Fix:* "smallest for neutral expressions (and happy on RAVDESS)".
- l. 271 "Only for neutral clips is the combination component comparable to the perception component": RAVDESS happy also qualifies (Qwen2.5 0.30 vs +0.27; Baichuan 0.46 vs +0.36). *Fix:* add "and RAVDESS happy", or quantify ("exceeds half of the perception component only for …").
- ll. 250–251 "at high acting intensity people's accuracy rises far more than the models'": `analysis_cue_strength.md` Check 2 only covers Qwen2.5 and MiniCPM-o 4.5. For MiniCPM-o 4.5 on AV, accuracy rises 0.07 → 0.39 (+0.32), which is slightly more than people's 0.50 → 0.80 (+0.30). *Fix:* restrict to "in the voice and face conditions", or name the two models tested. Likewise "the models remain 1.3–2.1 bits" (l. 250) covers these two models only, on uncalibrated answers. Say so, or recompute on calibrated answers (CPU). Calibrated answers would show the claim survives once over-confidence is removed.
- l. 167 "2–22%": the point estimates in `integration_*_crema.md` run 0.02–0.21. The 22% is Baichuan's upper CI. Write "2–21%".
Checked and correct: 85/97/91/98% shares and max combination 0.08; integration excess ≤0.02 (0.008/0.017/0.011); Holm 0/20; probe −1.56/−2.00/−1.47 and shuffled −2.51; Table 2 perception row (3-seed means) and shuffled/majority rows; gains 0.34–0.37; 64% "two thirds"; 10/12 face-larger; blur ratios 1.03→0.65 and 2.64→2.53; 86% vs 84% sampled read-out; ≥89% mass-filtered.

**M6. Reproducibility information is largely missing.** (whole paper; no availability statement)
For ICME's reproducibility expectations, the paper does not state: model revisions or commit hashes; the exact prompt and option-letter order (shuffled?); frames per second and resolution per model; the decoding and sampling settings for the one-word read-out; the calibration fitting procedure; probe details (PCA dimension, L2 grid; the shuffled probe selects the maximum L2 = 1, so it is regularised to the intercept, see m3); LoRA hyperparameters (r = 16, α = 32, dropout 0.05, lr 1e-4, 2 epochs, effective batch 16, bf16, ~1,270 steps, per `config_percep_s0.json`); the actor split; dataset licences; the pre-registration location; and code availability.
*Fix (~4 lines):* one compact "Reproducibility" paragraph at the end of Sec. 3. It should give model HF IDs with revisions, the LoRA config in one parenthesis, and an anonymised link to code, prompts, splits, per-clip outputs and the time-stamped pre-registration (OSF or an anonymous repo). It should also state that the dubbed conflict stimuli are derivatives of CREMA-D (ODbL) and will or will not be released. RAVDESS is CC BY-NC-SA, so note non-commercial use. EmotionTalk has its own licence, so cite its terms. For the space, merge the first Discussion paragraph (see E1).

## Minor Issues

- **m1. The pre-registration is asserted but cannot be verified.** (l. 288–289) Say when it was registered (before any training, 2026-12-06) and that the original plan (integration-aware objective, 5-fold CV) was changed before training. This is disclosed honestly in the plan, so saying it in the paper costs one clause and adds credibility.
- **m2. The shuffled-target fine-tuning control has one seed** (Table 2 "Shuffled targets (control)"; the caption implies three-seed means only for the bold row). Write "(1 seed)" in the row label. The "All" and "Majority" rows show seed-0 values (−1.82 / −1.43) and not the three-seed mean (−1.84 / −1.44). Either use means or mark "(seed 0)".
- **m3. The probe control.** (ll. 279–280) The shuffled-target probe stays at the base rates partly because validation picks the maximum L2 (1.0), which forces an intercept-only model. That shows there is no spurious signal. It does not show "probe capacity does not explain this". A more informative bound: report the probe on the encoder vs the LM (already there: vision encoder −2.12 vs LM −1.56 on AV). This contrast is the real evidence that information emerges in the LM. Re-word to "a probe on shuffled targets stays at the base rates, so the held-out gain is not an artefact of probe fitting".
- **m4. The probe is trained on AV votes, so it reads out a combined judgement.** (l. 277–282) The probe shows that the *AV* judgement is decodable. It does not show that perception, as opposed to combination, is the unused part. The A and V probes (−1.72 and −1.87 at L28 vs calibrated −2.04 and −2.01) support the perception reading more directly. Cite those numbers in one parenthesis.
- **m5. The integration discrepancy (JSD, bits) and the log-likelihood are both called "bits".** (l. 217) Write "0.02 bits JSD" and give the human floor (0.127) so the reader can judge the test's sensitivity. A 0.02 excess on a floor of 0.13 is a modest-power test. Say this, and lean on the conflict test (Fig. 3b), which is the stronger evidence.
- **m6. The conflict test** (l. 235–239): the model's AV answer is "neither cue's emotion" on 51% of pairs (`analysis_perspectives_qwen25.md`). Mention it. It strengthens the perception reading, because the human rule on the model's cues predicts 50%.
- **m7. Calibration attribution.** (l. 151) Zhao et al. (2021) proposed contextual calibration with content-free inputs. Temperature plus per-class bias fitted on held-out folds is closer to Platt or vector scaling. Write "temperature and per-emotion bias, as in vector scaling, cf. \cite{zhao2021calibrate}", or add a Guo et al. (2017) citation. Say once that calibration uses human votes from other folds, so the calibrated model is "zero-shot + supervised recalibration".
- **m8. Demographics paragraph.** (ll. 272–275) Asian n = 7 actors. Add "(7 Asian actors)" or drop the race factor.

## Editorial

- **E1.** Discussion l. 340–342: "perception-only training is a practical route, which we leave to future work". The paper *did* this in Sec. 5.3. Rewrite as "…a practical route; scaling it to single-modality corpora without AV ratings is future work". Cut the remaining sentence to recover ~2 lines.
- **E2.** Intro paragraph 3 (ll. 62–67) restates the abstract almost line by line. Compress it to two sentences (≈4 lines saved). This and E1 pay for M1–M3 and M6.
- **E3.** Abstract l. 38–39: "Linear probes recover the missing information from the model's final layer" — "missing" is undefined there. Use "Linear probes on the final layer predict people's votes almost as well as other people do."
- **E4.** Fig. 2 caption: replace "exceeds it on EmotionTalk" with the M2 wording. In Fig. 4 caption (b), say that EmotionTalk columns are grouped by an outcome-derived label.
- **E5.** Use "human reference" consistently (M4). Table 1 row label "Human ceiling" → "Human (leave-one-out)".
- **E6.** l. 82: "A causal test" — the result is an intervention on single-cue training. "An interventional test" is safer until M3 is done.
- **E7.** Conclusion "misread the individual cues, above all the face": add "on acted speech". On EmotionTalk the voice and face are even (Fig. 4a).

## Methodological Assessment

Reproducibility audit (computational / ML evaluation):

| Item | Status | Note |
|---|---|---|
| Data provenance | Partial | Datasets and subset sizes given (7,441 / 1,440 / 1,929). Why 7,441 of 7,442 CREMA-D clips? State the exclusion. |
| Licences | Missing | CREMA-D ODbL; RAVDESS CC BY-NC-SA 4.0; EmotionTalk terms; the dubbed derivatives need a statement (M6). |
| Code / data availability | Missing | No anonymised link (M6). |
| Model versions | Partial | Names only; no revisions or hashes. |
| Prompts | Missing | Prompt text, option order and system prompt not given; "published input recipe" is not enough to replicate. |
| Seeds / variance | Good for FT | 3 seeds for the main row; 1 seed for controls (m2). Zero-shot inference is deterministic (letter read-out). |
| Statistical reporting | Good | Cluster bootstrap over actors or dialogues throughout; Holm for demographics; cross-fitting for rule and calibration. Note: EmotionTalk has 4 speakers, and the bootstrap is over 84 dialogues, so its CIs understate speaker-level uncertainty. Say this in the limitations. |
| Human-reference metrics | Good, with caveats | Log-likelihood of votes, base rates, vote-matched entropies and a split-half JSD ceiling are all appropriate. The leave-one-out "ceiling" is exceeded (M4). The human rule's fit to people must be reported per dataset (M2). |
| Pre-registration | Asserted | The plan file supports it (criterion fixed before training). Deposit and cite it (m1). |
| Robustness | Good | Floor, letter mass, sampled read-out, word-ignoring prompt. Note that the sampled read-out gives a combination component of 0.12 (`analysis_decomposition_readout600_calibrated.md`), above the "at most 0.08" headline. Mention this in Sec. 5.4. |

## Falsification Test

**Pre-registered criterion:** on the 19 test actors, the perception-only adapter improves the log-likelihood of human AV votes over zero-shot and over post-hoc calibration of the AV answer, with the 95% cluster-bootstrap interval excluding 0.

**Outcome (verified):** met in all three seeds. The gain over zero-shot is +1.65 [1.52, 1.78], +1.64 [1.51, 1.77] and +1.62 [1.48, 1.75]. The gain over calibration is +0.37 [0.33, 0.40], +0.36 [0.32, 0.39] and +0.34 [0.29, 0.38]. It also beats the stricter training-free baseline (+0.26 to +0.29). The paper reports this honestly and correctly (ll. 288–291).

**Is the criterion diagnostic of the paper's thesis?** Partly. It could have failed: if single-cue training had not reached AV, the perception account would have been in trouble. So it is a genuine risky prediction, and the authors deserve credit for it. But passing it is also what one expects from generic in-domain adaptation: same actors' recording setup, sentences, label space and rater pool. And combination deficits would not stop it from passing. The shuffled control rules out label frequencies and answer format, but not domain adaptation. Two additions would make the test discriminating:
1. **Decomposition after fine-tuning (M3):** the thesis predicts that H−R shrinks and R−M stays ≈ 0. A clear prediction, CPU only.
2. **EmotionTalk transfer as an out-of-domain check** (already run): perception-only +0.18 to +0.22 AV over zero-shot, at least as good as all-versions training. Promote this from a half-sentence (l. 297) to one explicit sentence with numbers. It is the best existing answer to the domain-adaptation objection.
State in the limitations that the criterion tests transfer, and that the decomposition (not the fine-tuning) carries the "not fusion" half of the claim.

## Evidence Grading — "The audio-visual gap arises in perception, not combination"

- **CREMA-D:** Strong. Calibrated share 85–98%, combination ≤0.08 bits, integration excess ≤0.02 JSD, conflict test fits, robust to read-out and letter mass. H ≈ human reference, so the counterfactual is valid. Remaining risk: path asymmetry (M1).
- **RAVDESS:** Moderate. Shares 94–105%, but the combination form differs from people's (l. 220), and H exceeds the human reference, plausibly because of rater overlap (M2).
- **EmotionTalk:** Weak as currently framed. The human rule misfits people by 0.19 bits, and the combination components are large and negative. Downgrade the claim to "single-cue judgements are far from people's" (M2).

## Evidence Grading — "The face is the main source"

- **Acted datasets:** Strong (61–69% face in all 8 cells; probes agree: vision encoder below calibration, LM recovers). **EmotionTalk:** Even split (Baichuan voice-larger, MiniCPM-o 4.5 tied). The current text says this correctly. The conclusion (l. 354) should carry the qualifier (E7).

## Evidence Grading — "Improving perception transfers to audio-visual judgements"

- **Transfer:** Strong (pre-registered, 3 seeds, controls, OOD transfer to EmotionTalk). **"Therefore the bottleneck is perception, not fusion":** Moderate until the post-fine-tuning decomposition is reported. The 0.20 bits added by AV training needs a one-line explanation (M3).
