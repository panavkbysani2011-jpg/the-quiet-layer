#!/usr/bin/env python3
"""Companies 54 and 55: Tesla, Delta Air Lines."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "name-as-claim",
        "name": "Name as claim",
        "layer": "brand",
        "year": 2016,
        "year_confidence": "documented",
        "mechanism": "The name is the advertisement. A capability is asserted in the one piece of text that appears on every screen, every invoice and in every conversation about the product, and the qualification travels separately.",
        "how": "The feature is given a name that states what it does. Documentation, terms and in-use warnings say something much narrower. The name is repeated thousands of times and the qualification once, and when the gap is challenged the seller points at the qualification.",
        "ancestor": "descriptor-softening",
        "ancestor_note": "Descriptor softening replaces a factual descriptor with a gentler word, so light means a cigarette with holes in the filter. This runs the other way and puts a claim where the descriptor was, so the name asserts a capability the product does not have.",
        "origin": "Tesla began selling a driver assistance option called Full Self-Driving in 2016, at a time when the software left the driver fully responsible for the vehicle and still does.",
        "example_global": "A Californian administrative law judge held on 16 December 2025 that the name Full Self-Driving Capability was actually, unambiguously false and counterfactual, and that a reasonable consumer would likely believe such a vehicle could travel safely without a driver's constant, undivided attention, a belief wrong both technologically and legally. Autopilot was not found unambiguously false, but the decision said its use followed a long but unlawful tradition of intentionally using ambiguity to mislead consumers while maintaining some deniability about the intended meaning.",
        "example_india": "No Indian instrument regulates what a feature may be called, beyond the general prohibition on misleading advertisements in the Consumer Protection Act 2019. Driver assistance systems are sold here under each manufacturer's own naming and the motor vehicle rules say nothing about it.",
        "potency": {
            "status": "observational",
            "summary": "The decision rested in part on surveys of people exposed to the marketing and what they believed the vehicle could do. Those surveys sit in an administrative record rather than in a published experiment, which is why this is recorded as observational rather than published.",
            "source": "California Department of Motor Vehicles, decision of 16 December 2025, cases 21-02188 and 21-02189"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by giving the same feature two names and asking participants what it does before telling them anything. It is the closest any unbuilt test here comes to what the Californian record already contains.",
        "law": {
            "india": {"status": "grey", "ref": "Consumer Protection Act 2019 section 2(28) reaches a misleading advertisement. Nothing addresses a product name as such."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Article 6(1)(b), misleading as to the main characteristics of a product."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4, misleading actions."},
            "us": {"status": "restricted", "ref": "California civil and vehicle code provisions on false advertising, applied by the Department of Motor Vehicles in its decision of 16 December 2025."}
        },
        "first_named": None,
        "note": "No rule in any of the four jurisdictions names a product name as a category of claim. The Californian decision used general false advertising powers, and the single most important line in it is that the agency's authority does not depend on evidence that any particular advertising actually deceived or harmed anybody. Almost every other instrument in this catalogue needs a harmed buyer before it can start.",
        "law_family": "consumer"
    },
    {
        "id": "unilateral-repricing",
        "name": "Unilateral repricing",
        "layer": "pricing",
        "year": 1981,
        "year_confidence": "documented",
        "mechanism": "The holder earns a balance under one set of rules and the issuer changes the rules afterwards. No rate was ever stated, so there is nothing to breach.",
        "how": "Points accrue at a published earning rate and are redeemed against a chart the issuer controls alone. The chart moves. Nothing in the terms promises a value, the balance is not money and is not owned, and the holder finds out the new price at the moment they try to spend.",
        "ancestor": "invented-price-rule",
        "ancestor_note": "An invented price rule hands the buyer a formula for what to spend, and the formula can be raised later. This hands them a currency instead, and raises the price of everything it buys at once, after they have already earned it.",
        "origin": "American Airlines launched the first modern frequent flyer programme in 1981. Every programme since has repriced its redemption chart repeatedly, and none has ever committed to a rate.",
        "example_global": "Delta announced on 13 September 2023 that status would depend on spending alone, raising the lowest tier threshold from 3,000 to 6,000 dollars, cutting lounge access for premium card holders from unlimited to as few as six visits a year, and ending the counting of flights and miles towards status. Its chief executive said two weeks later that the airline had probably gone too far, and on 18 October the lowest threshold was reduced to 5,000 dollars. Flights and miles still did not count, and spending requirements still rose.",
        "example_india": "Indian airline, bank and retail loyalty points work the same way and none of them publishes a committed redemption rate. The Reserve Bank's master direction on credit and debit cards requires the treatment of reward points to be disclosed in the terms, and says nothing about whether their value may be changed.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what a devaluation does to subsequent spending on a programme. The only observable response on record is a partial corporate reversal, which is a decision rather than a measurement.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism needs a balance accumulated over years before the repricing means anything.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "Nothing in any of the four jurisdictions requires a loyalty currency to carry a stated value, requires notice before that value changes, or treats an accrued balance as something the holder owns. Across forty five years and every programme ever launched, the whole of the protection available to somebody holding a million points is that the issuer would rather they did not leave.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "tesla",
        "name": "Tesla",
        "sector": "Motor vehicles",
        "reach": "The option described here has been sold since 2016. A federal safety investigation opened in October 2025 covers 2.88 million vehicles running the software.",
        "founded": 2003,
        "why_here": "A regulator established what a product name made people believe, using surveys of what people believed, and was told by the judge that it did not need to show anybody had been harmed. That is the closest any authority in this catalogue has come to doing what this project does.",
        "layers": {
            "brand": "The name is the claim. There is no separate advertising campaign to examine, because the campaign is printed on the order page as the name of the feature.",
            "language": "Full Self-Driving (Supervised). A claim and its own contradiction on one line, with the contradiction in brackets.",
            "pricing": "Thousands of dollars paid once, for a capability described in the present tense and delivered as a future.",
            "structure": "A level two driver assistance system sold against an expectation set much higher, with the driver remaining legally responsible throughout.",
            "interface": "A warning to keep hands on the wheel, inside a car whose feature is named for not needing one.",
            "story": "Arrival. The software is always nearly finished, which makes buying it an act of being early rather than an act of being wrong."
        },
        "findings": [
            {
                "tactic": "name-as-claim",
                "grade": "court",
                "evidence": "On 16 December 2025 a Californian administrative law judge held that the name Full Self-Driving Capability was actually, unambiguously false and counterfactual, and wrote that a reasonable consumer would likely believe such a vehicle could travel safely without a driver's constant, undivided attention, a belief wrong both as a technological matter and as a legal matter. The company had argued that no reasonable person could believe that Full Self-Driving actually means full self-driving.",
                "source": "California Department of Motor Vehicles, decision of 16 December 2025, adopting the proposed order of the administrative law judge."
            },
            {
                "tactic": "name-as-claim",
                "grade": "court",
                "evidence": "Autopilot was treated differently. It was not found unambiguously false, but the decision held that its use followed a long but unlawful tradition of intentionally using ambiguity to mislead consumers while maintaining some deniability about the intended meaning. The decision also cited marketing copy stating the system was designed to conduct short and long distance trips with no action required by the person in the driver's seat, and the suggestion that legal reasons were the only obstacle to full autonomy. The company said these were statements of future intent; the judge held the present tense showed otherwise.",
                "source": "California Department of Motor Vehicles, decision of 16 December 2025."
            },
            {
                "tactic": "name-as-claim",
                "grade": "court",
                "evidence": "The decision rested in part on surveys of people exposed to the marketing and what they concluded about whether the vehicle could drive itself. The judge also held that the agency's authority to regulate vehicle advertising does not depend on evidence that any particular advertising actually deceived or harmed any person, and that it may act affirmatively to prevent deceptive advertising.",
                "source": "California Department of Motor Vehicles, decision of 16 December 2025."
            },
            {
                "tactic": "name-as-claim",
                "grade": "regulator",
                "evidence": "The judge proposed thirty day suspensions of both the manufacturing and dealer licences. The agency permanently stayed the manufacturing suspension and gave the company sixty days to correct the use of the term, failing which the dealer licence suspension would take effect. The company said publicly that not one customer had come forward to say there was a problem and that sales in California would continue uninterrupted. In February 2026 the agency reported that the company had stopped using the term in Californian marketing, which avoided the suspension.",
                "source": "California Department of Motor Vehicles statements, December 2025 and February 2026."
            },
            {
                "tactic": "name-as-claim",
                "grade": "regulator",
                "evidence": "Safety regulators moved separately. The National Highway Traffic Safety Administration opened an investigation in October 2025 covering 2.88 million vehicles, following 58 reports of the software running red lights, drifting into the wrong lane and crashing at intersections, and stated that the system had induced vehicle behaviour that violated traffic safety laws.",
                "source": "National Highway Traffic Safety Administration, Office of Defects Investigation, October 2025."
            }
        ],
        "cost": {
            "headline": "No fine. One word",
            "detail": "The Californian proceeding produced no financial penalty. Accusations were filed in 2023, a hearing was held in July 2025, a decision issued on 16 December 2025, and in February 2026 the company removed one term from its Californian marketing to avoid a thirty day suspension of its dealer licence. The feature was unchanged. Separately, a Florida jury returned a verdict in August 2025 in a case arising from a fatal crash, with judgment entered in the region of 240 million dollars, now on appeal, and a consumer class limited to Californian buyers who paid separately for the option was certified in the same month."
        },
        "reading": "Three things in this file matter more than the company. The first is the survey. In fifty four previous entries no authority has established what a design made people believe by asking them and then deciding on that basis. Here the record contains surveys of people exposed to the marketing and their conclusions about what the car could do, and the decision turns on them. This project's entire output is a measurement of that type, and it can now point at a case where one was decisive rather than merely interesting. The second is the sentence about harm. The judge held that the agency's power to regulate vehicle advertising does not depend on evidence that any particular advertising actually deceived or harmed anybody. The company's public answer was that not one customer had come forward, which under this statute was beside the point. Set that against the 308 complaints about dark patterns received across the whole of India in twenty eight months. A regime that waits for complaints will see almost nothing, and this is the one instrument in the catalogue explicitly built not to wait. The third is a direct answer to another file. The company argued that no reasonable person could believe that Full Self-Driving means full self-driving. That is the puffery defence, made about a product name instead of a slogan, and it failed. Red Bull's wings survived because the claim had no truth value and nothing could test it. This one failed because the claim had a truth value and the surveys could."
    },
    {
        "id": "delta",
        "name": "Delta Air Lines",
        "sector": "Airlines",
        "reach": "One of the largest airlines in the world, with a loyalty programme counted in tens of millions of members.",
        "founded": 1925,
        "why_here": "The only case in this catalogue where public complaint alone changed a design. No regulator, no court, no penalty and no legal exposure. Hundreds of emails, five weeks, and a partial reversal.",
        "layers": {
            "brand": "Status. The product is a tier, and the tier is visible to other passengers at the moment of boarding.",
            "language": "Medallion qualifying dollars. A unit invented by the seller, denominated in money, that is not money.",
            "pricing": "A currency with no published value, earned at a rate the company sets and spent against a chart the company moves.",
            "structure": "A year long qualification cycle, so a decision to leave costs a status already earned and not yet used.",
            "interface": "A balance displayed to four figures, which makes it feel like an account rather than a promise.",
            "story": "Recognition. The frequent traveller is not a customer, they are somebody the airline knows."
        },
        "findings": [
            {
                "tactic": "unilateral-repricing",
                "grade": "observed",
                "evidence": "On 13 September 2023 the airline announced that status would be earned on spending alone, raising the threshold for the lowest tier from 3,000 to 6,000 dollars for the following year, ending the counting of flights and miles towards status, and cutting lounge access for holders of premium charge cards from unlimited to as few as six visits a year.",
                "source": "Delta SkyMiles programme announcement, 13 September 2023."
            },
            {
                "tactic": "unilateral-repricing",
                "grade": "documented",
                "evidence": "Speaking at the Rotary Club of Atlanta later that month, the chief executive said there was no question the airline had probably gone too far, that the team had wanted to rip the plaster off rather than keep nickel and diming every year, and that they had moved too fast. The audience booed when the subject was raised. On 18 October he wrote to members saying he had read hundreds of their emails, and the lowest threshold was reduced from 6,000 dollars to 5,000. Flights and miles still did not count and spending requirements still rose.",
                "source": "Remarks at the Rotary Club of Atlanta, September 2023; letter to SkyMiles members, 18 October 2023."
            },
            {
                "tactic": "unilateral-repricing",
                "grade": "observed",
                "evidence": "While the reversal was being announced the airline raised the price of awards originating in Mexico, which had been among the better remaining values in the programme. The chief executive had already said that over the next several years there would be further changes to qualification and to how a mile is awarded.",
                "source": "Programme award chart changes, September and October 2023; chief executive statements, 2023."
            },
            {
                "tactic": "virtual-currency",
                "grade": "observed",
                "evidence": "There is no published redemption rate. A mile has no stated value in the programme terms, which is what allows the chart to be repriced without any term being broken.",
                "source": "SkyMiles programme terms, observed 2026."
            }
        ],
        "cost": {
            "headline": "Nothing. There was never any legal exposure",
            "detail": "No regulator examined any of this and none could have. A loyalty balance is not money, carries no stated value, and is governed by terms that reserve the right to change it. The only cost was the reversal, and the reversal was voluntary."
        },
        "reading": "This catalogue has spent fifty five files establishing that complaints are a poor instrument. India's national helpline received 308 complaints about dark patterns across twenty eight months, against 75,117 in a single month about unwanted telephone charges in 2013. Here, hundreds of emails moved a company with annual revenues in the tens of billions, in five weeks, with no regulator anywhere near it. The difference is worth stating precisely, because it is the conditions rather than the anger that did the work. A loyalty programme maintains a register of its most engaged customers, their spending, their contact details and a direct email channel the company itself built. The people affected were identifiable, reachable, already organised into forums, individually valuable, and all received the same announcement on the same day. Almost nothing else in this catalogue has even two of those properties. Somebody who pays 1,198 rupees more than they needed to on a flight booking does not know it happened, has nobody to compare notes with, and is on no list. Complaint works where the harmed group is a mailing list. Then look at what was reversed. The threshold went from 6,000 dollars to 5,000 and stayed well above the 3,000 it had been. Flights and miles still did not count. The chief executive did not say the change was wrong, he said it was too fast, and he had already announced that further changes to qualification and to how a mile is awarded would follow over several years. The complaint changed the speed and left the direction alone, which is the honest version of what consumer pressure achieved here and is worth setting against the assumption that visibility is the same thing as a remedy."
    },
]

add(TACTICS, COMPANIES)
