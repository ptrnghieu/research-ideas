"""Round 5, E4b: calibrated scores and the single-cue share (Shapley) per option order, 600 CREMA-D clips, for the
models that answer Neutral most. Run: python analyze_round5_orders.py"""
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
import analyze_integration as ai
from analyze_decomposition import calibrate_crossfit
from analyze_extra import RES, VOTES
from training_free import ll
CR6=list("ADFHNS"); clip4=lambda p: np.clip(p,1e-4,1)/np.clip(p,1e-4,1).sum(1,keepdims=True)
sub=sorted(set(pd.read_csv(RES.parent/"data/subset600.csv")["clip"])-{"1064_IEO_DIS_MD"})
v=pd.read_csv(VOTES["crema"]); hv=v.set_index(["clip","mode"])[CR6]
actor=v.drop_duplicates("clip").set_index("clip")["actor"].astype(str)
for name,base,f in [("MiniCPM-o 2.6","minicpm26_crema_std.csv","minicpm26_orders.csv"),("Baichuan-Omni-1.5","baichuan_crema_std.csv","baichuan_orders.csv")]:
    d=pd.concat([pd.read_csv(RES/base,keep_default_na=False),pd.read_csv(RES/"round5"/f,keep_default_na=False)])
    d=d[(d.condition=="standard")&d["item"].isin(sub)]
    for k in ["0","1","2","avg"]:
        g=(d if k=="avg" else d[d.order.astype(str)==k]).groupby(["item","mode"])[[f"p_{c}" for c in CR6]].mean()
        mdl={m:g.xs(m,level="mode").reindex(sub).to_numpy(float) for m in ai.MODES}
        mdl={m:x/x.sum(1,keepdims=True) for m,x in mdl.items()}
        H={m:hv.xs(m,level="mode").loc[sub].to_numpy(float) for m in ai.MODES}
        gr=actor.loc[sub].to_numpy(); gc,u=pd.factorize(gr); folds=np.random.default_rng(1).permutation(len(u))%5
        cal=calibrate_crossfit(gc,folds,mdl,H)
        hp=H["AV"]/H["AV"].sum(1,keepdims=True); hA,hV=ai.smooth(H["A"]),ai.smooth(H["V"])
        rule=lambda a,b: ll(H["AV"],ai.crossfit(gc,folds,(hA,hV,hp),(a,b)))
        Hs,R=rule(hA,hV),rule(clip4(cal["A"]),clip4(cal["V"])); M=ll(H["AV"],cal["AV"])
        Hp=ll(H["AV"],ai.crossfit(gc,folds,(clip4(cal["A"]),clip4(cal["V"]),cal["AV"]),(hA,hV)))
        gap=(Hs-M).mean(); shap=(0.5*((Hs-R)+(Hp-M))).mean()
        print(f"{name} order {k}: calibrated A/V/AV "+" / ".join(f"{ll(H[m],cal[m]).mean():.2f}" for m in ai.MODES)+f" | gap {gap:.2f} | single-cue share {shap/gap:.0%}")
