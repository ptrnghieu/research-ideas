"""Review 3: single-cue and AV scores of every fine-tuned adapter, raw and calibrated (cross-fitted over test actors).
Run: python analyze_review3_adapters.py"""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
import analyze_integration as ai
from analyze_finetune_decomp import test_zero_shot
from analyze_decomposition import calibrate_crossfit
from analyze_extra import RES, VOTES
from training_free import ll
runs={"zero-shot":[str(test_zero_shot())]}
for s in range(3): runs[f"single-cue s{s}"]=[f"finetune/ft_percep_s{s}_crema_test.csv"]
for s in range(3): runs[f"all s{s}"]=[f"finetune/ft_all_s{s}_crema_test.csv"]
runs["AV-only s0"]=["finetune/ft_av_s0_crema_test.csv"]
res={}
for n,f in runs.items():
    clips, model, human, groups, _, _ = ai.load("crema", [RES/x if not x.startswith('/') else x for x in f], VOTES["crema"], "standard")
    g,u=pd.factorize(groups); folds=np.random.default_rng(1).permutation(len(u))%5
    cal=calibrate_crossfit(g,folds,model,human)
    B=ai.Boot(groups,1000)
    raw={m:ll(human[m],model[m]) for m in "A V AV".split()}
    c={m:ll(human[m],cal[m]) for m in "A V AV".split()}
    res[n]=(raw,c,B,len(clips))
    print(n, len(clips), "raw", " ".join(f"{m} {raw[m].mean():.2f}" for m in raw), "| calibrated", " ".join(f"{m} {c[m].mean():.2f}" for m in c), flush=True)
z=res["zero-shot"][1]; B=res["zero-shot"][2]
for n in res:
    if n=="zero-shot": continue
    c=res[n][1]
    print(n,"calibrated gain over calibrated zero-shot:", " ".join(f"{m} {ai.f(B.ci_mean(c[m]-z[m]))}" for m in c))
