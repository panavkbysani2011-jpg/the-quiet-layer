#!/usr/bin/env python3
"""Merge the six deepening batches into tactics.json.

The batches (a1_brand ... a6_interface_story) each hold, per tactic id, the
three new fields: mechanism_long, research, impact. Nothing here rewrites the
existing fields; it only adds, so a merge is idempotent and safe to re-run.
The honesty rule holds because the batches were written under it: a figure with
no source never entered a field, and a dash or emoji would have failed the
batch check, so the merged file stays clean under the same zero-dash rule.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE))

BATCHES = [
    "a1_brand",
    "a2_language",
    "a3_pricing",
    "a4_structure1",
    "a5_structure2",
    "a6_interface_story",
]
FIELDS = ("mechanism_long", "research", "impact")


def load_batches():
    deep = {}
    for name in BATCHES:
        p = os.path.join(HERE, name + ".json")
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        for tid, v in d.items():
            if tid in deep:
                print("duplicate id across batches: " + tid)
                sys.exit(1)
            for k in FIELDS:
                if k not in v:
                    print("%s: %s missing field %s" % (name, tid, k))
                    sys.exit(1)
            deep[tid] = v
    return deep


def main():
    deep = load_batches()
    tactics_path = os.path.join(DATA, "tactics.json")
    with open(tactics_path, encoding="utf-8") as f:
        doc = json.load(f)
    live = {t["id"] for t in doc["tactics"]}
    if set(deep) != live:
        print("batch ids do not match the live catalogue:")
        print("  missing from batches: %s" % sorted(live - set(deep)))
        print("  extra in batches:     %s" % sorted(set(deep) - live))
        sys.exit(1)
    merged = 0
    for t in doc["tactics"]:
        v = deep[t["id"]]
        t["mechanism_long"] = v["mechanism_long"]
        t["research"] = v["research"]
        t["impact"] = v["impact"]
        merged += 1
    with open(tactics_path, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("merged %d entries, each gained mechanism_long, research, impact" % merged)
    print("run  python catalogue/check.py  to confirm the gate still holds")


if __name__ == "__main__":
    main()
