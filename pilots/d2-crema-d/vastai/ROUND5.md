# Round 5: experiments requested by the PDF-only review of v16.3

Review: `papers/d2-icme2027/review/2026-12-18-pdfonly-editorial-decision.md` (roadmap item 10).
Nothing here has been run yet. Analysis: `src/analyze_round5.py` (tested on stand-in inputs; reports missing parts).

| ID | Reviewer request | What runs | GPU | Time |
|---|---|---|---|---|
| E1 | AV-only adapter has one seed (JF, R1, DA) | AV-only LoRA, seeds 1 and 2, Qwen2.5-Omni, CREMA-D; test actors | 40 GB | ~10.5 h |
| E2 | No cross-dataset test of the fine-tuning (JF, R1, R2) | CREMA-D adapters (single-cue s0 retrained, AV-only s1/s2) and zero-shot asked about RAVDESS with CREMA-D's six labels | 40 GB | ~8 h (incl. retraining) |
| E3 | "Mostly the face" may come from 1–2 fps input (R2, DA) | Qwen2.5-Omni face-only and AV at 6 fps, 600 CREMA-D clips | 40 GB | ~0.5 h |
| E4 | Fixed option order; Neutral collapse (R2) | MiniCPM-o 2.6, Baichuan-Omni-1.5 with option orders 1 and 2, 600 CREMA-D clips | 40 GB | ~1.5 h |
| E5 (optional) | All models Qwen-family, Qwen3-Omni not run (JF, R2, DA) | Qwen3-Omni **or** Nemotron (non-Qwen), CREMA-D + RAVDESS, standard prompt | **80 GB** | ~8–12 h |

Cost at the round-4 rate (A100 40 GB, ~$0.81/h): E1–E4 ≈ 21 h ≈ $17. E5 on an 80 GB machine (~$1.6–2.5/h) ≈ $15–30.

## Steps (machine A, 40 GB: E1–E4)
1. Rent an A100 40 GB (or L40S / A6000), disk ≥ 150 GB. Type your Kaggle credentials in the terminal (never in chat).
2. `bash setup.sh` and `bash setup_legacy.sh` (only `venv_minicpm26` and `venv_baichuan` are needed).
3. RAVDESS: Zenodo blocked us last time (HTTP 403/429). If you already have the mp4s from the Kaggle mirror
   (`Actor_XX/*.mp4`), set `RAV_FROM=/path/to/that/folder`; otherwise the chain downloads from Zenodo.
4. `nohup bash chain_round5.sh > /workspace/chain5.log 2>&1 &`
   The first ~15 minutes are pre-checks; if one fails the chain stops: send me the last 30 lines of the log.
5. When `== round 5 all done` appears: `tar czf /workspace/round5.tgz -C /workspace/out round5` (a few MB), bring it
   back, then **destroy** the machine.

## Steps (machine B, 80 GB: E5, optional)
`MODEL=qwen3 nohup bash chain_round5_80gb.sh > /workspace/chain5_80.log 2>&1 &` (or `MODEL=nemotron`).
Bring back `/workspace/out/round5/${MODEL}_*.csv`. The model is then added to Table 1, Fig. 2 and the face share
(`analyze_extra.py` / `analyze_decomposition_robust.py`: add it to `RUNS`).

## Outputs (all in `/workspace/out/round5/`)
`qwen25_fps6.csv`, `minicpm26_orders.csv`, `baichuan_orders.csv`, `rav6_zs.csv`, `rav6_av_s1.csv`, `rav6_av_s2.csv`,
`rav6_percep_s0.csv`, `ft_av_s1_crema_test.csv`, `ft_av_s2_crema_test.csv`, `ft_percep_s0_crema_test.csv`,
`val_log_*.csv`, `config_*.json` (+ `${MODEL}_crema_std.csv`, `${MODEL}_ravdess.csv` from machine B).
Copy them to `pilots/d2-crema-d/results/round5/` and run `python analyze_round5.py`.

## Quick stage only (E3 + E4, ~2 h of GPU after ~40 min setup; no RAVDESS, no training)
Machine: one GPU ≥ 40 GB (A100 40 GB / L40S / A6000), disk ≥ 100 GB, Ubuntu + CUDA 12. Optional: `bash speedtest.sh`.
1. `git clone -b ideas https://github.com/ptrnghieu/research-ideas && cd research-ideas/pilots/d2-crema-d/vastai`
2. Type your Kaggle credentials in the machine's terminal (never in chat), then `bash setup.sh`
3. `bash setup_legacy.sh`
4. `STAGE=quick nohup bash chain_round5.sh > /workspace/chain5.log 2>&1 &`   then `tail -f /workspace/chain5.log`
5. After `== quick stage done`: `tar czf /workspace/round5_quick.tgz -C /workspace/out round5` (well under 10 MB),
   bring it back, and destroy the machine. The full chain can later be started on the same machine without
   `STAGE=quick`; finished parts are kept.
