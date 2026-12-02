#!/usr/bin/env python3
"""Corrections to batches 68 and 73 after running the counts.

Four claims were written before the build was run and three of them were wrong
by the time it was. Court-reached-but-never-named went from nine to seventeen
in this round, Flipkart is the seventy second company file rather than the
sixty ninth, and two ordinals about Indian instruments conflicted with counts
already in the Lloyds and life insurance files. Each is replaced with a claim
the build can verify.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

TACTIC_EDITS = [
    # id, field path, old fragment, new fragment
    ("speech-reclassification", ("note",),
     "The tenth entry reached by a court and named by no rule.",
     "One of seventeen entries reached by a court and named by no rule."),
]

COMPANY_EDITS = [
    ("diageo", ("reach",),
     "Direct advertising of alcohol has been prohibited on Indian television since the mid 1990s.",
     "Direct advertising of alcohol has been prohibited on Indian television since the mid 1990s. "
     "The seventh entry here that is a practice as much as a company, because the method belongs to "
     "the whole category and the figures that define it are set by an industry body."),
    ("diageo", ("why_here",),
     "The seventh entry here that is a practice as much as a company. A total advertising ban",
     "A total advertising ban"),
    ("diageo", ("reading",),
     "And it is the fifth Indian instrument to regulate a number rather than a sentence, alongside "
     "the telecom consent gateway, the stent ceiling price, the coaching denominator requirement and "
     "the insurance surrender value formula.",
     "And it joins the Indian instruments in this catalogue that regulate a number rather than a "
     "sentence: the telecom consent gateway, the stent ceiling price, the list of diseases in the "
     "1954 Act, the coaching denominator requirement and the insurance surrender value formula."),
    ("cards", ("why_here",),
     "For forty years the merchant was contractually forbidden to mention it.",
     "For roughly forty years the merchant was contractually barred from charging for it, and in 2015 "
     "the European Union had to legislate to stop the networks from barring merchants from mentioning it."),
    ("nike", ("reading",),
     "and the third in which the money a company paid ended up inside the assurance apparatus rather "
     "than with anybody harmed.",
     "and it joins the Entain file as a case in which the money a company paid ended up inside the "
     "assurance apparatus rather than with anybody harmed."),
    ("flipkart", ("reading",),
     "Sixty eight entries have been building towards a single claim:",
     "The seventy one company files before this one have been building towards a single claim:"),
    ("flipkart", ("reading",),
     "India then produced a fifth that looks like a member and is not.",
     "India then produced one that looks like a member and is not."),
]

FINDING_EDITS = [
    ("flipkart", "charm-pricing",
     "it took 69 company files to find a documented instance",
     "it took seventy one other company files to reach a documented instance"),
]


def patch(obj, path, old, new, label):
    node = obj
    for k in path[:-1]:
        node = node[k]
    key = path[-1]
    if old not in node[key]:
        raise SystemExit("not found in %s %s:\n  %s" % (label, key, old[:90]))
    node[key] = node[key].replace(old, new, 1)


def main():
    tp = os.path.join(HERE, "tactics.json")
    cp = os.path.join(HERE, "companies.json")
    with open(tp, encoding="utf-8") as f:
        td = json.load(f)
    with open(cp, encoding="utf-8") as f:
        cd = json.load(f)

    tmap = {x["id"]: x for x in td["tactics"]}
    cmap = {x["id"]: x for x in cd["companies"]}

    n = 0
    for tid, path, old, new in TACTIC_EDITS:
        patch(tmap[tid], path, old, new, "tactic " + tid)
        n += 1
    for cid, path, old, new in COMPANY_EDITS:
        patch(cmap[cid], path, old, new, "company " + cid)
        n += 1
    for cid, tid, old, new in FINDING_EDITS:
        hit = False
        for fnd in cmap[cid]["findings"]:
            if fnd["tactic"] == tid and old in fnd["evidence"]:
                fnd["evidence"] = fnd["evidence"].replace(old, new, 1)
                hit = True
                n += 1
                break
        if not hit:
            raise SystemExit("finding not found: %s / %s" % (cid, tid))

    for blob in (json.dumps(td, ensure_ascii=False), json.dumps(cd, ensure_ascii=False)):
        for ch in ("\u2014", "\u2013"):
            if ch in blob:
                raise SystemExit("banned dash introduced")

    with open(tp, "w", encoding="utf-8") as f:
        json.dump(td, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(cp, "w", encoding="utf-8") as f:
        json.dump(cd, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("%d edits applied" % n)


if __name__ == "__main__":
    main()
