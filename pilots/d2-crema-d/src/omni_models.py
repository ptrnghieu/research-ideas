"""Model adapters for the D2 runs on rented GPUs (transformers 5.26).

Every adapter exposes the same three calls, so the runner treats all models alike:
  inputs, n_tokens = adapter.build(mode, media, order, instruction, sentence)
  p, mass          = adapter.letter_probs(inputs, mode, n_options)   # first-answer-token read-out
  texts            = adapter.generate(inputs, mode, n, temperature, max_new_tokens)   # for robustness read-outs

Prompts (question text, options, intros, cue instruction) come from omni_probe, identical across models.

Models:
  qwen25    Qwen2.5-Omni-7B          (Qwen2_5OmniForConditionalGeneration, thinker only)
  qwen3     Qwen3-Omni-30B-A3B       (Qwen3OmniMoeForConditionalGeneration, thinker only; vision patch 16)
  nemotron  Nemotron-3-Nano-Omni     (NemotronH_Omni_Reasoning_V3; thinking switched off; AV = video + audio
                                      items, which the model's own template places video first)
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

import omni_probe as op


class QwenOmni:
    def __init__(self, family: str, path: str, dtype, device_map="auto", load=True):
        import transformers as tf

        self.family = family
        self.patch = 16 if family == "qwen3" else 14
        Proc = tf.Qwen3OmniMoeProcessor if family == "qwen3" else tf.Qwen2_5OmniProcessor
        self.processor = Proc.from_pretrained(path)
        self.tok = self.processor.tokenizer
        self.dtype = dtype
        if load:
            Model = tf.Qwen3OmniMoeForConditionalGeneration if family == "qwen3" else tf.Qwen2_5OmniForConditionalGeneration
            m = Model.from_pretrained(path, enable_audio_output=False, dtype=dtype, device_map=device_map,
                                      attn_implementation="sdpa")
            self.net = m.thinker.eval()

    def set_net(self, net):  # for tests with a tiny randomly initialised thinker
        self.net = net.eval()

    def build(self, mode, media, order, instruction="", sentence="", names=op.EMO_NAMES, intro=op.INTRO, fps=2.0,
              qtext=None):
        conv = op.conversation(mode, media, order, fps, instruction=instruction, sentence=sentence,
                               names=names, intro=intro, qtext=qtext)
        x = op.make_inputs(self.processor, conv, mode, media, image_patch_size=self.patch)
        return x, int(x["input_ids"].shape[1])

    def _dev(self, x):
        import torch

        dev = next(self.net.parameters()).device
        return {k: (v.to(dev, self.dtype) if torch.is_floating_point(v) else v.to(dev)) if torch.is_tensor(v) else v
                for k, v in x.items()}

    def letter_probs(self, x, mode, n_options):
        ids = op.letter_token_ids(self.tok, n_options)
        return op.letter_probs(self.net, self._dev(x), ids, use_audio_in_video=(mode == "AV"))

    def generate(self, x, mode, n, temperature=1.0, max_new_tokens=8):
        import torch

        x = self._dev(x)
        with torch.no_grad():
            out = self.net.generate(**x, use_audio_in_video=(mode == "AV"), do_sample=True, temperature=temperature,
                                    top_p=1.0, top_k=0, num_return_sequences=n, max_new_tokens=max_new_tokens)
        return self.tok.batch_decode(out[:, x["input_ids"].shape[1]:], skip_special_tokens=True)


class Nemotron:
    """Nemotron-3-Nano-Omni (NVIDIA's own model code, trust_remote_code). Thinking is switched off, so the
    prompt ends with '<think></think>' and the next token is the answer. The model assembles image / video /
    audio embeddings inside its generate(), so the letter read-out runs generate() for ONE token and reads the
    raw logits: the model's own input path is used unchanged."""

    def __init__(self, path: str, dtype, device_map="auto", load=True, thinking=False, think_tokens=1024):
        import transformers as tf

        self.thinking, self.think_tokens, self.last_think_len = thinking, think_tokens, None
        self.processor = tf.AutoProcessor.from_pretrained(path, trust_remote_code=True)
        self.tok = self.processor.tokenizer
        self.dtype = dtype
        if load:
            self.net = tf.AutoModel.from_pretrained(path, dtype=dtype, device_map=device_map,
                                                    trust_remote_code=True).eval()

    def set_net(self, net):
        self.net = net.eval()

    @staticmethod
    def frames(video: Path, fps: float):
        """Frames sampled at `fps` (as for the other models) and the matching metadata (timestamps in the prompt)."""
        from decord import VideoReader, cpu
        from transformers.video_utils import VideoMetadata

        vr = VideoReader(str(video), ctx=cpu(0))
        src_fps = vr.get_avg_fps()
        step = max(1, int(round(src_fps / fps)))
        idx = list(range(0, len(vr), step))
        from PIL import Image

        arr = [Image.fromarray(f) for f in vr.get_batch(idx).asnumpy()]  # the processor treats each frame as an image
        meta = VideoMetadata(total_num_frames=len(vr), fps=src_fps, frames_indices=idx, duration=len(vr) / src_fps)
        return arr, meta

    def build(self, mode, media, order, instruction="", sentence="", names=op.EMO_NAMES, intro=op.INTRO, fps=2.0,
              qtext=None):
        q = qtext if qtext is not None else op.question(order, instruction, names)
        if mode == "T":
            content = [{"type": "text", "text": intro["T"].format(sentence=sentence) + "\n" + q}]
        else:
            items = []
            if mode in ("V", "AV"):
                items.append({"type": "video"})
            if mode in ("A", "AV"):
                items.append({"type": "audio"})
            content = items + [{"type": "text", "text": intro[mode] + "\n" + q}]
        msgs = [{"role": "user", "content": content}]
        text = self.processor.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False,
                                                  enable_thinking=self.thinking)
        kw = dict(text=text, return_tensors="pt")
        if mode in ("V", "AV"):
            arr, meta = self.frames(media[mode], fps)
            kw.update(videos=arr, videos_kwargs=dict(video_metadata=meta))
        if mode == "A":
            kw["audio"] = [op.load_wav(media["A"])]
        elif mode == "AV":
            kw["audio"] = [op.load_wav(media["AV_wav"])]
        x = self.processor(**kw)
        return x, int(x["input_ids"].shape[1])

    def _dev(self, x):
        import torch

        dev = next(self.net.parameters()).device
        out = {}
        for k, v in x.items():
            if k == "sound_clips":
                out[k] = v  # raw waveforms; the model moves them itself
            elif torch.is_tensor(v):
                out[k] = v.to(dev, self.dtype) if torch.is_floating_point(v) else v.to(dev)
            else:
                out[k] = v
        return out

    def letter_probs(self, x, mode, n_options):
        import torch

        ids = op.letter_token_ids(self.tok, n_options)
        if self.thinking:
            return self._letter_probs_thinking(x, ids)
        with torch.no_grad():
            g = self.net.generate(**self._dev(x), max_new_tokens=1, do_sample=False, output_logits=True,
                                  return_dict_in_generate=True)
        logp = torch.log_softmax(g.logits[0][0].float(), dim=-1)
        lp = logp[ids].cpu().numpy()
        p = np.exp(lp - lp.max())
        return p / p.sum(), float(np.exp(lp).sum())

    def _letter_probs_thinking(self, x, ids):
        """Reasoning on: greedy reasoning up to `think_tokens`, then the letter distribution at the first answer
        position after '</think>' (blank tokens skipped), taken from the logits generate() returns."""
        import torch

        end = self.tok.convert_tokens_to_ids("</think>")
        with torch.no_grad():
            g = self.net.generate(**self._dev(x), max_new_tokens=self.think_tokens + 8, do_sample=False,
                                  output_logits=True, return_dict_in_generate=True)
        new = g.sequences[0, -len(g.logits):].tolist()
        if end not in new:
            self.last_think_len = -1
            return np.full(len(ids), np.nan), float("nan")
        j = new.index(end) + 1
        while j < len(new) and self.tok.decode([new[j]]).strip() == "":
            j += 1
        if j >= len(new):
            self.last_think_len = -1
            return np.full(len(ids), np.nan), float("nan")
        self.last_think_len = new.index(end)
        lp = torch.log_softmax(g.logits[j][0].float(), dim=-1)[ids].cpu().numpy()
        p = np.exp(lp - lp.max())
        return p / p.sum(), float(np.exp(lp).sum())

    def generate(self, x, mode, n, temperature=1.0, max_new_tokens=8):
        import torch

        outs = []
        with torch.no_grad():
            for _ in range(n):  # the model's generate supports batch size 1 for video
                g = self.net.generate(**self._dev(x), do_sample=True, temperature=temperature, top_p=1.0, top_k=0,
                                      max_new_tokens=max_new_tokens)
                outs.append(self.tok.decode(g[0, -max_new_tokens:] if g.shape[1] <= max_new_tokens else g[0], skip_special_tokens=True))
        return outs


def make_adapter(name: str, path: str, dtype, device_map="auto", load=True, thinking=False):
    if name in ("qwen25", "qwen3"):
        return QwenOmni(name, path, dtype, device_map, load)
    if name == "nemotron":
        return Nemotron(path, dtype, device_map, load, thinking=thinking)
    raise ValueError(name)
