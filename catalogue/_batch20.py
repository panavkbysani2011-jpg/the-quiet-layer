#!/usr/bin/env python3
"""Companies 20 to 22: Tesco, Reliance Jio, the mobile carrier billing layer."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "membership-conditional-price",
        "name": "Membership conditional price",
        "layer": "pricing",
        "year": 1995,
        "year_confidence": "approximate",
        "mechanism": "Two prices for one item, separated by identity rather than by quantity or timing. The lower price is real and conditional, so the higher one stops being a price and becomes a charge for staying anonymous.",
        "how": "The shelf label carries both figures. Nothing is concealed and the discount is usually genuine. What has changed is that the cheaper number now requires an account, an application and a record of every basket, and the buyer who declines pays the difference.",
        "ancestor": "strikethrough-anchor",
        "ancestor_note": "A strikethrough anchor shows a price nobody can pay any more. This shows a price somebody is paying right now, at the same till, for being unwilling to hand over a name.",
        "origin": "American grocery chains from the middle of the 1990s, where the card price and the shelf price were printed on one label. Tesco began Clubcard Prices in 2019 and Sainsbury's launched Nectar Prices in April 2023.",
        "example_global": "The Competition and Markets Authority examined close to 50,000 loyalty priced products at five supermarkets over a year and compared them with the same branded products at six others. It found that 92 per cent offered a genuine saving against the usual price, averaging 17 to 25 per cent, and found very little evidence that usual prices had been raised to make the offers look better.",
        "example_india": "Paid tiers such as Swiggy One and Zepto Pass apply the same split to delivery and item prices in Indian quick commerce. Neither the 2023 guidelines nor the E-Commerce Rules of 2020 say anything about charging two prices for one item.",
        "potency": {
            "status": "observational",
            "summary": "The only large audit measured whether the discount was genuine and found that it was. It did not measure what the two tier label does to a basket, and nobody else has either.",
            "source": "Competition and Markets Authority, loyalty pricing in the groceries sector, 27 November 2024"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by pricing one item at two levels on the same screen, the lower one conditional on creating an account, and recording both the purchase and whether the account is created.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "restricted", "ref": "Competition and Markets Authority guidance on loyalty pricing, 27 November 2024, issued alongside the Digital Markets, Competition and Consumers Act 2024 regime. It addresses how savings are described and how accessible the scheme is, not whether two prices may exist."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2024,
        "note": "Useful for the opposite reason to the rest of the catalogue. A regulator looked properly, at fifty thousand products across a year, and found the practice honest, while 55 per cent of shoppers believed the non member price had been inflated. People over report the methods that are not working on them as readily as they under report the ones that are, which is why a visibility figure is worth nothing until false alarms are subtracted from it.",
        "law_family": "consumer"
    },
    {
        "id": "free-entry-conversion",
        "name": "Free entry conversion",
        "layer": "pricing",
        "year": 1996,
        "year_confidence": "approximate",
        "mechanism": "Price is removed during the period when habits form and restored after the alternatives have repriced or gone. At the moment the price appears there is less left to compare it against.",
        "how": "The service is given away outright, not discounted. Competitors cannot match zero without the same balance sheet, so they lose users or cut prices until they cannot. When charging starts, the buyer compares the new price with their own habit rather than with a rival.",
        "ancestor": "dependence-by-design",
        "ancestor_note": "Dependence by design makes a product hard to stop using. This makes a market hard to leave, because by the time the price arrives the alternatives have changed shape.",
        "origin": "Free consumer internet services from the middle of the 1990s, where the product was given away until the user base became the asset.",
        "example_global": "Lina Khan's 2017 analysis of Amazon in the Yale Law Journal argues that predatory pricing doctrine, which requires proof of below cost pricing and a dangerous probability of recoupment, cannot reach a platform that grows by sustained losses, because the harm appears in market structure rather than in a later price rise that can be proved in advance.",
        "example_india": "Reliance Jio launched on 5 September 2016 and gave away voice and data for 170 days, announcing 100 million subscribers in February 2017. Charging began on 1 April 2017 through Jio Prime, a 99 rupee annual membership with a 303 rupee monthly recharge. Airtel complained to the Competition Commission of India in February 2017 and the complaint was dismissed on 9 June 2017 in a 17 page order, because Jio held 6.4 per cent of subscribers and was therefore not dominant.",
        "potency": {
            "status": "observational",
            "summary": "A hundred million subscribers inside 170 days of free service. There is no counterfactual, because no competitor ran the same launch without the free period.",
            "source": "Competition Commission of India, order of 9 June 2017; Reliance Jio announcements, February and March 2017"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism runs over months and acts on the alternatives rather than on the buyer.",
        "law": {
            "india": {"status": "legal", "ref": "Competition Act 2002 section 4 reaches predatory pricing only by a dominant enterprise."},
            "eu": {"status": "legal", "ref": "Article 102 TFEU applies to abuse of a dominant position. Below cost pricing by a non dominant entrant falls outside it."},
            "uk": {"status": "legal", "ref": "Chapter II of the Competition Act 1998 requires dominance."},
            "us": {"status": "legal", "ref": "Brooke Group v Brown and Williamson Tobacco, 509 U.S. 209 (1993), requires pricing below cost and a dangerous probability of recouping the losses."}
        },
        "first_named": None,
        "note": "The law here is not missing. It is pointed at a moment that does not exist. Predatory pricing rules in all four jurisdictions require dominance, and an entrant giving the product away does not have it. By the time dominance arrives the price is back above cost and there is nothing left to prosecute. The rule works exactly as written and reaches nothing.",
        "law_family": "competition"
    },
    {
        "id": "payment-moment-removal",
        "name": "Payment moment removal",
        "layer": "structure",
        "year": 1997,
        "year_confidence": "documented",
        "mechanism": "The pain of paying needs an event to attach itself to. Remove the event and the money stops registering as spent.",
        "how": "The basket, the confirmation and the card entry are taken out. One tap completes the purchase, or the charge simply joins a bill that already exists. Nothing about the price changes. What changes is whether the buyer ever experiences paying it.",
        "ancestor": "deferred-pain",
        "ancestor_note": "Deferred pain moves the payment to later, so the purchase and the pain are never felt together. This removes the event altogether, so there is no later either.",
        "origin": "Amazon filed the patent for one click ordering on 12 September 1997 and it was granted in September 1999. Saved cards, carrier billing and standing mandates are the same move on different rails.",
        "example_global": "Prelec and Simester ran sealed bid auctions for real tickets and found willingness to pay up to 100 per cent higher when the winner would pay by credit card rather than cash, with everything else held constant.",
        "example_india": "Carrier billing and standing mandates both complete a payment with no screen at all. The Reserve Bank of India requires an additional factor of authentication for card payments and exempts recurring mandates below a value limit it sets, which is exactly the point at which the moment disappears.",
        "potency": {
            "status": "published",
            "summary": "Willingness to pay up to 100 per cent higher for the same real item when payment was by card rather than cash.",
            "source": "Prelec and Simester 2001, Marketing Letters 12(1), 5 to 12"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by running one checkout with a stored card and one with card entry, holding every other element constant, and comparing total spend. The handset scenario could carry it as a third arm.",
        "law": {
            "india": {"status": "restricted", "ref": "Reserve Bank of India additional factor of authentication requirements, with exemptions for small value and recurring mandates."},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2015/2366 Article 97, strong customer authentication, with exemptions for low value and recurring payments."},
            "uk": {"status": "restricted", "ref": "Payment Services Regulations 2017, strong customer authentication."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2015,
        "note": "Every instrument here is a payments rule written to stop fraud. None was written to restore the moment at which a person notices they are spending, and each one carries exemptions in precisely the places where that moment has been removed.",
        "law_family": "consumer"
    },
    {
        "id": "silent-enrolment",
        "name": "Silent enrolment",
        "layer": "structure",
        "year": 2002,
        "year_confidence": "approximate",
        "mechanism": "A recurring charge begins with no purchase event at all. There is no basket to review, no total to see and no confirmation to give, so there is nothing to decline.",
        "how": "A tap on a banner, a wrong key on a voice menu or an opened link starts a subscription billed to an account the buyer already holds. The first evidence is a smaller balance or a line on a statement, often under a heading that names no service.",
        "ancestor": "preselected-addon",
        "ancestor_note": "A preselected add on is a box that could have been unticked, inside a basket the buyer can see. Here there is no box, no basket and no checkout. The purchase has no screen.",
        "origin": "Premium rate text subscriptions from the early 2000s, billed through the mobile operator and shared with it.",
        "example_global": "Charges were typically 9.99 dollars a month for horoscopes, trivia and sports scores, and carriers kept 30 to 40 per cent of each one. The chairman of the Federal Communications Commission estimated that 20 million Americans a year were being charged this way. When the FCC asked the carriers to produce proof that customers had asked for the services, they could not.",
        "example_india": "The Telecom Regulatory Authority of India ordered operators on 4 July 2011 to obtain explicit consent, introduced a common complaint number across all networks from 1 February 2013, and on 10 July 2013 required a second confirmation taken through a consent gateway owned by a third party rather than by the operator. Complaints about wrongly activated services fell from 75,117 in July 2013 to 9,338 in August, a fall of 87.56 per cent in one month.",
        "potency": {
            "status": "observational",
            "summary": "Complaints fell 87.56 per cent in the month after the second confirmation was moved outside the seller's control. Complaints are a proxy for activations and the comparison is before and after rather than randomised. No other intervention in this catalogue produced a change of that size that quickly.",
            "source": "Telecom Regulatory Authority of India, figures released October 2013"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism needs a billing relationship the participant already holds.",
        "law": {
            "india": {"status": "banned", "ref": "Telecom Consumers Protection Regulations 2012 and the TRAI direction of 10 July 2013 requiring double confirmation through an independent consent gateway."},
            "eu": {"status": "restricted", "ref": "Directive 2011/83/EU Article 22, which requires express consent for any payment beyond the main contract."},
            "uk": {"status": "restricted", "ref": "Phone-paid Services Authority Code of Practice, which requires verifiable consent before a charge is raised."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Act section 5 and Federal Communications Commission truth in billing rules, applied in settlements with AT&T in October 2014, T-Mobile in December 2014, and Verizon and Sprint in May 2015."}
        },
        "first_named": 2011,
        "note": "Two regulators reached the same practice in the same decade by opposite routes. The United States priced it afterwards: 353 million dollars across four carriers and about eighteen months of proceedings. India changed who owns the consent step, and the complaints fell by 87.56 per cent in one month, with no penalty paid by anybody.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "tesco",
        "name": "Tesco and supermarket loyalty pricing",
        "sector": "Groceries",
        "reach": "The largest grocer in the United Kingdom. Tesco says around 8,000 products carry a Clubcard price each week and that members save up to 385 pounds a year.",
        "founded": 1919,
        "why_here": "Every other audit in this file found something. This one is here because a regulator spent a year on 50,000 prices and found the practice broadly honest. A catalogue that only contains confirmations is not a catalogue, it is an argument with evidence attached.",
        "layers": {
            "brand": "The card as membership rather than as a discount. Belonging is the product and the saving is the proof of belonging.",
            "language": "Clubcard Price is written as the name of a price, not as the description of an offer. A name does not invite the question of what it is lower than.",
            "pricing": "Two figures on one yellow label, both real, both available in the same shop at the same moment, separated only by whether the buyer has an account.",
            "structure": "The cheaper price needs an account, an application and a phone, which means the discount is also an enrolment.",
            "interface": "The label does the comparison for the shopper and shows the saving already worked out, so the arithmetic that would otherwise happen in the aisle does not happen.",
            "story": "Shopping as membership. The household becomes a record, and the record is what the lower price is paid with."
        },
        "findings": [
            {
                "tactic": "membership-conditional-price",
                "grade": "audit",
                "evidence": "The CMA analysed close to 50,000 loyalty priced products at Tesco, Sainsbury's, Waitrose, Co-op and Morrisons across a year, comparing them with the same branded goods at six other retailers. It found 92 per cent offered a genuine saving against the usual price, averaging 17 to 25 per cent, and found very little evidence that usual prices had been raised beforehand. Loyalty prices were generally among the cheapest available but not always the cheapest.",
                "source": "Competition and Markets Authority, loyalty pricing in the groceries sector, final report, 27 November 2024."
            },
            {
                "tactic": "membership-conditional-price",
                "grade": "audit",
                "evidence": "In the CMA's own survey, 55 per cent of shoppers believed the price for non members was inflated during loyalty promotions. The price analysis did not support that belief. Seventy six per cent said loyalty pricing had not changed where they shop and 24 per cent said they now compare prices more often.",
                "source": "Competition and Markets Authority, consumer survey within the loyalty pricing review, November 2024."
            },
            {
                "tactic": "strikethrough-anchor",
                "grade": "audit",
                "evidence": "Which? tracked 141 Clubcard and Nectar prices over six months and found 29 per cent of member only promotions had been at their stated regular price for less than half that period. Heinz Salad Cream at Tesco carried a Clubcard price of 3.50 pounds against a regular price of 3.90, which had been 2.99 for several weeks until it was raised 22 days before the promotion, and had held at 3.90 for 25 days out of 183. Both retailers disputed the method and said their rules were endorsed by their Trading Standards Primary Authority.",
                "source": "Which?, loyalty pricing research, September 2023."
            },
            {
                "tactic": "personalised-pricing",
                "grade": "regulator",
                "evidence": "The CMA also examined how supermarkets collect and use loyalty scheme data and found no evidence that consumer law was being breached by it. This is a recorded null result rather than an absence of scrutiny.",
                "source": "Competition and Markets Authority, loyalty pricing review, 27 November 2024."
            },
            {
                "tactic": "membership-conditional-price",
                "grade": "regulator",
                "evidence": "The only change the CMA asked for concerned access. It told retailers to consider whether schemes are open to people under 18 and to people without smartphones. Which? had raised the same point about age and address restrictions, noting that schoolchildren, carers and people in temporary accommodation can be left paying the higher of the two prices.",
                "source": "Competition and Markets Authority, loyalty pricing review, chapter 6 guidance, 27 November 2024."
            }
        ],
        "cost": {
            "headline": "Nothing, and that is the finding",
            "detail": "No penalty, no undertaking and no required change to any price. The review opened in January 2024 after Which? asked for it, gave an interim view in July that it was unlikely to find widespread misleading promotions, and closed on 27 November 2024 with guidance. Tesco's public response was to quote the result."
        },
        "reading": "Fifty five per cent of British shoppers believed the non member price had been inflated. A year of price history across fifty thousand products says it mostly had not. That gap is the most useful thing in this file, because this project is about to ask people what they noticed in a shop. If more than half the public can report a manipulation that an audit of this size cannot find, then self report is not a measurement of anything, in either direction. It is the reason the simulator asks every participant about three methods that were never on the screen and subtracts those false alarms before any visibility figure is written down. Without that subtraction the number would be flattering and wrong. The second point is about what got measured. The CMA established that the discount was real. Nobody established what the two price label does to a basket, and the difference matters: a genuine saving of 17 to 25 per cent is also a genuinely strong reason to pick this shop, this brand and this quantity, and the honest version of the practice has never been tested for effect, only for truthfulness. Third, the one thing the review did ask for was not about deception at all. The cheaper price needs an account, an application and a phone, so the people most likely to need the lower price are the ones most likely to sit outside it. That is a question about who pays what, and consumer law has no instrument for it, because consumer law is built to ask whether a statement was true."
    },
    {
        "id": "jio",
        "name": "Reliance Jio",
        "sector": "Telecommunications",
        "reach": "India's largest mobile network. Commercial launch 5 September 2016, 100 million subscribers announced within 170 days.",
        "founded": 2007,
        "why_here": "The clearest case in the catalogue of a law that is present, specific and structurally unable to apply. Predatory pricing is prohibited in all four jurisdictions. Every version of the prohibition requires dominance, and the moment the method is used is the moment before dominance exists.",
        "layers": {
            "brand": "A national project rather than a telephone company. The launch was framed as infrastructure for the country, which puts the price outside the category of an offer.",
            "language": "Free, not discounted. A discount has a unit and invites a comparison. Free has neither.",
            "pricing": "Zero, for 170 days, on a licensed national network.",
            "structure": "Prepaid recharge on a cycle the operator sets, so the relationship restarts every month and is never once cancelled.",
            "interface": "A suite of applications bundled into the tariff, which makes the tariff the thing being compared and the applications the thing being kept.",
            "story": "Data as a right rather than a purchase, arriving at the same time as a national programme that said the same thing."
        },
        "findings": [
            {
                "tactic": "free-entry-conversion",
                "grade": "regulator",
                "evidence": "Airtel complained to the Competition Commission of India in February 2017 that Jio's Welcome and Happy New Year offers were predatory. The CCI dismissed the complaint on 9 June 2017 in a 17 page order, holding that Jio was not dominant with 6.4 per cent of subscribers, and that providing free services cannot by itself raise competition concerns unless offered by a dominant enterprise. It added that a short term strategy by an entrant to penetrate the market and establish its identity cannot be considered anti competitive and cannot be a subject of investigation under the Act.",
                "source": "Competition Commission of India, order of 9 June 2017, bench chaired by D.K. Sikri."
            },
            {
                "tactic": "free-entry-conversion",
                "grade": "observed",
                "evidence": "Service was free from launch on 5 September 2016 through the Welcome Offer and then the Happy New Year Offer, which expired on 31 March 2017. Mukesh Ambani announced the first tariff on 21 February 2017. Enrolment in Jio Prime ran from 1 to 31 March at 99 rupees for the year, with a 303 rupee monthly recharge, and charging began on 1 April 2017.",
                "source": "Reliance Jio announcements, February and March 2017."
            },
            {
                "tactic": "dependence-by-design",
                "grade": "observed",
                "evidence": "By the time the first bill arrived the set of alternatives had changed. Reliance Communications closed its consumer business in December 2017, Aircel entered insolvency in February 2018, Telenor India and Tata Teleservices were absorbed by Airtel, and Vodafone and Idea merged on 31 August 2018. A market of about a dozen operators became three private networks and one state owned one.",
                "source": "Public filings and regulatory records, 2017 to 2019."
            }
        ],
        "cost": {
            "headline": "Nothing, in any forum",
            "detail": "No penalty, no undertaking and no finding. The complaint was dismissed at the prima facie stage for want of dominance, so no investigation was ever opened. The cost fell on the operators that could not match zero, and on their employees and lenders."
        },
        "reading": "The convenient version of this argument is that regulators are captured, slow or outgunned. The CCI's order is none of those things. It is seventeen pages, it is reasoned, it is almost certainly correct on the law, and it reaches nothing, because the rule it applies has a trigger condition that this method is defined by not meeting. Predatory pricing requires dominance. An entrant giving the product away does not have dominance, and that is the whole point of giving the product away. By the time the dominance test is satisfied the price is back above cost and there is nothing to prosecute. That is a sixth route to being left alone, and it is different in kind from the five already in this catalogue. The others describe tactics that slip past a rule. This one describes a rule whose trigger is absent at the only moment it would matter. The buyer's side is worth saying plainly, because nothing here was deceptive. Every price was accurate, every offer was honoured, and hundreds of millions of people got cheap data they had not had before. What changed was not any statement made to a buyer. It was the number of things a price could be compared against. No consumer protection instrument in any of the four jurisdictions regulates the existence of an alternative, which means the most consequential pricing event in recent Indian retail history sits entirely outside the subject this project is about, and has to be recorded here anyway."
    },
    {
        "id": "carrier-billing",
        "name": "Mobile carrier billing and value added services",
        "sector": "Telecommunications billing",
        "reach": "Every Indian mobile network and the four largest American carriers. Premium rate text billing began on mobile networks around 2000.",
        "founded": 2000,
        "why_here": "The only entry here that is an industry rather than a company, because the method is a billing rail rather than a product. It is here for one reason: two regulators reached the same practice in the same decade by opposite routes, and one of them produced the largest measured effect of any intervention in this catalogue.",
        "layers": {
            "brand": "No brand at all. The charge arrives under the operator's name for a service supplied by somebody the buyer has never heard of.",
            "language": "Line items that name no service. Usage charges, value added services, content pack.",
            "pricing": "Small, recurring and below the level at which a prepaid balance is reconciled. Typically 9.99 dollars a month in the United States and a few rupees a day in India.",
            "structure": "No basket, no checkout and no confirmation. The purchase has no screen, so there is nothing for the buyer to decline and nothing afterwards for anybody to produce as proof.",
            "interface": "A banner, a voice menu key or an opened link. The interface is whatever the buyer happened to touch.",
            "story": "None. This is the one layer of the six that this method does not use at all, which is a finding in itself."
        },
        "findings": [
            {
                "tactic": "silent-enrolment",
                "grade": "regulator",
                "evidence": "TRAI directed operators on 4 July 2011 to take explicit consent before activating a value added service. A common complaint number across all networks came into force on 1 February 2013, with refunds where a complaint was made within 24 hours and deactivation within four hours. On 10 July 2013 TRAI required a second confirmation taken through a dedicated consent gateway owned by a third party and not by the service provider. Complaints about wrongly activated services fell from 75,117 in July 2013 to 9,338 in August, a fall of 87.56 per cent in a single month.",
                "source": "Telecom Regulatory Authority of India directions of 4 July 2011 and 10 July 2013; TRAI figures released October 2013."
            },
            {
                "tactic": "silent-enrolment",
                "grade": "regulator",
                "evidence": "In the United States the same practice was called cramming. Charges were typically 9.99 dollars a month for horoscopes, trivia and sports scores, with carriers retaining 30 to 40 per cent of each. AT&T settled for 105 million dollars in October 2014, T-Mobile for 90 million in December 2014, and Verizon for 90 million and Sprint for 68 million on 12 May 2015, a total of 353 million dollars of which 267.5 million was returned to customers. FCC chairman Tom Wheeler estimated that 20 million consumers a year were affected.",
                "source": "Federal Communications Commission enforcement release, 12 May 2015; Federal Trade Commission and state attorneys general settlements, 2014 to 2015."
            },
            {
                "tactic": "payment-moment-removal",
                "grade": "regulator",
                "evidence": "When the FCC asked the carriers to produce proof that customers had requested the services they had been billed for, the carriers were unable to. Charges had been grouped under generic headings such as usage charges. There was no purchase screen to produce because there had never been one.",
                "source": "Federal Communications Commission enforcement release, 12 May 2015."
            },
            {
                "tactic": "subscription-trap",
                "grade": "regulator",
                "evidence": "The Indian remedy addressed exit as well as entry. A single number worked across every network, deactivation was required within four hours, and on activation the operator had to state the deactivation number, the validity and the renewal charge. Exit stopped depending on the operator's own retention flow.",
                "source": "Telecom Regulatory Authority of India, 2012 regulations and 2013 directions."
            }
        ],
        "cost": {
            "headline": "353 million dollars in America. Nothing in India",
            "detail": "The Federal Communications Commission, the Federal Trade Commission, the Consumer Financial Protection Bureau and the attorneys general of all fifty states and the District of Columbia took 353 million dollars from the four largest American carriers between October 2014 and May 2015, with 267.5 million returned to customers, and the carriers left the premium text business. India imposed no penalty on anybody and instead moved one step of the consent process outside the seller's control."
        },
        "reading": "Put the four best evidenced interventions in this catalogue side by side. A disclosure added to American credit card statements moved 0.4 percentage points of accounts and produced no detectable change in payments. Apple named the cause of a slow phone and attached a 29 dollar battery, and more than eleven million people replaced one in a year. The United Kingdom taxed sugar by the gram and more than 80 per cent of the reduction came from manufacturers changing recipes, which shoppers barely noticed. India moved a consent step onto a gateway the seller does not own, and complaints fell 87.56 per cent in one month. One of those four changed what a buyer was told. The other three changed a structure, a price or who holds a switch, and they are the three that moved. The second thing in this file is a number that should be uncomfortable for everybody working on dark patterns, including this project. In July 2013, Indian mobile users filed 75,117 complaints about unwanted charges in one month. Between December 2023 and March 2026 the National Consumer Helpline received 308 complaints about dark patterns in total, for the whole country, across 28 months. That is not evidence that design costs people less than cramming did. A single pass through the flight booking scenario built for this project costs 1,198 rupees more than the cheapest route through the same screens, and nobody who takes it files anything. The complaint count measures what people notice, not what they lose, and the gap between those two quantities is the entire reason this project needed a simulator rather than a survey."
    },
]

add(TACTICS, COMPANIES)
