#!/usr/bin/env python3
"""Companies 17 to 19: Booking.com, Match Group, Adobe."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "scarcity-counter",
        "name": "Scarcity counter",
        "layer": "interface",
        "year": 2010,
        "year_confidence": "approximate",
        "mechanism": "Scarcity moved from supply to display. A count of units left, or of other people looking, turns a comparison into a contest.",
        "how": "The page shows a number. Rooms left, people viewing, bookings in the last day. The number is usually true of something narrow, a single room type or a count of open sessions, and is read as true of the thing being bought. Comparison stops, because comparison now appears to cost something.",
        "ancestor": "supply-withholding",
        "ancestor_note": "Withholding supply makes a thing genuinely scarce and says nothing about it. The counter says something and withholds nothing. One is a decision about production, the other is a line of text.",
        "origin": "Online travel platforms in the late 2000s. The form the Competition and Markets Authority named in February 2019 was the availability and popularity messaging on hotel booking sites.",
        "example_global": "The CMA found six booking sites giving a false impression of how popular or available a room was, with messages such as one room left at this price and booked four times in the last 24 hours, and found sold out hotels placed inside live search results so the remaining ones looked urgent. Three months after the undertakings were signed, Which? found Booking.com advertising the last double room with a private external bathroom at an Edinburgh guest house while seven en suite doubles were available at the same price.",
        "example_india": "The Competition Commission of India found in October 2022 that MakeMyTrip had shown hotels as sold out on its portals when they had in fact been delisted and may have had rooms available. That finding was made in a competition case about access to the market for hotels, not in a consumer case about what the buyer was told.",
        "potency": {
            "status": "contested",
            "summary": "The nearest controlled test did not separate counts from countdowns. Grouped together as urgency and scarcity, they produced 16.8 per cent acceptance against a 17.3 per cent control, which is below the control. No published experiment isolates a count of units.",
            "source": "Luguri and Strahilevitz 2021, Journal of Legal Analysis 13(1), 43 to 109"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by varying a room count on an otherwise identical listing. The flight scenario runs a countdown rather than a count, so this is the obvious second arm.",
        "law": {
            "india": {"status": "banned", "ref": "Consumer Protection (Dark Patterns) Guidelines 2023, which define false urgency to include implying scarcity."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Articles 6 and 7. Annex I point 7 names the claim that a product is available for a very limited time and does not name a count of units."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4. The CMA reached the counters in February 2019 under the general test on misleading practices and took undertakings rather than a penalty."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2023,
        "note": "A rule existed before the practice and still did not reach it. The limited time claim has been a listed banned practice in Europe since 2005. A count of units left is not that claim, and was reached only through the general prohibition on misleading practices, fourteen years later.",
        "law_family": "consumer"
    },
    {
        "id": "ranking-for-payment",
        "name": "Ranking for payment",
        "layer": "structure",
        "year": 1998,
        "year_confidence": "documented",
        "mechanism": "Authority transfer. A list read as an answer to the buyer's question is partly an answer to the seller's bid.",
        "how": "Position in a result list is sold, in whole or in part. No single entry is an advertisement, so no single entry needs a label. What has been bought is the order, and the order is what the buyer reads as the platform's judgement.",
        "ancestor": "shelf-position-purchase",
        "ancestor_note": "A slotting allowance buys one shelf in one shop and every shopper sees the same shelf. A paid ranking rebuilds itself for every search, so no two buyers can compare what they were shown.",
        "origin": "GoTo.com, launched by Bill Gross in February 1998, auctioned position in search results and ranked by bid. Booking platforms applied the same logic to commission.",
        "example_global": "The Competition and Markets Authority found in February 2019 that hotel booking sites ranked hotels partly on the commission the hotel paid, and took undertakings from six sites to tell buyers when results had been affected by commission. The obligation is to say so. No undertaking changed a ranking.",
        "example_india": "Rule 5(3)(f) of the Consumer Protection (E-Commerce) Rules 2020 requires a marketplace to publish an explanation of the main parameters determining ranking, in plain and intelligible language. It says nothing about what those parameters may be.",
        "potency": {
            "status": "untested",
            "summary": "No published comparison of a commission weighted ranking against a neutral one. The regulators that required disclosure did not measure what disclosure changed.",
            "source": "Competition and Markets Authority, online hotel booking undertakings, 6 February 2019"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by reordering an identical set of results and recording which is chosen. Not built yet.",
        "law": {
            "india": {"status": "restricted", "ref": "Consumer Protection (E-Commerce) Rules 2020, rule 5(3)(f)."},
            "eu": {"status": "restricted", "ref": "Directive 2011/83/EU Article 6a, inserted by Directive 2019/2161 and applicable from 28 May 2022, and Regulation 2019/1150 Article 5."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4, together with the February 2019 undertakings."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission staff letters to search engine companies, 27 June 2002, requiring paid placement to be distinguishable. No rule addresses a ranking that is partly weighted by payment without separate paid slots."}
        },
        "first_named": 2002,
        "note": "The remedy in all four jurisdictions is a sentence. A buyer is told that commission affects the order, and is not told by how much, for which hotel, or what the order would otherwise have been. Disclosing a parameter is not disclosing a result.",
        "law_family": "consumer"
    },
    {
        "id": "parity-clause",
        "name": "Parity clause",
        "layer": "pricing",
        "year": 2005,
        "year_confidence": "approximate",
        "mechanism": "Comparison is removed before it begins. Two independent sellers show the same price because a contract neither buyer can read requires it.",
        "how": "A platform's contract with a supplier forbids the supplier from offering a better price anywhere else, sometimes including the supplier's own site. Nothing is shown to the buyer and nothing on the page is false. The buyer checks three sites, finds one price, and concludes that it is the price.",
        "ancestor": "supply-withholding",
        "ancestor_note": "Withholding supply sets a price by controlling how much exists. A parity clause sets it by controlling where it is allowed to differ. Both act on the market rather than on the buyer, which is why both are reached by competition law and neither is reached by consumer law.",
        "origin": "Hotel booking platforms from the middle of the 2000s. Amazon applied the same clause to its marketplace sellers and withdrew it in Europe in 2013 after German and British investigations.",
        "example_global": "The Bundeskartellamt ordered Booking.com to drop both wide and narrow clauses in December 2015 and the German Federal Court of Justice held on 19 May 2021 that narrow best price clauses were incompatible with competition law. France banned all parity clauses in the Macron Law of August 2015, in force from 1 January 2016, with Austria, Italy, Belgium and Sweden following. Booking Holdings was designated a gatekeeper under the Digital Markets Act on 13 May 2024 and withdrew parity across the European Economic Area in December 2024.",
        "example_india": "The Competition Commission of India fined MakeMyTrip and Goibibo 223.48 crore rupees on 19 October 2022 for imposing wide price and room availability parity on hotel partners, and fined OYO 168.88 crore rupees for the related exclusivity arrangement. The order runs to 131 pages and sets both penalties at 5 per cent of relevant turnover. It treats narrow parity as capable of justification.",
        "potency": {
            "status": "observational",
            "summary": "A study of European hotel prices found that prices fell in France after Booking.com's 2015 commitment and again after the Macron Law, and did not move in Italy or Spain across the same window. The comparison is between countries rather than randomised.",
            "source": "Mantovani, Piga and Reggiani, The dynamics of online hotel prices and the EU Booking.com case, 2018"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The contract is between businesses and what the buyer experiences is the absence of a cheaper price to find, which cannot be staged without misrepresenting a real market.",
        "law": {
            "india": {"status": "restricted", "ref": "Competition Act 2002 sections 3(4) and 4. Competition Commission of India, Case 14 of 2019, order of 19 October 2022."},
            "eu": {"status": "banned", "ref": "Regulation 2022/1925 Article 5(3) for designated gatekeepers, with national prohibitions in France, Austria, Belgium and Italy."},
            "uk": {"status": "grey", "ref": "The Competition and Markets Authority closed its Booking.com investigation in September 2015 accepting narrow clauses, and nothing has replaced that position."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2015,
        "note": "The only entry whose target is a competitor rather than a buyer, and the one the law moved on hardest: contracts rewritten across a continent and penalties in nine figures. Set that against shelf position purchase, which is forty years old and has never been touched anywhere. The difference is not visibility and it is not harm. A parity clause leaves a signed document.",
        "law_family": "competition"
    },
    {
        "id": "fabricated-interest-signal",
        "name": "Fabricated interest signal",
        "layer": "language",
        "year": 2013,
        "year_confidence": "approximate",
        "mechanism": "Reciprocity, aimed at one person. A claim that a specific human being has already acted creates an obligation that no claim about a product can create.",
        "how": "A notification states an event rather than an offer. Somebody looked at you. Somebody messaged you. The reply is placed behind payment. The buyer is no longer deciding whether the service is worth the price, they are deciding whether to leave a person waiting.",
        "ancestor": "quantified-validation",
        "ancestor_note": "A like count is approval in the aggregate and nobody in particular is waiting. This names one person and puts the reply behind a wall.",
        "origin": "Dating and professional networking services from the early 2010s. The documented case is the Federal Trade Commission's 2019 complaint against Match Group.",
        "example_global": "The FTC alleged that Match sent non subscribers messages such as He just emailed you and Someone is interested in you, many of them generated by accounts Match had already flagged as likely fraudulent, about 90 per cent of which were later confirmed fraudulent. Nearly 500,000 subscriptions were bought within 24 hours of one of those messages between June 2016 and May 2018. The same messages were withheld from paying subscribers while fraud review ran.",
        "example_india": "Indian matrimonial and dating platforms run the same structure, with notice of an interest or a profile view shown free and the reply paid for. The 2023 guidelines name thirteen patterns and none of them is this one.",
        "potency": {
            "status": "observational",
            "summary": "Nearly 500,000 subscriptions within 24 hours of a message, across a 24 month window, with no control group. That is a conversion count and not an effect size.",
            "source": "FTC v Match Group, complaint, Northern District of Texas, 25 September 2019"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by showing a notice of interest from an account the participant cannot check and recording whether they pay to reply. It would mean telling a participant that somebody likes them when nobody does, so it is recorded as testable and deliberately left unbuilt.",
        "law": {
            "india": {"status": "grey", "ref": "Consumer Protection Act 2019 section 2(47) would reach a message that is false. Nothing names the practice."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Article 6 on misleading actions. Annex I point 22 covers falsely representing oneself as a consumer and does not cover a platform generated notice."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4, misleading actions."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Act section 5. The 2019 complaint against Match Group is the only action anywhere."}
        },
        "first_named": None,
        "note": "What the law reached was the forgery, not the mechanism. A real message from a real account, placed at the top of an inbox by a platform that decides the order, produces the same purchase and breaks no rule in any of the four jurisdictions.",
        "law_family": "consumer"
    },
    {
        "id": "conditional-guarantee",
        "name": "Conditional guarantee",
        "layer": "structure",
        "year": 2013,
        "year_confidence": "approximate",
        "mechanism": "The promise is read at the moment of purchase and the conditions are tested at the moment of redemption, and almost nobody is present for the second one.",
        "how": "A refund or an extension is offered if the product does not work. The conditions sit behind a link: a photograph within seven days, five contacts a month, a claim made in one particular week on one particular page. Each condition is reasonable on its own. The set of them is a filter.",
        "ancestor": "terms-after-commitment",
        "ancestor_note": "Terms after commitment puts the disclosure behind the payment. This puts the obligation behind the disclosure, so a buyer who read every word still loses the guarantee unless they also kept a calendar.",
        "origin": "Mail in rebates in American retail are the older form. The online version is documented in the Federal Trade Commission's 2019 case against Match Group.",
        "example_global": "Of nearly 2.5 million guarantee eligible subscriptions bought between 2013 and 2016, 32,438 free six month extensions were awarded. That is a redemption rate of 1.3 per cent. Close to a million buyers of the guarantee were billed for a second six month term instead.",
        "example_india": "No Indian regulator has examined a conditional guarantee. The structure appears wherever a refund promise is advertised in the offer and its conditions live in a separate policy page, and it is not among the thirteen patterns the 2023 guidelines name.",
        "potency": {
            "status": "observational",
            "summary": "A 1.3 per cent redemption rate among people who qualified to buy the guarantee. There is no control, because no version of the offer exists with the conditions on the purchase screen.",
            "source": "FTC v Match Group, complaint, Northern District of Texas, 25 September 2019"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same guarantee twice, once with the conditions on the purchase screen and once behind a link, then recording both purchases and later redemptions. That needs two sessions weeks apart, so it is out of scope for this build.",
        "law": {
            "india": {"status": "grey", "ref": "Consumer Protection Act 2019 section 2(47) covers a false guarantee. Nothing addresses a true guarantee with conditions nobody reaches."},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Article 7(4), material information at the point of an invitation to purchase."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4, misleading omissions."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Act section 5. The order of 12 August 2025 requires the conditions of any guarantee to be disclosed clearly and prominently."}
        },
        "first_named": None,
        "law_family": "consumer",
        "note": None
    },
    {
        "id": "exit-fee",
        "name": "Exit fee",
        "layer": "pricing",
        "year": 1997,
        "year_confidence": "approximate",
        "mechanism": "The cost of leaving is set after the cost of joining has been compared. It then works as a loss, while continuing to pay works as the status quo.",
        "how": "A charge is attached to ending the contract rather than to starting it. Buyers compare entry prices, so the exit price faces no competitive pressure at all. It is disclosed somewhere, and is usually read for the first time by a person who has already decided to leave.",
        "ancestor": "penalty-fee-architecture",
        "ancestor_note": "A penalty fee charges for breaking a rule inside the relationship. An exit fee charges for ending it, so the only way to avoid it is to stay.",
        "origin": "United States mobile carriers from the late 1990s, where a subsidised handset was recovered through a termination charge.",
        "example_global": "The Department of Justice complaint against Adobe of 17 June 2024 describes an early termination fee of half the remaining payments on the annual paid monthly plan, set out in fine print and behind optional text boxes and hyperlinks, and reached by most buyers only at the cancellation screen. An unredacted version released on 25 July 2024 quotes an Adobe executive describing the fee as a bit like heroin for Adobe. Adobe settled on 13 March 2026 for 150 million dollars, half of it paid in free services, denying wrongdoing.",
        "example_india": "Prepaid is the default in Indian mobile, so the mechanism arrives here through software subscriptions, gym contracts and annual broadband plans instead. Neither the Consumer Protection Act 2019 nor the 2023 guidelines name it.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size for an exit fee on retention. Adobe's own view of what the fee was worth is quoted in the complaint and is not a measurement.",
            "source": "United States v Adobe Inc, Northern District of California, 5:24-cv-03630, 17 June 2024"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. A cancellation screen only works on somebody who believes the subscription is real and their own.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2018/1972 Article 105 limits early termination charges in electronic communications contracts. No instrument limits them in any other sector."},
            "uk": {"status": "restricted", "ref": "Consumer Rights Act 2015 section 62 on unfair terms, and Consumer Contracts Regulations 2013 regulation 40 on information before contract. Neither caps the charge."},
            "us": {"status": "restricted", "ref": "Restore Online Shoppers' Confidence Act 2010, 15 U.S.C. 8403, requires material terms to be disclosed clearly before billing. The 2024 complaint is about disclosure of the fee and not about the fee."}
        },
        "first_named": 2018,
        "note": "Every instrument here regulates the sentence and not the number. The fee may be half the remaining contract, or all of it, in any of the four jurisdictions, as long as it is written somewhere a reasonable person would find it.",
        "law_family": "consumer"
    },
    {
        "id": "commitment-by-instalment",
        "name": "Commitment by instalment",
        "layer": "pricing",
        "year": 2012,
        "year_confidence": "documented",
        "mechanism": "Unit substitution. The obligation is annual and the figure on the screen is monthly, so the comparison the buyer runs is between two monthly numbers that stand for different things.",
        "how": "Three plans are offered: monthly, annual paid monthly, annual prepaid. The middle one carries the lowest monthly figure and a twelve month obligation, and arrives already selected. A buyer comparing monthly figures picks the smallest one and has signed for a year.",
        "ancestor": "deferred-pain",
        "ancestor_note": "Instalment credit splits a price so that paying does not register. This splits a price so that the length of the obligation does not register. The money is felt and the term is not.",
        "origin": "Adobe moved Creative Suite to Creative Cloud subscriptions from April 2012 and stopped updating the boxed product the following year. The three plan layout dates from that change.",
        "example_global": "The annual paid monthly plan was the preselected default across Acrobat, Photoshop and Illustrator. The Department of Justice complaint of 17 June 2024 alleges the twelve month commitment and the fee for leaving it early were placed in fine print and behind optional text boxes and hyperlinks, in breach of the Restore Online Shoppers' Confidence Act.",
        "example_india": "Software, streaming and fitness subscriptions sold in India use the same three plan layout with the annual plan quoted per month. The E-Commerce Rules of 2020 require the total price to be displayed, and a monthly figure attached to an annual term is a true price for a different unit, so the requirement is met.",
        "potency": {
            "status": "untested",
            "summary": "No published experiment comparing an annual term quoted monthly against the same term quoted as a total.",
            "source": "United States v Adobe Inc, Northern District of California, 17 June 2024"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on a single screen by quoting one twelve month contract as a monthly figure and as a total, then recording which is chosen. The cheapest unbuilt test in the catalogue.",
        "law": {
            "india": {"status": "legal", "ref": "The E-Commerce Rules 2020 require display of the total price of a good or service. A monthly figure for an annual term is not treated as a partial price."},
            "eu": {"status": "restricted", "ref": "Directive 2011/83/EU Article 6(1)(e), which requires the total price including total costs over the contract period."},
            "uk": {"status": "restricted", "ref": "Consumer Contracts Regulations 2013 Schedule 2, total price including the total costs per billing period."},
            "us": {"status": "restricted", "ref": "Restore Online Shoppers' Confidence Act 2010, clear and conspicuous disclosure of material terms."}
        },
        "first_named": 2011,
        "note": "The European rule requiring a total price for the whole contract period was adopted the year before Creative Cloud launched. The plan ran for twelve years in Europe anyway, and the case that ended it was brought in the one jurisdiction with no such rule.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "booking",
        "name": "Booking.com and the hotel booking sites",
        "sector": "Online travel",
        "reach": "Booking Holdings is the largest accommodation platform in Europe and was designated a gatekeeper under the Digital Markets Act in May 2024.",
        "founded": 1996,
        "why_here": "February 2019 is the first time any of the four regulators took coordinated action on exactly the patterns this catalogue lists: four practices, six companies, one day. It is the closest thing available to a clean before and after, and three months later a consumer group went back and found the practices still running.",
        "layers": {
            "brand": "Trust assembled out of other people's words. Review scores, verified stay badges and a green tick, none of it written by the company that benefits from it.",
            "language": "Rooms are counted rather than described. One room left at this price. Booked four times in the last 24 hours. Twelve people are looking at this hotel.",
            "pricing": "The headline is the room. Taxes, resort fees and cleaning charges arrive later, and the struck through comparison is taken from a different room on a different night.",
            "structure": "The ranking is the product. Position in the list is partly a function of the commission the hotel has agreed to pay, and the buyer reads position as relevance.",
            "interface": "A list that never settles. Prices and availability move while the page is being read, so pausing to think looks expensive.",
            "story": "Travel as a race against other travellers. Everyone else is booking, and the place you wanted is going."
        },
        "findings": [
            {
                "tactic": "scarcity-counter",
                "grade": "regulator",
                "evidence": "The CMA found sites giving a false impression of a room's popularity or availability, and found examples of hotels that were already sold out being placed inside search results to make the remaining options look urgent. Six sites gave binding undertakings on 6 February 2019, with every change due by 1 September 2019.",
                "source": "Competition and Markets Authority, undertakings from Expedia, Booking.com, Agoda, Hotels.com, ebookers and trivago, 6 February 2019."
            },
            {
                "tactic": "scarcity-counter",
                "grade": "audit",
                "evidence": "Three months after the undertakings and before the compliance deadline, Which? found Booking.com advertising the last double room with a private external bathroom at an Edinburgh guest house while seven en suite doubles remained available at the same price.",
                "source": "Which?, hotel booking site research, May 2019."
            },
            {
                "tactic": "ranking-for-payment",
                "grade": "regulator",
                "evidence": "The CMA found that the order of hotels was affected by the commission a hotel paid. The undertaking requires the sites to tell buyers when that is the case. It does not require the commission weighting to be removed, reduced or quantified.",
                "source": "Competition and Markets Authority, online hotel booking undertakings, 6 February 2019."
            },
            {
                "tactic": "strikethrough-anchor",
                "grade": "regulator",
                "evidence": "Discount claims were compared against prices that did not apply to the search the buyer had run, including a weekend rate shown against a weekday rate, and a luxury suite shown against a standard room.",
                "source": "Competition and Markets Authority, online hotel booking undertakings, 6 February 2019."
            },
            {
                "tactic": "drip-pricing",
                "grade": "regulator",
                "evidence": "Compulsory charges including taxes and resort fees were left out of the headline price. The sites undertook to show the full amount payable upfront. Which? subsequently found Agoda adding 30 pounds of tax and service fee later in the flow on a New York hotel.",
                "source": "Competition and Markets Authority undertakings, 6 February 2019; Which?, May 2019."
            },
            {
                "tactic": "parity-clause",
                "grade": "court",
                "evidence": "The Bundeskartellamt prohibited both wide and narrow best price clauses in December 2015 and the German Federal Court of Justice upheld that on 19 May 2021. France had already banned all parity clauses in the Macron Law of August 2015. Booking withdrew parity across the European Economic Area in December 2024 under Article 5(3) of the Digital Markets Act.",
                "source": "Bundeskartellamt decision, December 2015; German Federal Court of Justice, 19 May 2021; Regulation 2022/1925."
            },
            {
                "tactic": "parity-clause",
                "grade": "regulator",
                "evidence": "The Competition Commission of India fined MakeMyTrip and Goibibo 223.48 crore rupees and OYO 168.88 crore rupees on 19 October 2022, in a 131 page order, for wide price and room availability parity and for an exclusivity arrangement that delisted competing budget chains. Penalties were set at 5 per cent of relevant turnover.",
                "source": "Competition Commission of India, Case 14 of 2019, order of 19 October 2022."
            }
        ],
        "cost": {
            "headline": "Nothing in the consumer case. 392 crore rupees in the competition case",
            "detail": "The February 2019 action produced undertakings and no penalty, because the CMA could not fine for a consumer law breach at the time and would have had to go to the High Court. Direct fining power of up to 10 per cent of global turnover arrived only with the Digital Markets, Competition and Consumers Act 2024, in force from April 2025. The parity clause cases were brought under competition law instead, and produced 392.36 crore rupees of penalties in India alone, a prohibition upheld by Germany's highest civil court, statutory bans in four European countries and a contractual change across thirty European markets."
        },
        "reading": "One company, two bodies of law, and the difference is not harm or visibility. The consumer side reached a counter on a screen that had been shown to millions of people, and it produced a promise to behave. Which? went back in May and found the counters still there. The competition side reached a clause buried in a commercial contract that no buyer has ever read, and it rewrote the contracts of an entire industry across a continent. The buyer facing practice was the visible one. It is also the one that survived. What separates them is that a parity clause exists as a document. Someone can print it, put it in front of a tribunal and say, this sentence is the offence. A message reading one room left at this price exists for nine seconds, for one person, on one phone, and then the page refreshes. The Edinburgh case only became evidence because a journalist thought to screenshot a guest house listing and then count the other rooms. Route four of this catalogue says a tactic survives when it leaves no log. The parity clause is the control for that claim. It is the most hidden thing in this entry and the most heavily punished, because it is the only one written down."
    },
    {
        "id": "match",
        "name": "Match Group",
        "sector": "Online dating",
        "reach": "Match.com, Tinder, OkCupid, Hinge, PlentyOfFish and The League. Dallas based, operating in most countries including India.",
        "founded": 1995,
        "why_here": "Every other company in this catalogue persuades with a claim about its product. This one persuades with a claim about another human being. It is the cleanest available test of whether the law can reach a message whose subject is a person rather than a price.",
        "layers": {
            "brand": "A service that sells the absence of its own outcome. Every day the product works is a day the subscription ends.",
            "language": "The second person, in the past tense. He just emailed you. Someone is interested in you. The sentence reports an event rather than making an offer, and an event cannot be compared to a competitor.",
            "pricing": "A monthly fee against a search with no end date and no definition of success.",
            "structure": "The message arrives free and the reply is paid for. The wall sits exactly at the point where a person has just been told that somebody wants them.",
            "interface": "A notification badge, the only element in this catalogue whose entire purpose is to be cleared.",
            "story": "Loneliness restated as a solvable problem with a monthly price."
        },
        "findings": [
            {
                "tactic": "fabricated-interest-signal",
                "grade": "regulator",
                "evidence": "The FTC alleged that until mid 2018 Match sent non subscribers advertisements reading He just emailed you and Someone is interested in you, many carrying communications from accounts Match had already flagged as likely fraudulent, about 90 per cent of which were later confirmed as fraudulent. In some months between 2013 and 2016 more than half of the instant messages and favourites a user received came from fraudulent accounts. Between June 2016 and May 2018 nearly 500,000 subscriptions were bought within 24 hours of receiving one.",
                "source": "FTC v Match Group, Northern District of Texas, complaint filed 25 September 2019."
            },
            {
                "tactic": "fabricated-interest-signal",
                "grade": "regulator",
                "evidence": "The same communications were held back from paying subscribers while fraud review was carried out, and forwarded to people who had not paid. The fraud filter was applied as a function of whether the recipient was a customer.",
                "source": "FTC v Match Group, complaint, 25 September 2019."
            },
            {
                "tactic": "conditional-guarantee",
                "grade": "regulator",
                "evidence": "A free six month subscription was offered to anyone who did not meet someone special. The conditions sat behind a Learn more link and required an approved public photo within seven days, contact with at least five subscribers a month, and a claim made in the final week on a separate progress page. Of nearly 2.5 million guarantee eligible subscriptions bought between 2013 and 2016, 32,438 extensions were awarded, a redemption rate of 1.3 per cent, while close to a million of those buyers were billed for a second six month term.",
                "source": "FTC v Match Group, complaint, 25 September 2019."
            },
            {
                "tactic": "subscription-trap",
                "grade": "regulator",
                "evidence": "An internal Match presentation from 2015 described the cancellation flow as hard to find, tedious, and confusing, and noted that members often think they have cancelled when they have not and end up with unwanted renewals. The FTC charged this as a breach of the Restore Online Shoppers' Confidence Act.",
                "source": "FTC v Match Group, complaint, 25 September 2019."
            },
            {
                "tactic": "dispute-punishment",
                "grade": "regulator",
                "evidence": "Subscribers who filed a billing dispute and lost had their accounts suspended, so the company kept the payment and withdrew the service it had been paid for. The August 2025 order bars the practice permanently.",
                "source": "FTC v Match Group, stipulated order, 12 August 2025."
            }
        ],
        "cost": {
            "headline": "14 million dollars, and six years",
            "detail": "The complaint was filed on 25 September 2019 and the stipulated order was announced on 12 August 2025, approved by the Commission 3 to 0. Match Group neither admits nor denies the allegations and waived appeal. The order requires clear disclosure of guarantee conditions, a simple cancellation route, and an end to locking out subscribers who dispute a charge. Against the FTC's own figure of nearly 500,000 subscriptions bought within a day of one of those messages, in a 24 month slice of a six year period, the payment works out at under 28 dollars each."
        },
        "reading": "The conduct that drew the case had already stopped before the case began. The advertisements ran until mid 2018 and the complaint was filed in September 2019, so the remedy arrived seven years after the practice ended. That gap is not an argument about regulators being slow. It is an argument about what they can hold. What the FTC could grip here were two things that could be checked against a record: a guarantee with written conditions, where the redemption rate could be counted at 32,438 out of 2.5 million, and a cancellation flow the company had described in its own slide deck as hard to find, tedious, and confusing. Both leave documents. The mechanism itself was never reached. The FTC's case about the messages is that they came from fraudulent accounts, which makes them false statements of fact. Remove the fraud and nothing changes for the buyer: a real message from a real person, placed at the top of an inbox by a platform that decides the order and puts the reply behind a paywall, produces exactly the same purchase and breaks no rule in any of the four jurisdictions. The one detail in this file that nobody has regulated anywhere is the asymmetry. Suspected fraudulent messages were withheld from people who had paid and forwarded to people who had not. The protection was switched on by payment."
    },
    {
        "id": "adobe",
        "name": "Adobe",
        "sector": "Creative and document software",
        "reach": "Creative Cloud and Acrobat. Standard equipment in design, publishing and architecture worldwide, including across Indian studios and agencies.",
        "founded": 1982,
        "why_here": "Everything else in this catalogue is aimed at somebody buying for themselves, quickly, often on a phone. This is aimed at a professional at a desk who needs the software to open files they already own. If these methods only work on impulse, they should fail here.",
        "layers": {
            "brand": "The default tool of a profession. The file format is the lock and the subscription is the key.",
            "language": "Annual, paid monthly. Three words that carry a twelve month obligation inside the grammar of a monthly bill.",
            "pricing": "A monthly figure for an annual commitment, set below the figure for a genuine monthly plan, so the longer obligation reads as the cheaper choice.",
            "structure": "A charge for leaving set at half the remaining payments, so cancelling in month two costs five months of fees for software that stops working that day.",
            "interface": "A cancellation route through several pages and pop ups, and by telephone through transfers and dropped calls.",
            "story": "Creative work recast as a continuing relationship rather than a purchase. The thing that used to sit on a shelf now has to be rented in order to stay open."
        },
        "findings": [
            {
                "tactic": "commitment-by-instalment",
                "grade": "regulator",
                "evidence": "Adobe offered monthly, annual paid monthly and annual prepaid plans, with annual paid monthly preselected as the default. The complaint alleges the one year commitment and the fee for ending it early were hidden in fine print and behind optional text boxes and hyperlinks, so most buyers never saw them.",
                "source": "United States v Adobe Inc, Northern District of California, 5:24-cv-03630, complaint filed 17 June 2024."
            },
            {
                "tactic": "exit-fee",
                "grade": "regulator",
                "evidence": "The early termination fee is 50 per cent of the payments remaining in the first year. The complaint states that disclosures were buried in small print or required hovering over small icons, and that Adobe used the fee to ambush consumers and deter them from cancelling, turning it into a retention tool. An unredacted version released on 25 July 2024 quotes a company executive describing the fee as a bit like heroin for Adobe. Adobe's general counsel said the agency was taking four year old conversations out of context.",
                "source": "United States v Adobe Inc, complaint, 17 June 2024; unredacted complaint released 25 July 2024."
            },
            {
                "tactic": "manufactured-inconvenience",
                "grade": "regulator",
                "evidence": "Cancelling required navigating multiple web pages and pop ups. By telephone and live chat, consumers reported dropped calls, repeated transfers and having to restate their reason for calling. Some who believed they had cancelled continued to be charged until they found the charges on a card statement.",
                "source": "United States v Adobe Inc, complaint, 17 June 2024."
            },
            {
                "tactic": "subscription-trap",
                "grade": "regulator",
                "evidence": "The Federal Trade Commission charged breaches of the Restore Online Shoppers' Confidence Act for failing to disclose material terms clearly, failing to obtain express informed consent, and failing to provide a simple cancellation mechanism. Two executives, David Wadhwani and Maninder Sawhney, were named personally as having directed or controlled the practices.",
                "source": "Federal Trade Commission, statement of Samuel Levine, 17 June 2024."
            }
        ],
        "cost": {
            "headline": "150 million dollars, half of it paid in software",
            "detail": "Adobe settled on 13 March 2026 for a 75 million dollar civil penalty and a further 75 million dollars in free services to customers, subject to court approval, denying wrongdoing. Going forward it must disclose the early termination fee and how it is calculated before enrolment, warn users of free trials longer than seven days before converting them to a paid plan carrying the fee, and provide a simple route to cancel."
        },
        "reading": "Start with the buyer, because the buyer is the point of this entry. This is a working professional, spending company money or their own, on a tool they use every day, with files that open in nothing else. Not distracted, not impulsive, not young. The same four moves worked: the costly option preselected, the term stated in a smaller unit than the obligation, the exit priced after the entry was compared, and friction concentrated at the door out. That rules out one comfortable explanation. These methods are not a tax on inattention. Then look at the remedy. Half of a 150 million dollar settlement is paid in Adobe software, which means half the penalty is discharged by putting more people inside the product the case was about. Set that beside the Amazon settlement of September 2025, where 1.5 billion dollars went back as cash to roughly 35 million people. Same regulator, same statute, five months apart. Last, the dates. Creative Cloud launched in April 2012. The European rule requiring a total price for the whole contract period, Article 6(1)(e) of Directive 2011/83, was adopted in 2011, before the plan existed. The plan ran in Europe for twelve years regardless, and the case that finally ended it was brought in the one jurisdiction of the four that has no such rule."
    },
]

add(TACTICS, COMPANIES)
