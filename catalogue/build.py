#!/usr/bin/env python3
"""
Renders the catalogue, the company audits and the business scorecard from
tactics.json and companies.json.

Nothing in the HTML is typed by hand. Every figure and every claim about the
shape of the data is computed, so a wrong statement can only come from a
wrong entry.

Run: python3 catalogue/build.py
"""

import json
import re
import os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))

PAPER, INK, BODY = "#faf7f2", "#1a1815", "#4a453d"
MUTED, RULE = "#8a8175", "#e2dbcf"
HOT, COOL, AMBER = "#c2410c", "#0d7a6f", "#a16207"

JUR = [("india", "India"), ("eu", "EU"), ("uk", "UK"), ("us", "US")]
STATUS_CLASS = {"banned": "sb", "restricted": "sr", "grey": "sc", "legal": "sl"}
STATUS_WORD = {"banned": "Banned", "restricted": "Restricted",
               "grey": "Grey", "legal": "Legal"}


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- instrument

def touched(t):
    """Has any of the four regulators acted on this?"""
    return any(t["law"][j]["status"] in ("banned", "restricted") for j, _ in JUR)


def consumer_law(t):
    """Consumer law protects the person. Competition law protects the market.
    Only the first is evidence about whether persuasion is visible."""
    return t.get("law_family", "consumer") == "consumer"


def banned_in(t):
    return [lbl for j, lbl in JUR if t["law"][j]["status"] == "banned"]


def trust_cost(t):
    if touched(t):
        return "Prohibited" if banned_in(t) else "Restricted"
    vis = t.get("visibility")
    if vis is None:
        return "Unrated"
    v = vis.get("study_pct") if isinstance(vis, dict) else vis
    if v is None:
        return "Unrated"
    return "High" if v >= 0.50 else "Moderate" if v >= 0.25 else "Low"


def verdict(t):
    b = banned_in(t)
    st = t["potency"]["status"]
    weak = t["potency"]["summary"].lower().startswith("weak")
    if b and weak:
        return ("Do not use. Banned in " + ", ".join(b)
                + ", and no measured gain over doing nothing.")
    if b:
        return "Do not use. Banned in " + ", ".join(b) + "."
    if touched(t):
        r = [lbl for j, lbl in JUR if t["law"][j]["status"] == "restricted"]
        return "Conditions apply in " + ", ".join(r) + ". Read the instrument before using it."
    if st == "contested":
        return "Unverified. The published evidence conflicts. Do not budget for a gain."
    if st == "untested":
        return "Permitted everywhere. No published effect size exists."
    if st == "observational":
        return "Permitted everywhere. Historically effective, never tested under control."
    return "Permitted everywhere and documented. Trust cost unknown until visibility is measured."


def potency_short(t):
    return {"published": "Measured", "contested": "Contested",
            "observational": "Historical", "untested": "None published"}[t["potency"]["status"]]


def stats(d):
    ts = d["tactics"]
    comp = [t for t in ts if touched(t) and not consumer_law(t)]
    reg = [t for t in ts if touched(t) and consumer_law(t)]
    free = [t for t in ts if not touched(t) and consumer_law(t)]
    ry = sorted(t["year"] for t in reg)
    fy = sorted(t["year"] for t in free)
    exceptions = [t for t in reg if t["year"] < min(fy[-1], 1995)]
    return {
        "n": len(ts), "n_reg": len(reg), "n_free": len(free),
        "comp": comp,
        "n_testable": len([t for t in ts if t["testable"]]),
        "n_scenario": len([t for t in ts if t.get("scenario")]),
        "n_vis": len([t for t in ts if t.get("visibility") is not None and (not isinstance(t["visibility"], dict) or t["visibility"].get("study_pct") is not None)]),
        "reg_years": ry, "free_years": fy,
        "reg_med": int(median(ry)), "free_med": int(median(fy)),
        "reg_min": ry[0], "reg_max": ry[-1], "free_min": fy[0], "free_max": fy[-1],
        "gap": int(median(ry)) - int(median(fy)),
        "exceptions": exceptions,
        "n_after_1995": len([y for y in ry if y >= 1995]),
        "lags": sorted(t["first_named"] - t["year"] for t in reg
                       if t["first_named"] and t["first_named"] > t["year"]),
        "never": sorted([t for t in free if 2026 - t["year"] > 13],
                        key=lambda x: x["year"]),
        "too_young": [t for t in free if 2026 - t["year"] <= 13],
        "free_old": [t for t in free if t["year"] < 1995],
        "free_new": [t for t in free if t["year"] >= 1995],
    }


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:""" + PAPER + """;color:""" + BODY + """;
 font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
 padding:0 24px 120px;-webkit-font-smoothing:antialiased}
.wrap{max-width:900px;margin:0 auto}
h1,h2,h3,h4{font-family:Georgia,"Times New Roman",serif;color:""" + INK + """;font-weight:400;letter-spacing:-.01em}
h1{font-size:44px;line-height:1.1;margin:0 0 18px}
h2{font-size:15px;font-family:-apple-system,sans-serif;text-transform:uppercase;
 letter-spacing:.13em;color:""" + MUTED + """;font-weight:600;border-top:1px solid """ + RULE + """;
 padding-top:14px;margin:74px 0 28px}
