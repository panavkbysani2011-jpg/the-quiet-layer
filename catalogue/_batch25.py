#!/usr/bin/env python3
"""Companies 25 and 26: H&M, Robinhood. Also upgrades the evidence on nagging."""

import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

HERE = os.path.dirname(os.path.abspath(__file__))

TACTICS = [
    {
        "id": "unverifiable-virtue",
        "name": "Unverifiable virtue",
        "layer": "language",
        "year": 1988,
        "year_confidence": "approximate",
        "mechanism": "The claim is about a consequence to somebody else, somewhere else, which the buyer has no route to check and little reason to doubt.",
        "how": "A word carrying moral weight is attached to the item: conscious, responsible, sustainable, green. It describes the supply chain rather than the garment, and the supply chain is the one part of the purchase the buyer will never see. The claim is usually true of something and is almost never quantified.",
        "ancestor": "unverifiable-outcome",
        "ancestor_note": "An unverifiable outcome is a promise about the buyer's own future, which they could in principle check and never do. This is a statement about a present fact in a place the buyer cannot reach. One is unchecked, the other is uncheckable.",
        "origin": "Environmental claims on consumer packaging from the late 1980s. The United States Federal Trade Commission issued its first Green Guides in 1992.",
        "example_global": "The Norwegian Consumer Authority found in 2019 that H&M's Conscious collection breached Norwegian marketing law. Its director was precise about the ground: the claims were misleading rather than false, because the marketing did not say what made any particular garment more sustainable. Her deputy put the missing figure plainly, that a buyer should know whether a garment contains five per cent recycled material or sixty.",
        "example_india": "The Central Consumer Protection Authority issued guidelines on greenwashing and misleading environmental claims in October 2024, requiring generic terms such as green, eco friendly and sustainable to be substantiated and barring claims built on selective data. No enforcement under them has been reported.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what a general environmental word does to a purchase. The Norwegian regulator's conclusion was that buyers were given an impression, which is a legal finding and not a measurement.",
            "source": "Norwegian Consumer Authority, 2019; Netherlands Authority for Consumers and Markets, 2021 to 2022"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by labelling one of two otherwise identical items with a general environmental word and recording which is bought and at what price. One screen, and cheap.",
        "law": {
            "india": {"status": "restricted", "ref": "Central Consumer Protection Authority guidelines on prevention and regulation of greenwashing and misleading environmental claims, October 2024."},
            "eu": {"status": "banned", "ref": "Directive (EU) 2024/825, adopted 28 February 2024, which bans generic environmental claims that are not supported by recognised excellent environmental performance. Applicable from 27 September 2026."},
            "uk": {"status": "restricted", "ref": "Competition and Markets Authority Green Claims Code, September 2021, now enforceable through the Digital Markets, Competition and Consumers Act 2024."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Green Guides, 16 CFR Part 260, first issued in 1992 and last revised in 2012."}
        },
        "first_named": 1992,
        "note": "Four regulators moved on this inside five years. Nobody has moved on unverifiable outcome in seventy six, and the difference is not the size of the harm. The share of recycled polyester in a garment is a number that exists and can be demanded. The promise that a course will change a child's future has no number behind it, so there is nothing for a regulator to ask for.",
        "law_family": "consumer"
    },
    {
        "id": "harm-offsetting",
        "name": "Harm offsetting",
        "layer": "story",
        "year": 2013,
        "year_confidence": "documented",
        "mechanism": "The remedy for consuming is itself an act of consuming, which turns a reason to stop into a reason to come back.",
        "how": "The seller takes the used product back and issues a discount against a new one. The return is genuine and so is the discount. What closes the loop is another purchase, and the trip it requires ends inside the shop.",
        "ancestor": "manufactured-ritual",
        "ancestor_note": "A manufactured ritual builds a repeating occasion for buying. This builds a repeating occasion for disposing and staples a voucher to it, so the end of one garment's life is the beginning of the next purchase.",
        "origin": "H&M began collecting used garments in its stores in 2013 and issued a discount voucher for each bag handed in.",
        "example_global": "The collection box is at the door of the shop. The voucher is redeemable against a new purchase in the same shop on the same visit.",
        "example_india": "Exchange offers on phones and appliances run the same loop without the environmental framing. The Indian greenwashing guidelines of October 2024 address claims made about a product and say nothing about a take back scheme that pays in vouchers.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what a take back voucher does to total purchasing.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering a recycling voucher against a repeat purchase and recording uptake and total spend. Not built.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "Story and ritual is still the only one of the six layers that no rule in any of the four jurisdictions has named, and this shows why. There is nothing false to find. A shop takes back clothes, which is good, and hands over a discount, which is a discount, and the two together produce more clothes. Each half is lawful and the arithmetic of the pair is addressed nowhere.",
        "law_family": "consumer"
    },
    {
        "id": "cost-inside-the-price",
        "name": "Cost inside the price",
        "layer": "pricing",
        "year": 2013,
        "year_confidence": "approximate",
        "mechanism": "The charge is moved out of the invoice and into the price of the thing itself, so there is no figure to compare and no line to object to.",
        "how": "The headline service is free and the revenue comes from the terms on which the transaction is executed, which the buyer does not set and cannot observe. Nothing is added to the total. The total is simply a little worse than it could have been, each time.",
        "ancestor": "unbundling",
        "ancestor_note": "Unbundling takes a component out of the price and sells it back separately, so the headline falls and the total rises. This does the reverse: the fee leaves the price altogether and is recovered inside the execution, so the headline falls and the total appears not to move at all.",
        "origin": "Payment for order flow was popularised by Bernard Madoff's market making firm from the late 1970s. Zero commission retail applications from around 2013 made it the whole of the revenue rather than a part of it.",
        "example_global": "The Securities and Exchange Commission found on 17 December 2020 that Robinhood had not disclosed that payment for order flow was its largest source of revenue and had failed to satisfy its duty of best execution, and calculated that customer orders received about 34.1 million dollars less in price improvement than they would have at other brokers, after allowing for the commissions saved. The penalty was 65 million dollars.",
        "example_india": "Indian retail brokers charge a small flat fee for each order and route to recognised exchanges, so payment for order flow does not arise. The cost here is visible and small, which is the clearest demonstration in the catalogue that market structure decides which methods are even available.",
        "potency": {
            "status": "observational",
            "summary": "A regulator calculated 34.1 million dollars of worse execution for customers, net of the commissions they saved. That is a measured cost, not a measured effect on behaviour.",
            "source": "Securities and Exchange Commission, In the Matter of Robinhood Financial, Release 34-90694, 17 December 2020"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The cost is the gap between the price obtained and a price available somewhere else at the same instant.",
        "law": {
            "india": {"status": "legal", "ref": "Orders are routed to recognised exchanges under Securities and Exchange Board of India rules, so the arrangement does not arise."},
            "eu": {"status": "banned", "ref": "Regulation (EU) 2024/791 amending MiFIR prohibits payment for order flow. Transitional permission in member states where it already existed ended on 30 June 2026."},
            "uk": {"status": "banned", "ref": "Financial Conduct Authority inducement rules in COBS. The FCA stated in 2012 that payment for order flow arrangements breach them."},
            "us": {"status": "legal", "ref": "Payment for order flow remains lawful. SEC Rules 605 and 606 require disclosure of execution quality and order routing."}
        },
        "first_named": 2000,
        "note": "A rule requiring disclosure of execution quality has existed in the United States since 2000, thirteen years before the business model that depended on nobody reading it. The disclosure was duly made in the required place, and the Securities and Exchange Commission still had to bring a case in 2020 about what customers were told on the part of the site they actually looked at.",
        "law_family": "consumer"
    },
    {
        "id": "outcome-free-celebration",
        "name": "Outcome free celebration",
        "layer": "interface",
        "year": 2015,
        "year_confidence": "approximate",
        "mechanism": "Reinforcement attached to the act rather than to the result. What is being rewarded is transacting.",
        "how": "Completing a transaction fires a celebration: confetti, a scratch card, a sound. The feedback arrives at once and the financial consequence arrives later, if at all, so the two are never experienced together. Nothing is claimed and nothing is promised.",
        "ancestor": "variable-reward",
        "ancestor_note": "A variable reward is unpredictable and attached to an outcome. This one is certain and attached to nothing. It fires on completion whether the trade made money or lost it, which reinforces the act of trading rather than the result of it.",
        "origin": "Retail trading applications from the middle of the 2010s. Robinhood's confetti animation on a completed trade ran until it was replaced in 2021.",
        "example_global": "The Financial Conduct Authority built its own trading application and ran more than 9,000 people through it in a randomised experiment published on 20 June 2024. Points and prize draws increased the number of trades by 12 per cent and the share of trades in risky investments by 6 per cent. The effects were larger for participants who answered one or fewer of three basic financial questions correctly, for women and for people aged 18 to 34.",
        "example_india": "Indian payment and trading applications use the same completion animations, including scratch cards issued after a transaction has gone through. None of the thirteen patterns named in 2023 is a reward attached to finishing a purchase, and SEBI has issued no rule on interface design.",
        "potency": {
            "status": "published",
            "summary": "Points and prize draws produced 12 per cent more trades and 6 per cent more risk taking against a control, in a randomised experiment with over 9,000 participants run by a regulator on an application it built itself.",
            "source": "Financial Conduct Authority, digital engagement practices research, 20 June 2024"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by firing a completion animation in one arm and not the other and recording the number and size of later purchases. Not built, and the strongest candidate for a third scenario.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "grey", "ref": "No instrument names it. MiFID II appropriateness testing asks whether a customer should be trading the product at all, not how the application behaves when they do."},
            "uk": {"status": "restricted", "ref": "Financial Conduct Authority Consumer Duty, in force from 31 July 2023, which requires services to be designed and tested so that customers can make effective, timely and properly informed decisions."},
            "us": {"status": "restricted", "ref": "Massachusetts Securities Division administrative complaint of 16 December 2020, settled in January 2024. No federal rule names it."}
        },
        "first_named": 2023,
        "note": "The United Kingdom is the only one of the four to have acted, and it acted through a duty rather than a prohibition. The Consumer Duty does not say what an application may not do. It says the firm must test whether what it does leaves the customer able to decide properly. That is the only instrument in this catalogue that asks a seller to measure its own interface rather than describe it.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "hm",
        "name": "H&M",
        "sector": "Fast fashion",
        "reach": "Around 4,000 stores worldwide. The first Indian store opened in Delhi in 2015.",
        "founded": 1947,
        "why_here": "The claim here is not about the product and not about the price. It is about the consequences of the purchase for somebody who is not in the room. That turns out to be the one kind of claim regulators have moved on quickly, and the reason why is the most useful thing in this file.",
        "layers": {
            "brand": "A sustainability line inside a fast fashion business, which lets the whole business be read through its best shelf.",
            "language": "Conscious. An adjective applied to a garment that describes a state of mind rather than a property of the cloth.",
            "pricing": "Unchanged. The sustainable line is priced like the rest, so the claim carries no cost signal and the buyer is not asked to trade anything off.",
            "structure": "A collection box at the door that takes old clothes and hands back a discount voucher against new ones.",
            "interface": "A green label on the hanger and a percentage on a care tag, with no figure on either that could be set against the garment hanging next to it.",
            "story": "Buying as the remedy for buying."
        },
        "findings": [
            {
                "tactic": "unverifiable-virtue",
                "grade": "regulator",
                "evidence": "The Norwegian Consumer Authority concluded in 2019 that H&M's marketing of the Conscious collection breached Norwegian marketing law. Its director was careful about the ground: the claims were misleading rather than false, because nothing said what made a particular garment more sustainable. Its deputy director named the missing number, that a buyer should know whether a garment is five per cent recycled material or sixty. In June 2022 the same authority warned H&M that using the Higg index as a sustainability score would easily be considered misleading.",
                "source": "Norwegian Consumer Authority, 2019 finding and June 2022 letter."
            },
            {
                "tactic": "unverifiable-virtue",
                "grade": "regulator",
                "evidence": "The Netherlands Authority for Consumers and Markets determined after an investigation that H&M used the claims Conscious and Conscious Choice without explaining what they meant. In August 2022, to avoid sanctions, H&M committed to changing product descriptions, removing the Conscious and Conscious Choice labels from its website, and donating 500,000 euros to an environmental cause.",
                "source": "Netherlands Authority for Consumers and Markets, investigation 2021, commitments August 2022."
            },
            {
                "tactic": "unverifiable-virtue",
                "grade": "court",
                "evidence": "In the United States the same claims produced nothing. Commodore v H&M Hennes and Mauritz was filed in New York in July 2022 on the ground that the labelling was designed to mislead consumers about environmental attributes. A nearly identical action filed in Missouri in November 2022 was dismissed, and in May 2023 H&M's counsel cited that dismissal in asking for the same outcome.",
                "source": "Commodore v H&M Hennes and Mauritz LP, New York, filed July 2022; Missouri action filed November 2022 and dismissed."
            },
            {
                "tactic": "unverifiable-virtue",
                "grade": "regulator",
                "evidence": "The law has now moved ahead of the cases. Directive (EU) 2024/825, adopted on 28 February 2024, bans generic environmental claims that are not supported by recognised excellent environmental performance, and became applicable on 27 September 2026. India issued greenwashing guidelines in October 2024 and the United Kingdom has enforced the Green Claims Code since 2021.",
                "source": "Directive (EU) 2024/825; CCPA greenwashing guidelines, October 2024; CMA Green Claims Code, September 2021."
            },
            {
                "tactic": "harm-offsetting",
                "grade": "observed",
                "evidence": "H&M has collected used garments in its stores since 2013 and issues a discount voucher for each bag handed in. The voucher is spent in the same shop, usually on the same visit. No regulator in any of the four jurisdictions has examined a take back scheme that pays in purchase credit.",
                "source": "H&M garment collecting programme, from 2013."
            }
        ],
        "cost": {
            "headline": "500,000 euros, and one word",
            "detail": "No fine anywhere. The Netherlands produced a commitment and a 500,000 euro donation offered to avoid sanctions. Norway produced a finding and a warning letter. The United States produced a dismissal. The word Conscious came off the website, and the clothes, the volumes and the collection box by the door stayed where they were."
        },
        "reading": "Compare this file with the edtech file. Four regulators in five years on a claim about the planet. Nobody, anywhere, in seventy six years on a claim about the buyer's own life. The harm is not obviously larger on the environmental side and the money certainly is not. What is different is that an environmental claim has a number hiding behind it. The Norwegian regulator said so in one sentence: a buyer should know whether a garment contains five per cent recycled material or sixty. That number exists, somebody holds it, and a regulator can demand it. A promise that a course will change a child's future has no equivalent figure, and no regulator has ever asked for one, because there is nothing to ask for. This is the clearest evidence in the catalogue for the second of the five routes. A claim is reachable when it is falsifiable, and falsifiability is a property of the sentence, not of the harm. Then look at what the enforcement produced. A word was removed from a website. The directive that became applicable eight days ago goes further than that and is the first instrument in this catalogue to ban a category of vocabulary rather than a specific false statement. Whether banning a word changes what is bought is an open question that this project cannot answer, and it is the single most interesting thing any of the four jurisdictions is currently doing."
    },
    {
        "id": "robinhood",
        "name": "Robinhood",
        "sector": "Retail brokerage",
        "reach": "31 million customers and 18 million funded accounts at the time of the 2021 settlement.",
        "founded": 2013,
        "why_here": "The only company in this catalogue whose regulator built a simulator. In June 2024 the Financial Conduct Authority constructed its own trading application, put more than 9,000 people through it and measured what the interface did to their behaviour. That is the method this project uses, run at a scale a school project cannot reach, and this is the place to say exactly what it found and exactly what it left out.",
        "layers": {
            "brand": "Access as the product. The name is the whole argument.",
            "language": "Commission free. Entirely true, and it names the one cost that was removed rather than the one that replaced it.",
            "pricing": "Zero on the statement. The revenue sits inside the execution price, which appears on no document the customer receives.",
            "structure": "Options approval for customers with no investment experience, which turns a savings application into a leveraged one.",
            "interface": "Confetti on a completed trade, scratch cards for free stock, push notifications, and a list of what is moving today.",
            "story": "Investing as participation rather than as saving. The market as something you are in, rather than something you are exposed to."
        },
        "findings": [
            {
                "tactic": "cost-inside-the-price",
                "grade": "regulator",
                "evidence": "The Securities and Exchange Commission found on 17 December 2020 that Robinhood had omitted that payment for order flow was its largest revenue source and had failed to satisfy best execution. It calculated that customer orders received about 34.1 million dollars less in price improvement than they would have at other brokers, after allowing for the commissions those customers had saved. The penalty was 65 million dollars.",
                "source": "SEC, In the Matter of Robinhood Financial LLC, Release 34-90694, 17 December 2020."
            },
            {
                "tactic": "outcome-free-celebration",
                "grade": "regulator",
                "evidence": "The Massachusetts Securities Division filed an administrative complaint on 16 December 2020 naming confetti animations on completed trades, digital scratch cards revealing free stock, push notifications, lists of popular stocks and a free stock offer. It found that 68 per cent of Massachusetts customers approved for options trading had limited or no investment experience. Robinhood paid 7.5 million dollars to settle in January 2024.",
                "source": "Massachusetts Securities Division complaint, 16 December 2020; settlement, January 2024."
            },
            {
                "tactic": "outcome-free-celebration",
                "grade": "audit",
                "evidence": "Not an investigation of Robinhood. The Financial Conduct Authority built its own trading application and randomised its features across more than 9,000 participants. Points and prize draws increased the number of trades by 12 per cent and the share of trades in risky investments by 6 per cent. Effects were larger for participants with low financial literacy, defined as one or fewer correct answers to three standard questions, and larger for women and for people aged 18 to 34.",
                "source": "Financial Conduct Authority, digital engagement practices research, published 20 June 2024."
            },
            {
                "tactic": "nagging",
                "grade": "audit",
                "evidence": "In the same experiment, push notifications increased the number of trades by 11 per cent and the share of trades in risky investments by 8 per cent. Flashing prices and trader leaderboards had their largest effect on participants with low financial literacy.",
                "source": "Financial Conduct Authority, digital engagement practices research, 20 June 2024."
            },
            {
                "tactic": "advertised-safeguard",
                "grade": "regulator",
                "evidence": "FINRA ordered 57 million dollars in fines and about 12.6 million in restitution on 30 June 2021, its largest financial penalty at the time. The findings included negligently misleading millions of customers about account balances and margin, approving thousands of customers for options trading who were not eligible under the firm's own screening, and failing to report thousands of customer complaints.",
                "source": "FINRA, Letter of Acceptance, Waiver and Consent, 30 June 2021."
            }
        ],
        "cost": {
            "headline": "Around 220 million dollars across six years, and the model is intact",
            "detail": "FINRA took 1.25 million dollars in 2019 on best execution. The SEC took 65 million in December 2020. FINRA took 69.6 million in June 2021. Massachusetts took 7.5 million in January 2024. In 2025 the SEC took a further 45 million and FINRA 29.75 million. Private order flow litigation settled for 2 million in December 2025. Payment for order flow itself remains lawful in the United States. It was prohibited across the European Union from 30 June 2026 and has been impermissible for United Kingdom firms since 2012."
        },
        "reading": "Three things, and the third is about this project rather than about Robinhood. First, a cost that cannot be seen anywhere. Thirty four point one million dollars of worse execution, net of every commission the customers saved. There is no screen in this catalogue on which that figure could have appeared, because it is not a charge, it is the gap between the price you got and the price that existed at the same moment somewhere else. Personalised pricing is described in this catalogue as the one method that cannot be caught by reading the screen carefully. This one cannot be caught by reading the statement either. It took subpoena power to produce the number. Second, the safeguard appears again, in a completely different industry. Options eligibility screening exists so that the wrong customers cannot trade options. FINRA found thousands approved who were not eligible under the firm's own rules, and Massachusetts found that 68 per cent of approved customers had limited or no experience. That is the same shape as a ticket limit that is announced and not enforced, and two industries is enough to call it a pattern rather than a coincidence. Third, the Financial Conduct Authority did in June 2024 what this project is doing. It built a trading application, randomised the features, ran 9,000 people through it and published the effect sizes. Push notifications, 11 per cent more trades. Points and prize draws, 12 per cent more trades and 6 per cent more risk. Larger effects on people who got one or fewer of three basic financial questions right. That is the best evidence in this entire catalogue that an interface feature changes what a person does, and it came from a regulator. It also marks the edge of what is known, precisely. The FCA measured what the features did. It did not ask those 9,000 people afterwards which features had acted on them, so there is still no published figure anywhere for how much of this a person can see while it is happening to them. That gap is the whole of this project, and it is now possible to state its size against the best study that exists rather than against nothing."
    },
]

add(TACTICS, COMPANIES)

# The FCA experiment gives the nagging entry a controlled effect size it did not have.
path = os.path.join(HERE, "tactics.json")
with open(path, encoding="utf-8") as f:
    d = json.load(f)
for t in d["tactics"]:
    if t["id"] == "nagging":
        t["potency"] = {
            "status": "published",
            "summary": "Push notifications increased the number of trades by 11 per cent and the share of trades in risky investments by 8 per cent against a control, in a randomised experiment with more than 9,000 participants run by a regulator on an application it built itself.",
            "source": "Financial Conduct Authority, digital engagement practices research, 20 June 2024"
        }
        print("patched nagging potency to published")
with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
    f.write("\n")
