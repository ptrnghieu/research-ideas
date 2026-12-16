#!/usr/bin/env bash
# Round 4, tier 1 (pre-registration: pilots/2026-12-16-d2-round4-preregistration.md). ONE machine, >= 40 GB GPU
# (L40S / A6000 / A100), all four models. Prerequisites: setup.sh (main env, CREMA-D media) and setup_legacy.sh
# (venv_minicpm45, venv_minicpm26, venv_baichuan). RAVDESS and EmotionTalk media are prepared in the background here.
#
#   P1 pre-checks on CREMA-D (~10 min), then job 1 while the RAVDESS media are prepared; P2 pre-checks on RAVDESS
#      before jobs 2-6. Every job type is smoke-tested on 2 items first; the chain stops on the first failure.
#   1  AV-only adapter control: Qwen2.5-Omni-7B, LoRA on AV clips only (seed 0) -> test actors (A, V, AV)
#   2  conflicting cues: RAVDESS pairs for all 4 models; CREMA-D pairs for MiniCPM-o 4.5
#   3  degraded face: MiniCPM-o 4.5, CREMA-D 600 subset, blur sigma 2/4/8 (V, AV)
#   4  probing features, CREMA-D: MiniCPM-o 4.5, MiniCPM-o 2.6, Baichuan-Omni-1.5 (Qwen2.5-Omni already done)
#   5  probing features, RAVDESS: all 4 models
#   6  probing features, EmotionTalk test split: all 4 models (only if the EmotionTalk media are ready)
# Usage:  nohup bash chain_round4.sh > /workspace/chain4.log 2>&1 &     Re-running resumes; finished outputs are kept.
# Bring back: $W/out/*  $W/out/persp/*  and  $W/feats/*/feats_*.npz  (see the list printed at the end).
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
VA="$(cd "$(dirname "$0")" && pwd)"; SRC="$VA/../src"; cd "$SRC"
source "$VA/lib_wait.sh"; set_threads 2>/dev/null || true
M7=Qwen/Qwen2.5-Omni-7B
PY () { echo "$W/venv_$1/bin/python"; }
mkdir -p $W/out/persp $W/ft $W/feats /tmp/smoke
fail () { echo "PRE-CHECK FAILED: $*"; exit 1; }
CR=$W/data/crema; RV=$W/data/ravdess_media; ET=$W/data/et_media

start_ravdess; start_et   # background media preparation (lib_wait.sh)

echo "== P1: pre-checks that need only CREMA-D (RAVDESS media are prepared meanwhile)"
[ -n "$(find $CR -name '1001_DFA_ANG_XX.*' 2>/dev/null | head -1)" ] || fail "CREMA-D media missing in $CR (run setup.sh)"
python -c "import torch, transformers, peft; assert torch.cuda.is_available()" || fail "main env"
for M in minicpm45 minicpm26 baichuan; do
  $(PY $M) -c "import torch, transformers; assert torch.cuda.is_available()" || fail "venv_$M (run setup_legacy.sh)"
done
feat_smoke () {  # $1 model, $2 dataset, $3 media folder
  $(PY $1) extract_features_legacy.py --model $1 --dataset $2 --media $3 --out /tmp/smoke/$1_$2 --smoke 2 \
      | tee /tmp/smoke/$1_$2.log || fail "$1 $2 feature smoke"
  if [ $1 != baichuan ]; then
    grep -E " (A|AV) tokens" /tmp/smoke/$1_$2.log | grep -q "audio positions 0 " && fail "$1 $2: no audio positions"
    grep -E " (V|AV) tokens" /tmp/smoke/$1_$2.log | grep -q "image positions 0 " && fail "$1 $2: no image positions"
  fi
  return 0
}
for M in minicpm45 minicpm26 baichuan; do feat_smoke $M crema $CR; done
$(PY minicpm45) run_legacy.py --model minicpm45 --dataset crema --pairs ../data/conflict_pairs.csv --conditions standard \
    --media $CR --out /tmp/smoke/m45_pairs.csv --smoke 2 || fail "MiniCPM-o 4.5 CREMA-D pairs smoke"
echo "== P1 passed $(date)"

