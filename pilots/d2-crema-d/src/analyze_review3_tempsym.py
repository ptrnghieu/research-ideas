"""Review 3: Shapley split with temperature-only calibration in ALL three conditions (symmetric). Run: python analyze_review3_tempsym.py"""
import sys; sys.path.insert(0,'.')
import numpy as np
import analyze_decomposition_robust as adr, analyze_integration as ai
from analyze_review3 import ACTED, calib_fit_temp, NAME
from training_free import calib_apply
def temp_all(gcodes, folds, model, human):
    out={m:np.zeros_like(model[m]) for m in ai.MODES}
    for k in range(folds.max()+1):
        te=folds[gcodes]==k
        for m in ai.MODES:
            out[m][te]=calib_apply(model[m][te], calib_fit_temp(model[m][~te], human[m][~te]))
    return out
orig=adr.calibrate_crossfit
for (m,ds),files in ACTED.items():
    adr.calibrate_crossfit=temp_all
    c=adr.components(ds,files); s=adr.summarise(c)
    B=ai.Boot(c["groups"],1000)
    print(f"| {m} | {NAME[ds]} | {ai.f(B.ci_mean(s['gap']))} | {ai.f(B.ci_mean(s['shap_p']))} | {ai.f(B.ci_mean(s['shap_c']))} | {s['shap_p'].mean()/s['gap'].mean():.0%} | cue-first {s['p1'].mean()/s['gap'].mean():.0%} |", flush=True)
adr.calibrate_crossfit=orig
