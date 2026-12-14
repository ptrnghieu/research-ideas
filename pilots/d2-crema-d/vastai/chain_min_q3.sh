#!/usr/bin/env bash
# MINIMAL PLAN, machine Y (one 80 GB GPU: A100 80GB / H100 / H200): Qwen3-Omni. Started by start_q3.sh after the smoke
# test passes. CREMA-D jobs first, RAVDESS and EmotionTalk prepared in the background. Resumable.
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
VA="$(cd "$(dirname "$0")" && pwd)"; SRC="$VA/../src"; cd "$SRC"; source "$VA/lib_wait.sh"
Q3=Qwen/Qwen3-Omni-30B-A3B-Instruct
mkdir -p $W/out
start_ravdess; start_et
echo "== 1. Qwen3-Omni, CREMA-D"
python run_probe.py --model qwen3 --model-path $Q3 --dataset crema --conditions standard --media $W/data/crema --out $W/out/qwen3_crema_std.csv
python run_probe.py --model qwen3 --model-path $Q3 --dataset crema --conditions cue --clips ../data/subset600.csv --media $W/data/crema --out $W/out/qwen3_crema_cue600.csv
echo "== 2. perspectives a + b"
PARTS="a b" bash "$VA/chain_perspectives.sh" qwen3
echo "== 3. RAVDESS"
wait_media $W/data/ravdess_media && python run_probe.py --model qwen3 --model-path $Q3 --dataset ravdess --media $W/data/ravdess_media --out $W/out/qwen3_ravdess.csv
echo "== 4. EmotionTalk"
wait_media $W/data/et_media && python run_probe.py --model qwen3 --model-path $Q3 --dataset et --media $W/data/et_media --out $W/out/qwen3_et.csv
echo "== machine Y: minimal plan done"; ls -la $W/out $W/out/persp 2>/dev/null
