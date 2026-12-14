#!/usr/bin/env bash
# MINIMAL PLAN, machine X (one 48 GB GPU, not RTX 50-series: L40S / A6000 / RTX 6000 Ada / A100). Started by start_x.sh
# after the smoke tests pass. GPU order: everything that needs only CREMA-D first (on disk), while RAVDESS and
# EmotionTalk are prepared in the background; then RAVDESS; then EmotionTalk. Resumable (re-run continues).
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
VA="$(cd "$(dirname "$0")" && pwd)"; SRC="$VA/../src"; cd "$SRC"; source "$VA/lib_wait.sh"
M7=Qwen/Qwen2.5-Omni-7B
mkdir -p $W/out $W/ft $W/feats
start_ravdess; start_et

echo "== 1. shuffled-label control (Qwen2.5-Omni-7B): train, evaluate on CREMA-D test actors"
if ! grep -q "^done; best" $W/ft/shuf_s0.log 2>/dev/null; then
  python finetune.py --media $W/data/crema --out $W/ft/shuf_s0 --versions A V --shuffle-targets --seed 0 2>&1 | tee $W/ft/shuf_s0.log
  cp $W/ft/shuf_s0/val_log.csv $W/out/val_log_shuf_s0.csv; cp $W/ft/shuf_s0/config.json $W/out/config_shuf_s0.json
fi
python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/shuf_s0/best_adapter --dataset crema \
    --clips ../data/crema_test_clips.csv --conditions standard --media $W/data/crema --out $W/out/ft_shuf_s0_crema_test.csv

echo "== 2. new models on CREMA-D"
for M in minicpm26 baichuan; do
  $W/venv_$M/bin/python run_legacy.py --model $M --dataset crema --conditions standard --media $W/data/crema --out $W/out/${M}_crema_std.csv
  $W/venv_$M/bin/python run_legacy.py --model $M --dataset crema --conditions cue --clips ../data/subset600.csv --media $W/data/crema --out $W/out/${M}_crema_cue600.csv
done

echo "== 3. perspectives a (cue reliability) + b (conflicting cues)"
PARTS="a b" bash "$VA/chain_perspectives.sh" qwen25
PARTS="a b" bash "$VA/chain_perspectives.sh" minicpm26
PARTS="a b" bash "$VA/chain_perspectives.sh" baichuan

echo "== 4. probing features (Qwen2.5-Omni-7B, CREMA-D)"
python extract_features.py --model qwen25 --model-path $M7 --dataset crema --media $W/data/crema --out $W/feats/qwen25_crema

echo "== 5. RAVDESS (all four models)"
if wait_media $W/data/ravdess_media; then
  python run_probe.py --model qwen25 --model-path $M7 --dataset ravdess --media $W/data/ravdess_media --out $W/out/qwen25_ravdess.csv
  for M in minicpm26 baichuan minicpm45; do
    $W/venv_$M/bin/python run_legacy.py --model $M --dataset ravdess --media $W/data/ravdess_media --out $W/out/${M}_ravdess.csv
  done
fi

echo "== 6. EmotionTalk"
if wait_media $W/data/et_media; then
  python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/shuf_s0/best_adapter --dataset et --drop-surprise \
      --conditions standard --media $W/data/et_media --out $W/out/ft_shuf_s0_et6.csv
  for M in minicpm26 baichuan; do
    $W/venv_$M/bin/python run_legacy.py --model $M --dataset et --media $W/data/et_media --out $W/out/${M}_et.csv
  done
fi
echo "== machine X: minimal plan done"; ls -la $W/out $W/out/persp 2>/dev/null
