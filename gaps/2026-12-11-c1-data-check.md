# C1 data check: cross-cultural emotion expression (2026-12-11)

Question for each candidate: who expresses (cultures), who rated (cultures), modalities, label type, access.
"Per-modality" = separate voice-only / face-only / voice+face ratings (needed for the cue-weighting analysis).

## Candidates

| Dataset | Expressers | Raters | Modalities | Labels | Access | Verdict |
|---|---|---|---|---|---|---|
| **Hume Vocal Bursts (HUME-VB / ExVo 2022)** | 1,702 speakers in China, South Africa, USA, Venezuela | ~85 raters per burst | voice only (non-verbal bursts) | intensity of 10 emotions | EULA via competitions@hume.ai; full set by request form | Best **voice-only** source with expresser country; rater country breakdown unconfirmed |
| **Hume facial expressions (iScience 2024)** | mimicked expressions, 6 countries (USA, China, Ethiopia, India, South Africa, Venezuela) | 7,957 raters from the same 6 countries | face only | 48 emotion/mental-state ratings | not stated; ask alan@hume.ai | Best **face-only** source with per-country raters, if shared |
| Dutch-Chinese posed + spontaneous faces (Cong et al., J. Nonverbal Behav. 2025) | Dutch and Chinese | Dutch and Chinese | face (dynamic) | forced choice | not found; ask the authors (UvA, Sauter lab) | Ideal 2×2 design but face only and small |
| SEWA DB | 6 cultures (spontaneous video chats) | within-culture annotators | audio-visual | continuous valence / arousal (+ some categories) | academic EULA | AV and multi-culture, but dimensional and no cross-culture ratings |
| VENEC (Laukka et al.) | 100 actors, 5 English-speaking cultures | listeners in several countries (published studies) | voice only | 11 emotions × 3 intensities | no public route found; ask Laukka | Strong for voice if obtainable |
| Demo/Koremo | Dutch and Korean actors | listeners from 5 countries | voice only | 8 emotions | unknown | Voice only |
| eNTERFACE'05 | 42 subjects, 14 nationalities, speaking English | none (expert-checked intended emotion) | audio-visual | 6 intended emotions | public for research | Same protocol, nationality varies, but no ratings and non-native English |
| MEAD | 60 actors (one paper says 15 countries; unconfirmed) | none | audio-visual | 8 intended emotions × 3 intensities | public (research) | Same protocol; nationality metadata unconfirmed |
| **MELD (English) vs M3ED (Chinese)** | US TV (Friends) vs 56 Chinese TV series | each annotated in its own culture | audio-visual + text | same 7 categories | MELD public; M3ED by agreement (check) | Comparable label set, each culture judging its own; protocol confounds (one show vs 56) |
| **Ours already: CREMA-D, RAVDESS (US) vs EmotionTalk (Chinese)** | US actors vs Chinese conversation | each rated in its own culture | **per-modality** (A / V / AV) | vote distributions | in hand | Only per-modality cross-culture material we have; acted vs conversational confound |
| Kanwal et al. PLOS ONE 2022 | six national acted speech corpora | — | voice | intended labels | public corpora | Mixes protocols; not a real cross-cultural design |

## What this means
1. **No accessible audio-visual dataset** has expressers from several cultures, a shared protocol, **and** raters from
   each culture. The cross-cultural human data that exists is voice-only (Hume VB, VENEC) or face-only (Hume faces,
   Dutch-Chinese), and access needs a request.
2. **The only per-modality material** across two cultures is what we already have (US: CREMA-D, RAVDESS; Chinese:
   EmotionTalk), each judged by its own culture, confounded by acted vs conversational speech.
3. **A clean design needs new ratings**: a *cross-rating* study, with the same clips rated by both cultures in each
   condition (2 expresser cultures × 2 perceiver cultures × A / V / AV). This doesn't exist anywhere, as far as the search
   shows, so it would be a contribution on its own (human data + models).

## Options
| Option | Design | New data? | Claim it supports | Time / cost |
|---|---|---|---|---|
| **O1. Existing per-modality data** | Models vs each culture's own raters on CREMA-D + RAVDESS (US) and EmotionTalk (Chinese); + MELD vs M3ED (7 shared labels) | no | "models' agreement with in-culture perceivers and their cue weighting differ by expresser culture" (weak: protocol confounds) | days; GPU runs we mostly have |
| **O2. Cross-culture human sets by request** | Hume VB (voice, 4 countries), Hume faces (6 countries), VENEC, Dutch-Chinese faces | access only | single-cue culture effects with per-country raters (strong, but no AV and no cue combination) | weeks (depends on replies); you send the requests |
| **O3. Cross-rating study** | ~300 US clips (CREMA-D/RAVDESS) + ~300 Chinese clips (EmotionTalk), each rated in A / V / AV by US raters (e.g. Prolific) and Chinese raters (e.g. Credamo), ~10 per clip and condition | yes | the full 2×2 (expresser × perceiver) with per-modality votes: in-group advantage and cue weighting per culture, and which culture's reading models match | ~36,000 ratings; very roughly US$1.5–3k at typical crowd rates (check); ethics approval needed; 4–8 weeks |

## Recommendation
Start O1 now (no cost; reuses the D2 pipeline) as the pilot, and send the O2 access requests in parallel (they cost
nothing but take time). Decide on O3 after O1: if expresser culture changes models' fit or cue weighting, the
cross-rating study is the paper (ACII / IEEE TAC level); if not, C1 stays a section of the D2 paper.
