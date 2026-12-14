# Minimal GPU plan for the ICME paper (2026-12-14)

Only the runs the "perception first" framing needs. Everything else (EmotionTalk fine-tuning, Qwen3-Omni fine-tuning,
perspectives d/e, Qwen2.5-Omni-3B, EmotionTalk probing) is deferred to the follow-up paper or done only if money is left.

## Two machines, in parallel (about one day)

| Machine | GPU (requirements) | Runs | GPU time | Cost (check current prices) |
|---|---|---|---|---|
| **X** | one 48 GB card, **not RTX 50-series** (L40S, A6000, RTX 6000 Ada, A100); disk ≥ 250 GB | shuffled-label control (train + CREMA-D eval); MiniCPM-o 2.6 + Baichuan-Omni-1.5 on CREMA-D; perspectives a + b for Qwen2.5, MiniCPM-o 2.6, Baichuan; probing features (CREMA-D); RAVDESS for Qwen2.5, MiniCPM-o 2.6, Baichuan, MiniCPM-o 4.5; EmotionTalk for MiniCPM-o 2.6, Baichuan (+ control on EmotionTalk) | ~25–30 h (L40S) | L40S ~$0.86/h → **~$22–26**; A6000 (~$0.5/h, ~1.4× slower) → ~$18–21 |
| **Y** | one 80 GB card (A100 80GB, H100, H200); disk ≥ 250 GB | Qwen3-Omni: CREMA-D (all clips + cue on 600), perspectives a + b, RAVDESS, EmotionTalk | ~12–15 h (A100 80GB), ~8–10 h (H100) | A100 80GB ~$1.2/h → **~$15–20**; H100 ~$2.2/h → ~$18–22 |
| | | | | **Total ~$35–45** + bandwidth |

Estimates are ±50% (measured on the RTX 5090 for Qwen2.5; the other models are guesses from token counts).
**Bandwidth:** each machine downloads ~120–130 GB (models, EmotionTalk archives, RAVDESS); some hosts charge per TB
("plus bandwidth" on the listing): prefer hosts with free or cheap bandwidth.

Order on each machine (the GPU never waits for a download): CREMA-D jobs first (CREMA-D comes from Kaggle in ~2 min),
while RAVDESS (Zenodo) and EmotionTalk (Hugging Face) are prepared in the background; then RAVDESS; then EmotionTalk.
If a background download fails, its jobs are skipped instead of the GPU waiting forever.

## Pre-checks

**Done here before renting:**
- transformers' own import check on all three older-library models' code → caught and fixed three crashes in advance:
  flash_attn (MiniCPM-o 2.6, 4.5), Baichuan's helper files, and `minicpmo` + `setuptools` for MiniCPM-o 4.5;
- the models' real processors on real clips (MiniCPM-o 2.6, Baichuan): inputs build correctly;
- every runner option end to end with a tiny model (Qwen2.5, Qwen3 architectures); perspective stimuli on real clips;
- the analysis scripts on synthetic data;
- the background-download logic (done / failed paths).

**On the machine, before spending GPU time (~10 min):**
1. `speedtest.sh` (2 min): measures Hugging Face and Zenodo speed. **If Hugging Face < 20 MB/s, destroy the machine
   and rent another** (costs cents; the last machine managed 0.5 MB/s).
2. `setup.sh` (+ `setup_legacy.sh` on X).
3. `start_x.sh` / `start_q3.sh`: smoke-tests every model on 1 clip; starts the long run **only if all pass**.

## Steps (copy-paste)

Both machines:
```
source /venv/main/bin/activate
cd /workspace && git clone -b ideas https://github.com/ptrnghieu/research-ideas.git
export HF_TOKEN=...  KAGGLE_API_TOKEN=...  W=/workspace  HF_HOME=/workspace/hf
cd /workspace/research-ideas/pilots/d2-crema-d/vastai && bash speedtest.sh      # destroy the machine if "too slow"
bash setup.sh
```
Machine X: `bash setup_legacy.sh` then `bash start_x.sh`.   Machine Y: `bash start_q3.sh`.
Check progress: `tail -n 5 /workspace/chainX.log` (or chainY.log). Send back `/workspace/out/` (incl. `persp/`) and
`/workspace/feats/qwen25_crema` when done; then **destroy** the machine.

## If money is left (in order of value)
1. Perspectives d + e (prompt language, shorter clips): `PARTS="d e" bash chain_perspectives.sh <model>`, ~2–3 h per model.
2. Qwen2.5-Omni-3B size check (~3 h on X).
3. Qwen3-Omni perception-only fine-tuning (~10 h on Y): `bash chain_80gb.sh` without `FT=0`.
