"""Figures for the ICME paper, computed from the result files (re-run after any new result).

Every figure is drawn at its printed size (single column 3.45 in, double column 7.1 in) with 6-7.5 pt text, so no
scaling happens in LaTeX. House style after figures4papers: sans-serif, black left/bottom spines, no grid, frameless
legends, pastel fills with dark edges.

One colour per concept, in every figure:
  PEOPLE      blue   people's votes, the human reference, the human pooling rule applied to people's votes
  PERCEPTION  red    the perception gap
  COMBINATION green  the combination gap; the human pooling rule applied to a model's own single-cue answers
  MODEL       grey   a model's own answers
Models are told apart by marker or position, never by extra hues.

  fig1_method.pdf   the three predictors H, R, M and the two gaps (schematic, single column)
  fig2_gap.pdf      perception and combination gap per model and dataset, and the voice/face split (double column)
  fig3_tests.pdf    three tests of combination: AV gain, conflicting cues, degraded face (double column)
  fig4_emotion.pdf  perception gap by emotion (single column)
"""

import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Patch

HERE = Path(__file__).parent
ROOT = HERE.parents[2] / "pilots" / "d2-crema-d"
RES, DATA = ROOT / "results", ROOT / "data"
sys.path.insert(0, str(ROOT / "src"))
import analyze_integration as ai  # noqa: E402
from analyze_finetune import model_probs  # noqa: E402

PEOPLE, PEOPLE_FILL, PEOPLE_LIGHT = "#0F4D92", "#7FA6D3", "#C9DDF2"
PERC, PERC_FILL, PERC_LIGHT = "#B64342", "#E9A6A1", "#F6CFCB"
COMB, COMB_FILL, COMB_LIGHT = "#3E8E41", "#8BCF8B", "#DDF3DE"
MODEL, MODEL_FILL = "#4D4D4D", "#BDBDBD"
INK = "#222222"
COL1, COL2 = 3.45, 7.1  # printed widths (in)

plt.rcParams.update({
    "font.family": ["Helvetica", "Arial", "TeX Gyre Heros", "Nimbus Sans", "Liberation Sans", "DejaVu Sans"],
    "font.size": 7, "axes.titlesize": 7.5, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
    "legend.fontsize": 6.5, "axes.spines.right": False, "axes.spines.top": False, "axes.linewidth": 0.8,
    "xtick.major.width": 0.8, "ytick.major.width": 0.8, "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "legend.frameon": False, "pdf.fonttype": 42, "axes.edgecolor": "black", "hatch.linewidth": 0.6,
    "axes.titleweight": "bold",
})
EDGE = dict(edgecolor="black", linewidth=0.6)
CI = re.compile(r"(-?\d+\.\d+) \[(-?\d+\.\d+), (-?\d+\.\d+)\]")
MODELS = ["Qwen2.5-Omni", "MiniCPM-o 4.5", "MiniCPM-o 2.6", "Baichuan-Omni-1.5"]
TICK = {"Qwen2.5-Omni": "Qwen2.5-\nOmni", "MiniCPM-o 4.5": "MiniCPM-o\n4.5", "MiniCPM-o 2.6": "MiniCPM-o\n2.6",
        "Baichuan-Omni-1.5": "Baichuan-\nOmni-1.5"}
SETS = ["CREMA-D", "RAVDESS", "EmotionTalk"]
num = lambda t: [float(x) for x in re.findall(r"-?\d+\.\d+(?:e-?\d+)?", str(t))]


