#!/usr/bin/env bash
# Extra D2 perspectives for one model (plan: pilots/2026-12-11-d2-perspectives-plan.md). Run on the machine that runs
# that model's main jobs, after them:  nohup bash chain_perspectives.sh <model> > /workspace/persp_<model>.log 2>&1 &
#   <model> = qwen25 | qwen3 (main environment, run_probe.py) | minicpm45 | minicpm26 | baichuan (own environment, run_legacy.py)
#   a  cue reliability: voice noise at SNR 20/10/5/0 dB (A, AV); face blur sigma 2/4/8 px (V, AV)      CREMA-D 600 subset
#   b  conflicting cues: face of one emotion + voice of another, same actor and sentence (AV)            1,220 pairs
#   d  prompt in Chinese: CREMA-D 600 subset (A, V, AV) and EmotionTalk test (T, A, V, AV), standard prompt
#   e  less evidence: clips cut to 0.5 / 1.0 / 1.5 s (A, V, AV)                                         CREMA-D 600 subset
# Unmanipulated references come from the main runs. Resumable.
set -uo pipefail
MODEL=${1:?usage: bash chain_perspectives.sh <qwen25|qwen3|minicpm45|minicpm26|baichuan>}
PARTS=${PARTS:-a b d e}   # e.g. PARTS="a b" runs only cue reliability and conflicting cues
has () { [[ " $PARTS " == *" $1 "* ]]; }
source /venv/main/bin/activate 2>/dev/null || true
export W=${W:-/workspace} HF_HOME=${HF_HOME:-/workspace/hf}
cd "$(dirname "$0")/../src"
mkdir -p $W/out/persp
case $MODEL in
  qwen25) RUN=(python run_probe.py --model qwen25 --model-path Qwen/Qwen2.5-Omni-7B) ;;
  qwen3)  RUN=(python run_probe.py --model qwen3 --model-path Qwen/Qwen3-Omni-30B-A3B-Instruct) ;;
  minicpm45|minicpm26|baichuan) RUN=($W/venv_$MODEL/bin/python run_legacy.py --model $MODEL) ;;
  *) echo "unknown model $MODEL"; exit 1 ;;
esac
SUB=(--dataset crema --clips ../data/subset600.csv --conditions standard --media $W/data/crema)
O=$W/out/persp/$MODEL

if has a; then
  echo "== a: cue reliability"
  for s in 20 10 5 0; do "${RUN[@]}" "${SUB[@]}" --variant noise:$s --modes A AV --out ${O}_noise$s.csv; done
  for b in 2 4 8; do "${RUN[@]}" "${SUB[@]}" --variant blur:$b --modes V AV --out ${O}_blur$b.csv; done
fi
if has b; then
  echo "== b: conflicting cues"
  "${RUN[@]}" --dataset crema --pairs ../data/conflict_pairs.csv --conditions standard --media $W/data/crema --out ${O}_pairs.csv
fi
if has d; then
  echo "== d: Chinese prompt"
  "${RUN[@]}" "${SUB[@]}" --lang zh --out ${O}_zh_crema600.csv
  [ -f $W/data/et_media/.done ] && "${RUN[@]}" --dataset et --conditions standard --lang zh --media $W/data/et_media --out ${O}_zh_et.csv
fi
if has e; then
  echo "== e: less evidence"
  for t in 0.5 1.0 1.5; do "${RUN[@]}" "${SUB[@]}" --variant trunc:$t --out ${O}_trunc$t.csv; done
fi
echo "== perspectives done for $MODEL"; ls -la $W/out/persp
