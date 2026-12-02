#!/usr/bin/env python3
"""Companies 56 and 57: Aldi, the RSPCA and British Heart Foundation."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "lookalike-packaging",
        "name": "Lookalike packaging",
        "layer": "brand",
        "year": 1990,
        "year_confidence": "approximate",
        "mechanism": "The pack reminds the buyer of another product without claiming to be it. The message is not that this is that, but that it is like that, only cheaper.",
        "how": "Colour, shape, imagery and layout are taken from the brand leader while the name and logo remain the seller's own. Nobody is confused about who made it. What transfers is the impression of the original, and with it the buyer's belief about what is inside.",
        "ancestor": "identity-transfer",
        "ancestor_note": "Identity transfer attaches a person's character to a product. This attaches another product's character to a product, which costs less, because the other product already paid for the character.",
        "origin": "British supermarket own label ranges from around 1990, where private label packaging was designed to sit beside the brand leader on the shelf and to resemble it.",
        "example_global": "The Court of Appeal held on 20 January 2025 in Thatchers Cider Company v Aldi Stores that Aldi's cloudy lemon cider packaging infringed Thatchers' registered mark under section 10(3) of the Trade Marks Act 1994. Aldi admitted using the Thatchers product for benchmarking. Lord Justice Arnold held that Aldi had not intended to deceive anybody about who made the cider, but had intended to convey that its product was like the Thatchers product only cheaper, which was a transfer of the image of the mark and a riding on its coat-tails, and was not honest commercial practice. The Supreme Court refused permission to appeal.",
        "example_india": "Indian law reaches this through passing off and section 29 of the Trade Marks Act 1999, which protects a mark with a reputation against use taking unfair advantage of it. The claimant must be the brand owner. No Indian consumer instrument addresses packaging designed to resemble another product.",
        "potency": {
            "status": "observational",
            "summary": "The court inferred an unfair advantage from the fact that the imitator achieved substantial sales with no promotional spending and had produced no adequate evidence that it would have sold the same volumes without the resemblance. That is an inference drawn from the absence of a measurement rather than from one.",
            "source": "Thatchers Cider Company Ltd v Aldi Stores Ltd [2025] EWCA Civ 5"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by offering an unfamiliar product in packaging resembling a brand leader and in neutral packaging at the same price, and recording the choice and the willingness to pay. Cheap, clean and unbuilt.",
        "law": {
            "india": {"status": "restricted", "ref": "Trade Marks Act 1999 section 29 and the common law of passing off. The claimant must be the brand owner."},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2015/2436 Article 10(2)(c), unfair advantage of a mark with a reputation, together with Directive 2005/29/EC Annex I point 13."},
            "uk": {"status": "restricted", "ref": "Trade Marks Act 1994 section 10(3), as applied in Thatchers v Aldi in January 2025."},
            "us": {"status": "legal", "ref": "Lanham Act trade dress protection requires a likelihood of confusion. There is no unfair advantage limb, so a lookalike nobody is confused by is generally lawful."}
        },
        "first_named": 1994,
        "note": "The claimant here is a competitor, not a buyer. A shopper who reached for the cheaper can because it looked like the other one has no action anywhere in the four jurisdictions, and no regulator brought one. The parity clause file makes the same point from the other direction: where a practice injures a rival, somebody with standing and money turns up, and where it only acts on buyers, usually nobody does.",
        "law_family": "competition"
    },
    {
        "id": "capacity-profiling",
        "name": "Capacity profiling",
        "layer": "structure",
        "year": 2009,
        "year_confidence": "documented",
        "mechanism": "The seller estimates how much more this particular person could be induced to part with, using information the person did not provide, and sets the approach to that figure.",
        "how": "Records are sent to an outside firm which scores each person for wealth, property, income and likely legacy, with gaps filled by matching against other sources. The score decides who is contacted, how often and for how much. Nothing is said to the person, because the output is an instruction to the fundraiser rather than an offer to the donor.",
        "ancestor": "personalised-pricing",
        "ancestor_note": "Personalised pricing estimates what a buyer will pay for a thing and charges that. This estimates what a person could be persuaded to give when there is no thing and no price at all, which removes the last number anybody could have compared.",
        "origin": "British charity fundraising. The Information Commissioner found that one charity had been wealth screening since at least 2009 and another since 2010.",
        "example_global": "The Information Commissioner fined the RSPCA 25,000 pounds and the British Heart Foundation 18,000 pounds in December 2016. Both had employed wealth management companies to analyse the financial status of supporters and estimate how much more they could be persuaded to give. The RSPCA had repeatedly screened all seven million of its supporters without their consent since 2010 and told the regulator it had no plans to stop. The Commissioner said donors had not been informed and were therefore unable to consent or object.",
        "example_india": "The Digital Personal Data Protection Act 2023 requires consent for the processing of personal data and contains no exemption for fundraising. No Indian enforcement on donor profiling has been reported.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what a wealth score does to the amount asked for or the amount given. The regulator established that the scoring happened and that donors were not told, and measured nothing about what it produced.",
            "source": "Information Commissioner's Office monetary penalty notices, December 2016"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable here. The mechanism runs on records a researcher would have to assemble before they could study it.",
        "law": {
            "india": {"status": "restricted", "ref": "Digital Personal Data Protection Act 2023, which requires consent and contains no fundraising exemption."},
            "eu": {"status": "restricted", "ref": "Regulation 2016/679 Articles 5, 6 and 14, requiring a lawful basis and notification where data is obtained from another source, with an absolute right to object to profiling for marketing under Article 21(2)."},
            "uk": {"status": "restricted", "ref": "Data Protection Act 1998 as applied in the 2016 and 2017 penalties, now the UK General Data Protection Regulation and the Data Protection Act 2018."},
            "us": {"status": "legal", "ref": "Prospect research is standard practice in American fundraising and is not restricted at federal level."}
        },
        "first_named": None,
        "note": "The instrument that reached this names nothing. The first data protection principle requires processing to be fair, and a regulator applied it to an operation no rule had ever described. That is the third general standard in this catalogue to reach a practice a list would have missed, after section 140A of the Consumer Credit Act and the Consumer Duty.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "aldi",
        "name": "Aldi",
        "sector": "Grocery retail",
        "reach": "Around a thousand stores in the United Kingdom. The case described here ran to the Court of Appeal, and the Supreme Court refused permission to appeal further.",
        "founded": 1946,
        "why_here": "A court found that a company had deliberately designed packaging to remind shoppers of another product, accepted that it had not intended to deceive anybody, and held it liable anyway. The buyer was never confused and the buyer never sued.",
        "layers": {
            "brand": "Own labels throughout, so the shopper always knows exactly who the seller is. That is precisely what makes this case unusual.",
            "language": "A house brand name in the house style, on a can that otherwise resembles somebody else's.",
            "pricing": "Cheaper, and the resemblance is what makes cheaper read as comparable rather than as inferior.",
            "structure": "One own label line in each category, placed where the brand leader would sit in any other shop.",
            "interface": "The shelf. Colour and shape are read in under a second and the name is read second, if at all.",
            "story": "The same thing without the marketing budget. The claim is about the shopper's judgement rather than about the product."
        },
        "findings": [
            {
                "tactic": "lookalike-packaging",
                "grade": "court",
                "evidence": "The Court of Appeal held on 20 January 2025 that Aldi's Taurus cloudy lemon cider packaging infringed Thatchers' registered mark under section 10(3) of the Trade Marks Act 1994, reversing the Intellectual Property Enterprise Court. Aldi admitted having used the Thatchers product for benchmarking. Lord Justice Arnold held that Aldi's purpose was not to deceive anybody about origin but to convey that its product was like the Thatchers product only cheaper, which amounted to a transfer of the image of the mark and a riding on its coat-tails, and was not honest commercial practice.",
                "source": "Thatchers Cider Company Ltd v Aldi Stores Ltd [2025] EWCA Civ 5, 20 January 2025."
            },
            {
                "tactic": "lookalike-packaging",
                "grade": "court",
                "evidence": "The court held it was entirely possible to convey that a drink is lemon flavoured without so close a resemblance, since other products on the market did so, and that the similarity therefore could not be coincidental. It found that Aldi had achieved substantial sales without promotional spending and had produced no adequate evidence that it would have sold the same volumes without the resemblance, and inferred an unfair advantage from that.",
                "source": "Thatchers Cider Company Ltd v Aldi Stores Ltd [2025] EWCA Civ 5."
            },
            {
                "tactic": "lookalike-packaging",
                "grade": "court",
                "evidence": "What the court did not find is as important. There was no likelihood of confusion and no passing off, and those findings were never appealed. There was no detriment or tarnishment either, even though the Aldi product did not contain real lemon juice, because consumers would most likely read a quality difference as the reason it was cheaper.",
                "source": "Thatchers Cider Company Ltd v Aldi Stores Ltd [2025] EWCA Civ 5; Intellectual Property Enterprise Court judgment, January 2024."
            },
            {
                "tactic": "lookalike-packaging",
                "grade": "court",
                "evidence": "Aldi sought permission to appeal to the Supreme Court, arguing that the Court of Appeal had stretched trade mark law by punishing mere imitation and had misapplied the statutory defences. Permission was refused, leaving the Court of Appeal's reasoning as the settled position.",
                "source": "Supreme Court refusal of permission to appeal, 2025."
            }
        ],
        "cost": {
            "headline": "No fine, no penalty, and nothing for any buyer",
            "detail": "The dispute concerned a product launched in May 2022, went to trial in the Intellectual Property Enterprise Court in November 2023, produced a first instance judgment for Aldi in January 2024, was reversed on 20 January 2025 and ended with a refusal of permission to appeal. The remedy runs between two companies. No regulator took part at any stage and no shopper recovered anything."
        },
        "reading": "Three things, and the first is unusual enough to carry the file. The court accepted that Aldi did not intend shoppers to be confused about who made the cider, and held it liable anyway. The wrong was taking the image, not misleading anybody about origin. Nearly every consumer instrument in this catalogue requires somebody to have been misled before it can start, and this one does not, which is why it is a trade mark provision rather than a consumer one. Second, look at who brought it. A competitor, because a competitor has standing, a motive and the money to appeal twice. A shopper who reached for the cheaper can because it looked like the expensive one has no action in any of the four jurisdictions, and no regulator opened anything. That is the parity clause finding in reverse: where a practice injures a rival, somebody well resourced appears; where it only acts on buyers, usually nobody does. Third, and most useful to this project, look at how the effect was established. There is no experiment in this judgment. The court reasoned that Aldi had sold a great deal with no promotional spending, that it had not shown it would have done so without the resemblance, and that an unfair advantage could be inferred from that. The burden fell on the party holding the information, and the absence of a measurement counted against them rather than for them. Set that against the Financial Conduct Authority, which built a trading application and ran nine thousand people through it. Two routes to a finding about what a design does, and one of them costs nothing at all."
    },
    {
        "id": "charities",
        "name": "The RSPCA and the British Heart Foundation",
        "sector": "Charity fundraising",
        "reach": "One charity screened all seven million of its supporters. The other supplied records on several million people to outside firms between 2010 and 2014. Eleven more charities were fined the following year.",
        "founded": 1824,
        "why_here": "The arithmetic in this file is the same as the arithmetic in the gambling file. An organisation estimated how much a particular person could be induced to part with and calibrated its approach to the answer. Nobody expects to find that here, which is exactly why it belongs.",
        "layers": {
            "brand": "Trust in its strongest available form. The giver assumes the organisation has no interest other than the cause.",
            "language": "Supporter, not donor and certainly not customer. A word that makes the relationship an identity rather than a transaction.",
            "pricing": "No price exists. The amount asked for is set per person, from a score, and the person sees neither.",
            "structure": "Supporter records sent to outside wealth management firms, scored for wealth, property and likely legacy, with gaps filled by matching against other sources.",
            "interface": "A letter or a telephone call, arriving at a frequency the score decides.",
            "story": "Generosity, which is the one motive nobody thinks to audit."
        },
        "findings": [
            {
                "tactic": "capacity-profiling",
                "grade": "regulator",
                "evidence": "The Information Commissioner fined the RSPCA 25,000 pounds and the British Heart Foundation 18,000 pounds in December 2016. Both had employed wealth management companies to analyse the financial status of supporters in order to estimate how much more money they could be persuaded to give. The Commissioner said donors had not been informed of the practices and were therefore unable to consent to them or object, and that the millions of people who give their time and money to good causes would be saddened to learn that their generosity was not enough.",
                "source": "Information Commissioner's Office monetary penalty notices, December 2016."
            },
            {
                "tactic": "capacity-profiling",
                "grade": "regulator",
                "evidence": "The scale and duration were established. The RSPCA repeatedly screened all seven million of its supporters without consent, had done so since 2010, and told the regulator during the investigation that the practice was common and that it had no plans to stop. The British Heart Foundation had screened since at least 2009 and between April 2010 and August 2014 provided wealth management companies with records containing the personal data of several million people. In one documented case a man's details, taken when he bought pet insurance in 2005, were sent two years later to a firm specialising in legacy prediction and passed on at least four times to build a wealth score.",
                "source": "Information Commissioner's Office investigation findings, December 2016; contemporaneous reporting."
            },
            {
                "tactic": "capacity-profiling",
                "grade": "regulator",
                "evidence": "Scoring was only one of three findings. Both charities also traced and targeted new or lapsed donors by piecing together information obtained from other sources, including obtaining telephone numbers without consent, and traded personal details with other charities, which the regulator described as creating a massive pool of donor data for sale. Eleven further charities were fined a total of 138,000 pounds in April 2017, among them Cancer Research, the NSPCC, Guide Dogs and Oxfam.",
                "source": "Information Commissioner's Office penalties, December 2016 and April 2017."
            },
            {
                "tactic": "capacity-profiling",
                "grade": "regulator",
                "evidence": "The Commissioner said the penalties could have been up to ten times higher and that she had exercised her discretion to impose lower ones, noting that contributions people had made to good causes would otherwise be used to pay a regulator's fine. Neither charity appealed. The British Heart Foundation's chief executive said even a successful appeal would cost more than the penalty, and both took the standard 20 per cent early payment reduction, bringing the sums to 20,000 and 14,400 pounds.",
                "source": "Information Commissioner's statements, December 2016; charity statements, December 2016."
            },
            {
                "tactic": "capacity-profiling",
                "grade": "documented",
                "evidence": "The investigation did not begin with a regulator or a complaint. It followed newspaper reporting in 2015 that was itself prompted by the death of a 92 year old poppy seller who had been overwhelmed by charity solicitations. That reporting also produced a government inquiry, a reform of the fundraising rules and a new fundraising regulator.",
                "source": "Contemporaneous reporting, 2015 to 2017; Information Commissioner's Office acknowledgement of the source of the investigation."
            }
        ],
        "cost": {
            "headline": "43,000 pounds, reduced to 34,400, from an organisation that screened seven million people",
            "detail": "Twenty five thousand pounds and eighteen thousand pounds, each cut by a fifth for early payment. The regulator stated that the maximum available was up to ten times higher and that she chose not to use it. Neither charity appealed, and both said the reason was that appealing would cost more than paying. A further 138,000 pounds was imposed across eleven charities in April 2017."
        },
        "reading": "Put this file beside the gambling one and read the two calculations next to each other. An operator knew a customer was an NHS worker earning 1,400 pounds a month and set their monthly deposit cap at 1,300. A charity took a man's details when he bought pet insurance, sent them to a firm that predicts legacies, and built a score for how much he might eventually leave. One of those organisations is in the least trusted industry in this catalogue and the other in the most trusted, and the arithmetic is identical: estimate the capacity, calibrate the approach, tell the person nothing. The second point is about the instrument. No rule anywhere names wealth screening. The regulator reached it through the first data protection principle, which says only that processing must be fair. That is now the third general standard in this catalogue to reach something no list contained, after section 140A of the Consumer Credit Act and the Consumer Duty, and the pattern is becoming hard to ignore: the provisions that catch unanticipated design are the ones that describe nothing in particular. Third, the penalty arithmetic. The Commissioner said she could have fined ten times more and chose not to, partly because the money comes from donations, which is a defensible decision with an awkward consequence. Neither charity appealed, both saying an appeal would cost more than the fine. A penalty small enough to pay without argument is a penalty that is never tested, so the law on the practice never develops, and the next organisation has nothing to read. Last, where the detection came from. Not a regulator sweeping, not a complaints line, not an audit. A newspaper, following the death of a ninety two year old woman overwhelmed by letters. That is now the sixth time in this catalogue that the thing which found the problem was a journalist or a researcher rather than any part of the enforcement system."
    },
]

add(TACTICS, COMPANIES)
