#!/usr/bin/env python3
"""Companies 62 and 63: the credit bureaus, Indian life insurance."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "substitute-metric",
        "name": "Substitute metric",
        "layer": "language",
        "year": 2002,
        "year_confidence": "approximate",
        "mechanism": "The seller produces a number about the buyer, sells it to the buyer as the number that governs their life, and it is a different number. The buyer cannot check, because the one that matters is shown to somebody else.",
        "how": "A measurement is built on the seller's own model and marketed with the definite article: your score. A disclaimer somewhere records that lenders may use a different one. The headline says the opposite, and the buyer has no access to the figure a lender actually sees.",
        "ancestor": "invented-condition",
        "ancestor_note": "An invented condition names a problem the buyer did not know they had and sells the cure. This names a number the buyer did not know they had, sells them a monthly look at it, and the number is not the one that decides anything.",
        "origin": "Consumer credit monitoring products in the United States from the early 2000s, after free annual reports became a statutory entitlement and the bureaus built paid products around them.",
        "example_global": "The Consumer Financial Protection Bureau ordered TransUnion and Equifax to pay 23.1 million dollars on 3 January 2017, comprising 17.6 million in restitution and 5.5 million in penalties, for falsely representing that the scores they sold to consumers were the ones lenders typically use. Experian was fined a further 3 million dollars on 23 March 2017 over its own educational score, with the regulator noting significant differences in some cases between that score and the ones lenders actually use. None of the three acknowledged wrongdoing.",
        "example_india": "Credit scores here are issued by bureaus under the Credit Information Companies (Regulation) Act 2005, and the Reserve Bank requires one free full credit report a year. The same gap exists between the score a person is shown and the model a particular lender applies, and no Indian instrument addresses it.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what being shown a substitute number does to a borrowing decision. The regulator established that the numbers differed, in some cases significantly, and measured nothing about what buyers did with them.",
            "source": "Consumer Financial Protection Bureau consent orders, January and March 2017"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by showing participants a score described as the one lenders use and the same score described as educational, and recording what they then believe and are willing to pay for.",
        "law": {
            "india": {"status": "restricted", "ref": "Credit Information Companies (Regulation) Act 2005 and Reserve Bank directions on free annual access to a full credit report."},
            "eu": {"status": "restricted", "ref": "Regulation 2016/679 Article 15, right of access, and Article 22 on decisions based solely on automated processing."},
            "uk": {"status": "restricted", "ref": "UK General Data Protection Regulation access rights, and Financial Conduct Authority rules on financial promotions."},
            "us": {"status": "restricted", "ref": "Dodd-Frank Act prohibition on deceptive acts and practices and the Fair Credit Reporting Act, applied in the 2017 consent orders."}
        },
        "first_named": None,
        "note": "No rule in any of the four jurisdictions names this. The American orders were brought under a general prohibition on deception, and what they found was not that the disclaimers were missing but that they were not prominent enough against a headline saying the opposite. That is the disclosure problem in its purest form: a true qualification placed underneath a false impression.",
        "law_family": "consumer"
    },
    {
        "id": "front-loaded-charges",
        "name": "Front loaded charges",
        "layer": "pricing",
        "year": 1990,
        "year_confidence": "approximate",
        "mechanism": "The cost of a twenty year contract is recovered in its first year or two. A buyer who leaves early has paid for all of it and received almost none of it, and the business works even though most buyers leave.",
        "how": "Commission and expenses are concentrated at the start. Nothing is concealed and no fee is charged on the way out. The surrender value is simply low, because the money has already gone, and for a long time in some markets it was nothing at all.",
        "ancestor": "deferred-pain",
        "ancestor_note": "Deferred pain moves the payment after the purchase so that paying and buying are never felt together. This moves the whole cost of a long contract into its opening years, so the buyer who leaves has already paid for the part they will never use.",
        "origin": "Regular premium savings and endowment policies sold through agents, where first year commission is a large multiple of later years.",
        "example_global": "Persistency is the standard measure and it is published. Across Indian life insurers in the financial year 2024 to 2025, the share of policies still in force after one year ranged from 59.68 to 83.22 per cent, and after five years from 22.20 to 58.80 per cent. For the weakest insurer on that measure, 78 of every hundred policies were gone by the fifth year.",
        "example_india": "Until 1 October 2024 a policyholder who stopped after a single year received nothing, because a guaranteed surrender value required two consecutive years of premiums. The IRDAI master circular of 12 June 2024 requires a special surrender value to be payable once one full year's premium has been received, and to be at least the present value of the paid up sum assured and vested benefits.",
        "potency": {
            "status": "observational",
            "summary": "Persistency figures from regulatory returns, covering every insurer. They establish how many buyers leave and when. They do not establish why, and officials attribute the exits to a mixture of mis-selling and household financial stress.",
            "source": "IRDAI persistency data for 2024 to 2025, cited in a Ministry of Finance reply to Parliament"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism only becomes visible at an exit years after the sale.",
        "law": {
            "india": {"status": "restricted", "ref": "IRDAI master circular on life insurance products of 12 June 2024, in force 1 October 2024, requiring a special surrender value from the end of the first policy year at no less than the present value of paid up benefits."},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2016/97 demands and needs testing and the packaged retail investment products regulation, which requires costs over time to be disclosed."},
            "uk": {"status": "restricted", "ref": "Financial Conduct Authority product governance and fair value rules under the Consumer Duty."},
            "us": {"status": "restricted", "ref": "State insurance regulation, with non forfeiture laws requiring minimum surrender values after a stated period."}
        },
        "first_named": 2024,
        "note": "India did not answer this with a disclosure. It changed the exit price by formula, requiring a surrender value from the end of the first year set against the present value of paid up benefits. That is the fourth Indian instrument in this catalogue to regulate a number rather than a sentence, after the consent gateway for telecom charges, the ceiling price for stents and the list of diseases in the 1954 advertising Act.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "bureaus",
        "name": "TransUnion, Equifax and Experian",
        "sector": "Credit reporting",
        "reach": "The three largest credit reporting companies in the United States. The scores at issue were sold directly to the people they describe.",
        "founded": 1968,
        "why_here": "Everywhere else in this catalogue a seller makes a claim about a product. Here the seller makes a claim about the buyer, using a number the seller built, which the buyer has no way of checking because the number that counts is shown to somebody else.",
        "layers": {
            "brand": "The file. The company's authority comes from holding a record about the buyer that the buyer cannot see without asking for it.",
            "language": "Your credit score. A possessive pronoun attached to a number the buyer does not own, did not request and cannot correct.",
            "pricing": "Free, or one dollar, converting to sixteen dollars a month or more unless cancelled inside a trial of seven or thirty days.",
            "structure": "An educational score, computed on the company's own model, sold to the person it describes, while lenders use a different one.",
            "interface": "Three digits and a colour band, carrying all the authority of a measurement and none of the relevance.",
            "story": "Responsibility, made countable. A vague anxiety becomes a figure that can go up, and the subscription is sold to watch it."
        },
        "findings": [
            {
                "tactic": "substitute-metric",
                "grade": "regulator",
                "evidence": "The Consumer Financial Protection Bureau ordered TransUnion and Equifax on 3 January 2017 to pay 23.1 million dollars, being 17.6 million in restitution and 5.5 million in penalties, for falsely representing that the scores they marketed and sold were the same ones lenders typically use. TransUnion sold scores based on a model marketed to lenders but not typically used by them for credit decisions, and Equifax sold its own educational score. The conduct ran from July 2011 in TransUnion's case and from July 2011 to March 2014 in Equifax's. Neither acknowledged wrongdoing.",
                "source": "Consumer Financial Protection Bureau consent orders, 3 January 2017."
            },
            {
                "tactic": "substitute-metric",
                "grade": "regulator",
                "evidence": "Experian was fined 3 million dollars on 23 March 2017 for the same misrepresentation about its own educational score, in conduct running from at least 2012 to 2014. The regulator found that in some cases there were significant differences between the score sold to the consumer and the scores lenders actually use, so the figure presented an inaccurate picture of how creditworthiness was being assessed. The company said it did not believe its practices were illegal.",
                "source": "Consumer Financial Protection Bureau consent order, 23 March 2017."
            },
            {
                "tactic": "substitute-metric",
                "grade": "regulator",
                "evidence": "One advertisement cited by the regulator told consumers that banks and lenders would most likely check their credit, and that they should make sure they saw what the lenders see. Disclaimers noting that lenders might use a different score did exist on the companies' websites. The finding was not that they were absent but that they were not prominent enough.",
                "source": "Consumer Financial Protection Bureau consent orders, January 2017."
            },
            {
                "tactic": "subscription-trap",
                "grade": "regulator",
                "evidence": "The scores were offered as free or as one dollar through trials of seven or thirty days which converted automatically into recurring credit monitoring subscriptions costing sixteen dollars a month or more unless cancelled. The orders require express informed consent before enrolling anybody in a recurring charge, and an easy way to cancel and stop billing.",
                "source": "Consumer Financial Protection Bureau consent orders, January and March 2017."
            },
            {
                "tactic": "forced-action",
                "grade": "regulator",
                "evidence": "Two of the three required consumers to view the company's advertisements before they could obtain the free annual credit report the Fair Credit Reporting Act entitles them to. Experian did so until March 2014.",
                "source": "Consumer Financial Protection Bureau consent orders, January and March 2017."
            }
        ],
        "cost": {
            "headline": "26.1 million dollars across three companies, and no admission from any of them",
            "detail": "Twenty three point one million from TransUnion and Equifax in January 2017 and three million from Experian in March, covering conduct running from 2011. All three said they believed their marketing complied with the law. Each was required to describe the usefulness of its scores truthfully, obtain express consent for recurring charges and provide an easy route to cancel."
        },
        "reading": "The inversion is the point. In every other file here a company makes a claim about something it is selling. In this one it makes a claim about the person buying, using a number it produced itself, and sells that person a monthly look at it. The buyer cannot verify anything, because the number that decides whether they get a mortgage is shown to the lender and not to them, and the regulator found the two can differ significantly. Second, the disclaimers existed. Both companies had them on their websites, and the finding was not that the qualification was missing but that it was not prominent enough against a headline saying the opposite. That is the disclosure remedy failing in the cleanest possible way: everything true was written down somewhere, and the impression the page created was still wrong. Third, the most accurate sentence in the file came from the industry. The company behind one of the scoring models said that no single model can represent the lending market, and that a consumer should be told clearly that the score they are being shown is unlikely to be the one used in any given decision. That is correct, it was said by a party with every reason not to say it, and it describes a product that cannot do the thing it is sold to do. Fourth, the money. Twenty six point one million dollars across three companies for six years of conduct, in a market where the subscription cost sixteen dollars a month, and nobody admitted anything."
    },
    {
        "id": "indian-life-insurance",
        "name": "Indian life insurance",
        "sector": "Life insurance",
        "reach": "Industry wide. The sixth entry here that is a practice rather than a company, because the figures are regulatory returns covering every life insurer in India.",
        "founded": 1956,
        "why_here": "Two numbers. Between seventeen and forty of every hundred policies sold do not survive their first year, and by the fifth year only twenty two to fifty nine of every hundred are still in force. Until October 2024 a buyer who left after a single year received nothing at all.",
        "layers": {
            "brand": "Security for the family, sold by an agent who is usually already known to the household.",
            "language": "Plan, rather than product. A word describing the buyer's intentions rather than the thing being bought.",
            "pricing": "The cost of a twenty year contract recovered in its first years, so an early exit returns little and, until recently, returned nothing.",
            "structure": "Commission concentrated in the first policy year, which pays the seller long before anybody knows whether the buyer will stay.",
            "interface": "A document of many pages, and since October 2024 a compulsory plain language Customer Information Sheet alongside it.",
            "story": "Duty. The policy is bought for somebody else, which is why the question of whether it suits the buyer is so rarely asked out loud."
        },
        "findings": [
            {
                "tactic": "front-loaded-charges",
                "grade": "regulator",
                "evidence": "IRDAI persistency data for the financial year 2024 to 2025, given to Parliament in a written reply, shows thirteenth month persistency across life insurers ranging from 59.68 to 83.22 per cent and sixty first month persistency ranging from 22.20 to 58.80 per cent. In other words, between about sixty and eighty three of every hundred policies were renewed after one year, and only about twenty two to fifty nine of every hundred were still in force after five.",
                "source": "Ministry of Finance written reply citing IRDAI data for 2024 to 2025."
            },
            {
                "tactic": "front-loaded-charges",
                "grade": "regulator",
                "evidence": "Until 1 October 2024 a policyholder who stopped paying after one year received nothing, because a guaranteed surrender value required two consecutive years of premiums. The IRDAI master circular of 12 June 2024 requires a special surrender value to become payable once one full year's premium has been received, and requires it to be at least the present value of the paid up sum assured and of accrued and vested benefits.",
                "source": "IRDAI master circular on life insurance products, 12 June 2024, effective 1 October 2024."
            },
            {
                "tactic": "front-loaded-charges",
                "grade": "audit",
                "evidence": "On a worked example published at the time, a non participating endowment policy with an annual premium of 1.2 lakh rupees, a five year paying term and a ten year tenure would return about 1.06 lakh on surrender after the first premium under the new rules. Under the old rules the entire amount was forfeited.",
                "source": "Industry analysis published at the time of the circular, 2024."
            },
            {
                "tactic": "intermediary-targeting",
                "grade": "audit",
                "evidence": "Analysts expect the change to force insurers towards trail based commission or clawback of first year commission on early surrender, because a surrender value payable from year one makes it expensive to pay a seller in full before anybody knows whether the buyer will stay. The rule reaches the agent's incentive without mentioning the agent.",
                "source": "Sector analyst commentary following the master circular, June 2024."
            },
            {
                "tactic": "terms-after-commitment",
                "grade": "regulator",
                "evidence": "The same circular made a Customer Information Sheet, in plain language, a compulsory part of every policy document from 1 October 2024. A disclosure requirement and a pricing requirement arrived in one instrument, which makes this one of the few places where the two approaches can eventually be compared against each other in the same market.",
                "source": "IRDAI master circular on life insurance products, 12 June 2024."
            }
        ],
        "cost": {
            "headline": "No penalty on anybody. A formula",
            "detail": "No insurer was fined and no finding of misconduct was made against any of them. The outcome of a process beginning with a draft in December 2022, through product regulations in March 2024 and a master circular in June, was a change to what a surrender has to pay, effective 1 October 2024. The Reserve Bank's Financial Stability Report has separately flagged rising surrenders as a risk to insurers' management of assets and liabilities."
        },
        "reading": "Start with the figures, because they are published, official and extraordinary. For the weakest insurer on the measure, seventy eight of every hundred policies are gone by the fifth year. A product that most buyers abandon is not a product that failed. It is a product whose costs were recovered before they left, which is why the arithmetic worked for everybody except them. Then look at what India did about it, because it is the pattern this catalogue has been circling for sixty three files. Not a disclosure. Not a warning. Not a list of prohibited phrases. A formula: a surrender value must be payable from the end of the first year and must be at least the present value of the paid up benefits. That is the fourth Indian instrument in this collection that regulates a number rather than a sentence, alongside the consent gateway that cut unwanted telecom charges by 87.56 per cent in a month, the ceiling price that cut stent costs by up to 85 per cent overnight, and the 1954 Act that lists diseases nobody may advertise a cure for. Add the coaching guidelines of 2024, which ask for the denominator rather than a disclaimer, and the shape is hard to miss. The jurisdiction in this catalogue that most often reaches a design is not the one with the largest penalties. And then the caution, which belongs here because the catalogue has made this mistake available once already. The rule took effect on 1 October 2024, surrenders have risen since, and officials attribute that to a mixture of mis-selling and household financial stress. Nobody has separated the two. This is the insurance renewal file again: the clearest kind of design rule, applied to a whole market on one day, with no measured outcome yet and a confound running alongside it. The honest position after sixty three companies is that design rules are the only ones that have ever reached design, and that almost nobody has measured whether they worked."
    },
]

add(TACTICS, COMPANIES)
