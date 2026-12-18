#!/usr/bin/env bash
# Environments for the omni models that need older library versions (run after setup.sh, on an RTX 4090 / A6000 /
# L40S / A100 / H100; NOT an RTX 50-series GPU, which these torch versions predate). One Python 3.10 environment per
# model, made with uv, so the pinned versions never clash:
#   /workspace/venv_minicpm45   MiniCPM-o 4.5       transformers 4.51.0
#   /workspace/venv_minicpm26   MiniCPM-o 2.6       transformers 4.44.2
#   /workspace/venv_baichuan    Baichuan-Omni-1.5   transformers 4.45.0 + flash-attn 2.6.3 (+ its demo's packages)
# All three use torch 2.4.0 (CUDA 12.4 build). Usage:  bash setup_legacy.sh
# Only some:  ENVS="minicpm26 baichuan" bash setup_legacy.sh   (each environment needs ~6 GB of disk)
set -euo pipefail
W=${W:-/workspace}
ENVS=${ENVS:-"minicpm45 minicpm26 baichuan"}
want () { [[ " $ENVS " == *" $1 "* ]]; }
export UV_CACHE_DIR=${UV_CACHE_DIR:-$W/.uv-cache}   # keep uv's cache on the large disk, not /tmp
df -h $W /tmp | sed 's/^/   /'
(apt-get update -qq && apt-get install -y -qq ffmpeg libcairo2) >/dev/null || echo "apt failed — make sure ffmpeg and libcairo2 are installed"
command -v uv >/dev/null || python -m pip install -q uv
TORCH=(--index-url https://download.pytorch.org/whl/cu124 --extra-index-url https://pypi.org/simple
       "torch==2.4.0" "torchaudio==2.4.0" "torchvision==0.19.0")
COMMON=(accelerate decord soundfile librosa pillow pandas scipy "numpy<2" requests huggingface_hub)

mk () {  # $1 = env name, rest = extra packages
  local env=$W/$1; shift
  if [ -f $env/.ok ]; then echo "== $env exists"; return; fi
  rm -rf $env   # remove a half-built environment from an earlier failed run
  echo "== making $env"
  uv venv -q -p 3.10 $env
  VIRTUAL_ENV=$env uv pip install -q "${TORCH[@]}" "${COMMON[@]}" "$@"
  touch $env/.ok
}
want minicpm45 && mk venv_minicpm45 "transformers==4.51.0" "vector-quantize-pytorch==1.18.5" "vocos==0.1.0" "minicpmo-utils==1.0.7" "setuptools<70"
want minicpm26 && mk venv_minicpm26 "transformers==4.44.2" "vector-quantize-pytorch==1.18.5" "vocos==0.1.0"
want baichuan && mk venv_baichuan "transformers==4.45.0" diffusers einops omegaconf easydict fire ujson av imagesize \
    cairosvg opencv-python-headless packaging ninja wheel
if want baichuan && ! $W/venv_baichuan/bin/python -c "import deepspeed" 2>/dev/null; then  # builds against the installed torch
  VIRTUAL_ENV=$W/venv_baichuan uv pip install -q setuptools psutil py-cpuinfo pydantic hjson
  VIRTUAL_ENV=$W/venv_baichuan uv pip install -q --no-build-isolation "deepspeed==0.14.4"
fi
# flash-attn: Baichuan's encoders call it directly; MiniCPM-o's remote code is refused by transformers' import check
# without it (it is only used optionally there; the probes run with sdpa attention)
for e in venv_baichuan venv_minicpm26 venv_minicpm45; do
  want ${e#venv_} || continue
  if ! $W/$e/bin/python -c "import flash_attn" 2>/dev/null; then
    echo "== flash-attn 2.6.3 for $e (prebuilt wheel for torch 2.4 / CUDA 12 / Python 3.10)"
    VIRTUAL_ENV=$W/$e uv pip install -q \
      "https://github.com/Dao-AILab/flash-attention/releases/download/v2.6.3/flash_attn-2.6.3+cu123torch2.4cxx11abiFALSE-cp310-cp310-linux_x86_64.whl"
  fi
done
# MiniCPM-o 4.5's model code imports the `minicpmo` package (transformers refuses to load it otherwise);
# minicpmo-utils pins librosa 0.9.0, which needs pkg_resources (setuptools)
! want minicpm45 || $W/venv_minicpm45/bin/python -c "import minicpmo, librosa" 2>/dev/null || \
  VIRTUAL_ENV=$W/venv_minicpm45 uv pip install -q "minicpmo-utils==1.0.7" "setuptools<70"
for e in venv_minicpm45 venv_minicpm26 venv_baichuan; do
  want ${e#venv_} || continue
  $W/$e/bin/python -c "import torch, transformers; print('$e', 'torch', torch.__version__, '| transformers', transformers.__version__, '| CUDA', torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else '')"
done
! want baichuan || $W/venv_baichuan/bin/python -c "import flash_attn; print('flash-attn', flash_attn.__version__)"
echo "== done"
