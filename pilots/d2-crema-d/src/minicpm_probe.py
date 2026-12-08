"""Read MiniCPM-o 4.5's probability spread over emotion options, per modality condition.

Same design as omni_probe.py (Qwen2.5-Omni): same question text, same option orders, the
first-answer-token probabilities of the option letters. Inputs follow the model's own recipe
(tested with transformers 4.51.0, the version the model card requires):

  A   the whole audio clip (16 kHz) + question
  V   one frame per second (like the model's official video helper) + question
  AV  "omni mode": per second, the frame followed by that second of audio, then the question
  T   text only

The chat template is applied exactly as the model's own `chat()` does: thinking switched off,
and the speech-reply marker <|tts_bos|> added whenever audio is in the input (so the answer
letter is the token right after it). No system prompt (the model's omni default is empty).

MiniCPM-o 2.6 (version="2.6"; transformers 4.44.2) follows its own recipe instead: placeholders "(<image>./</image>)",
omni mode as "<unit>" + frame + 1 s of audio per second, the "omni" system prompt from get_sys_prompt(mode="omni",
language="en") for AV, the model's speech chat template whenever audio is present, and use_image_id=False.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from omni_probe import EMO_NAMES, INTRO, LETTERS, question  # shared prompts and options


def load_wav(path: Path) -> np.ndarray:
    import soundfile as sf

    y, sr = sf.read(str(path), dtype="float32")
    if y.ndim > 1:
        y = y.mean(1)
    assert sr == 16000, sr
    return y


def frames_and_audio(video: Path, wav: Path | None):
    """One frame per second (frame at the start of each second) and the matching 1-s audio
    pieces, as in minicpmo-utils `get_video_frame_audio_segments` (short-video path)."""
    from decord import VideoReader, cpu
    from PIL import Image

    vr = VideoReader(str(video), ctx=cpu(0))
    fps = vr.get_avg_fps()
    duration = len(vr) / fps
    n = max(1, math.ceil(duration))
    idx = [min(int(i * fps), len(vr) - 1) for i in range(n)]
    frames = [Image.fromarray(f.astype("uint8")).convert("RGB") for f in vr.get_batch(idx).asnumpy()]
    if wav is None:
        return frames, None
    y = load_wav(wav)
    segs = []
    for i in range(n):
        end = (i + 1) * 16000 if i < n - 1 else int(duration * 16000)
        s = y[i * 16000:end]
        if i == n - 1 and len(s) < 1600:
            s = np.concatenate([s, np.zeros(1600 - len(s), dtype=s.dtype)])
        segs.append(s)
    return frames, segs


OMNI_SYS_26 = "You are a helpful assistant. You can accept video, audio and text input and output voice and text. "
TTS_TEMPLATE_26 = ("{% for message in messages %}{{'<|im_start|>' + message['role'] + '\n' + message['content'] + '<|im_end|>' + '\n'}}"
                   "{% endfor %}{% if add_generation_prompt %}{{ '<|im_start|>assistant\n<|spk_bos|><|spk|><|spk_eos|><|tts_bos|>' }}{% endif %}")


def content_for(mode: str, media: dict | None, text: str, version: str = "4.5"):
    """Message content list and whether to use omni mode."""
    if mode == "T":
        return [text], False
    if mode == "A":
        return [load_wav(media["A"]), text], False
    if mode == "V":
        frames, _ = frames_and_audio(media["V"], None)
        return [*frames, text], False
    frames, segs = frames_and_audio(media["AV"], media["AV_wav"])
    items = []
    for f, s in zip(frames, segs):
        items += (["<unit>", f, s] if version == "2.6" else [f, s])
    return [*items, text], True


def make_inputs(processor, mode: str, media: dict | None, text: str, max_slice_nums: int = 1, version: str = "4.5"):
    """Build processor inputs exactly as MiniCPMO.chat() does (single user message)."""
    from PIL import Image

    if version == "2.6":
        return _make_inputs_26(processor, mode, media, text, max_slice_nums)
    content, omni = content_for(mode, media, text)
    images, audios, audio_parts, parts = [], [], [], []
    for c in content:
        if isinstance(c, Image.Image):
            images.append(c); parts.append("<image>./</image>")
        elif isinstance(c, np.ndarray):
            audios.append(c); audio_parts.append(0); parts.append("<audio>./</audio>")
        else:
            parts.append(c)
    use_tts = len(audios) > 0
    msgs = [{"role": "user", "content": ("" if omni else "\n").join(parts)}]
    prompt = processor.tokenizer.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                                     use_tts_template=use_tts, enable_thinking=False)
    inputs = processor([prompt], [images], [audios], [audio_parts], max_slice_nums=max_slice_nums,
                       use_image_id=None, stream_input=False, return_tensors="pt", max_length=8192)
    inputs.pop("image_sizes", None)
    return inputs, prompt


def _make_inputs_26(processor, mode, media, text, max_slice_nums=1):
    from PIL import Image

    content, omni = content_for(mode, media, text, "2.6")
    images, audios, audio_parts, parts = [], [], [], []
    msg_idx = 1 if omni else 0  # omni: the system prompt (role "user", as get_sys_prompt returns it) comes first
    for c in content:
        if isinstance(c, Image.Image):
            images.append(c); parts.append("(<image>./</image>)")
        elif isinstance(c, np.ndarray):
            audios.append(c); audio_parts.append(msg_idx); parts.append("(<audio>./</audio>)")
        else:
            parts.append(c)
    msgs = ([{"role": "user", "content": OMNI_SYS_26}] if omni else []) + \
           [{"role": "user", "content": ("" if omni else "\n").join(parts)}]
    prompt = processor.tokenizer.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                                     chat_template=TTS_TEMPLATE_26 if audios else None)
    inputs = processor([prompt], [images], [audios], [audio_parts], max_slice_nums=max_slice_nums, use_image_id=False,
                       chunk_input=True, return_tensors="pt", max_length=8192)
    inputs.pop("image_sizes", None)
    return inputs, prompt


def letter_token_ids(tokenizer, n: int) -> list[int]:
    ids = [tokenizer.convert_tokens_to_ids(L) for L in LETTERS[:n]]
    for L, i in zip(LETTERS[:n], ids):
        assert tokenizer.decode([i]) == L, f"letter {L} is not a single token"
    return ids


def letter_probs(model, inputs, ids: list[int], device) -> tuple[np.ndarray, float]:
    """Next-token probabilities of the option letters after the generation prompt."""
    import torch

    inputs = inputs.to(device)
    data = {k: inputs[k] for k in ("input_ids", "audio_features", "audio_feature_lens", "image_bound",
                                   "audio_bounds", "spk_bounds", "pixel_values", "tgt_sizes") if k in inputs}
    with torch.inference_mode():
        emb, _ = model.get_vllm_embedding(data)
        emb = model.get_omni_embedding(data, input_embeddings=emb, chunk_length=model.config.audio_chunk_length)
        out = model.llm(inputs_embeds=emb, attention_mask=inputs["attention_mask"], use_cache=False)
    logp = torch.log_softmax(out.logits[0, -1].float(), dim=-1)
    lp = logp[ids].cpu().numpy()
    p = np.exp(lp - lp.max())
    return p / p.sum(), float(np.exp(lp).sum())


def prompt_text(mode: str, order, instruction="", sentence="", names=EMO_NAMES, intro=INTRO) -> str:
    q = question(order, instruction, names)
    lead = intro["T"].format(sentence=sentence) if mode == "T" else intro[mode]
    return lead + "\n" + q
