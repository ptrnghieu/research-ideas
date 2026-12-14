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

# Containers often get only a share of the host's cores (nproc shows all of them). Without a limit, PyTorch and the
# media decoders start one thread per host core and slow each other down. Use the container's real CPU quota.
set_threads () {
  local q=0
  if [ -r /sys/fs/cgroup/cpu.max ]; then
    q=$(awk '{ if ($1 == "max") print 0; else print int($1 / $2) }' /sys/fs/cgroup/cpu.max)
  fi
  [ "$q" -gt 0 ] 2>/dev/null || q=$(nproc)
  export OMP_NUM_THREADS=$q MKL_NUM_THREADS=$q OPENBLAS_NUM_THREADS=$q NUMEXPR_NUM_THREADS=$q
  echo "== CPU threads limited to $q (container CPU quota)"
}
set_threads
