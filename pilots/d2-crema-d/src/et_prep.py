"""Prepare EmotionTalk media for the D2 runs (CPU only; run once, e.g. as a Kaggle notebook).

Streams the dataset's tar archives from Hugging Face (gated: needs an HF token with access to
BAAI/Emotiontalk) and keeps only the clips we need, so nothing large is stored:
  Audio.tar      -> <out>/<clip>_A.wav    16 kHz mono (what audio-only annotators heard)
  Multimodal.tar -> <out>/<clip>_AV.mp4   shrunk to fit 640 px on the long side, H.264 + AAC 16 kHz mono
                    <out>/<clip>_V.mp4    same video, audio removed (what silent-video annotators saw)
                    <out>/<clip>_AV.wav   16 kHz mono sound track of the AV video
The original videos are 1080x1920 portrait; shrinking keeps GPU memory close to the CREMA-D runs.

EmotionTalk: Sun et al. (2025), arXiv:2505.23018, CC BY-NC-SA 4.0 (non-commercial use only).
"""

from __future__ import annotations

import subprocess
import tarfile
import time
from pathlib import Path

HF = "https://huggingface.co/datasets/BAAI/Emotiontalk/resolve/main"
MAX_SIDE = 640


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def convert_wav(src: Path, dst: Path) -> None:
    _run(["ffmpeg", "-y", "-i", str(src), "-vn", "-ar", "16000", "-ac", "1", str(dst)])


def convert_video(src: Path, out_dir: Path, clip: str) -> None:
    av, v, av_wav = out_dir / f"{clip}_AV.mp4", out_dir / f"{clip}_V.mp4", out_dir / f"{clip}_AV.wav"
    # fit inside MAX_SIDE x MAX_SIDE, keep aspect ratio, even dimensions for H.264
    scale = f"scale='if(gt(iw,ih),{MAX_SIDE},-2)':'if(gt(iw,ih),-2,{MAX_SIDE})'"
    _run(["ffmpeg", "-y", "-i", str(src), "-vf", scale, "-c:v", "libx264", "-preset", "veryfast",
          "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "16000", "-ac", "1", str(av)])
    _run(["ffmpeg", "-y", "-i", str(av), "-an", "-c:v", "copy", str(v)])
    _run(["ffmpeg", "-y", "-i", str(av), "-vn", "-ar", "16000", "-ac", "1", str(av_wav)])


def stream_members(fileobj, wanted: set[str], suffix: str):
    """Yield (clip, member, extracted file object) for tar members whose clip id is wanted."""
    with tarfile.open(fileobj=fileobj, mode="r|") as tf:
        for m in tf:
            if not m.isfile() or not m.name.endswith(suffix):
                continue
            clip = Path(m.name).stem
            if clip in wanted:
                yield clip, m, tf.extractfile(m)


def open_hf(name: str, token: str):
    import requests

    r = requests.get(f"{HF}/{name}", headers={"Authorization": f"Bearer {token}"}, stream=True, timeout=120)
    r.raise_for_status()
    r.raw.decode_content = True
    return r


def prepare(clips: list[str], out_dir: Path, token: str, tmp: Path, log=print, tars: Path | None = None) -> dict[str, int]:
    """tars: optional folder holding Audio.tar and Multimodal.tar downloaded beforehand (e.g. with `hf download`,
    much faster than streaming on some machines); otherwise the archives are streamed from Hugging Face."""
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)
    wanted = set(clips)
    counts = {}
    for archive, suffix, kind in [("Audio.tar", ".wav", "A"), ("Multimodal.tar", ".mp4", "AV")]:
        todo = {c for c in wanted if not (out_dir / f"{c}_{kind}.{'wav' if kind == 'A' else 'mp4'}").exists()}
        log(f"{archive}: {len(todo)} clips to extract")
        if not todo:
            counts[archive] = 0
            continue
        t0, n = time.time(), 0
        local = tars / archive if tars is not None else None
        r = open(local, "rb") if local is not None and local.exists() else open_hf(archive, token)
        log(f"  reading {'local file ' + str(local) if hasattr(r, 'name') else 'stream from Hugging Face'}")
        for clip, m, f in stream_members(r if hasattr(r, "name") else r.raw, todo, suffix):
            raw = tmp / f"{clip}{suffix}"
            raw.write_bytes(f.read())
            try:
                if kind == "A":
                    convert_wav(raw, out_dir / f"{clip}_A.wav")
                else:
                    convert_video(raw, out_dir, clip)
                n += 1
            except subprocess.CalledProcessError as e:
                log(f"convert failed: {clip}: {e}")
            raw.unlink()
            if n % 200 == 0:
                log(f"  {archive}: {n}/{len(todo)} ({time.time() - t0:.0f}s)")
            if n == len(todo):
                break  # all found: stop reading the rest of the archive
        r.close()
        counts[archive] = n
        log(f"{archive}: extracted {n} in {time.time() - t0:.0f}s")
    return counts


if __name__ == "__main__":
    import argparse
    import os

    import pandas as pd

    ap = argparse.ArgumentParser(description="Prepare EmotionTalk media (see the module docstring)")
    ap.add_argument("--splits", nargs="+", default=["test"])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--tars", type=Path, default=None, help="folder with Audio.tar and Multimodal.tar (local)")
    ap.add_argument("--tmp", type=Path, default=None)
    a = ap.parse_args()
    v = pd.read_csv(Path(__file__).parent.parent / "data" / "emotiontalk_votes.csv")
    clips = sorted(v[v["split"].isin(a.splits)]["clip"].unique())
    print(len(clips), "clips;", prepare(clips, a.out, os.environ.get("HF_TOKEN", ""), a.tmp or a.out.parent / "et_raw", tars=a.tars))
