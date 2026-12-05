# Running the D2 jobs on a rented GPU (Vast.ai, plain scripts over SSH)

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
