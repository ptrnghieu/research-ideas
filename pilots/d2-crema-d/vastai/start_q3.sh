#!/usr/bin/env bash
# Machine Y: smoke-test Qwen3-Omni (1 clip; downloads the model, ~70 GB) and start the long run ONLY if it passes.
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
VA="$(cd "$(dirname "$0")" && pwd)"; cd "$VA/../src"
L=$W/smoke_q3.log
if python run_probe.py --model qwen3 --model-path Qwen/Qwen3-Omni-30B-A3B-Instruct --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 1 > $L 2>&1; then
  grep -E "tokens=|->" $L
  nohup bash "$VA/chain_min_q3.sh" > $W/chainY.log 2>&1 &
  echo "PASSED: long run started (log: $W/chainY.log). Send me the lines above."
else
  echo "NOT STARTED: the smoke test failed. Send me:  tail -n 30 $L"
fi
