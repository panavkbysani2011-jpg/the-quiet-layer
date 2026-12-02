#!/usr/bin/env python3
"""Company 27: Lloyds Banking Group and payment protection insurance."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "sold-at-approval",
        "name": "Sold at approval",
        "layer": "structure",
        "year": 1990,
        "year_confidence": "approximate",
        "mechanism": "The person selling the optional product is also the person deciding the application the buyer came in for. Refusing stops feeling like declining an offer and starts feeling like interfering with a decision.",
        "how": "An insurance policy, a warranty or a service plan is offered during the approval of something else: a loan, a mortgage, a tenancy. It comes from the person processing the application, at the point when the outcome is not yet known. Nothing says the two are connected, and nothing has to.",
        "ancestor": "authority-borrowing",
        "ancestor_note": "Authority borrowing puts a doctor or a laboratory behind a claim made at a distance. Here the authority is in the room and is also the counterparty. The person recommending the policy is the person who will decide the loan.",
        "origin": "British lenders selling payment protection alongside loan, mortgage and credit card approvals from around 1990. Roughly 64 million policies were sold, mostly between 1990 and 2010.",
        "example_global": "More than 38.3 billion pounds has been refunded to buyers of payment protection insurance in the United Kingdom, 21.9 billion of it by Lloyds Banking Group alone. The Competition Commission's response was to prohibit the sale at the point of sale of credit and require a gap of at least seven days between the two.",
        "example_india": "Indian lenders sell credit life cover alongside personal and home loans through bancassurance arrangements. India differs from the United Kingdom in one respect that matters here: section 40 of the Insurance Act 1938 and the IRDAI commission regulations cap what an insurer may pay out for a sale, where the United Kingdom capped nothing and relied on disclosure.",
        "potency": {
            "status": "observational",
            "summary": "Sixty four million policies and 38.3 billion pounds refunded. There is no control, because no British lender ran loan approvals without the offer attached to them.",
            "source": "Financial Conduct Authority, PPI redress figures to April 2021"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The leverage comes from the buyer believing a decision about them is real and not yet made, which a simulation cannot supply honestly.",
        "law": {
            "india": {"status": "restricted", "ref": "Insurance Act 1938 section 40 and the IRDAI commission regulations cap what may be paid for a sale. Nothing addresses who may sell a policy, or when."},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2016/97 Article 24 on cross selling and Article 19 on the nature of remuneration."},
            "uk": {"status": "banned", "ref": "Payment Protection Insurance Market Investigation Order 2011, which prohibits selling the policy at the point of sale of credit and requires a gap of at least seven days."},
            "us": {"status": "restricted", "ref": "Consumer Financial Protection Bureau enforcement against credit card add on products from 2012, under the Dodd Frank prohibition on unfair, deceptive or abusive acts or practices."}
        },
        "first_named": 2011,
        "note": "The United Kingdom did the rarest thing in this catalogue. It did not ask for a better disclosure. It prohibited the sale at that moment and put seven days between the credit decision and the insurance offer. That is a rule about when something may be sold rather than about what must be said while selling it, and there are only a handful of those across all seventy nine entries.",
        "law_family": "consumer"
    },
    {
        "id": "undisclosed-commission",
        "name": "Undisclosed commission",
        "layer": "pricing",
        "year": 1990,
        "year_confidence": "approximate",
        "mechanism": "The buyer weighs the price against the product. A large share of that price is the cost of being persuaded, and that share appears on no line anywhere.",
        "how": "A third party pays the seller for making the sale, out of the money the buyer hands over. That commission exists may be mentioned somewhere. How much it is, and who receives it, is not, so the buyer cannot tell how much of the premium is cover and how much is introduction.",
        "ancestor": "shelf-position-purchase",
        "ancestor_note": "A slotting allowance is paid by a manufacturer to a shop and comes out of the manufacturer's margin. A commission comes out of the buyer's own premium, so the buyer is funding the recommendation being made to them.",
        "origin": "Commission selling is far older than this entry. The documented case is British payment protection insurance, where commissions commonly ran between 50 and 80 per cent of the premium.",
        "example_global": "In Plevin v Paragon Personal Finance the premium was 5,780 pounds. Of that, 4,150 pounds was commission, 71.8 per cent: 1,870 to the broker and 2,280 retained by the lender, leaving 1,630 for the insurer. Mrs Plevin was told that commission was paid by the lending company and was told neither the amount nor the recipients. Lord Sumption held that a sufficiently extreme inequality of knowledge is a classic source of unfairness, and that commissions may become so large that a relationship cannot be regarded as fair if the customer is kept in ignorance.",
        "example_india": "Indian insurance commission is capped rather than disclosed. Section 40 of the Insurance Act 1938 and the IRDAI regulations limit what an insurer may pay out for a sale, which addresses the size of the number without putting it in front of the buyer.",
        "potency": {
            "status": "observational",
            "summary": "Seventy one point eight per cent of one premium was the cost of the sale, established in court. Commissions on this product typically ran between 50 and 80 per cent. Nobody has measured what buyers would have paid had the figure been on the page.",
            "source": "Plevin v Paragon Personal Finance Ltd [2014] UKSC 61"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same product at the same price twice, once with the share going to the seller stated on the screen and once without, and recording purchases. One screen, and among the cheapest unbuilt tests here.",
        "law": {
            "india": {"status": "restricted", "ref": "Insurance Act 1938 section 40 and the IRDAI commission regulations, which cap the amount rather than require it to be shown."},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2016/97 Article 19, which requires the nature of an insurance distributor's remuneration to be disclosed."},
            "uk": {"status": "restricted", "ref": "Financial Conduct Authority rules on PPI complaints involving undisclosed commission, in force from 29 August 2017, treating commission above 50 per cent of the premium as the point at which a relationship becomes unfair. Section 140A of the Consumer Credit Act 1974 reached it three years earlier without naming it."},
            "us": {"status": "grey", "ref": "Insurance commission disclosure is a matter of state law and varies. No federal rule requires the share of a premium paid to the seller to be stated."}
        },
        "first_named": 2017,
        "note": "This is the only case in the catalogue where every applicable conduct rule was complied with and the highest court in the country found the relationship unfair anyway. Before it, the settled position was that because no rule required commission to be disclosed, the size of the commission could not make an agreement unfair. The instrument that reached it, section 140A of the Consumer Credit Act 1974, names no tactic at all. It asks one question, whether the relationship was unfair, and that is the whole of it.",
        "law_family": "consumer"
    },
    {
        "id": "ineligible-by-design",
        "name": "Ineligible by design",
        "layer": "structure",
        "year": 1990,
        "year_confidence": "approximate",
        "mechanism": "The product is accurate and the buyer is outside it. Eligibility lives in the policy document and the sale lives in the conversation, and the two are never brought into the same room.",
        "how": "Cover is sold with exclusions the buyer already falls inside: self employment, a pre-existing condition, an existing claim on their health. Nothing said during the sale is false. The premium is collected every month and the exclusion becomes visible at exactly one moment, which is the moment a claim is made.",
        "ancestor": "invented-condition",
        "ancestor_note": "An invented condition manufactures a problem and sells the cure. This sells a cure for a real problem to somebody the cure excludes. One creates the need, the other removes the remedy and keeps the price.",
        "origin": "British payment protection insurance from the early 1990s, where policies routinely excluded the self employed and anybody with a pre-existing medical condition.",
        "example_global": "Policies were sold to self employed people and to people with pre-existing conditions for whom the exclusions meant a claim could never succeed. About 64 million were sold in the United Kingdom, mostly between 1990 and 2010, and more than 38.3 billion pounds has been refunded.",
        "example_india": "Exclusions for pre-existing conditions were the largest single source of health insurance complaint in India until the regulator standardised the definition. The IRDAI's health insurance master circular of 2024 reduced the maximum waiting period for a pre-existing disease to three years.",
        "potency": {
            "status": "untested",
            "summary": "No published figure for how many policies were sold to people the policy excluded. The refund total counts complaints upheld, not sales that could never have paid out.",
            "source": "Financial Services Authority Policy Statement 10/12 on the assessment and redress of PPI complaints, August 2010"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The exclusion only becomes real at a claim, which is years away from the purchase.",
        "law": {
            "india": {"status": "restricted", "ref": "IRDAI master circular on health insurance, 2024, which standardises the definition of a pre-existing disease and caps the waiting period."},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2016/97 Article 20, the demands and needs test, which requires a product offered to be consistent with the customer's demands and needs."},
            "uk": {"status": "restricted", "ref": "Financial Conduct Authority ICOBS 5.2, the demands and needs rule, in force in the Insurance Conduct of Business rules since 2005."},
            "us": {"status": "restricted", "ref": "Consumer Financial Protection Bureau enforcement against credit card add on products sold to customers who were ineligible to claim, from 2012."}
        },
        "first_named": 2005,
        "note": "A rule requiring the seller to check that the product matched the buyer's demands and needs has existed in the United Kingdom since 2005. In Plevin the Supreme Court held that the failure to carry out that check was not what made the relationship unfair. What made it unfair was not telling her how much of her money was commission. The rule written for this exact problem was the one that did not bite.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "lloyds",
        "name": "Lloyds Banking Group and payment protection insurance",
        "sector": "Retail banking and insurance",
        "reach": "The largest retail bank in the United Kingdom. Lloyds Bank dates from 1765 and the group in its present form from 2009. Around 64 million payment protection policies were sold across the British industry, mostly between 1990 and 2010.",
        "founded": 1765,
        "why_here": "The largest consumer redress event ever recorded anywhere: more than 38.3 billion pounds refunded, 21.9 billion of it by this one group. It is here for a reason that has nothing to do with the size. It is the only file in the catalogue where every applicable conduct rule was followed and the highest court in the country found the relationship unfair anyway.",
        "layers": {
            "brand": "A bank older than the country's railways, selling protection. The credibility of the product came entirely from who was offering it.",
            "language": "Protection. A word that names what the policy is for rather than what it covers, and that turns declining it into a statement about risk rather than a decision about price.",
            "pricing": "Of one premium of 5,780 pounds, 4,150 was commission and 1,630 reached the insurer. Seventy one point eight per cent of the price was the cost of the sale.",
            "structure": "Offered during the approval of the loan, by the person handling the approval, before the outcome was known.",
            "interface": "A branch desk and a telephone. No screen, no basket, no checkout, and no record of what was said.",
            "story": "Responsibility. A borrower who takes the cover is being prudent, and a borrower who declines is being asked what would happen to their family."
        },
        "findings": [
            {
                "tactic": "undisclosed-commission",
                "grade": "court",
                "evidence": "Mrs Plevin, a widowed lecturer of 59, responded to an unsolicited leaflet through her letterbox. Her PPI premium was 5,780 pounds, of which 4,150 was commission: 1,870 to the broker, 2,280 retained by the lender, and 1,630 remitted to the insurer. She was told that commission was paid by the lending company and was told neither the amount nor the recipients. The Supreme Court held unanimously that the non disclosure made the relationship unfair under section 140A of the Consumer Credit Act 1974, overruling Harrison v Black Horse. Lord Sumption held that a sufficiently extreme inequality of knowledge is a classic source of unfairness, and that commissions may become so large that the relationship cannot be regarded as fair if the customer is kept in ignorance. On remission the Manchester County Court awarded her the commission rather than the whole premium.",
                "source": "Plevin v Paragon Personal Finance Ltd [2014] UKSC 61, judgment November 2014; Manchester County Court, 2 March 2015."
            },
            {
                "tactic": "undisclosed-commission",
                "grade": "court",
                "evidence": "No conduct rule had been breached. The Insurance Conduct of Business rules imposed no obligation to disclose commission, and the settled position before this judgment was that the size of a commission therefore could not make an agreement unfair. The court separated the two questions: a rulebook sets a minimum standard, and section 140A asks a broader question that does not depend on any breach of duty.",
                "source": "Plevin v Paragon Personal Finance Ltd [2014] UKSC 61, per Lord Sumption."
            },
            {
                "tactic": "ineligible-by-design",
                "grade": "regulator",
                "evidence": "Policies were sold to the self employed and to people with pre-existing medical conditions, for whom the exclusions meant a valid claim could never be made. The Supreme Court also held, in the same judgment, that the failure to assess whether the policy suited Mrs Plevin was not what made the relationship unfair.",
                "source": "Financial Services Authority Policy Statement 10/12, August 2010; Plevin v Paragon Personal Finance Ltd [2014] UKSC 61."
            },
            {
                "tactic": "sold-at-approval",
                "grade": "regulator",
                "evidence": "The Competition Commission's remedy was structural rather than informational. The Payment Protection Insurance Market Investigation Order 2011 prohibited the sale of the policy at the point of sale of the credit and required a gap of at least seven days between the credit decision and the insurance offer.",
                "source": "Payment Protection Insurance Market Investigation Order 2011."
            },
            {
                "tactic": "undisclosed-commission",
                "grade": "regulator",
                "evidence": "The Financial Conduct Authority then turned the judgment into a rule. From 29 August 2017 firms had to assess PPI complaints for undisclosed commission, treating commission above 50 per cent of the premium as the point at which a relationship becomes unfair, and to refund the excess.",
                "source": "Financial Conduct Authority rules on PPI complaints, in force 29 August 2017."
            }
        ],
        "cost": {
            "headline": "38.3 billion pounds, and the regulator had to buy advertising",
            "detail": "The Financial Conduct Authority set a complaints deadline of 29 August 2019 and ran a two year public awareness campaign to make people claim money that was already theirs. By April 2021 more than 38.3 billion pounds had been refunded. Lloyds paid 21.9 billion of it, Barclays 11.2 billion and Royal Bank of Scotland 6.2 billion, with the six largest banks providing almost 49 billion in total. In the rush before the deadline Lloyds alone received about 5 million new claims, of which roughly one in ten led to a payment. Separately, in June 2015 the FCA fined Lloyds 117 million pounds for the way it had handled PPI complaints, at the time its largest retail conduct fine, two months after Clydesdale Bank was fined 20.7 million for similar failings."
        },
        "reading": "This file runs the other way round from every other one here. Everywhere else the conduct is harmful and no rule names it. Here the rulebook was followed. The Insurance Conduct of Business rules were not breached, and the settled law before 2014 was that because no rule required commission to be disclosed, the size of the commission could not make an agreement unfair. The Supreme Court overturned that, and the instrument it used names nothing at all. Section 140A of the Consumer Credit Act 1974 asks one question, whether the relationship was unfair, and leaves the court to answer it. Look closely at what the judgment did and did not find, because it is the sharpest thing in the catalogue. The failure to check whether the policy suited her was not what made the relationship unfair. Not telling her how much of her money was commission was. The demands and needs rule, in force since 2005 and written for exactly this problem, was the one that did not bite. A general standard reached what a specific rule could not. Set that against the thirteen patterns named in the Indian guidelines of 2023, or the thirty two banned practices in the European annex, and the question this project keeps arriving at gets its clearest statement. A list reaches what was on the list on the day it was written. A standard reaches what is in front of it. Three instruments in these twenty seven files have reached a design decision rather than a sentence, and two of them are standards: section 140A here, and the Consumer Duty in the Robinhood file, which requires a firm to test whether its own interface leaves customers able to decide. The third is also in this file, and it is a prohibition on timing: the Competition Commission did not ask for a clearer explanation, it banned the sale at that moment and put seven days between the loan decision and the insurance offer. Then the arithmetic, which is the cleanest figure anywhere in this work. Mrs Plevin paid 5,780 pounds and the insurer received 1,630. Everything else, nearly three quarters of the price, was the cost of persuading her to buy it. Twenty seven companies of this project have been an attempt to find out what persuasion is worth, and a court put a number on it in one house in 2006. Finally, the remedy. Thirty eight point three billion pounds, a statutory deadline, and a two year advertising campaign to get people to collect their own money. Five million claims to Lloyds in the final months and about one in ten paid. Even when the money is admitted, already provisioned and addressed to you by name, getting it to you takes a marketing budget."
    },
]

add(TACTICS, COMPANIES)
