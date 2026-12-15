"""Figures for the ICME draft, computed from the result files (re-run when new results arrive).

  fig1_concept.pdf     the question: where does the model-human gap arise (perception of each cue vs combination)?
  fig2_gap.pdf         (a) perception gap per model and cue, (b) combination excess given the model's own cues
  fig3_tests.pdf       (a) AV gain: people, model, human rule on the model's own cues; (b) conflicting cues;
                       (c) face blur: share of "Neutral" answers

Run:  python make_figures.py      (writes the PDFs next to this file)
"""

import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

HERE = Path(__file__).parent
ROOT = HERE.parents[2] / "pilots" / "d2-crema-d"
RES, DATA = ROOT / "results", ROOT / "data"
sys.path.insert(0, str(ROOT / "src"))
import analyze_integration as ai  # noqa: E402
from analyze_finetune import model_probs  # noqa: E402
from training_free import ll  # noqa: E402

# validated categorical palette (first three slots, light surface); text in text inks, never series colours
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "serif", "font.size": 7.5, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
                     "ytick.major.width": 0.6, "pdf.fonttype": 42})
CODES = list("ADFHNS")
MODELS = [  # name, CREMA-D run files, integration file
    ("Qwen2.5-Omni-7B", ["qwen25omni_full_part1.csv", "qwen25omni_full_part2.csv"], "integration_qwen_crema.md"),
    ("Qwen3-Omni", ["qwen3_crema_std.csv"], "integration_qwen3_crema.md"),
    ("MiniCPM-o 4.5", ["minicpmo45_crema_part1.csv", "minicpmo45_crema_part2.csv"], "integration_minicpm_crema.md"),
    ("MiniCPM-o 2.6", ["minicpm26_crema_std.csv"], "integration_minicpm26_crema.md"),
    ("Baichuan-Omni-1.5", ["baichuan_crema_std.csv"], "integration_baichuan_crema.md"),
]
DEGENERATE = {"MiniCPM-o 2.6"}  # answers collapse to "Neutral": combination measures not interpretable
CI = re.compile(r"(-?\d+\.\d+) \[(-?\d+\.\d+), (-?\d+\.\d+)\]")


def style(ax, grid_axis="x"):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.grid(axis=grid_axis, color=GRID, lw=0.6, zorder=0)
    ax.set_axisbelow(True)


def standard_section(path):
    t = Path(path).read_text()
    a = t.find("## Prompt: standard")
    b = t.find("## Prompt: cue", a)
    return t[a:b if b > 0 else None]


def row(text, label):
    for line in text.splitlines():
        if line.startswith(f"| {label}"):
            m = CI.search(line)
            return tuple(float(x) for x in m.groups())
    return None


def available():
    return [(n, f, i) for n, f, i in MODELS if all((RES / x).exists() for x in f)]


