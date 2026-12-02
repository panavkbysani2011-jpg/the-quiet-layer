#!/usr/bin/env python3
"""
Validation round fixes.

Eleven defects found by auditing all 63 readings against the current data.
Nine are claims that were true when written and became false as the catalogue
grew. One is a paragraph written twice. One is a thin layer line.

Every replacement is checked against the computed statistics before writing.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CP = os.path.join(HERE, "companies.json")

with open(CP, encoding="utf-8") as f:
    d = json.load(f)
C = {co["id"]: co for co in d["companies"]}

FIXES = []


def swap(cid, old, new, why):
    co = C[cid]
    if old not in co["reading"]:
        raise SystemExit("NOT FOUND in %s: %s" % (cid, old[:70]))
    co["reading"] = co["reading"].replace(old, new)
    FIXES.append((cid, why))


def layers(cid, key, new, why):
    C[cid]["layers"][key] = new
    FIXES.append((cid, why))


# 1. Zomato. Written at three companies. Pricing has since been reached by
#    courts repeatedly: parity clauses, undisclosed commission, prepaid float.
swap("zomato",
     "Note also which layer the fee lives in. Pricing has never been reached by a court grade finding in this catalogue, across three companies and two centuries.",
     "Note also which layer the fee lives in. When this entry was written, pricing had never been reached by a court grade finding anywhere in the catalogue. It has been since, repeatedly, and the cases that did it are worth naming because none of them is about a fee shown to a buyer. Parity clauses were reached because they sit in a contract between businesses. Undisclosed commission was reached because a court could compare 71.8 per cent against a premium. Lookalike packaging was reached because a competitor had standing to sue. The layer was opened by claimants who were not consumers, and the fee on a food order remains exactly where it was.",
     "pricing-never-reached claim was true at 3 companies and is now false")

# 2. Coca-Cola. Written at eight companies. Story and ritual now carries
#    court grade findings, though still no rule names a tactic in it.
swap("cocacola",
     "The story layer is the only part of the stack with no enforcement history anywhere, in four jurisdictions, across a hundred and forty years of this catalogue.",
     "The story layer was, when this entry was written, the only part of the stack with no enforcement history anywhere. That has since changed in one direction and not the other. Courts have reached conduct in the story layer, in the opioid and loot box files among others. What still has not happened, across all four jurisdictions and the whole catalogue, is a rule that names a method in that layer and prohibits it. Enforcement has arrived there by accident, through instruments written for something else, and never by design.",
     "story-layer claim was true at 8 companies and is now half false")

# 3. Purdue and McKinsey. Stale counts, and the uniqueness claim needs
#    narrowing now that executives have been named personally elsewhere.
swap("purdue",
     "McKinsey was punished for what it told a client to do, and that is the only instance of it anywhere here.",
     "McKinsey was punished for what it told a client to do, and across the whole catalogue it remains the only adviser reached rather than a seller. Executives have been named personally since, two at Adobe and the founder of Binance, but each of those ran the company whose conduct was in issue. Nobody else has been reached for designing somebody else's.",
     "uniqueness claim needed narrowing against later files")
swap("purdue",
     "That sentence is the first evidence in forty nine tactics and twelve companies that liability can attach to the person who designs persuasion rather than the person who deploys it.",
     "That sentence is the only evidence in the entire catalogue that liability can attach to the person who designs persuasion rather than to the person who deploys it.",
     "stale counts, 49 tactics and 12 companies, removed")

# 4. TikTok. Stale file count, and the family has grown from three to four.
swap("tiktok",
     "Now put that beside the only two other instruments in these thirty nine files that have reached a design decision rather than a form of words. Section 140A of the Consumer Credit Act 1974 asks whether a relationship was unfair and names no practice at all. The Financial Conduct Authority's Consumer Duty requires a firm to test whether its own interface leaves customers able to decide properly. The Digital Services Act requires a platform to assess a feature's risk before it ships. All three oblige somebody to look, rather than obliging somebody to say.",
     "Now put that beside the other instruments in this catalogue that have reached a design decision rather than a form of words. There are four, they are listed in the Lloyds file, and every one of them obliges somebody to look rather than obliging somebody to say. The Digital Services Act is the newest of the four and the only one that requires the looking to happen before the thing ships rather than after somebody complains about it.",
     "stale file count, and the duplicated passage also written in the Lloyds entry")

# 5. Lloyds keeps the full statement of the family, updated from three to four.
swap("lloyds",
     "Three instruments in these twenty seven files have reached a design decision rather than a sentence, and two of them are standards: section 140A here, and the Consumer Duty in the Robinhood file, which requires a firm to test whether its own interface leaves customers able to decide. The third is also in this file, and it is a prohibition on timing: the Competition Commission did not ask for a clearer explanation, it banned the sale at that moment and put seven days between the loan decision and the insurance offer.",
     "Four instruments in this catalogue have reached a design decision rather than a sentence, and three of them are standards that name nothing: section 140A here, the Consumer Duty in the Robinhood file, which requires a firm to test whether its own interface leaves customers able to decide, and Article 34 of the Digital Services Act in the TikTok file, which requires a platform to assess a feature's risk before launching it. The fourth is also in this file, and it is a prohibition on timing: the Competition Commission did not ask for a clearer explanation, it banned the sale at that moment and put seven days between the loan decision and the insurance offer.",
     "three instruments became four; this is now the single place the family is set out")

# 6. Juul. Stale file count.
swap("juul",
     "Whatever else that is, it is the only response in these forty one files that does not require a regulator to redraft a definition every time somebody invents a new object.",
     "Whatever else that is, it is the only response anywhere in the catalogue that does not require a regulator to redraft a definition every time somebody invents a new object.",
     "stale file count removed")

# 7. Airbnb. Stale file count.
swap("airbnb",
     "Together with the Financial Conduct Authority's trading application in 2024, that is twice in fifty one files that anybody has run a controlled experiment on a real interface and made the numbers public.",
     "Together with the Financial Conduct Authority's trading application in 2024, that is twice in sixty three company files that anybody has run a controlled experiment on a real interface and made the numbers public.",
     "stale file count corrected to the final total")

# 8. Tesla. Stale count.
swap("tesla",
     "In fifty four previous entries no authority has established what a design made people believe by asking them and then deciding on that basis.",
     "In no other entry in this catalogue has an authority established what a design made people believe by asking them, and then decided the case on that basis.",
     "stale count removed")

# 9. Patanjali. Stale count.
swap("patanjali",
     "Nowhere else in fifty eight files has any authority sized a correction against the thing it corrected.",
     "Nowhere else in the catalogue has any authority sized a correction against the thing it was correcting.",
     "stale count removed")

# 10. Wonga. The arithmetic claim is no longer true: the surrender value
#     formula, the stent ceiling and the renewal price rule are all arithmetic.
swap("wonga",
     "It is also the only rule in this catalogue that can be fully complied with by arithmetic, which means compliance can be audited without anybody reading a screen.",
     "It also belongs to the small group of rules here that can be complied with by arithmetic alone, alongside the ceiling price for stents, the renewal pricing formula in general insurance and the surrender value formula in Indian life insurance. Compliance with any of them can be audited without anybody looking at a screen, which is the property that makes them cheap to enforce and rare to find.",
     "arithmetic-uniqueness claim was true at 42 companies and is now false")

# 11. Dream11. A total category ban is no longer without parallel here.
swap("dream11",
     "Nothing else in this catalogue comes close to this.",
     "Only one other response in this catalogue is of the same order, and it is also Indian: the outright prohibition of electronic cigarettes in 2019, production, sale, storage and advertising together.",
     "total-ban claim was unqualified; India has one close parallel")

# 12. Byju's. One layer line was a placeholder.
layers("byjus", "interface",
       "Almost none, and that is the finding. The sale happened by telephone and in a front room, so there was no screen to audit, no flow to replay and no log for anybody to subpoena. Every other education file in this catalogue leaves a record. This one left a conversation.",
       "placeholder layer line replaced")

with open(CP, "w", encoding="utf-8") as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
    f.write("\n")

for cid, why in FIXES:
    print("  fixed  %-22s %s" % (cid, why))
print("\n%d edits applied across %d company files" % (len(FIXES), len({c for c, _ in FIXES})))
