"""Read Qwen2.5-Omni's probability spread over the 6 CREMA-D emotions, per modality condition.

Modes are built to match what CREMA-D raters saw:
  A  = the official .mp3 (voice only, what raters heard)
  V  = the video with the audio track removed (face only)
  AV = the video with sound (voice + face)

Read-out ("token probabilities"): a multiple-choice prompt (A-F); we take the model's
next-token probabilities for the 6 option letters. Each clip is asked with several option
orders, and the probabilities are mapped back to emotions and averaged, to cancel letter bias.

Control conditions (all optional; defaults reproduce the smoke run exactly):
  instruction  extra line asking the model to ignore the words (CUE_INSTRUCTION)
  order        a 5-option order without Neutral (ORDERS_NO_NEUTRAL)
  mode "T"     transcript only, no audio or video (what the words alone suggest)
  null media   silence / grey video, to measure the model's answer prior (make_null_media)
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import numpy as np

EMO_CODES = list("ADFHNS")  # same order as CREMA-D vote columns
EMO_NAMES = ["Anger", "Disgust", "Fear", "Happiness", "Neutral", "Sadness"]
LETTERS = list("ABCDEFGH")

# EmotionTalk: 7 emotions (adds Surprise). Codes are the dataset's label strings.
ET_CODES = ["angry", "disgusted", "fearful", "happy", "neutral", "sad", "surprised"]
ET_NAMES = ["Anger", "Disgust", "Fear", "Happiness", "Neutral", "Sadness", "Surprise"]
ET_ORDERS = [
    [0, 1, 2, 3, 4, 5, 6],
    [4, 6, 2, 5, 0, 3, 1],
    [3, 5, 1, 6, 4, 0, 2],
]

# RAVDESS speech: 8 emotions (adds Calm and Surprise). Codes = columns of ../data/ravdess_votes.csv.
RAV_CODES = ["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"]
RAV_NAMES = ["Neutral", "Calm", "Happiness", "Sadness", "Anger", "Fear", "Surprise", "Disgust"]
RAV_ORDERS = [
    [0, 1, 2, 3, 4, 5, 6, 7],
    [5, 2, 7, 0, 6, 3, 1, 4],
    [3, 6, 4, 1, 7, 0, 5, 2],
]
RAV_SENTENCES = {"kids": "Kids are talking by the door.", "dogs": "Dogs are sitting by the door."}

# Option orders (indices into EMO_NAMES). Fixed so every run uses the same ones.
ORDERS = [
    [0, 1, 2, 3, 4, 5],
    [4, 2, 5, 0, 3, 1],
    [3, 5, 1, 4, 0, 2],
]

# Same three orders with Neutral (index 4) removed: for the no-Neutral control.
ORDERS_NO_NEUTRAL = [[e for e in o if e != 4] for o in ORDERS]

# The 12 fixed CREMA-D sentences (code in the clip name -> text).
SENTENCES = {
    "IEO": "It's eleven o'clock.", "TIE": "That is exactly what happened.",
    "IOM": "I'm on my way to the meeting.", "IWW": "I wonder what this is about.",
    "TAI": "The airplane is almost full.", "MTI": "Maybe tomorrow it will be cold.",
    "IWL": "I would like a new alarm clock.", "ITH": "I think I have a doctor's appointment.",
    "DFA": "Don't forget a jacket.", "ITS": "I think I've seen this before.",
    "TSI": "The surface is slick.", "WSI": "We'll stop in a couple of minutes.",
}

# Control: ask the model to judge from nonverbal cues only.
CUE_INSTRUCTION = {
    "A": "Ignore the meaning of the words; judge only from the tone of voice.",
    "V": "Judge only from the facial expression.",
    "AV": "Ignore the meaning of the words; judge only from the tone of voice and the facial expression.",
}

def word_question(names, instruction: str = "") -> str:
    """Open read-out: answer with one emotion word (no letters), sampled many times."""
    lead = f"{instruction}\n" if instruction else ""
    return (f"{lead}Which emotion does the person express? Answer with exactly one word from this list: "
            + ", ".join(n.lower() for n in names) + ".")


def verbal_question(names, instruction: str = "") -> str:
    """Stated-probability read-out: one line per emotion, numbers summing to 100."""
    lead = f"{instruction}\n" if instruction else ""
    return (f"{lead}How likely is each emotion? Reply with one line per emotion in the form 'emotion: number', "
            "where the numbers are percentages that sum to 100. Emotions: " + ", ".join(n.lower() for n in names) + ".")


# Qwen2.5-Omni expects this system prompt.
SYSTEM_PROMPT = (
    "You are Qwen, a virtual human developed by the Qwen Team, Alibaba Group, capable of "
    "perceiving auditory and visual inputs, as well as generating text and speech."
)

INTRO = {
    "A": "Listen to this audio clip of a person saying a sentence.",
    "V": "Watch this silent video clip of a person saying a sentence.",
    "AV": "Watch and listen to this video clip of a person saying a sentence.",
    "T": "Read this sentence that a person said: \"{sentence}\"",
}

# EmotionTalk clips are utterances from a conversation (Chinese).
INTRO_ET = {
    "A": "Listen to this audio clip of a person speaking in a conversation.",
    "V": "Watch this silent video clip of a person speaking in a conversation.",
    "AV": "Watch and listen to this video clip of a person speaking in a conversation.",
    "T": "Read this sentence that a person said in a conversation: \"{sentence}\"",
}

GITHUB_LFS = "https://media.githubusercontent.com/media/CheyneyComputerScience/CREMA-D/master"


# Chinese prompts (perspective d: prompt language). Translation by Claude; to be checked by a native speaker.
# Option letters stay A-H. Qwen keeps its required English system prompt; the other models use their own Chinese default.
EMO_NAMES_ZH = ["愤怒", "厌恶", "恐惧", "快乐", "中性", "悲伤"]
ET_NAMES_ZH = ["愤怒", "厌恶", "恐惧", "快乐", "中性", "悲伤", "惊讶"]
INTRO_ZH = {
    "A": "请听这段音频，其中一个人在说一句话。",
    "V": "请观看这段无声视频，其中一个人在说一句话。",
    "AV": "请观看并收听这段视频，其中一个人在说一句话。",
    "T": "请阅读一个人说的这句话：“{sentence}”",
}
INTRO_ET_ZH = {
    "A": "请听这段音频，其中一个人正在对话中说话。",
    "V": "请观看这段无声视频，其中一个人正在对话中说话。",
    "AV": "请观看并收听这段视频，其中一个人正在对话中说话。",
    "T": "请阅读一个人在对话中说的这句话：“{sentence}”",
}


def question_zh(order: list[int], names: list[str]) -> str:
    opts = "\n".join(f"{LETTERS[i]}. {names[e]}" for i, e in enumerate(order))
    return f"这个人表达的是哪种情绪？\n{opts}\n只回答选项的字母。"


# ---------------------------------------------------------------- media

def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def has_audio(path: Path) -> bool:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
         "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout
    return bool(out.strip())


def fetch(clip: str, raw_dir: Path, flv_dirs: list[Path] = (), mp3_dirs: list[Path] = ()) -> tuple[Path, Path]:
    """Return (flv, mp3) for a clip: from a local/Kaggle folder if present, else CREMA-D GitHub LFS."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for ext, sub, dirs in [("flv", "VideoFlash", flv_dirs), ("mp3", "AudioMP3", mp3_dirs)]:
        hit = next((d / f"{clip}.{ext}" for d in dirs if (d / f"{clip}.{ext}").exists()), None)
        if hit is None:
            hit = raw_dir / f"{clip}.{ext}"
            if not hit.exists() or hit.stat().st_size < 10_000:
                _run(["curl", "-sfL", "--retry", "3", "-o", str(hit), f"{GITHUB_LFS}/{sub}/{clip}.{ext}"])
        out.append(hit)
    return out[0], out[1]


