#!/usr/bin/env bash
# One-time setup on a rented GPU machine (Vast.ai, Ubuntu image with CUDA + PyTorch).
# Needs, as environment variables set in YOUR shell (never written to files in the repo):
#   HF_TOKEN                      Hugging Face read token (EmotionTalk is gated; also avoids download limits)
#   KAGGLE_USERNAME, KAGGLE_KEY   Kaggle API credentials (to download CREMA-D from Kaggle)
# Usage:  bash setup.sh            (from this folder)
set -euo pipefail
WORK=${WORK:-/workspace}
mkdir -p "$WORK/data" "$WORK/out" "$WORK/hf"
export HF_HOME="$WORK/hf"

echo "== system packages"
(apt-get update -qq && apt-get install -y -qq ffmpeg tmux git-lfs) >/dev/null || echo "apt failed (non-root?) — make sure ffmpeg is installed"

echo "== python packages (main env: Qwen2.5-Omni, Qwen3-Omni, Nemotron)"
python -m pip install -q --upgrade pip
python -m pip install -q "transformers==5.26.0" "qwen-omni-utils==0.0.9" accelerate decord soundfile librosa \
    timm einops pandas scipy requests six audioread kaggle "huggingface_hub[hf_xet]" peft
python -c "import torch, transformers; print('torch', torch.__version__, '| transformers', transformers.__version__, '| GPUs', torch.cuda.device_count())"

echo "== CREMA-D media (Kaggle dataset; file sizes checked against the official repository)"
if [ ! -d "$WORK/data/crema" ]; then
  # Kaggle credentials: KAGGLE_USERNAME + KAGGLE_KEY (classic key) or KAGGLE_API_TOKEN (new "KGAT_..." tokens).
  # No Kaggle account? Use CREMA-D's official GitLab mirror instead (see README, section 2).
  kaggle datasets download orvile/crema-d-emotional-multimodal-dataset -p "$WORK/data/crema" --unzip
fi
find "$WORK/data/crema" -name "1001_DFA_ANG_XX.flv" -o -name "1001_DFA_ANG_XX.mp3"

echo "== EmotionTalk: not prepared here (run in the background by the job scripts: prep_et.sh)"
echo "== done"