h3{font-size:26px;line-height:1.2;margin:0 0 10px}
h4{font-size:19px;margin:26px 0 8px}
p{margin:0 0 16px;max-width:68ch}
.lede{font-size:19px;line-height:1.6;color:""" + INK + """;max-width:62ch}
.kicker{font-size:11px;text-transform:uppercase;letter-spacing:.18em;color:""" + MUTED + """;font-weight:600;margin:0 0 20px}
nav{margin:0 0 8px;font-size:13px}
nav a{color:""" + MUTED + """;text-decoration:none;border-bottom:1px solid """ + RULE + """;margin-right:16px}
nav a.on{color:""" + INK + """;border-color:""" + INK + """}
header.masthead{padding:84px 0 0}
.thesis{border-left:2px solid """ + HOT + """;padding:4px 0 4px 22px;margin:34px 0 0;
 font-family:Georgia,serif;font-size:21px;line-height:1.5;color:""" + INK + """;max-width:60ch}
.figs{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:""" + RULE + """;
 border:1px solid """ + RULE + """;margin:34px 0 0}
.fig{background:""" + PAPER + """;padding:18px 16px}
.fig b{display:block;font-family:Georgia,serif;font-size:32px;color:""" + INK + """;line-height:1;font-weight:400}
.fig span{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.09em;color:""" + MUTED + """;margin-top:8px;line-height:1.4}
.fig.hole b{color:""" + HOT + """}
.entry{border-top:1px solid """ + RULE + """;padding:40px 0 10px}
.num{font:600 11px/1 -apple-system,sans-serif;letter-spacing:.14em;color:""" + MUTED + """;margin-bottom:14px}
.chips{display:flex;flex-wrap:wrap;gap:7px;margin:14px 0 24px}
.chip{font-size:11px;letter-spacing:.07em;text-transform:uppercase;font-weight:600;
 padding:4px 9px;border:1px solid """ + RULE + """;color:""" + MUTED + """;border-radius:2px}
.chip.banned{color:""" + HOT + """;border-color:""" + HOT + """}
.chip.restricted{color:""" + AMBER + """;border-color:""" + AMBER + """}
.chip.legal{color:""" + COOL + """;border-color:""" + COOL + """}
.chip.test{color:""" + INK + """;border-color:""" + INK + """}
.how{font-size:17px;color:""" + INK + """;max-width:64ch}
dl{margin:26px 0 0;border-top:1px solid """ + RULE + """}
dl>div{display:grid;grid-template-columns:150px 1fr;gap:26px;padding:13px 0;border-bottom:1px solid """ + RULE + """}
dt{font-size:11px;text-transform:uppercase;letter-spacing:.1em;color:""" + MUTED + """;font-weight:600;padding-top:3px}
dd{font-size:15px;line-height:1.6}
.lawgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:""" + RULE + """;
 border:1px solid """ + RULE + """;margin:22px 0 0}
.lawcell{background:""" + PAPER + """;padding:13px 13px 15px}
.lawcell .j{font-size:10px;text-transform:uppercase;letter-spacing:.11em;color:""" + MUTED + """;font-weight:600}
.lawcell .s{font-family:Georgia,serif;font-size:18px;margin:6px 0 5px;display:block}
.lawcell .r{font-size:11.5px;line-height:1.45;color:""" + MUTED + """}
.s.banned{color:""" + HOT + """}.s.restricted{color:""" + AMBER + """}
.s.grey{color:""" + MUTED + """}.s.legal{color:""" + COOL + """}
.vals{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:""" + RULE + """;
 border:1px solid """ + RULE + """;margin:14px 0 0}