def prepare_media(clip: str, flv: Path, mp3: Path, out_dir: Path) -> dict[str, Path]:
    """Make the inputs. AV/V are re-encoded to mp4 (H.264), which video readers handle well.

    Audio is also written as 16 kHz mono wav (what the audio encoder uses):
      A_wav  = the official mp3 (what voice-only raters heard)
      AV_wav = the sound track of the AV video (what audio-visual raters heard)
    """
    shared = Path(os.environ.get("W", "/workspace")) / "data" / "crema_prep"  # filled once, in parallel, by crema_prefill.py
    done = {"A": shared / f"{clip}_A.wav", "V": shared / f"{clip}_V.mp4", "AV": shared / f"{clip}_AV.mp4",
            "AV_wav": shared / f"{clip}_AV.wav"}
    if all(p.exists() for p in done.values()):
        return done
    out_dir.mkdir(parents=True, exist_ok=True)
    av, v = out_dir / f"{clip}_AV.mp4", out_dir / f"{clip}_V.mp4"
    a_wav, av_wav = out_dir / f"{clip}_A.wav", out_dir / f"{clip}_AV.wav"
    if not av.exists():
        if has_audio(flv):
            _run(["ffmpeg", "-y", "-i", str(flv), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                  "-c:a", "aac", "-ar", "16000", "-ac", "1", str(av)])
        else:  # a few old CREMA-D copies lack audio in the flv: add the official mp3
            _run(["ffmpeg", "-y", "-i", str(flv), "-i", str(mp3), "-map", "0:v", "-map", "1:a",
                  "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "16000",
                  "-ac", "1", "-shortest", str(av)])
    if not v.exists():
        _run(["ffmpeg", "-y", "-i", str(flv), "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(v)])
    for src, dst in [(mp3, a_wav), (av, av_wav)]:
        if not dst.exists():
            _run(["ffmpeg", "-y", "-i", str(src), "-vn", "-ar", "16000", "-ac", "1", str(dst)])
    return {"A": a_wav, "V": v, "AV": av, "AV_wav": av_wav}


def make_null_media(out_dir: Path, seconds: float = 2.5, size: str = "480x360",
                    rate: str = "30000/1001", tag: str = "NULL") -> dict[str, Path]:
    """Content-free inputs (silence; plain grey video; default CREMA-D's 480x360, 29.97 fps).
    The model's answers to these show its prior, used for 'contextual calibration'."""
    out_dir.mkdir(parents=True, exist_ok=True)
    a_wav, v, av, av_wav = (out_dir / f"{tag}_{k}" for k in ("A.wav", "V.mp4", "AV.mp4", "AV.wav"))
    sil = ["-f", "lavfi", "-t", str(seconds), "-i", "anullsrc=r=16000:cl=mono"]
    grey = ["-f", "lavfi", "-t", str(seconds), "-i", f"color=c=gray:s={size}:r={rate}"]
    if not a_wav.exists():
        _run(["ffmpeg", "-y", *sil, str(a_wav)])
    if not v.exists():
        _run(["ffmpeg", "-y", *grey, "-c:v", "libx264", "-pix_fmt", "yuv420p", str(v)])
    if not av.exists():
        _run(["ffmpeg", "-y", *grey, *sil, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
              "-shortest", str(av)])
    if not av_wav.exists():
        _run(["ffmpeg", "-y", "-i", str(av), "-vn", "-ar", "16000", "-ac", "1", str(av_wav)])
    return {"A": a_wav, "V": v, "AV": av, "AV_wav": av_wav}


# ---------------------------------------------------------------- prompts

def question(order: list[int], instruction: str = "", names: list[str] = EMO_NAMES) -> str:
    opts = "\n".join(f"{LETTERS[i]}. {names[e]}" for i, e in enumerate(order))
    lead = f"{instruction}\n" if instruction else ""
    return f"{lead}Which emotion does the person express?\n{opts}\nAnswer with the option's letter only."


def conversation(mode: str, media: dict[str, Path] | None, order: list[int], fps: float,
                 instruction: str = "", sentence: str = "", names: list[str] = EMO_NAMES,
                 intro: dict[str, str] = INTRO, max_pixels: int | None = None, qtext: str | None = None) -> list[dict]:
    """mode A / V / AV use media; mode T is text only and uses `sentence`. `qtext` replaces the
    multiple-choice question (used by the robustness read-outs)."""
    q = qtext if qtext is not None else question(order, instruction, names)
    if mode == "T":
        content = [{"type": "text", "text": intro["T"].format(sentence=sentence) + "\n" + q}]
    else:
        if mode == "A":
            item = {"type": "audio", "audio": str(media["A"])}
        else:
            item = {"type": "video", "video": str(media[mode]), "fps": fps}
            if max_pixels:
                item["max_pixels"] = max_pixels
        content = [item, {"type": "text", "text": intro[mode] + "\n" + q}]
    return [
        {"role": "system", "content": [{"type": "text", "text": SYSTEM_PROMPT}]},
        {"role": "user", "content": content},
    ]


def letter_token_ids(tokenizer, n: int = 6) -> list[int]:
    ids = [tokenizer.convert_tokens_to_ids(L) for L in LETTERS[:n]]
    for L, i in zip(LETTERS[:n], ids):
        assert tokenizer.decode([i]) == L, f"letter {L} is not a single token"
    return ids


def load_wav(path: Path) -> np.ndarray:
    import soundfile as sf

    y, sr = sf.read(str(path), dtype="float32")
    assert sr == 16000, sr
    return y


def make_inputs(processor, conv: list[dict], mode: str, media: dict[str, Path], image_patch_size: int = 14):
    """Processor inputs (tested with transformers 5.26).

    We decode audio ourselves (16 kHz wav) and pass it in, instead of letting the libraries pull
    it out of the video (that path breaks with recent librosa / needs torchcodec). For AV the
    audio is attached to the video (`audio_from_video_indices=[0]`), so the model interleaves
    video and audio tokens in time, as Qwen2.5-Omni does with `use_audio_in_video=True`.
    The video's real sampling fps is passed on, so time positions are right.
    """
    from qwen_omni_utils.v2_5.vision_process import fetch_video

    text = processor.apply_chat_template(conv, add_generation_prompt=True, tokenize=False)
    if mode == "T":
        return processor(text=text, return_tensors="pt", padding=True)
    if mode == "A":
        return processor(text=text, audio=[load_wav(media["A"])], return_tensors="pt", padding=True)
    video, sample_fps = fetch_video(conv[1]["content"][0], return_video_sample_fps=True,
                                    image_patch_size=image_patch_size)
    kw = dict(text=text, videos=[video], fps=sample_fps, return_tensors="pt", padding=True)
    if mode == "V":
        return processor(**kw)
    return processor(**kw, audio=[load_wav(media["AV_wav"])], load_audio_from_video=True,
                     audio_from_video_indices=[0])


# ---------------------------------------------------------------- scoring

def letter_probs(thinker, inputs, ids: list[int], use_audio_in_video: bool) -> tuple[np.ndarray, float]:
    """Probabilities of the option letters (pass as many ids as there are options) at the first
    answer position.

    Returns (p over the letters, renormalised; probability mass the letters had in the full
    vocabulary). Low mass means the model wanted to answer something else.
    """
    import torch

    with torch.no_grad():
        out = thinker(**inputs, use_audio_in_video=use_audio_in_video, return_dict=True)
    logp = torch.log_softmax(out.logits[0, -1].float(), dim=-1)
    lp = logp[ids].cpu().numpy()
    mass = float(np.exp(lp).sum())
    p = np.exp(lp - lp.max())
    return p / p.sum(), mass


def to_emotions(p_letters: np.ndarray, order: list[int], n: int = 6) -> np.ndarray:
    """Map letter probabilities back to the fixed emotion order (EMO_CODES).
    Emotions not offered (e.g. Neutral in the no-Neutral control) get probability 0."""
    p = np.zeros(n)
    for i, e in enumerate(order):
        p[e] = p_letters[i]
    return p
