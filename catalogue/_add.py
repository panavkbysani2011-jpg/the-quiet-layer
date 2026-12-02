#!/usr/bin/env python3
"""
Appends tactics and company audits to the two JSON files.

Entries are keyed by id. Adding an id that already exists replaces it, so a
batch can be re-run after a correction without producing duplicates. Nothing
else in either file is touched and key order is preserved.

Used as: from _add import add; add(TACTICS, COMPANIES)
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BAD = ("\u2014", "\u2013")


def _scan(obj, path="root"):
    """Refuse to write a dash the house style bans."""
    if isinstance(obj, str):
        for ch in BAD:
            if ch in obj:
                raise ValueError("banned dash at %s: %s" % (path, obj[:80]))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            _scan(v, path + "." + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _scan(v, path + "[%d]" % i)


def _merge(existing, new, label):
    by_id = {x["id"]: i for i, x in enumerate(existing)}
    added, replaced = 0, 0
    for item in new:
        _scan(item, label + ":" + item["id"])
        if item["id"] in by_id:
            existing[by_id[item["id"]]] = item
            replaced += 1
        else:
            existing.append(item)
            added += 1
    return added, replaced


def add(tactics=(), companies=()):
    tp = os.path.join(HERE, "tactics.json")
    cp = os.path.join(HERE, "companies.json")
    with open(tp, encoding="utf-8") as f:
        td = json.load(f)
    with open(cp, encoding="utf-8") as f:
        cd = json.load(f)

    ta, tr = _merge(td["tactics"], list(tactics), "tactic")
    ca, cr = _merge(cd["companies"], list(companies), "company")

    known = {x["id"] for x in td["tactics"]}
    for co in cd["companies"]:
        for f_ in co["findings"]:
            if f_["tactic"] not in known:
                raise ValueError("%s points at unknown tactic %s"
                                 % (co["id"], f_["tactic"]))

    with open(tp, "w", encoding="utf-8") as f:
        json.dump(td, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(cp, "w", encoding="utf-8") as f:
        json.dump(cd, f, indent=1, ensure_ascii=False)
        f.write("\n")

    print("tactics   +%d new, %d replaced, %d total"
          % (ta, tr, len(td["tactics"])))
    print("companies +%d new, %d replaced, %d total, %d findings"
          % (ca, cr, len(cd["companies"]),
             sum(len(x["findings"]) for x in cd["companies"])))
