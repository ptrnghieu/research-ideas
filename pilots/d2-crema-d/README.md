# D2 pilot code: Qwen2.5-Omni-7B vs. human vote spreads on CREMA-D

Plan: [../2026-12-04-d2-crema-d-pilot-plan.md](../2026-12-04-d2-crema-d-pilot-plan.md)

| Path | What it is |
|---|---|
| `src/human_side.py` | Builds human vote counts per clip and mode, plus the 600-clip and 50-clip samples |
| `src/omni_probe.py` | Media prep (A / V / AV), prompts, and letter-probability read-out for Qwen2.5-Omni |
| `data/human_votes.csv` | Votes per (clip, mode): 7,442 clips × 3 modes, ~10 raters each |
| `data/subset600.csv`, `data/smoke50.csv` | Clip samples (stratified by emotion × level; actors spread) |
| `kaggle/build_notebook.py` | Builds a self-contained Kaggle notebook + `kernel-metadata.json` |
| `kaggle/smoke50/` | First run: 50 clips × 3 modes × 3 option orders (450 forward passes) |
| `kaggle/build_control_notebook.py`, `kaggle/control50/` | Controls on the same 50 clips: cue prompt, no-Neutral options, text only, content-free inputs, reproducibility check |
| `kaggle/build_full_notebook.py` | Builds the full-run notebooks (media from the Kaggle CREMA-D dataset; resumable; stops before the 12-hour limit) |
| `kaggle/full_part1/`, `kaggle/full_part2/` | Full run as executed, two halves of 3,721 clips × 3 modes × standard + cue prompt × 1 option order, plus content-free inputs. The split alternated sorted names, so each half is unbalanced by emotion; together they are complete |
| `kaggle/subset600_orders12/` | Optional: option orders 2 and 3 on the 600-clip subset |
| `data/emotiontalk_votes.csv`, `data/emotiontalk_transcripts.csv` | EmotionTalk: 5 annotators' labels per clip for each of T / A / V / AV (7 emotions, confidence 1–9), split, duration; transcripts |
| `src/et_prep.py`, `kaggle/build_et_notebooks.py` | EmotionTalk media preparation (streams from Hugging Face, keeps one split, shrinks video to 360×640) and notebook builder |
| `kaggle/et_prep_test/`, `kaggle/et_qwen_test/` | EmotionTalk test split (1,929 clips): CPU prep notebook, then Qwen2.5-Omni run (T, A, V, AV × standard + cue) |
| `src/analyze.py`, `src/analyze_controls.py`, `src/analyze_full.py`, `results/` | Model vs. human analysis (full run: cluster bootstrap over actors); smoke, control and full results |

## Tested so far (on CPU, no GPU)
- Media prep with ffmpeg on real CREMA-D clips, all three modes.
- Processor inputs: audio tokens for A, video tokens for V, interleaved video + audio for AV.
- The whole notebook, end to end, with a tiny randomly initialised copy of the model
  (checks the code paths; outputs are meaningless by design).
- **Not yet tested:** the real 7B weights on a GPU (fp16 on T4 may give NaNs; the notebook counts them).

## Versions
transformers 5.26.0 (pinned in the notebook; the Qwen2.5-Omni processor API changed a lot
between versions), qwen-omni-utils 0.0.9, decord for video reading.

## Rebuild and push
```bash
python src/human_side.py --out data
python kaggle/build_notebook.py --clips data/smoke50.csv --name smoke50
kaggle kernels push -p kaggle/smoke50
```

## Data licence
EmotionTalk (Sun et al., 2025, arXiv:2505.23018) is released under CC BY-NC-SA 4.0 (non-commercial);
`data/emotiontalk_*.csv` are derived from its label files and carry the same licence.

CREMA-D (Cao et al., 2014, IEEE Trans. Affective Computing) is released under the Open
Database License; `data/*.csv` are derived from its `finishedResponses.csv`.
