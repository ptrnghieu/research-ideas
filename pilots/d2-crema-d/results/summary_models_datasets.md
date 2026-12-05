# Summary across models and datasets (updated as runs arrive)

Standard prompt unless noted. "Gain" = share of clips where AV is more certain than the better single cue
(matched vote noise). "Rule on model inputs" = the human combination rule applied to the model's own A and V answers.
Excess discrepancy = how far the model's AV answer is from the human rule's prediction, beyond the human reference
(noise-matched, cross-fitted), split into wrong weights + not integrating.

| | Qwen2.5-Omni / CREMA-D | MiniCPM-o / CREMA-D | MiniCPM-o / EmotionTalk | Qwen2.5-Omni / EmotionTalk |
|---|---|---|---|---|
| Pre-registered rules met | 3 / 4 | 3 / 4 | 3 / 4 | pending |
| JSD above noise ceiling (A / V / AV) | 0.16 / 0.21 / 0.27 | 0.19 / 0.28 / 0.29 | 0.36 / 0.30 / 0.27 | |
| Worse than base rates with single cues | yes (A, V) | yes (all) | yes (A, V) | |
| Gain: humans / model | 0.36 / 0.09 | 0.36 / 0.06 | 0.08 / 0.14 | |
| Gain: human rule on model inputs | 0.05 | 0.03 | 0.06 | |
| Excess discrepancy (weights + not integrating), bits | 0.008 (0.017 − 0.009) | 0.017 (0.018 − 0.001) | 0.132 (0.052 + 0.080) | |
| Face / voice weight ratio: humans / model (matched) | 1.50 / 1.08 | 1.50 / 1.23 | 0.93 / 0.97 | |
| Main failure | single-cue judgements | single-cue judgements | single-cue + combination | |
| Training-free method (cal A + cal V → human rule) − calibrated AV, bits/vote | +0.08 [0.07, 0.10] | +0.02 [0.00, 0.03] | −0.45 [−0.56, −0.36] | |
| Human rule on *human* A, V vs. human leave-one-out (bits/vote) | −1.42 vs −1.44 | −1.42 vs −1.44 | −1.33 vs −1.14 | |

Reading so far: on CREMA-D both models combine voice and face close to the human rule *given their own single-cue
answers*; the gap to humans comes from the single-cue judgements (too much Neutral, missing Anger / Disgust / Fear /
Sad). Only MiniCPM-o on EmotionTalk shows a sizeable combination deviation (only 4 speakers; humans near-unanimous).
Qwen on EmotionTalk decides whether that is the dataset or the model.

Training-free method (`src/training_free.py`, 5-fold cross-fitting): on CREMA-D, combining recalibrated single-cue answers with the human rule predicts human AV votes at least as well as calibrating the model's own AV answer, and with human single-cue input the rule matches human agreement — the gap is in the single-cue judgements. On EmotionTalk the rule falls short even with human inputs, so AV judgements there are not a simple combination of A and V.
