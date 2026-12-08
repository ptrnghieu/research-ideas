"""Build ../data/ravdess_votes.csv: per-file human emotion votes for RAVDESS speech, separately for audio-only (A),
video-only (V) and audio-video (AV) presentations of the same recording.

Source: S5 Table ("Raw validity response data for all stimuli") of Livingstone & Russo (2018), PLoS ONE 13(5): e0196391,
https://doi.org/10.1371/journal.pone.0196391 (download: article page -> Supporting information -> S5 Table, .xlsx).
Each of the 7,356 files was rated 10 times; each of 247 raters saw a pseudo-random subset of 298 files, blocked and
counterbalanced by channel (speech / song). Category codes: 1 neutral, 2 calm, 3 happy, 4 sad, 5 angry, 6 fearful,
7 surprise, 8 disgust, 9 "none of these are correct" (< 3% of responses; counted separately, not a vote).
Filenames: modality-channel-emotion-intensity-statement-repetition-actor; modality 01 = AV, 02 = video-only,
03 = audio-only. The clip id here is the filename without the modality field, prefixed with "R".
RAVDESS is CC BY-NC-SA 4.0 (non-commercial; cite the paper).

Run:  python ravdess_votes.py /path/to/S5_Table.xlsx
"""

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
CODES = ["neutral", "calm", "happy", "sad", "angry", "fearful", "surprised", "disgust"]  # category codes 1..8
MODE = {1: "AV", 2: "V", 3: "A"}


def main(xlsx):
    d = pd.read_excel(xlsx, "Speech_EmoCategory", header=2)
    r = [f"R{i}" for i in range(1, 11)]
    assert list(d.columns[-10:]) == r, d.columns
    ids = d["Filename"].astype(str).str.replace(r"\.(mp4|wav)$", "", regex=True)
    parts = ids.str.split("-", expand=True).astype(int)
    out = pd.DataFrame({
        "clip": "R" + ids.str.split("-", n=1).str[1],
        "mode": parts[0].map(MODE),
        "actor": parts[6],
        "emotion": parts[2].map(dict(enumerate(CODES, 1))),
        "intensity": parts[3].map({1: "normal", 2: "strong"}),
        "statement": parts[4].map({1: "kids", 2: "dogs"}),
        "repetition": parts[5],
    })
    R = d[r].astype(int)
    counts = pd.DataFrame({c: (R == k).sum(axis=1) for k, c in enumerate(CODES, 1)})
    counts["none"] = (R == 9).sum(axis=1)
    counts["n"] = counts[CODES].sum(axis=1)
    out = pd.concat([out, counts], axis=1)
    assert R.isin(range(1, 10)).all().all()
    assert out.groupby("clip")["mode"].nunique().eq(3).all(), "every recording should have A, V and AV"
    out = out.sort_values(["clip", "mode"]).reset_index(drop=True)
    path = HERE.parent / "data" / "ravdess_votes.csv"
    out.to_csv(path, index=False)
    print(path, out.shape, "| recordings:", out["clip"].nunique(), "| votes per file:", out["n"].describe()[["min", "mean", "max"]].to_dict(),
          "| 'none' responses:", f"{out['none'].sum() / (out['n'].sum() + out['none'].sum()):.1%}")
    print(out.groupby("mode")[CODES].sum())


if __name__ == "__main__":
    main(sys.argv[1])
