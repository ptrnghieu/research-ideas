#!/usr/bin/env bash
# Round 4 (claim map 2026-12-16): three GPU jobs on ONE machine (>= 40 GB GPU, e.g. L40S / A6000 / A100).
# Prerequisites: setup.sh done (main env + CREMA-D media at $W/data/crema) and setup_legacy.sh done (venv_minicpm45).
#   P  pre-checks (a few minutes): imports, CREMA-D media present, 3-clip smokes for every job. Stops on any failure.
#   1  AV-only adapter control: Qwen2.5-Omni-7B LoRA trained on AV clips only (seed 0) -> eval on test actors (A, V, AV)
#   2  MiniCPM-o 4.5 conflicting cues: 1,020 + 200 dubbed pairs (AV)
#   3  MiniCPM-o 4.5 probing features: all CREMA-D clips (A, V, AV)
# Usage:  nohup bash chain_round4.sh > /workspace/chain4.log 2>&1 &      Re-running resumes; finished jobs are kept.
# Results to bring back: $W/out/ft_av_s0_crema_test.csv, $W/out/val_log_av_s0.csv, $W/out/config_av_s0.json,
#                        $W/out/persp/minicpm45_pairs.csv, $W/feats/minicpm45_crema/feats_{A,V,AV}.npz
set -uo pipefail
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
source ../vastai/lib_wait.sh 2>/dev/null && set_threads 2>/dev/null || true
M7=Qwen/Qwen2.5-Omni-7B
PY45=$W/venv_minicpm45/bin/python
mkdir -p $W/out/persp $W/ft $W/feats
fail () { echo "PRE-CHECK FAILED: $*"; exit 1; }

echo "== P: pre-checks"
[ -n "$(find $W/data/crema -name '1001_DFA_ANG_XX.*' 2>/dev/null | head -1)" ] || fail "CREMA-D media missing in $W/data/crema"
python -c "import torch, transformers, peft; assert torch.cuda.is_available()" || fail "main env (torch/transformers/peft/GPU)"
$PY45 -c "import torch, transformers, minicpmo; assert torch.cuda.is_available()" || fail "venv_minicpm45 (run setup_legacy.sh)"
python run_probe.py --model qwen25 --model-path $M7 --dataset crema --media $W/data/crema --conditions standard --smoke 2 \
    || fail "Qwen2.5-Omni smoke"
$PY45 run_legacy.py --model minicpm45 --dataset crema --pairs ../data/conflict_pairs.csv --conditions standard \
    --media $W/data/crema --out /tmp/smoke_pairs.csv --smoke 2 || fail "MiniCPM-o 4.5 pairs smoke"
$PY45 extract_features_minicpm.py --media $W/data/crema --out /tmp/smoke_feats --smoke 2 | tee /tmp/smoke_feats.log \
    || fail "MiniCPM-o 4.5 feature smoke"
grep -E " (A|AV) tokens" /tmp/smoke_feats.log | grep -q "audio positions 0 " \
    && fail "MiniCPM-o 4.5 features: no audio positions found for A/AV (see /tmp/smoke_feats.log)"
grep -E " (V|AV) tokens" /tmp/smoke_feats.log | grep -q "image positions 0 " \
    && fail "MiniCPM-o 4.5 features: no image positions found for V/AV (see /tmp/smoke_feats.log)"
echo "== pre-checks passed"

echo "== 1: AV-only adapter (Qwen2.5-Omni-7B, seed 0)"
if ! grep -q "^done; best" $W/ft/av_s0.log 2>/dev/null; then
  python finetune.py --media $W/data/crema --out $W/ft/av_s0 --versions AV --seed 0 2>&1 | tee $W/ft/av_s0.log
fi
cp $W/ft/av_s0/val_log.csv $W/out/val_log_av_s0.csv 2>/dev/null; cp $W/ft/av_s0/config.json $W/out/config_av_s0.json 2>/dev/null
python run_probe.py --model qwen25 --model-path $M7 --lora $W/ft/av_s0/best_adapter --dataset crema \
    --clips ../data/crema_test_clips.csv --conditions standard --media $W/data/crema --out $W/out/ft_av_s0_crema_test.csv

echo "== 2: MiniCPM-o 4.5 conflicting cues"
PARTS="b" bash ../vastai/chain_perspectives.sh minicpm45

echo "== 3: MiniCPM-o 4.5 probing features"
$PY45 extract_features_minicpm.py --media $W/data/crema --out $W/feats/minicpm45_crema

echo "== round 4 all done"; ls -la $W/out $W/out/persp $W/feats/minicpm45_crema
