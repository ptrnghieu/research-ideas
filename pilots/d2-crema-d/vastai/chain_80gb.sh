#!/usr/bin/env bash
# Machine C (H100 / A100 / H200, >= 80 GB): Qwen3-Omni-30B-A3B and Nemotron-3-Nano-Omni. Priority order; resumable.
#   1-4  zero-shot, CREMA-D (all clips, standard) and EmotionTalk test (standard + cue), both models
#   D    zero-shot RAVDESS, both models (needs the RAVDESS media: ravdess_prep.py runs first if missing)
#   G    Nemotron with reasoning on (greedy, up to 1024 reasoning tokens): CREMA-D 200 clips, EmotionTalk 150 clips
#   H    perception-only fine-tuning of Qwen3-Omni on CREMA-D (LoRA on text attention), evaluated on the test actors
#        and on EmotionTalk (6 shared emotions, with its zero-shot reference)
# Run the two smoke tests in README §3 first. Usage:  nohup bash chain_80gb.sh > /workspace/chain80.log 2>&1 &
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
Q3=Qwen/Qwen3-Omni-30B-A3B-Instruct; NE=nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
mkdir -p $W/out $W/ft

python run_probe.py --model qwen3 --model-path $Q3 --dataset crema --conditions standard --media $W/data/crema --out $W/out/qwen3_crema_std.csv
python run_probe.py --model nemotron --model-path $NE --dataset crema --conditions standard --media $W/data/crema --out $W/out/nemotron_crema_std.csv
python run_probe.py --model qwen3 --model-path $Q3 --dataset et --media $W/data/et_media --out $W/out/qwen3_et.csv
python run_probe.py --model nemotron --model-path $NE --dataset et --media $W/data/et_media --out $W/out/nemotron_et.csv

echo "== D: RAVDESS"
[ -f $W/data/ravdess_media/.done ] || { python ravdess_prep.py --out $W/data/ravdess_media && touch $W/data/ravdess_media/.done; }
python run_probe.py --model qwen3 --model-path $Q3 --dataset ravdess --media $W/data/ravdess_media --out $W/out/qwen3_ravdess.csv
python run_probe.py --model nemotron --model-path $NE --dataset ravdess --media $W/data/ravdess_media --out $W/out/nemotron_ravdess.csv

echo "== G: Nemotron, reasoning on"
python run_probe.py --model nemotron --model-path $NE --thinking --dataset crema --clips ../data/subset200.csv \
    --conditions standard --media $W/data/crema --out $W/out/nemotron_think_crema200.csv
python run_probe.py --model nemotron --model-path $NE --thinking --dataset et --clips ../data/et_subset150.csv \
    --conditions standard --media $W/data/et_media --out $W/out/nemotron_think_et150.csv

echo "== H: Qwen3-Omni perception-only fine-tuning"
if ! grep -q "^done; best" $W/ft/q3_percep_s0.log 2>/dev/null; then
  python finetune.py --family qwen3 --model-path $Q3 --media $W/data/crema --out $W/ft/q3_percep_s0 --versions A V --seed 0 \
      2>&1 | tee $W/ft/q3_percep_s0.log
  cp $W/ft/q3_percep_s0/val_log.csv $W/out/val_log_q3_percep_s0.csv; cp $W/ft/q3_percep_s0/config.json $W/out/config_q3_percep_s0.json
fi
python run_probe.py --model qwen3 --model-path $Q3 --lora $W/ft/q3_percep_s0/best_adapter --dataset crema \
    --clips ../data/crema_test_clips.csv --conditions standard --media $W/data/crema --out $W/out/ft_q3_percep_s0_crema_test.csv
python run_probe.py --model qwen3 --model-path $Q3 --lora $W/ft/q3_percep_s0/best_adapter --dataset et --drop-surprise \
    --conditions standard --media $W/data/et_media --out $W/out/ft_q3_percep_s0_et6.csv
python run_probe.py --model qwen3 --model-path $Q3 --dataset et --drop-surprise --conditions standard \
    --media $W/data/et_media --out $W/out/zs_qwen3_et6.csv
echo "== 80 GB chain all done"; ls -la $W/out
