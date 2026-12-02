#!/usr/bin/env python3
"""Figures 2 and 4 for the write up. Run: python3 writeup/figures.py"""

import json
import os
import datetime as dt

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures")
os.makedirs(OUT, exist_ok=True)

PAPER = "#faf7f2"
INK = "#1a1815"
BODY = "#4a453d"
MUTED = "#8a8175"
RULE = "#e2dbcf"
HOT = "#c2410c"
COOL = "#0d7a6f"
AMBER = "#a16207"

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "savefig.facecolor": PAPER,
    "text.color": BODY,
    "axes.edgecolor": RULE,
    "axes.labelcolor": BODY,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
})


def load():
    p = os.path.join(os.path.dirname(HERE), "catalogue", "tactics.json")
    with open(p, encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------- figure 2, four regulators

REGULATORS = [
    (2023.92, "India", "CCPA dark pattern\nguidelines, 13 practices\nnamed, 30 Nov 2023"),
    (2024.13, "European Union", "Digital Services Act\nArticle 25 in force,\n17 Feb 2024"),
    (2025.27, "United Kingdom", "DMCC Act provisions\non drip pricing in force,\n6 Apr 2025"),
    (2026.80, "European Union", "Digital Fairness Act,\nproposal indicated\nfor Q4 2026"),
]


def fig_lag(data):
    """How long between a tactic entering use and a rule naming it."""
    ts = [t for t in data["tactics"] if t.get("law_family", "consumer") == "consumer"]
    named = sorted([(t["name"], t["first_named"] - t["year"]) for t in ts
                    if t["first_named"] and t["first_named"] > t["year"]],
                   key=lambda x: x[1])
    med = sorted(t["first_named"] - t["year"] for t in ts
                 if t["first_named"] and t["first_named"] > t["year"])
    med = med[len(med) // 2]
    never = sorted([(t["name"], 2026 - t["year"]) for t in ts
                    if not t["first_named"] and 2026 - t["year"] > med],
                   key=lambda x: x[1])
    top = max([v for _, v in named] + [v for _, v in never])

    fig, (a, b) = plt.subplots(1, 2, figsize=(13.2, 6.6),
                               gridspec_kw={"wspace": 0.60})

    for ax, rows, colour, title in (
            (a, named, COOL, "EVENTUALLY NAMED BY A RULE"),
            (b, never, HOT, "NEVER NAMED, IN ANY OF THE FOUR")):
        n = len(rows)
        for k, (nm, v) in enumerate(rows):
            y = n - k - 1
            ax.barh(y, v, height=0.62, color=colour, edgecolor="none", zorder=3)
            ax.text(-2, y, nm, ha="right", va="center", fontsize=8.1, color=INK)
            ax.text(v + 2, y, str(v), ha="left", va="center", fontsize=8.1,
                    color=colour, weight="bold")
        ax.set_xlim(0, top * 1.14)
        ax.set_ylim(-1.4, n - 0.3)
        ax.set_yticks([])
        ax.set_xticks([0, 25, 50, 75, 100, 125, 150])
        ax.tick_params(axis="x", labelsize=8.5, length=3)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.spines["bottom"].set_color(RULE)
        ax.set_title(title, fontsize=10, color=colour, weight="bold",
                     family="sans-serif", pad=12)
        ax.axvline(med, color=MUTED, lw=1.0, ls=(0, (3, 3)), zorder=1)
        if ax is a:
            ax.text(med + 2, -1.15, "median " + str(med) + " years",
                    fontsize=8, color=MUTED)
        ax.set_xlabel("years", fontsize=8.5, color=MUTED)

    fig.suptitle("When a tactic is named by a rule, it takes a median of "
                 + str(med) + " years.\nThe ones never named are a median of "
                 + str(sorted(v for _, v in never)[len(never) // 2])
                 + " years old and still waiting. Anything younger than the\n"
                 "median lag is excluded from the right, because it has not had time.",
                 fontsize=13, color=INK, y=0.995, linespacing=1.45)
    fig.tight_layout(rect=(0.015, 0, 1, 0.88))
    path = os.path.join(OUT, "fig2_lag.png")
    fig.savefig(path, dpi=220)
    plt.close(fig)
    return path


# ------------------------------------------------------------ figure 4, gantt

START = dt.date(2026, 10, 3)
END = dt.date(2026, 10, 31)

TASKS = [
    ("Build flight shop, five screens", 3, 9, "build"),
    ("Build click and timing recorder", 5, 11, "build"),
    ("Build handset shop, three screens", 10, 15, "build"),
    ("Build control version of each shop", 12, 16, "build"),
    ("Verify recorder, five scripted runs per shop", 16, 18, "check"),
    ("Company audits 1 to 10, methods to 30", 3, 12, "write"),
    ("Company audits 11 to 20, methods to 60", 13, 23, "write"),
    ("Legal standing, India, EU, UK, US", 15, 24, "write"),
    ("Pilot with five people, then fix", 18, 21, "check"),
    ("Collect data, twenty participants", 22, 27, "run"),
    ("Plot year invented against visibility", 27, 29, "run"),
    ("Scorecard tested by ten outsiders", 25, 29, "check"),
    ("Final assembly of the product", 29, 31, "build"),
]

MILESTONES = [
    (18, "18 Oct", "SC4  recorder verified, zero discrepancies"),
    (24, "24 Oct", "SC1 SC2 SC3  catalogue complete, sourced, four jurisdictions"),
    (27, "27 Oct", "SC5  twenty participants recorded"),
    (29, "29 Oct", "SC6  scorecard tested by ten outsiders"),
]

COLOURS = {"build": COOL, "write": AMBER, "check": INK, "run": HOT}
LABELS = {"build": "Building", "write": "Cataloguing",
          "check": "Verifying", "run": "Collecting"}


def fig_gantt():
    fig, ax = plt.subplots(figsize=(12.4, 6.2))
    n = len(TASKS)

    for i, (name, a, b, kind) in enumerate(TASKS):
        y = n - i - 1
        ax.barh(y, b - a, left=a, height=0.54, color=COLOURS[kind],
                edgecolor="none", zorder=3)
        ax.text(a - 0.4, y, name, ha="right", va="center", fontsize=9.6,
                color=INK)
        ax.text(b + 0.35, y, str(b - a) + "d", ha="left", va="center",
                fontsize=8.4, color=MUTED)

    for d in range(3, 32):
        ax.axvline(d, color=RULE, lw=0.5, zorder=0, ymin=0.21)
    for d in (10, 17, 24, 31):
        ax.axvline(d, color=MUTED, lw=0.9, zorder=1, ymin=0.21)

    ax.axhline(-0.95, color=RULE, lw=0.9, xmin=0.02, zorder=1)

    # Labels run leftwards into the empty space under the task names, so
    # nothing crosses a gridline or falls off the right hand edge.
    for (d, when, label), y in zip(MILESTONES, (-1.55, -2.10, -2.65, -3.20)):
        ax.plot([d, d], [y, -0.95], color=INK, lw=0.8, ls=(0, (2, 2)), zorder=2)
        ax.scatter([d], [y], marker="D", s=40, color=INK, zorder=4)
        ax.text(d - 0.6, y, label + "    " + when, ha="right", va="center",
                fontsize=9.2, color=BODY)

    ax.set_ylim(-3.7, n - 0.3)
    ax.set_xlim(-10.5, 34)
    ax.set_yticks([])
    ax.set_xticks([3, 10, 17, 24, 31])
    ax.set_xticklabels(["Sat 3 Oct", "Sat 10 Oct", "Sat 17 Oct",
                        "Sat 24 Oct", "Sat 31 Oct"], fontsize=10)
    for sp in ("top", "right", "left", "bottom"):
        ax.spines[sp].set_visible(False)

    handles = [Rectangle((0, 0), 1, 1, color=COLOURS[k]) for k in LABELS]
    ax.legend(handles, list(LABELS.values()), loc="upper left",
              bbox_to_anchor=(0.0, 1.07), ncol=4, frameon=False, fontsize=9.8,
              handlelength=1.1, handleheight=0.9, columnspacing=1.8)

    fig.tight_layout()
    path = os.path.join(OUT, "fig2_gantt.png")
    fig.savefig(path, dpi=220)
    plt.close(fig)
    return path


if __name__ == "__main__":
    d = load()
    for p in (fig_lag(d), fig_gantt()):
        print("wrote", p, os.path.getsize(p), "bytes")
