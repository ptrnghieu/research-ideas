"""Conflicting-cue pairs for RAVDESS (round 4): the face of one clip with the voice of another clip of the SAME actor,
statement, repetition and intensity (normal; neutral exists only at normal intensity), different emotion.
18 pairs per ordered emotion pair (8 emotions -> 56 ordered pairs -> 1,008 conflict pairs) plus 200 same-emotion
dubbing controls (same actor, statement, emotion and intensity; different repetition). Seed fixed.
Same columns as conflict_pairs.csv:  python ravdess_pairs.py -> ../data/conflict_pairs_ravdess.csv"""
import itertools
from pathlib import Path

import numpy as np
import pandas as pd

D = Path(__file__).parent.parent / "data"
m = pd.read_csv(D / "ravdess_votes.csv").drop_duplicates("clip")
m = m[m["intensity"] == "normal"]
r = np.random.default_rng(0)
rows, k = [], 0
key = lambda x: (x.actor, x.statement, x.repetition)
by = {(e,) + key(x): x.clip for e, g in m.groupby("emotion") for x in g.itertuples()}
emos = sorted(m["emotion"].unique())
cells = sorted({key(x) for x in m.itertuples()})
for ve, fe in itertools.permutations(emos, 2):
    cand = [c for c in cells if (ve,) + c in by and (fe,) + c in by]
    for i in r.choice(len(cand), size=min(18, len(cand)), replace=False):
        a, s, rep = cand[i]
        rows.append(dict(pair=f"RP{k:04d}", kind="conflict", actor=a, sentence=s, voice_clip=by[(ve, a, s, rep)],
                         face_clip=by[(fe, a, s, rep)], voice_emotion=ve, face_emotion=fe)); k += 1
ctrl = [(e, a, s) for e in emos for a in sorted(m["actor"].unique()) for s in sorted(m["statement"].unique())
        if (e, a, s, 1) in by and (e, a, s, 2) in by]
for i in r.choice(len(ctrl), size=200, replace=False):
    e, a, s = ctrl[i]
    rows.append(dict(pair=f"RP{k:04d}", kind="control_same_emotion", actor=a, sentence=s, voice_clip=by[(e, a, s, 1)],
                     face_clip=by[(e, a, s, 2)], voice_emotion=e, face_emotion=e)); k += 1
pd.DataFrame(rows).to_csv(D / "conflict_pairs_ravdess.csv", index=False)
print(pd.DataFrame(rows)["kind"].value_counts())
