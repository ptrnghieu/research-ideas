"""Fusion headroom, separated: H (people), R (human rule on calibrated model cues), Rm (human rule on each cue re-mapped
to people's votes in its own condition by a full linear map; no AV information), R* (best combiner, a 16-unit network,
on the model's cues fitted to people's AV votes), M / Mm (model's AV answer calibrated / re-mapped). 5-fold cross-fitting.
Run: python analyze_readout_headroom.py"""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
import analyze_integration as ai, analyze_decomposition_flex as fx
from analyze_decomposition import calibrate_crossfit
from analyze_extra import NAME, RES, RUNS, VOTES
from analyze_probe import fit_softmax, predict
from training_free import ll
clip4=lambda p: np.clip(p,1e-4,1)/np.clip(p,1e-4,1).sum(1,keepdims=True)
def mscale(g, folds, P, Hc, lam=1e-3):
    """per-condition full linear re-mapping of the model's answer to people's votes in the same condition (cross-fitted)"""
    L=np.log(clip4(P)); T=Hc/Hc.sum(1,keepdims=True); out=np.zeros_like(P)
    for k in range(folds.max()+1):
        te=folds[g]==k; mu,sd=L[~te].mean(0),L[~te].std(0)+1e-6
        W,b=fit_softmax((L[~te]-mu)/sd, T[~te], lam); out[te]=predict((L[te]-mu)/sd, W, b)
    return out
print("| Model | Dataset | H | R | Rm | R* | M | Mm | H−M | re-read cues R→Rm | H−Rm (cue info missing) | fusion headroom R*−Rm | Mm−Rm |")
for (m,ds),files in RUNS.items():
    if ds=="et": continue
    clips, model, human, groups, _, _ = ai.load(ds,[RES/f for f in files],VOTES[ds],"standard")
    g,u=pd.factorize(groups); folds=np.random.default_rng(1).permutation(len(u))%5
    cal=calibrate_crossfit(g,folds,model,human)
    hp=human["AV"]/human["AV"].sum(1,keepdims=True); hA,hV=ai.smooth(human["A"]),ai.smooth(human["V"])
    mA,mV=clip4(cal["A"]),clip4(cal["V"])
    sA,sV=clip4(mscale(g,folds,model["A"],human["A"])),clip4(mscale(g,folds,model["V"],human["V"]))
    sAV=mscale(g,folds,model["AV"],human["AV"])
    rule=lambda a,v: ll(human["AV"],ai.crossfit(g,folds,(hA,hV,hp),(a,v)))
    H,R,Rm=rule(hA,hV),rule(mA,mV),rule(sA,sV)
    Rs=max([ll(human["AV"],fx.crossfit(n,g,folds,(mA,mV,hp),(mA,mV))) for n in ["mlp"]]+[ll(human["AV"],fx.crossfit("mlp",g,folds,(sA,sV,hp),(sA,sV)))],key=np.mean)
    M=ll(human["AV"],cal["AV"]); Mm=ll(human["AV"],sAV)
    B=ai.Boot(groups,1000); f=lambda x: ai.f(B.ci_mean(x))
    print(f"| {m} | {NAME[ds]} | {H.mean():.2f} | {R.mean():.2f} | {Rm.mean():.2f} | {Rs.mean():.2f} | {M.mean():.2f} | {Mm.mean():.2f} | {f(H-M)} | {f(Rm-R)} | {f(H-Rm)} | {f(Rs-Rm)} | {f(Mm-Rm)} |", flush=True)
