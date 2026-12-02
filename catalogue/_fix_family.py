#!/usr/bin/env python3
"""Keeps the cross references honest after companies 64 to 73.

The Lloyds file is the single place where the family of instruments that reach
a design decision rather than a form of words is set out. Two of the new
entries change it: the Indian liquor directive of March 2024 belongs in the
family and is the first member outside the United Kingdom and the European
Union, and the Indian dark pattern self audit of 2025 is the first documented
case of an instrument that looks like a member and is not.

The same pass clears one stale count the previous validation round missed.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

EDITS = [
    (
        "lloyds",
        "Four instruments in this catalogue have reached a design decision rather than a "
        "sentence, and three of them are standards that name nothing:",
        "Five instruments in this catalogue have reached a design decision rather than a "
        "sentence, and three of them are standards that name nothing:",
    ),
    (
        "lloyds",
        "The fourth is also in this file, and it is a prohibition on timing: the Competition "
        "Commission did not ask for a clearer explanation, it banned the sale at that moment "
        "and put seven days between the loan decision and the insurance offer.",
        "The fourth is also in this file, and it is a prohibition on timing: the Competition "
        "Commission did not ask for a clearer explanation, it banned the sale at that moment "
        "and put seven days between the loan decision and the insurance offer. The fifth is "
        "the first member outside Britain and Europe and arrived while this catalogue was "
        "being written. On 19 March 2024 the Indian consumer authority asked liquor companies "
        "for three years of turnover on their soda and bottled water alongside three years of "
        "spending on advertising it, so that the two figures could be divided. It is in the "
        "Diageo file and it is the only member of the family that asks for a ratio. "
        "The caution that goes with all five is in the Flipkart file, because fifteen months "
        "later the same authority told online platforms to examine themselves against thirteen "
        "named practices and report back, and what came back was twenty six sentences saying "
        "yes. Who does the looking, and whether the answer is a number, turns out to matter "
        "more than whether the instrument asks for a measurement at all.",
    ),
    (
        "lloyds",
        "Twenty seven companies of this project have been an attempt to find out what "
        "persuasion is worth, and a court put a number on it in one house in 2006.",
        "Seventy three company files have been an attempt to find out what persuasion is "
        "worth, and a court put a number on it in one house in 2006.",
    ),
]


def main():
    cp = os.path.join(HERE, "companies.json")
    with open(cp, encoding="utf-8") as f:
        cd = json.load(f)
    cmap = {x["id"]: x for x in cd["companies"]}

    for cid, old, new in EDITS:
        r = cmap[cid]["reading"]
        if old not in r:
            raise SystemExit("not found in %s:\n  %s" % (cid, old[:100]))
        cmap[cid]["reading"] = r.replace(old, new, 1)

    blob = json.dumps(cd, ensure_ascii=False)
    for ch in ("\u2014", "\u2013"):
        if ch in blob:
            raise SystemExit("banned dash introduced")

    with open(cp, "w", encoding="utf-8") as f:
        json.dump(cd, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("%d edits applied, lloyds reading now %d words"
          % (len(EDITS), len(cmap["lloyds"]["reading"].split())))


if __name__ == "__main__":
    main()