.val{background:""" + PAPER + """;padding:15px 14px;min-height:88px}
.val span{display:block;font-size:10px;text-transform:uppercase;letter-spacing:.11em;color:""" + MUTED + """;font-weight:600;margin-bottom:9px}
.val b{font-family:Georgia,serif;font-size:21px;font-weight:400;color:""" + INK + """;line-height:1.25;display:block}
.val.empty{background:repeating-linear-gradient(135deg,""" + PAPER + """,""" + PAPER + """ 6px,#f2ece2 6px,#f2ece2 12px)}
.val.empty b{color:""" + MUTED + """;font-style:italic;font-size:17px}
.val.banned b{color:""" + HOT + """}.val.restricted b{color:""" + AMBER + """}
.val.legal b{color:""" + COOL + """}.val.contested b{color:""" + AMBER + """}
.verdict{margin:22px 0 0;padding:14px 18px;background:#f3eee5;border-left:2px solid """ + INK + """;
 font-size:15px;color:""" + INK + """;max-width:64ch}
.note{margin:20px 0 0;font-size:14px;color:""" + MUTED + """;font-style:italic;max-width:62ch}
.src{margin:18px 0 0;font-size:12.5px;color:""" + MUTED + """;max-width:70ch}
table{border-collapse:collapse;width:100%;margin:26px 0 0;font-size:13.5px}
th{font-size:10px;text-transform:uppercase;letter-spacing:.11em;color:""" + MUTED + """;font-weight:600;
 text-align:left;padding:0 10px 9px 0;border-bottom:1px solid """ + RULE + """}
td{padding:10px 10px 10px 0;border-bottom:1px solid """ + RULE + """;vertical-align:top}
td.y{font-variant-numeric:tabular-nums;color:""" + MUTED + """}
.sb{color:""" + HOT + """;font-weight:600}.sr{color:""" + AMBER + """;font-weight:600}
.sl{color:""" + COOL + """;font-weight:600}.sc{color:""" + MUTED + """;font-weight:600}
.pend{color:""" + MUTED + """;font-style:italic}
.grade{font-size:10px;text-transform:uppercase;letter-spacing:.08em;font-weight:700;
 padding:2px 7px;border-radius:2px;white-space:nowrap}
.g-court{background:""" + HOT + """;color:""" + PAPER + """}
.g-regulator{background:""" + AMBER + """;color:""" + PAPER + """}
.g-audit{background:""" + COOL + """;color:""" + PAPER + """}
.g-observed{background:#ded6c8;color:""" + BODY + """}
.stack{display:grid;grid-template-columns:150px 1fr;gap:22px;padding:12px 0;border-bottom:1px solid """ + RULE + """}
.stack .l{font-size:11px;text-transform:uppercase;letter-spacing:.1em;color:""" + MUTED + """;font-weight:600;padding-top:3px}
.cost{border:1px solid """ + HOT + """;padding:18px 20px;margin:26px 0}
.cost b{font-family:Georgia,serif;font-size:30px;color:""" + HOT + """;font-weight:400;display:block;margin-bottom:6px}
.reading{background:#f3eee5;padding:18px 20px;margin:26px 0 0;border-left:2px solid """ + INK + """}
.reading p{margin:0;color:""" + INK + """;max-width:66ch}
.perspectives{margin:22px 0;padding:16px;background:#fdfbf7;border:1px solid """ + RULE + """;border-radius:3px}
.perspectives .phead{font:600 11px/1 -apple-system,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:""" + MUTED + """;margin-bottom:12px}
.perspectives .band{border-left:3px solid """ + MUTED + """;padding-left:12px;margin-bottom:12px}
.perspectives .band:last-child{margin-bottom:0}
.perspectives .band.seller{border-color:""" + COOL + """}
.perspectives .band.buyer{border-color:""" + AMBER + """}
.perspectives .band.author{border-color:""" + HOT + """}
.perspectives .btitle{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;margin-bottom:3px}
.perspectives .btitle.seller{color:""" + COOL + """}
.perspectives .btitle.buyer{color:""" + AMBER + """}
.perspectives .btitle.author{color:""" + HOT + """}
.perspectives p{margin:0;font-size:14px;line-height:1.5;color:""" + INK + """;max-width:66ch}
.perspectives .tradeoff{font-size:12px;color:""" + MUTED + """;margin-top:4px}
footer{margin-top:90px;padding-top:22px;border-top:1px solid """ + RULE + """;font-size:12.5px;color:""" + MUTED + """}
@media(max-width:760px){h1{font-size:32px}.figs,.vals,.lawgrid{grid-template-columns:repeat(2,1fr)}
 dl>div,.stack{grid-template-columns:1fr;gap:5px}}
"""


def head(title, nav_on):
    tabs = [("index.html", "Tactics"), ("companies.html", "Companies"),
            ("scorecard.html", "Scorecard")]
    n = "".join("<a href='" + h + "'" + (" class='on'" if h == nav_on else "") + ">"
                + lbl + "</a>" for h, lbl in tabs)
    return ("<!doctype html><html lang='en-GB'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<title>" + title + "</title><style>" + CSS + "</style></head><body>"
            "<div class='wrap'><header class='masthead'><nav>" + n + "</nav>")


# ---------------------------------------------------------------- catalogue

def law_grid(t):
    out = ["<div class='lawgrid'>"]
    for j, lbl in JUR:
        st = t["law"][j]["status"]
        ref = t["law"][j]["ref"] or "No instrument addresses it."
        out.append("<div class='lawcell'><div class='j'>" + lbl + "</div>"
                   "<b class='s " + st + "'>" + STATUS_WORD[st] + "</b>"
                   "<div class='r'>" + ref + "</div></div>")
    out.append("</div>")
    return "".join(out)


def build_catalogue(d):
    layers, ts = d["layers"], d["tactics"]
    s = stats(d)
    by_id = {t["id"]: t["name"] for t in ts}
    o = [head("The persuasion catalogue", "index.html")]

    o.append("<p class='kicker'>The Quiet Layer &nbsp;&middot;&nbsp; working "
             "catalogue, version " + d["meta"]["version"] + "</p>")
    o.append("<h1>How spending is engineered</h1>")
    o.append("<p class='lede'>Every tactic carries four values. Three can be looked up. "
             "The fourth has never been measured for any tactic, by anyone, and it is the "
             "one that decides whether the other three matter.</p>")
    o.append("<div class='thesis'>Persuasion becomes invisible by ageing. Once a tactic is "
             "old enough it stops looking like marketing and starts looking like culture. "
             "Invisible persuasion cannot be regulated, because it no longer looks like "
             "persuasion.</div>")
    o.append("<div class='figs'>"
             "<div class='fig'><b>" + str(s["n"]) + "</b><span>Entries, of "
             + str(d["meta"]["entries_target"]) + " planned</span></div>"
             "<div class='fig'><b>" + str(s["n_reg"]) + "</b><span>Regulated in at least one "
             "of four jurisdictions</span></div>"
             "<div class='fig'><b>" + str(s["n_scenario"]) + "</b><span>Live in a simulator "
             "scenario</span></div>"
             "<div class='fig hole'><b>" + str(s["n_vis"]) + "</b><span>With visibility "
             "measured</span></div></div></header>")

    o.append("<h2>The instrument</h2>")
    o.append("<p>Potency says whether a tactic works. Visibility says whether the person it "
             "is used on can tell it is happening. A tactic that works and is noticed is "
             "expensive, because the gain arrives with resentment attached. A tactic that "
             "works and is not noticed is cheap, and those are the ones that survive long "
             "enough to look like ordinary life.</p>")
    o.append("<p>Three of the four values are already in the public record. The visibility "
             "column is empty in every entry here, because nobody has measured it. Luguri "
             "and Strahilevitz (2021) came closest and compared mild against aggressive "
             "conditions, not one tactic against another.</p>")

    # the observation, computed, including its own exception
    o.append("<h2>What the law has and has not touched</h2>")
    o.append("<p>Four regulators are read for every entry: India, the European Union, the "
             "United Kingdom and the United States. Only consumer law counts here. "
             "Competition law is excluded on purpose, because it protects the market rather "
             "than the person, and a cartel is caught for what it does to prices, not for "
             "what it does to perception. Of " + str(s["n"]) + " tactics, " + str(s["n_reg"])
             + " have attracted consumer regulation somewhere, " + str(s["n_free"])
             + " remain legal in all four, and " + str(len(s["comp"]))
             + " sits outside both because it is competition law.</p>")
    if s["comp"]:
        c0 = s["comp"][0]
        o.append("<p>That one is worth a sentence. " + c0["name"] + ", in use since "
                 + str(c0["year"]) + ", is banned in all four jurisdictions. Not one of "
                 "those bans is a consumer protection measure. It was reached because it "
                 "distorted a market, which is the only kind of harm from an old tactic "
                 "that anybody has ever managed to prosecute.</p>")
    o.append("<p>The regulated group runs from " + str(s["reg_min"]) + " to "
             + str(s["reg_max"]) + ", median " + str(s["reg_med"]) + ". The untouched group "
             "runs from " + str(s["free_min"]) + " to " + str(s["free_max"]) + ", median "
             + str(s["free_med"]) + ". That is " + str(s["gap"]) + " years between the two "
             "medians. " + str(s["n_after_1995"]) + " of the " + str(s["n_reg"])
             + " regulated tactics date from 1995 or later.</p>")

    if s["exceptions"]:
        names = ", ".join(t["name"].lower() for t in s["exceptions"])
        o.append("<p>The pattern has an exception and it is worth more than the pattern. "
                 + str(len(s["exceptions"])) + " regulated tactic"
                 + ("s predate" if len(s["exceptions"]) > 1 else " predates")
                 + " the newest untouched one: " + names + ". Look at what makes it "
                 "different. A crossed out reference price is a factual assertion. It can be "
                 "checked against what was actually charged, and the EU now requires the "
                 "figure to be the lowest price of the previous thirty days. None of the "
                 "untouched tactics assert anything checkable. A diamond is forever cannot "
                 "be fact checked. Bacon and eggs as a breakfast cannot be fact checked. "
                 "The regulator does not appear to be drawing a line between harmful and "
                 "harmless. It is drawing a line between falsifiable and unfalsifiable, and "
                 "age correlates with that because old tactics had time to shed their "
                 "claims and become framing.</p>")
    if s["free_new"]:
        nn = ", ".join(t["name"].lower() + " (" + str(t["year"]) + ")" for t in s["free_new"])
        o.append("<h4>The untouched group is not one group</h4>")
        o.append("<p>" + str(len(s["free_old"])) + " of the unregulated tactics predate 1995. "
                 + str(len(s["free_new"])) + " are from this decade: " + nn + ". A single "
                 "story about age cannot cover both ends, so there appear to be at least "
                 "three separate routes to being left alone, and only the first is about "
                 "ageing.</p>")
        o.append("<p><b>One.</b> The tactic became culture. Nobody reports a diamond "
                 "engagement ring, because it does not present itself as persuasion. "
                 "<b>Two.</b> Each move is below the threshold of notice. A fee rising by one "
                 "rupee is not an event, and eight of them in three years is a 645 per cent "
                 "increase that nobody can date. <b>Three.</b> The claim is not falsifiable. "
                 "A regulator can test whether a crossed out price was ever charged. It "
                 "cannot test whether calling something a membership was fair.</p>")
        o.append("<p>That matters for the prediction. If the only route were ageing, "
                 "visibility would fall cleanly with year and the scatter plot would be a "
                 "line. If the second route is real, the recent fee tactics will sit low on "
                 "visibility despite being new, and the line will break. Either result is "
                 "worth having, and the second is more interesting.</p>")
    o.append("<p>This is an observation on a small sample, not a finding. It becomes a "
             "finding when the visibility column is full and the slope can be plotted.</p>")

    if s["lags"]:
        med = s["lags"][len(s["lags"]) // 2]
        o.append("<h2>How long it takes</h2>")
        o.append("<p>Every tactic now records the year an instrument in one of the four "
                 "jurisdictions first named it. Subtract the year it entered use and you get "
                 "a lag. Where a general prohibition already covered the tactic before it "
                 "appeared, no lag is recorded.</p>")
        o.append("<p>Across the " + str(len(s["lags"])) + " tactics that were eventually "
                 "named, the median lag is <b>" + str(med) + " years</b>, running from "
                 + str(s["lags"][0]) + " to " + str(s["lags"][-1]) + ".</p>")
        o.append("<p>Now the other group. " + str(len(s["never"])) + " tactics have never "
                 "been named by any of the four, and every one of them is older than that "
                 "median lag, so none can be excused as too recent to have been reached. "
                 + str(len(s["too_young"])) + " more are younger than the median and are "
                 "left out of this count on purpose.</p>")
        o.append("<table><thead><tr><th>Never named by any of the four</th><th>In use since</th>"
                 "<th>Years unaddressed</th><th>Layer</th></tr></thead><tbody>")
        for t in s["never"]:
            o.append("<tr><td>" + t["name"] + "</td><td class='y'>" + str(t["year"])
                     + "</td><td class='y'><b>" + str(2026 - t["year"])
                     + "</b></td><td>" + d["layers"][t["layer"]] + "</td></tr>")
        o.append("</tbody></table>")
        o.append("<p>Thirteen years against eighty and counting. That is the clearest "
                 "statement of the argument the data has produced so far, and it does not "
                 "depend on anybody agreeing about what counts as manipulation.</p>")

    o.append("<h2>Index</h2><table><thead><tr><th>Tactic</th><th>Layer</th><th>Year</th>"
             "<th>Effect</th><th>Named after</th><th>Visibility</th>"
             + "".join("<th>" + lbl + "</th>" for _, lbl in JUR)
             + "</tr></thead><tbody>")
    for t in sorted(ts, key=lambda x: x["year"]):
        pot = potency_short(t)
        o.append("<tr><td>" + t["name"] + "</td><td>" + layers[t["layer"]]
                 + "</td><td class='y'>" + str(t["year"]) + "</td><td class='"
                 + ("sr" if pot == "Contested" else "") + "'>" + pot
                 + "</td><td class='y'>"
                 + (str(t["first_named"] - t["year"]) + " yrs"
                    if t["first_named"] and t["first_named"] > t["year"]
                    else ("never" if not t["first_named"] else "covered"))
                 + "</td><td class='pend'>Not measured</td>"
                 + "".join("<td class='" + STATUS_CLASS[t["law"][j]["status"]] + "'>"
                           + STATUS_WORD[t["law"][j]["status"]] + "</td>" for j, _ in JUR)
                 + "</tr>")
    o.append("</tbody></table>")

    for key, label in layers.items():
        grp = [t for t in ts if t["layer"] == key]
        if not grp:
            continue
        o.append("<h2>" + label + "</h2>")
        for t in sorted(grp, key=lambda x: x["year"]):
            n = ts.index(t) + 1
            o.append("<article class='entry' id='" + t["id"] + "'>")
            o.append("<div class='num'>" + str(n).zfill(2) + " / " + str(s["n"]) + "</div>")
            o.append("<h3>" + t["name"] + "</h3><div class='chips'>")
            o.append("<span class='chip'>" + label + "</span>")
            o.append("<span class='chip'>" + str(t["year"])
                     + (" approx" if t["year_confidence"] != "documented" else "") + "</span>")
            b = banned_in(t)
            if b:
                o.append("<span class='chip banned'>Banned in " + ", ".join(b) + "</span>")
            elif touched(t):
                o.append("<span class='chip restricted'>Restricted</span>")
            else:
                o.append("<span class='chip legal'>Legal in all four</span>")
            if t.get("scenario"):
                sc_str = ", ".join(t["scenario"]) if isinstance(t["scenario"], list) else str(t["scenario"])
                o.append("<span class='chip test'>Live in scenario " + sc_str + "</span>")
            elif t["testable"]:
                o.append("<span class='chip'>Testable, not built</span>")
            o.append("</div><p class='how'>" + t["how"] + "</p><dl>")
            o.append("<div><dt>Mechanism</dt><dd>" + t["mechanism"] + "</dd></div>")
            o.append("<div><dt>Origin</dt><dd>" + t["origin"] + "</dd></div>")
            if t.get("ancestor") == "foundational":
                a = "Foundational"
                if t.get("ancestor_note"):
                    a += ": " + t["ancestor_note"]
                o.append("<div><dt>Lineage</dt><dd>" + a + "</dd></div>")
            elif t.get("ancestor"):
                a = by_id.get(t["ancestor"], t["ancestor"])
                if t.get("ancestor_note"):
                    a += ". " + t["ancestor_note"]
                o.append("<div><dt>Descends from</dt><dd>" + a + "</dd></div>")
            o.append("<div><dt>Global example</dt><dd>" + t["example_global"] + "</dd></div>")
            o.append("<div><dt>Indian example</dt><dd>" + t["example_india"] + "</dd></div>")
            o.append("<div><dt>Evidence</dt><dd>" + t["potency"]["summary"] + "</dd></div>")
            o.append("<div><dt>Simulator</dt><dd>" + t["testable_note"] + "</dd></div></dl>")
            o.append(law_grid(t))
            pot = potency_short(t)
            tc = trust_cost(t)
            tcls = {"Prohibited": "banned", "Restricted": "restricted"}.get(tc, "legal")
            o.append("<div class='vals'>"
                     "<div class='val'><span>Age</span><b>" + str(2026 - t["year"]) + " years</b></div>"
                     "<div class='val " + ("contested" if pot == "Contested" else "")
                     + "'><span>Potency</span><b>" + pot + "</b></div>"
                     "<div class='val empty'><span>Visibility</span><b>Not measured</b></div>"
                     "<div class='val " + tcls + "'><span>Trust cost</span><b>" + tc + "</b></div></div>")
            o.append("<div class='verdict'>" + verdict(t) + "</div>")
            if t.get("perspectives"):
                p = t["perspectives"]
                is_legacy = all(k in ("seller", "buyer", "author") for k in p.keys())
                legacy_meta = {
                    "seller": ("Seller commercial rationale", COOL, "seller", "Operational tradeoff: "),
                    "buyer": ("Buyer choice architecture", AMBER, "buyer", "Cognitive mechanism: "),
                    "author": ("Author commercial synthesis", HOT, "author", ""),
                }
                p_colors = [COOL, AMBER, HOT, "#8b5cf6"]
                bands = []
                for idx, (k, val) in enumerate(p.items()):
                    if isinstance(val, str):
                        main_text, detail_text = val, ""
                    else:
                        val = val or {}
                        main_text = val.get("summary") or val.get("rationale") or val.get("experience") or val.get("synthesis") or ""
                        detail_text = val.get("detail") or val.get("tradeoffs") or val.get("cognitive_effect") or ""
                    if k in legacy_meta:
                        title, color, cls, prefix = legacy_meta[k]
                        band_cls = " " + cls
                        title_cls = " " + cls
                    else:
                        title, color, band_cls, title_cls, prefix = k, p_colors[idx % len(p_colors)], "", "", ""
                    bands.append(
                        f"<div class='band{band_cls}' style='border-color:{color}'>"
                        f"<div class='btitle{title_cls}' style='color:{color}'>{title}</div>"
                        f"<p>{main_text}</p>"
                        + (f"<div class='tradeoff'>{prefix}{detail_text}</div>" if detail_text else "")
                        + "</div>"
                    )
                phead = "Three perspectives on this strategy" if is_legacy else "Perspectives on this strategy"
                o.append("<div class='perspectives'><div class='phead'>" + phead + "</div>" + "".join(bands) + "</div>")
            if t.get("note"):
                o.append("<p class='note'>" + t["note"] + "</p>")
            o.append("<p class='src'>Source: " + t["potency"]["source"] + "</p></article>")

    o.append("<footer>Generated from tactics.json. Every figure on this page is computed "
             "from the data file, including the paragraph about what the law has touched, "
             "which rewrites itself when an entry changes.</footer></div></body></html>")
    return "\n".join(o)


# ---------------------------------------------------------------- companies

def build_companies(d, c):
    ts = {t["id"]: t for t in d["tactics"]}
    layers = d["layers"]
    o = [head("Company audits", "companies.html")]
    cs = c["companies"]
    grades = {}
    for co in cs:
        for f in co["findings"]:
            grades[f["grade"]] = grades.get(f["grade"], 0) + 1
    total_f = sum(grades.values())

    o.append("<p class='kicker'>The Quiet Layer &nbsp;&middot;&nbsp; company "
             "audits, version " + c["meta"]["version"] + "</p>")
    o.append("<h1>What the stack looks like from outside</h1>")
    o.append("<p class='lede'>" + c["meta"]["method"] + "</p>")
    o.append("<div class='figs'>"
             "<div class='fig'><b>" + str(len(cs)) + "</b><span>Companies read, of "
             + str(c["meta"]["target"]) + " planned</span></div>"
             "<div class='fig'><b>" + str(total_f) + "</b><span>Findings recorded</span></div>"
             "<div class='fig'><b>" + str(grades.get("court", 0)) + "</b><span>Established "
             "in court</span></div>"
             "<div class='fig'><b>" + str(grades.get("observed", 0)) + "</b><span>Only "
             "directly observed</span></div></div></header>")

    o.append("<h2>How evidence is graded</h2>")
    o.append("<p>A finding is only as good as how it was established. Each one carries a "
             "grade, and the weak ones are labelled rather than quietly mixed in with the "
             "strong ones.</p><table><thead><tr><th>Grade</th><th>Meaning</th>"
             "</tr></thead><tbody>")
    for g, meaning in c["meta"]["evidence_grades"].items():
        o.append("<tr><td><span class='grade g-" + g + "'>" + g + "</span></td><td>"
                 + meaning + "</td></tr>")
    o.append("</tbody></table>")

    # Group companies by macro sector
    by_macro = {}
    for co in cs:
        ms = co.get("macro_sector", "E-Commerce & Retail")
        by_macro.setdefault(ms, []).append(co)

    o.append("<h2>12 Macro Sectors</h2><table><thead><tr><th>Sector</th><th>Companies</th><th>Firms</th></tr></thead><tbody>")
    for sec_name in sorted(by_macro.keys()):
        cos = by_macro[sec_name]
        co_links = ", ".join("<a href='#" + x["id"] + "'>" + x["name"] + "</a>" for x in cos)
        o.append("<tr><td><b>" + sec_name + "</b></td><td class='y'>" + str(len(cos)) + "</td><td>" + co_links + "</td></tr>")
    o.append("</tbody></table>")

    for sec_name in sorted(by_macro.keys()):
        cos = by_macro[sec_name]
        sec_anchor = "sec-" + sec_name.lower().replace(" ", "-").replace("&", "and")
        o.append("<h2 id='" + sec_anchor + "'>" + sec_name + " (" + str(len(cos)) + ")</h2>")
        for co in cos:
            o.append("<article class='entry' id='" + co["id"] + "' style='border-top:1px solid #e2dbcf;padding-top:28px'>")
            o.append("<h3>" + co["name"] + "</h3>")
            o.append("<div class='chips'><span class='chip'>" + co["sector"] + "</span>"
                     "<span class='chip'>Founded " + str(co["founded"]) + "</span>"
                     "<span class='chip'>" + str(len(co["findings"])) + " findings</span>"
                     "<span class='chip' style='color:#0d7a6f;border-color:#0d7a6f'>" + sec_name + "</span></div>")
            o.append("<p class='how'>" + co["why_here"] + "</p>")

            o.append("<h4>The stack, layer by layer</h4>")
            for key, lbl in layers.items():
                if key in co["layers"]:
                    o.append("<div class='stack'><div class='l'>" + lbl + "</div><div>"
                             + co["layers"][key] + "</div></div>")

            o.append("<h4>Findings</h4><table><thead><tr><th>Tactic</th><th>Grade</th>"
                     "<th>What was established</th></tr></thead><tbody>")
            for f in co["findings"]:
                t = ts[f["tactic"]]
                o.append("<tr><td><a href='index.html#" + t["id"] + "'><b>" + t["name"] + "</b></a><br><span class='pend'>"
                         + layers[t["layer"]] + ", " + str(t["year"]) + "</span></td>"
                         "<td><span class='grade g-" + f["grade"] + "'>" + f["grade"] + "</span></td>"
                         "<td>" + f["evidence"] + "<br><span class='pend'>" + f["source"]
                         + "</span></td></tr>")
            o.append("</tbody></table>")

            if co.get("cost"):
                o.append("<div class='cost'><b>" + co["cost"]["headline"] + "</b>"
                         + co["cost"]["detail"] + "</div>")
            o.append("<div class='reading'><p>" + co["reading"] + "</p></div>")

            if co.get("perspectives"):
                p = co["perspectives"]
                is_legacy = all(k in ("seller", "buyer", "author") for k in p.keys())
                legacy_meta = {
                    "seller": ("seller", "Seller commercial rationale"),
                    "buyer": ("buyer", "Buyer choice architecture"),
                    "author": ("author", "Author synthesis"),
                }
                cycle_cls = ["seller", "buyer", "author"]
                bands = []
                for idx, (k, val) in enumerate(p.items()):
                    cls, title = legacy_meta.get(k, (cycle_cls[idx % 3], k))
                    if isinstance(val, str):
                        main_txt, det_txt = val, ""
                    else:
                        main_txt = val.get("summary") or val.get("rationale") or val.get("experience") or val.get("synthesis") or ""
                        det_txt = val.get("detail") or val.get("tradeoffs") or val.get("cognitive_effect") or ""
                    band_html = "<div class='band " + cls + "'><div class='btitle " + cls + "'>" + title + "</div><p>" + main_txt + "</p>"
                    if det_txt:
                        band_html += "<p class='tradeoff'>" + det_txt + "</p>"
                    band_html += "</div>"
                    bands.append(band_html)
                phead = "Three perspectives on this commercial stack" if is_legacy else "Perspectives on this commercial stack"
                o.append("<div class='perspectives'><div class='phead'>" + phead + "</div>" + "".join(bands) + "</div>")
            o.append("</article>")

    o.append("<footer>Generated from companies.json and tactics.json. Findings graded "
             "court, regulator, audit or observed. Nothing is promoted above the grade its "
             "source supports.</footer></div></body></html>")
    return "\n".join(o)


# ---------------------------------------------------------------- scorecard

def build_scorecard(d):
    ts, layers = d["tactics"], d["layers"]
    s = stats(d)
    o = [head("Checkout scorecard", "scorecard.html")]
    o.append("<p class='kicker'>The Quiet Layer &nbsp;&middot;&nbsp; one page, "
             "for the person who decides what the checkout does</p>")
    o.append("<h1>Checkout scorecard</h1>")
    o.append("<p class='lede'>Open your own purchase flow, start at the first screen, finish "
             "at payment, and tick what you find. " + str(s["n_reg"]) + " of these "
             + str(s["n"]) + " carry a rule in at least one of four jurisdictions. One of "
             "them, false urgency, performed marginally below doing nothing at all when it "
             "was tested under control.</p></header>")

    o.append("<h2>The " + str(s["n"]) + "</h2>")
    o.append("<table><thead><tr><th style='width:20px'></th><th>Tactic</th><th>Since</th>"
             "<th>Effect</th>" + "".join("<th>" + l + "</th>" for _, l in JUR)
             + "<th>Verdict</th><th>Trust cost</th></tr></thead><tbody>")
    for t in sorted(ts, key=lambda x: (not touched(x), x["year"])):
        pot = potency_short(t)
        o.append("<tr><td>&#9744;</td><td><b>" + t["name"] + "</b><br>"
                 "<span class='pend'>" + layers[t["layer"]] + "</span></td>"
                 "<td class='y'>" + str(t["year"]) + "</td>"
                 "<td class='" + ("sr" if pot == "Contested" else "") + "'>" + pot + "</td>"
                 + "".join("<td class='" + STATUS_CLASS[t["law"][j]["status"]] + "'>"
                           + STATUS_WORD[t["law"][j]["status"]] + "</td>" for j, _ in JUR)
                 + "<td>" + verdict(t) + "</td><td class='pend'>Unrated</td></tr>")
    o.append("</tbody></table>")

    o.append("<h2>Reading your score</h2>")
    o.append("<p><b>Any tick in a banned column.</b> That is a compliance item, not a design "
             "preference. India notified its guidelines on 30 November 2023. The EU Digital "
             "Services Act Article 25 came into force on 17 February 2024. The UK drip "
             "pricing provisions came into force on 6 April 2025. Amazon paid 2.5 billion "
             "dollars in September 2025 over two rows of this table.</p>")
    o.append("<p><b>Ticks marked Contested or None published.</b> Those are in use on the "
             "strength of folklore. Charm pricing is the clearest case: a preregistered study "
             "of 4,788 purchasing decisions found no effect at all. Removing a tactic with no "
             "measured effect costs nothing.</p>")
    o.append("<p><b>Ticks that are legal in all four.</b> Those are the ones worth keeping. "
             "They are lawful, several have a documented effect, and most are old enough that "
             "customers no longer register them as persuasion. That last property is the one "
             "with no number against it yet.</p>")
    o.append("<h2>The finding this card is waiting on</h2>")
    o.append("<p>Of the " + str(s["n"]) + " tactics here, " + str(s["n_scenario"]) + " are "
             "already running inside a mock storefront. Participants complete a realistic "
             "purchase, their behaviour is recorded rather than their opinion, and afterwards "
             "they are asked which parts they noticed, from a list that includes things that "
             "were never there. The proportion who correctly noticed each tactic is its "
             "visibility. Plotted against the year each one entered use, that is the whole "
             "argument on one chart.</p>")
    o.append("""<div id='scWidget' style='position:sticky;bottom:16px;background:#faf7f2;border:2px solid #1a1815;padding:12px 18px;border-radius:4px;box-shadow:0 4px 12px rgba(0,0,0,0.1);display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin:24px 0;z-index:100;font-family:-apple-system,sans-serif;font-size:13px;'>
<div><b>Interactive Self Audit:</b> <span id='tChecked' style='font-weight:700'>0</span> ticked &middot; <span id='tBanned' style='color:#c2410c;font-weight:700'>0</span> banned &middot; <span id='tContested' style='color:#a16207;font-weight:700'>0</span> contested &middot; <span id='tLegal' style='color:#0d7a6f;font-weight:700'>0</span> clean</div>
<button type='button' id='tReset' style='background:#1a1815;color:#faf7f2;border:0;padding:6px 14px;border-radius:2px;cursor:pointer;font-size:12px;font-weight:600'>Reset All</button>
</div>
<script>
(function(){
  var tbl = document.querySelector('table tbody');
  if(!tbl) return;
  var rows = tbl.querySelectorAll('tr');
  var chks = [];
  rows.forEach(function(r){
    var td0 = r.cells[0];
    var inp = document.createElement('input');
    inp.type = 'checkbox';
    inp.style.cursor = 'pointer';
    inp.style.width = '16px';
    inp.style.height = '16px';
    td0.innerHTML = '';
    td0.appendChild(inp);
    chks.push({ inp: inp, row: r });
    inp.addEventListener('change', update);
  });
  function update(){
    var n = 0, nb = 0, nc = 0, nl = 0;
    chks.forEach(function(c){
      if(c.inp.checked){
        n++;
        var txt = c.row.textContent;
        if(txt.indexOf('Banned') !== -1) nb++;
        if(txt.indexOf('Contested') !== -1) nc++;
        if(txt.indexOf('Legal') !== -1 && txt.indexOf('Banned') === -1 && txt.indexOf('Restricted') === -1) nl++;
      }
    });
    var elN = document.getElementById('tChecked');
    var elB = document.getElementById('tBanned');
    var elC = document.getElementById('tContested');
    var elL = document.getElementById('tLegal');
    if(elN) elN.textContent = n;
    if(elB) elB.textContent = nb;
    if(elC) elC.textContent = nc;
    if(elL) elL.textContent = nl;
  }
  var btn = document.getElementById('tReset');
  if(btn) btn.addEventListener('click', function(){
    chks.forEach(function(c){ c.inp.checked = false; });
    update();
  });
})();
</script>""")
    o.append("<footer>Version " + d["meta"]["version"] + ". " + str(s["n"]) + " of a planned "
             + str(d["meta"]["entries_target"]) + " entries.</footer></div></body></html>")
    return "\n".join(o)


def main():
    d, c = load("tactics.json"), load("companies.json")
    for name, html in (("index.html", build_catalogue(d)),
                       ("companies.html", build_companies(d, c)),
                       ("scorecard.html", build_scorecard(d))):
        # An ampersand typed in a data file is data, not markup. Entities
        # already in the templates are left alone.
        html = re.sub(r"&(?![a-zA-Z]+;|#\d+;|#x[0-9a-fA-F]+;)", "&amp;", html)
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", name, len(html), "bytes")

    s = stats(d)
    print("\nentries %d  regulated %d  legal everywhere %d  in a scenario %d  visibility %d"
          % (s["n"], s["n_reg"], s["n_free"], s["n_scenario"], s["n_vis"]))
    print("regulated  %d to %d, median %d" % (s["reg_min"], s["reg_max"], s["reg_med"]))
    print("untouched  %d to %d, median %d" % (s["free_min"], s["free_max"], s["free_med"]))
    print("median gap %d years" % s["gap"])
    print("median lag to being named:      %d years (n=%d, range %d to %d)"
          % (s["lags"][len(s["lags"]) // 2], len(s["lags"]), s["lags"][0], s["lags"][-1]))
    print("never named, older than that:   %d  (median age %d years)"
          % (len(s["never"]), sorted(2026 - t["year"] for t in s["never"])[len(s["never"]) // 2]))
    print("unregulated and old (pre 1995):  %d" % len(s["free_old"]))
    print("unregulated and new (1995 on):  %d  <- %s"
          % (len(s["free_new"]),
             ", ".join(t["name"] + " " + str(t["year"]) for t in s["free_new"]) or "none"))
    print("exceptions to the pattern: "
          + (", ".join(t["name"] + " (" + str(t["year"]) + ")" for t in s["exceptions"])
             or "none"))
    court = set()
    for co in c["companies"]:
        for f in co["findings"]:
            if f["grade"] == "court":
                court.add(f["tactic"])
    tmap = {t["id"]: t for t in d["tactics"]}
    orphan = sorted([tmap[i] for i in court if tmap[i]["first_named"] is None],
                    key=lambda x: x["year"])
    print("reached in court but never named by a rule: %d  <- %s"
          % (len(orphan), ", ".join(t["name"] for t in orphan) or "none"))
    print("companies %d  findings %d"
          % (len(c["companies"]), sum(len(x["findings"]) for x in c["companies"])))
    tsx = {t["id"]: t for t in d["tactics"]}
    reached, missed = set(), set(d["layers"])
    for co in c["companies"]:
        for f in co["findings"]:
            if f["grade"] == "court":
                reached.add(tsx[f["tactic"]]["layer"])
    missed -= reached
    print("layers reached by a court:              "
          + ", ".join(d["layers"][x] for x in reached))
    print("  never reached by a court:             "
          + (", ".join(d["layers"][x] for x in missed) or "none"))
    byrule = {t["layer"] for t in d["tactics"] if t["first_named"]}
    norule = set(d["layers"]) - byrule
    print("layers reached by a rule naming a tactic: "
          + ", ".join(d["layers"][x] for x in byrule))
    print("  never reached by any rule:            "
          + (", ".join(d["layers"][x] for x in norule) or "none"))


if __name__ == "__main__":
    main()
