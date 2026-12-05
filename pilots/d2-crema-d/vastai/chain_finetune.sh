#!/usr/bin/env bash
# Runs the rest of the fine-tuning test on one machine, one job after another:
#   wait for F1 → evaluate F1 → train F2 → evaluate F2 → zero-shot EmotionTalk (6 emotions)
# Usage (in a separate tmux window, after `git pull`):  bash chain_finetune.sh
# Re-running is safe: finished trainings are skipped and run_probe resumes.
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
M=Qwen/Qwen2.5-Omni-7B

wait_done () {  # $1 = training log
  echo "waiting for $1 to finish ..."
  until grep -q "^done; best" "$1" 2>/dev/null; do sleep 120; done
}
evaluate () {  # $1 = run name
  python run_probe.py --model qwen25 --model-path $M --lora $W/ft/$1/best_adapter --dataset crema \
      --clips ../data/crema_test_clips.csv --conditions standard --media $W/data/crema --out $W/out/ft_$1_crema_test.csv
  python run_probe.py --model qwen25 --model-path $M --lora $W/ft/$1/best_adapter --dataset et --drop-surprise \
      --conditions standard --media $W/data/et_media --out $W/out/ft_$1_et6.csv
}
mkdir -p $W/out $W/ft

wait_done $W/ft/percep_s0.log
echo "== F1 evaluation"; evaluate percep_s0

if ! grep -q "^done; best" $W/ft/all_s0.log 2>/dev/null; then
  echo "== F2 training (all versions)"
  python finetune.py --media $W/data/crema --out $W/ft/all_s0 --versions A V AV --seed 0 2>&1 | tee $W/ft/all_s0.log
fi
echo "== F2 evaluation"; evaluate all_s0

echo "== zero-shot EmotionTalk, 6 emotions (reference for the transfer test)"
python run_probe.py --model qwen25 --model-path $M --dataset et --drop-surprise --conditions standard \
    --media $W/data/et_media --out $W/out/zs_qwen25_et6.csv

cp $W/ft/*/val_log.csv $W/out/ 2>/dev/null; for d in $W/ft/*/; do cp "$d/val_log.csv" "$W/out/val_log_$(basename $d).csv" 2>/dev/null; cp "$d/config.json" "$W/out/config_$(basename $d).json" 2>/dev/null; done
echo "== all done; files to send are in $W/out"
ls -la $W/out