def save(fig, name):
    fig.savefig(HERE / f"{name}.pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(HERE / f"{name}.png", dpi=300, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def section(path, start="## Prompt: standard", end="## Prompt: cue"):
    t = Path(path).read_text()
    a = t.find(start)
    b = t.find(end, a + 1)
    return t[a:b if b > 0 else None]


def row(text, label):
    for line in text.splitlines():
        if line.startswith(f"| {label}"):
            return [tuple(float(x) for x in m.groups()) for m in CI.finditer(line)]
    return None


# ---------------------------------------------------------------- figure 1: method
def fig1():
    fig, ax = plt.subplots(figsize=(COL1, 1.75))
    ax.set_xlim(0, 10); ax.set_ylim(0.45, 4.6); ax.axis("off")

    def box(x, y, w, h, text, ec, fc, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", ec=ec, fc=fc, lw=0.9))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=6.5, color=INK, linespacing=1.0,
                weight="bold" if bold else "normal")

    def arrow(p, q):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=7, lw=0.8, color=INK))

    h = 0.78
    ys = [3.55, 2.25, 0.95]
    ax.text(1.42, 4.45, "input", ha="center", fontsize=6.5, style="italic", color=INK)
    ax.text(4.75, 4.45, "combination", ha="center", fontsize=6.5, style="italic", color=INK)
    ax.text(7.6, 4.45, "prediction", ha="center", fontsize=6.5, style="italic", color=INK)
    rows = [("people's\nA and V votes", PEOPLE, PEOPLE_LIGHT, "human\npooling rule", PEOPLE, PEOPLE_LIGHT, "$H$"),
            ("model's\nA and V answers", MODEL, "white", "human\npooling rule", PEOPLE, PEOPLE_LIGHT, "$R$"),
            ("model given\nvoice + face", MODEL, "white", "model's own\ncombination", MODEL, MODEL_FILL, "$M$")]
    for y, (t1, e1, f1, t2, e2, f2, lab) in zip(ys, rows):
        box(0.05, y - h / 2, 2.75, h, t1, e1, f1)
        box(3.55, y - h / 2, 2.4, h, t2, e2, f2)
        box(6.85, y - h / 2, 1.5, h, lab, INK, "white", bold=True)
        arrow((2.8, y), (3.55, y)); arrow((5.95, y), (6.85, y))
    for (ya, yb, col, lab) in [(ys[0], ys[1], PERC, "perception\ngap"), (ys[1], ys[2], COMB, "combination\ngap")]:
        x = 8.55
        ax.plot([x, x + 0.18, x + 0.18, x], [ya - 0.05, ya - 0.05, yb + 0.05, yb + 0.05], color=col, lw=1.4,
                solid_capstyle="butt")
        ax.text(x + 0.3, (ya + yb) / 2, lab, ha="left", va="center", fontsize=6.5, color=col, weight="bold",
                linespacing=1.0)
    save(fig, "fig1_method")


# ---------------------------------------------------------------- figure 2: gaps and voice/face split
def fig2():
    d = pd.read_csv(RES / "analysis_decomposition_robust.csv")
    d = d[d["folds"] != "speaker (LOSO)"]
    vf = pd.read_csv(RES / "analysis_extra_calibrated_voiceface.csv")
    fig = plt.figure(figsize=(COL2, 1.6))
    gs = fig.add_gridspec(1, 4, width_ratios=[1, 1, 1, 0.9], wspace=0.12)
    axes = [fig.add_subplot(gs[i]) for i in range(4)]
    yy = np.arange(len(MODELS)); h = 0.36
    for k, (ax, ds) in enumerate(zip(axes[:3], SETS)):
        for i, m in enumerate(MODELS):
            r = d[(d["model"] == m) & (d["dataset"] == ds)].iloc[0]
            for val, ci, fc, off in [(r["shap_perc"], num(r["shap_perc_ci"]), PERC_FILL, -h / 2),
                                     (r["shap_comb"], num(r["shap_comb_ci"]), COMB_FILL, h / 2)]:
                ax.barh(i + off, val, height=h, color=fc, zorder=2, **EDGE)
                ax.errorbar(val, i + off, xerr=[[val - ci[0]], [ci[1] - val]], fmt="none", ecolor="black", lw=0.6,
                            capsize=1.3, zorder=3)
            ax.plot([r["gap"]] * 2, [i - h - 0.05, i + h + 0.05], color=PEOPLE, lw=1.3, zorder=4)
        ax.axvline(0, color="black", lw=0.6)
        ax.set_xlim(-0.2, 1.8); ax.set_xticks([0, 0.5, 1.0, 1.5], ["0", "0.5", "1", "1.5"])
        ax.set_xlabel("bits per AV vote")
        ax.set_title(f"({'abc'[k]}) {ds}", loc="left", pad=3)
        ax.set_ylim(len(MODELS) - 0.45, -0.55)
        ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
        ax.set_yticks(yy, MODELS if k == 0 else [""] * len(MODELS))
    a = axes[3]
    marks = {"CREMA-D": "o", "RAVDESS": "s", "EmotionTalk": "^"}
    for ds, mk in marks.items():
        sh = []
        for m in MODELS:
            r = vf[(vf["model"] == m) & (vf["dataset"] == ds)].iloc[0]
            sh.append(r["face"] / (r["voice"] + r["face"]))
        a.plot(sh, yy, mk, ms=3.6, mfc="white" if ds != "CREMA-D" else PERC, mec=PERC, mew=0.9, ls="none", label=ds)
    a.axvline(0.5, color="black", lw=0.5, ls=(0, (2, 2)))
    a.set_xlim(0.4, 0.75); a.set_xticks([0.4, 0.5, 0.6, 0.7], ["40%", "50%", "60%", "70%"])
    a.set_xlabel("share of perception gap from the face")
    a.set_ylim(len(MODELS) - 0.45, -0.55); a.set_yticks(yy, [""] * len(MODELS))
    a.spines["left"].set_visible(False); a.tick_params(axis="y", length=0)
    a.set_title("(d) Face share", loc="left", pad=3)
    handles = [Patch(fc=PERC_FILL, label="perception gap", **EDGE), Patch(fc=COMB_FILL, label="combination gap", **EDGE),
               Line2D([], [], color=PEOPLE, lw=1.3, label="total gap $H-M$")] + \
              [Line2D([], [], marker=mk, ls="none", ms=3.6, mec=PERC, mew=0.9, mfc=PERC if ds == "CREMA-D" else "white",
                      label=f"(d) {ds}") for ds, mk in marks.items()]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=6, columnspacing=1.4,
               handlelength=1.4, handletextpad=0.5)
    save(fig, "fig2_gap")


