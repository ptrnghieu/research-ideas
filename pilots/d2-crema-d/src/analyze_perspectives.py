"""Analysis of the extra D2 perspectives for one model (CPU). Plan: ../../2026-12-11-d2-perspectives-plan.md

Inputs: the model's main CREMA-D run (standard prompt; unmanipulated reference), its EmotionTalk run (for the prompt-
language comparison), and the files chain_perspectives.sh writes (<prefix>_noise20.csv, ..._blur2.csv, ..._pairs.csv,
..._zh_crema600.csv, ..._zh_et.csv, ..._trunc0.5.csv, ...). Missing files are skipped.

(a) cue reliability  For each noise / blur level: entropy of the degraded single cue; cue reliance of the AV answer
    (share of clips where AV is closer, in JSD, to the face-only answer than to the voice-only answer); the model's own
    log-linear cue weights (AV from its own degraded A and V). People shift towards the cleaner cue; an observer that
    weights cues by their reliability keeps its weights near constant, because the degraded cue's own answer already
    becomes less certain.
(b) conflicting cues  Which cue wins (AV top = the voice's emotion / the face's emotion / other), for the model and for
    the human rule (log-linear pooling fitted on CREMA-D human votes) applied to people's votes for the voice clip
    (voice-only) and the face clip (face-only); combination given the model's own cues: JSD(AV, human rule on the model's
    own A of the voice clip and V of the face clip), next to the same quantity on natural clips; dubbing control:
    same-emotion pairs from different intensity takes.
(d) prompt language  Chinese vs English prompt: log-likelihood of human votes, cue reliance and weights, paired by clip.
(e) less evidence  Clips cut to 0.5 / 1.0 / 1.5 s vs full: entropy, AV-gain share (vote-matched), cue reliance, and
    log-likelihood of the (full-clip) human votes.
95% intervals: cluster bootstrap over actors (CREMA-D) or dialogues (EmotionTalk).

Run:
  python analyze_perspectives.py --model-name Qwen2.5-Omni-7B --prefix /path/to/persp/qwen25 \
      --base ../results/qwen25omni_full_part1.csv ../results/qwen25omni_full_part2.csv --base-et ../results/qwen25omni_et_test.csv \
      --out ../results/analysis_perspectives_qwen25.md
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import analyze_integration as ai
from analyze_finetune import model_probs
from training_free import ll

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
CODES = list("ADFHNS")
ET = ["angry", "disgusted", "fearful", "happy", "neutral", "sad", "surprised"]
EMO = ["ANG", "DIS", "FEA", "HAP", "NEU", "SAD"]
rng = np.random.default_rng(0)


def load(path, codes):
    if path is None or not Path(path).exists():
        return None
    return model_probs([path], codes)


def get(m, items, mode):
    x = m.xs(mode, level="mode").reindex(items).to_numpy(np.float64)
    return x / x.sum(1, keepdims=True)


def reliance(A, V, AV):
    return (ai.jsd(AV, V) < ai.jsd(AV, A)).astype(float)


def weights(A, V, AV, B, reps=200):
    cl = lambda p: np.clip(p, 1e-4, 1) / np.clip(p, 1e-4, 1).sum(1, keepdims=True)
    wa, wv, _ = ai.fit_pool(cl(A), cl(V), AV)
    bs = np.array([ai.fit_pool(cl(A), cl(V), AV, B.clip_weights(r))[:2] for r in range(reps)])
    ratio = bs[:, 1] / bs[:, 0]
    return f"{wa:.2f}", f"{wv:.2f}", f"{wv / wa:.2f} [{np.percentile(ratio, 2.5):.2f}, {np.percentile(ratio, 97.5):.2f}]"


def matched_gain(A, V, AV, n):
    out = np.zeros(len(n["AV"]))
    for _ in range(5):
        c = {k: rng.multinomial(n[k], p) / n[k][:, None] for k, p in [("A", A), ("V", V), ("AV", AV)]}
        out += (np.minimum(ai.H(c["A"]), ai.H(c["V"])) - ai.H(c["AV"]) > 0) / 5
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-name", required=True)
    ap.add_argument("--prefix", required=True, help="path prefix of the perspective files, e.g. /workspace/out/persp/qwen25")
    ap.add_argument("--base", nargs="+", required=True, help="main CREMA-D run(s) of the same model")
    ap.add_argument("--base-et", default=None)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    P = lambda s: f"{a.prefix}_{s}.csv"

    votes = pd.read_csv(DATA / "human_votes.csv")
    votes = votes[votes["clip"] != "1064_IEO_DIS_MD"]
    hv = votes.set_index(["clip", "mode"])[CODES]
    actor = votes.drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    sub = sorted(set(pd.read_csv(DATA / "subset600.csv")["clip"]) - {"1064_IEO_DIS_MD"})
    base = model_probs(a.base, CODES)
    B = ai.Boot(actor.loc[sub].to_numpy(), 1000)
    hum = lambda clips, md: hv.xs(md, level="mode").loc[clips].to_numpy(float)
    bA, bV, bAV = (get(base, sub, md) for md in ["A", "V", "AV"])
    L = [f"# Extra perspectives: {a.model_name}", "",
         "CREMA-D 600-clip subset unless noted; 95% intervals: cluster bootstrap over actors. 'full' = unmanipulated main run.", ""]

    # ---------------- (a) cue reliability
    L += ["## (a) Cue reliability", "",
          "| Condition | Entropy of the degraded cue | Cue reliance: AV closer to face | w_A | w_V | w_V / w_A | LL of human AV votes |",
          "|---|---|---|---|---|---|---|"]
    hAV = hum(sub, "AV")
    L.append(f"| full | A {ai.f(B.ci_mean(ai.H(bA)))} / V {ai.f(B.ci_mean(ai.H(bV)))} | {ai.f(B.ci_mean(reliance(bA, bV, bAV)))} | "
             + " | ".join(weights(bA, bV, bAV, B)) + f" | {ai.f(B.ci_mean(ll(hAV, bAV)))} |")
    for kind, levels in [("noise", [20, 10, 5, 0]), ("blur", [2, 4, 8])]:
        for lv in levels:
            m = load(P(f"{kind}{lv}"), CODES)
            if m is None:
                continue
            ok = [c for c in sub if all((c, md) in m.index for md in (["A", "AV"] if kind == "noise" else ["V", "AV"]))]
            Bk = ai.Boot(actor.loc[ok].to_numpy(), 1000)
            A = get(m, ok, "A") if kind == "noise" else get(base, ok, "A")
            V = get(m, ok, "V") if kind == "blur" else get(base, ok, "V")
            AV = get(m, ok, "AV")
            deg = A if kind == "noise" else V
            lab = f"voice noise, SNR {lv} dB" if kind == "noise" else f"face blur, sigma {lv}"
            L.append(f"| {lab} | {'A' if kind == 'noise' else 'V'} {ai.f(Bk.ci_mean(ai.H(deg)))} | {ai.f(Bk.ci_mean(reliance(A, V, AV)))} | "
                     + " | ".join(weights(A, V, AV, Bk)) + f" | {ai.f(Bk.ci_mean(ll(hum(ok, 'AV'), AV)))} |")
    L += ["", "Expected for a reliability-weighting observer: reliance moves towards the clean cue as the other is degraded, "
          "while the fitted weights on the model's *own* degraded answers stay roughly constant.", ""]

    # ---------------- (b) conflicting cues
    pr = pd.read_csv(DATA / "conflict_pairs.csv")
    m = load(P("pairs"), CODES)
    if m is not None:
        pr = pr[pr["pair"].isin(m.xs("AV", level="mode").index)]
        allc = sorted(set(votes["clip"]))
        H = {md: hum(allc, md) for md in ["A", "V", "AV"]}
        _, _, rule = ai.fit_pool(ai.smooth(H["A"]), ai.smooth(H["V"]), H["AV"] / H["AV"].sum(1, keepdims=True))
        L += ["## (b) Conflicting cues (face of one clip + voice of another; same actor and sentence)", ""]
        for kind, g in pr.groupby("kind"):
            items, vc, fc = g["pair"].tolist(), g["voice_clip"].tolist(), g["face_clip"].tolist()
            Bp = ai.Boot(g["actor"].astype(str).to_numpy(), 1000)
            AVm = get(m, items, "AV")
            pred = ai.pool_predict(ai.smooth(hum(vc, "A")), ai.smooth(hum(fc, "V")), rule.x)
            own = ai.pool_predict(np.clip(get(base, vc, "A"), 1e-4, 1), np.clip(get(base, fc, "V"), 1e-4, 1), rule.x)
            ve = g["voice_emotion"].map({e: i for i, e in enumerate(EMO)}).to_numpy()
            fe = g["face_emotion"].map({e: i for i, e in enumerate(EMO)}).to_numpy()
            L += [f"### {kind} ({len(items)} pairs)", "",
                  "| Who | AV top = voice's emotion | AV top = face's emotion | other |", "|---|---|---|---|"]
            for who, p in [("model", AVm), ("human rule on people's votes for the two source clips", pred),
                           ("human rule on the model's own A and V of the source clips", own)]:
                t = p.argmax(1)
                L.append(f"| {who} | {ai.f(Bp.ci_mean(t == ve))} | {ai.f(Bp.ci_mean(t == fe))} | {ai.f(Bp.ci_mean((t != ve) & (t != fe)))} |")
            L += ["", f"JSD(model AV, human rule on people's source votes): {ai.f(Bp.ci_mean(ai.jsd(AVm, pred)), 3)}; "
                  f"JSD(model AV, human rule on the model's own source answers): {ai.f(Bp.ci_mean(ai.jsd(AVm, own)), 3)}.", ""]
            if kind.startswith("control"):
                orig = get(base, fc, "AV")
                L += [f"Dubbing control: JSD(dubbed same-emotion AV, the face clip's original AV) = {ai.f(Bp.ci_mean(ai.jsd(AVm, orig)), 3)}; "
                      f"AV top = the emotion: dubbed {ai.f(Bp.ci_mean(AVm.argmax(1) == ve))} vs original {ai.f(Bp.ci_mean(orig.argmax(1) == ve))}.", ""]
        nat = ai.jsd(bAV, ai.pool_predict(np.clip(bA, 1e-4, 1), np.clip(bV, 1e-4, 1), rule.x))
        L += [f"Reference, natural (congruent) clips of the subset: JSD(model AV, human rule on its own A and V) = {ai.f(B.ci_mean(nat), 3)}.", ""]

    # ---------------- (d) prompt language
    L += ["## (d) Prompt language (Chinese vs English; standard prompt)", ""]
    for ds, zh_path, en_src, codes in [("CREMA-D 600", P("zh_crema600"), base, CODES),
                                       ("EmotionTalk test", P("zh_et"), load(a.base_et, ET) if a.base_et else None, ET)]:
        zh = load(zh_path, codes)
        if zh is None or en_src is None:
            continue
        if ds.startswith("CREMA"):
            items, grp, H = sub, actor.loc[sub].to_numpy(), {md: hum(sub, md) for md in ["A", "V", "AV"]}
            modes = ["A", "V", "AV"]
        else:
            ev = pd.read_csv(DATA / "emotiontalk_votes.csv")
            items = sorted(set(zh.index.get_level_values(0)) & set(en_src.index.get_level_values(0)))
            grp = np.array(["_".join(c.split("_")[:2]) for c in items])
            evi = ev.set_index(["clip", "mode"])
            H = {md: evi.xs(md, level="mode").reindex(items)[codes].to_numpy(float) for md in ["T", "A", "V", "AV"]}
            modes = ["T", "A", "V", "AV"]
        Bd = ai.Boot(grp, 1000)
        L += [f"### {ds}", "", "| Version | LL, English | LL, Chinese | Chinese − English |", "|---|---|---|---|"]
        for md in modes:
            keep = H[md].sum(1) > 0
            e, z = get(en_src, items, md), get(zh, items, md)
            le, lz = ll(H[md][keep], e[keep]), ll(H[md][keep], z[keep])
            Bm = ai.Boot(grp[keep], 1000)
            L.append(f"| {md} | {ai.f(Bm.ci_mean(le))} | {ai.f(Bm.ci_mean(lz))} | {ai.f(Bm.ci_mean(lz - le))} |")
        eA, eV, eAV = (get(en_src, items, md) for md in ["A", "V", "AV"])
        zA, zV, zAV = (get(zh, items, md) for md in ["A", "V", "AV"])
        L += ["", f"Cue reliance (AV closer to face): English {ai.f(Bd.ci_mean(reliance(eA, eV, eAV)))}, "
              f"Chinese {ai.f(Bd.ci_mean(reliance(zA, zV, zAV)))}; w_V / w_A: English {weights(eA, eV, eAV, Bd)[2]}, "
              f"Chinese {weights(zA, zV, zAV, Bd)[2]}.", ""]

    # ---------------- (e) less evidence
    n = {md: hum(sub, md).sum(1).astype(int) for md in ["A", "V", "AV"]}
    L += ["## (e) Less evidence (clips cut to their first t seconds; human votes are for the full clips)", "",
          "| Length | Entropy A | Entropy V | Entropy AV | AV-gain share (vote-matched) | Cue reliance | LL of human AV votes |",
          "|---|---|---|---|---|---|---|"]
    for t in ["0.5", "1.0", "1.5", "full"]:
        m = base if t == "full" else load(P(f"trunc{t}"), CODES)
        if m is None:
            continue
        ok = [c for c in sub if all((c, md) in m.index for md in ["A", "V", "AV"])]
        idx = [sub.index(c) for c in ok]
        Bt = ai.Boot(actor.loc[ok].to_numpy(), 1000)
        A, V, AV = (get(m, ok, md) for md in ["A", "V", "AV"])
        g = matched_gain(A, V, AV, {k: v[idx] for k, v in n.items()})
        L.append(f"| {t if t == 'full' else t + ' s'} | {ai.f(Bt.ci_mean(ai.H(A)))} | {ai.f(Bt.ci_mean(ai.H(V)))} | {ai.f(Bt.ci_mean(ai.H(AV)))} | "
                 f"{ai.f(Bt.ci_mean(g))} | {ai.f(Bt.ci_mean(reliance(A, V, AV)))} | {ai.f(Bt.ci_mean(ll(hum(ok, 'AV'), AV)))} |")
    hA, hVv, hAVv = (hum(sub, md) / n[md][:, None] for md in ["A", "V", "AV"])
    L += ["", f"People (full clips): AV-gain share {ai.f(B.ci_mean(np.minimum(ai.H(hA), ai.H(hVv)) - ai.H(hAVv) > 0))}, "
          f"cue reliance {ai.f(B.ci_mean(reliance(hA, hVv, hAVv)))}.", ""]
    a.out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
