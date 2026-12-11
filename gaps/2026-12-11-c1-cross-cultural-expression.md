# Gap Scorecard: Do omni models recognise emotion consistently when it is expressed differently across cultures? (C1)

| Field | Value |
|---|---|
| Date | 2026-12-11 |
| Scored by | Claude (first pass, needs your review) |
| Area | MER / MLLM / cross-cultural affective computing |
| Status | scored → **refine** (data is the bottleneck; see §6) |

## 1. The gap in one sentence
People from different cultures express emotions differently (in-group advantage, "emotion dialects"), but nobody has
tested whether audio-visual foundation models recognise emotions **consistently across expresser cultures**, i.e.
whether their errors and their reliance on voice vs face change with who is expressing, relative to how people in each
culture read the same clips.

## 2. Context
- **Problem:** emotion expression is partly culture-specific: perceivers recognise their own group's expressions
  better (in-group advantage, meta-analysed for voice; mixed for posed faces), explained by "emotion dialects" in
  expression and by perceiver effects. Foundation models are trained mostly on Western/English and Chinese data.
- **What exists today:**
  - Culture benchmarks for LLMs/MLLMs, but on text, art images or music, or by the *perceiver's* culture: CuLEmo (text,
    6 languages), ArtECulture (artworks, English/Chinese/Arabic contexts), Cedar (7 languages), GlobalMood (music).
  - One cross-ethnic test of MLLMs on faces: Reading the Mind in the Eyes with White/Black/Korean face versions
    (Sci. Rep. 2026); static eye regions only, reports high accuracy across versions.
  - Bias work on facial expression recognition by race (classifiers, GPT-4o-mini) and gender bias in speech-LLM emotion
    recognition (ERM-MinMaxGAP, Interspeech 2026).
  - Human data across expresser cultures: SEWA (audio-visual, spontaneous, 6 cultures, continuous valence/arousal);
    Hume vocal bursts (5 countries) and facial expressions (6 countries), with raters from each country; Dutch-Chinese
    posed and spontaneous facial expressions rated by Dutch and Chinese perceivers; VENEC (vocal, several cultures);
    a 5-culture English-dialect speech emotion set (PLOS ONE 2022).
- **What is missing:** an evaluation of **audio-visual** foundation models where the **expresser's culture** varies under
  a comparable protocol, with each culture's own human judgements as the reference, and a look at **which cue** (voice,
  face, words) carries the culture effect for people vs models.
- **Why it matters:** global deployment of emotion-aware assistants; fairness; a scientific test of whether models
  learned culture-general or culture-specific expression patterns. Links to D2: our cue-combination toolkit applies directly.

## 3. Search log (evidence for novelty)
| Date | Where | Query |
|---|---|---|
| 2026-12-11 | web (arXiv, Nature, PLOS, ResearchGate) | cross-cultural multimodal emotion recognition LLMs expressers different cultures benchmark 2025 2026 |
| 2026-12-11 | web | audio-visual emotion database actors multiple cultures same protocol cross-cultural recognition dataset |
| 2026-12-11 | web | speech LLM omni model emotion recognition across languages cultures bias multilingual 2026 |
| 2026-12-11 | web | multicultural audiovisual emotion expression dataset several countries rated by perceivers from each culture in-group advantage |
| 2026-12-11 | web | in-group advantage emotion recognition AI models expresser ethnicity culture multimodal LLM |
| 2026-12-11 | web | VENEC / Hume cross-cultural vocal and facial datasets |

Not yet searched: ACL Anthology, ICASSP/Interspeech 2025–26 proceedings, ACII 2025, IEEE TAC directly. Needed before a novelty score of 4 is final.

**Closest papers:**

| Paper | What it does | Why it does not already fill the gap |
|---|---|---|
| Evaluation of cross-ethnic emotion recognition in MLLMs with RMET (Sci. Rep. 2026) | GPT-4/4o, Claude 3 on eye images of three ethnicities | Static eyes, posed test items, no voice, no human same-culture reference distributions |
| ArtECulture (arXiv 2608.03358) | Culture-conditioned emotion in artworks, 16 MLLMs | Artworks and perceiver culture, not human expressers |
| CuLEmo (arXiv 2503.10688) / Cedar | Text / multilingual emotion understanding by culture | Text or language, not audio-visual expression |
| ERM-MinMaxGAP (Interspeech 2026) | Gender bias in multilingual speech-LLM emotion recognition | Gender, speech only, no culture of expresser |
| Towards Intercultural Affect Recognition (SEWA, arXiv 2208.00344) | Trained AV models across six cultures | Pre-foundation-model, dimensional affect, no comparison with each culture's perceivers |

## 4. Scores

| # | Criterion | Weight | Score (1–5) | Weighted | Justification / evidence |
|---|---|---|---|---|---|
| 1 | Gap is real (novelty) | 20 | 4 | 80 | No audio-visual foundation-model study varying expresser culture found (§3); provisional until ACL/ICASSP/ACII are checked |
| 2 | Significance | 20 | 4 | 80 | Western-centric bias is a stated limitation in ArtECulture/CuLEmo-type work; fairness of emotion AI is an open concern |
| 3 | Technical insight | 15 | 3 | 45 | As an evaluation it is "test models on more groups"; becomes 4 if it separates expression differences (encoder effects) from model bias via per-culture human references and the D2 cue analysis |
| 4 | Evaluability | 15 | 2 | 30 | **The bottleneck.** Needs comparable stimuli from several cultures with each culture's ratings; candidates have dimensional labels (SEWA), restrictive licences (Hume), or face/voice only; mixing separate national corpora confounds culture with protocol |
| 5 | Timeliness / scoop risk | 10 | 4 | 40 | Culture + LLM emotion is rising (2025–26 benchmarks) but none on AV expressers |
| 6 | Pilot speed | 10 | 4 | 40 | A same-protocol expresser-group pilot ran in a day on existing results (CREMA-D, `analysis_expresser.md`) |
| 7 | Feasibility | 10 | 3 | 30 | Open models and our pipeline ready; data access is uncertain |
| | **Total** | **100** | | **345** | |

**Final score = 3.45** → **Refine.** The idea is strong; the evaluation data decides whether it can be pursued.

## 5. Pilot already run
`pilots/d2-crema-d/results/analysis_expresser.md` (CREMA-D, US actors of different race/ethnicity, same raters):
no race effect on the model-human gap; models closer to people for Hispanic actors and further for older actors'
faces (exploratory). Within one culture, expresser ethnicity is not where models fail.

## 6. Data check: done 2026-12-11 → see [2026-12-11-c1-data-check.md](2026-12-11-c1-data-check.md)
Result: no accessible AV dataset with several expresser cultures and raters from each; recommended path O1 (existing per-modality data) + O2 (access requests), then decide on O3 (cross-rating study).

### Original candidate list
For each candidate: access terms, modalities, label type, whether each culture's own raters judged the clips, and
whether voice-only / face-only ratings exist.
1. **Hume vocal bursts (5 countries) and facial expressions (6 countries):** large, raters in each country; check licence.
2. **Dutch-Chinese posed + spontaneous facial expressions (UvA):** both cultures as expressers and perceivers; check if stimuli and ratings are shared.
3. **SEWA (6 cultures, AV):** available for research; continuous valence/arousal, not categories; within-culture raters only.
4. **VENEC and the 5-culture English-dialect speech set:** vocal only; check access.
5. **Fallback design:** several national acted AV corpora (CREMA-D/RAVDESS US, CHEAVD/EmotionTalk Chinese, others) with a
   common label set, judged by one model set; protocol differences are a confound, so this supports only a weak claim.
