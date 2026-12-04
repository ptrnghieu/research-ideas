"""Human side of the D2 pilot: CREMA-D vote counts per clip and mode, plus clip samples.

Input : CREMA-D `finishedResponses.csv` (one row per rating; downloaded if missing).
Output (in --out):
  human_votes.csv  one row per (clip, mode): number of raters and vote counts per emotion
  subset600.csv    600 clips, stratified by emotion x level, spread over actors
  smoke50.csv      50 clips from the subset (stratified by emotion) for the first Kaggle run

Modes: A = voice only, V = face only (silent video), AV = voice + face.
CREMA-D is released under the Open Database License (ODbL) by Cao et al. (2014).

Run:  python human_side.py --out ../data
"""

import argparse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

URL = "https://raw.githubusercontent.com/CheyneyComputerScience/CREMA-D/master/finishedResponses.csv"
EMOS = list("ADFHNS")  # Anger, Disgust, Fear, Happy, Neutral, Sad
MODES = {1: "A", 2: "V", 3: "AV"}  # queryType in CREMA-D


def load_responses(path: Path) -> pd.DataFrame:
    if not path.exists():
        print(f"Downloading {URL}")
        urllib.request.urlretrieve(URL, path)
    d = pd.read_csv(path, low_memory=False)
    d["mode"] = d["queryType"].map(MODES)
    return d


def vote_table(d: pd.DataFrame) -> pd.DataFrame:
    """One row per (clip, mode) with the vote count for each emotion."""
    t = pd.crosstab([d["clipName"], d["mode"]], d["respEmo"]).reindex(columns=EMOS, fill_value=0)
    t["n"] = t[EMOS].sum(axis=1)
    t = t.reset_index().rename(columns={"clipName": "clip"})
    parts = t["clip"].str.split("_", expand=True)
    t["actor"], t["sentence"], t["emotion"], t["level"] = parts[0], parts[1], parts[2], parts[3]
    return t[["clip", "mode", "actor", "sentence", "emotion", "level", "n", *EMOS]]


def stratified_sample(clips: pd.DataFrame, n: int, by: list[str], seed: int) -> pd.DataFrame:
    """Proportional stratified sample; inside each stratum, spread picks over actors."""
    rng = np.random.default_rng(seed)
    shares = clips.groupby(by).size() / len(clips)
    quota = (shares * n).round().astype(int)
    # Fix rounding so the total is exactly n.
    while quota.sum() != n:
        diff = n - quota.sum()
        k = (shares * n - quota).idxmax() if diff > 0 else (quota - shares * n).idxmax()
        quota[k] += 1 if diff > 0 else -1
    picks = []
    for key, g in clips.groupby(by):
        key = key[0] if len(by) == 1 else key
        g = g.sample(frac=1, random_state=int(rng.integers(1 << 31)))
        # Round-robin over actors so no actor dominates a stratum.
        g = g.assign(_r=g.groupby("actor").cumcount()).sort_values("_r")
        picks.append(g.head(int(quota[key])).drop(columns="_r"))
    return pd.concat(picks).sort_values("clip").reset_index(drop=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--responses", type=Path, default=Path("finishedResponses.csv"))
    ap.add_argument("--out", type=Path, default=Path("../data"))
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)

    votes = vote_table(load_responses(a.responses))
    votes.to_csv(a.out / "human_votes.csv", index=False)

    clips = votes.drop_duplicates("clip")[["clip", "actor", "sentence", "emotion", "level"]]
    sub = stratified_sample(clips, 600, ["emotion", "level"], a.seed)
    sub.to_csv(a.out / "subset600.csv", index=False)
    smoke = stratified_sample(sub, 50, ["emotion"], a.seed + 1)
    smoke.to_csv(a.out / "smoke50.csv", index=False)

    print(f"{votes['clip'].nunique()} clips, {len(votes)} clip-mode rows")
    print("raters per clip-mode: median", votes["n"].median(), "min", votes["n"].min())
    print("subset600 by emotion:", sub["emotion"].value_counts().to_dict())
    print("subset600 by level:", sub["level"].value_counts().to_dict())
    print("smoke50 by emotion:", smoke["emotion"].value_counts().to_dict())


if __name__ == "__main__":
    main()
