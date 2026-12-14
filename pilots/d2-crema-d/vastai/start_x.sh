#!/usr/bin/env bash
# Machine X: smoke-test every model (1 clip each, downloads the models), and start the long run ONLY if all pass.
# Usage (after setup.sh and setup_legacy.sh):  bash start_x.sh      then check:  cat /workspace/smoke_x.log
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
VA="$(cd "$(dirname "$0")" && pwd)"; cd "$VA/../src"
L=$W/smoke_x.log; : > $L
ok=1
smoke () { echo "== smoke: $1" | tee -a $L; if "${@:2}" >> $L 2>&1; then echo "   PASS" | tee -a $L; else echo "   FAIL (see $L)" | tee -a $L; ok=0; fi; }
smoke qwen25    python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 1
smoke minicpm26 $W/venv_minicpm26/bin/python run_legacy.py --model minicpm26 --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 1
smoke baichuan  $W/venv_baichuan/bin/python run_legacy.py --model baichuan --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 1
smoke minicpm45 $W/venv_minicpm45/bin/python run_legacy.py --model minicpm45 --dataset crema --media $W/data/crema --out $W/out/x.csv --smoke 1
grep -E "letter_mass|AV ->" $L
if [ $ok = 1 ]; then
  nohup bash "$VA/chain_min_x.sh" > $W/chainX.log 2>&1 &
  echo "ALL PASSED: long run started (log: $W/chainX.log). Send me the lines above."
else
  echo "NOT STARTED: a smoke test failed. Send me:  grep -n -B2 -A12 Error $L"
fi
