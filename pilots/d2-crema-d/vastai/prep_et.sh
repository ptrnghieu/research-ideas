#!/usr/bin/env bash
# EmotionTalk test media, for the background of the job scripts: download the two archives with Hugging Face's
# parallel downloader, extract the test split locally, delete the archives. Needs HF_TOKEN (the dataset is gated).
# Writes $W/data/et_media/.done when complete, $W/data/et_media/.failed if it fails. Re-running resumes.
set -uo pipefail
W=${W:-/workspace}
cd "$(dirname "$0")/../src"
mkdir -p $W/data/et_media
[ -f $W/data/et_media/.done ] && { echo "EmotionTalk media already prepared"; exit 0; }
rm -f $W/data/et_media/.failed
if HF_XET_HIGH_PERFORMANCE=1 hf download BAAI/Emotiontalk Audio.tar Multimodal.tar --repo-type dataset --local-dir $W/data/et_tars \
   && python et_prep.py --splits test --out $W/data/et_media --tars $W/data/et_tars \
   && [ "$(ls $W/data/et_media | grep -c '_AV.mp4$')" -ge 1900 ]; then
  rm -rf $W/data/et_tars; touch $W/data/et_media/.done; echo "EmotionTalk media ready"
else
  touch $W/data/et_media/.failed; echo "EmotionTalk preparation FAILED"; exit 1
fi
