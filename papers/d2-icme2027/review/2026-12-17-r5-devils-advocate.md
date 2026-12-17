# Devil's Advocate Review: "Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Perception in Omni-Modal Models" (ICME 2027, v16)

Reviewer R5, Devil's Advocate. I reviewed independently and did not read any other file in `review/`.
Files read: `main.tex`; the results under `pilots/d2-crema-d/results/` (`analysis_decomposition*.md`,
`analysis_decomposition_flex.md`, `analysis_decomposition_robust.md`, `analysis_extra_calibrated.md`,
`analysis_round4_probes.md`, `analysis_round4_conflict.md`, `analysis_choice_vs_certainty*.md`, `analysis_tier0.md`,
`summary_models_datasets.md`, `finetune/analysis_p1g.md`, `finetune/analysis_finetune_decomp.md`,
`finetune/analysis_finetune_round3_control.md`); the code `src/analyze_decomposition.py`, `src/analyze_extra.py`;
the pre-registration `pilots/2026-12-16-d2-round4-preregistration.md`; and the git history of `main.tex`.
I also ran one read-only check: calibrated single-cue log-likelihoods per condition, computed with the authors' own
`calibrate_crossfit` (script in my scratchpad; numbers are quoted in M1 below).

## Devil's Advocate Review

### What the paper does well (brief)
Scoring models against per-condition human vote distributions, in one unit (bits per vote), is a good idea. The
authors have run real robustness work: both orders of the split, a Shapley average, vote-matched inputs, three
combiners, a shuffled-target probe control, a shuffled-label fine-tuning control and a pre-registered direction test.
They also report two pre-registered failures openly (P1c blur, and the MiniCPM-o 4.5 conflict exception).

### Strongest Counter-Argument
The headline "the gap is mainly perception, concentrated in the face" is close to true by construction, and the
evidence that would show where it stops holding was removed. "Perception" covers everything from the encoder to the
emitted letter (l. 66–68). So any deficit that is shared by all conditions counts as perception: the letter read-out,
the mapping from emotion to label, the model's mismatch with how this particular crowd uses labels. The authors' own probes say
that this shared read-out is where the failure lies (l. 355–356). The "combination gap" is measured against a human
rule applied to inputs it was never fitted to. Its sign changes with analyst choices: from −0.57 to −1.53 bits on raw
answers, −0.19 to −0.44 on vote-matched inputs, and +0.00 to +0.55 after calibration with a flexible combiner. So "perception
share" mostly tracks how badly a human-fitted rule handles model outputs. "Mostly the face" follows from people's
1.5× face weight. Baichuan-Omni-1.5 is no better than the base rates on CREMA-D voice-only clips, yet 61% of its
perception gap is assigned to the face. The causal leg rests on one model and one dataset, and on one seed for the reverse adapter. The single-cue
adapters' gain does not survive on a second dataset once calibration is accounted for (EmotionTalk: −0.03 to +0.05 bits).
EmotionTalk was in the pre-registration ("4 models x 3 datasets"). There, the probe test fails 0/4. The face share is
about 50% for two models. The human rule does not even describe people. That dataset was dropped about an hour after
the probe results were committed, and the paper does not mention it. A sceptic concludes that the paper shows this:
on posed, lexically neutral clips, open Qwen-based models are poorly calibrated to crowd votes in every condition, and
a human-fitted log-linear rule cannot fix that. The paper does not show that perception, rather than read-out or
fusion, is the bottleneck of audio-visual emotion judgement in general.

### Issue List

#### CRITICAL
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| C1 | Evidence integrity / selective reporting | A pre-registered dataset (EmotionTalk) was silently removed after results came in, while the paper keeps the "pre-registered" label and claims generality. The round-4 pre-registration covers EmotionTalk explicitly (tier 0 "4 models x 3 datasets", probes on EmotionTalk) and promises to report "whichever way it falls". The probe results showing EmotionTalk P1d "not met" 0/4 were committed at 00:58 on 2026-12-17. v16 "drop EmotionTalk" followed at 01:54 the same night; the project log says "at the author's request (no acted/conversational framing)". The paper never mentions EmotionTalk, and on that dataset several headline claims fail. (a) The face share is 46–50% for MiniCPM-o 4.5 and Baichuan-Omni-1.5, not "two thirds … for every model and dataset". (b) The single-cue adapters give −0.03 to +0.05 bits over calibrated zero-shot (no transfer beyond calibration); v15 reported this, v16 deleted it. (c) The path-2 perception gap is ≤0 for two models, so the split depends on its order. (d) The human pooling rule does not describe people there (−1.33 vs −1.14 bits for one rater predicting another). (e) Qwen2.5-Omni's weighting is voice-heavy (face/voice 0.61 vs 0.93 for people). Note: the Shapley perception share on EmotionTalk (70–141%) still favours perception, so the removal does not overturn the headline share. It hides the boundary conditions of the face claim, of the causal transfer, of the probe claim and of contribution (4) ("applies to … any dataset"). Fix: restore EmotionTalk as a scoped boundary result (a short paragraph plus one table row), or state the exclusion, when and why it was decided, and the EmotionTalk outcomes for each pre-registered prediction. Drop "any dataset" from contribution (4). | text: pre-registration "Tier 0 (CPU): combination on natural clips, 4 models x 3 datasets" and "the paper reports the outcome whichever way it falls"; log.md "EmotionTalk removed from the paper at the author's request"; v15 main.tex l. 374 "On EmotionTalk, the single-cue adapters are no better than calibrated zero-shot answers." | 4 (files, git timestamps and numbers checked directly; whether the intent was selective is not knowable) | Norm: a pre-registered study reports every pre-registered cell or justifies any exclusion. This norm is standard for pre-registration. | The exclusion is not a matter of judgement about scope. The pre-registration names the dataset, and the paper calls its tests "pre-registered" (l. 91, 352). |

#### MAJOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | Construct validity: "mostly the face" | The voice/face split runs the perception gap through the human rule, which gives the face 1.5× the weight of the voice. So face errors are amplified, and the face share partly restates that people rely on faces. Calibrated single-cue fits (authors' `calibrate_crossfit`; my run): Baichuan-Omni-1.5 CREMA-D voice −2.27 equals the base rate −2.27, so it recovers 0% of the voice information people use, against 56% for the face. Yet 61% of its perception gap is "face". Qwen2.5-Omni on CREMA-D recovers 41% of people's voice information and 56% of their face information, so its face is read relatively better. On RAVDESS, Baichuan-Omni-1.5's voice fit (−2.94, base −2.97) is worse than its face fit (−2.57). Fix: report each cue's fraction of the human information (over the base rates) recovered per condition, and redo the split with equal or model-own weights. If the face share survives, keep the claim; otherwise rephrase it to "errors on the face cost more because people rely on the face". | text: l. 254–255 "About two thirds come from the face (61--69\%), for every model and dataset." | 4 (numbers reproduced from authors' code; amplification argument is arithmetic) | | |
| M2 | Logical coherence: "perception" near-tautological | "Perception" is defined as the whole path from cue to answer (l. 66–68), so a read-out or label-mapping deficit shared by A, V and AV is booked as "perception". The probes put the failure "after encoding, in how the language model reads out" (l. 355–356), which is a deficit common to all conditions. The contrast "better single-cue perception or better fusion" (l. 62) then becomes a false dichotomy: the remedy the data point to is read-out alignment to human vote distributions. Fix: rename the term (e.g. "single-cue judgement gap"). Add an analysis that separates the shared read-out from cue-specific errors, e.g. decompose with probe outputs in place of answers. If the perception share collapses when probe read-outs replace answers, the bottleneck is read-out. Temper the abstract's "limited mainly by perception". | text: l. 66–67 "By \emph{perception} we mean the whole path from one cue to the model's judgement of it, from the encoder to the answer" | 4 | | |
| M3 | Identification of the decomposition | The split is not stable enough to support "69–100%" as an identified share. The combination term changes sign with analyst choices: raw −0.57 to −1.53 bits (raw perception share 114–168%, `analysis_decomposition.md`); vote-matched −0.19 to −0.44; calibrated log-linear Shapley +0.00 to +0.22; MLP combiner up to +0.55. Unreported path-2 shares go down to 68% (Baichuan-Omni-1.5 CREMA-D 0.44/0.65) and 77% (RAVDESS). Calibration is asymmetric: M gets temperature and per-emotion bias fitted directly on AV human votes, while R reaches the AV target only through a fixed human rule fitted to smoothed human inputs. H−R therefore partly measures how well that rule handles model-shaped inputs. "Perception > combination" survives every variant, but the precise range and the sign of the fusion deficit do not. Fix: report all variants in one table (raw, calibrated, vote-matched, path 1, path 2, three combiners). State the claim as "perception larger in every variant" rather than a range. Add a rule refitted on model-like inputs (e.g. human A/V votes degraded to the model's reliability) as a check on rule mis-specification. | table: analysis_decomposition_robust.md, path-2 perception column (Baichuan-Omni-1.5 CREMA-D 0.44 of 0.65; RAVDESS 1.31 of 1.70) and vote-matched combination −0.19 to −0.44 | 4 | | |
| M4 | Causal inference: direction of transfer | (i) One model, one dataset; the reverse adapter has one seed, and its A-ratio interval reaches 0.32, above the pre-registered "directional" threshold of 0.25. (ii) The inference "if single-cue training merely adapted the model to CREMA-D, training on AV clips should help single-cue judgements just as much" (l. 370–371) is a non sequitur: dataset adaptation can be specific to the input format. (iii) Alternative: the single-cue adapter sees two input formats and learns a format-general read-out, while the AV-only adapter sees one and overfits to it. That explanation predicts the same asymmetry without any perception/fusion distinction. (iv) The AV-only adapter alone reaches the human reference (−1.45 vs −1.47) and beats the single-cue adapters on AV (−1.64). (v) The only out-of-domain test (EmotionTalk) shows no gain over calibrated zero-shot, which fits calibration-like dataset adaptation. Fix: add seeds 1–2 for AV-only; add A-only and V-only adapters (does one format transfer to the other?); add an AV+A adapter; report the EmotionTalk transfer; soften "causally" to "on Qwen2.5-Omni/CREMA-D". | table: finetune/analysis_p1g.md "reverse A: AV-only adapter on A / single-cue adapters on A, 0.18 [0.03, 0.32]" | 4 | | |
| M5 | Internal consistency: "human-like weighting" | The paper says models "weigh voice against face as people would" (l. 72, 90, 327–328). Its own weight estimate says they do not: face/voice ratio 1.1–1.2 vs 1.5 for people (l. 317). For Qwen2.5-Omni on CREMA-D the model − human difference is −0.42 [−0.51, −0.33] (`integration_qwen_crema.md`). The supporting conflict test compares aggregate face-win shares, which a range of weightings could reproduce, and it has no test of power (would equal weights, or the model's own weights, also fall within 0.06?). Fix: say "the human rule predicts their choices given their cues, although their fitted weights favour the face less", and report the face-win prediction under equal weights and under the model's own fitted weights as discriminating baselines. | text: l. 317 "although the models rely less on the face (face-to-voice weight ratio 1.1--1.2, against 1.5 for people)" | 4 | | |
| M6 | Pre-registration reporting: conflict test | The pre-registration note says the CREMA-D conflict results for three models "existed before this file was written … They are therefore not tests of P1a/P1b". The only new CREMA-D test (MiniCPM-o 4.5) failed (0.125 > 0.06). The paper reports "three of four on CREMA-D" without saying that those three were not pre-registered tests, which overstates the confirmatory evidence. Fix: say that on CREMA-D the one confirmatory test failed and the other three are exploratory. | text: pre-registration "They are therefore not tests of P1a/P1b. The new tests are MiniCPM-o 4.5 on CREMA-D and all four models on RAVDESS." | 5 | | |
| M7 | Probe claim: label priors / read-out capacity | The probe (a 256-dimensional linear map) is fitted on in-dataset human votes and compared with a calibration that has only a temperature and one bias per emotion. Any linear map can learn the dataset's rater confusion structure (e.g. CREMA-D raters' use of "Neutral"). A 7-parameter calibration cannot. The comparison is therefore confounded with dataset-specific label priors. On EmotionTalk, where training data are small and speakers shift, the probes lose to calibration in 4/4 cells. The shuffled-target control rules out memorisation, not prior learning. Fix: add a baseline that fits a full linear map (6×6/8×8 plus bias) on the model's own output log-probabilities. If the final-layer probe does not beat it clearly, "information present but unused" reduces to "the answer distribution is mis-mapped". | table: analysis_round4_probes.md, EmotionTalk rows Δ −0.15 to −0.22 "not met" | 3 (argument; the decisive baseline has not been run) | | |
| M8 | Generalisation / omitted limitations | Both remaining datasets are posed, by actors, with lexically neutral or fixed sentences. v15 listed "Two of the three datasets are acted with neutral sentences" as a limitation. v16 removed it, so the current limitations (l. 420–422) do not mention posed stimuli at all. The abstract and conclusion generalise to "human-like audio-visual emotion judgement". The one non-posed dataset run (EmotionTalk) shows that the human rule fits people poorly there, so the framework's premise (AV ≈ a log-linear pool of A and V) is specific to the stimuli. Fix: add posed stimuli and Qwen-family language models to the limitations; scope the abstract and conclusion to "posed English audio-visual clips"; drop "any dataset" from contribution (4), or condition it on the rule describing people. | text: l. 420 "Our conclusions are limited in three ways." (no mention of posed/acted stimuli; compare v15 "Two of the three datasets are acted with neutral sentences") | 5 | | |
| M9 | Practical significance ("so what") | The practical remedy rests on the claim that single-cue votes are "far easier to collect" (abstract, l. 410–411), with no evidence. Single-cue votes need two rating conditions per clip, so arguably more effort than one AV condition. Per the authors' own Table 3, AV-only training (−1.45) beats single-cue training (−1.64) and matches people. For an ICME audience the actionable conclusion would be "train on AV vote distributions". Fix: remove "far easier", or support it with a cost argument (e.g. reuse of existing unimodal corpora with vote distributions). Frame the single-cue result as a mechanistic test, not as the recommended remedy. | text: abstract "single-cue human votes, far easier to collect, offer a practical remedy" | 4 | | |

#### MINOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence |
|---|-----------|-------------------|-----------------|------------|
| m1 | Internal consistency | The limitations say probing was tested on one model; Sec. 5.4 reports probes on all four models and both datasets. | text: l. 420–421 "fine-tuning and probing were tested on one of them" | 5 |
| m2 | Forking paths | Fig. 3 and the "gain lost in the single-cue answers" claim use raw answers (l. 302); the decomposition and the "weaker integration" claim use calibrated answers. On raw answers the combination gap is strongly negative. State why each analysis uses raw or calibrated answers, and give the other version in a footnote. | text: l. 302 "Fig.~\ref{fig:tests} uses the models' raw answers on CREMA-D." | 4 |
| m3 | Mechanism | "Weaker integration" is measured against a rule fitted to human-reliability inputs. After calibration, any imperfect predictor is pushed towards higher entropy, so "less certain than the rule predicts" may be partly a calibration effect. Report the entropy gap with the model's own refitted rule. | text: l. 334–335 "the \AV\ answer of every model on every dataset is less certain than the human pooling rule predicts" | 3 |
| m4 | Encoder probe | Mean-pooling vision-encoder features over frames discards temporal information, so "not decodable from the encoder" is a weak basis for "the failure lies … after encoding". P1f was exploratory, so label it that way. | text: l. 354–355 "face-only votes are not decodable beyond the calibrated answer from mean-pooled vision-encoder features" | 4 |
| m5 | Reporting | The pre-registered tier-0 outcomes (P0a 9/12, P0b) are not reported. Their 12 cells include EmotionTalk. | absence: Sec. 5.3 — expected P0a/P0b outcome statement; checked main.tex Sec. 5.3, Table captions, analysis_tier0.md | 4 |

### Ignored Alternative Explanations/Paths
1. **Read-out/label-mapping account.** The models encode the cues adequately, but their answer layer maps them to
   this crowd's labels poorly in every condition. This explains the probe gains, the large calibration gains and the
   lack of out-of-domain fine-tuning transfer as well as the "perception" account does, without any claim about the
   cues themselves.
2. **Rule mis-specification account.** The perception share is large because a rule fitted to smoothed 10-vote human
   distributions behaves badly on model-shaped distributions. The sign changes of the combination term across raw,
   calibrated and vote-matched inputs point to this.
3. **Reliance account of "the face".** Face errors cost more because people rely on the face more. This is not
   evidence that models misread faces more than voices (M1).
4. **Format-diversity account of transfer.** Training on two input formats generalises to a third; training on one
   does not (M4).
5. **Stimulus account.** With posed, lexically neutral clips, AV judgement is close to a pool of A and V. In
   conversation it is not (EmotionTalk), so the diagnosis may describe the datasets rather than omni-modal models.

### Missing Stakeholder Perspectives
- **Practitioners building MER systems.** They need to know whether to collect single-cue or AV votes. The paper's
  own numbers favour AV votes, and no annotation-cost comparison is given.
- **Non-Western and conversational data.** The only non-English, non-posed dataset was dropped. Rater populations and
  display rules differ across cultures, so the human rule is population-specific (acknowledged only for RAVDESS rater
  overlap).
- **Closed frontier models.** GPT-4o- and Gemini-class omni models are excluded, since letter probabilities are not
  available. A sampled-answer variant exists (l. 294) and could extend the study.
- **Affective-science readers.** For them, "perception" means sensory encoding, which conflicts with the paper's
  definition (M2).

### Unexamined Premise
The paper assumes that people's AV judgement is a pool of their own A and V judgements, so that "combination" is a
well-defined stage to compare with. Population-level votes from different raters, on posed clips, support this
(−1.42 vs −1.44). The premise fails on the conversational dataset the authors also ran (−1.33 vs −1.14), and the
paper does not state that the whole decomposition depends on it.

### Observations (Non-Defects)
- The headline survives an adversarial reading in one respect: on every variant I checked, including the omitted
  EmotionTalk (Shapley 70–141%), the perception term exceeds the combination term. The defects are about what
  "perception" means, how precise the range is, and how general the result is. None of them reverses the sign.
- Calibration does not manufacture the perception share; it lowers it (raw shares 114–168%). The concern is the
  combination term, not inflation of perception.
- Reporting the P1c failure, the MiniCPM-o 4.5 conflict exception and the 0.32 upper bound of the reverse-transfer interval is commendable.
- The amendment to P1g was made before results and corrected a bias in favour of the authors' claim. That is good
  practice.
- The demographic null (0/20 after Holm) is well handled, and the human reference H is shown next to each group.
