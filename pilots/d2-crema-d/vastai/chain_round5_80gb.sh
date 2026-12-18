#!/usr/bin/env bash
# Round 5, optional: one more model, requested by the PDF-only review (all four current models are general 7-8B models
# on Qwen-family language models; Qwen3-Omni is cited but not run). ONE machine with >= 80 GB GPU (H100 / A100 80 GB).
#   MODEL=qwen3     Qwen3-Omni-30B-A3B-Instruct      (the model reviewers named; Qwen family)
#   MODEL=nemotron  Nemotron-3-Nano-Omni-30B-A3B     (NVIDIA; NOT built on a Qwen language model)
# Jobs: smoke test (3 items, letter mass printed) -> CREMA-D all clips (A, V, AV; standard prompt) -> RAVDESS all clips.
# Enough for Table 1, the split (Fig. 2) and the face share. ~8-12 h. Prerequisite: setup.sh (main env, CREMA-D media).
# Usage:  MODEL=qwen3 nohup bash chain_round5_80gb.sh > /workspace/chain5_80.log 2>&1 &
# Bring back ONLY: $W/out/round5/${MODEL}_*.csv
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
VA="$(cd "$(dirname "$0")" && pwd)"; SRC="$VA/../src"; cd "$SRC"
source "$VA/lib_wait.sh"; set_threads 2>/dev/null || true
MODEL=${MODEL:?set MODEL=qwen3 or MODEL=nemotron}
case $MODEL in
  qwen3)    MP=Qwen/Qwen3-Omni-30B-A3B-Instruct ;;
  nemotron) MP=nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 ;;
  *) echo "MODEL must be qwen3 or nemotron"; exit 1 ;;
esac
O=$W/out/round5; mkdir -p $O /tmp/smoke
CR=$W/data/crema; RV=$W/data/ravdess_media
fail () { echo "PRE-CHECK FAILED: $*"; exit 1; }

if [ -n "${RAV_FROM:-}" ] && [ ! -f $RV/.done ]; then
  mkdir -p $RV; (python3 ravdess_prep.py --out $RV --from-folder "$RAV_FROM" > $W/ravdess_prep.log 2>&1 \
     && touch $RV/.done || touch $RV/.failed) &
else
  start_ravdess
fi

echo "== smoke test ($MODEL) $(date)"
python -c "import torch; m=torch.cuda.get_device_properties(0).total_memory/2**30; print(f'GPU memory {m:.0f} GB'); assert m > 70" \
  || fail "needs a >= 80 GB GPU"
python run_probe.py --model $MODEL --model-path $MP --dataset crema --conditions standard --media $CR \
    --out /tmp/smoke/x.csv --smoke 3 | tee /tmp/smoke/$MODEL.log || fail "$MODEL smoke"
grep -q "letter_mass=" /tmp/smoke/$MODEL.log || fail "$MODEL smoke printed no letter mass"
echo "== smoke passed; check the letter_mass values above (they should be well above 0.5)"

echo "== CREMA-D, all clips, standard prompt"
python run_probe.py --model $MODEL --model-path $MP --dataset crema --conditions standard --media $CR \
    --out $O/${MODEL}_crema_std.csv
echo "== RAVDESS, all clips, standard prompt"
wait_media $RV || fail "RAVDESS media preparation failed (see $W/ravdess_prep.log)"
python run_probe.py --model $MODEL --model-path $MP --dataset ravdess --conditions standard --media $RV \
    --out $O/${MODEL}_ravdess.csv
echo "== done $(date)"; ls -la $O/${MODEL}_*
