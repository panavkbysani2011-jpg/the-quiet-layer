#!/usr/bin/env python3
"""Companies 49 to 51: Microsoft, Airbnb, the review economy."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "support-withdrawal",
        "name": "Support withdrawal",
        "layer": "structure",
        "year": 2014,
        "year_confidence": "documented",
        "mechanism": "The object keeps working and stops being safe to use. Nothing is taken from the thing the buyer owns. What ends is a service they did not know they were renting.",
        "how": "Security updates stop on an announced date. The hardware still runs and the software still opens. The only change is that defects found afterwards are never fixed, so the owner must replace the machine, pay for an extension, or accept a risk they have no way to evaluate.",
        "ancestor": "planned-obsolescence",
        "ancestor_note": "Planned obsolescence shortens the life of the object. This leaves the object untouched and shortens the life of the thing that makes it usable, which is cheaper to do and leaves nothing for anybody to inspect.",
        "origin": "Support for Windows XP ended on 8 April 2014 with a large share of the installed base still running it. The pattern has repeated on a published schedule since.",
        "example_global": "Support for Windows 10 ended on 14 October 2025. Consumers could buy one further year of critical and important security updates for 30 dollars, or obtain it without payment by syncing settings or spending loyalty points, with the programme itself ending on 13 October 2026. Businesses were charged 61 dollars for the first year, 122 for the second and 244 for the third. Windows 10 was running on about 41 per cent of the world's personal computers a week before the deadline.",
        "example_india": "No Indian instrument requires a minimum support period for software or for a connected device. The E-Waste (Management) Rules 2022 govern what happens to the machine afterwards rather than the decision that produces it.",
        "potency": {
            "status": "observational",
            "summary": "Windows 10's share of personal computers fell from about 46 per cent at the end of September 2025 to about 41 per cent a fortnight later as the deadline approached. That is a migration rate rather than an effect size.",
            "source": "StatCounter figures reported October 2025; Microsoft lifecycle documentation"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The decision is taken over months by somebody weighing a risk they cannot size against the price of a machine.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2019/770 requires updates for the period a consumer may reasonably expect, and Regulation (EU) 2023/1670 requires security updates for a defined minimum period after a device leaves the market."},
            "uk": {"status": "restricted", "ref": "Product Security and Telecommunications Infrastructure Act 2022, in force from 29 April 2024, which requires manufacturers of connectable products to publish a defined minimum security update period."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2019,
        "note": "The cleanest natural experiment in this catalogue. One company, one product, one date, and two prices for continued security: nothing inside the European Economic Area and thirty dollars outside it, with the company attributing the European position to European law. Everything else here compares jurisdictions across years. This compares them on the same afternoon.",
        "law_family": "consumer"
    },
    {
        "id": "reciprocal-rating",
        "name": "Reciprocal rating",
        "layer": "interface",
        "year": 1995,
        "year_confidence": "approximate",
        "mechanism": "Each party can see the other's rating before writing their own, so a negative review invites a negative reply. The design does not suppress bad experiences, it suppresses reports of them.",
        "how": "Both sides rate and both ratings publish on submission. The second reviewer therefore knows what has been said about them and what disagreeing will cost. What appears is not a record of the experience. It is the outcome of a negotiation neither party agreed to have.",
        "ancestor": "authority-borrowing",
        "ancestor_note": "Authority borrowing takes credibility from an outside body with no stake in the sale. This takes it from the other party to the transaction, who has a direct interest in what is said and a guaranteed right of reply.",
        "origin": "Two sided feedback on online marketplaces from the middle of the 1990s, where buyer and seller each rated the other and each could read the other's rating before writing their own.",
        "example_global": "Airbnb changed to a simultaneous reveal system in July 2014, publishing nothing until both parties had submitted or the fourteen day window closed. The change was run as a field experiment against the old design and published in Marketing Science in 2021. It increased the number of reviews, lowered average ratings, reduced the correlation between the two parties' ratings, produced a pronounced rise in two, three and four star reviews and a fall in one star reviews, which the authors attribute to retaliation disappearing from both ends.",
        "example_india": "Indian ride hailing, delivery and marketplace applications all run two sided ratings, and in several of them a worker's access to work depends on theirs. No Indian instrument addresses the design of a rating system. The 2023 guidelines reach reviews that are false and say nothing about reviews that were never written.",
        "potency": {
            "status": "published",
            "summary": "A randomised field experiment on a live platform found that hiding each side's rating until both were submitted raised review rates, lowered average ratings and reduced the correlation between the two ratings, with more two to four star reviews and fewer one star ones.",
            "source": "Fradkin, Grewal and Holtz 2021, Marketing Science 40(6), 1013 to 1029"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by having participants rate a counterparty who will or will not see the rating before responding. One session, and the result is already known, which makes it a good calibration test rather than a discovery.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Directive 2019/2161 bans fake reviews and requires traders to state how they verify that reviews come from real purchasers. It says nothing about the design of the system."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024, which makes publishing fake reviews a banned practice. It says nothing about the design of the system."},
            "us": {"status": "restricted", "ref": "16 CFR Part 465, which reaches fake and suppressed reviews. It says nothing about the design of the system."}
        },
        "first_named": None,
        "note": "Every instrument in all four jurisdictions is pointed at reviews that are false. None is pointed at the reviews that were never written. The only organisation that has measured the difference is the platform itself, and the result is that both the number of middling reviews and the number of very bad ones move when the design changes, in opposite directions, which nobody would have guessed without running it.",
        "law_family": "consumer"
    },
    {
        "id": "review-manufacturing",
        "name": "Review manufacturing",
        "layer": "brand",
        "year": 2004,
        "year_confidence": "approximate",
        "mechanism": "The signal buyers trust most is the one they believe came from other buyers. Producing it costs less than earning it.",
        "how": "Reviews are written, bought, incentivised, or solicited only from customers already known to be satisfied. Unfavourable ones are removed, buried, or deterred with legal threats. Nothing on the page carries a label, because the page is a record of what other people said and that is the whole of its value.",
        "ancestor": "idealised-imagery",
        "ancestor_note": "Idealised imagery shows the product in a condition it will never be in. This shows the response to the product in a distribution it does not have.",
        "origin": "Consumer review platforms from the middle of the 2000s, and a service industry supplying reviews that grew up alongside them.",
        "example_global": "The Federal Trade Commission's rule on consumer reviews and testimonials, 16 CFR Part 465, was approved on 14 August 2024 and took effect on 21 October 2024, carrying civil penalties of up to 51,744 dollars per violation. It bars fake and AI generated reviews, paying for a particular sentiment, undisclosed insider reviews, company controlled sites presented as independent, suppression of negative reviews through unfounded legal threats or intimidation, fake indicators of social media influence, and fabricated trust attributes. Liability extends across sellers, platforms and intermediaries on a knew or should have known standard.",
        "example_india": "The Bureau of Indian Standards published IS 19000 on online consumer reviews in November 2022. It is a voluntary standard operating by self declaration, and it is the only Indian instrument addressing the subject directly.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what a manufactured distribution of reviews does to a purchase against a genuine one. The nearest controlled work is the Airbnb experiment, which measured the opposite problem.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by showing the same product with a genuine distribution of ratings and with the unfavourable tail removed, and recording the purchase. One screen, and it directly measures what suppression is worth.",
        "law": {
            "india": {"status": "grey", "ref": "IS 19000:2022 is voluntary. Consumer Protection Act 2019 section 2(47) reaches a false representation."},
            "eu": {"status": "restricted", "ref": "Directive 2019/2161, applicable from 28 May 2022, which bans fake reviews and requires traders to state how they verify them."},
            "uk": {"status": "banned", "ref": "Digital Markets, Competition and Consumers Act 2024, under which publishing fake reviews became a banned practice from April 2025."},
            "us": {"status": "banned", "ref": "16 CFR Part 465, effective 21 October 2024."}
        },
        "first_named": 2019,
        "note": "Four jurisdictions, four instruments, all arriving between 2019 and 2025, which makes this the fastest moving area in the catalogue. Every one of them is pointed at reviews that are false. None requires a seller to publish how many reviews it received against how many it displays, which is the single figure that would make suppression visible. The provision in the American proposal that would have reached the reuse of a genuine review on a different product was dropped from the final rule.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "microsoft",
        "name": "Microsoft",
        "sector": "Operating systems",
        "reach": "Windows 10 was running on about 41 per cent of the world's personal computers a week before support ended, which is roughly 600 million machines.",
        "founded": 1975,
        "why_here": "The cleanest natural experiment anywhere in this catalogue. One company, one product, one date, and two prices for continued security: nothing inside the European Economic Area and thirty dollars outside it, because of a difference in law.",
        "layers": {
            "brand": "The default. Almost nobody chose this operating system. It arrived with the machine.",
            "language": "End of support. A phrase describing the withdrawal of a service rather than the ending of a product, and it is entirely accurate, because the product does not end.",
            "pricing": "Thirty dollars for one more year of security, or nothing if the owner syncs their settings or spends loyalty points, or nothing at all if they live in the European Economic Area.",
            "structure": "Hardware requirements for the successor that a large part of the installed base cannot meet, so for those machines the upgrade path is a purchase.",
            "interface": "A notification on a working computer telling its owner that the computer is now a risk.",
            "story": "Security. The reason given is true, it is why the updates exist, and it is also why the machine has to be replaced."
        },
        "findings": [
            {
                "tactic": "support-withdrawal",
                "grade": "observed",
                "evidence": "Support ended on 14 October 2025, announced in 2023. Consumers could enrol in one further year of critical and important security updates until 13 October 2026, for 30 dollars or without payment by syncing settings or spending loyalty points. No new features, bug fixes or technical support were included. Businesses were charged 61 dollars for one year, 122 for a second and 244 for a third.",
                "source": "Microsoft lifecycle documentation and announcements, 2023 to 2025."
            },
            {
                "tactic": "support-withdrawal",
                "grade": "audit",
                "evidence": "Consumer and environmental groups estimate that up to 400 million machines cannot upgrade to the successor because of requirements for a hardware security module, secure boot and processors from 2018 onwards. The figure is a projection derived from compatibility baselines rather than a count published by the company, and is recorded here as an estimate. Windows 10 ran on about 41 per cent of personal computers in early October 2025, down from about 46 per cent a fortnight earlier.",
                "source": "Public Interest Research Group and Environment America, 2025; StatCounter market share data, September and October 2025."
            },
            {
                "tactic": "support-withdrawal",
                "grade": "regulator",
                "evidence": "In September 2025 the company granted a free year of extended security updates to Windows 10 users in the European Economic Area, which consumer and repair groups attributed directly to European consumer law. Users in the United States and other regions had to pay or enrol through the alternative routes. A repair campaigner said the move proved that extending support beyond the cutoff was possible.",
                "source": "Microsoft announcement, September 2025; EuroConsumers and Repair.eu statements, 2025."
            },
            {
                "tactic": "planned-obsolescence",
                "grade": "audit",
                "evidence": "EuroConsumers noted the operating system was being phased out on a much shorter timeline than in the past, four years after its successor launched. Environment America and allied groups warned the decision could affect up to 400 million computers and produce a large volume of electronic waste.",
                "source": "EuroConsumers and Environment America statements, October 2025."
            }
        ],
        "cost": {
            "headline": "Nothing, to the company",
            "detail": "No regulator in any of the four jurisdictions has taken enforcement action. The European free year was granted rather than ordered. The costs that exist fall on owners of machines that still work, either as thirty dollars, or as the price of a replacement, or as a security risk they have no means of assessing."
        },
        "reading": "Everything else in this catalogue compares one company across four jurisdictions at different times, with different products and different years, and has to apologise for the comparison. This one compares the same company, the same product and the same date across a legal boundary. On one side of it a year of continued security cost nothing and the company said European law was the reason. On the other side it cost thirty dollars or a new computer. Whatever else the European digital content and ecodesign rules have achieved, that is a design change attributable to a rule, with a counterfactual running at the same moment, and there is nothing else like it in these forty nine files. The second point is harder and more useful. Nothing here is deceptive. The warning is true, the updates really do stop, the date was published two years in advance and repeated constantly, and the hardware requirements were documented before any of it. A buyer informed perfectly, in writing, with years of notice, still ends up with a working machine that cannot safely be used. If disclosure were the remedy this catalogue keeps hoping for, this is the case where it should have worked, and the outcome was six hundred million machines and a deadline. Third, note what the European rules actually require. They do not prohibit ending support. They require a minimum period and require it to be stated. Once again the instrument that bit is the one that asks for a number."
    },
    {
        "id": "airbnb",
        "name": "Airbnb",
        "sector": "Short term accommodation",
        "reach": "Several million listings worldwide. The review system described here covers the whole platform and was changed across all of it in 2014.",
        "founded": 2008,
        "why_here": "The only company in this catalogue that ran a randomised controlled experiment on its own interface, changed the design because of the result, and allowed the result to be published in a peer reviewed journal. That is precisely what this project's scorecard asks a seller to do, and it has been done once.",
        "layers": {
            "brand": "Trust between strangers, manufactured out of a number. The company's product is the willingness of one person to sleep in another's house.",
            "language": "Superhost, verified, sparkling clean. Vocabulary that converts a rating into a status.",
            "pricing": "A nightly rate, then a cleaning fee, then a service fee, assembled in that order.",
            "structure": "Both parties rate each other, which means the person being reviewed is also a reviewer.",
            "interface": "A score out of five that is almost always five, which makes four a complaint.",
            "story": "Somebody's home. The frame makes a complaint feel personal rather than commercial, which is the part the rating system then has to work against."
        },
        "findings": [
            {
                "tactic": "reciprocal-rating",
                "grade": "documented",
                "evidence": "Before July 2014 each review was published to the counterparty and to the public as soon as it was submitted, within a thirty day window. The second reviewer could therefore read what had been written about them before writing their own, which left open retaliation and strategic reciprocity in both directions.",
                "source": "Fradkin, Grewal and Holtz 2021, Marketing Science 40(6), 1013 to 1029."
            },
            {
                "tactic": "reciprocal-rating",
                "grade": "documented",
                "evidence": "From July 2014 the company ran a simultaneous reveal system as a randomised field experiment against the old design, with a fourteen day window and nothing published until both parties had submitted or the window closed. The treatment increased the number of reviews, lowered average ratings, reduced the correlation between the two parties' ratings, produced a pronounced rise in two, three and four star reviews, and produced a fall in one star reviews. The authors attribute the last of these to retaliatory one star ratings disappearing along with the retaliation.",
                "source": "Fradkin, Grewal and Holtz 2021, Marketing Science 40(6), 1013 to 1029."
            },
            {
                "tactic": "reciprocal-rating",
                "grade": "documented",
                "evidence": "The same authors found that retaliation was not the largest problem. The biggest source of inefficiency in the system was sorting into reviews: people who submit reviews have systematically better experiences than people who do not, so negative experiences are underreported. Retaliation and strategic reciprocity were documented in the control group and had small effects on the distribution of ratings by comparison.",
                "source": "Fradkin, Grewal and Holtz, The Determinants of Online Review Informativeness, 2018."
            },
            {
                "tactic": "review-manufacturing",
                "grade": "documented",
                "evidence": "A second experimental arm offered guests a 25 dollar coupon in exchange for submitting a review. Review rates rose. Later work by the same authors concluded that positivity bias in incentivised ratings may be worse than in ratings given without an incentive.",
                "source": "Fradkin and Holtz, Do Incentives to Review Help the Market, 2022."
            },
            {
                "tactic": "drip-pricing",
                "grade": "observed",
                "evidence": "The nightly rate is the figure used for searching, sorting and comparison. The cleaning fee and the service fee are added afterwards, and for short stays they can be a large share of the total.",
                "source": "Platform checkout flow, observed 2026."
            }
        ],
        "cost": {
            "headline": "Nothing, and nothing was alleged",
            "detail": "No regulator in India, the European Union, the United Kingdom or the United States has examined the design of a rating system. The change described here was made by the company, tested by the company, and published by researchers two of whom worked there."
        },
        "reading": "This is the most useful file in the catalogue for the project's own method, and almost none of it is about persuasion. Four things follow from it. First, somebody measured. A company took a live interface, randomised a change across millions of transactions, measured the result and then published it. Together with the Financial Conduct Authority's trading application in 2024, that is twice in fifty one files that anybody has run a controlled experiment on a real interface and made the numbers public. Second, the result was not predictable. Hiding each side's rating until both were in produced more two, three and four star reviews and fewer one star reviews at the same time. Both of those movements are towards accuracy and they point in opposite directions. Nobody argued for that in advance, and nobody could have, which is the entire argument for measuring rather than reasoning. Third, and this one is a warning rather than an encouragement, the dominant bias was not the one everybody was worried about. Retaliation was real and small. The large effect was sorting: the people who bother to review are the people who had a better time. This project recruits volunteers for a study about shopping, and the Airbnb finding says plainly that who turns up will distort the result more than anything those people do once they arrive. The report should give participation and non participation, not only results. Fourth, the coupon arm. Paying people to respond made the positivity bias worse rather than better. If this project offers any incentive for taking part, that applies directly and should be stated before the data is collected rather than after."
    },
    {
        "id": "reviews",
        "name": "The review economy",
        "sector": "Online reviews",
        "reach": "Every sector in this catalogue that sells online. The fifth entry here that is a practice rather than a company, and in this case necessarily so: the American rule extends liability to sellers, platforms, intermediaries and the writers, because no single party does the whole of it.",
        "founded": 2004,
        "why_here": "Four jurisdictions wrote rules about this between 2019 and 2025, which makes it the fastest moving subject in the catalogue. Every one of those rules is pointed at reviews that are false, and none of them is pointed at the reviews that were never written.",
        "layers": {
            "brand": "Other people. The only endorsement a buyer treats as disinterested, and therefore the only one worth manufacturing.",
            "language": "Verified purchase, most helpful, top review. Labels that sort the page while appearing to describe it.",
            "pricing": "Reviews are bought and sold. A service industry exists on both sides, supplying favourable ones and removing unfavourable ones.",
            "structure": "The seller solicits from customers it already knows are satisfied, which produces a genuine set of reviews with a false distribution.",
            "interface": "A star average, which collapses a distribution into one number and hides the shape of it.",
            "story": "Consensus. A product with four hundred reviews feels settled, and the feeling is produced by the count rather than the content."
        },
        "findings": [
            {
                "tactic": "review-manufacturing",
                "grade": "regulator",
                "evidence": "The Federal Trade Commission approved its rule on consumer reviews and testimonials on 14 August 2024, with effect from 21 October 2024 and civil penalties of up to 51,744 dollars per violation. It prohibits fake and AI generated reviews, paying or incentivising a particular sentiment, undisclosed insider reviews, presenting a company controlled site as independent, suppressing negative reviews through unfounded legal threats or intimidation, trading in fake indicators of social media influence, and fabricated trust attributes. Liability reaches anyone in the chain who knew or should have known.",
                "source": "Federal Trade Commission, 16 CFR Part 465, effective 21 October 2024."
            },
            {
                "tactic": "review-manufacturing",
                "grade": "regulator",
                "evidence": "The rule also bars a business from misrepresenting that the reviews shown on its site are all or most of those submitted, where reviews have been suppressed on the basis of their rating or sentiment. Removal remains permitted for defamatory, abusive, confidential or clearly false content, applied equally regardless of sentiment.",
                "source": "16 CFR Part 465, section 465.7."
            },
            {
                "tactic": "review-manufacturing",
                "grade": "regulator",
                "evidence": "One provision did not survive. The proposed rule contained a section addressing the reuse of a review written about one product so that it appears to concern a substantially different one. It was dropped from the final version, which means a genuine review of one item may still be displayed against another.",
                "source": "Federal Trade Commission, proposed rule July 2023 and final rule August 2024."
            },
            {
                "tactic": "review-manufacturing",
                "grade": "regulator",
                "evidence": "Europe moved first. Directive 2019/2161, applicable from 28 May 2022, bans fake reviews and requires a trader displaying reviews to state how it verifies that they come from people who actually bought the product. The United Kingdom made publishing fake reviews a banned practice under the Digital Markets, Competition and Consumers Act 2024 from April 2025.",
                "source": "Directive (EU) 2019/2161; Digital Markets, Competition and Consumers Act 2024."
            },
            {
                "tactic": "review-manufacturing",
                "grade": "audit",
                "evidence": "India has a standard rather than a rule. The Bureau of Indian Standards published IS 19000 on online consumer reviews in November 2022, setting out principles for collection, moderation and publication. It is voluntary and operates by self declaration.",
                "source": "Bureau of Indian Standards, IS 19000:2022, November 2022."
            }
        ],
        "cost": {
            "headline": "Unknown, because the rules are too new",
            "detail": "The American rule has been in force since October 2024 with penalties of up to 51,744 dollars per violation, the British ban since April 2025, and the European requirement since May 2022. No published assessment of what any of them has changed exists yet, in any of the four jurisdictions."
        },
        "reading": "Set this file next to the Airbnb one, because together they say something neither says alone. Four jurisdictions wrote rules about reviews between 2019 and 2025, which by the standards of this catalogue is instantaneous. All four aim at falsity: reviews invented, reviews bought, reviews written by staff, reviews removed by threat. The one piece of actual measurement anybody has done on a real reputation system found that falsity was not the main distortion. The main distortion was that people who had a better experience are more likely to write about it. A seller who invents nothing, buys nothing, deletes nothing and simply asks only its happy customers to review has produced a false distribution out of entirely genuine reviews, and has broken no rule in any of the four. That is route four of this catalogue arriving in a new sector: fakery leaves a trace, and silence does not. There is one number that would close it, and none of the four instruments asks for it. How many reviews were submitted, and how many are displayed. The American rule gets closest, by prohibiting a seller from claiming the shown reviews are all of them, which is a prohibition on a sentence rather than a requirement to publish a figure. A seller who simply never makes the claim is outside it."
    },
]

add(TACTICS, COMPANIES)
