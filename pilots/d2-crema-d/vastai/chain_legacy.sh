#!/usr/bin/env bash
# Machine D (RTX 4090 / A6000 / L40S / A100 / H100; not RTX 50-series): MiniCPM-o 2.6, Baichuan-Omni-1.5 and the
# RAVDESS run of MiniCPM-o 4.5, each in its own environment (bash setup_legacy.sh first). Diagnosis runs only:
#   CREMA-D: all clips, standard prompt; cue prompt on the 600-clip subset
#   EmotionTalk test split: standard + cue (+ text only)      RAVDESS: standard + cue
# Run the smoke tests in README section 6 first. Resumable. Usage:  nohup bash chain_legacy.sh > /workspace/chainD.log 2>&1 &
set -uo pipefail
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
mkdir -p $W/out

[ -f $W/data/ravdess_media/.done ] || { python3 ravdess_prep.py --out $W/data/ravdess_media && touch $W/data/ravdess_media/.done; }

for M in minicpm26 baichuan; do
  PY=$W/venv_$M/bin/python
  echo "== $M"
  $PY run_legacy.py --model $M --dataset crema --conditions standard --media $W/data/crema --out $W/out/${M}_crema_std.csv
  $PY run_legacy.py --model $M --dataset crema --conditions cue --clips ../data/subset600.csv --media $W/data/crema --out $W/out/${M}_crema_cue600.csv
  $PY run_legacy.py --model $M --dataset et --media $W/data/et_media --out $W/out/${M}_et.csv
  $PY run_legacy.py --model $M --dataset ravdess --media $W/data/ravdess_media --out $W/out/${M}_ravdess.csv
done
echo "== MiniCPM-o 4.5, RAVDESS"
$W/venv_minicpm45/bin/python run_legacy.py --model minicpm45 --dataset ravdess --media $W/data/ravdess_media --out $W/out/minicpm45_ravdess.csv
echo "== legacy chain all done"; ls -la $W/out
