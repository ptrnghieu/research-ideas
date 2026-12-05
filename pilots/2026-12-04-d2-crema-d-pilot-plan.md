# Pilot plan: Do audio-visual MLLMs disagree like humans? (D2, first pilot on CREMA-D)

| Field | Value |
|---|---|
| Date | 2026-12-04 |
| Gap scorecard | [D2](../gaps/2026-12-04-d2-modality-conditioned-disagreement.md) (absorbs parts of D3 and D5) |
| Status | **draft v2: needs your review** (see "Decisions for you" at the end) |
| Rough time | 1–2 weeks |
| Compute | Kaggle (7B model) or Vast.ai (larger models) |

## 1. Question in plain words
Humans rated each CREMA-D clip three ways: **voice only**, **face only** and **voice + face**.
For each clip we know how the votes were spread (e.g. 6 × Angry, 3 × Disgust, 1 × Neutral).

We give an omni MLLM the **same three versions** of each clip and read off its own spread
over the same 6 emotions. Then we ask:

1. **Does the model become more sure in the same places humans do?** (e.g. less unsure when the face is added)
2. **Is the model unsure about the same clips humans are unsure about?**
3. **When it has both voice and face, does the model lean on the same cue as humans?**
   (This is where D3, "which modality does the model rely on", gets a human reference point.)

## 2. Facts checked today

### CREMA-D (main dataset): confirmed
- **Licence:** Open Database License (ODbL) + Database Contents License. The authors ask users
  to fill in a short access form (link in the CREMA-D README).
- **Size:** 7,442 clips, 91 actors, 12 fixed sentences, 6 emotions (Anger, Disgust, Fear,
  Happy, Neutral, Sad), 4 intensity levels.
- **Per-rater labels are public:** `finishedResponses.csv` has one row per rating, with rater
  id, clip, mode (1 = voice only, 2 = face only, 3 = audio-visual), chosen emotion and intensity.
- **Media:** `.flv` video (used for face-only and audio-visual), `.mp3` (voice only) and `.wav`.
  Full repository about 7.5 GB through git-lfs (also mirrored on GitLab). We can pull only the
  files we need.

**Numbers I computed from `finishedResponses.csv` (219,688 ratings, 2,443 raters):**

| Mode | Raters per clip (median) | Average vote entropy (bits) | Clips with entropy > 1 bit | Agreement with the acted emotion |
|---|---|---|---|---|
| Voice only (A) | 10 | 1.24 | 64% | 39% |
| Face only (V) | 10 | 1.03 | 49% | 57% |
| Voice + face (AV) | 10 | 0.95 | 42% | 63% |

- 7,430 of 7,442 clips have at least 7 ratings in **every** mode.
- **Humans lean on the face:** the voice+face spread is closer to the face-only spread
  than to the voice-only spread on **64% of clips** (mean Jensen–Shannon divergence 0.155 vs. 0.262).

### How noisy are the human labels? (important for design)
With only ~10 raters per clip, the human spread itself is noisy. I split each clip's raters
into two random halves and compared them:

| Mode | JSD between the two halves | Entropy correlation between halves (Spearman) |
|---|---|---|
| A | 0.230 | 0.29 |
| V | 0.193 | 0.45 |
| AV | 0.171 | 0.42 |

**What this means:** per-clip comparisons are noisy. So the pilot must:
- compare the model with a **human noise ceiling** (how well one group of humans predicts
  another), not with a perfect score;
- put most weight on **averaged** results (per mode, per emotion, per intensity level), which are stable.

### Noise and confidence intervals (checked 2026-12-04)
**Per clip, the noise is huge.** With ~10 raters, the 95% interval for the share choosing the
top emotion is wide:

| Top-emotion share | 95% interval (Wilson, n = 10) |
|---|---|
| 50% | 24% – 76% |
| 70% | 40% – 89% |
| 90% | 60% – 98% |

A clip's vote entropy has a typical uncertainty of about ±0.28 bits (bootstrap SD, voice only).
**So we make no claims about single clips.**

**Averaged over clips, intervals are small.** 95% intervals from a two-level bootstrap
(resample clips, then resample raters within each clip):

| Measure (humans) | 600 clips | All 7,442 clips |
|---|---|---|
| Mean entropy, voice only | ±0.04 bits | ±0.01 bits |
| Mean entropy, voice + face | ±0.04 bits | ±0.01 bits |
| Entropy drop when the face is added (A → AV) | 0.21 – 0.32 bits | 0.24 – 0.27 bits |
| Share of clips where AV votes are closer to V than to A | 57% – 64% | 60% – 62% |

