# Editorial Decision — D2 ICME 2027, manuscript v16.7 (commit 0a21248), PDF-only panel, round 5

**Decision: MAJOR REVISION, improving** — Journal-Fit now **Minor, 4/5** (was 3/5); R2 "weak accept if rescoped";
no Devil's Advocate CRITICAL (third round running). Every seat accepts the core decomposition (single-cue gap >
combination gap under all analyses); R1 confirms the text numbers match the tables.

| Seat | Recommendation | Score |
|---|---|---|
| Journal-Fit | **Minor** | **4/5** (3 if W1, W2 not fixed) |
| R1 Methodology | Major | conf. 4 |
| R2 Domain | Major (weak accept if rescoped) | conf. 4 |
| R3 Perspective | Major | 69.4 |
| Devil's Advocate | 0 CRITICAL, 6 MAJOR, 9 MINOR | — |

## Consensus
1. **"Face missing before the read-out" is not supported as stated — 5/5** (JF W1, R1 #1, R2 W2, R3 W1, DA M4). It rests
   on a null result (final-layer probe ≈ re-mapped answer; mean-pooled encoder probe), and LoRA on the language-model
   layers with frozen encoders still improves face-only answers by 0.21 bits. Fix: reword — the face information that
   fine-tuning recovers is not linearly present in the frozen model's final layer, so it is lost while the language
   model processes the visual tokens or earlier; drop "in how the frames are encoded"; give the probe numbers in a small
   table with intervals (voice 7/8 incl. the eighth pair).
2. **"Mostly the face" may track where people's information is — 2/5** (DA M2; R2 W2 frame rate). People's face votes
   carry ~0.99 bits over base rates on CREMA-D vs 0.49 for the voice, so equal relative failure gives ~67%. Fix (CPU):
   report the share of people's information each cue's answers recover; reword accordingly.
3. **Headline range and human reference — 3/5** (JF W3, R1 #2–#3, DA minor). Abstract 69–100% vs 60–118% across
   analyses; explain shares > 100% (negative combination gap); H and the human reference both −1.47 in Sec. 5.4 —
   disambiguate; drop "beats the human reference".
4. **Fusion bound covers only late combination of the model's answers — DA M3**: the AV-only adapter gains ~0.19 bits
   AV-specifically. Fix: say so next to the 0.14-bit bound.
5. **Scope / generality — 4/5**: Qwen-family only, acted data, fine-tuning one model/dataset, 6 fps only for Qwen.
   GPU options (not run): non-Qwen or emotion-tuned model; 4–6 fps for the 1-fps models; free-text answers for the
   Neutral-collapsing models; CREMA-D adapters on RAVDESS.

## Minor
- Fig. 4: Baichuan plotted though called uninformative; MiniCPM-o 4.5 missing from 4b; "reproduces" the certainty gain
  overstates (predicts about half). Report the fitted pooling weights. Floor renormalisation; hyperparameters.
- R2 W4: cite balanced multimodal learning on CREMA-D (OGM-GE), which blames joint training for the weak visual branch.
- R3: rule fitted on congruent clips; ethics thin (rater pools, facial-expression validity debate).

## Roadmap
| # | Item | Work |
|---|---|---|
| 1 | Reword face localisation; probe table with intervals | CPU (intervals exist) + text |
| 2 | Information-recovered share per cue; reword "mostly the face" | CPU + text |
| 3 | Headline range, >100% explained, H vs human reference | text |
| 4 | Fusion bound scope (late combination) + AV-specific gain | text |
| 5 | Fig. 4 consistency; pooling weights; OGM-GE cite | text (+figure caption) |
| 6 | GPU (optional): extra model; fps for 1-fps models; free text; RAVDESS transfer | GPU |
