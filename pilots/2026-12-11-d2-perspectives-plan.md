# D2: five extra perspectives (plan, 2026-12-11; defaults to confirm)

Goal: look at "perception vs combination" from angles that do not depend on one dataset's quirks, so the claim is
harder to attack. All need GPU runs only (no new human data). Subsets keep the cost down.

| | Perspective | Manipulation (default) | What it tests | Human reference | Clips |
|---|---|---|---|---|---|
| a | Cue reliability | Voice: added noise at SNR 20 / 10 / 5 / 0 dB. Face: Gaussian blur at 3 levels (σ = 2, 4, 8 px at 640 px width). One cue degraded at a time, in A / V and in AV | Ideal and human observers shift weight toward the cleaner cue. Do models? Fit w_A, w_V per level from the model's own degraded A and V | Direction known from psychophysics; no per-clip human votes | CREMA-D 600-clip subset |
| b | Conflicting cues | Same actor, same sentence: voice of emotion X (official audio) over the silent face of emotion Y (≠ X); audio trimmed/padded to the video length. ~1,000 pairs | Which cue wins; does the model's AV answer follow the human rule applied to people's votes for the two source clips? | Predicted from the human rule (no direct votes); lip-sync mismatch is a stated caveat | CREMA-D, sampled pairs |
| c | Who is expressing | Split by actor race / ethnicity / sex / age | Does the gap to people depend on the expresser? | Same raters for all actors | Done for 2 models (`results/analysis_expresser.md`); rerun for all models on CPU |
| d | Prompt language | Whole prompt in Chinese vs English (same options, same order) | Does cue weighting or the gap change with the prompt language? Matched / mismatched with the speech (EmotionTalk Chinese, CREMA-D English) | Same votes | CREMA-D 600 subset + EmotionTalk test |
| e | Less evidence | Clips truncated to the first 0.5 / 1.0 / 1.5 s (and full) | Does the perception gap and the AV gain change with clip length? | Votes are for full clips: compare *trends*, not absolute fit | CREMA-D 600 subset |

**Models:** all five (Qwen2.5-Omni, Qwen3-Omni, MiniCPM-o 4.5, MiniCPM-o 2.6, Baichuan-Omni-1.5). Rough cost: 2–4 GPU
hours per model for a + d + e, ~1 h for b.

**Code:** one media-manipulation module (noise, blur, dubbing, truncation; ffmpeg) feeding the existing probes through
`--variant` options, so every model gets identical stimuli; one analysis script per perspective.

**Chinese prompt (d):** I will write the translation; it should be checked by a native speaker before the runs.

## Status (2026-12-11): implemented and tested, ready to run
- Stimuli: `d2-crema-d/src/stimuli.py` (noise at a set SNR, seeded; Gaussian blur; truncation; dubbing). Tested on real
  CREMA-D clips: SNR hits the target (e.g. 9.98 dB for 10 dB; measured over the whole recording, so the SNR during
  speech is somewhat higher), durations as intended.
- Pairs: `d2-crema-d/data/conflict_pairs.csv`: 1,020 conflict pairs (34 per ordered emotion combination, all 91 actors;
  unspecified-intensity sentences) + 200 dubbing-control pairs (same actor and emotion, sentence IEO, different intensity
  takes), so the effect of mismatched lip movements can be separated from the emotion conflict.
- Runners: `--variant`, `--pairs`, `--modes`, `--lang zh` in `run_probe.py` and `run_legacy.py`; tested end to end with a
  tiny model. Very short clips: video readers repeat frames up to their minimum frame count (content is still only the
  first t seconds).
- Chinese prompt: `omni_probe.py` (`EMO_NAMES_ZH`, `ET_NAMES_ZH`, `INTRO_ZH`, `INTRO_ET_ZH`, `question_zh`). Qwen keeps its
  required English system prompt; MiniCPM-o 2.6 and Baichuan use their own Chinese defaults. **Needs a native speaker's check.**
- Jobs: `d2-crema-d/vastai/chain_perspectives.sh <model>`, README §7.
- Analysis: `d2-crema-d/src/analyze_perspectives.py`; checked on synthetic data from an ideal combiner (recovers the
  built-in behaviour: reliance shifts to the clean cue, weights stay at 1; conflict JSD to the rule on own cues ≈ natural
  clips). Perspective c: `analyze_expresser.py` (all models once their main runs are in).
