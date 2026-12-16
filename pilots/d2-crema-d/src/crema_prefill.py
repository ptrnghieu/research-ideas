"""Convert all CREMA-D clips once, in parallel, into $W/data/crema_prep (round 4 speed fix; CPU only).

prepare_media() in omni_probe.py uses this folder whenever a clip's four files are there, so later jobs no longer
convert clips one by one while the GPU waits. Files are written under a temporary name and renamed when complete.
--copy-into DIR also copies the finished files into DIR (e.g. the media folder of a job that is already running and
does not know the shared folder yet); existing files there are left alone.

  nohup python crema_prefill.py --media /workspace/data/crema --workers 4 \
      --copy-into /workspace/ft/av_s0/tmp_prep > /workspace/prefill.log 2>&1 &
"""
import argparse
import os
import random
import shutil
import subprocess
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
EXCLUDE = {"1064_IEO_DIS_MD"}


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def has_audio(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0",
                        str(f)], capture_output=True, text=True)
    return bool(r.stdout.strip())


def convert(clip, flv, mp3, out, copy_into):
    final = {"AV": out / f"{clip}_AV.mp4", "V": out / f"{clip}_V.mp4", "A": out / f"{clip}_A.wav", "AV_wav": out / f"{clip}_AV.wav"}
    if not all(p.exists() for p in final.values()):
        with tempfile.TemporaryDirectory(dir=out) as td:
            td = Path(td)
            av, v, a, avw = td / "AV.mp4", td / "V.mp4", td / "A.wav", td / "AV.wav"
            if has_audio(flv):
                run(["ffmpeg", "-y", "-i", str(flv), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "16000",
                     "-ac", "1", "-threads", "1", str(av)])
            else:
                run(["ffmpeg", "-y", "-i", str(flv), "-i", str(mp3), "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                     "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "16000", "-ac", "1", "-shortest", "-threads", "1", str(av)])
            run(["ffmpeg", "-y", "-i", str(flv), "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-threads", "1", str(v)])
            run(["ffmpeg", "-y", "-i", str(mp3), "-vn", "-ar", "16000", "-ac", "1", str(a)])
            run(["ffmpeg", "-y", "-i", str(av), "-vn", "-ar", "16000", "-ac", "1", str(avw)])
            for k, src in [("AV", av), ("V", v), ("A", a), ("AV_wav", avw)]:
                os.replace(src, final[k])
    for d in copy_into:
        d.mkdir(parents=True, exist_ok=True)
        for p in final.values():
            dst = d / p.name
            if not dst.exists():
                tmp = d / f".{p.name}.tmp{os.getpid()}"
                shutil.copyfile(p, tmp)
                os.replace(tmp, dst)
    return clip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--media", type=Path, required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--copy-into", type=Path, nargs="*", default=[])
    a = ap.parse_args()
    out = Path(os.environ.get("W", "/workspace")) / "data" / "crema_prep"
    out.mkdir(parents=True, exist_ok=True)
    flv = {p.stem: p for p in a.media.rglob("*.flv")}
    mp3 = {p.stem: p for p in a.media.rglob("*.mp3")}
    clips = sorted(set(pd.read_csv(DATA / "human_votes.csv")["clip"]) - EXCLUDE)
    split = pd.read_csv(DATA / "actor_split.csv").set_index("actor")["split"]
    actor = lambda c: int(c.split("_")[0])
    rank = {"val": 0, "train": 1, "test": 2}  # the running fine-tuning job needs validation clips first
    random.Random(0).shuffle(clips)
    clips.sort(key=lambda c: rank.get(split.get(actor(c), "test"), 3))
    t0, n = time.time(), 0
    with ProcessPoolExecutor(a.workers) as ex:
        futs = [ex.submit(convert, c, flv[c], mp3[c], out, a.copy_into) for c in clips if c in flv and c in mp3]
        for f in as_completed(futs):
            try:
                f.result()
            except Exception as e:
                print("error:", repr(e)[:200], flush=True)
            n += 1
            if n % 500 == 0:
                el = time.time() - t0
                print(f"{n}/{len(futs)} | {el / 60:.1f} min | ~{el / n * (len(futs) - n) / 60:.1f} min left", flush=True)
    (out / ".done").touch()
    print("done", n, "clips in", out)


if __name__ == "__main__":
    main()
