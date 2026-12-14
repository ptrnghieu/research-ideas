# Running the D2 jobs on a rented GPU (Vast.ai, plain scripts over SSH)

**Current plan (2026-12-14): see [`../../2026-12-14-minimal-gpu-plan.md`](../../2026-12-14-minimal-gpu-plan.md)** — two machines (X, Y), speed test first, smoke-gated start scripts. Sections below are the older, fuller plans.

## 1. Rent a machine
- **GPU:** 1× **H100 80 GB** (or H200 / A100 80 GB). Qwen3-Omni-30B-A3B (thinker ≈ 31B parameters in bf16) and
  Nemotron-3-Nano-Omni (62 GB in bf16) both need ~65–75 GB of GPU memory. For two models in parallel, rent two machines.
- **Disk:** ≥ 250 GB (model downloads ~70 GB each, CREMA-D ~3 GB, EmotionTalk streaming scratch).
- **Image:** a PyTorch + CUDA image (Python ≥ 3.10). Note the machine's price per hour before starting.

## 2. Set up (once per machine)
```bash
git clone -b ideas https://github.com/ptrnghieu/research-ideas.git
cd research-ideas/pilots/d2-crema-d/vastai
export HF_TOKEN=...            # type these in the terminal; never put them in files
export KAGGLE_USERNAME=... KAGGLE_KEY=...
bash setup.sh
```
On Vast.ai PyTorch images, activate the image's environment first: `source /venv/main/bin/activate` (do this in every
new terminal). New Kaggle tokens (starting `KGAT_`) go in `KAGGLE_API_TOKEN` instead of `KAGGLE_KEY`.

Without a Kaggle account, get CREMA-D from its official GitLab mirror **before** `bash setup.sh` (setup then skips Kaggle):
`apt-get install -y git-lfs && git lfs install && GIT_LFS_SKIP_SMUDGE=1 git clone https://gitlab.com/cs-cooper-lab/crema-d-mirror.git /workspace/data/crema && cd /workspace/data/crema && git lfs pull --include="VideoFlash/*,AudioMP3/*"`

`setup.sh` installs ffmpeg and the Python packages (transformers 5.26.0), downloads CREMA-D (Kaggle), and prepares the
EmotionTalk test split (1,929 clips) from Hugging Face.

Run long jobs inside **tmux** so they survive a dropped SSH connection: `tmux new -s run`, detach with `Ctrl-b d`,
re-attach with `tmux attach -t run`. All jobs are resumable: re-running the same command continues where it stopped.

## 3. Jobs (from `research-ideas/pilots/d2-crema-d/src`)
Set once: `export W=/workspace` and `export HF_HOME=$W/hf`.

**Always start with a smoke test** (3 clips, ~5 min; prints free-text answers and letter checks, saves nothing).
Check that answers are sensible English (or Chinese for EmotionTalk), `letter_mass` is well above 0 (ideally > 0.5),
and `nan=False`. If not, stop and send me the output.
```bash
python run_probe.py --model qwen3 --model-path Qwen/Qwen3-Omni-30B-A3B-Instruct --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 3
python run_probe.py --model nemotron --model-path nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 3
```

**Main runs** (letter read-out). Priority order:

| # | Job | Command (append `--media` / `--out` as shown) |
|---|---|---|
| 1 | Qwen3-Omni, CREMA-D, all clips, standard prompt | `python run_probe.py --model qwen3 --model-path Qwen/Qwen3-Omni-30B-A3B-Instruct --dataset crema --conditions standard --media $W/data/crema --out $W/out/qwen3_crema_std.csv` |
| 2 | Nemotron, CREMA-D, all clips, standard prompt | `python run_probe.py --model nemotron --model-path nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 --dataset crema --conditions standard --media $W/data/crema --out $W/out/nemotron_crema_std.csv` |
| 3 | Qwen3-Omni, EmotionTalk test, standard + cue | `python run_probe.py --model qwen3 --model-path Qwen/Qwen3-Omni-30B-A3B-Instruct --dataset et --media $W/data/et_media --out $W/out/qwen3_et.csv` |
| 4 | Nemotron, EmotionTalk test, standard + cue | `python run_probe.py --model nemotron --model-path nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 --dataset et --media $W/data/et_media --out $W/out/nemotron_et.csv` |
| 5 | Cue prompt on the 600-clip subset (both models) | add `--conditions cue --clips ../data/subset600.csv` and a new `--out` |

