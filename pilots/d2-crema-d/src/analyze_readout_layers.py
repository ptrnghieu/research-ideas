"""Face-only (V) votes: linear probe at every saved language-model layer (and the mean-pooled vision encoder) vs the
matrix-scaled answer, held-out actors; 95% cluster-bootstrap intervals. Run: python analyze_readout_layers.py"""
import numpy as np, pandas as pd
import analyze_integration as ai
from analyze_extra import NAME, RES, RUNS, VOTES
from analyze_finetune import model_probs
from analyze_probe import Prep, fit_softmax, predict
from analyze_readout import CODES, FEATS, clip4, fit_best, splits
from training_free import ll

print("| Model | Dataset | layer | probe − matrix-scaled answer (V) |\n|---|---|---|---|")
for (m, ds), files in RUNS.items():
    if ds == "et": continue
    codes = CODES[ds]
    zs = model_probs([RES / f for f in files], codes)
    hv = pd.read_csv(VOTES[ds]).set_index(["clip", "mode"])[codes]
    z = np.load(FEATS[(m, ds)] / "feats_V.npz", allow_pickle=True)
    clips = np.array([str(c) for c in z["clip"]])
    H = hv.xs("V", level="mode").reindex(clips).to_numpy(float)
    ok = (np.nan_to_num(H).sum(1) > 0) & np.array([(c, "V") in zs.index for c in clips])
    sp, actor = splits(ds, clips)
    tr, va, te = (np.where(ok & (sp == s))[0] for s in ["train", "val", "test"])
    T = H / np.maximum(np.nan_to_num(H).sum(1, keepdims=True), 1)
    L = np.log(clip4(zs.xs("V", level="mode").reindex(clips).to_numpy()))
    mu, sd = L[tr].mean(0), L[tr].std(0) + 1e-6; Ls = (L - mu) / sd
    base = ll(H[te], predict(Ls[te], *fit_softmax(Ls[tr], T[tr], fit_best(Ls[tr], T[tr], Ls[va], H[va]))))
    B = ai.Boot(actor[te], 1000)
    keys = [k for k in ["visual"] if k in z.files] + sorted([k for k in z.files if k.startswith("h")], key=lambda k: int(k[1:]))
    for k in keys:
        X = z[k].astype(np.float64); prep = Prep(X[tr])
        Xtr, Xva, Xte = prep(X[tr]), prep(X[va]), prep(X[te])
        p = predict(Xte, *fit_softmax(Xtr, T[tr], fit_best(Xtr, T[tr], Xva, H[va])))
        print(f"| {m} | {NAME[ds]} | {'vision encoder' if k == 'visual' else 'LM layer ' + k[1:]} | {ai.f(B.ci_mean(ll(H[te], p) - base))} |", flush=True)
