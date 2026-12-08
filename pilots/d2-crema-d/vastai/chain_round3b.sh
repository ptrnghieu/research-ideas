#!/usr/bin/env bash
# Round 3, machine B (RTX 5090 or any >= 32 GB GPU; Qwen2.5-Omni-7B). EmotionTalk.
#   B  prepare the EmotionTalk train + val media (streams ~36 GB from Hugging Face; needs HF_TOKEN in the shell),
#      perception-only fine-tuning on EmotionTalk (A + V only, 1 epoch) and the all-versions baseline, each evaluated
#      on the EmotionTalk test split (7 emotions)
#   C  probing features, EmotionTalk (5,000 train clips + val + test)
# Usage:  nohup bash chain_round3b.sh > /workspace/chain3b.log 2>&1 &
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
M7=Qwen/Qwen2.5-Omni-7B
mkdir -p $W/out $W/ft $W/feats

echo "== B: EmotionTalk train + val media"
if [ ! -f $W/data/et_media/.trainval_done ]; then
  python - <<'PY' && touch $W/data/et_media/.trainval_done
import os, pandas as pd, et_prep
from pathlib import Path
v = pd.read_csv("../data/emotiontalk_votes.csv")
clips = sorted(v[v["split"].isin(["train", "val"])]["clip"].unique())
w = Path(os.environ["W"])
print(et_prep.prepare(clips, w / "data/et_media", os.environ["HF_TOKEN"], w / "data/et_raw"))
PY
fi

train_et () {  # $1 = run name, rest = finetune.py arguments
  local name=$1; shift
  if grep -q "^done; best" $W/ft/$name.log 2>/dev/null; then echo "== $name already trained"; return; fi
  echo "== training $name"
  python finetune.py --dataset et --media $W/data/et_media --out $W/ft/$name --epochs 1 --eval-every 300 "$@" 2>&1 | tee $W/ft/$name.log
  cp $W/ft/$name/val_log.csv $W/out/val_log_$name.csv 2>/dev/null; cp $W/ft/$name/config.json $W/out/config_$name.json 2>/dev/null
}
eval_et () {
  python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/$1/best_adapter --dataset et --conditions standard \
      --media $W/data/et_media --out $W/out/ft_$1_et_test.csv
}
train_et et_percep_s0 --versions A V --seed 0;     eval_et et_percep_s0
train_et et_all_s0    --versions A V AV --seed 0;  eval_et et_all_s0

echo "== C: probing features, EmotionTalk"
python extract_features.py --model qwen25 --model-path $M7 --dataset et --splits train val test \
    --clips ../data/et_probe_clips.csv --media $W/data/et_media --out $W/feats/qwen25_et
echo "== round 3b all done"; ls -la $W/out