**Read-out robustness** (600-clip subset, CREMA-D, standard prompt), for qwen25, qwen3 and nemotron:
```bash
python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --dataset crema --clips ../data/subset600.csv --conditions standard --readout word --samples 20 --media $W/data/crema --out $W/out/qwen25_word600.csv
python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --dataset crema --clips ../data/subset600.csv --conditions standard --readout verbal --media $W/data/crema --out $W/out/qwen25_verbal600.csv
```
(same with `--model qwen3 ...` and `--model nemotron ...`).

Progress lines (`50/7441 | 0.40 h | ~59 h left`) appear every 50 clips. If the estimate is far beyond what is useful
before the ICME deadline, stop with `Ctrl-c` (results so far are saved) and tell me; I will cut the job down.

## 4. What to send back
Each job writes one CSV (and `*_errors.csv` if anything failed) in `$W/out/`. Copy them to your computer, e.g.
`scp -P <port> root@<host>:/workspace/out/*.csv .` (port and host are shown on the Vast.ai instance page), and send them.

**Stop the machine** on Vast.ai when the jobs are done — billing continues while it is running.

## 5. Fine-tuning test (perception-only), Qwen2.5-Omni-7B, CREMA-D
Trains LoRA adapters on human vote distributions for **voice-only and face-only clips only** (62 training actors),
then checks whether the **voice + face** answer improves without ever training on it. Validation on 10 actors picks
the best adapter (using A and V only). Each run writes `best_adapter/`, `val_log.csv` and `config.json`.

| # | Run | Command |
|---|---|---|
| F1 | Perception-only (the test) | `python finetune.py --media $W/data/crema --out $W/ft/percep_s0 --versions A V --seed 0` |
| F2 | Plain fine-tuning on all versions (baseline) | `python finetune.py --media $W/data/crema --out $W/ft/all_s0 --versions A V AV --seed 0` |
| F3 | Majority labels instead of vote distributions (baseline) | `python finetune.py --media $W/data/crema --out $W/ft/hard_s0 --versions A V --hard --seed 0` |
| F4 | Seeds 1 and 2 of F1 and F2 (only if F1 looks promising) | same with `--seed 1`, `--seed 2` and new `--out` |

About 10,000 training examples per epoch, 2 epochs; rough guess 2–4 h per run on an H100 (the log prints progress
every 20 steps and validation scores every 150 steps — send me `val_log.csv` after the first validation if unsure).

**Evaluate each adapter** on the 19 test actors and on EmotionTalk (6 shared emotions), with the same read-out as all
other results:
```bash
for R in percep_s0 all_s0 hard_s0; do
  python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --lora $W/ft/$R/best_adapter --dataset crema \
      --clips ../data/crema_test_clips.csv --conditions standard --media $W/data/crema --out $W/out/ft_${R}_crema_test.csv
  python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --lora $W/ft/$R/best_adapter --dataset et \
      --drop-surprise --conditions standard --media $W/data/et_media --out $W/out/ft_${R}_et6.csv
done
# zero-shot reference for the 6-emotion EmotionTalk comparison (no adapter)
python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --dataset et --drop-surprise --conditions standard \
    --media $W/data/et_media --out $W/out/zs_qwen25_et6.csv
```
Send back the `out/ft_*.csv`, `out/zs_qwen25_et6.csv` files and each run's `val_log.csv` and `config.json`.

## 6. Round 3: extra experiments (four machines, can run in parallel)
**Models (final list):** Qwen2.5-Omni-7B, Qwen3-Omni-30B-A3B, MiniCPM-o 4.5, MiniCPM-o 2.6, Baichuan-Omni-1.5
(+ Qwen2.5-Omni-3B as a size check). Nemotron is no longer used; its commands in §1/§3 can be ignored.

All scripts run their jobs in priority order, keep finished jobs and resume when re-run. Set up each machine as in
§2 first (`bash setup.sh`; `HF_TOKEN` must be exported in the shell that starts the script). Start each with
`nohup bash <script> > /workspace/<log> 2>&1 &` and check with `tail -n 5 /workspace/<log>`.