# ---------------------------------------------------------------- figure 3: three tests of combination
def fig3():
    fig, axes = plt.subplots(1, 3, figsize=(COL2, 1.75), gridspec_kw={"width_ratios": [1.15, 0.9, 1.0], "wspace": 0.38})
    a, b, c = axes
    files = {"Qwen2.5-Omni": "integration_qwen_crema.md", "MiniCPM-o 4.5": "integration_minicpm_crema.md",
             "Baichuan-Omni-1.5": "integration_baichuan_crema.md"}
    names = list(files)
    act = [row(section(RES / f), "model, actual")[0][0] for f in files.values()]
    rul = [row(section(RES / f), "human rule applied to the model's A and V")[0][0] for f in files.values()]
    people = row(section(RES / files["Qwen2.5-Omni"]), "humans, actual")[0][0]
    x = np.arange(len(names)); w = 0.36
    for vals, fc, off in [(act, MODEL_FILL, -w / 2), (rul, COMB_FILL, w / 2)]:
        bars = a.bar(x + off, vals, width=w, color=fc, zorder=2, **EDGE)
        for bb, v in zip(bars, vals):
            a.text(bb.get_x() + bb.get_width() / 2, v + 0.008, f"{v:.2f}", ha="center", va="bottom", fontsize=5.6)
    a.axhline(people, color=PEOPLE, lw=1.2, ls=(0, (4, 2)))
    a.text(len(names) - 0.45, people + 0.01, f"people {people:.2f}", ha="right", va="bottom", color=PEOPLE, fontsize=6)
    a.set_xticks(x, [TICK[n] for n in names], fontsize=5.8); a.tick_params(axis="x", length=0)
    a.set_ylim(0, 0.42); a.set_yticks([0, 0.1, 0.2, 0.3, 0.4])
    a.set_ylabel("share of clips more\ncertain with both cues")
    a.set_title("(a) Audio-visual gain", loc="left", pad=3)

    srcs = {"Qwen2.5-Omni": "analysis_perspectives_qwen25.md", "Baichuan-Omni-1.5": "analysis_perspectives_baichuan.md"}
    groups = [("model", MODEL_FILL), ("human rule on the model's own", COMB_FILL), ("human rule on people's votes", PEOPLE_LIGHT)]
    x = np.arange(len(srcs)); w = 0.26
    for k, (key, fc) in enumerate(groups):
        vals = [row(section(RES / f, "### conflict", "### control"), key)[1][0] for f in srcs.values()]
        bars = b.bar(x + (k - 1) * w, vals, width=w, color=fc, zorder=2, **EDGE)
        for bb, v in zip(bars, vals):
            b.text(bb.get_x() + bb.get_width() / 2, v + 0.012, f"{v:.2f}", ha="center", va="bottom", fontsize=5.6)
    b.set_xticks(x, [TICK[n] for n in srcs], fontsize=5.8); b.tick_params(axis="x", length=0)
    b.set_ylim(0, 0.72); b.set_yticks([0, 0.2, 0.4, 0.6])
    b.set_ylabel("share of pairs won by\nthe face's emotion")
    b.set_title("(b) Conflicting voice and face", loc="left", pad=3)

    sub = sorted(set(pd.read_csv(DATA / "subset600.csv")["clip"]) - {"1064_IEO_DIS_MD"})
    actor = pd.read_csv(DATA / "human_votes.csv").drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    for name, files_, tag, mk, dx in [("Qwen2.5-Omni", ["qwen25omni_full_part1.csv", "qwen25omni_full_part2.csv"], "qwen25", "o", -0.12),
                                      ("Baichuan-Omni-1.5", ["baichuan_crema_std.csv"], "baichuan", "s", 0.12)]:
        pts = []
        runs = [(0, [RES / f for f in files_])] + [(s, [RES / "persp" / f"{tag}_blur{s}.csv"]) for s in [2, 4, 8]]
        for lv, paths in runs:
            V = model_probs(paths, list("ADFHNS")).xs("V", level="mode").reindex(sub).dropna()
            B = ai.Boot(actor.loc[V.index].to_numpy(), 1000)
            pts.append((lv, *B.ci_mean((V.to_numpy().argmax(1) == 4).astype(float))))
        pts = np.array(pts)
        xs = np.array([0, 1, 2, 3]) + dx
        c.errorbar(xs, pts[:, 1], yerr=[pts[:, 1] - pts[:, 2], pts[:, 3] - pts[:, 1]], color=MODEL, lw=0.9, marker=mk,
                   ms=3.5, mfc="white", mew=0.9, capsize=1.5, elinewidth=0.6, label=name)
    c.set_xticks([0, 1, 2, 3], ["none", "2", "4", "8"]); c.set_xlim(-0.4, 3.4)
    c.set_ylim(0.45, 0.85); c.set_yticks([0.5, 0.6, 0.7, 0.8])
    c.set_xlabel("face blur $\\sigma$ (px)"); c.set_ylabel("share of 'Neutral'\nface-only answers")
    c.set_title("(c) Degraded face", loc="left", pad=3)
    c.legend(loc="lower right", fontsize=6, handlelength=1.6)
    fig.legend(handles=[Patch(fc=MODEL_FILL, label="model's own answer", **EDGE),
                        Patch(fc=COMB_FILL, label="human pooling rule on the model's single-cue answers", **EDGE),
                        Patch(fc=PEOPLE_LIGHT, label="human pooling rule on people's votes", **EDGE),
                        Line2D([], [], color=PEOPLE, lw=1.2, ls=(0, (4, 2)), label="people")],
               loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=4, columnspacing=1.4, handlelength=1.4,
               handletextpad=0.5)
    save(fig, "fig3_tests")


