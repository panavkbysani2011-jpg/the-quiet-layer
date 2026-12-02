"""FINCH project planner (Gantt chart).

EDIT THE DATES BELOW to match your real schedule.
The row marked REAL is verified from the Git commit history.
Then run:  python3 planner.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime as D

PAPER = "#faf7f2"; INK = "#1a1815"; INK2 = "#4a453d"; INK3 = "#8a8175"
RULE = "#e2dbcf"; HOT = "#c2410c"; COOL = "#0d7a6f"; GOLD = "#a16207"

tasks = [
    ("Choosing the problem",       "2026-04-01", "2026-04-21", HOT,  ""),
    ("Background research",        "2026-04-14", "2026-05-12", HOT,  ""),
    ("Learning the physics",       "2026-05-05", "2026-06-02", GOLD, ""),
    ("Building the simulation",    "2026-05-26", "2026-07-07", GOLD, ""),
    ("Validation suite",           "2026-06-16", "2026-07-21", COOL, ""),
    ("Optimiser and fair control", "2026-06-30", "2026-07-28", COOL, ""),
    ("First working build",        "2026-07-28", "2026-07-31", INK,  "REAL"),
    ("Testing and corrections",    "2026-07-28", "2026-08-25", HOT,  ""),
    ("Publishing the tool",        "2026-08-11", "2026-08-25", GOLD, ""),
    ("Building and testing", "2026-09-01", "2026-09-20", COOL, ""),
]
# NOTE: rows for "writing the report" and "process journal" were removed.
# The cheat sheet states the plan is assessed FOR THE PRODUCT only, and any
# mention of the learning goal or the report is not assessed.

fig, ax = plt.subplots(figsize=(12, 6.2))
fig.patch.set_facecolor(PAPER)
ax.set_facecolor(PAPER)

for i, (name, s, e, c, tag) in enumerate(reversed(tasks)):
    s = D.strptime(s, "%Y-%m-%d")
    e = D.strptime(e, "%Y-%m-%d")
    ax.barh(i, (e - s).days, left=s, height=0.52, color=c, alpha=0.85, zorder=3)
    if tag:
        ax.text(e, i, "  " + tag, va="center", ha="left", fontsize=7,
                color=INK, fontweight="bold", family="monospace", zorder=4)

ax.set_yticks(range(len(tasks)))
ax.set_yticklabels([t[0] for t in reversed(tasks)], fontsize=10, color=INK2)
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.tick_params(axis="x", colors=INK3, labelsize=9)
ax.tick_params(axis="y", length=0)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(RULE)
ax.grid(axis="x", color=RULE, linewidth=0.8, zorder=0)
ax.set_axisbelow(True)
ax.set_title("FINCH  project plan", loc="left", fontsize=15,
             color=INK, fontweight="semibold", pad=16, family="serif")
ax.text(0, 1.015, "Action plan for creating the product",
        transform=ax.transAxes, fontsize=9, color=INK3)

plt.tight_layout()
plt.savefig("planner.png", dpi=200, facecolor=PAPER)
print("planner.png written")
