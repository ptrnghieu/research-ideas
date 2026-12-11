#!/usr/bin/env bash
# Machine C (H100 / A100 / H200, >= 80 GB): Qwen3-Omni-30B-A3B. Priority order; resumable.
#   zero-shot: CREMA-D (all clips, standard; cue on the 600-clip subset), EmotionTalk test (standard + cue), RAVDESS
#   H  perception-only fine-tuning of Qwen3-Omni on CREMA-D (LoRA on text attention), evaluated on the test actors
#      and on EmotionTalk (6 shared emotions, with its zero-shot reference)
# Run the Qwen3-Omni smoke test in README section 3 first. FT=0 skips the fine-tuning (H): FT=0 bash chain_80gb.sh Usage:  nohup bash chain_80gb.sh > /workspace/chain80.log 2>&1 &
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
Q3=Qwen/Qwen3-Omni-30B-A3B-Instruct
mkdir -p $W/out $W/ft

python run_probe.py --model qwen3 --model-path $Q3 --dataset crema --conditions standard --media $W/data/crema --out $W/out/qwen3_crema_std.csv
python run_probe.py --model qwen3 --model-path $Q3 --dataset crema --conditions cue --clips ../data/subset600.csv --media $W/data/crema --out $W/out/qwen3_crema_cue600.csv
python run_probe.py --model qwen3 --model-path $Q3 --dataset et --media $W/data/et_media --out $W/out/qwen3_et.csv

echo "== D: RAVDESS"
[ -f $W/data/ravdess_media/.done ] || { python ravdess_prep.py --out $W/data/ravdess_media && touch $W/data/ravdess_media/.done; }
python run_probe.py --model qwen3 --model-path $Q3 --dataset ravdess --media $W/data/ravdess_media --out $W/out/qwen3_ravdess.csv

if [ "${FT:-1}" != 1 ]; then echo "== FT=0: skipping the Qwen3-Omni fine-tuning"; ls -la $W/out; exit 0; fi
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
