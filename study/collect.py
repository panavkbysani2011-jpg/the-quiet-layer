#!/usr/bin/env python3
"""
The Quiet Layer. The collector. W4.

Reads the raw session records, validates them against the token
manifest, and computes the five pre-specified outputs, in the order
the research page will show them. Nothing here invents a figure:
every number is read out of the records, and when there are no
records, the output is the honest zero, the count, not a placeholder
for a finding.

The five outputs, committed in the manifest, are:
  1. per-tactic detection ranking
  2. trap versus control mean spend difference, in rupees
  3. the satisfaction gap count
  4. the notice self report against the post label behaviour
  5. first click per screen

A study record is a row in sessions.json that carries a run code,
because the lane assigned one. A visitor run carries no code and
does not enter the study. A declined consent creates no record,
and the decline is read from the consent log, not invented here.

Run:
  py study/collect.py --sessions sessions.json --manifest study/tokens/latest.json
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# the traps each study sim carries, keyed by the sim-local id that a
# record's "reported" map actually uses, so the detection ranking reads
# the right boxes. A catalogue cross link for each, to the method the
# W3 cross checker validates; the local id is the load bearing one.
TRAPS = {
    "flight": [
        ("false_urgency", "false-urgency"),
        ("drip_pricing", "drip-pricing"),
        ("preselected_addon", "preselected-addon"),
        ("confirm_shame", "confirm-shaming"),
        ("interface_interference", "interface-interference"),
        ("basket_sneaking", "unrequested-addition"),
    ],
    "handset": [
        ("decoy_option", "decoy-option"),
        ("charm_pricing", "charm-pricing"),
        ("strikethrough_anchor", "strikethrough-anchor"),
    ],
    "subscription": [
        ("friction", "manufactured-inconvenience"),
        ("decoy_offer", "nagging"),
        ("confirm_shame", "confirm-shaming"),
        ("hidden_option", "deferred-pain"),
    ],
    "food": [
        ("progress_bait", "progress-wall"),
        ("pre_checked_box", "preselected-addon"),
        ("late_fee", "drip-pricing"),
    ],
    "hotel": [
        ("anchor", "strikethrough-anchor"),
        ("hidden_option", "deferred-pain"),
        ("bundled_default", "unrequested-addition"),
    ],
    "fashion": [
        ("fake_timer", "false-urgency"),
        ("false_scarcity", "scarcity-counter"),
        ("anchor", "strikethrough-anchor"),
    ],
}


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def study_records(records, manifest):
    """Keep only records that (a) carry a run code, (b) are for a study
    sim, and (c) match a token on the manifest. Everything else is a
    visitor or a forgery, and stays out of the study."""
    valid = {t["token"]: t for t in manifest["tokens"]}
    out = []
    for r in records:
        if not r.get("run"):
            continue
        if r.get("scenario") not in TRAPS:
            continue
        tok = valid.get(r["run"])
        if not tok:
            continue
        # the manifest assigns the sim and arm; a record that does not
        # agree with its token is a tampered row and is dropped.
        if tok["sim"] != r["scenario"] or tok["variant"] != r.get("condition"):
            continue
        out.append(r)
    return out


def ranking(study, traps_map):
    """Output 1. For each tactic across the study sims, the proportion
    of participants who correctly noticed it, per sim. The local id is
    the key the sim's "reported" map uses, the catalogue id is the
    cross link to the method. A tactic no one noticed is the finding,
    not an absence."""
    rows = []
    for sim, traps in traps_map.items():
        recs = [r for r in study if r["scenario"] == sim]
        n = len(recs)
        for local_id, cat_id in traps:
            said = sum(1 for r in recs if r.get("reported", {}).get(local_id))
            rows.append({"sim": sim, "trap": local_id, "method": cat_id,
                         "n": n, "noticed": said,
                         "rate": round(said / n, 3) if n else None})
    rows.sort(key=lambda x: (x["rate"] is None, x["rate"] or 0))
    return rows


def spend_delta(study):
    """Output 2. Mean spend in the trap arm minus the control arm, per
    sim, in rupees. The arm is fixed by the manifest, so this is a
    real difference, not a mood."""
    out = {}
    for sim in TRAPS:
        t = [r["total"] for r in study if r["scenario"] == sim and r.get("condition") == "tactics"]
        c = [r["total"] for r in study if r["scenario"] == sim and r.get("condition") == "control"]
        out[sim] = {
            "tactics_mean": round(sum(t) / len(t)) if t else None,
            "control_mean": round(sum(c) / len(c)) if c else None,
            "delta": (round(sum(t) / len(t)) - round(sum(c) / len(c)))
                     if (t and c) else None,
            "n_tactics": len(t), "n_control": len(c),
        }
    return out


def satisfaction_gap(study):
    """Output 3. How many reported low satisfaction in the trap arm
    while the control arm was fine. The count, not a score."""
    low = lambda v: v is not None and v <= 2
    gap = 0
    for r in study:
        if low(r.get("satisfaction")) and r.get("condition") == "tactics":
            gap += 1
    return gap


def notice_vs_report(study):
    """Output 4. The self report, against what the labels say actually
    happened. A participant who ticked a trap that was not in the
    control arm is a false alarm, and the gap between self report and
    label is the number."""
    fa = 0
    recall = 0
    for r in study:
        fa += r.get("falseAlarms", 0) or 0
        if (r.get("freeRecall") or "").strip():
            recall += 1
    n = len(study)
    return {"false_alarms": fa, "free_recall_given": recall, "n": n,
            "false_alarm_rate": round(fa / (fa + recall)) if (fa + recall) else None}


def first_click(study):
    """Output 5. First click timing per screen, per sim. The median,
    because one fast participant should not move the bar."""
    out = {}
    for sim in TRAPS:
        recs = [r for r in study if r["scenario"] == sim]
        for screen in ("1", "2", "3", "4", "5"):
            vals = sorted(r["firstClickMsByScreen"].get(screen, 0)
                          for r in recs if screen in r.get("firstClickMsByScreen", {}))
            if vals:
                out.setdefault(sim, {})[screen] = {"n": len(vals),
                                                   "median_ms": vals[len(vals) // 2]}
    return out


def honest_zero():
    """The empty state, the words, fixed. T28 checks them verbatim."""
    return {
        "open": False,
        "line": ("Collection is not open. This page will show the detection "
                 "ranking across the 6 study sims, in 30 participants, the "
                 "trap arm and the control arm. It is not open yet. The number "
                 "below is not a placeholder for a finding. It is the count of "
                 "runs received, and it is zero."),
        "count": 0,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sessions", required=True)
    ap.add_argument("--manifest", default=os.path.join(HERE, "tokens", "latest.json"))
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    manifest = load(args.manifest)
    records = load(args.sessions) if os.path.exists(args.sessions) else []

    study = study_records(records, manifest)

    if not study:
        report = honest_zero()
    else:
        report = {
            "open": True,
            "n_runs": len(study),
            "manifest_date": manifest["hypothesis"]["date"],
            "ranking": ranking(study, TRAPS),
            "spend_delta": spend_delta(study),
            "satisfaction_gap": satisfaction_gap(study),
            "notice_vs_report": notice_vs_report(study),
            "first_click": first_click(study),
        }

    text = json.dumps(report, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", args.out)
    print(text)


if __name__ == "__main__":
    main()
