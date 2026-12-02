#!/usr/bin/env python3
"""Companies 32 and 33: Duolingo, Herbalife."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "streak-maintenance",
        "name": "Streak maintenance",
        "layer": "story",
        "year": 2011,
        "year_confidence": "approximate",
        "mechanism": "Loss aversion applied to a number the product invented. The user is not protecting progress, they are protecting a count of attendance.",
        "how": "A counter rises by one on every day the user acts and returns to zero if a day is missed. The longer it runs the more a single missed evening costs, so the price of stopping climbs every day while the product itself stays exactly the same.",
        "ancestor": "quantified-validation",
        "ancestor_note": "Quantified validation turns approval into a number that goes up. This turns absence into a number that goes to zero. A thing that can be destroyed is defended harder than a thing that can be accumulated.",
        "origin": "Duolingo from its launch in 2011. Snapchat applied the same counter to a friendship rather than to a habit from 2015.",
        "example_global": "Duolingo reported that one change allowing a single lesson to extend a streak produced a 3.3 per cent relative increase in day 14 retention, a 1 per cent increase in daily active learners and a 10.5 per cent increase in the share of daily learners holding a streak after twenty days. In June 2026 a one off revival offer let 15.4 million learners restore a lapsed streak, nearly eight million of whom had no active streak before it.",
        "example_india": "Indian payment, fitness, education and news applications all run streak counters and several attach a coupon or cash reward to holding one. Nothing in the 2023 guidelines, the Consumer Protection Act 2019 or the E-Commerce Rules 2020 mentions a counter.",
        "potency": {
            "status": "observational",
            "summary": "The only figures that exist were produced and published by the company using the mechanic. There is no independent randomised measurement of a streak counter, for any product, in any country.",
            "source": "Duolingo published experiment results and quarterly reporting, 2024 to 2026"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism needs consecutive days, and a three day version would measure the start of the curve rather than the effect.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "The most widely copied retention mechanic of the last fifteen years, and every published effect size belongs to a company selling the product it is attached to. That is not a gap in this catalogue, it is a gap in the literature, and it is the clearest argument here for why an independent measurement, even a small one, is worth more than another company blog post.",
        "law_family": "consumer"
    },
    {
        "id": "character-disappointment",
        "name": "Character disappointment",
        "layer": "story",
        "year": 2018,
        "year_confidence": "approximate",
        "mechanism": "A fictional character is given a stake in the user's behaviour, so lapsing becomes a failure inside a relationship rather than an abandoned task.",
        "how": "The reminder makes no offer and states no benefit. It reports how the character feels about the absence. A product that cannot be let down is replaced by one that can, and the user supplies the obligation without being asked for it.",
        "ancestor": "confirm-shaming",
        "ancestor_note": "Confirm shaming makes the user click a sentence that insults them, once, at the moment they decline. This runs continuously and requires the user to say nothing at all, because the character does the saying.",
        "origin": "Duolingo's notification persona, which became a public joke about being guilt tripped by an owl and was then adopted deliberately as a brand position.",
        "example_global": "The notification does not say that a lesson is available. It says the character has noticed the user is not there. The company has since built marketing campaigns around the joke, which converts the complaint into distribution.",
        "example_india": "Indian applications in fitness, savings and education use the same device with a mascot or a coach figure. The 2023 definition of confirm shaming covers creating a sense of guilt in order to nudge a user, and on its face reaches this. It has never been applied to a notification.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size. Confirm shaming at the point of decline has one, at 22.1 per cent against a 17.3 per cent control, and nobody has tested the continuous form.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session by having a character respond to a declined add on rather than a neutral dialogue, and recording acceptance. A direct extension of the confirm shaming arm already built into the flight scenario.",
        "law": {
            "india": {"status": "grey", "ref": "The 2023 guidelines define confirm shaming as creating a sense of fear, shame, ridicule or guilt to nudge a user. The words reach this and have never been applied to it."},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "The reverse of most entries here. Usually a practice runs for decades before any rule describes it. This one is already inside the words of an existing Indian definition, and nobody has made the argument.",
        "law_family": "consumer"
    },
    {
        "id": "recruitment-as-purchase",
        "name": "Recruitment as purchase",
        "layer": "structure",
        "year": 1959,
        "year_confidence": "approximate",
        "mechanism": "The buyer purchases the right to sell. The company's sale is complete at that moment and everything after it belongs to the buyer.",
        "how": "Stock and a starter package are bought up front. Rewards are weighted towards introducing new sellers rather than towards selling to anybody outside the structure, so the people who do best are the ones who recruit the people who will do worst.",
        "ancestor": "unverifiable-outcome",
        "ancestor_note": "An unverifiable outcome promises a buyer a future they will never go back and check. This sells them the work of producing that future, and then sells the same future again to everybody they bring in.",
        "origin": "Amway from 1959, whose compensation structure the Federal Trade Commission examined and largely permitted in 1979, setting the industry standard for the next thirty seven years.",
        "example_global": "The FTC's 2016 complaint against Herbalife said that the overwhelming majority of distributors who pursue the business opportunity make little or no money and a substantial percentage lose money, and that rewarding people for buying stock and recruiting rather than for responding to consumer demand was itself an unfair practice. More than half of those the company designated sales leaders earned on average less than 300 dollars in 2014.",
        "example_india": "The Prize Chits and Money Circulation Schemes (Banning) Act 1978 prohibits schemes whose returns come from enrolment rather than sales, and the Consumer Protection (Direct Selling) Rules 2021 make the direct selling entity responsible for its sellers and prohibit pyramid structures outright.",
        "potency": {
            "status": "observational",
            "summary": "A regulator's own summary of the outcome: it is virtually impossible to make money selling the products. More than half of the designated sales leaders averaged under 300 dollars in a year.",
            "source": "Federal Trade Commission v Herbalife International of America, Central District of California, July 2016"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism is a compensation plan operating over months on a person who has already paid.",
        "law": {
            "india": {"status": "banned", "ref": "Prize Chits and Money Circulation Schemes (Banning) Act 1978 and the Consumer Protection (Direct Selling) Rules 2021."},
            "eu": {"status": "banned", "ref": "Directive 2005/29/EC Annex I point 14, pyramid promotional schemes where compensation derives primarily from introducing other consumers rather than from selling products."},
            "uk": {"status": "banned", "ref": "Trading Schemes Act 1996 and the banned practices carried into the Digital Markets, Competition and Consumers Act 2024."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Act section 5. There is no statutory definition; the boundary comes from the 1979 Amway decision and was moved by the 2016 Herbalife order."}
        },
        "first_named": 1978,
        "note": "The earliest instrument naming this in any of the four jurisdictions is Indian, from 1978, decades before the European and British versions. The United States still has no statutory definition and works from a 1979 administrative decision about Amway, which is why the 2016 order had to restructure a compensation formula instead of applying a prohibition.",
        "law_family": "consumer"
    },
    {
        "id": "survivorship-display",
        "name": "Survivorship display",
        "layer": "story",
        "year": 1950,
        "year_confidence": "approximate",
        "mechanism": "Survivorship bias, sold. Every person shown is real and the denominator is absent, so a true set of facts produces a false rate.",
        "how": "The outcomes of the people who succeeded are displayed. No claim is made about how likely the outcome is, because none has to be. The buyer works out the rate themselves, from the only sample in front of them.",
        "ancestor": "idealised-imagery",
        "ancestor_note": "Idealised imagery shows a product in a condition it will never be in. This shows the buyer in a condition they will never be in, using a photograph of somebody who genuinely is.",
        "origin": "Testimonial advertising, in the form where everybody pictured is real and the number who tried and failed is not stated. Abraham Wald described the underlying error in 1943, analysing damage on aircraft that returned from missions and pointing out that the sample excluded the ones that did not.",
        "example_global": "The FTC's complaint describes videos and brochures showing mansions, cars and boats and telling people they could leave their jobs. The houses were real. More than half of the company's designated sales leaders earned on average less than 300 dollars in 2014.",
        "example_india": "Coaching institutes advertise on hoardings showing the faces of successful candidates. The Central Consumer Protection Authority issued guidelines for the coaching sector in November 2024 requiring that where a successful candidate is shown, the course that candidate actually took is disclosed, and prohibiting success rate claims that cannot be substantiated.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what removing the denominator does to a purchase. The error has had a name and a documented origin since 1943 and no commercial experiment has been run on it.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by showing the same set of real outcomes with and without the number of people who did not reach them, and recording the purchase. One screen, and the cheapest unbuilt test in the catalogue.",
        "law": {
            "india": {"status": "restricted", "ref": "CCPA guidelines for the prevention of misleading advertisement in the coaching sector, November 2024, and the Guidelines for Prevention of Misleading Advertisements and Endorsements 2022."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Article 6(1)(b), misleading as to the results to be expected from use of the product."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4, misleading actions."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Endorsement Guides, 16 CFR Part 255, first issued in 1980, which require a testimonial to reflect generally expected results or to disclose what those are."}
        },
        "first_named": 1980,
        "note": "India has moved furthest on this, and it moved in the sector where a family has most at stake. The coaching guidelines of November 2024 ask for the denominator. The instruments in the other three jurisdictions ask for a qualifying sentence, which is a different thing: a qualification can be read past, and a number cannot.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "duolingo",
        "name": "Duolingo",
        "sector": "Language learning",
        "reach": "58.7 million daily active users and 140.6 million monthly active users reported for the second quarter of 2026, with 12.7 million paid subscribers.",
        "founded": 2011,
        "why_here": "Story and ritual is the one layer of six that no rule in any of the four jurisdictions has reached, and this is the purest version of it running on a screen. The central mechanism is a number that measures nothing about what the user knows and everything about whether they turned up.",
        "layers": {
            "brand": "A free product that is also a virtue. Using it is something people tell other people about, which no other application in this catalogue can say.",
            "language": "Streak, league, quest, XP. The vocabulary of a game attached to an activity that is not one.",
            "pricing": "Free, with the paid tier removing frictions the free tier introduced. Mistakes consume hearts, and hearts return with money or with waiting.",
            "structure": "The day as the unit. Miss one and the counter returns to zero, which prices a single missed evening at the whole of the accumulated history.",
            "interface": "A flame with a number beside it, on the home screen and on the lock screen widget, so the count is visible without opening anything.",
            "story": "An owl that is disappointed in you."
        },
        "findings": [
            {
                "tactic": "streak-maintenance",
                "grade": "documented",
                "evidence": "The company reported that a single change, allowing one lesson to extend a streak, produced a 3.3 per cent relative increase in day 14 retention, a 1 per cent increase in daily active learners, and a 10.5 per cent increase in the share of daily learners holding a streak after twenty days. At the scale reported for 2026, a one per cent gain in daily active learners is roughly 590,000 people.",
                "source": "Duolingo published experiment results and quarterly reporting, 2024 to 2026."
            },
            {
                "tactic": "streak-maintenance",
                "grade": "documented",
                "evidence": "In June 2026 the company ran a one off revival event allowing lapsed learners to restore their longest ever streak by completing three lessons. It reported that 15.4 million learners restored a streak and that nearly eight million of them had no active streak before the offer. Nothing about the product changed. What was offered was the recovery of a number.",
                "source": "Duolingo reporting, 2026."
            },
            {
                "tactic": "character-disappointment",
                "grade": "observed",
                "evidence": "Reminder notifications are written in the voice of the mascot and report how it feels about the user's absence rather than describing a lesson. The company has built public marketing around the joke that users feel guilt tripped by an owl, which turns the complaint into distribution.",
                "source": "Duolingo notifications and public marketing, observed 2026."
            },
            {
                "tactic": "virtual-currency",
                "grade": "observed",
                "evidence": "Errors consume hearts and hearts are restored by waiting, by paying, or by subscribing. Gems are earned at one rate and spent at another the company sets, so the cost of a mistake is never expressed in money.",
                "source": "Duolingo product, observed 2026."
            },
            {
                "tactic": "quantified-validation",
                "grade": "observed",
                "evidence": "Learners are placed in weekly leagues against a cohort of strangers and are promoted or demoted on points earned. The ranking is against other people rather than against the language.",
                "source": "Duolingo product, observed 2026."
            }
        ],
        "cost": {
            "headline": "Nothing, in any jurisdiction, ever",
            "detail": "No regulator in India, the European Union, the United Kingdom or the United States has examined a streak counter, a league table or a mascot that expresses disappointment. The Digital Services Act prohibition on manipulative interfaces applies to very large online platforms, which this is not. India's 2023 guidelines name thirteen patterns and none of them is any of these."
        },
        "reading": "The problem with this file is the evidence, and the problem is the finding. Every number above was produced and published by the company whose product it describes. There is no independent, randomised, peer reviewed measurement of what a streak counter does, for any product, in any country, despite the mechanic appearing in almost every consumer application built in the last decade. The Financial Conduct Authority built a trading application and ran nine thousand people through it to measure push notifications and prize draws. Nobody has done the equivalent for a streak. Second, the revival number is worth sitting with. Eight million people who had stopped using a product came back to it because they were offered the chance to recover a number that has no value outside the application and no relationship to how much of the language they know. If a single figure demonstrates that the counter rather than the learning is the product, that is it. Third, compare this file with Meta. The methods in that file are infinite scroll and the removal of stopping cues, and 41 states and the District of Columbia sued over them, and the case settled in 2026 for up to 18 billion dollars. A streak is a stronger commitment device than infinite scroll, aimed at the same age group, and attached to a product almost every parent approves of. The approval is doing the work. That is the real distinction the law is tracking here, and it is not the distinction the law says it is tracking."
    },
    {
        "id": "herbalife",
        "name": "Herbalife",
        "sector": "Nutrition and direct selling",
        "reach": "Revenue of 4.47 billion dollars in 2015, with the United States about 20 per cent of operations. Nearly 350,000 people received refunds under the 2016 settlement.",
        "founded": 1980,
        "why_here": "In every other file the buyer buys a product. Here the buyer buys the right to sell the product, so the customer and the sales force are the same person. The Federal Trade Commission's own summary of the outcome is the plainest sentence any regulator has produced in this catalogue.",
        "layers": {
            "brand": "A business opportunity rather than a supplement. What is being offered is the company's prospects, sold to the buyer.",
            "language": "Member, distributor, sales leader. Job titles conferred on customers.",
            "pricing": "Stock bought up front. The company's sale is complete the moment the distributor pays, whatever happens afterwards.",
            "structure": "Rewards weighted towards recruiting rather than selling, so the people who do best are the ones who bring in the people who will do worst.",
            "interface": "Meetings, group chats and a personal upline who is also a beneficiary of the decision being discussed.",
            "story": "Mansions, cars and boats in a brochure, every one of them belonging to somebody real."
        },
        "findings": [
            {
                "tactic": "recruitment-as-purchase",
                "grade": "court",
                "evidence": "The FTC's complaint of 15 July 2016 stated that the overwhelming majority of distributors who pursue the business opportunity make little or no money and a substantial percentage lose money, and charged that rewarding distributors for buying stock and recruiting others, rather than in response to actual consumer demand, was itself an unfair practice under the FTC Act. The agency's public summary was that it is virtually impossible to make money selling Herbalife products.",
                "source": "FTC v Herbalife International of America Inc, Central District of California, complaint and stipulated order, 15 July 2016."
            },
            {
                "tactic": "survivorship-display",
                "grade": "court",
                "evidence": "The complaint describes videos and brochures showing mansions, cars and boats, telling recruits they could leave their jobs. More than half of the people the company designated sales leaders earned on average less than 300 dollars in 2014.",
                "source": "FTC v Herbalife International of America Inc, complaint, 15 July 2016."
            },
            {
                "tactic": "recruitment-as-purchase",
                "grade": "regulator",
                "evidence": "The order restructured the compensation formula rather than prohibiting the model. At least two thirds of rewards must be tied to verified retail sales, at least 80 per cent of sales must be to genuine end users or compensation is reduced, no more than one third of rewards may come from recruitment, distributors must supply receipts, and buyers wanting a discount are separated from participants wanting a business. An independent compliance monitor was appointed.",
                "source": "FTC stipulated order, July 2016, and FTC compliance materials."
            },
            {
                "tactic": "recruitment-as-purchase",
                "grade": "court",
                "evidence": "The agency declined to use the word pyramid and said so. Its chairwoman stated that the commission's focus was not on a particular label. Herbalife's shares rose about 10 per cent on the day and its chief executive said the settlement was an acknowledgement that the business model was sound.",
                "source": "FTC press conference and company statement, 15 July 2016."
            },
            {
                "tactic": "survivorship-display",
                "grade": "regulator",
                "evidence": "India reached the same display in a different industry. The CCPA's coaching sector guidelines of November 2024 require that where a successful candidate is advertised, the course that candidate actually took is disclosed, and prohibit success rate claims that cannot be substantiated. The requirement is for the denominator rather than for a disclaimer.",
                "source": "Central Consumer Protection Authority, guidelines for prevention of misleading advertisement in the coaching sector, November 2024."
            }
        ],
        "cost": {
            "headline": "200 million dollars, and the share price rose 10 per cent",
            "detail": "Two hundred million dollars in consumer redress, of which nearly 194.3 million was paid in two rounds from January 2017 and May 2019, with a further 4.2 million distributed later. Three million dollars to the Illinois attorney general. Twenty million dollars to the Securities and Exchange Commission in September 2019 over statements about the company's China operations, neither admitted nor denied. The settlement covered only United States sales, around a fifth of the business."
        },
        "reading": "Keep the FTC's own sentence: it is virtually impossible to make money selling Herbalife products. A regulator stating the outcome of a transaction that plainly happens almost nowhere else in this catalogue. Then watch what it could and could not do with it. It rewrote a compensation formula, required retail sales to be verified, and installed a monitor. It declined to use the word pyramid, said out loud that the label was not its focus, and the share price went up ten per cent while the chief executive described the result as confirmation that the model was sound. The restructuring was real and the framing was won by the company on the same afternoon. What makes this file different from every other one is that the customer and the sales force are the same person. The company's revenue is complete when the distributor pays for stock. Everything after that is the distributor's problem, and the most effective move available to a distributor holding stock they cannot sell is to find another distributor. That is not a persuasion method aimed at a buyer, it is a persuasion method that converts the buyer into the next seller, and no screen in this catalogue does anything comparable. Last, the brochure. The mansions were real, the cars were real and the boats were real, and nothing printed in them was false. What was removed was the number of people who tried. Abraham Wald worked out the shape of that error in 1943 looking at the bullet holes in aircraft that came back, and it remains the cheapest persuasion method available because it requires no claim at all. The Indian version of it is on a hoarding outside a coaching centre in every city in the country, and India is the only one of the four jurisdictions whose rule asks for the denominator rather than for a disclaimer."
    },
]

add(TACTICS, COMPANIES)