# ---------------------------------------------------------------- figure 1: concept
def fig1():
    fig, ax = plt.subplots(figsize=(3.4, 1.75))
    ax.set_xlim(0, 10.2); ax.set_ylim(-0.1, 4.9); ax.axis("off")

    def box(x, y, w, h, text, ec=INK2, fc="white", lw=0.8, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", ec=ec, fc=fc, lw=lw))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=INK, fontsize=6.4, weight="bold" if bold else "normal",
                linespacing=1.0)

    def arrow(x1, y1, x2, y2):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=7, lw=0.8, color=INK2))
    box(0.0, 2.95, 1.3, 0.9, "voice")
    box(0.0, 0.55, 1.3, 0.9, "face")
    box(2.0, 2.95, 2.4, 0.9, "voice-only\njudgement", ec=ORANGE, lw=1.6)
    box(2.0, 0.55, 2.4, 0.9, "face-only\njudgement", ec=ORANGE, lw=1.6)
    box(5.3, 1.75, 2.1, 0.9, "combination")
    box(8.0, 1.75, 2.2, 0.9, "voice+face\njudgement")
    arrow(1.3, 3.4, 2.0, 3.4); arrow(1.3, 1.0, 2.0, 1.0)
    arrow(4.4, 3.4, 5.6, 2.65); arrow(4.4, 1.0, 5.6, 1.75); arrow(7.4, 2.2, 8.0, 2.2)
    for x, w, yt in [(2.0, 2.4, 4.4), (8.0, 2.2, 3.2)]:
        ax.text(x + w / 2, yt, "people's votes\n(per condition)", ha="center", va="center", color=BLUE, fontsize=6.2, linespacing=1.0)
    ax.text(3.2, 0.0, "perception: where models diverge", ha="center", color=INK, fontsize=6.4, style="italic")
    ax.text(9.1, 1.6, "combination: near-human,\ngiven the model's own cues", ha="center", va="top", color=INK, fontsize=6.0,
            style="italic", linespacing=1.0)
    fig.savefig(HERE / "fig1_concept.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---------------------------------------------------------------- figure 2: perception gap vs combination excess
def fig2():
    votes = pd.read_csv(DATA / "human_votes.csv")
    votes = votes[votes["clip"] != "1064_IEO_DIS_MD"]
    hv = votes.set_index(["clip", "mode"])[CODES]
    actor = votes.drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    rows = []
    for name, files, integ in available():
        m = model_probs([RES / f for f in files], CODES)
        clips = sorted(set(m.index.get_level_values(0)) & set(actor.index))
        clips = [c for c in clips if all((c, md) in m.index for md in ["A", "V"])]
        B = ai.Boot(actor.loc[clips].to_numpy(), 1000)
        gaps = {}
        for md in ["A", "V"]:
            H = hv.xs(md, level="mode").loc[clips].to_numpy(float)
            n = H.sum(1)
            loo = (H * np.log2(np.maximum(H - 1 + 0.5, 1e-9) / (n[:, None] - 1 + 3))).sum(1) / n
            p = m.xs(md, level="mode").loc[clips].to_numpy(np.float64)
            gaps[md] = B.ci_mean(loo - ll(H, p / p.sum(1, keepdims=True)))
        exc = row(standard_section(RES / integ), "discrepancy − human reference") if (RES / integ).exists() else None
        rows.append((name, gaps, exc))
    floor = row(standard_section(RES / "integration_qwen_crema.md"), "human rule on humans")

    fig, (a, b) = plt.subplots(1, 2, figsize=(3.45, 1.9), gridspec_kw={"width_ratios": [1.25, 1], "wspace": 0.08})
    y = np.arange(len(rows))[::-1]
    for k, (md, col, off, lab) in enumerate([("A", ORANGE, 0.19, "voice-only"), ("V", BLUE, -0.19, "face-only")]):
        v = np.array([r[1][md] for r in rows])
        a.barh(y + off, v[:, 0], height=0.34, color=col, label=lab, zorder=2)
        a.errorbar(v[:, 0], y + off, xerr=[v[:, 0] - v[:, 1], v[:, 2] - v[:, 0]], fmt="none", ecolor=INK, lw=0.6, capsize=1.2, zorder=3)
    a.set_yticks(y, [r[0] for r in rows]); a.set_xlim(0, 5.2)
    a.set_xlabel("perception gap (bits/vote)\nhuman ceiling − model")
    a.set_title("(a) single cues", fontsize=7.5, color=INK, loc="left")
    a.legend(frameon=False, fontsize=6.3, loc="lower right", handlelength=1, borderaxespad=0.1)
    style(a)
    for yy, r in zip(y, rows):
        if r[2] is None or r[0] in DEGENERATE:
            b.text(0.002, yy, "collapsed to Neutral" if r[0] in DEGENERATE else "pending", va="center", fontsize=6.2, color=INK2, style="italic")
            continue
        e = r[2]
        b.barh(yy, e[0], height=0.42, color=AQUA, zorder=2)
        b.errorbar(e[0], yy, xerr=[[e[0] - e[1]], [e[2] - e[0]]], fmt="none", ecolor=INK, lw=0.6, capsize=1.2, zorder=3)
        b.text(e[2] + 0.004, yy, f"{e[0]:.3f}", va="center", fontsize=6.2, color=INK)
    b.axvline(floor[0], color=INK2, lw=0.8, ls=(0, (3, 2)))
    b.text(floor[0] - 0.003, y.max() + 0.45, "human floor", ha="right", va="center", fontsize=6.2, color=INK2)
    b.set_yticks(y, []); b.set_xlim(0, 0.14); b.set_ylim(a.get_ylim())
    b.set_xlabel("combination excess (bits)\ngiven own cues")
    b.set_title("(b) combination", fontsize=7.5, color=INK, loc="left")
    style(b)
    fig.savefig(HERE / "fig2_gap.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---------------------------------------------------------------- figure 3: gain, conflict, blur
def fig3():
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(7.1, 1.75), gridspec_kw={"width_ratios": [1.15, 1, 1], "wspace": 0.42})
    # (a) AV-gain share
    rows = []
    for name, _, integ in available():
        if name in DEGENERATE or not (RES / integ).exists():
            continue
        s = standard_section(RES / integ)
        rows.append((name, row(s, "model, actual"), row(s, "human rule applied to the model's A and V")))
    human = row(standard_section(RES / "integration_qwen_crema.md"), "humans, actual")
    y = np.arange(len(rows))[::-1]
    a.axvline(human[0], color=BLUE, lw=1.2)
    a.text(human[0] - 0.01, y.max() + 0.55, f"people {human[0]:.2f}", color=INK, fontsize=6.3, ha="right", va="center")
    for yy, (n, act, rule) in zip(y, rows):
        a.plot([rule[0], act[0]], [yy, yy], color=GRID, lw=2, zorder=1)
        a.scatter(rule[0], yy, s=22, color=AQUA, zorder=3, edgecolor="white", lw=0.8)
        a.scatter(act[0], yy, s=22, color=ORANGE, zorder=3, edgecolor="white", lw=0.8)
    a.scatter([], [], s=22, color=ORANGE, label="model, actual"); a.scatter([], [], s=22, color=AQUA, label="human rule on model's cues")
    a.set_yticks(y, [r[0] for r in rows]); a.set_xlim(0, 0.42); a.set_ylim(-1.6, y.max() + 0.9)
    a.set_xlabel("AV-gain share (clips more certain with both cues)")
    a.legend(frameon=False, fontsize=6, loc="lower right", handletextpad=0.2, borderaxespad=0.1)
    a.set_title("(a) audio-visual gain", fontsize=7.5, color=INK, loc="left"); style(a)

    # (b) conflicting cues, Qwen2.5-Omni
    t = (RES / "analysis_perspectives_qwen25.md").read_text()
    sec = t[t.find("### conflict"):t.find("### control")]
    def winners(label):
        for line in sec.splitlines():
            if line.startswith(f"| {label}"):
                return [float(m.group(1)) for m in CI.finditer(line)][:2]
    groups = [("model", winners("model")), ("rule on\nown cues", winners("human rule on the model's own")),
              ("rule on\npeople", winners("human rule on people's votes"))]
    x = np.arange(len(groups))
    for k, (col, lab, off) in enumerate([(BLUE, "face wins", -0.18), (ORANGE, "voice wins", 0.18)]):
        vals = [g[1][1 - k] for g in groups]  # columns: voice, face
        b.bar(x + off, vals, width=0.34, color=col, label=lab, zorder=2)
        for xx, v in zip(x + off, vals):
            b.text(xx, v + 0.015, f"{v:.2f}", ha="center", fontsize=6, color=INK)
    b.set_xticks(x, [g[0] for g in groups], fontsize=6.3); b.set_ylim(0, 0.75); b.set_ylabel("share of pairs")
    b.legend(frameon=False, fontsize=6, loc="upper left", handlelength=1, borderaxespad=0.1)
    b.set_title("(b) conflicting cues (Qwen2.5)", fontsize=7.5, color=INK, loc="left"); style(b, "y")

    # (c) face blur: share of Neutral as top face-only answer
    sub = sorted(set(pd.read_csv(DATA / "subset600.csv")["clip"]) - {"1064_IEO_DIS_MD"})
    actor = pd.read_csv(DATA / "human_votes.csv").drop_duplicates("clip").set_index("clip")["actor"].astype(str)
    for name, files, col, tag in [("Qwen2.5-Omni-7B", ["qwen25omni_full_part1.csv", "qwen25omni_full_part2.csv"], BLUE, "qwen25"),
                                  ("Baichuan-Omni-1.5", ["baichuan_crema_std.csv"], ORANGE, "baichuan"),
                                  ("Qwen3-Omni", ["qwen3_crema_std.csv"], AQUA, "qwen3")]:
        paths = [RES / f for f in files] + [RES / "persp" / f"{tag}_blur{s}.csv" for s in [2, 4, 8]]
        if not all(p.exists() for p in paths):
            continue
        pts = []
        for lv, m in [(0, model_probs(paths[:len(files)], CODES))] + [(s, model_probs([RES / "persp" / f"{tag}_blur{s}.csv"], CODES)) for s in [2, 4, 8]]:
            V = m.xs("V", level="mode").reindex(sub).dropna()
            B = ai.Boot(actor.loc[V.index].to_numpy(), 1000)
            pts.append((lv, *B.ci_mean((V.to_numpy().argmax(1) == 4).astype(float))))
        pts = np.array(pts)
        c.plot(pts[:, 0], pts[:, 1], color=col, lw=2, marker="o", ms=4, mec="white", mew=0.8, zorder=3)
        c.fill_between(pts[:, 0], pts[:, 2], pts[:, 3], color=col, alpha=0.12, lw=0, zorder=2)
        c.text(8.3, pts[-1, 1], name.replace("-Omni", "").replace("-7B", ""), va="center", fontsize=6.2, color=INK)
    c.set_xticks([0, 2, 4, 8], ["none", "2", "4", "8"]); c.set_xlim(-0.4, 11); c.set_ylim(0.4, 0.9)
    c.set_xlabel("face blur (Gaussian sigma, px)"); c.set_ylabel("face-only answer = Neutral")
    c.set_title("(c) degraded face read as calm", fontsize=7.5, color=INK, loc="left"); style(c, "y")
    fig.savefig(HERE / "fig3_tests.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


if __name__ == "__main__":
    fig1(); fig2(); fig3()
    print("written:", sorted(p.name for p in HERE.glob("fig*.pdf")))
