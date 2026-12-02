#!/usr/bin/env python3
"""Companies 58 and 59: Patanjali Ayurved, The Walt Disney Company."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "correction-asymmetry",
        "name": "Correction asymmetry",
        "layer": "language",
        "year": 1977,
        "year_confidence": "documented",
        "mechanism": "The claim and the correction are written and placed by the same party, and nothing requires the second to reach as far as the first.",
        "how": "A statement runs for years, across television, print and packaging. A correction is then issued, truthfully and in compliance with whatever was ordered, in a form and a place the original never used. The correction is real, auditable, and smaller.",
        "ancestor": "invented-condition",
        "ancestor_note": "An invented condition sells a cure for a problem the seller described. The corrective advertising ordered against the original of that entry, in 1977, is where this one starts: the remedy for an advertisement is another advertisement, bought by the same company.",
        "origin": "The Federal Trade Commission's corrective advertising order against Listerine, upheld on appeal in 1977, required ten million dollars of advertising carrying a statement that the product would not prevent colds or lessen their severity.",
        "example_global": "The 2006 judgment against the American tobacco companies ordered corrective statements. The wording and the placement were litigated for a further eleven years and the statements did not appear in newspapers and on television until late 2017.",
        "example_india": "Patanjali published an unqualified apology across 67 newspapers in April 2024, reported to have cost tens of lakhs. The Supreme Court asked whether the apology was as prominent as the advertisements had been, and ordered the published pages to be placed on record within two days so that the bench could examine the size of it.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of how much of a belief a correction recovers. The only authority on record to have asked the question directly asked how big the apology was and required the newspaper pages to be filed so it could look.",
            "source": "Supreme Court of India, hearings of April 2024"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session by exposing one arm to a claim and then a correction and the other to the claim alone, and measuring belief afterwards. Nobody has published one.",
        "law": {
            "india": {"status": "restricted", "ref": "Consumer Protection Act 2019, under which the Central Consumer Protection Authority may order a misleading advertisement to be discontinued or modified and may direct corrective action."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Article 11, under which member states may require publication of a corrective statement."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024, enforcement orders which may require a corrective statement."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission corrective advertising, upheld in Warner-Lambert v FTC in 1977."}
        },
        "first_named": 1977,
        "note": "All four jurisdictions can order a correction and none of them requires it to match the reach of the claim. The single exception on record is a question from a bench. In April 2024 the Supreme Court of India asked whether an apology in sixty seven newspapers was as prominent as the advertising had been, and demanded the pages so it could measure. That is the only time any authority in this catalogue has sized a remedy against the thing it was remedying.",
        "law_family": "consumer"
    },
    {
        "id": "terms-reach-extension",
        "name": "Terms reach extension",
        "layer": "structure",
        "year": 2011,
        "year_confidence": "documented",
        "mechanism": "Terms accepted for one small thing govern disputes about an unrelated large one. The scope is set by two phrases in a definition: all disputes, and affiliates.",
        "how": "A free trial, a ticket or an account sign up carries terms requiring arbitration of every dispute with the company and anybody connected to it, with no subject limit and no expiry. Years later, in a matter with no connection to the original product, the clause is produced.",
        "ancestor": "terms-after-commitment",
        "ancestor_note": "Terms after commitment moves the disclosure behind the payment for the thing being bought. This moves the terms of one purchase across to a different purchase entirely, years later, concerning something the buyer never bought.",
        "origin": "Broad consumer arbitration clauses in the United States, which became near universal after the Supreme Court upheld class action waivers inside them in 2011.",
        "example_global": "Walt Disney Parks and Resorts argued in May 2024 that a man suing over his wife's death at a restaurant in a Florida shopping complex had given up his right to a jury, because he took a one month free trial of the company's streaming service in 2019 and bought theme park tickets through the same account in 2023. The terms required all disputes with the company or its affiliates to go to arbitration. His lawyers replied that the company was seeking to bar 150 million subscribers from ever bringing a wrongful death claim before a jury even where the facts had nothing to do with streaming.",
        "example_india": "The argument could not be made here. Consumer disputes have been held non arbitrable by the Supreme Court of India, and a consumer may bring a complaint to a consumer commission regardless of any arbitration clause in the contract.",
        "potency": {
            "status": "untested",
            "summary": "There is no effect size, because the clause does not act on a buyer's decision at all. It acts on a court, years later. The only measurable quantity is reach, and in this case that was about 150 million accounts.",
            "source": "Piccolo v Walt Disney Parks and Resorts and others, Orange County, Florida, 2024"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable. The mechanism operates in litigation years after the agreement and never in front of the person it binds.",
        "law": {
            "india": {"status": "banned", "ref": "Consumer disputes are non arbitrable. A consumer may approach a consumer commission notwithstanding an arbitration clause."},
            "eu": {"status": "banned", "ref": "Directive 93/13/EEC on unfair terms in consumer contracts, under which a term requiring a consumer to take disputes exclusively to arbitration is presumptively unfair."},
            "uk": {"status": "banned", "ref": "Consumer Rights Act 2015 Schedule 2 and section 91 of the Arbitration Act 1996, which makes such an agreement unfair in relation to small claims."},
            "us": {"status": "legal", "ref": "Federal Arbitration Act, as applied by the Supreme Court in 2011 to uphold class action waivers in consumer arbitration clauses."}
        },
        "first_named": 1993,
        "note": "Three of the four jurisdictions had already made this unenforceable against a consumer before it became standard practice in the fourth. The European unfair terms directive is from 1993, eighteen years before the American decision that made the clauses universal. In the one jurisdiction where it is enforceable, the only thing that stopped it in the case described here was public reaction, which settles nothing and leaves the clause in place.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "patanjali",
        "name": "Patanjali Ayurved",
        "sector": "Ayurvedic consumer goods",
        "reach": "One of India's largest consumer goods companies. The proceedings described here ran in the Supreme Court of India from November 2023 to August 2024.",
        "founded": 2006,
        "why_here": "The only place in this catalogue where a court measured the remedy. The Supreme Court of India asked whether an apology published in sixty seven newspapers was as prominent as the advertisements had been, and ordered the pages filed so that it could look.",
        "layers": {
            "brand": "The national alternative. Positioning the product as indigenous makes criticism of it a political position rather than a factual correction.",
            "language": "Cure. The precise word the 1954 Act was written to control, applied to diseases that Act lists by name.",
            "pricing": "Below the multinational competitor, which makes the choice thrifty and patriotic in the same movement.",
            "structure": "Classified as Ayurvedic, which places the product outside the evidence requirements that attach to a drug.",
            "interface": "Full newspaper pages, television, and a founder who is himself the medium.",
            "story": "Tradition against an imported system. The claim is not that the product performs better, it is that the alternative is the imposition."
        },
        "findings": [
            {
                "tactic": "category-escape",
                "grade": "court",
                "evidence": "The Drugs and Magic Remedies (Objectionable Advertisements) Act 1954 prohibits advertising products for the treatment of specified diseases including diabetes, heart disease, high and low blood pressure and obesity. The Supreme Court found the company's founders prima facie in violation of it. Rule 170 of the Drugs and Cosmetics Rules, introduced in 2018 specifically to regulate advertising of Ayurvedic, Siddha and Unani medicines, had been revoked by the central government, and the court criticised both the Centre and state authorities for inaction.",
                "source": "Supreme Court of India, Indian Medical Association v Union of India and others, orders of 2023 and 2024."
            },
            {
                "tactic": "unverifiable-outcome",
                "grade": "court",
                "evidence": "On 21 November 2023 the court criticised the company for circulating misleading claims and warned of a penalty of one crore rupees if it continued, and the company undertook not to make casual statements about medicinal efficacy. It issued a media statement denying misleading claims the following day. On 27 February 2024 the court issued a contempt notice, citing an advertisement in a national newspaper and a press conference at which the company claimed to have completely cured diabetes and asthma, and restrained it from advertising unsubstantiated cures.",
                "source": "Supreme Court of India, orders of 21 November 2023 and 27 February 2024."
            },
            {
                "tactic": "doubt-manufacturing",
                "grade": "court",
                "evidence": "The court also prohibited the company and its officers from disparaging any system of medicine in any medium. The petition by the Indian Medical Association described a systematic campaign against modern medicine, including statements about vaccines and oxygen supply during the second wave of the pandemic.",
                "source": "Supreme Court of India, order of 27 February 2024; Indian Medical Association petition."
            },
            {
                "tactic": "correction-asymmetry",
                "grade": "court",
                "evidence": "Two earlier affidavits of apology were rejected. The bench told the founders that this had been going on since November and that their last advertisement came in February, and that they were not so innocent as to be unaware of what was happening in court. An unqualified public apology was then published in 67 newspapers, reported to have cost tens of lakhs. The bench asked whether the apology was as prominent as the advertisements had been, and ordered the published pages to be placed on record within two days so that it could examine the size.",
                "source": "Supreme Court of India, hearings of 2 April, 16 April and 23 April 2024."
            },
            {
                "tactic": "correction-asymmetry",
                "grade": "regulator",
                "evidence": "The state licensing authority in Uttarakhand granted permission to prosecute and suspended manufacturing licences for fourteen products. The court widened the matter beyond this company to all fast moving consumer goods firms issuing misleading advertisements, naming the effect on babies, schoolchildren and older people, and turned the question on the petitioner, asking why it should not also examine doctors endorsing medicines. Contempt proceedings were closed on 13 August 2024 with a caution.",
                "source": "Uttarakhand State Licensing Authority affidavit, 2024; Supreme Court of India, order of 13 August 2024."
            }
        ],
        "cost": {
            "headline": "No fine. An apology in sixty seven newspapers and fourteen suspended licences",
            "detail": "The threatened penalty of one crore rupees per product was never imposed. The outcome was an unqualified public apology published nationally at the company's own expense, the suspension of manufacturing licences for fourteen products by a state authority, and the discharge of contempt proceedings in August 2024 with a caution against repetition."
        },
        "reading": "The most important thing in this file is a question from the bench. In April 2024 a court asked how big the apology was compared with the advertising, and ordered the newspaper pages produced so that it could measure. That is the question this entire project is built around, asked by a court, about a remedy rather than about a claim. Nowhere else in fifty eight files has any authority sized a correction against the thing it corrected. Set it beside the American tobacco judgment of 2006, which ordered corrective statements that were then litigated over for eleven years before appearing, and the contrast is the whole subject. Second, the category. The 1954 Act lists diseases by name and prohibits advertising a cure for any of them. A product classified as Ayurvedic sits outside the evidence requirements that attach to a drug, and the single rule written to govern advertising in that category was revoked before these proceedings began. That is the fourth industry in this catalogue where the answer to a rule turned out to be which box the product sits in. Third, and this cuts against the catalogue's usual finding, look at what the Supreme Court actually used. The 1954 Act does not ask whether a claim can be substantiated, which is the test everywhere else and the test that produces decades of argument. It names diseases and says you may not advertise a cure for them. That is a blunt design rule, written seventy years before anybody said the words dark pattern, and it is the provision that worked."
    },
    {
        "id": "disney",
        "name": "The Walt Disney Company",
        "sector": "Entertainment and resorts",
        "reach": "Around 150 million streaming subscribers at the relevant time, which is the number the clause in question would have covered.",
        "founded": 1923,
        "why_here": "A company argued that a free thirty day streaming trial taken in 2019 had removed a widower's right to a jury in a wrongful death action brought in 2024. The argument was withdrawn after a week of public reaction. It was never ruled on, and the clause is still in the terms.",
        "layers": {
            "brand": "Trust held by children, attached to a corporate group whose boundaries no buyer has ever seen. The brand is a character and the counterparty is a holding structure.",
            "language": "All disputes with the company or its affiliates. Eight words that set the scope, in a document nobody reads.",
            "pricing": "Free. The trial cost nothing, which is what makes the clause remarkable: no money changed hands and the terms still applied five years later.",
            "structure": "One account, one set of terms, and a definition wide enough to be produced in a case about a restaurant tenancy at a shopping complex.",
            "interface": "A sign up screen in 2019 and a ticket purchase in 2023 made through the same account.",
            "story": "Magic, which is the opposite of fine print, and is exactly why the fine print is not expected."
        },
        "findings": [
            {
                "tactic": "terms-reach-extension",
                "grade": "court",
                "evidence": "In a motion filed in May 2024 the company argued that the claimant had forfeited his right to a jury trial because he had signed up for a one month free trial of the streaming service in 2019, and had bought theme park tickets through the same account in 2023. The streaming terms require all disputes with the company or its affiliates to be resolved by arbitration. The underlying claim concerned the death of his wife, a physician, from anaphylaxis after a meal at a restaurant in a shopping complex owned by the company but run by an independent tenant.",
                "source": "Piccolo v Walt Disney Parks and Resorts and others, Orange County, Florida, motion of May 2024."
            },
            {
                "tactic": "terms-reach-extension",
                "grade": "court",
                "evidence": "The response, running to 123 pages and filed in August 2024, described the argument as bordering on the surreal and as so outrageously unreasonable and unfair as to shock the judicial conscience, and said the company was explicitly seeking to bar its 150 million subscribers from ever prosecuting a wrongful death case before a jury even where the facts had nothing to do with the streaming service.",
                "source": "Claimant's response, August 2024."
            },
            {
                "tactic": "terms-reach-extension",
                "grade": "documented",
                "evidence": "The company withdrew the motion on 20 August 2024, days after the argument became public. The chairman of its parks division said the company strove to put humanity above all other considerations and that the circumstances warranted a sensitive approach, and that it would waive its right to arbitration and let the matter proceed in court. A hearing on the motion had been listed for 2 October. No court ever ruled on whether the clause reached the claim, and the clause itself was not changed.",
                "source": "Company statement and notice of withdrawal, 20 August 2024."
            },
            {
                "tactic": "terms-reach-extension",
                "grade": "court",
                "evidence": "The claim against the company was voluntarily dismissed on 27 February 2026, with the claimant's counsel saying only that the matter had been resolved. Court records do not indicate whether any settlement was reached.",
                "source": "Orange County, Florida, docket, February 2026."
            },
            {
                "tactic": "terms-reach-extension",
                "grade": "regulator",
                "evidence": "The argument was available in only one of the four jurisdictions. Indian courts have held consumer disputes non arbitrable and a consumer may approach a consumer commission regardless of such a clause. The European unfair terms directive of 1993 treats a term requiring a consumer to use arbitration exclusively as presumptively unfair, and British statute makes such an agreement unfair in relation to small claims.",
                "source": "Directive 93/13/EEC; Consumer Rights Act 2015; Arbitration Act 1996 section 91; Indian Supreme Court authority on non arbitrability of consumer disputes."
            }
        ],
        "cost": {
            "headline": "Nothing, and no ruling",
            "detail": "No penalty, no finding and no decision on the point. The motion was withdrawn before it was heard, which means the question of whether a streaming subscription binds a claimant in an unrelated wrongful death action remains unanswered in the only jurisdiction where it could have been asked. The terms were not amended."
        },
        "reading": "Look first at what stopped this. Not a judge, not a regulator, not a rule and not a complaint to any authority. A week of public reaction, after a journalist read a motion. The company withdrew before the hearing, so nobody decided whether the clause reached the claim, and the clause remains in the terms for everybody else. Outrage removed the instance and left the mechanism precisely where it was. That is the second time in two consecutive files. An airline reversed part of a loyalty change in five weeks after hundreds of emails, and left the direction of travel unchanged. A studio withdrew a legal argument in days, and left the term unchanged. Both are usually told as victories, and both are. Neither is a precedent, and neither constrains anybody next time. A project arguing that visibility matters has to be honest about what visibility actually produced in the two clearest cases where it worked: a correction to one instance, and no change at all to the thing that generated it. Then the jurisdiction. This argument could only have been made in one of the four. Europe treated a consumer arbitration clause as presumptively unfair in 1993, eighteen years before the American decision that made such clauses standard. India holds consumer disputes non arbitrable outright. Britain makes the agreement unfair by statute for small claims. In the one place where the clause is enforceable, the question had to be settled by embarrassment, and embarrassment produced a result in one case and a rule in none."
    },
]

add(TACTICS, COMPANIES)
