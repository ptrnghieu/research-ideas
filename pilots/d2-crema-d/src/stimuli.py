"""Stimulus manipulations for the extra D2 perspectives (plan: ../../2026-12-11-d2-perspectives-plan.md).

Every probe reads a clip as a media dict {"A": voice-only wav, "V": silent mp4, "AV": mp4, "AV_wav": the AV sound track}
(all models take the AV sound from AV_wav and the frames from the AV mp4). A variant writes new files and returns a
new dict, so every model gets byte-identical stimuli. Variants (string spec, as passed with --variant):

  noise:<snr_db>   white Gaussian noise added to the voice at the given SNR (dB), in A and AV (face untouched)
  blur:<sigma>     Gaussian blur of the face video (sigma in pixels, at the clip's own resolution), in V and AV
  trunc:<seconds>  every version cut to its first <seconds>
  (conflicting cues are built with dub(): the face of one clip with the voice of another)

Noise is seeded by clip id and level, so re-runs give the same stimuli.
"""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import numpy as np


def _run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def _read(path):
    import soundfile as sf

    y, sr = sf.read(str(path), dtype="float32")
    return (y.mean(1) if y.ndim > 1 else y), sr


def _write(path, y, sr):
    import soundfile as sf

    sf.write(str(path), np.clip(y, -1, 1), sr)


def add_noise(src: Path, dst: Path, snr_db: float, seed_key: str):
    y, sr = _read(src)
    p_sig = float(np.mean(y ** 2)) + 1e-12
    rng = np.random.default_rng(int(hashlib.md5(seed_key.encode()).hexdigest()[:8], 16))
    noise = rng.standard_normal(len(y)).astype(np.float32) * np.sqrt(p_sig / 10 ** (snr_db / 10))
    _write(dst, y + noise, sr)


def _mux(video: Path, wav: Path, dst: Path):
    """Video stream of `video` + `wav` as sound, cut or padded (silence) to the video's length."""
    _run(["ffmpeg", "-y", "-i", str(video), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
          "-af", "apad", "-shortest", "-c:a", "aac", "-ar", "16000", "-ac", "1", str(dst)])


def _video_seconds(video: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                         capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def apply_variant(media: dict, clip: str, spec: str | None, out_dir: Path) -> dict:
    if not spec:
        return media
    kind, val = spec.split(":", 1)
    out_dir.mkdir(parents=True, exist_ok=True)
    tag = f"{clip}__{kind}{val}"
    new = {k: out_dir / f"{tag}_{k}{Path(v).suffix}" for k, v in media.items()}
    if all(p.exists() for p in new.values()):
        return new
    if kind == "noise":
        snr = float(val)
        add_noise(media["A"], new["A"], snr, f"{clip}/A/{snr}")
        add_noise(media["AV_wav"], new["AV_wav"], snr, f"{clip}/AV/{snr}")
        _run(["cp", str(media["V"]), str(new["V"])])
        _mux(media["AV"], new["AV_wav"], new["AV"])
    elif kind == "blur":
        s = float(val)
        _run(["ffmpeg", "-y", "-i", str(media["V"]), "-vf", f"gblur=sigma={s}", "-c:v", "libx264", "-pix_fmt", "yuv420p",
              "-an", str(new["V"])])
        _run(["ffmpeg", "-y", "-i", str(media["AV"]), "-vf", f"gblur=sigma={s}", "-c:v", "libx264", "-pix_fmt", "yuv420p",
              "-c:a", "copy", str(new["AV"])])
        _run(["cp", str(media["A"]), str(new["A"])])
        _run(["cp", str(media["AV_wav"]), str(new["AV_wav"])])
    elif kind == "trunc":
        t = float(val)
        for k in ["A", "AV_wav"]:
            y, sr = _read(media[k])
            _write(new[k], y[: int(t * sr)], sr)
        for k in ["V", "AV"]:
            _run(["ffmpeg", "-y", "-i", str(media[k]), "-t", str(t), "-c:v", "libx264", "-pix_fmt", "yuv420p"]
                 + (["-c:a", "aac", "-ar", "16000", "-ac", "1"] if k == "AV" else ["-an"]) + [str(new[k])])
    else:
        raise ValueError(f"unknown variant {spec}")
    return new


def dub(face: dict, voice: dict, pair_id: str, out_dir: Path) -> dict:
    """Conflicting cues: the face video of one clip with the voice of another (same actor and sentence).
    AV = face clip's video + voice clip's AV sound track, cut or padded to the video's length.
    A = the voice clip's voice-only wav, V = the face clip's silent video (the single cues the AV is built from)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    av, av_wav = out_dir / f"{pair_id}_AV.mp4", out_dir / f"{pair_id}_AV.wav"
    if not av.exists():
        _mux(face["V"], voice["AV_wav"], av)
    if not av_wav.exists():
        _run(["ffmpeg", "-y", "-i", str(av), "-vn", "-ar", "16000", "-ac", "1", str(av_wav)])
    return {"A": voice["A"], "V": face["V"], "AV": av, "AV_wav": av_wav}
