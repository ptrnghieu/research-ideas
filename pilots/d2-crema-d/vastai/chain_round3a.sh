#!/usr/bin/env bash
# Round 3, machine A (RTX 5090 or any >= 32 GB GPU; Qwen2.5-Omni family + MiniCPM-o). Priority order; stop any time,
# finished jobs are kept, re-running resumes.
#   A  shuffled-label control (perception-only fine-tuning, each clip trained on another clip's votes) -> eval
#   D  RAVDESS: media prep, Qwen2.5-Omni-7B zero-shot, MiniCPM-o 4.5 zero-shot (own environment, transformers 4.51)
#   F  Qwen2.5-Omni-3B zero-shot: CREMA-D (all clips), EmotionTalk test, RAVDESS
#   C  probing features, Qwen2.5-Omni-7B, CREMA-D (all clips)
# Usage:  nohup bash chain_round3a.sh > /workspace/chain3a.log 2>&1 &
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
M7=Qwen/Qwen2.5-Omni-7B; M3=Qwen/Qwen2.5-Omni-3B
mkdir -p $W/out $W/ft $W/feats

train () {  # $1 = run name, rest = finetune.py arguments
  local name=$1; shift
  if grep -q "^done; best" $W/ft/$name.log 2>/dev/null; then echo "== $name already trained"; return; fi
  echo "== training $name"
  python finetune.py --media $W/data/crema --out $W/ft/$name "$@" 2>&1 | tee $W/ft/$name.log
  cp $W/ft/$name/val_log.csv $W/out/val_log_$name.csv 2>/dev/null; cp $W/ft/$name/config.json $W/out/config_$name.json 2>/dev/null
}

echo "== A: shuffled-label control"
train shuf_s0 --versions A V --shuffle-targets --seed 0
python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/shuf_s0/best_adapter --dataset crema \
    --clips ../data/crema_test_clips.csv --conditions standard --media $W/data/crema --out $W/out/ft_shuf_s0_crema_test.csv
python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/shuf_s0/best_adapter --dataset et --drop-surprise \
    --conditions standard --media $W/data/et_media --out $W/out/ft_shuf_s0_et6.csv

echo "== D: RAVDESS media"
[ -f $W/data/ravdess_media/.done ] || { python ravdess_prep.py --out $W/data/ravdess_media && touch $W/data/ravdess_media/.done; }
python run_probe.py --model qwen25 --model-path $M7 --dataset ravdess --media $W/data/ravdess_media --out $W/out/qwen25_ravdess.csv
echo "== D: MiniCPM-o 4.5 on RAVDESS (own environment)"
[ -x $W/venv_mcpm/bin/python ] || { python -m venv --system-site-packages $W/venv_mcpm && $W/venv_mcpm/bin/pip install -q "transformers==4.51.0"; }
$W/venv_mcpm/bin/python run_minicpm.py --media $W/data/ravdess_media --out $W/out/minicpm_ravdess.csv

echo "== F: Qwen2.5-Omni-3B"
python run_probe.py --model qwen25 --model-path $M3 --dataset crema --media $W/data/crema --out $W/out/qwen25_3b_crema.csv
python run_probe.py --model qwen25 --model-path $M3 --dataset et --media $W/data/et_media --out $W/out/qwen25_3b_et.csv
python run_probe.py --model qwen25 --model-path $M3 --dataset ravdess --media $W/data/ravdess_media --out $W/out/qwen25_3b_ravdess.csv

echo "== C: probing features, CREMA-D"
python extract_features.py --model qwen25 --model-path $M7 --dataset crema --media $W/data/crema --out $W/feats/qwen25_crema
echo "== round 3a all done"; ls -la $W/out
