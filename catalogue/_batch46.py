#!/usr/bin/env python3
"""Companies 46 and 47: celebrity endorsement, Patagonia."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "paid-testimony",
        "name": "Paid testimony",
        "layer": "brand",
        "year": 1935,
        "year_confidence": "approximate",
        "mechanism": "The audience treats the statement as an opinion when it is a purchase. What is concealed is not the speaker's qualification but the existence and the size of the payment.",
        "how": "A known person recommends the product in their own voice, in the place where they usually speak about their own life. The recommendation may be sincere. What the audience is not told is what was paid for it, which is the only fact that would let them discount it.",
        "ancestor": "authority-borrowing",
        "ancestor_note": "Authority borrowing uses a doctor or a laboratory, whose standing comes from a role that can be checked. This uses a person whose standing comes from being known, and the thing hidden is not their qualification but the fact that they were paid.",
        "origin": "Paid celebrity testimonials were systematic in American advertising by the 1930s. What arrived much later was any requirement to say the endorsement had been bought.",
        "example_global": "The Securities and Exchange Commission charged Kim Kardashian on 3 October 2022 over an Instagram post promoting EthereumMax tokens, settled for 1.26 million dollars: a one million dollar penalty, 250,000 dollars of disgorgement representing her fee, and prejudgment interest, with a three year ban on promoting crypto asset securities. The post carried the hashtag AD. That was not enough, because section 17(b) of the Securities Act 1933 requires disclosure of the consideration received and the amount of it. The order imposed no penalty on the company that paid her.",
        "example_india": "India has the strongest instrument of the four. Section 21 of the Consumer Protection Act 2019 allows the Central Consumer Protection Authority to penalise an endorser directly and to prohibit a named individual from endorsing any product at all for a period. The guidelines on misleading advertisements and endorsements of 2022 require material connections to be disclosed, and the advertising self regulator has required a disclosure label on influencer posts since 2021.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size comparing a disclosed paid endorsement with an undisclosed one for the same product. The entire regulatory apparatus rests on an assumption nobody has measured.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by running the same recommendation with no disclosure, with a label saying it is an advertisement, and with the amount paid stated, and recording the purchase in each arm. The three way version is the one worth building.",
        "law": {
            "india": {"status": "restricted", "ref": "Consumer Protection Act 2019 section 21 and the Guidelines for Prevention of Misleading Advertisements and Endorsements 2022. India is the only one of the four that can bar a named individual from endorsing anything."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Annex I point 11, using editorial content to promote a product where the trader has paid for it without making that clear."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4 and Schedule 20, together with the advertising codes."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Endorsement Guides, 16 CFR Part 255, first issued in 1980 and revised in 2023, and section 17(b) of the Securities Act 1933 where the product is a security."}
        },
        "first_named": 1980,
        "note": "The sharpest line in this entry is that the post said AD and the regulator said that was insufficient, because the statute asks for the amount. Three separate files in this catalogue now turn on the same distinction. Plevin was about disclosing that commission existed against disclosing that it was 71.8 per cent. The Indian coaching guidelines ask for the denominator rather than a disclaimer. Here a hashtag was not enough and 250,000 dollars would have been. Disclosure that something exists and disclosure of how much are different instruments, and only one of them can be read past.",
        "law_family": "consumer"
    },
    {
        "id": "refusal-marketing",
        "name": "Refusal marketing",
        "layer": "brand",
        "year": 2011,
        "year_confidence": "documented",
        "mechanism": "The seller advises against the purchase. Nothing a competitor can buy signals honesty as strongly, because the message appears to cost the seller the sale it is attached to.",
        "how": "An advertisement tells the reader not to buy the thing it is advertising, and explains why in terms that are true and checkable. What it purchases is the right to be believed about everything else the company says afterwards, including the things it does want sold.",
        "ancestor": "unverifiable-virtue",
        "ancestor_note": "An unverifiable virtue attaches a moral word to a product and offers no number. This attaches a moral act to the seller, and the act is entirely verifiable, because the advertisement exists and says what it says. What stays unverifiable is whether it reduced anything.",
        "origin": "Patagonia bought a full page in the New York Times on Black Friday, 25 November 2011, showing its best selling fleece under a headline telling readers not to buy it, with a breakdown of the water, carbon and waste involved in making one.",
        "example_global": "Sales went from about 415 million dollars in 2011 to 543 million in 2012, a rise of roughly 31 per cent, and 575 million in 2013. Across the same period the company was opening stores in a growing category, having doubled its scale of operations over six years and opened around forty new stores since 2011. Nobody has published an estimate of how much of the increase the advertisement caused.",
        "example_india": "Indian brands run the adjacent form, asking buyers to use less or to repair, usually inside a sustainability programme. The greenwashing guidelines of October 2024 reach claims about a product's environmental qualities and say nothing about a claim concerning the seller's own restraint.",
        "potency": {
            "status": "observational",
            "summary": "A 31 per cent rise in the year after, in a company simultaneously opening stores in an expanding category. This is the same confound as the Marlboro figures in the tobacco file, where a brand moved from a Texas test market to national distribution inside the same window as the advertising change. Nobody has separated the two in either case.",
            "source": "Company sales figures 2011 to 2013; contemporaneous reporting on store openings"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by presenting the same product with and without a message urging restraint, and recording both purchase and willingness to pay. Among the cheapest unbuilt tests here.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "The catalogue's rule is that a figure with no control is observational, and this is the clearest demonstration of why the rule has to apply evenly. The 31 per cent is real and is quoted everywhere as proof that anti consumption messaging sells. It is the same class of evidence as a tobacco brand's sales rising in the year it changed its advertising and its distribution at once, and it has to be marked the same way.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "endorsement",
        "name": "Celebrity endorsement and the paid testimonial",
        "sector": "Advertising",
        "reach": "Every market in this catalogue. The fourth entry here that is a practice rather than a company, because the method travels with the person rather than with the seller.",
        "founded": 1935,
        "why_here": "One case in this file settles a question that three other files have been circling. A disclosure was made, it was in the right place, it used the conventional label, and a regulator held it insufficient because the statute asks for the amount.",
        "layers": {
            "brand": "Somebody else's reputation, rented by the post. The endorser's standing was built elsewhere and is spent here.",
            "language": "First person, present tense, in the voice the audience is used to hearing about that person's own life.",
            "pricing": "A fee that is the one fact capable of letting the audience discount the recommendation, and the one fact not stated.",
            "structure": "An intermediary agency between the seller and the endorser, so neither is quite the advertiser.",
            "interface": "The same feed, the same format and the same typeface as everything else that person posts.",
            "story": "Enthusiasm. The recommendation is framed as something the endorser could not help sharing."
        },
        "findings": [
            {
                "tactic": "paid-testimony",
                "grade": "regulator",
                "evidence": "The Securities and Exchange Commission announced settled charges against Kim Kardashian on 3 October 2022 for touting EthereumMax tokens in an Instagram post of 13 June 2021 without disclosing that she had been paid 250,000 dollars through an intermediary. She agreed to pay 1.26 million dollars, comprising a one million dollar penalty, 250,000 dollars of disgorgement and 10,415.35 dollars of prejudgment interest, and not to promote crypto asset securities for three years, without admitting or denying the findings.",
                "source": "Securities and Exchange Commission press release 2022-183, 3 October 2022."
            },
            {
                "tactic": "paid-testimony",
                "grade": "regulator",
                "evidence": "The post carried the hashtag AD, which is the conventional way of signalling a paid post. The Commission held that insufficient, because section 17(b) of the Securities Act 1933 requires disclosure of the receipt of consideration and the amount of it. Its enforcement director said investors are entitled to know whether the publicity of a security is unbiased, and that any individual promoting a crypto asset security must disclose the nature, source and amount of the compensation.",
                "source": "Securities and Exchange Commission order and statements, 3 October 2022."
            },
            {
                "tactic": "paid-testimony",
                "grade": "regulator",
                "evidence": "The order imposed no penalty on EthereumMax, the company that commissioned and paid for the endorsement. The Commission had published a statement five years earlier, in 2017, telling celebrities promoting token offerings that they must disclose the nature, scope and amount of compensation received.",
                "source": "Securities and Exchange Commission order, 3 October 2022; Division of Enforcement statement on celebrity backed offerings, 2017."
            },
            {
                "tactic": "paid-testimony",
                "grade": "regulator",
                "evidence": "India has the strongest instrument of the four jurisdictions. Section 21 of the Consumer Protection Act 2019 allows the Central Consumer Protection Authority to penalise an endorser directly and to prohibit a named individual from endorsing any product for a period, with longer prohibitions for repeat contraventions. The guidelines on misleading advertisements and endorsements of 2022 require material connections to be disclosed, and the advertising self regulator has required disclosure labels on influencer posts since 2021.",
                "source": "Consumer Protection Act 2019 section 21; CCPA Guidelines for Prevention of Misleading Advertisements and Endorsements, 2022."
            }
        ],
        "cost": {
            "headline": "1.26 million dollars from the endorser, nothing from the seller",
            "detail": "A one million dollar penalty, 250,000 dollars of disgorgement and prejudgment interest from the person who made the post, against a fee of 250,000 dollars. The company that paid for the promotion was not penalised in the same order. A private class action filed in January 2022 against the promoters alleged a pump and dump scheme."
        },
        "reading": "The useful part of this file is not the celebrity and it is not the sum. It is that the disclosure was made. The post said AD, in the place where posts say AD, using the convention that the entire influencer disclosure regime is built on, and a federal regulator said it was not enough, because the statute it was applying asks for the amount as well as the fact. Hold that next to two other files. In Plevin the Supreme Court of the United Kingdom found that a borrower had been told commission was paid and not told it was 71.8 per cent of her premium, and held the relationship unfair on exactly that gap. The Indian coaching guidelines of November 2024 require an institute showing a successful candidate to state the course that candidate actually took, rather than to print a disclaimer. Three jurisdictions, three industries, one distinction: disclosing that a thing exists and disclosing how much of it there is are not the same instrument, and only the first can be read past without changing anything. That is a finding this catalogue can state with some confidence now, and it is directly usable. A scorecard that asks whether a disclosure is present will pass almost everything. A scorecard that asks whether the disclosure contains a number will not. The second point is about who paid. The endorser was fined 1.26 million dollars and the company that commissioned the post was not penalised in that order. Across this catalogue, the party reached is usually the one whose conduct leaves the clearest record, and a signed post with a named author and a timestamp is about as clear a record as exists."
    },
    {
        "id": "patagonia",
        "name": "Patagonia",
        "sector": "Outdoor clothing",
        "reach": "Sales rose from about 415 million dollars in 2011 to more than a billion by 2017. The company has run repair, resale and take back programmes since 2005.",
        "founded": 1973,
        "why_here": "The company in this catalogue that behaves best, audited on exactly the same terms as the ones that behave worst. The famous number attached to it is a figure with no control, and the rule this project applies to a tobacco company has to apply here too.",
        "layers": {
            "brand": "Restraint, stated by the seller about itself. The claim is not about the product, it is about the company's willingness to lose a sale.",
            "language": "An imperative in the negative. Do not buy this, followed by the reasons, which are specific and checkable.",
            "pricing": "A premium, justified by durability, which is a claim that can only be tested over years and almost never is.",
            "structure": "Repair guides, a repair service, a resale channel and a take back route, all of which extend the life of an object already sold.",
            "interface": "A full newspaper page bought on the single heaviest shopping day of the American year, which is where the placement does the work.",
            "story": "A company that does not want you to consume, selling things to consume."
        },
        "findings": [
            {
                "tactic": "refusal-marketing",
                "grade": "documented",
                "evidence": "On Black Friday, 25 November 2011, the company bought a full page in the New York Times showing its best selling fleece under a headline telling readers not to buy it, with a breakdown of the water, carbon and waste involved in producing one. The company's vice president of environmental affairs said the approach had been prompted by reporting on how the recession had put value back in fashion.",
                "source": "New York Times advertisement, 25 November 2011; company statements."
            },
            {
                "tactic": "refusal-marketing",
                "grade": "observed",
                "evidence": "Sales went from about 415 million dollars in 2011 to 543 million in 2012, a rise of roughly 31 per cent, and 575 million in 2013. The figure is quoted widely as evidence that anti consumption messaging sells.",
                "source": "Company sales figures, 2011 to 2013."
            },
            {
                "tactic": "refusal-marketing",
                "grade": "observed",
                "evidence": "The same period contains at least two other explanations. The company roughly doubled its scale of operations across six years and opened around forty new stores worldwide from 2011, in an outdoor category that was itself growing. Contemporaneous reporting noted that the message may have attracted buyers to the brand without changing how much anybody bought. No estimate separating the advertisement from the store openings has been published by anybody.",
                "source": "Contemporaneous business reporting, 2011 to 2015."
            },
            {
                "tactic": "harm-offsetting",
                "grade": "observed",
                "evidence": "The take back loop here is built differently from the one in the fast fashion file. The Common Threads programme from 2005 published repair guides, charged a modest fee to repair garments centrally, and created a resale route including a storefront with an auction site. What it does not do is hand the customer a discount voucher against a new purchase, which is the step that closes the H and M loop back into a sale.",
                "source": "Common Threads and Worn Wear programme materials, from 2005."
            }
        ],
        "cost": {
            "headline": "Nothing, and nothing to find",
            "detail": "No regulator in any of the four jurisdictions has acted against this company over any claim in this file. There is no enforcement column to fill, and the entry is not here to allege anything."
        },
        "reading": "This file exists to apply a rule evenly, and that is worth more to the project than another example of somebody behaving badly. The thirty one per cent is real. It is also a number with no control attached, produced in a year when the company was opening dozens of shops in a growing category, and nobody has published an estimate of how much of it the advertisement caused. The catalogue has already marked exactly this shape of evidence once. Marlboro's reported volumes went from 18 million units in 1954 to 6.4 billion in 1955, in the same window as the cowboy campaign and in the same window as the brand moving from a Texas test market to national distribution, and the entry says so. If that caveat is applied to a tobacco company it has to be applied to a company making fleeces out of recycled bottles, and it is the only way the catalogue keeps any value as evidence rather than as argument. There is a second finding and it is a genuine distinction rather than a criticism of anybody. Two companies in these forty seven files run take back schemes. One repairs the garment, charges a small fee to do it, and provides a route to resell it to somebody else. The other accepts the bag at the door and hands over a discount voucher against a new purchase on the same visit. The materials are similar, the messaging is similar, and the loops close in different places: one ends with an object still in use, the other ends with a transaction. That difference is observable from outside, costs nothing to check, and is exactly the kind of question a one page scorecard can carry."
    },
]

add(TACTICS, COMPANIES)
