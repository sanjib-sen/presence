"""Draws the figures of the paper from the numbers reported in the text.
Run: uv run --with matplotlib python make_figures.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse

plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42, "legend.frameon": False})
K, G1, G2, G3 = "#000000", "#555555", "#999999", "#cccccc"
OUT = "figures/"


def save(fig, name):
    fig.savefig(OUT + name, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def room():
    fig, ax = plt.subplots(figsize=(3.3, 2.5))
    ax.add_patch(Rectangle((0, 0), 6.6, 5.3, fill=False, lw=1))
    router = (2.6, 2.8)
    boards = {"Node 1": (5.8, 2.55), "Node 2": (0.75, 3.85), "Node 3": (5.5, 4.75),
              "Node 4\n(antenna broken)": (2.8, 4.25)}
    for name, (x, y) in boards.items():
        ax.plot([router[0], x], [router[1], y], ls="--", lw=0.7, color=G1, zorder=1)
        grey = "broken" in name
        w, h = (2.35, 0.7) if grey else (1.24, 0.54)
        ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=G3 if grey else "white", ec=K, lw=0.7, zorder=2))
        ax.text(x, y, name, ha="center", va="center", fontsize=6.5 if grey else 7, zorder=3, linespacing=1.0)
    ax.add_patch(Ellipse(router, 1.3, 0.56, fc="white", ec=K, lw=0.9, zorder=2))
    ax.text(*router, "Router", ha="center", va="center", fontsize=7, zorder=3)
    for name, (x, y, w) in {"Laptop table": (3.75, 1.3, 2.2), "Couch (person sits here)": (3.75, 0.5, 3.7),
                            "Seed": (1.0, 1.1, 1.0)}.items():
        ax.add_patch(Rectangle((x - w / 2, y - 0.25), w, 0.5, fc="white", ec=G1, lw=0.6))
        ax.text(x, y, name, ha="center", va="center", fontsize=7)
    ax.text(0.12, 5.05, "Living room", fontsize=7, style="italic", va="center")
    ax.set_xlim(-0.1, 6.7); ax.set_ylim(-0.1, 5.4); ax.set_aspect("equal"); ax.axis("off")
    save(fig, "room.pdf")


def hbar(name, labels, values, total, width=3.3, height=1.5):
    fig, ax = plt.subplots(figsize=(width, height))
    y = range(len(labels))[::-1]
    ax.barh(list(y), values, color=G1, height=0.6)
    for yi, v in zip(y, values):
        ax.text(v + total * 0.01, yi, f"{v} ({round(100 * v / total)}%)", va="center", fontsize=7)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels)
    ax.set_xlim(0, total); ax.set_xlabel(f"Cases with the right cause (of {total})")
    save(fig, name)


def fast():
    fig, ax = plt.subplots(figsize=(3.3, 1.7))
    nodes = ["Node 1", "Node 2", "Node 3", "Node 4\n(no antenna)"]
    normal, fastv = [45, 50, 51, 54], [79, 84, 79, 54]
    x = range(4); w = 0.36
    b1 = ax.bar([i - w / 2 for i in x], normal, w, color=G3, label="Normal sampling")
    b2 = ax.bar([i + w / 2 for i in x], fastv, w, color=G1, label="Fast sampling")
    for b in list(b1) + list(b2):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, int(b.get_height()), ha="center", fontsize=6.5)
    ax.set_xticks(list(x)); ax.set_xticklabels(nodes); ax.set_ylim(0, 100)
    ax.set_ylabel("Router frames per 2 s"); ax.legend(loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.18))
    save(fig, "fast_sampling.pdf")


def lines(name, series, ylabel="Score $p$"):
    fig, ax = plt.subplots(figsize=(3.3, 1.8))
    xs = ["$t{-}2$", "$t{-}1$", "$t_0$", "$t{+}1$", "$t{+}2$", "$t{+}3$"]
    styles = [(K, "-", "o", 1.6), (G1, "--", "s", 0.9), (G2, "-.", "^", 0.9), (G2, ":", "x", 0.9)]
    for (label, vals), (c, ls, m, lw) in zip(series.items(), styles):
        ax.plot(range(6), vals, color=c, ls=ls, marker=m, ms=3, lw=lw, label=label)
    ax.axhline(0.5, color=G3, lw=0.6); ax.axvline(2, color=G3, lw=0.6, ls=":")
    ax.set_xticks(range(6)); ax.set_xticklabels(xs); ax.set_ylim(0, 1.05); ax.set_ylabel(ylabel)
    ax.legend(fontsize=6.5, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.3))
    save(fig, name)


def by_cause():
    fig, ax = plt.subplots(figsize=(7.0, 1.9))
    cats = ["Real person\n(4)", "Not in view\n(15)", "Brief noise\n(18)", "Faulty: node 4,\nno antenna (14)",
            "Faulty: disturbed\nboards (12)"]
    n = [4, 15, 18, 14, 12]
    data = {"Fixed rule": [3, 15, 11, 14, 7], "LLM agent": [4, 14, 18, 14, 1], "Learned policy": [2, 12, 17, 5, 0]}
    w = 0.26
    for k, ((label, vals), c) in enumerate(zip(data.items(), [K, G2, G3])):
        xs = [i + (k - 1) * w for i in range(5)]
        ax.bar(xs, [100 * v / t for v, t in zip(vals, n)], w, color=c, label=label)
        for x, v, t in zip(xs, vals, n):
            ax.text(x, 100 * v / t + 2, str(v), ha="center", fontsize=6.5)
    ax.set_xticks(range(5)); ax.set_xticklabels(cats); ax.set_ylim(0, 115); ax.set_yticks([0, 50, 100])
    ax.set_ylabel("Right cause (%)"); ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.2))
    save(fig, "by_cause.pdf")


def efficiency():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 1.8), gridspec_kw={"width_ratios": [2.2, 1]})
    calls = {"Fixed rule": [18, 0, 0, 0, 45, 0], "LLM agent": [0, 3, 2, 10, 41, 7],
             "Learned policy": [0, 5, 43, 15, 0, 0]}
    w = 0.26
    for k, ((label, vals), c) in enumerate(zip(calls.items(), [K, G2, G3])):
        xs = [i + (k - 1) * w for i in range(6)]
        a.bar(xs, vals, w, color=c, label=label)
        for x, v in zip(xs, vals):
            if v:
                a.text(x, v + 0.8, str(v), ha="center", fontsize=6.5)
    a.set_xticks(range(6)); a.set_xticklabels([f"{i}" for i in range(1, 7)]); a.set_xlabel("Calls used in a case")
    a.set_ylabel("Cases (of 63)"); a.set_ylim(0, 52); a.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.22))
    names, secs = ["Fixed rule", "LLM agent", "Learned policy"], [4.3, 13.3, 3.7]
    b.bar(range(3), secs, 0.55, color=[K, G2, G3])
    for i, s in enumerate(secs):
        b.text(i, s + 0.3, f"{s}", ha="center", fontsize=7)
    b.set_xticks(range(3)); b.set_xticklabels(["Fixed\nrule", "LLM\nagent", "Learned\npolicy"])
    b.set_ylabel("Seconds, flag to answer"); b.set_ylim(0, 16)
    fig.subplots_adjust(wspace=0.25)
    save(fig, "efficiency.pdf")


room()
hbar("recorded.pdf", ["Fixed rule", "LLM agent with tools", "LLM given all numbers, no tools",
                      "Learned policy (unseen session)", "Majority vote"], [103, 97, 80, 78, 33], 146)
fast()
lines("case_noise.pdf", {"Node 2 (flagged)": [0.02, 0.01, 0.83, 0.69, 0.59, 0.09],
                         "Node 1": [0.02, 0.01, 0.02, 0.75, 0.04, 0.05],
                         "Node 3": [0.03, 0.04, 0.02, 0.53, 0.05, 0.03]})
lines("case_fault.pdf", {"Node 1 (flagged, disturbed)": [0.94, 0.94, 0.95, 0.98, 0.99, 0.97],
                         "Node 2": [0.61, 0.61, 0.28, 0.20, 0.27, 0.26],
                         "Node 3": [0.09, 0.55, 0.31, 0.38, 0.29, 0.37],
                         "Node 4 (no antenna)": [0.06, 0.09, 0.01, 0.03, 0.29, 0.05]})
by_cause()
efficiency()
print("figures written")
