#!/usr/bin/env bash
# Round 5: experiments requested by the PDF-only review of v16.3 (papers/d2-icme2027/review/2026-12-18-*).
# ONE machine, >= 40 GB GPU (A100 40 GB / L40S / A6000). Prerequisites: setup.sh (main env, CREMA-D media) and
# setup_legacy.sh (only venv_minicpm26 and venv_baichuan are needed). RAVDESS media are prepared in the background.
#
#   P1  pre-checks (~15 min): every job type is smoke-tested on 2 items first; the chain stops on the first failure.
#   E3  frame rate: Qwen2.5-Omni, 600 CREMA-D clips, face-only and AV at 6 frames per second        (~0.5 h)
#   E4  option order: MiniCPM-o 2.6 and Baichuan-Omni-1.5, 600 CREMA-D clips, option orders 1 and 2  (~1.5 h)
#   E2a zero-shot Qwen2.5-Omni on RAVDESS with CREMA-D's six labels (1,056 clips)                      (~0.4 h)
#   E1  AV-only adapters, seeds 1 and 2 -> CREMA-D test actors; each then also asked on RAVDESS (E2)  (~2 x 5.3 h)
#   E2b single-cue adapter, seed 0 (retrained; the round-2 adapter was not kept) -> CREMA-D test actors
#       (reproduction check against the paper) and RAVDESS                                            (~7.5 h)
# Total ~20-22 h. Re-running resumes; finished outputs are kept.
# Usage:  nohup bash chain_round5.sh > /workspace/chain5.log 2>&1 &
#         STAGE=quick nohup bash chain_round5.sh > /workspace/chain5.log 2>&1 &   (E3 + E4 only, ~2 h; no RAVDESS)
# Bring back ONLY: $W/out/round5/ (a few MB; see the list printed at the end).
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
VA="$(cd "$(dirname "$0")" && pwd)"; SRC="$VA/../src"; cd "$SRC"
source "$VA/lib_wait.sh"; set_threads 2>/dev/null || true
M7=Qwen/Qwen2.5-Omni-7B
PY () { echo "$W/venv_$1/bin/python"; }
O=$W/out/round5; mkdir -p $O $W/ft /tmp/smoke
fail () { echo "PRE-CHECK FAILED: $*"; exit 1; }
CR=$W/data/crema; RV=$W/data/ravdess_media
SUB=../data/subset600.csv; TEST=../data/crema_test_clips.csv
STAGE=${STAGE:-all}   # quick = pre-checks, E3 and E4 only

if [ $STAGE = quick ]; then
  echo "== STAGE=quick: E3 and E4 only (no RAVDESS, no fine-tuning)"
elif [ -n "${RAV_FROM:-}" ] && [ ! -f $RV/.done ]; then  # RAVDESS mp4s already on disk (e.g. a Kaggle mirror, Actor_XX/*.mp4)
  mkdir -p $RV; (python3 ravdess_prep.py --out $RV --from-folder "$RAV_FROM" > $W/ravdess_prep.log 2>&1 \
     && touch $RV/.done || touch $RV/.failed) &
else
  start_ravdess   # background download from Zenodo + media preparation (lib_wait.sh)
fi

echo "== P1: pre-checks $(date)"
[ -n "$(find $CR -name '1001_DFA_ANG_XX.*' 2>/dev/null | head -1)" ] || fail "CREMA-D media missing in $CR (run setup.sh)"
python -c "import torch, transformers, peft; assert torch.cuda.is_available()" || fail "main env"
for M in minicpm26 baichuan; do
  $(PY $M) -c "import torch, transformers; assert torch.cuda.is_available()" || fail "venv_$M (run setup_legacy.sh)"
done
python run_probe.py --model qwen25 --model-path $M7 --dataset crema --clips $SUB --modes V AV --conditions standard \
    --fps 6 --media $CR --out /tmp/smoke/fps6.csv --smoke 2 | tee /tmp/smoke/fps6.log || fail "6 fps smoke"
grep -q "tokens=" /tmp/smoke/fps6.log || fail "6 fps smoke printed no token counts"
for M in minicpm26 baichuan; do
  $(PY $M) run_legacy.py --model $M --dataset crema --clips $SUB --conditions standard --orders 1 2 \
      --media $CR --out /tmp/smoke/${M}_orders.csv --smoke 2 || fail "$M option-order smoke"
done
[ $STAGE = quick ] || python finetune.py --media $CR --out /tmp/smoke/ft --versions AV --seed 1 --max-train 8 --val-clips 4 --eval-every 1 \
    > /tmp/smoke/ft.log 2>&1 || { tail -20 /tmp/smoke/ft.log; fail "fine-tuning smoke"; }
echo "== P1 passed $(date)"

echo "== E3: frame rate (6 fps), Qwen2.5-Omni, 600 CREMA-D clips"
python run_probe.py --model qwen25 --model-path $M7 --dataset crema --clips $SUB --modes V AV --conditions standard \
    --fps 6 --media $CR --out $O/qwen25_fps6.csv

echo "== E4: option orders 1 and 2, MiniCPM-o 2.6 and Baichuan-Omni-1.5"
for M in minicpm26 baichuan; do
  $(PY $M) run_legacy.py --model $M --dataset crema --clips $SUB --conditions standard --orders 1 2 \
      --media $CR --out $O/${M}_orders.csv
done

if [ $STAGE = quick ]; then
  echo "== quick stage done $(date)"; ls -la $O
  echo "Bring back: tar czf /workspace/round5_quick.tgz -C $W/out round5   then DESTROY the machine"; exit 0
fi

echo "== E2a: zero-shot on RAVDESS with CREMA-D labels"
wait_media $RV || fail "RAVDESS media preparation failed (see $W/ravdess_prep.log)"
python run_probe.py --model qwen25 --model-path $M7 --dataset ravdess --label-set crema --media $RV --smoke 2 \
    --conditions standard --out /tmp/smoke/rav6.csv || fail "RAVDESS CREMA-label smoke"
python run_probe.py --model qwen25 --model-path $M7 --dataset ravdess --label-set crema --conditions standard \
    --media $RV --out $O/rav6_zs.csv

train_eval () {  # $1 name, $2.. finetune.py versions
  local N=$1; shift
  grep -q "^done; best" $W/ft/$N.log 2>/dev/null || \
    python finetune.py --media $CR --out $W/ft/$N "$@" 2>&1 | tee $W/ft/$N.log
  grep -q "^done; best" $W/ft/$N.log || { echo "training $N did not finish"; return 1; }
  cp $W/ft/$N/val_log.csv $O/val_log_$N.csv 2>/dev/null; cp $W/ft/$N/config.json $O/config_$N.json 2>/dev/null
  python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/$N/best_adapter --dataset crema --clips $TEST \
      --conditions standard --media $CR --out $O/ft_${N}_crema_test.csv
  python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/$N/best_adapter --dataset ravdess --label-set crema \
      --conditions standard --media $RV --out $O/rav6_${N}.csv
}

echo "== E1: AV-only adapters, seeds 1 and 2"
train_eval av_s1 --versions AV --seed 1
train_eval av_s2 --versions AV --seed 2

echo "== E2b: single-cue adapter, seed 0 (retrained)"
train_eval percep_s0 --versions A V --seed 0

echo "== round 5 all done $(date)"
ls -la $O
echo "Bring back: $O  (tar czf /workspace/round5.tgz -C $W/out round5)"