# ---------------------------------------------------------------- figure 4: perception gap by emotion
def fig4():
    em = pd.read_csv(RES / "analysis_extra_calibrated_emotion.csv")
    canon = {"Angry": "Anger", "Disgusted": "Disgust", "Fearful": "Fear", "Surprised": "Surprise"}
    em["emotion"] = em["emotion"].replace(canon)
    order = ["Neutral", "Calm", "Happy", "Sad", "Anger", "Fear", "Disgust", "Surprise"]
    fig, axes = plt.subplots(1, 3, figsize=(COL1, 1.55), sharey=True,
                             gridspec_kw={"wspace": 0.08, "width_ratios": [6, 8, 7]})
    for ax, ds in zip(axes, SETS):
        e = em[em["dataset"] == ds]
        emos = [o for o in order if o in set(e["emotion"])]
        for i, emo in enumerate(emos):
            v = e[e["emotion"] == emo]["perception"].to_numpy()
            ax.plot([i, i], [v.min(), v.max()], color=PERC_FILL, lw=2.2, solid_capstyle="round", zorder=1)
            ax.plot(i, v.mean(), "o", color=PERC, ms=3.2, zorder=2)
        ax.axhline(0, color="black", lw=0.5)
        ax.set_xticks(range(len(emos)), emos, rotation=60, ha="right", fontsize=5.8, rotation_mode="anchor")
        ax.tick_params(axis="x", length=0)
        ax.set_xlim(-0.6, len(emos) - 0.4)
        ax.set_title(ds, loc="center", pad=2, fontsize=6.5)
        if ds != "CREMA-D":
            ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0)
    axes[0].set_ylabel("perception gap\n(bits per AV vote)")
    axes[0].set_ylim(-0.4, 3.5); axes[0].set_yticks([0, 1, 2, 3])
    save(fig, "fig4_emotion")


if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4()
    for old in ["fig1_concept", "fig4_where"]:
        for ext in ["pdf", "png"]:
            (HERE / f"{old}.{ext}").unlink(missing_ok=True)
    print("written:", sorted(p.name for p in HERE.glob("fig*.pdf")))
