# Round 4 on a rented GPU: step by step

Machine: one GPU with >= 40 GB (L40S, A6000 or A100), >= 200 GB disk, Ubuntu image with CUDA 12. Run the speed test
first (`bash speedtest.sh`) and keep the machine only if it passes.

1. Clone and set up the main environment and CREMA-D (as in earlier rounds):
   `git clone -b ideas https://github.com/ptrnghieu/research-ideas && cd research-ideas/pilots/d2-crema-d/vastai`
   `bash setup.sh`            (needs KAGGLE_USERNAME / KAGGLE_KEY typed in your terminal)
2. Older-library environments for MiniCPM-o 4.5, MiniCPM-o 2.6 and Baichuan-Omni-1.5:
   `bash setup_legacy.sh`
3. EmotionTalk (optional, needed only for job 6): `export HF_TOKEN=...` in your terminal before step 4. Without it,
   job 6 is skipped and everything else still runs.
4. Start the chain:
   `nohup bash chain_round4.sh > /workspace/chain4.log 2>&1 &`
   The first ~15 minutes are pre-checks (every job type is smoke-tested on 2 items). If any check fails, the chain stops
   with "PRE-CHECK FAILED: ..." before any long job starts — send me the last 30 lines of /workspace/chain4.log.
5. Watch progress: `tail -f /workspace/chain4.log`
6. When it prints "round 4 all done", pack the results:
   `cd /workspace && tar czf round4.tgz out feats/*_crema feats/*_ravdess feats/*_et ft/av_s0/val_log.csv`
   and upload round4.tgz (Google Drive link as before).

Rough GPU time (estimate, not measured): job 1 ~2–3 h; job 2 ~2 h; job 3 ~0.5 h; job 4 ~6–8 h; job 5 ~2 h;
job 6 ~2 h. Jobs run in this priority order, so stopping early still leaves the most important results.
