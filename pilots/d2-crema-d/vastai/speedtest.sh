#!/usr/bin/env bash
# Run FIRST on a newly rented machine (about 2 minutes). Measures download speed from the three places the jobs
# download from. If Hugging Face is slow, destroy the machine and rent another one: that costs cents, a slow machine
# costs hours. Needs HF_TOKEN (EmotionTalk is gated).
set -uo pipefail
mb () { awk -v b="$1" 'BEGIN{printf "%.1f", b/1048576}'; }
t () {  # $1 label, $2 url, $3 bytes (0 = whole file), rest = curl options
  local label=$1 url=$2 n=$3; shift 3
  local range=(); [ "$n" -gt 0 ] && range=(-r 0-$((n-1)))
  local s; s=$(curl -sL --max-time 60 "${range[@]}" "$@" -o /dev/null -w '%{speed_download}' "$url" 2>/dev/null || echo 0)
  printf "%-34s %8s MB/s\n" "$label" "$(mb "${s%.*}")" >&2; echo "${s%.*}"
}
echo "Download speed (60 s max per test):"
HF=$(t "Hugging Face, EmotionTalk (gated)" "https://huggingface.co/datasets/BAAI/Emotiontalk/resolve/main/Audio.tar" 300000000 -H "Authorization: Bearer ${HF_TOKEN:-}" | tail -1)
HM=$(t "Hugging Face, model weights" "https://huggingface.co/Qwen/Qwen2.5-Omni-7B/resolve/main/model-00001-of-00005.safetensors" 300000000 | tail -1)
ZE=$(t "Zenodo, RAVDESS" "https://zenodo.org/api/records/1188976/files/Audio_Speech_Actors_01-24.zip/content" 200000000 | tail -1)
low=$(( (HF < HM ? HF : HM) / 1048576 ))
echo
if [ "$low" -ge 20 ]; then echo "VERDICT: good (Hugging Face >= 20 MB/s). Go on with setup."
elif [ "$low" -ge 8 ]; then echo "VERDICT: usable but slow (Hugging Face ${low} MB/s): model downloads will take a while. Your call."
else echo "VERDICT: too slow (Hugging Face ${low} MB/s). Destroy this machine and rent another one."; fi
[ $(( ZE / 1048576 )) -lt 5 ] && echo "Note: Zenodo (RAVDESS) is slow here; RAVDESS is prepared in the background, so this only delays the RAVDESS jobs."
