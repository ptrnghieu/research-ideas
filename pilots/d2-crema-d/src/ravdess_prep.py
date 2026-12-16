"""Prepare RAVDESS speech media for the D2 runs (CPU; run once on the rented machine, ~14 GB download).

Downloads from Zenodo (record 1188976; CC BY-NC-SA 4.0): Audio_Speech_Actors_01-24.zip and
Video_Speech_Actor_01..24.zip, one actor at a time (each zip is deleted after conversion), and writes for each
recording (clip id = "R" + filename without the modality field, as in ../data/ravdess_votes.csv):
  <out>/<clip>_A.wav    16 kHz mono, from the audio-only file (03-...) that audio-only raters heard
  <out>/<clip>_V.mp4    from the video-only file (02-...) that silent-video raters saw, 640x360, H.264
  <out>/<clip>_AV.mp4   from the audio-video file (01-...), 640x360, H.264 + AAC 16 kHz mono
  <out>/<clip>_AV.wav   16 kHz mono sound track of the AV file
The originals are 1280x720; 640x360 keeps GPU memory close to the CREMA-D runs.

Run:  python ravdess_prep.py --out /workspace/data/ravdess_media
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import time
import zipfile
from pathlib import Path

ZENODO = "https://zenodo.org/api/records/1188976/files/{}/content"


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


URLS = [ZENODO, "https://zenodo.org/records/1188976/files/{}?download=1"]


def download(name, dst: Path, attempts=30):
    """Download with resume (Zenodo cuts long transfers: curl exit 18; it also rate-limits: HTTP 429).
    Alternates between two Zenodo URL forms, backs off up to 5 minutes, logs every failed attempt."""
    if dst.exists():
        return dst
    part = Path(str(dst) + ".part")
    for i in range(attempts):
        url = URLS[i % len(URLS)].format(name)
        r = subprocess.run(["curl", "-sL", "--retry", "3", "-C", "-", "-o", str(part), "-w", "%{http_code}", url],
                           capture_output=True, text=True)
        code = r.stdout.strip()[-3:]
        if r.returncode == 0 and code in ("200", "206"):
            try:
                zipfile.ZipFile(part).close()  # complete and readable
                part.rename(dst)
                return dst
            except zipfile.BadZipFile:
                pass  # incomplete although curl ended: resume on the next attempt
        if code == "416":  # resume range not satisfiable: the .part is broken, start over
            part.unlink(missing_ok=True)
        size = part.stat().st_size / 2 ** 20 if part.exists() else 0
        wait = min(300, 15 * (i + 1))
        print(f"  {name}: attempt {i + 1} failed (curl {r.returncode}, HTTP {code}, {size:.0f} MB so far); retry in {wait}s",
              flush=True)
        time.sleep(wait)
    raise RuntimeError(f"download failed after {attempts} attempts: {name}")


def clip_id(path: Path):
    return "R" + path.stem.split("-", 1)[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--tmp", type=Path, default=None)
    ap.add_argument("--actors", nargs="+", type=int, default=list(range(1, 25)), help="(testing) only these actors' videos")
    ap.add_argument("--from-folder", type=Path, default=None,
                    help="read the original video mp4s from this folder (e.g. a Kaggle mirror, Actor_XX/*.mp4) instead of Zenodo")
    a = ap.parse_args()
    tmp = a.tmp or a.out.parent / "ravdess_raw"
    a.out.mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)

    if len(list(a.out.glob("*_A.wav"))) < 1440:  # skip on a restart once all voice-only files exist
      z = download("Audio_Speech_Actors_01-24.zip", tmp / "audio.zip")
      with zipfile.ZipFile(z) as zf:
        for m in zf.namelist():
            p = Path(m)
            if p.suffix == ".wav" and p.name.startswith("03-01-"):
                dst = a.out / f"{clip_id(p)}_A.wav"
                if not dst.exists():
                    src = tmp / p.name
                    src.write_bytes(zf.read(m))
                    run(["ffmpeg", "-y", "-i", str(src), "-ar", "16000", "-ac", "1", str(dst)])
                    src.unlink()
      z.unlink()
    print("audio done:", len(list(a.out.glob("*_A.wav"))), flush=True)

    scale = ["-vf", "scale=640:-2", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p"]
    for actor in a.actors:
        if len(list(a.out.glob(f"R*-{actor:02d}_AV.mp4"))) == 60 and len(list(a.out.glob(f"R*-{actor:02d}_V.mp4"))) == 60:
            continue
        if a.from_folder:
            files = sorted(a.from_folder.rglob(f"Actor_{actor:02d}/*.mp4"))
            assert len(files) == 120, f"actor {actor:02d}: expected 120 mp4s in {a.from_folder}, found {len(files)}"
            items = [(Path(f.name), f.read_bytes) for f in files]
            z = None
        else:
            z = download(f"Video_Speech_Actor_{actor:02d}.zip", tmp / f"video_{actor:02d}.zip")
            zf = zipfile.ZipFile(z)
            items = [(Path(m), (lambda m=m: zf.read(m))) for m in zf.namelist()]
        for p, read in items:
            if p.suffix != ".mp4" or p.name.split("-")[1] != "01":
                continue
            c, src = clip_id(p), tmp / p.name
            kind = {"01": "AV", "02": "V"}.get(p.name[:2])
            if kind is None or (a.out / f"{c}_{kind}.mp4").exists():
                continue
            src.write_bytes(read())
            if kind == "AV":
                run(["ffmpeg", "-y", "-i", str(src), *scale, "-c:a", "aac", "-ar", "16000", "-ac", "1", str(a.out / f"{c}_AV.mp4")])
                run(["ffmpeg", "-y", "-i", str(a.out / f"{c}_AV.mp4"), "-vn", "-ar", "16000", "-ac", "1", str(a.out / f"{c}_AV.wav")])
            else:
                run(["ffmpeg", "-y", "-i", str(src), *scale, "-an", str(a.out / f"{c}_V.mp4")])
            src.unlink()
        if z is not None:
            zf.close(); z.unlink()
        print(f"actor {actor:02d} done", flush=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print({k: len(list(a.out.glob(f"*_{k}"))) for k in ["A.wav", "V.mp4", "AV.mp4", "AV.wav"]}, "(expect 1440 each)")


if __name__ == "__main__":
    main()