The effects we care about (e.g. the ~0.26-bit drop when the face is added) are far larger than
these intervals, so model–human differences of this size are detectable.

**Small-sample bias:** entropy computed directly from 10 votes is biased **downwards** (the
resampled means above are lower than the plain means in the first table). Handled in §3.

### EmotionTalk (second dataset, later): partly confirmed
- Licence **CC BY-NC-SA 4.0** (non-commercial; fine for academic work). Hosted on Hugging Face
  (`BAAI/Emotiontalk`) behind an access gate (auto-approval, needs a logged-in account).
- Separate labels for text, audio, silent video and multimodal; **5 annotators** each, plus a
  confidence score (0.1–0.9) per annotation.
- **Not yet confirmed:** whether the released files keep each annotator's label or only the
  final label. The paper's data table suggests the per-annotator fields are included, but I
  could not open the files without logging in.
- Note: EmotionTalk has meaningful text (dialogue), so it adds a **text** condition that CREMA-D
  lacks. That makes it the place to study text dominance later.

## 3. Pilot design

### Data
- **Clips:** **all 7,442 CREMA-D clips** (the 12 clips with fewer than 7 ratings in some mode
  are kept, but flagged in a sensitivity check). Each clip in 3 modes → **22,326 model inputs
  per model** for the main read-out. Using all clips makes the intervals about 3.5× narrower
  than with 600.
- **Subset for the costlier read-outs:** 600 clips, stratified by emotion × intensity level and
  balanced over actors and sentences (sampling and stated probabilities; see below).
- **Modes, built exactly as humans saw them:**
  - A: the `.mp3` audio only.
  - V: the video with the audio track removed (ffmpeg).
  - AV: the original video with audio.
