"""Read Baichuan-Omni-1.5's probability spread over emotion options, per modality condition.

Same design as the other probes: same question text and option orders (omni_probe.py), probabilities of the option
letters at the first answer token. Inputs follow the model's own demo (web_demo/video_s2s_gradio_demo_cosy_singleturn.py
in the Baichuan-Omni-1.5 repository), with a text reply instead of a spoken one (no <audiotext_start_baichuan>):

  <B_SYS>{system}<C_Q>[<video_start_baichuan>{"local": video}<video_end_baichuan>]
                     [<audio_start_baichuan>{"path": wav}<audio_end_baichuan>]{intro + question}<C_A>

  A   the voice-only wav;  V   the silent video (the model's processor samples 1 frame per second);
  AV  the video and its sound track, as two parts of the same message (not interleaved in time);  T   text only
System prompt: a neutral "You are a helpful assistant." (the demos' prompts only choose a speaking voice).
Needs the model's own code (trust_remote_code) with transformers 4.45.0, torch 2.4 and flash-attn (see vastai/README.md).
"""

from __future__ import annotations

import json

import numpy as np

SYSTEM = "You are a helpful assistant."


def message(mode: str, media: dict | None, text: str) -> str:
    m = "<B_SYS>" + SYSTEM + "<C_Q>"
    if mode in ("V", "AV"):
        m += "<video_start_baichuan>" + json.dumps({"local": str(media[mode])}) + "<video_end_baichuan>"
    if mode in ("A", "AV"):
        wav = media["A"] if mode == "A" else media["AV_wav"]
        m += "<audio_start_baichuan>" + json.dumps({"path": str(wav)}) + "<audio_end_baichuan>"
    return m + text + "<C_A>"


def make_inputs(model, mode: str, media: dict | None, text: str):
    """Processor output for one message, as the demo's generate_response() builds it."""
    import torch

    ret = model.processor([message(mode, media, text)])
    dev = next(model.parameters()).device
    kw = dict(input_ids=ret.input_ids.to(dev),
              attention_mask=ret.attention_mask.to(dev) if ret.attention_mask is not None else None)
    if ret.audios is not None:
        kw.update(audios=ret.audios.to(dev), encoder_length=ret.encoder_length.to(dev), bridge_length=ret.bridge_length.to(dev))
    if ret.images is not None:
        kw.update(images=[torch.tensor(np.asarray(i), dtype=torch.float32).to(dev) for i in ret.images],
                  patch_nums=ret.patch_nums, images_grid=ret.images_grid)
    if ret.videos is not None:
        kw.update(videos=[torch.tensor(np.asarray(i), dtype=torch.float32).to(dev) for i in ret.videos],
                  videos_patch_nums=ret.videos_patch_nums, videos_grid=ret.videos_grid)
    return kw


def letter_probs(model, kw, ids: list[int]) -> tuple[np.ndarray, float]:
    import torch

    with torch.inference_mode():
        out = model(**kw, use_cache=False, return_dict=True)
    logp = torch.log_softmax(out.logits[0, -1].float(), dim=-1)
    lp = logp[ids].cpu().numpy()
    p = np.exp(lp - lp.max())
    return p / p.sum(), float(np.exp(lp).sum())


def chat(model, tokenizer, mode, media, text, max_new_tokens=60):
    """Free-text answer (greedy), for smoke tests."""
    import torch

    kw = make_inputs(model, mode, media, text)
    with torch.inference_mode():
        out = model.generate(**kw, max_new_tokens=max_new_tokens, do_sample=False, tokenizer=tokenizer,
                             stop_strings=["<audiogen_start_baichuan>"], return_dict_in_generate=True)
    seq = out.sequences[0]
    n = kw["input_ids"].shape[1]
    return tokenizer.decode(seq[n:] if len(seq) > n else seq, skip_special_tokens=True)
