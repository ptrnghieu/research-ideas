# shared helpers for the job scripts (sourced)
# wait_media <folder>: wait until <folder>/.done exists; return 1 if <folder>/.failed appears (never wait forever)
wait_media () {
  until [ -f "$1/.done" ]; do
    if [ -f "$1/.failed" ]; then echo "== $1: preparation failed; skipping the jobs that need it"; return 1; fi
    sleep 60
  done
}
start_ravdess () {
  if [ ! -f $W/data/ravdess_media/.done ] && ! pgrep -f ravdess_prep.py >/dev/null; then
    echo "== RAVDESS media: preparing in the background (log: $W/ravdess_prep.log)"
    mkdir -p $W/data/ravdess_media; rm -f $W/data/ravdess_media/.failed
    (cd "$SRC" && python3 ravdess_prep.py --out $W/data/ravdess_media > $W/ravdess_prep.log 2>&1 \
       && touch $W/data/ravdess_media/.done || touch $W/data/ravdess_media/.failed) &
  fi
}
start_et () {
  if [ ! -f $W/data/et_media/.done ] && ! pgrep -f "prep_et.sh|et_prep.py|hf download BAAI/Emotiontalk" >/dev/null; then
    echo "== EmotionTalk media: preparing in the background (log: $W/et_prep.log)"
    bash "$VA/prep_et.sh" > $W/et_prep.log 2>&1 &
  fi
}