- **No transcript** is given (humans didn't get one). The words are nearly neutral by design.

### Models (verify the newest versions at the start)
| Model | Size | Where | Why |
|---|---|---|---|
| Qwen2.5-Omni-7B | 7B | Kaggle T4 ×2 (fp16 or 4-bit) or Vast.ai | Open, popular, token probabilities easy to read |
| Qwen3-Omni-30B-A3B | 30B MoE | Vast.ai (A100/H100 80 GB) | Stronger, newer omni model |
| MiniCPM-o 2.6 | 8B | Kaggle or Vast.ai | Different model family, as a check |

Start with Qwen2.5-Omni-7B only; add the others once the code works.

### Getting a probability spread from the model (3 ways, compared)
1. **Token probabilities (main, all clips):** a fixed multiple-choice prompt (A–F = the 6
   emotions); read the softmax over the 6 option letters. Shuffle the option order across a
   few prompts to remove letter bias. One forward pass per input, so cheap.
2. **Sampling (600-clip subset):** ask 20 times at temperature 1.0 and count the answers.
3. **Stated probabilities (600-clip subset):** ask the model to write a probability for each emotion.

### Measures (all computed separately for A, V and AV, and only as averages over clips)
| Question | Measure | Compared against |
|---|---|---|
| **How well does the model predict the actual human votes? (main measure)** | Mean log-likelihood of each clip's observed human votes under the model's spread (a proper scoring rule) | A leave-one-rater-out human predictor and a per-mode "average spread" baseline. Noise lowers every score equally, so it doesn't bias comparisons between models or modes |
| Does the model match the human spread? | JSD (model ↔ human) | Human split-half JSD (noise ceiling) |
| Unsure on the same clips? | Spearman correlation of model entropy vs. human entropy | Human split-half correlation (corrected to full rater count) |
| Unsure in the same *conditions*? | Mean entropy per mode: does it fall A → V → AV like humans (1.24 → 1.03 → 0.95)? | Human ordering |
| Does adding the face help the model like it helps humans? | Per-clip entropy drop from A to AV, model vs. human | — |
| Same cue reliance? | Share of clips where the AV spread is closer to V than to A | Humans: 64% |
| Calibration | ECE against the human majority label | — |

### Handling the noise (rules for all analyses)
1. **No per-clip claims.** Report averages by mode, emotion, intensity level, actor group and sentence.
2. **Matched sampling:** for each clip, draw the same number of "votes" from the model's spread
   as the clip has human raters (usually 10), and compute every vote-based measure on those.
   Both sides then carry the same sampling noise and the same small-sample bias. Repeat 100×.
3. **Bias-corrected entropy:** also report the Miller–Madow corrected entropy, as a check that
   conclusions don't depend on the correction.
4. **Noise ceilings:** human split-half values, with correlations corrected to the full rater
   count (Spearman–Brown).
5. **Confidence intervals:** 95% intervals from the same two-level bootstrap (clips, then raters
   within clips) for every reported number and for every model–human difference.
6. **Multiple comparisons:** the go/no-go tests in §4 are fixed in advance; all other breakdowns
   are reported as exploratory.

### Analysis split
Break results down by emotion, intensity level, actor sex/age (`VideoDemographics.csv`) and
sentence. Intensity level matters most: humans should be most divided on **low**-intensity clips.

## 4. What counts as a result (decided before running)
"Clearly" means: the 95% bootstrap interval of the model–human difference excludes zero.

- **Gap confirmed (go on to the full study)** if *any* of these hold for the main model:
  - the model's (matched-sampling) entropy does **not** follow the human order A > V > AV; or
  - the model's entropy drop from A to AV is clearly smaller or larger than the human drop; or
  - model–human JSD is clearly above the human noise ceiling in one mode but not the others; or
  - cue reliance differs clearly from humans (human value: 60–62% "closer to face" over all clips).
- **Gap weak (stop or rethink)** if the model stays within the human noise ceiling in all three modes
  for all read-out methods.
- **Either way** we learn which read-out method gives usable spreads, which the full study needs.

## 5. Steps
| # | Step | Where | Time |
|---|---|---|---|
| 1 | Fill in the CREMA-D access form; download the CSVs and all media (git-lfs, ~7.5 GB) | Local/Kaggle | 0.5 day |
| 2 | Human side: per-clip spreads per mode, noise ceilings, bootstrap intervals, 600-clip subset (CSV only, done in part today) | Notebook, CPU | 0.5 day |
| 3 | Build A/V/AV inputs with ffmpeg; check a few by hand | Notebook | 0.5 day |
| 4 | Run Qwen2.5-Omni-7B, token-probability method, 50 clips; check outputs make sense | Kaggle | 1 day |
| 5 | Token probabilities on all 7,442 clips × 3 modes; sampling and stated probabilities on the 600-clip subset | Kaggle / Vast.ai | 1–2 days |
| 6 | Measures, plots, go/no-go decision written into the gap scorecard | Notebook, CPU | 1–2 days |
| 7 | (If go) add Qwen3-Omni and MiniCPM-o; then EmotionTalk | Vast.ai | 1 week |

## 6. Risks
- **Noisy human labels** (~10 per clip per mode; see §2). Handled by: no per-clip claims, all
  clips, a proper scoring rule, matched sampling, bias-corrected entropy, noise ceilings and
  two-level bootstrap intervals.
- **Letter/position bias** in multiple-choice read-out. Handled by shuffling options.
- **Model may see a video differently** (frame rate, number of frames). Fix and report the
  frame sampling; try 2 settings on a small subset.
- **Acted data:** CREMA-D is acted, so results may not carry over to spontaneous speech.
  EmotionTalk (also acted, but conversational) and later MSP-Podcast-type data help here.
- **Scoop risk:** groups behind VoxEmo / AmbER2 / MoLD could extend to audio-visual. Move fast.

## 7. Decisions for you
1. **Compute for the first run:** Kaggle (free, slower, 7B only) or Vast.ai from the start?
2. **CREMA-D access form:** it asks for your details, so you should fill it in yourself.
3. **EmotionTalk:** do you want to request Hugging Face access now so I can check the
   per-annotator labels early? (Needs your Hugging Face account.)
4. **Scope:** start with Qwen2.5-Omni-7B only (my suggestion), or run all three models at once?

## Revision history
- 2026-12-04: v1 drafted.
- 2026-12-04: v2: added noise and CI analysis; switched to all 7,442 clips; added log-likelihood as the main measure, matched sampling, Miller–Madow entropy and two-level bootstrap intervals; tightened go/no-go rules.
- 2026-12-04: smoke run (50 clips, Qwen2.5-Omni-7B, Kaggle T4 ×2) done; go criteria met on 3 of 4 rules. Results: [analysis_smoke50.md](d2-crema-d/results/analysis_smoke50.md).
- 2026-12-04: control run (cue prompt, no-Neutral, text only, content-free calibration): the Neutral bias is partly words and partly prior, but the gap to human distributions survives all fixes. Results: [analysis_control50.md](d2-crema-d/results/analysis_control50.md).
- 2026-12-05: full run (7,441 clips; standard + cue prompt; calibration) done. Pilot findings confirmed with tight intervals; fixes repair averages but not the clip-level match. Results: [analysis_full.md](d2-crema-d/results/analysis_full.md).
