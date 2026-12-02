#!/usr/bin/env python3
"""Companies 52 and 53: Mylan and the EpiPen, Pearson."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "inelastic-pricing",
        "name": "Inelastic pricing",
        "layer": "pricing",
        "year": 2007,
        "year_confidence": "approximate",
        "mechanism": "The buyer cannot decline, so the price stops being a question put to anybody. It is set against what the payment system will bear.",
        "how": "The product prevents something that would otherwise cause serious harm, there is no substitute, and the person who needs it is not the person who pays. The price rises in steps, each of which clears whatever the insurer or the state will reimburse. No persuasion happens at any point, because none is needed.",
        "ancestor": "purchase-at-incapacity",
        "ancestor_note": "Purchase at incapacity catches the buyer at a moment when they cannot compare. This catches them in a position where comparing would not help, because the alternative to buying is harm and there is no second seller.",
        "origin": "Mylan acquired the EpiPen in 2007 and raised the list price of a two pack from about 100 dollars to 608.61 dollars by May 2016, a rise of roughly 500 per cent in seven years, while holding over 90 per cent of the market.",
        "example_global": "About 3.6 million Americans are prescribed the device each year. Medicare Part D spending on it, before rebates, rose by more than 1,000 per cent between 2007 and 2014, from 7 million dollars to 87.9 million. At a congressional hearing on 21 September 2016 members of both parties called the increases sickening and disgusting, and the chief executive said that after rebates and costs the company earned about 100 dollars on a pair.",
        "example_india": "India answers this with a maximum rather than a disclosure. The Drug Price Control Order 2013 allows the National Pharmaceutical Pricing Authority to set ceiling prices, and in February 2017 the authority capped coronary stents, cutting prices by up to about 85 per cent, with knee implants following later the same year.",
        "potency": {
            "status": "observational",
            "summary": "A rise of roughly 500 per cent over seven years in a product with more than 90 per cent market share and no substitute. There is no effect size, because there is no decision being influenced.",
            "source": "Congressional hearing record, 21 September 2016; Kaiser Family Foundation analysis of Medicare Part D spending"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable, and the reason is itself the finding. There is no choice on which to observe anything.",
        "law": {
            "india": {"status": "restricted", "ref": "Drug Price Control Order 2013 and the ceiling prices set under it by the National Pharmaceutical Pricing Authority."},
            "eu": {"status": "restricted", "ref": "Member states set reimbursement and reference prices nationally. Directive 89/105/EEC governs the transparency of those measures."},
            "uk": {"status": "restricted", "ref": "Statutory and voluntary schemes for branded medicines pricing, operating since the 1950s."},
            "us": {"status": "legal", "ref": "No general price control on prescription medicines. Limited negotiation for a named list of drugs began under the Inflation Reduction Act 2022."}
        },
        "first_named": 1970,
        "note": "Price control instruments have existed in India since 1970 and in Britain since the 1950s. The increase described here took place in the only one of the four jurisdictions that has none. That is not a gap in the law, it is a different answer to the same question, and it is the one case in the catalogue where the effective instrument is a number set by the state rather than anything to do with what a buyer is told.",
        "law_family": "consumer"
    },
    {
        "id": "edition-churn",
        "name": "Edition churn",
        "layer": "structure",
        "year": 1990,
        "year_confidence": "approximate",
        "mechanism": "The previous version is made unusable rather than merely worse. Page numbers and exercises move, a class cannot run on two editions at once, and last year's copy becomes worthless.",
        "how": "A new edition appears every two or three years with changes that are often small. The lecturer adopts the current one because the problems are numbered to it. Every student holding last year's copy now owns something nobody wants, and the only seller of what they need is the publisher.",
        "ancestor": "resale-suppression",
        "ancestor_note": "Resale suppression persuaded owners never to sell, using sentiment. This removes the buyer instead, by making last year's copy incompatible with this year's class. One worked on the seller, the other deletes the market.",
        "origin": "American college publishing, where the revision cycle ran at two to three years and each new edition was priced above the one before it.",
        "example_global": "The Government Accountability Office reported that new textbook prices rose 82 per cent between 2002 and 2012, about 6 per cent a year, against 28 per cent for overall consumer prices. A study by the Public Interest Research Group found each new edition cost 12 per cent more than its predecessor. Used copies typically sell at about 75 per cent of the new print price, so the new price sets the used one.",
        "example_india": "The reuse market here was protected by a court rather than closed by a product decision. The Delhi High Court held in 2016 that reproducing extracts for university course packs fell within an exception to copyright, and the publishers withdrew their appeal the following year.",
        "potency": {
            "status": "observational",
            "summary": "Eighty two per cent over ten years, about three times general inflation, with each edition priced 12 per cent above the last. These are price series rather than a controlled comparison, because no publisher has run the counterfactual.",
            "source": "United States Government Accountability Office, GAO-13-368, June 2013; Public Interest Research Group"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same item once as resaleable and once as not, and recording willingness to pay. One screen, and it measures the size of what resale is worth to a buyer.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "restricted", "ref": "Higher Education Opportunity Act 2008, which requires textbook prices to be disclosed at the point of course registration."}
        },
        "first_named": 2008,
        "note": "The American statute required the price to be disclosed, colleges and publishers complied, and the government's own auditor reported that disclosure of cost information to faculty had not affected prices. A disclosure remedy, assessed independently, and found not to work, in writing. There are very few of those anywhere in this catalogue.",
        "law_family": "consumer"
    },
    {
        "id": "non-transferable-licence",
        "name": "Non transferable licence",
        "layer": "structure",
        "year": 2007,
        "year_confidence": "approximate",
        "mechanism": "Nothing is owned. A permission is bought, and a permission cannot be handed on, so the second hand market does not have to be suppressed. It never exists.",
        "how": "The product arrives as an account entitlement or a one time code. It cannot be lent, resold or inherited, and it ends when the account does. The price is presented as a purchase and the right conveyed is closer to a rental with no stated end, terminable on the seller's terms.",
        "ancestor": "virtual-currency",
        "ancestor_note": "A virtual currency changes the unit the money is spent in. This changes what the money buys, from a thing into a permission, and a permission has no second hand price.",
        "origin": "One time access codes bundled with American college textbooks, and consumer libraries of books and games held in accounts, from the late 2000s.",
        "example_global": "The Court of Justice of the European Union held in UsedSoft v Oracle in July 2012 that a software licence sold for indefinite use exhausts the distribution right and may be resold. In Tom Kabinet in December 2019 the same court held that supplying an ebook for permanent use is a communication to the public rather than a distribution, so the exhaustion rule does not apply and ebooks may not be resold. One court, one doctrine, two answers, seven years apart.",
        "example_india": "India has no decision on whether a digital copy may be passed on, so the question is settled by the terms of each account rather than by law.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what removing resale does to willingness to pay. The auditor's observation that used copies sell at about 75 per cent of the new price gives the size of what is being removed, not the effect of removing it.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by offering the same item as a transferable copy and as an account bound licence at the same price, and recording the choice.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Court of Justice, UsedSoft v Oracle C-128/11 of 3 July 2012 and Tom Kabinet C-263/18 of 19 December 2019, which permit resale of software licences and prohibit resale of ebooks."},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "restricted", "ref": "Capitol Records v ReDigi, Second Circuit, 2018, declining to apply first sale to digital copies. California required sellers to stop using the words buy or purchase where only a licence is conveyed, from 1 January 2025."}
        },
        "first_named": 2012,
        "note": "Two of the four jurisdictions have asked whether a digital copy can be passed on and both answered that it depends what kind of file it is. Nothing at national level in any of the four asks the prior question, which is whether the word buy belongs on a button that transfers nothing. One American state asked it in 2024 and now requires sellers to stop using the word.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "mylan",
        "name": "Mylan and the EpiPen",
        "sector": "Pharmaceuticals",
        "reach": "About 3.6 million Americans are prescribed the device each year, and it held more than 90 per cent of the market throughout the period described here.",
        "founded": 1961,
        "why_here": "This file marks the boundary of the project's subject. Where the buyer cannot refuse, no persuasion happens at all, and every instrument in this catalogue, built as they are on comparison, disclosure and choice, has nothing left to act on.",
        "layers": {
            "brand": "A device, not a drug. The epinephrine inside has been off patent for decades and costs very little. What was owned was the injector.",
            "language": "List price. A number almost nobody pays and everybody is charged against.",
            "pricing": "About 100 dollars in 2007 and 608.61 by May 2016, in steps, each of which cleared what the payment system would bear.",
            "structure": "Prescribed by a doctor, paid for by an insurer or a public programme, carried by a parent. Three parties, and the one who needs it is not the one holding the chequebook.",
            "interface": "A pharmacy counter and a co-payment, which is the only figure the family ever sees.",
            "story": "A child who stops breathing. The product does not have to be sold, because the alternative sells it."
        },
        "findings": [
            {
                "tactic": "inelastic-pricing",
                "grade": "documented",
                "evidence": "The list price of a two pack went from about 100 dollars when the product was acquired in 2007 to 264.50 by July 2013, 461 by May 2015 and 608.61 by May 2016, roughly 500 per cent over seven years. The company held more than 90 per cent of the market with no competitor expected for at least another year. Medicare Part D spending on the product before rebates rose more than 1,000 per cent between 2007 and 2014, from 7 million dollars to 87.9 million.",
                "source": "Price history reported in congressional testimony, September 2016; Kaiser Family Foundation analysis."
            },
            {
                "tactic": "inelastic-pricing",
                "grade": "regulator",
                "evidence": "The House Committee on Oversight and Government Reform heard the chief executive on 21 September 2016. Members of both parties called the increases sickening and disgusting. One Republican member said he was a very conservative, pro business Republican and was really sickened by what he had heard. The chief executive said the company earned about 100 dollars on a pair after rebates, marketing and other costs, and attributed the increases to research and development, a schools programme, high deductible insurance plans and an opaque and frustrating healthcare system.",
                "source": "House Committee on Oversight and Government Reform hearing, 21 September 2016."
            },
            {
                "tactic": "category-escape",
                "grade": "court",
                "evidence": "The product was classified as a generic for the purposes of Medicaid rebates, which carry 13 per cent, while the Food and Drug Administration listed it as branded, which carries 23 per cent. A settlement of 465 million dollars was announced on 7 October 2016 and finalised on 17 August 2017, with no admission of wrongdoing, a reclassification as branded and a corporate integrity agreement. The case began as a False Claims Act complaint brought by a rival manufacturer, which received 38.7 million dollars.",
                "source": "United States Attorney's Office, District of Massachusetts, settlement announced October 2016 and finalised 17 August 2017."
            },
            {
                "tactic": "category-escape",
                "grade": "audit",
                "evidence": "An analysis by the inspector general of the Department of Health and Human Services, published in May 2017, found the government may have overpaid for the product by as much as 1.27 billion dollars between 2006 and 2016. The settlement was 465 million. Members of Congress from both parties criticised it as too small.",
                "source": "Department of Health and Human Services, Office of Inspector General analysis, May 2017."
            },
            {
                "tactic": "inelastic-pricing",
                "grade": "regulator",
                "evidence": "India's answer to the same problem is a ceiling. In February 2017 the National Pharmaceutical Pricing Authority capped the price of coronary stents under the Drug Price Control Order 2013, cutting prices by up to about 85 per cent, and extended the approach to knee implants later that year.",
                "source": "National Pharmaceutical Pricing Authority ceiling price notifications, February and August 2017."
            }
        ],
        "cost": {
            "headline": "465 million dollars against an estimated overpayment of up to 1.27 billion",
            "detail": "The settlement carried no admission of wrongdoing and resolved the classification question rather than the price. Nothing in it addressed the increase from 100 dollars to 608.61. The company subsequently launched its own generic version at about 300 dollars, which is three times the price the product carried before any of this began."
        },
        "reading": "Nothing in this file is persuasion, and that is why it is here. There is no screen, no default, no countdown, no framing and no choice architecture, because there is no choice. The family does not compare, the doctor does not pay, and the insurer cannot refuse a product with no substitute and ninety per cent of the market. Every instrument in this catalogue rests on the assumption that somebody is being worked on, and in this market nobody is. A project arguing that the harm sits in design has to be able to say where design stops mattering, and this is the line. Three things follow. First, the settlement. The inspector general put the possible overpayment at up to 1.27 billion dollars and the settlement was 465 million, with no admission, and the complaint was brought by a competitor rather than by a patient, who took 38.7 million of it. The party with standing to notice was the party with a commercial interest in noticing. Second, the category move appears again. The same device was branded at the drug regulator and generic at the rebate programme, and the gap between those two words was ten percentage points of rebate. This is the third unrelated industry in the catalogue where a company answered a rule by changing which box the product sits in, after electronic cigarettes and randomised toys. Third, what works here. India does not disclose, compare or nudge in this market. It publishes a ceiling, and in February 2017 that ceiling cut the price of a coronary stent by up to about eighty five per cent on the day it took effect. A maximum price is the bluntest instrument anywhere in this catalogue, and in the one market where the buyer has no choice at all, it is the only one capable of doing anything."
    },
    {
        "id": "pearson",
        "name": "Pearson",
        "sector": "Educational publishing",
        "reach": "1,500 higher education titles in the United States. By 2019 more than 700 universities had institutional access arrangements, accounting for about 9 per cent of sales.",
        "founded": 1844,
        "why_here": "A company stating in public, in its chief executive's own words, that it was repricing in order to keep books out of the second hand market. Almost everything in this catalogue is inference from conduct. This is a strategy explained on the record.",
        "layers": {
            "brand": "The course. The book is chosen by the lecturer, so the brand on the cover is addressed to somebody who will not pay for it.",
            "language": "Edition. A word for a version that implies the previous one has stopped being true.",
            "pricing": "An average digital book at 40 dollars, a physical rental at 60, an integrated digital product at 65 to 80, and institutional deals 30 to 40 per cent below those. The price of a new print copy sets the price of a used one at about three quarters of it.",
            "structure": "A one time access code. A code that has been used cannot be used again, so the copy cannot be passed to anybody.",
            "interface": "Homework submitted through the publisher's own platform, which makes the purchase a condition of being marked.",
            "story": "Being current. A student holding last year's edition is behind rather than thrifty."
        },
        "findings": [
            {
                "tactic": "edition-churn",
                "grade": "audit",
                "evidence": "The Government Accountability Office reported in 2013 that new textbook prices rose 82 per cent between 2002 and 2012, an average of 6 per cent a year against 2 per cent for overall consumer prices and 7 per cent for tuition. A Public Interest Research Group study found that each new edition cost 12 per cent more than the one before. Used copies typically sell at about 75 per cent of the new print price, so the new price sets the used one.",
                "source": "United States Government Accountability Office, GAO-13-368, June 2013."
            },
            {
                "tactic": "intermediary-targeting",
                "grade": "audit",
                "evidence": "The same report identified the structural feature that makes the market work this way. Although students are the end consumers, faculty are responsible for selecting which textbooks students will need, which limits students' ability to reduce their costs. The buyer and the chooser are different people, and only one of them pays.",
                "source": "United States Government Accountability Office, GAO-13-368, June 2013."
            },
            {
                "tactic": "non-transferable-licence",
                "grade": "audit",
                "evidence": "The auditor recorded the mechanism plainly: electronic products are generally not eligible for resale because they are accessible through one time access codes or downloading. There are also limits on what students can sell back, and customised editions are among the items that cannot be.",
                "source": "United States Government Accountability Office, GAO-13-368, June 2013."
            },
            {
                "tactic": "edition-churn",
                "grade": "documented",
                "evidence": "In July 2019 the company announced that all 1,500 of its United States higher education titles would become digital first, with revisions made in the digital version in real time rather than through a print cycle of two to three years. Five hundred titles had already been converted. The chief executive said print would no longer drive the product development cycle, and the company said it planned to lower prices so that fewer students were tempted to buy second hand, and to push its rental programme so that fewer books ever entered the second hand market. A third of print titles were already rental only.",
                "source": "Pearson announcement and chief executive interviews, July 2019."
            },
            {
                "tactic": "edition-churn",
                "grade": "audit",
                "evidence": "Congress had already tried disclosure. The Higher Education Opportunity Act 2008 required textbook prices to be disclosed at course registration. The Government Accountability Office found in 2013 that colleges and publishers appeared to be following the requirements, that disclosure during registration helped students take advantage of used and rental options, and that disclosure of cost information by publishers to faculty had not affected prices.",
                "source": "United States Government Accountability Office, GAO-13-368, June 2013."
            }
        ],
        "cost": {
            "headline": "Nothing, anywhere",
            "detail": "No regulator in any of the four jurisdictions has taken action over edition cycles, access codes or the pricing of course materials. The only legislative response in any of them is an American disclosure requirement from 2008, which the government's own auditor found had not affected prices."
        },
        "reading": "Three things, and the first is unusual enough to lead with. Companies in this catalogue almost never say what they are doing, which is why so many entries rest on internal documents extracted by litigation. Here a chief executive described a pricing strategy in terms of reducing the number of books reaching the second hand market, and an industry analyst described the same move as re establishing control over distribution and cutting off the second hand rental market. There is nothing to infer. Second, the lineage. The oldest instance of this objective in the catalogue is from 1953, when an advertising agency wrote that old diamonds were in safe hands only while held by people who would never sell them, and the instrument chosen was sentiment. Here the same objective is reached by making last year's copy incompatible with this year's class and this year's copy untransferable by design. Seventy years, two industries, one aim, and the instrument moved from a slogan to a file format. Third, and most useful to this project, the disclosure result. Congress required textbook prices to be published at registration. Colleges and publishers complied. A government auditor then went and checked, and reported that the disclosure made to faculty, who are the people choosing, had not affected prices. That is a disclosure remedy, independently assessed, and found not to work, written down by an auditor rather than argued by a critic. The catalogue now has three of those: this one, the credit card repayment disclosure that moved 0.4 percentage points of accounts, and the hotel booking undertakings that Which? found unobserved three months later."
    },
]

add(TACTICS, COMPANIES)
