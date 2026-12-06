#!/usr/bin/env bash
# Round 2 on the fine-tuning machine, in priority order (stop any time; finished jobs are kept, re-running resumes):
#   1. F1 seed 1 → eval     2. F2 seed 1 → eval     3. F3 (majority labels) → eval
#   4. F1 seed 2 → eval     5. F2 seed 2 → eval     6. Qwen2.5-Omni read-out robustness (word, verbal; 600 clips)
# Usage:  nohup bash chain_round2.sh > /workspace/chain2.log 2>&1 &
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
M=Qwen/Qwen2.5-Omni-7B
mkdir -p $W/out $W/ft

train () {  # $1 = run name, rest = finetune.py arguments
  local name=$1; shift
  if grep -q "^done; best" $W/ft/$name.log 2>/dev/null; then echo "== $name already trained"; return; fi
  echo "== training $name"
  python finetune.py --media $W/data/crema --out $W/ft/$name "$@" 2>&1 | tee $W/ft/$name.log
  cp $W/ft/$name/val_log.csv $W/out/val_log_$name.csv 2>/dev/null; cp $W/ft/$name/config.json $W/out/config_$name.json 2>/dev/null
}
evaluate () {  # $1 = run name
  echo "== evaluating $1"
  python run_probe.py --model qwen25 --model-path $M --lora $W/ft/$1/best_adapter --dataset crema \
      --clips ../data/crema_test_clips.csv --conditions standard --media $W/data/crema --out $W/out/ft_$1_crema_test.csv
  python run_probe.py --model qwen25 --model-path $M --lora $W/ft/$1/best_adapter --dataset et --drop-surprise \
      --conditions standard --media $W/data/et_media --out $W/out/ft_$1_et6.csv
}

train percep_s1 --versions A V --seed 1;          evaluate percep_s1
train all_s1    --versions A V AV --seed 1;       evaluate all_s1
train hard_s0   --versions A V --hard --seed 0;   evaluate hard_s0
train percep_s2 --versions A V --seed 2;          evaluate percep_s2
train all_s2    --versions A V AV --seed 2;       evaluate all_s2

echo "== read-out robustness, Qwen2.5-Omni, 600-clip subset"
python run_probe.py --model qwen25 --model-path $M --dataset crema --clips ../data/subset600.csv --conditions standard \
    --readout word --samples 20 --media $W/data/crema --out $W/out/qwen25_word600.csv
python run_probe.py --model qwen25 --model-path $M --dataset crema --clips ../data/subset600.csv --conditions standard \
    --readout verbal --media $W/data/crema --out $W/out/qwen25_verbal600.csv
echo "== round 2 all done"; ls -la $W/out
