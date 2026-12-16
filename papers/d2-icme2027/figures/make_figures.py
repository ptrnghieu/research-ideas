"""Figures for the ICME paper, computed from the result files (re-run after any new result).

House style follows figures4papers (github.com/ChenLiu-1996/figures4papers): Helvetica-like sans, thick black
left/bottom spines, no grid, frameless legends (in their own area where needed), pastel fills with black edges,
values printed on the marks. Figures are drawn large and scaled into the paper (effective text size about 7-8 pt).

One colour meaning across every figure:
  PEOPLE  blue   people's votes / the human reference
  MODEL   red    the models' answers and the perception part of the gap
  RULE    green  the human rule applied to a model's own single-cue answers, and the combination part
Models are told apart by line style / marker, never by extra hues.

  fig1_concept.pdf   the question and the answer (schematic)
  fig2_gap.pdf       the AV gap split into perception and combination (calibrated answers, Shapley average of both orders), per model and dataset
  fig3_tests.pdf     combination under three tests: AV gain, conflicting cues, degraded face
  fig4_where.pdf     where the perception part lies: voice vs face, and per emotion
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

PAL = {  # figures4papers palette
    "blue_main": "#0F4D92", "blue_secondary": "#3775BA", "blue_light": "#C9DDF2",
    "green_1": "#DDF3DE", "green_2": "#AADCA9", "green_3": "#8BCF8B", "green_dark": "#3E8E41",
    "red_1": "#F6CFCB", "red_2": "#E9A6A1", "red_strong": "#B64342",
    "neutral": "#CFCECE", "grey": "#767676", "ink": "#272727",
}
PEOPLE, MODEL, MODEL_FILL, RULE, RULE_FILL = PAL["blue_main"], PAL["red_strong"], PAL["red_2"], PAL["green_dark"], PAL["green_3"]

plt.rcParams.update({
    "font.family": ["Helvetica", "Arial", "TeX Gyre Heros", "Nimbus Sans", "Liberation Sans", "DejaVu Sans"],
    "font.size": 16, "axes.titlesize": 17, "axes.labelsize": 16, "xtick.labelsize": 15, "ytick.labelsize": 15,
    "legend.fontsize": 15, "axes.spines.right": False, "axes.spines.top": False, "axes.linewidth": 2,
    "xtick.major.width": 2, "ytick.major.width": 2, "xtick.major.size": 5, "ytick.major.size": 5,
    "legend.frameon": False, "pdf.fonttype": 42, "svg.fonttype": "none", "axes.edgecolor": "black",
})
CI = re.compile(r"(-?\d+\.\d+) \[(-?\d+\.\d+), (-?\d+\.\d+)\]")
MODELS = ["Qwen2.5-Omni", "MiniCPM-o 4.5", "MiniCPM-o 2.6", "Baichuan-Omni-1.5"]
SHORT = {"Qwen2.5-Omni": "Qwen2.5\nOmni", "MiniCPM-o 4.5": "MiniCPM-o\n4.5", "MiniCPM-o 2.6": "MiniCPM-o\n2.6",
         "Baichuan-Omni-1.5": "Baichuan\nOmni-1.5"}


def save(fig, name):
    fig.savefig(HERE / f"{name}.pdf", bbox_inches="tight", pad_inches=0.05)
    fig.savefig(HERE / f"{name}.png", dpi=300, bbox_inches="tight", pad_inches=0.05)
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


# ---------------------------------------------------------------- figure 1: concept
def fig1():
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.set_xlim(-0.1, 10.5); ax.set_ylim(-0.6, 5.0); ax.axis("off")

    def box(x, y, w, h, text, ec="black", fc="white", lw=2.0):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", ec=ec, fc=fc, lw=lw))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=15, linespacing=1.05, color=PAL["ink"])

    def arrow(p, q, color="black"):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=16, lw=1.8, color=color))

    box(0.0, 3.0, 1.45, 0.95, "voice")
    box(0.0, 0.55, 1.45, 0.95, "face")
    box(2.15, 3.0, 2.4, 0.95, "voice-only\njudgement", ec=MODEL, fc=PAL["red_1"], lw=2.6)
    box(2.15, 0.55, 2.4, 0.95, "face-only\njudgement", ec=MODEL, fc=PAL["red_1"], lw=2.6)
    box(5.3, 1.78, 2.3, 0.95, "combination", ec=RULE, fc=PAL["green_1"], lw=2.6)
    box(8.15, 1.78, 2.2, 0.95, "voice + face\njudgement")
    arrow((1.45, 3.47), (2.15, 3.47)); arrow((1.45, 1.02), (2.15, 1.02))
    arrow((4.55, 3.3), (5.8, 2.73)); arrow((4.55, 1.2), (5.8, 1.78)); arrow((7.6, 2.25), (8.15, 2.25))
    for x, w, y in [(2.15, 2.4, 4.5), (8.15, 2.2, 3.25)]:
        ax.text(x + w / 2, y, "people's votes", ha="center", va="center", fontsize=14, color=PEOPLE, weight="bold")
    ax.text(3.35, -0.25, "perception: the source of the gap", ha="center", fontsize=14, color=MODEL, style="italic")
    ax.text(6.45, 1.45, "not the source", ha="center", va="top", fontsize=14, color=RULE, style="italic")
    save(fig, "fig1_concept")


# ---------------------------------------------------------------- figure 2: gap decomposition
def fig2():
    d = pd.read_csv(RES / "analysis_decomposition_robust.csv")
    d = d[d["folds"] != "speaker (LOSO)"].rename(columns={"shap_perc": "perception", "shap_comb": "combination",
                                                           "shap_perc_ci": "perc_ci", "shap_comb_ci": "comb_ci", "gap": "total"})
    d["model"] = d["model"].replace({"Qwen2.5-Omni-7B": "Qwen2.5-Omni"})
    sets = ["CREMA-D", "RAVDESS", "EmotionTalk"]
    num = lambda t: [float(x) for x in re.findall(r"-?\d+\.\d+(?:e-?\d+)?", t)]
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.6), sharey=True, gridspec_kw={"wspace": 0.12})
    x = np.arange(len(MODELS)); w = 0.36
    for ax, ds in zip(axes, sets):
        for i, m in enumerate(MODELS):
            r = d[(d["model"] == m) & (d["dataset"] == ds)]
            if r.empty:
                continue
            r = r.iloc[0]
            for val, cis, fc, off in [(r["perception"], num(r["perc_ci"]), MODEL_FILL, -w / 2),
                                      (r["combination"], num(r["comb_ci"]), RULE_FILL, w / 2)]:
                ax.bar(i + off, val, width=w, color=fc, edgecolor="black", lw=1.5, zorder=2)
                ax.errorbar(i + off, val, yerr=[[val - cis[0]], [cis[1] - val]], fmt="none", ecolor="black", lw=1.3,
                            capsize=3, zorder=3)
            ax.scatter(i, r["total"], marker="D", s=58, color=PEOPLE, edgecolor="white", lw=1.2, zorder=4)
        ax.axhline(0, color="black", lw=1.5)
        ax.set_xticks(x, [SHORT[m] for m in MODELS], fontsize=12.5)
        ax.tick_params(axis="x", length=0)
        ax.set_title(ds, pad=8)
        ax.set_ylim(-0.35, 1.8)
    axes[0].set_ylabel("Bits per vote\n(people's audio-visual votes)")
    for ax in axes:
        ax.set_yticks([0, 0.5, 1.0, 1.5])
    fig.legend(handles=[Patch(fc=MODEL_FILL, ec="black", lw=1.5, label="Perception part"),
                        Patch(fc=RULE_FILL, ec="black", lw=1.5, label="Combination part"),
                        Line2D([], [], marker="D", ls="", color=PEOPLE, mec="white", ms=9, label="Total gap  ($H-M$)")],
               loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=3, columnspacing=2.2, handlelength=1.4)
    save(fig, "fig2_gap")


# ---------------------------------------------------------------- figure 3: three tests of combination
def fig3():
    fig, axes = plt.subplots(1, 3, figsize=(17, 4.6), gridspec_kw={"width_ratios": [1.15, 1.0, 1.0], "wspace": 0.32})
    a, b, c = axes

    # (a) AV gain: model actual vs human rule on the model's own cues; people as reference line
    files = {"Qwen2.5-Omni": "integration_qwen_crema.md", "MiniCPM-o 4.5": "integration_minicpm_crema.md",
             "Baichuan-Omni-1.5": "integration_baichuan_crema.md"}
    names = list(files)
    act = [row(section(RES / f), "model, actual")[0][0] for f in files.values()]
    rul = [row(section(RES / f), "human rule applied to the model's A and V")[0][0] for f in files.values()]
    people = row(section(RES / files["Qwen2.5-Omni"]), "humans, actual")[0][0]
    x = np.arange(len(names)); w = 0.36
    for vals, fc, off, lab in [(act, MODEL_FILL, -w / 2, "Model"), (rul, RULE_FILL, w / 2, "Human rule on model's cues")]:
        bars = a.bar(x + off, vals, width=w, color=fc, edgecolor="black", lw=1.5, label=lab, zorder=2)
        for bb, v in zip(bars, vals):
            a.text(bb.get_x() + bb.get_width() / 2, v + 0.008, f"{v:.2f}", ha="center", va="bottom", fontsize=12.5)
    a.axhline(people, color=PEOPLE, lw=2.5, ls=(0, (5, 3)))
    a.text(len(names) - 0.5, people + 0.012, f"People  {people:.2f}", ha="right", va="bottom", color=PEOPLE, fontsize=14, weight="bold")
    a.set_xticks(x, [SHORT[n] for n in names], fontsize=12.5); a.tick_params(axis="x", length=0)
    a.set_ylim(0, 0.40); a.set_ylabel("Clips more certain\nwith both cues")
    a.set_title("(a) Audio-visual gain", loc="left", pad=8)

    # (b) conflicting cues: share of pairs won by the face's emotion
    srcs = {"Qwen2.5-Omni": "analysis_perspectives_qwen25.md", "Baichuan-Omni-1.5": "analysis_perspectives_baichuan.md"}
    groups = [("Model", "model", MODEL_FILL), ("Human rule on\nmodel's cues", "human rule on the model's own", RULE_FILL),
              ("Human rule on\npeople's votes", "human rule on people's votes", PAL["blue_light"])]
    x = np.arange(len(srcs)); w = 0.26
    for k, (lab, key, fc) in enumerate(groups):
        vals = []
        for f in srcs.values():
            sec = section(RES / f, "### conflict", "### control")
            vals.append(row(sec, key)[1][0])  # columns: voice wins, face wins, other
        bars = b.bar(x + (k - 1) * w, vals, width=w, color=fc, edgecolor="black", lw=1.5, label=lab.replace("\n", " "), zorder=2)
        for bb, v in zip(bars, vals):
            b.text(bb.get_x() + bb.get_width() / 2, v + 0.012, f"{v:.2f}", ha="center", va="bottom", fontsize=12.5)
    b.set_xticks(x, [SHORT[n] for n in srcs], fontsize=12.5); b.tick_params(axis="x", length=0)
    b.set_ylim(0, 0.72); b.set_ylabel("Pairs won by\nthe face's emotion")
    b.set_title("(b) Conflicting voice and face", loc="left", pad=8)

    # (c) degraded face: share of face-only answers that are "Neutral"
    sub = sorted(set(pd.read_csv(DATA / "subset600.csv")["clip"]) - {"1064_IEO_DIS_MD"})
    actor = pd.read_csv(DATA / "human_votes.csv").drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    for name, files_, tag, ls, mk in [("Qwen2.5-Omni", ["qwen25omni_full_part1.csv", "qwen25omni_full_part2.csv"], "qwen25", "-", "o"),
                                      ("Baichuan-Omni-1.5", ["baichuan_crema_std.csv"], "baichuan", (0, (4, 2)), "s")]:
        pts = []
        runs = [(0, [RES / f for f in files_])] + [(s, [RES / "persp" / f"{tag}_blur{s}.csv"]) for s in [2, 4, 8]]
        for lv, paths in runs:
            V = model_probs(paths, list("ADFHNS")).xs("V", level="mode").reindex(sub).dropna()
            B = ai.Boot(actor.loc[V.index].to_numpy(), 1000)
            pts.append((lv, *B.ci_mean((V.to_numpy().argmax(1) == 4).astype(float))))
        pts = np.array(pts)
        c.fill_between(pts[:, 0], pts[:, 2], pts[:, 3], color=MODEL_FILL, alpha=0.35, lw=0, zorder=1)
        c.plot(pts[:, 0], pts[:, 1], color=MODEL, lw=2.5, ls=ls, marker=mk, ms=8, mfc="white", mew=2, zorder=3)
    c.legend(handles=[Line2D([], [], color=MODEL, lw=2.5, marker="o", ms=8, mfc="white", mew=2, label="Qwen2.5-Omni"),
                      Line2D([], [], color=MODEL, lw=2.5, ls=(0, (4, 2)), marker="s", ms=8, mfc="white", mew=2, label="Baichuan-Omni-1.5")],
             loc="lower right", fontsize=13, handlelength=2.4)
    c.set_xticks([0, 2, 4, 8], ["none", "2", "4", "8"]); c.set_xlim(-0.5, 8.5); c.set_ylim(0.45, 0.85)
    c.set_xlabel("Face blur ($\\sigma$, px)"); c.set_ylabel("Face-only answers\n\"Neutral\"")
    c.set_title("(c) Degraded face", loc="left", pad=8)
    fig.legend(handles=[Patch(fc=MODEL_FILL, ec="black", lw=1.5, label="Model"),
                        Patch(fc=RULE_FILL, ec="black", lw=1.5, label="Human rule on the model's cues"),
                        Patch(fc=PAL["blue_light"], ec="black", lw=1.5, label="Human rule on people's votes"),
                        Line2D([], [], color=PEOPLE, lw=2.5, ls=(0, (5, 3)), label="People")],
               loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=4, columnspacing=2.0, handlelength=1.6)
    save(fig, "fig3_tests")


# ---------------------------------------------------------------- figure 4: where the perception part lies
def fig4():
    from matplotlib.colors import LinearSegmentedColormap
    vf = pd.read_csv(RES / "analysis_extra_calibrated_voiceface.csv")
    em = pd.read_csv(RES / "analysis_extra_calibrated_emotion.csv")
    sets = ["CREMA-D", "RAVDESS", "EmotionTalk"]
    abbrev = {"Qwen2.5-Omni": "Qwen2.5", "MiniCPM-o 4.5": "MiniCPM 4.5", "MiniCPM-o 2.6": "MiniCPM 2.6",
              "Baichuan-Omni-1.5": "Baichuan"}
    fig = plt.figure(figsize=(14.5, 5.2))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 2.35], wspace=0.22)
    a = fig.add_subplot(gs[0])

    # (a) voice vs face: stacked horizontal bars, grouped by dataset
    ypos, labels, y = [], [], 0
    for ds in sets:
        for m in MODELS:
            r = vf[(vf["model"] == m) & (vf["dataset"] == ds)].iloc[0]
            a.barh(y, r["voice"], color=PAL["red_1"], edgecolor="black", lw=1.3, hatch="///", height=0.78, zorder=2)
            a.barh(y, r["face"], left=r["voice"], color=MODEL_FILL, edgecolor="black", lw=1.3, height=0.78, zorder=2)
            ypos.append(y); labels.append(abbrev[m]); y += 1
        y += 0.8
    a.set_yticks(ypos, labels, fontsize=14); a.set_ylim(ypos[-1] + 0.7, -1.4); a.tick_params(axis="y", length=0)
    for k, ds in enumerate(sets):
        a.text(0.03, ypos[4 * k] - 0.62, ds, ha="left", va="bottom", fontsize=15, weight="bold")
    a.set_xlim(0, 1.95); a.set_xticks([0, 0.5, 1.0, 1.5]); a.set_xlabel("Perception part (bits per vote)")
    a.set_title("(a) Voice or face?", loc="left", pad=8)
    a.legend(handles=[Patch(fc=PAL["red_1"], ec="black", hatch="///", label="from the voice"),
                      Patch(fc=MODEL_FILL, ec="black", label="from the face")],
             loc="lower right", fontsize=13, handlelength=1.3, borderaxespad=0.1, handletextpad=0.5)

    # (b) per emotion: heatmap of the perception part, one block of columns per dataset
    b = fig.add_subplot(gs[1])
    cols, col_ds = [], []
    for ds in sets:
        order = ["Anger", "Angry", "Disgust", "Disgusted", "Fear", "Fearful", "Happy", "Neutral", "Calm", "Sad", "Surprised"]
        for e in sorted(em[em["dataset"] == ds]["emotion"].drop_duplicates(), key=order.index):
            cols.append((ds, e)); col_ds.append(ds)
    gap = 0.6
    xs, x = [], 0.0
    for i, (ds, e) in enumerate(cols):
        if i and col_ds[i] != col_ds[i - 1]:
            x += gap
        xs.append(x); x += 1
    cmap = LinearSegmentedColormap.from_list("perc", ["#FFFFFF", PAL["red_1"], PAL["red_2"], MODEL])
    vmax = 3.4
    for j, m in enumerate(MODELS):
        for (ds, e), xx in zip(cols, xs):
            v = em[(em["model"] == m) & (em["dataset"] == ds) & (em["emotion"] == e)]["perception"].iloc[0]
            b.add_patch(plt.Rectangle((xx, j), 1, 1, fc=cmap(max(v, 0) / vmax), ec="white", lw=1.5))
            b.text(xx + 0.5, j + 0.5, f"{v:.1f}", ha="center", va="center", fontsize=11.5,
                   color="white" if v > 2.6 else PAL["ink"])
    short_e = {"Disgusted": "Disgust", "Fearful": "Fear", "Surprised": "Surpr.", "Angry": "Anger", "Neutral": "Neutral"}
    b.set_xlim(-0.1, x + 0.1); b.set_ylim(len(MODELS), -0.6)
    b.set_xticks([xx + 0.5 for xx in xs], [short_e.get(e, e) for _, e in cols], rotation=55, ha="right", fontsize=14)
    b.set_yticks([j + 0.5 for j in range(len(MODELS))], [abbrev[m] for m in MODELS], fontsize=14)
    b.tick_params(length=0)
    for s_ in b.spines.values():
        s_.set_visible(False)
    for ds in sets:
        idx = [i for i, d in enumerate(col_ds) if d == ds]
        b.text((xs[idx[0]] + xs[idx[-1]] + 1) / 2, -0.28, ds, ha="center", va="center", fontsize=15, weight="bold")
    b.set_title("(b) Perception part by emotion", loc="left", pad=8)
    save(fig, "fig4_where")


if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4()
    print("written:", sorted(p.name for p in HERE.glob("fig*.pdf")))