echo "== 1: AV-only adapter (Qwen2.5-Omni-7B, seed 0)"
grep -q "^done; best" $W/ft/av_s0.log 2>/dev/null || \
  python finetune.py --media $CR --out $W/ft/av_s0 --versions AV --seed 0 2>&1 | tee $W/ft/av_s0.log
cp $W/ft/av_s0/val_log.csv $W/out/val_log_av_s0.csv 2>/dev/null; cp $W/ft/av_s0/config.json $W/out/config_av_s0.json 2>/dev/null
python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/av_s0/best_adapter --dataset crema \
    --clips ../data/crema_test_clips.csv --conditions standard --media $CR --out $W/out/ft_av_s0_crema_test.csv

echo "== P2: pre-checks that need RAVDESS"
wait_media $RV || fail "RAVDESS media preparation failed (see $W/ravdess_prep.log)"
python run_probe.py --model qwen25 --model-path $M7 --dataset ravdess --pairs ../data/conflict_pairs_ravdess.csv \
    --conditions standard --media $RV --out /tmp/smoke/q_pairs.csv --smoke 2 || fail "Qwen2.5-Omni RAVDESS pairs smoke"
python extract_features.py --model qwen25 --model-path $M7 --dataset ravdess --media $RV --clips <(echo clip; \
    head -3 ../data/ravdess_votes.csv | tail -2 | cut -d, -f1) --out /tmp/smoke/q_feats || fail "Qwen2.5-Omni feature smoke"
for M in minicpm45 minicpm26 baichuan; do
  $(PY $M) run_legacy.py --model $M --dataset ravdess --pairs ../data/conflict_pairs_ravdess.csv --conditions standard \
      --media $RV --out /tmp/smoke/${M}_pairs.csv --smoke 2 || fail "$M RAVDESS pairs smoke"
  feat_smoke $M ravdess $RV
done
echo "== P2 passed $(date)"

echo "== 2: conflicting cues"
python run_probe.py --model qwen25 --model-path $M7 --dataset ravdess --pairs ../data/conflict_pairs_ravdess.csv \
    --conditions standard --media $RV --out $W/out/persp/qwen25_pairs_ravdess.csv
for M in minicpm45 minicpm26 baichuan; do
  $(PY $M) run_legacy.py --model $M --dataset ravdess --pairs ../data/conflict_pairs_ravdess.csv --conditions standard \
      --media $RV --out $W/out/persp/${M}_pairs_ravdess.csv
done
$(PY minicpm45) run_legacy.py --model minicpm45 --dataset crema --pairs ../data/conflict_pairs.csv --conditions standard \
    --media $CR --out $W/out/persp/minicpm45_pairs.csv

echo "== 3: degraded face, MiniCPM-o 4.5"
for b in 2 4 8; do
  $(PY minicpm45) run_legacy.py --model minicpm45 --dataset crema --clips ../data/subset600.csv --conditions standard \
      --variant blur:$b --modes V AV --media $CR --out $W/out/persp/minicpm45_blur$b.csv
done

echo "== 4: probing features, CREMA-D"
for M in minicpm45 minicpm26 baichuan; do
  $(PY $M) extract_features_legacy.py --model $M --dataset crema --media $CR --out $W/feats/${M}_crema
done

echo "== 5: probing features, RAVDESS"
python extract_features.py --model qwen25 --model-path $M7 --dataset ravdess --media $RV --out $W/feats/qwen25_ravdess
for M in minicpm45 minicpm26 baichuan; do
  $(PY $M) extract_features_legacy.py --model $M --dataset ravdess --media $RV --out $W/feats/${M}_ravdess
done

echo "== 6: probing features, EmotionTalk test split"
if wait_media $ET; then
  python extract_features.py --model qwen25 --model-path $M7 --dataset et --media $ET --out $W/feats/qwen25_et
  for M in minicpm45 minicpm26 baichuan; do
    $(PY $M) extract_features_legacy.py --model $M --dataset et --media $ET --out $W/feats/${M}_et
  done
fi

echo "== round 4 all done $(date)"; ls -la $W/out $W/out/persp; du -sh $W/feats/*
