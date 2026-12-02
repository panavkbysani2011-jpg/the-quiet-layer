#!/usr/bin/env python3
"""Charts for the class presentation, drawn from the live catalogue files.

Nothing here is typed by hand. Every number is read out of tactics.json at
render time, so a slide cannot disagree with the product it is describing.
Deliberately different from the figures in the written report: these are wide,
built for a projector, and show things the report does not.
"""

import json
import os
import datetime as dt

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "img")
os.makedirs(OUT, exist_ok=True)

PAPER = "#faf7f2"
INK = "#1a1815"
INK2 = "#4a453d"
INK3 = "#8a8175"
RULE = "#e2dbcf"
HOT = "#c2410c"
COOL = "#0d7a6f"
AMBER = "#a16207"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
    "savefig.facecolor": PAPER,
    "text.color": INK2,
    "axes.edgecolor": RULE,
    "axes.labelcolor": INK2,
    "xtick.color": INK3,
    "ytick.color": INK3,
})

with open(os.path.join(ROOT, "catalogue", "tactics.json"), encoding="utf-8") as f:
    T = json.load(f)["tactics"]


def strip():
    """How long a method runs before any rule names it. One dot per method."""
    lags = sorted(t["first_named"] - t["year"] for t in T
                  if t["first_named"] and t["first_named"] > t["year"])
    never = [t for t in T if t["first_named"] is None]
    med = lags[len(lags) // 2]

    fig, ax = plt.subplots(figsize=(14.4, 4.2))
    ax.scatter(lags, [0] * len(lags), s=200, facecolors="none",
               edgecolors=AMBER, linewidths=1.6, alpha=.9, zorder=3,
               clip_on=False)
    ax.plot([med, med], [-.34, .34], color=HOT, lw=2.6, zorder=4,
            solid_capstyle="butt")
    ax.annotate("median  %d years" % med, xy=(med, .40),
                xytext=(med, .62), color=HOT, fontsize=18, ha="center",
                fontweight="bold")
    ax.text(0, -.56, "same year", color=INK3, fontsize=11.5, ha="left")
    ax.text(max(lags), -.56, "%d years" % max(lags), color=INK3,
            fontsize=11.5, ha="right")

    ax.text(.0, -.17,
            "One ring per method.  %d of the %d in the catalogue were named by "
            "a rule only after they were already in use." % (len(lags), len(T)),
            transform=ax.transAxes, color=INK2, fontsize=13.5)
    ax.text(.0, -.31,
            "A further %d have never been named by any rule in India, the EU, "
            "the UK or the US." % len(never),
            transform=ax.transAxes, color=INK2, fontsize=13.5)

    ax.set_ylim(-.85, .95)
    ax.set_xlim(-1, max(lags) + 1)
    for sp in ("top", "right", "left", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.set_yticks([])
    ax.set_xticks([])
    fig.subplots_adjust(left=.035, right=.975, top=.92, bottom=.30)
    fig.savefig(os.path.join(OUT, "chart_lag.png"), dpi=170)
    plt.close(fig)
    print("chart_lag.png   n=%d median=%d max=%d never=%d"
          % (len(lags), med, max(lags), len(never)))


def layers():
    """Six layers, how full each is, and how much of each carries a rule."""
    order = [("structure", "Structure"), ("pricing", "Pricing"),
             ("language", "Language and framing"), ("brand", "Brand and identity"),
             ("interface", "Interface"), ("story", "Story and ritual")]

    def reg(t):
        return any(t["law"][j]["status"] in ("banned", "restricted")
                   for j in ("india", "eu", "uk", "us"))

    tot = [len([t for t in T if t["layer"] == k]) for k, _ in order]
    rg = [len([t for t in T if t["layer"] == k and reg(t)]) for k, _ in order]
    lab = [v for _, v in order]
    y = list(range(len(order)))[::-1]

    fig, ax = plt.subplots(figsize=(14.4, 5.9))
    ax.barh(y, tot, height=.56, color="#ece5d9", zorder=2)
    ax.barh(y, rg, height=.56, color=AMBER, zorder=3)
    for i, (a, b) in enumerate(zip(tot, rg)):
        ax.text(a + 1.1, y[i], "%d" % a, va="center", fontsize=16,
                color=INK, fontweight="bold")
        if b == 0:
            ax.text(0.9, y[i], "0", va="center", ha="left", fontsize=15,
                    color=HOT, fontweight="bold")
        else:
            ax.text(b - 1.1, y[i], "%d" % b, va="center", ha="right",
                    fontsize=13.5, color=PAPER, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(lab, fontsize=15, color=INK)
    ax.set_xticks([])
    ax.set_xlim(0, max(tot) + 7)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.text(0, -1.55, "Filled  carries a rule in at least one of India, the EU, "
            "the UK or the US.   Unfilled  carries none.", fontsize=12.5,
            color=INK3)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart_layers.png"), dpi=170)
    plt.close(fig)
    print("chart_layers.png  totals=%s regulated=%s" % (tot, rg))


def timeline():
    """The 25 days left, against the six success criteria."""
    start = dt.date(2026, 10, 6)
    end = dt.date(2026, 10, 31)
    span = (end - start).days

    rows = [
        ("Catalogue, final pass and bibliography", 6, 24, COOL,
         "SC1 to SC3"),
        ("Simulator, instrument check rerun", 6, 18, COOL, "SC4"),
        ("Criterion B written", 7, 17, HOT, ""),
        ("Criterion C written", 17, 27, HOT, ""),
        ("Participant sessions", 19, 27, AMBER, "SC5"),
        ("Outsider test, 10 people unaided", 26, 29, AMBER, "SC6"),
        ("Report assembled and checked", 28, 31, INK2, ""),
    ]

    fig, ax = plt.subplots(figsize=(15.2, 6.2))
    for i, (name, a, b, col, note) in enumerate(rows):
        y = len(rows) - i
        ax.barh(y, b - a, left=a - 6, height=.46, color=col, alpha=.93, zorder=3)
        ax.text(-1.1, y, name, ha="right", va="center", fontsize=14.5, color=INK)
        if note:
            ax.text(b - 6 + .6, y, note, va="center", fontsize=11.5, color=INK3)

    for d in (10, 17, 24):
        ax.axvline(d - 6, color=RULE, lw=1, zorder=1, ymin=.10, ymax=.93)
        ax.text(d - 6, .22, "%d Oct" % d, ha="center", fontsize=11.5, color=INK3)
    ax.plot([0, 0], [.55, len(rows) + .45], color=HOT, lw=2.4, zorder=5)
    ax.text(0, len(rows) + .78, "today, 6 Oct", ha="left", fontsize=13,
            color=HOT, fontweight="bold")
    ax.plot([span, span], [.55, len(rows) + .45], color=INK, lw=2.6, zorder=5)
    ax.text(span, len(rows) + .78, "31 Oct, deadline", ha="right", fontsize=13,
            color=INK, fontweight="bold")

    ax.set_xlim(-12.5, span + 3.5)
    ax.set_ylim(-.05, len(rows) + 1.35)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "chart_plan.png"), dpi=170)
    plt.close(fig)
    print("chart_plan.png  %d days" % span)


if __name__ == "__main__":
    strip()
    layers()
    timeline()
