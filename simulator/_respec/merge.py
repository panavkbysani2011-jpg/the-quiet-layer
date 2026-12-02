#!/usr/bin/env python3
"""Merge the 4 re-specified sim fragments into simspec.js.

Each fragment is a JSON object keyed by sim id, with the new screen mix and
technique flags. This script:
  1. loads g1..g4, concatenates the 24 entries
  2. validates every sim: screens non-empty, last screen is 'summary',
     each screen type carries the fields the renderer reads
  3. derives 'optimal' itself (the honest control-arm baseline: first
     option + quantity at its control default of 1 + no late fee in control,
     no pre-checked addon kept, no commit/reveal pre-charge) so optimal can
     never be wrong by hand
  4. writes the entries into simspec.js as the new VISITOR_SPECS body

optimal is the figure the telemetry gate compares overspend against, and it
must equal the control-nothing total, so a gate that reads 0 discrepancies
means the control arm is genuinely the honest one.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GROUPS = ["g1.json", "g2.json", "g3.json", "g4.json"]
NEED = ("streaming telco car insurance train rent gaming gig grocery "
        "usedcar electronics meal fitness music cloud course adfree "
        "salon homeservices dental wedding rto tutoring ticket").split()


def load_all():
    specs = {}
    for g in GROUPS:
        p = os.path.join(HERE, g)
        if not os.path.exists(p):
            print("MISSING fragment", g, "have:", sorted(os.listdir(HERE)))
            sys.exit(2)
        for k, v in json.load(open(p, encoding="utf-8")).items():
            if k in specs:
                print("DUPLICATE id across fragments:", k)
                sys.exit(2)
            specs[k] = v
    return specs


def control_total(spec):
    """The honest control-arm total: first option + quantity at 1 + no late
     fee (control shows none up front as a charge) + no pre-checked kept
     (control keeps none) + no commit/reveal pre-charge (both tactics-only)."""
    opt = 0
    qty = 0
    for sc in spec["screens"]:
        if sc["type"] in ("options", "compare"):
            cols = sc.get("options") or sc.get("cols") or []
            if cols:
                opt = cols[0].get("price", 0)
            break
    for sc in spec["screens"]:
        if sc["type"] == "quantities" and sc.get("qty"):
            qty = 1 * sc["qty"].get("price", 0)
            break
    return opt + qty


def validate(specs):
    errs = []
    if set(specs) != set(NEED):
        errs.append("id set mismatch; missing=%s extra=%s"
                    % (sorted(set(NEED) - set(specs)),
                       sorted(set(specs) - set(NEED))))
    for vid, s in specs.items():
        sc = s.get("screens", [])
        if not sc:
            errs.append("%s: no screens" % vid)
            continue
        if sc[-1]["type"] != "summary":
            errs.append("%s: last screen is %r, must be summary"
                        % (vid, sc[-1]["type"]))
        if len([x for x in sc if x["type"] != "summary"]) < 1:
            errs.append("%s: only a summary, nothing to do" % vid)
        for x in sc:
            t = x["type"]
            if t == "compare" and not x.get("cols"):
                errs.append("%s: compare screen has no cols" % vid)
            if t == "quantities" and not x.get("qty"):
                errs.append("%s: quantities screen has no qty" % vid)
            if t == "commit" and not x.get("item"):
                errs.append("%s: commit screen has no item" % vid)
            if t == "reveal" and not x.get("item"):
                errs.append("%s: reveal screen has no item" % vid)
    return errs


def emit(specs):
    for s in specs.values():
        s["optimal"] = control_total(s)
    out = ("/* =====================================================================\n"
           "   The Quiet Layer. Visitor sim specs, re-specified W7.\n"
           "   One entry per visitor sim. Each carries its own screen mix and\n"
           "   its own technique set, so no two read the same. The renderer\n"
           "   is visits.js; the traps animate storefront-native. 'optimal' is\n"
           "   the honest control-arm baseline, derived not hand-set: first\n"
           "   option, quantity at one, no late fee, no pre-checked addon, no\n"
           "   trap charge. ===================================================================== */\n\n"
           "window.VISITOR_SPECS = {\n\n")
    out += ",\n\n".join("%s: %s" % (vid, json.dumps(s, ensure_ascii=False))
                       for vid, s in specs.items())
    out += "\n};\n"
    target = os.path.join(ROOT, "simspec.js")
    open(target, "w", encoding="utf-8").write(out)
    print("wrote", target, len(specs), "entries")


if __name__ == "__main__":
    specs = load_all()
    errs = validate(specs)
    if errs:
        print("VALIDATION FAILED:")
        for e in errs:
            print("  -", e)
        sys.exit(1)
    emit(specs)
    print("optimal derived for all", len(specs), "sims; run the telemetry gate")
