#!/usr/bin/env bash
# Machine D (RTX 4090 / A6000 / L40S / A100 / H100; not RTX 50-series): MiniCPM-o 2.6, Baichuan-Omni-1.5 and the
# RAVDESS run of MiniCPM-o 4.5, each in its own environment (bash setup_legacy.sh first). Diagnosis runs only.
# Ordered so the GPU never waits for a download:
#   1. RAVDESS media is prepared in the background (CPU + network) while the GPU runs CREMA-D (already on disk)
#   2. CREMA-D: all clips, standard prompt; cue prompt on the 600-clip subset (both models)
#   3. RAVDESS (waits for step 1 if needed): standard + cue (all three models)
#   4. EmotionTalk test split (waits until /workspace/data/et_media is complete): standard + cue (+ text only)
# Resumable. Usage:  nohup bash chain_legacy.sh > /workspace/chainD.log 2>&1 &
set -uo pipefail
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
mkdir -p $W/out

if [ ! -f $W/data/ravdess_media/.done ] && ! pgrep -f ravdess_prep.py >/dev/null; then
  echo "== RAVDESS media: preparing in the background (log: $W/ravdess_prep.log)"
  (python3 ravdess_prep.py --out $W/data/ravdess_media > $W/ravdess_prep.log 2>&1 && touch $W/data/ravdess_media/.done) &
fi

for M in minicpm26 baichuan; do
  PY=$W/venv_$M/bin/python
  echo "== $M: CREMA-D"
  $PY run_legacy.py --model $M --dataset crema --conditions standard --media $W/data/crema --out $W/out/${M}_crema_std.csv
  $PY run_legacy.py --model $M --dataset crema --conditions cue --clips ../data/subset600.csv --media $W/data/crema --out $W/out/${M}_crema_cue600.csv
done

echo "== RAVDESS (waiting for the media if needed)"
while [ ! -f $W/data/ravdess_media/.done ]; do sleep 60; done
for M in minicpm26 baichuan minicpm45; do
  $W/venv_$M/bin/python run_legacy.py --model $M --dataset ravdess --media $W/data/ravdess_media --out $W/out/${M}_ravdess.csv
done

echo "== EmotionTalk (waiting until $W/data/et_media holds the 1,929 test clips)"
until [ "$(ls $W/data/et_media 2>/dev/null | grep -c '_AV.mp4$')" -ge 1900 ]; do sleep 120; done
for M in minicpm26 baichuan; do
  $W/venv_$M/bin/python run_legacy.py --model $M --dataset et --media $W/data/et_media --out $W/out/${M}_et.csv
done
echo "== legacy chain all done"; ls -la $W/out
