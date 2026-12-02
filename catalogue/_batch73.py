#!/usr/bin/env python3
"""Companies 69 to 73: Netflix, Spotify, Nike, Flipkart, Bayer.

The second tier. Five more mechanisms the catalogue had no entry for: a product
whose packaging is different for every buyer, a payment that is not a payment,
a factual claim reclassified as participation in public debate, a compliance
check carried out by the party being checked, and a regulator's approval used
as a shield against the people the product harmed.

Also resolves three of the four orphan tactics. Charm pricing, false urgency
and unrequested addition were cited by no company before this batch. All three
land on Flipkart, which is the right home for them because two of the three are
live in the simulator and the Indian regulator has named all three by name.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "per-person-packaging",
        "name": "Per person packaging",
        "layer": "interface",
        "year": 2017,
        "year_confidence": "documented",
        "mechanism": "The same item is shown to different buyers wearing different packaging, chosen by a model trained on what each buyer has previously opened. No two shelves are the same, so no two buyers can compare what they were shown.",
        "how": "A pool of candidate images is held for each title. An online learning algorithm picks one per buyer per context and records whether it led to a play. Price, description and the item itself are identical. Only the picture changes, and the picture is the part that decides.",
        "ancestor": "personalised-pricing",
        "ancestor_note": "Personalised pricing changes the number each buyer sees and is regulated in three of the four jurisdictions, because a number is comparable and a difference in it is a harm somebody can name. This changes the picture and leaves the number alone, which is why nothing reaches it.",
        "origin": "Netflix, described in its own engineering publications from December 2017, having moved from finding one best image for the whole audience to finding one best image per member using contextual bandits.",
        "example_global": "The company reports a pool of up to a few dozen candidate images per title, with later work describing a range from four to more than forty options depending on the title, and more than 20 million personalised image requests a second at peak. Its published example is a comedy viewer seeing Robin Williams on the artwork for Good Will Hunting while a viewer of romance sees a couple.",
        "example_india": "The system runs in India as it does everywhere, with artwork varied by region as well as by viewer. No Indian instrument addresses it. The Central Consumer Protection Authority's thirteen named dark patterns of November 2023 are all about what is added, hidden, timed or worded, and none is about what is shown.",
        "potency": {
            "status": "published",
            "summary": "The seller ran the controlled comparison itself and published the method. Personalised artwork selection was tested against unpersonalised artwork selection in a live experiment and produced what the company describes as a significant lift in its core metrics, with the largest gain where the member had no prior interaction with the title. The absolute figures were not released.",
            "source": "Chandrashekar, Amat, Basilico and Jebara, Artwork Personalization at Netflix, Netflix Technology Blog, December 2017, and ACM RecSys 2018"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session and one of the few entries where the measurement is easy. Show two participants the same title under different artwork and ask each what the title is about.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "Legal everywhere, and the reason is worth stating precisely. Every rule in this catalogue that reaches personalisation reaches it through a price or a ranking, because both are ordinal and a buyer who is treated worse can in principle show it. An image is neither. There is no worse image, only a different one, and the buyer has no way of knowing a different one existed.",
        "law_family": "consumer"
    },
    {
        "id": "consideration-as-discount",
        "name": "Consideration as discount",
        "layer": "structure",
        "year": 2020,
        "year_confidence": "documented",
        "mechanism": "Placement is bought, but not with money. The supplier accepts less of what the platform already owes it, so no payment is made, no payment can be disclosed, and every rule written around paying for position misses.",
        "how": "The supplier flags the items it wants promoted. The platform raises them in the recommendations it serves and applies a commission to the royalty on the resulting transactions. Nothing is invoiced. The consideration is a reduction in an obligation running the other way.",
        "ancestor": "ranking-for-payment",
        "ancestor_note": "Ranking for payment sells position for cash, which is why every version of it has eventually attracted a labelling rule. This removes the cash. The platform is paid by keeping more of what it was going to pay out, and a rule that requires paid placement to be marked has nothing to attach to.",
        "origin": "Spotify, announced on its company blog in November 2020 under the heading of amplifying artist input in personalised recommendations.",
        "example_global": "Rights holders opting a track into the programme accept a commission reported consistently across the industry at 30 per cent on recording royalties from streams the programme generates in Radio and Autoplay contexts. Only tracks over 30 days old are eligible and a maximum of 30 tracks a month can be enrolled. Listeners are not told which tracks are enrolled.",
        "example_india": "The programme operates in India on the same terms. No Indian instrument addresses it. The Central Consumer Protection Authority's 2022 guidelines require disclosure of a material connection by an endorser, which is a rule about a person recommending a product, not about a platform ranking one.",
        "potency": {
            "status": "observational",
            "summary": "The seller publishes its own uplift figures: on average an additional 50 per cent in track saves, 44 per cent in user playlist adds and 37 per cent in artist page follows in the first month, with 58 per cent of new listeners from outside the artist's home country. There is no control group and no independent replication, and the platform does not disclose how many of a track's streams it attributes to the programme.",
            "source": "Spotify for Artists programme statistics, as reported by distributors and the trade press"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session. Play a recommended item, ask the participant why they think it was recommended, then ask whether their answer changes when told the recommendation was paid for in royalties.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "grey", "ref": "Point 11a of Annex I to the Unfair Commercial Practices Directive, inserted by Directive (EU) 2019/2161, requires paid advertisement or payment for higher ranking to be disclosed, but applies to results returned in response to a consumer's search query. Article 5 of Regulation (EU) 2019/1150 requires ranking parameters to be disclosed to business users rather than to listeners."},
            "uk": {"status": "grey", "ref": "The equivalent provision now sits in Schedule 20 to the Digital Markets, Competition and Consumers Act 2024 and carries the same two limits: a search query and a payment."},
            "us": {"status": "grey", "ref": "The payola provisions at 47 U.S.C. sections 317 and 508 require disclosure of money, service or other valuable consideration paid to broadcast a record, and apply to broadcast licensees rather than to streaming services."}
        },
        "first_named": None,
        "note": "Two independent escape hatches in the same design. The European and British rules reach paid ranking in search results, and this is not a search result. The American payola statute reaches other valuable consideration, which would plainly cover a royalty discount, and applies only to broadcasters. A class action filed in New York on 4 November 2025 calls it the latest form of payola; the company calls that characterisation nonsense and says the feature is optional and not used in its flagship playlists.",
        "law_family": "consumer"
    },
    {
        "id": "speech-reclassification",
        "name": "Speech reclassification",
        "layer": "language",
        "year": 1998,
        "year_confidence": "documented",
        "mechanism": "Challenged on a factual claim about how its product is made, the seller does not defend the claim. It argues that the statement was not advertising, and therefore that the law requiring advertising to be true does not apply to it.",
        "how": "The contested statements are issued as press releases, letters to editors and letters to institutional customers rather than as advertisements. When a false advertising claim follows, the defence is that the speech was a contribution to a public debate, which carries stronger protection and a much higher bar for liability.",
        "ancestor": "puffery-shelter",
        "ancestor_note": "Puffery shelter pitches the claim above the level at which it could be false, so there is nothing to test. This leaves the claim testable and moves it to a place where nobody is entitled to test it. The first protects the sentence; the second protects the letterhead.",
        "origin": "Nike, in its response to criticism of working conditions in its Asian supplier factories, and in the litigation that followed from 1998.",
        "example_global": "Marc Kasky sued under California's unfair competition law over nine documents: letters to university presidents and athletic directors, a thirty page illustrated pamphlet, press releases, a website posting of the code of conduct and a letter to the New York Times. On 2 May 2002 the Supreme Court of California held four to three that the statements were commercial speech, because a commercial speaker addressed a commercial audience with representations of fact about its own operations in order to promote sales. The court wrote that when a business makes factual representations about its own products or its own operations, it must speak truthfully.",
        "example_india": "No Indian case turns on this distinction, because Indian advertising law does not draw it. The Consumer Protection Act 2019 defines advertisement by medium and by purpose and contains no carve out for corporate statements on matters of public interest, which means an Indian regulator does not have to answer the question that split the Californian court.",
        "potency": {
            "status": "untested",
            "summary": "Nothing has been measured about what a press release does to a buyer compared with an advertisement saying the same thing. Which is the open question underneath the whole doctrine, since the legal distinction rests on an assumption about how an audience receives the two.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session. Show the same factual claim about how a product is made, once as an advertisement and once as a company statement to a newspaper, and record how much each group believes it.",
        "law": {
            "india": {"status": "restricted", "ref": "The Consumer Protection Act 2019 and the Central Consumer Protection Authority Guidelines of 9 June 2022, which apply regardless of the form, format or medium of the communication."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC applies to commercial practices directly connected with the promotion, sale or supply of a product, which is a purpose test rather than a format test."},
            "uk": {"status": "restricted", "ref": "The Digital Markets, Competition and Consumers Act 2024 and the Committee of Advertising Practice codes, which cover marketing communications wherever they appear."},
            "us": {"status": "grey", "ref": "No statute. The line between commercial and non commercial speech is drawn case by case under the First Amendment, and the Supreme Court dismissed the writ in Nike, Inc. v Kasky, 539 U.S. 654 (26 June 2003), as improvidently granted, leaving the Californian rule standing without a national answer."}
        },
        "first_named": None,
        "note": "The tenth entry reached by a court and named by no rule. What followed is the part to keep: Nike paid 1.5 million dollars in September 2003 to settle, never conceded the statements were false, and no court ever ruled on whether they were. In November 2004 California voters passed Proposition 64, which required a private plaintiff to show injury in fact and lost money or property. Kasky had neither. The response to the case was to narrow the standing rule that made it possible.",
        "law_family": "consumer"
    },
    {
        "id": "self-certified-compliance",
        "name": "Self certified compliance",
        "layer": "brand",
        "year": 2025,
        "year_confidence": "documented",
        "mechanism": "The regulator names the prohibited practices and then asks the sellers to examine themselves and declare the result. The declaration is published on the regulator's own site, so a statement by the seller acquires the appearance of a finding by the state.",
        "how": "An advisory sets a deadline for a self audit. Firms submit a declaration, in some cases citing an auditor they appointed and paid. The regulator lists the compliant firms. No independent measurement is taken, no methodology is specified and no score is produced, so there is nothing to compare a later measurement against.",
        "ancestor": "advertised-safeguard",
        "ancestor_note": "An advertised safeguard is a protective limit the marketplace wrote, announced and alone can audit. This is the same object with a government letterhead attached to it, which raises the trust it transfers and does not change who did the looking.",
        "origin": "The Central Consumer Protection Authority of India, whose advisory of 5 June 2025 required e-commerce platforms and online service providers to complete a self audit for dark patterns within three months and to certify the result.",
        "example_global": "By November 2025 twenty six platforms had declared compliance and the declarations were published on the authority's website. Flipkart, Myntra and Cleartrip each declared that a third party audit confirmed the absence of dark patterns on their platforms.",
        "example_india": "In June 2026 Datum Intelligence published a survey of 2,596 shoppers across 50 cities with a platform by platform index. Cleartrip scored 85.2 on its harm index against a best in sector score of 9.4, Myntra 44.7 and Flipkart 23.5. The study reported that eight of the twenty six platforms that had self declared compliance in 2025 were fined within months.",
        "potency": {
            "status": "observational",
            "summary": "The comparison is between a declaration and an independent measurement nine months apart, which is as close as this catalogue gets to a natural experiment on whether self certification works. It is not controlled: the two exercises used different methods and asked different questions, and neither was designed to test the other.",
            "source": "Central Consumer Protection Authority self audit declarations, November 2025, against Datum Intelligence, Dark Patterns in India's Online Marketplaces, June 2026"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session. Show a participant a checkout flow with a compliance mark and the same flow without, and record whether the mark changes how carefully they read the total.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "This entry argues against the thesis the rest of the catalogue has been building, and is kept for that reason. Four instruments elsewhere reach a design decision because they oblige somebody to look rather than to say. The looking here was delegated to the party being looked at and the output was a sentence rather than a number, and the result was a published government list of platforms certified clean, one of which an independent index later placed worst in its sector.",
        "law_family": "consumer"
    },
    {
        "id": "approval-as-shield",
        "name": "Approval as shield",
        "layer": "structure",
        "year": 1992,
        "year_confidence": "approximate",
        "mechanism": "The seller obtains the regulator's approval for what the label says, then argues that the approval bars anybody harmed by the product from arguing in court that the label should have said more. The permission becomes an immunity.",
        "how": "A federal statute makes the agency the sole authority over the wording and forbids states from imposing labelling requirements in addition to or different from it. A failure to warn claim under state law would require an additional warning. The claim is therefore preempted, and the question of whether the warning was needed is never reached.",
        "ancestor": "authority-borrowing",
        "ancestor_note": "Authority borrowing lends the seller a third party's standing in front of the buyer. This lends the seller the state's standing in front of a judge. Every earlier form in this catalogue is aimed at the person deciding whether to buy; this one is aimed at the person deciding whether they were harmed.",
        "origin": "United States product liability practice, established in the cigarette labelling cases and settled as a general technique after Cipollone v Liggett Group in 1992 held that the federal labelling Act preempted certain state failure to warn claims.",
        "example_global": "On 25 June 2026 the Supreme Court of the United States held seven to two in Monsanto Co. v Durnell that the Federal Insecticide, Fungicide, and Rodenticide Act expressly preempts a state law failure to warn claim that a pesticide label should have carried a cancer warning the Environmental Protection Agency had considered and not required. Justice Kavanaugh wrote that the agency's registration decision is itself a federal labelling requirement that state tort law cannot alter.",
        "example_india": "No Indian equivalent. The Consumer Protection Act 2019 creates product liability for a failure to warn at section 84 and contains no provision making regulatory approval a defence; section 100 preserves other remedies. Approval of a label by an Indian authority does not bar a claim that the label was inadequate.",
        "potency": {
            "status": "observational",
            "summary": "The effect is measured in claims rather than in behaviour. Roughly 65,000 unresolved claims were outstanding when the decision issued, and the defendant's own statement was that the ruling should result in the dismissal of current warnings based claims and foreclose future ones, which it described as the vast majority of the claims in the litigation to date.",
            "source": "Monsanto Co. v Durnell, 609 U.S. (25 June 2026), and the defendant's press statement of the same date"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session and not visible to a buyer at any point. It operates years after the purchase and is addressed to claimants rather than customers.",
        "law": {
            "india": {"status": "restricted", "ref": "No preemption doctrine exists and no rule forbids the argument; it simply cannot succeed as a bar. Section 84 of the Consumer Protection Act 2019 imposes product liability for an inadequate warning and section 100 preserves remedies under other laws, so approval of a label is evidence rather than a defence."},
            "eu": {"status": "restricted", "ref": "Directive 85/374/EEC and its 2024 replacement allow a defence where the defect is due to compliance with mandatory regulations issued by public authorities, which is narrower than approval of a label and has rarely succeeded."},
            "uk": {"status": "restricted", "ref": "Section 4(1)(a) of the Consumer Protection Act 1987 provides a defence where the defect is attributable to compliance with a requirement imposed by an enactment, on the same narrow terms."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "The catalogue has six documented routes to a method being left alone. This is a seventh and it is different in kind, because the method is not left alone by accident or by drafting. The approval is the shield, and the stronger the regulator the stronger the shield. Justice Jackson, dissenting with Justice Gorsuch, wrote that the Court leaves the claimant without a remedy for the significant harms he has suffered.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "netflix",
        "name": "Netflix",
        "sector": "Streaming",
        "reach": "More than 300 million paid memberships worldwide. Around 5.4 million subscribers in Italy and a large and growing Indian base served by a mobile tier.",
        "founded": 1997,
        "why_here": "The catalogue has an entry for showing different buyers different prices and none for showing them different packaging. Netflix publishes how it does the second, in detail, in its own engineering writing, and it is the strongest documented evidence of any method in the interface layer. In the same period two European courts have found its price rises unlawful.",
        "layers": {
            "brand": "A single red letter and a sound, both short enough to survive being played before every item in the catalogue.",
            "language": "Top 10. My List. Continue watching. Possessives and rankings that describe the buyer's own behaviour back to them as a reason to carry on.",
            "pricing": "Four tiers, raised repeatedly under a clause permitting change on thirty days' notice, with the cheapest advertisement free option withdrawn in 2023 and 2024.",
            "structure": "Automatic monthly renewal with no renewal prompt, which is how a subscription stops being a decision after the first one.",
            "interface": "Rows chosen per person, titles chosen per person and artwork chosen per person, with the next item starting before the last one has finished.",
            "story": "The binge. A word the company did not invent and does not use in its own marketing, which describes a pattern of consumption as a mode of enjoyment."
        },
        "findings": [
            {
                "tactic": "per-person-packaging",
                "grade": "documented",
                "evidence": "In December 2017 the company published its method for choosing artwork per member. It holds up to a few dozen candidate images per title, uses contextual bandit algorithms to select one for each member and context, and records whether that selection produced a play. Later work describes the number of options ranging from four to more than forty depending on the title. At peak the system handles more than 20 million personalised image requests a second. The worked example is a comedy viewer shown Robin Williams on the artwork for Good Will Hunting while a viewer of romance is shown a couple.",
                "source": "Chandrashekar, Amat, Basilico and Jebara, Artwork Personalization at Netflix, Netflix Technology Blog, December 2017; ACM RecSys 2018."
            },
            {
                "tactic": "per-person-packaging",
                "grade": "documented",
                "evidence": "The company ran the controlled comparison itself. After offline evaluation it tested personalised contextual bandits against unpersonalised bandits in a live experiment and reported a significant lift in its core metrics, with the largest improvement in cases where the member had no prior interaction with the title. It also records deliberately choosing a label based on quality of engagement rather than clicks, in order to avoid learning images that entice a start and produce a stop.",
                "source": "Artwork Personalization at Netflix, December 2017."
            },
            {
                "tactic": "unilateral-repricing",
                "grade": "court",
                "evidence": "On 1 April 2026 the Sixteenth Civil Section of the Court of Rome held the clause permitting Netflix to change its prices to be vexatious and null, and voided the increases applied in 2017, 2019, 2021 and November 2024 for contracts signed before January 2024. It ordered current prices rolled back to launch levels, 11.99 euros for premium and 9.99 for standard, and required Netflix to notify every current and former subscriber of their refund rights within 90 days, by email, post, its website and Italian newspapers, on pain of 700 euros a day. A continuous premium subscriber since 2017 is entitled to about 500 euros. Netflix is appealing.",
                "source": "Court of Rome, Sixteenth Civil Section, sentence 4993/2026, 1 April 2026, in proceedings brought by Movimento Consumatori."
            },
            {
                "tactic": "unilateral-repricing",
                "grade": "court",
                "evidence": "The Italian decision is not isolated and the legal basis is the same in each case. Courts in Berlin and Cologne have held that price changes based on generic formulas are void because they do not allow a user to understand the actual reason for the increase, in actions brought by the German federation of consumer organisations. A Dutch claims foundation filed in the Amsterdam District Court on 30 April 2026, citing increases of up to 75 per cent since 2017. Spanish groups have filed on the same ground. All of them rely on Directive 93/13/EEC on unfair terms, which is 33 years old and was written long before subscriptions.",
                "source": "German, Dutch and Spanish proceedings reported April and May 2026."
            },
            {
                "tactic": "unbundling",
                "grade": "documented",
                "evidence": "The advertisement free Basic tier was closed to new subscribers in July 2023, withdrawn in Canada and the United Kingdom in spring 2024, and withdrawn in the United States and France from July 2024. A subscriber on the 11.99 dollar Basic plan was left with a 6.99 dollar plan carrying advertisements or a 15.49 dollar plan without them. Removing the middle option raised the price of the attribute rather than the price of the product.",
                "source": "Netflix shareholder letters of 2024 and contemporary reporting."
            },
            {
                "tactic": "stopping-cue-removal",
                "grade": "observed",
                "evidence": "The next episode begins automatically while the credits of the previous one are still running, and the trailer for a recommended title plays on the browse screen without being selected. Neither behaviour produces a moment at which a viewer is asked whether to continue. The company's only concession is a periodic prompt after several hours, which asks whether the viewer is still watching rather than whether they want to stop.",
                "source": "Observed on the live product in India, 2026."
            }
        ],
        "cost": {
            "headline": "Refunds of about 500 euros a head in one country, nothing anywhere for the method that is new",
            "detail": "The Rome court ordered price rollbacks and refunds across roughly 5.4 million Italian subscribers, with a daily penalty for failure to notify, and parallel actions are live in Germany, the Netherlands and Spain. Against that, no regulator anywhere has taken any interest in artwork personalisation, which the company has described publicly for nine years."
        },
        "reading": "Two things are happening in this file at once and the gap between them is the finding. One is old. A subscription price was raised four times under a clause saying the price could be raised, with thirty days' notice and a cancel button, and in April 2026 a court in Rome said that was not consent and voided seven years of increases. Germany has reached the same conclusion twice, and the instrument doing the work is an unfair terms directive from 1993 that predates streaming by two decades. That is a satisfying result and it is not a new idea. Unilateral repricing has been in this catalogue since the Capital One file. The other thing is new and nobody is looking at it. Since 2017 the company has chosen the picture on the box separately for every member, from a pool that runs from four images to more than forty, using an algorithm that learns from whether each choice produced a play. It published the method, the architecture and the honest difficulties, including the chicken and egg problem that it only ever observes the one image it showed. It ran a live controlled experiment against unpersonalised selection and reported a significant lift. This is better evidence than exists for most of the pricing entries in this collection, and it was volunteered. The reason nothing reaches it is worth stating carefully, because it generalises. Every instrument in the catalogue that reaches personalisation reaches it through a price or a ranking. Both are ordinal. A buyer shown a higher price or a lower position can point at somebody who was shown better, and that comparison is what a rule needs in order to define a harm. An image is not ordinal. There is no worse picture for Good Will Hunting, only a different one, and the member has no way of knowing that forty others existed. The catalogue's working thesis is that rules requiring measurement reach design while rules requiring disclosure reach wording. Per person packaging suggests a third category underneath both: designs that produce no comparable object at all. You cannot require disclosure of something the buyer cannot be shown a baseline for, and you cannot require measurement of a harm nobody has defined. It is the quietest thing in the catalogue and the company wrote the documentation itself."
    },
    {
        "id": "spotify",
        "name": "Spotify",
        "sector": "Music streaming",
        "reach": "The largest music streaming service, operating in most countries. India is among its largest markets by users.",
        "founded": 2006,
        "why_here": "Paid placement has been regulated for decades in every medium it has appeared in, from radio payola to search advertising labels, and every one of those rules is built around a payment. This programme buys placement without one. The rights holder accepts less of what the platform already owes, so nothing is paid, nothing is invoiced, and nothing is disclosed.",
        "layers": {
            "brand": "Green, and the annual summary that turns a year of listening into something the listener posts about themselves.",
            "language": "Amplifying artist input. The announcement described the programme as letting creators identify music that is a priority for them, which is true and is not what the listener experiences.",
            "pricing": "Free with advertisements against paid without, with the free tier operating as the permanent comparison that makes the paid one feel like a decision already made.",
            "structure": "A commission applied to royalties on promoted streams, and since 2024 a floor of 1,000 streams in twelve months before a track earns anything at all.",
            "interface": "Radio and Autoplay, which continue without a request, and in which the promoted tracks appear with no mark distinguishing them.",
            "story": "Discovery. The word carries the claim that what surfaced was found rather than placed."
        },
        "findings": [
            {
                "tactic": "consideration-as-discount",
                "grade": "documented",
                "evidence": "The programme was announced in November 2020. A rights holder flags up to 30 tracks a month, each more than 30 days old, and the platform raises them in Radio and Autoplay. The company's own description is that creators agree to a lower promotional royalty rate for those streams, where the platform charges a 30 per cent commission, applying only while the content is enrolled and only to the portion of streams occurring in those contexts. No cash changes hands in either direction.",
                "source": "Spotify company blog, November 2020, and the company's statement to MusicTech, March 2023."
            },
            {
                "tactic": "consideration-as-discount",
                "grade": "documented",
                "evidence": "The platform publishes its own effect figures: on average an additional 50 per cent in track saves, 44 per cent in user playlist additions and 37 per cent in artist page follows in the first month, with 58 per cent of new listeners coming from outside the artist's home country. There is no control group and no independent replication. The platform does not disclose how many of an enrolled track's streams it attributes to the programme, which means an artist cannot calculate what the commission cost them.",
                "source": "Programme statistics published by Spotify for Artists and reproduced by distributors."
            },
            {
                "tactic": "consideration-as-discount",
                "grade": "alleged",
                "evidence": "A class action was filed in New York on 4 November 2025 by a subscriber alleging that algorithmic playlists are presented as personalised while tracks are promoted through the programme without disclosure, described in the complaint as the latest form of payola. It seeks more than 5 million dollars. The platform rejects the characterisation as nonsense and says the feature is optional and is not used in Discover Weekly or its conversational recommender. In June 2021 the chairs of the House Judiciary Committee and its intellectual property subcommittee wrote to the chief executive warning that the programme could cut pay for working artists.",
                "source": "Capolongo v Spotify, filed 4 November 2025; letter from Representatives Jerrold Nadler and Hank Johnson Jr, June 2021."
            },
            {
                "tactic": "disguised-advertisement",
                "grade": "observed",
                "evidence": "There is no label. A track raised through the programme appears in Radio and Autoplay in the same form as every other track, and the platform has given no indication that it intends to mark enrolled content. The listener's only available interpretation of why a song played is the one the interface offers, which is that it was recommended.",
                "source": "Observed on the live product, 2026."
            },
            {
                "tactic": "progress-wall",
                "grade": "documented",
                "evidence": "From 2024 a track must reach 1,000 streams in a rolling twelve months before it earns any recording royalty at all, while the streams below that line continue to be counted in the platform's reported totals. This is the same structure as a progress wall applied to the supplier rather than the buyer: work accumulates, is recorded, and pays nothing until a threshold set by the other party is crossed.",
                "source": "Spotify royalty model changes announced for 2024."
            },
            {
                "tactic": "substitute-metric",
                "grade": "observed",
                "evidence": "The dashboard shown to the artist reports streams, saves and listeners. It does not separate streams generated by the programme from streams that would have occurred anyway, which is the single figure needed to work out whether the 30 per cent commission was worth paying. The number the supplier is given and the number the supplier needs are different numbers.",
                "source": "Observed in Spotify for Artists and consistently reported by distributors, 2026."
            }
        ],
        "cost": {
            "headline": "Two congressional letters, one class action, no regulatory finding in six years",
            "detail": "No regulator in India, the European Union, the United Kingdom or the United States has acted on the programme since it launched in November 2020. The Recording Academy, the Artist Rights Alliance and two of the three major labels have criticised it publicly. The litigation is at the pleading stage."
        },
        "reading": "Ranking for payment is one of the oldest entries in this catalogue and it has attracted more rules than almost anything else in it, because it is easy to describe. Somebody paid, the position moved, say so. The American payola statute of 1960 reaches money, service or other valuable consideration. The European blacklist reaches paid advertisement or payment for higher ranking. The Indian endorsement guidelines reach a material connection. All three are built on the same hinge, and this programme removes the hinge. Nothing is paid. The platform is remunerated by keeping more of a royalty it already owed, which is consideration in every ordinary sense and a payment in none. There are two separate escapes in the design and either would be enough on its own. The European and British rules apply to results returned in answer to a consumer's search query, and Radio and Autoplay are not search results; they run without being asked. The American statute would comfortably catch a royalty discount as other valuable consideration, and it applies to broadcast licensees. A rule can be worded broadly on the thing it names and still miss, if the two conditions it needs are in different places. The sharper point is about who is being persuaded. Every other entry here operates on a buyer. This one operates on a supplier, and the listener is only the surface it shows up on. An artist who declines is not punished; they simply compete against everyone who did not decline, which is the structure of a collective action problem and was described as such by musicians within days of the announcement. The company's defence is coherent and should be recorded as such: it only raises tracks the system already considers relevant, so it cannot manufacture an audience for something unwanted, and an artist pays nothing if nothing is generated. What it cannot answer is the dashboard. The platform does not tell an artist how many of their streams it attributed to the programme, which means the one party who agreed to the commission is the one party who cannot calculate what it cost. Three files in this catalogue now turn on a seller withholding the denominator: the coaching guidelines, the credit bureaus, and this."
    },
    {
        "id": "nike",
        "name": "Nike",
        "sector": "Sportswear",
        "reach": "The largest sportswear company in the world, manufacturing through contracted suppliers rather than owned factories. Revenue at the time of the case below was 10.7 billion dollars a year.",
        "founded": 1964,
        "why_here": "Puffery shelter, the oldest entry in the language layer, protects a claim by making it untestable. This is its exact mirror and the catalogue had no entry for it. Challenged on checkable factual statements about how its shoes were made, Nike did not argue that the statements were true. It argued that they were not advertising.",
        "layers": {
            "brand": "A mark with no words in it, and a three word instruction that is not about the product.",
            "language": "Press release, letter to the editor, letter to university presidents. Formats chosen because of what they are not, and the choice became the legal defence.",
            "pricing": "Not where this operates. The contested claims were about cost of production, which is the one number the price never discloses.",
            "structure": "Contract manufacture, so the conditions being described are in factories the company does not own and can accurately say it does not own.",
            "interface": "A thirty page illustrated pamphlet and a code of conduct posted on the company website, both of which read as disclosure and were pleaded as speech.",
            "story": "The athlete. A story about effort and merit, running above a supply chain argument about who the effort belongs to."
        },
        "findings": [
            {
                "tactic": "speech-reclassification",
                "grade": "court",
                "evidence": "Marc Kasky sued under California's unfair competition and false advertising statutes over nine documents, including letters to university presidents and athletic directors, a thirty page pamphlet, press releases, a posting of the code of conduct and a letter to the New York Times. The trial court and the Court of Appeal accepted Nike's argument that this was non commercial speech on a topic of public interest. On 2 May 2002 the Supreme Court of California reversed four to three, holding the messages were commercial speech because a commercial speaker addressed a commercial audience with representations of fact about its own business operations for the purpose of promoting sales.",
                "source": "Kasky v Nike, Inc., 27 Cal. 4th 939, 45 P.3d 243 (2 May 2002)."
            },
            {
                "tactic": "speech-reclassification",
                "grade": "court",
                "evidence": "The United States Supreme Court granted certiorari, heard argument, extended the argument time, and then on 26 June 2003 dismissed the writ six to three as improvidently granted, leaving the Californian ruling in place and the national question unanswered. Three justices of the Californian court had dissented, Justice Brown writing that Nike's commercial statements about its labour practices cannot be separated from its non commercial statements about a public issue, because its labour practices are the public issue.",
                "source": "Nike, Inc. v Kasky, 539 U.S. 654 (26 June 2003)."
            },
            {
                "tactic": "speech-reclassification",
                "grade": "documented",
                "evidence": "On 12 September 2003 Nike settled for 1.5 million dollars, payable over three years, plus a commitment to maintain at least 500,000 dollars of existing funding for worker education and micro loan programmes over two years. It did not concede that any statement was false and no court ever decided that question. In November 2004 California voters passed Proposition 64, which required a private plaintiff under the same statute to have suffered injury in fact and lost money or property. Kasky, who had neither, could not have brought the case afterwards.",
                "source": "Nike press release of 12 September 2003; contemporary reporting; California Proposition 64, November 2004."
            },
            {
                "tactic": "proxy-independence",
                "grade": "documented",
                "evidence": "The 1.5 million dollars went to the Fair Labor Association, the monitoring body Nike had helped establish in 1999 and of which it was a member. The settlement payment therefore funded the organisation that audits the company that paid it. This is the clearest instance in the catalogue of a penalty that strengthens the apparatus of assurance rather than the people assured.",
                "source": "Nike settlement announcement, 12 September 2003."
            },
            {
                "tactic": "advertised-safeguard",
                "grade": "documented",
                "evidence": "In 1997 Nike commissioned a report on conditions in its production facilities from Andrew Young, a former United States ambassador to the United Nations, who visited twelve factories. The report was one of the documents at issue. The pattern is the one recorded four times already in this catalogue: a protection is announced, the announcing party chooses the auditor, and the audit becomes the answer to the question rather than evidence about it.",
                "source": "Record in Nike, Inc. v Kasky, 539 U.S. 654 (2003), appendix."
            },
            {
                "tactic": "allocation-as-status",
                "grade": "observed",
                "evidence": "Limited releases are distributed by draw through the company's own application, so entering is free, the right to buy is decided by lot, and the listed price is not the price of obtaining the shoe. Scarcity is produced by the seller and converted into resale value captured by other people, which is why the draw is a marketing instrument rather than an allocation one.",
                "source": "Observed on the live product, 2026."
            }
        ],
        "cost": {
            "headline": "1.5 million dollars, paid to its own monitor, with no ruling on whether anything was false",
            "detail": "Nike spent five years and reached the Supreme Court of the United States on a case about nine documents, then settled for an amount it described as preferable to litigation with an uncertain outcome, against annual revenue of 10.7 billion dollars. The legal rule it lost under was narrowed by a ballot initiative fourteen months later."
        },
        "reading": "Puffery shelter has sat at the top of the language layer since 1893 as the oldest method in the catalogue, and the file on it says that the claim is pitched above the level at which it could be false. Speech reclassification is the other way round and it is cleverer. The claim stays checkable. Nike said things about wages and hours in named factories that could in principle be shown true or false. What moved was the category of the utterance. These were letters and press releases, not advertisements, and the argument was that a company answering its critics in a public argument is participating in that argument rather than selling. Justice Brown's dissent is the strongest statement of it: Nike's labour practices are the public issue, so it cannot discuss the issue without discussing itself. That is not a bad point, and the Californian court split four to three. What makes this a catalogue entry rather than a constitutional footnote is the shape of the aftermath. The company never conceded a single statement was false. No court ever found one. It paid 1.5 million dollars to the Fair Labor Association, a monitoring body it had helped to found four years earlier and belonged to, so the payment went to the organisation that inspects it. Then in November 2004 California required private plaintiffs under that statute to show they had lost money, which Kasky never claimed to have done. The case that produced the rule also produced the amendment that would have prevented the case. Three things follow for the scorecard this project has to end with. First, a question asking whether a claim is true is the wrong question, because the answer here was never reached. The right question is whether the claim is made somewhere a buyer could challenge it. Second, format is a variable: the same sentence in a press release and in an advertisement is treated differently by American law and identically by Indian law, and nobody has ever measured whether buyers treat them differently. That is a one screen experiment and it has not been run. Third, this is the tenth entry reached by a court and named by no rule, and the third in which the money a company paid ended up inside the assurance apparatus rather than with anybody harmed."
    },
    {
        "id": "flipkart",
        "name": "Flipkart",
        "sector": "E-commerce",
        "reach": "One of India's two largest online marketplaces, owned by Walmart, with Myntra and Cleartrip in the same group. Indian online shoppers number around 304 million.",
        "founded": 2007,
        "why_here": "India named thirteen interface practices in 2023, then in June 2025 asked the platforms to audit themselves. Flipkart, Myntra and Cleartrip all declared that a third party audit had confirmed the absence of dark patterns, and the declarations were published on the regulator's website. Nine months later an independent index placed Cleartrip worst in its sector.",
        "layers": {
            "brand": "Big Billion Days, a name that makes the sale an event in the calendar rather than a discount on a day.",
            "language": "Assured. Superstar Brands. Protect promise. Words that describe a guarantee without stating its terms.",
            "pricing": "Prices ending in 99 or 900, struck through against a higher figure, with the discount conditional on a particular bank card.",
            "structure": "Preferred sellers supplied with marketing and warehousing at prices other sellers cannot obtain, and exclusive launches that keep a handset off every other channel.",
            "interface": "Countdown banners, low stock alerts and a fee that first appears on the payment screen.",
            "story": "The festive sale. An annual occasion tied to Diwali, in which buying is the participation."
        },
        "findings": [
            {
                "tactic": "self-certified-compliance",
                "grade": "regulator",
                "evidence": "The Central Consumer Protection Authority issued an advisory on 5 June 2025 requiring e-commerce platforms and online service providers to conduct a self audit for the thirteen named dark patterns within three months and to submit a declaration. By November 2025 twenty six platforms had done so and the declarations were published on the authority's own website. The entries for Flipkart Internet, Myntra Designs and Cleartrip each record that a third party audit confirmed the platform to be free of dark patterns.",
                "source": "Central Consumer Protection Authority advisory of 5 June 2025; Press Information Bureau release and the authority's published list of self audit declarations, November 2025."
            },
            {
                "tactic": "self-certified-compliance",
                "grade": "audit",
                "evidence": "In June 2026 Datum Intelligence published a study of twelve platforms based on a survey of 2,596 shoppers across 50 cities, scoring each on an index combining frequency of encounter, financial impact and consumer confidence. Cleartrip scored 85.2 against a best in sector score of 9.4 for MakeMyTrip. Myntra scored 44.7 and Flipkart 23.5, against 6.7 for Amazon and 99.0 for Nykaa. The report states that eight of the twenty six platforms that self declared compliance in 2025 were fined within months, and that all twelve platforms it tracked remain non compliant.",
                "source": "Datum Intelligence, Dark Patterns in India's Online Marketplaces, June 2026, 88 pages."
            },
            {
                "tactic": "false-urgency",
                "grade": "audit",
                "evidence": "The same study found false urgency to be the most prevalent single pattern across the platforms examined, with the highest individual pattern score in the set at 3.02. Myntra's Tick-Tock Steals campaign runs a sixty minute countdown on selected items where the timer and the inventory are reset and recycled. Flipkart's flash sales carry countdown banners and alerts stating how few units remain. The report notes that the Indian guidelines do not distinguish between manufactured urgency and a genuine supply constraint, so a countdown over real limited stock sits in the same category as one over none.",
                "source": "Datum Intelligence, June 2026; Inc42 investigation into festive sale practices, 30 September 2025."
            },
            {
                "tactic": "drip-pricing",
                "grade": "audit",
                "evidence": "A protect promise fee appears on Flipkart's checkout at the final step, after the item has been selected and the basket assembled. Drip pricing was found to be the dominant pattern in Indian online travel, where Cleartrip scored worst. The regulator has treated the same structure as a penalty matter elsewhere: in 2025 it fined FirstCry 2 lakh rupees for charging tax on products advertised as inclusive of all taxes, turning an advertised 27 per cent discount into an actual 18.2 per cent, and described that as drip pricing.",
                "source": "MediaNama reporting of 26 September 2025; Datum Intelligence, June 2026; Central Consumer Protection Authority order against FirstCry, 2025."
            },
            {
                "tactic": "unrequested-addition",
                "grade": "alleged",
                "evidence": "Reporting during the 2025 festive sale stated that a Trust Shield product was added to baskets containing high value items without the customer's consent, and that the checkout obscured transport costs. Basket sneaking is one of the thirteen named practices. The company has not addressed the specific allegation publicly and no adjudication has taken place, so this is recorded at the weakest grade in the set.",
                "source": "Inc42, 30 September 2025, reporting Big Billion Days checkout behaviour."
            },
            {
                "tactic": "charm-pricing",
                "grade": "observed",
                "evidence": "The iPhone 16 was listed on Apple's own Indian site at 69,900 rupees during the 2025 Big Billion Days, and Flipkart's sale price for the same handset was close to the same figure. Both numbers sit just under a round boundary in the Indian convention, which is the practice itself, and the coincidence of the two also removes the discount. This is the first entry in the catalogue to cite charm pricing against a named company, and it is worth recording that it took 69 company files to find a documented instance, for a method dated 1880.",
                "source": "MediaNama, Dark Patterns Cloud India's Festive Sales, 26 September 2025."
            },
            {
                "tactic": "strikethrough-anchor",
                "grade": "observed",
                "evidence": "The same reporting found sale prices matching or exceeding the manufacturer's own listed price while being displayed against a struck through higher figure and a percentage saving. Buyers posted before and after screenshots during the sale showing prices unchanged from the week before. The anchor is doing all the work, because the discount is measured against a number the seller chose.",
                "source": "MediaNama, 26 September 2025, and contemporary consumer posts."
            },
            {
                "tactic": "self-preferencing",
                "grade": "alleged",
                "evidence": "A Competition Commission of India investigation report dated 9 August 2024, running to 1,696 pages, found that 33 preferred sellers received marketing, warehousing and delivery services at a miniscule cost funded by foreign investment, that products from those sellers dominated the top of search results, that exclusive handset launches were rampant despite being downplayed during the investigation, and that the deep discounting enabled for those sellers amounted to predatory pricing. The reports concluded that ordinary sellers remained as mere database entries. The report is not public, the company denies wrongdoing and no adjudication has followed, which is why this is graded alleged and not regulator.",
                "source": "Competition Commission of India Director General report on Flipkart, 9 August 2024, as reported by Reuters on 12 September 2024."
            }
        ],
        "cost": {
            "headline": "Zero. A declaration of compliance, published by the state",
            "detail": "No penalty has been imposed on Flipkart for dark patterns. Across all entities the authority has issued eleven dark pattern notices and over 400 for unfair trade practices, and collected about 1.19 crore rupees in penalties in 2024. The statutory maximum is 10 lakh rupees for a first contravention and 50 lakh for each subsequent one, which the Datum report puts at roughly one two hundredth of what a single pattern can generate in a year."
        },
        "reading": "This file exists to argue against the rest of the catalogue, and it should be read that way. Sixty eight entries have been building towards a single claim: rules requiring disclosure reach wording, and rules requiring measurement reach design. Four instruments were identified as belonging to the measurement family, each of which obliges somebody to look rather than to say. India then produced a fifth that looks like a member and is not. The advisory of 5 June 2025 did exactly what the thesis recommends. It did not ask the platforms to disclose anything to buyers. It told them to look at their own interfaces against thirteen named practices and report what they found. That is a measurement instrument on its face. What came back, in November 2025, was twenty six sentences. Flipkart, Myntra and Cleartrip each stated that a third party audit confirmed the absence of dark patterns, and the government published the statements on its own website, which converted a company's claim about itself into something a shopper could reasonably read as a finding by the state. Nine months later an independent survey of 2,596 shoppers scored Cleartrip at 85.2 on a harm index where the best performer in its sector scored 9.4, placed Myntra at 44.7, and reported that eight of the twenty six certified platforms had been fined within months of certifying. So the distinction that actually matters is narrower than this catalogue has been stating it. It is not measurement against disclosure. It is who does the looking, and whether what comes back is a number. Section 140A of the Consumer Credit Act asks a court to decide whether a relationship was unfair. Article 34 of the Digital Services Act requires a risk assessment before a feature ships and puts an auditor and a regulator on the other side of it. The Indian liquor directive of March 2024 asks for turnover and advertising spend, two figures that can be divided. This advisory asked for a yes. A yes is a disclosure wearing the clothes of a measurement, and the catalogue now has a documented case of what that produces. One more thing belongs here, because it is the strongest result in the file and it is uncomfortable. The same study found that 81 per cent of Indian consumers can identify a dark pattern when shown one, and 85 per cent report having been misled by one anyway. The project this catalogue belongs to is built on the premise that people cannot see these methods. That figure says they can see them and it does not help, which is a different and harder finding, and the simulator is the only part of this work capable of telling the two apart."
    },
    {
        "id": "bayer",
        "name": "Bayer and Monsanto",
        "sector": "Agricultural chemicals and pharmaceuticals",
        "reach": "Bayer acquired Monsanto in June 2018 for about 63 billion dollars. Glyphosate is the most widely used herbicide in the world and is registered in India.",
        "founded": 1863,
        "why_here": "The catalogue has six documented routes to a method being left alone. This file adds a seventh, and it is the only one in which the regulator's approval is itself the shield. On 25 June 2026 the Supreme Court of the United States held that an agency decision not to require a cancer warning is a federal labelling requirement that no state court may disturb, which removes the failure to warn claim from roughly 65,000 outstanding cases.",
        "layers": {
            "brand": "A chemical company's name on a bottle sold in garden centres, which is the whole reason the question of what the label says reaches ordinary buyers at all.",
            "language": "Not likely to be carcinogenic to humans, the agency's formula, against probably carcinogenic to humans, the formula used by the World Health Organization's cancer agency. Two phrases about the same molecule, both official.",
            "pricing": "Not where this operates. The cost at issue is the cost of being wrong, and the method moves who bears it.",
            "structure": "Federal registration of the label, a statutory bar on states imposing any labelling requirement in addition to or different from it, and the conversion of the first into the second.",
            "interface": "The label itself, which is the only document in the transaction and is written by the agency rather than by the seller.",
            "story": "Regulatory clarity for farmers, which is how the ruling was described by the company on the day it was handed down, and which is a true description of one of its effects."
        },
        "findings": [
            {
                "tactic": "approval-as-shield",
                "grade": "court",
                "evidence": "In Monsanto Co. v Durnell, decided 25 June 2026, the Supreme Court held seven to two that the Federal Insecticide, Fungicide, and Rodenticide Act expressly preempts a Missouri failure to warn claim. Justice Kavanaugh wrote that the agency's registration determination that the label need not include a cancer warning constitutes a federal labelling requirement under the Act, and that a state verdict premised on the absence of such a warning imposes a requirement in addition to or different from it. The jury below had awarded 1.25 million dollars. Justice Jackson, joined by Justice Gorsuch, dissented, writing that the decision leaves the claimant without a remedy for the significant harms he has suffered.",
                "source": "Monsanto Co. v Durnell, 609 U.S. (25 June 2026), No. 24-1068."
            },
            {
                "tactic": "approval-as-shield",
                "grade": "documented",
                "evidence": "The company stated its own understanding of the effect on the day of judgment: the ruling should result in the dismissal of current warnings based claims and foreclose future claims based on state failure to warn theories, which it described as the vast majority of the claims in the litigation to date. Roughly 65,000 claims were outstanding. The same reasoning is expected to reach several thousand claims against another manufacturer over a different herbicide.",
                "source": "Bayer press release, Leverkusen, 25 June 2026."
            },
            {
                "tactic": "approval-as-shield",
                "grade": "court",
                "evidence": "The boundary the Court drew is the part worth recording. It distinguished the earlier decision in Bates v Dow Agrosciences on the ground that efficacy claims are not preempted, because the agency does not review whether a pesticide works, while safety claims are, because it does review those. So the stronger the regulator's examination of a question, the less a claimant may say about it in court. Justice Thomas filed a short concurrence suggesting parts of the statute may be unconstitutional on federalism and separation of powers grounds.",
                "source": "Monsanto Co. v Durnell (2026), majority opinion and concurrence."
            },
            {
                "tactic": "citation-laundering",
                "grade": "court",
                "evidence": "Documents declassified by the United States District Court for the Northern District of California on 14 and 15 March 2017, and in later batches, record that company scientists drafted portions of papers published under the names of academic scientists, that the company avoided conducting studies that might cast doubt on the safety of the formulated product, and that it ran a strategy of attacking scientists who questioned it. These are court released internal documents rather than allegations, which places them at the strongest grade available.",
                "source": "Monsanto Papers, declassified in In re Roundup Products Liability Litigation, MDL 2741, N.D. Cal., from March 2017."
            },
            {
                "tactic": "doubt-manufacturing",
                "grade": "documented",
                "evidence": "The International Agency for Research on Cancer classified glyphosate as probably carcinogenic to humans, Group 2A, in March 2015. The Environmental Protection Agency has concluded it is not likely to cause cancer, as have regulators in Canada, Australia, Japan and the European Union, and has notified producers that adding a cancer warning would be false and misleading and would itself breach the misbranding rule. The disagreement is genuine. What makes it an entry here rather than a scientific dispute is that the company's own documents show steps taken to keep it open.",
                "source": "IARC Monograph 112, March 2015; Environmental Protection Agency registration review; Monsanto Papers."
            },
            {
                "tactic": "unverifiable-outcome",
                "grade": "regulator",
                "evidence": "In 1996 the New York Attorney General obtained an agreement from Monsanto to discontinue advertising describing Roundup as safer than table salt and practically non toxic, and to pay the state's costs. Thirty years later the same product is the subject of a Supreme Court decision holding that its label may not be required to mention cancer. The advertising claim was reachable because it was a claim; the label was not, because it was an approval.",
                "source": "Settlement between the Attorney General of the State of New York and Monsanto, 1996."
            },
            {
                "tactic": "conditional-guarantee",
                "grade": "documented",
                "evidence": "On 17 February 2026 the company proposed a 7.25 billion dollar class settlement covering current and future non-Hodgkin lymphoma claims over 21 years, with payments between 10,000 and 165,000 dollars a claimant depending on severity, age at diagnosis and exposure. It received preliminary approval in a Missouri court in March 2026. The company reserved the right to withdraw if too many claimants opted out, which makes the remedy conditional on enough people accepting it, and the opt out deadline of 4 June 2026 fell three weeks before the Supreme Court removed the main alternative.",
                "source": "Bayer announcement of 17 February 2026; preliminary approval, St Louis Circuit Court, March 2026."
            }
        ],
        "cost": {
            "headline": "About 11 billion dollars paid, 7.25 billion proposed, and the claims route closed afterwards",
            "detail": "Roughly 100,000 claims have been settled for about 11 billion dollars since 2020, and juries have awarded over 8 billion in verdicts, many reduced on appeal. Litigation provisions were raised from 7.8 to 11.8 billion euros in February 2026. Roughly 65,000 claims were unresolved when the Supreme Court ruled. The product remains on sale and the label still carries no cancer warning."
        },
        "reading": "Every other file in this catalogue asks what a buyer could have seen. This one asks a different question, and it is the question the project has been avoiding: what happens after the buyer is harmed. Six routes to a method being left alone have been documented so far. It aged into culture. It makes no falsifiable claim. Each step is below the threshold of notice. It leaves no log. The outcome is falsifiable in theory and never falsified in practice. The rule's trigger condition is absent at the moment the method is used. This is a seventh and it runs the other way. The method is not left alone because the regulator failed to look. It is protected because the regulator looked, reached a conclusion, and wrote it on the label. Read the distinction the Court drew, because it inverts the thesis this catalogue has been assembling. Claims about whether a pesticide works are not preempted, because the agency never checks those. Claims about whether it is safe are, because the agency checks them thoroughly. The depth of the examination is what produces the immunity. A disclosure regime leaves a claimant free to argue that the disclosure was inadequate. A measurement regime, once the measurement is taken by the state and embedded in a licence, can close the argument entirely. That is the strongest available counterweight to the Lloyds reading, and it should sit next to it rather than be explained away. There is a harder point underneath. The thing being shielded is a sentence that does not exist. Nobody is defending a false statement on the Roundup label; the claim was that something was missing from it. The 1996 settlement with the New York Attorney General, where the company agreed to stop calling the product safer than table salt, shows what happens when there is a sentence to attack: it is reachable, cheaply and fast. An absence is not. And the timing of the settlement deserves recording without inference, because the inference is available to any reader. The company proposed 7.25 billion dollars on 17 February 2026, the opt out deadline was 4 June, oral argument in the Supreme Court was 27 April, and the decision that removed the main alternative route came on 25 June, three weeks after claimants had to choose. Objectors argued in May that the company was overstating what the pending ruling would do. It turned out to be understating it."
    },
]

add(TACTICS, COMPANIES)