| Machine | GPU | Script | Jobs | Rough time |
|---|---|---|---|---|
| A | RTX 5090 (≥ 32 GB) | `chain_round3a.sh` | shuffled-label fine-tuning control + eval; RAVDESS prep + Qwen2.5-Omni-7B on RAVDESS; Qwen2.5-Omni-3B on CREMA-D, EmotionTalk, RAVDESS; probing features (CREMA-D) | ~15–20 h |
| B | RTX 5090 (≥ 32 GB), disk ≥ 150 GB | `chain_round3b.sh` | EmotionTalk train+val media (~17,000 clips); perception-only and all-versions fine-tuning on EmotionTalk + eval; probing features (EmotionTalk) | ~20–25 h |
| C | H100 / A100 / H200 (≥ 80 GB), disk ≥ 250 GB | `chain_80gb.sh` | Qwen3-Omni on CREMA-D, EmotionTalk, RAVDESS; Qwen3-Omni perception-only fine-tuning + eval | ~20–30 h |
| D | **not RTX 50-series**: RTX 4090 / A6000 / L40S / A100 (48 GB+ preferred), disk ≥ 150 GB | `setup_legacy.sh`, then `chain_legacy.sh` | MiniCPM-o 2.6 and Baichuan-Omni-1.5 on CREMA-D, EmotionTalk, RAVDESS; MiniCPM-o 4.5 on RAVDESS | ~20–30 h |

Machine D: MiniCPM-o 2.6, MiniCPM-o 4.5 and Baichuan-Omni-1.5 need old library versions (torch 2.4, transformers
4.44–4.51; Baichuan also flash-attn), which do not run on RTX 50-series GPUs. `setup_legacy.sh` makes one Python 3.10
environment per model (`/workspace/venv_minicpm26`, `venv_minicpm45`, `venv_baichuan`) and prints each one's torch /
transformers / GPU check at the end.

Smoke tests before starting (each a few minutes; check sensible answers, `letter_mass` well above 0, `nan=False`):
```bash
python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-3B --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 3     # machine A
/workspace/venv_minicpm26/bin/python run_legacy.py --model minicpm26 --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 3   # machine D
/workspace/venv_baichuan/bin/python run_legacy.py --model baichuan --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 3     # machine D
/workspace/venv_minicpm45/bin/python run_legacy.py --model minicpm45 --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 3   # machine D
```
On machine C also the Qwen3-Omni smoke test in §3. **Send me the smoke-test output for MiniCPM-o 2.6 and
Baichuan-Omni-1.5 before starting `chain_legacy.sh`**: their probes are new and were checked here only up to the
model's input (the real processors on real clips), not through the model itself.

If the Qwen3-Omni fine-tuning (machine C, last job) runs out of GPU memory, send me the error.

**Send back** everything in `/workspace/out/` (CSV, `val_log_*`, `config_*`, `*_errors.csv`) and the two feature folders
`/workspace/feats/qwen25_crema` and `/workspace/feats/qwen25_et` (`tar czf feats.tgz -C /workspace feats`).

## 7. Extra D2 perspectives (after each machine's main chain)
`bash chain_perspectives.sh <model>` runs perspectives a, b, d and e (plan: `pilots/2026-12-11-d2-perspectives-plan.md`)
for one model, writing to `/workspace/out/persp/`. Run it on the machine that has that model:

| Machine | Command(s) |
|---|---|
| A | `nohup bash chain_perspectives.sh qwen25 > /workspace/persp_qwen25.log 2>&1 &` |
| C | `nohup bash chain_perspectives.sh qwen3 > /workspace/persp_qwen3.log 2>&1 &` |
| D | `nohup bash -c "bash chain_perspectives.sh minicpm26; bash chain_perspectives.sh baichuan; bash chain_perspectives.sh minicpm45" > /workspace/persp_D.log 2>&1 &` |

Roughly 3–7 GPU hours per model (about 25,000 model calls). Machine D needs `ffmpeg` (setup_legacy.sh installs it).
Perspective c (who is expressing) needs no GPU: it runs on the main results.
**Before running d**, the Chinese prompt (`omni_probe.py`: `EMO_NAMES_ZH`, `INTRO_ZH`, `INTRO_ET_ZH`, `question_zh`) should
be checked by a native speaker. Send back `/workspace/out/persp/`.
