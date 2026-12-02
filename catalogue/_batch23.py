#!/usr/bin/env python3
"""Companies 23 and 24: Ticketmaster and Live Nation, Starbucks."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "resale-capture",
        "name": "Resale capture",
        "layer": "structure",
        "year": 2008,
        "year_confidence": "documented",
        "mechanism": "One unit of inventory is charged for more than once by the same intermediary, at points the buyer experiences as separate markets.",
        "how": "The platform sells the ticket and takes a fee. It then hosts the market where that ticket is resold and takes a listing fee and a second buyer fee on the same seat. No individual fee is concealed. What is not visible on any screen is that all of them go to one company.",
        "ancestor": "drip-pricing",
        "ancestor_note": "Drip pricing adds charges to one transaction until the total is reached. This adds transactions, so the same seat earns a fee when it is sold, when it is listed again and when it is sold again.",
        "origin": "Ticketmaster acquired the resale site TicketsNow in January 2008, placing the primary seller and the secondary market inside one company.",
        "example_global": "The Federal Trade Commission puts resale fees collected by Ticketmaster between 2019 and 2024 at 3.7 billion dollars, against 82.6 billion dollars of total ticket spending through the platform over the same period. The complaint describes the company taking a fee on the original sale, on the resale listing and from the fan who buys the resold seat.",
        "example_india": "Organised ticket resale barely exists in India, where most event ticketing runs through a small number of platforms that charge on the primary sale only. The Consumer Protection Act 2019 says nothing about who may operate a secondary market for a ticket.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what owning both markets does to the final price. The 3.7 billion dollar figure is revenue, not an effect size.",
            "source": "FTC and seven states v Live Nation Entertainment and Ticketmaster, Central District of California, complaint filed 18 September 2025"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The second fee falls on a different person weeks later.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "restricted", "ref": "Consumer Rights Act 2015 sections 90 to 95, which require a secondary ticketing facility to disclose the seat, the face value and any restrictions on use."},
            "us": {"status": "restricted", "ref": "Better Online Ticket Sales Act 2016 and Federal Trade Commission Act section 5, applied against a platform for the first time in the complaint of 18 September 2025."}
        },
        "first_named": 2015,
        "note": "The United Kingdom requires a reseller to state the face value, which is the one number that makes a mark up legible. Neither the European Union, the United States nor India requires it, and none of the four requires a platform to disclose that it is paid at both ends of the same seat.",
        "law_family": "consumer"
    },
    {
        "id": "advertised-safeguard",
        "name": "Advertised safeguard",
        "layer": "brand",
        "year": 1999,
        "year_confidence": "approximate",
        "mechanism": "Trust is transferred to the marketplace by a rule the marketplace wrote, announces, and is the only party able to audit.",
        "how": "A protective limit is published: so many per customer, verified buyers only, so many fraudulent attempts blocked each day. The buyer treats the limit as a property of the market and stops asking whether the price is competitive. Compliance is then measured by the party whose revenue rises when the limit is broken.",
        "ancestor": "authority-borrowing",
        "ancestor_note": "Authority borrowing takes credibility from an outside body that can withdraw it. This manufactures the credibility in house: the seller writes the rule, announces it, and is also the only party who can say whether it was kept.",
        "origin": "Online marketplace protection programmes from the late 1990s, where the platform published its own rule and policed it itself.",
        "example_global": "Ticketmaster states publicly that it enforces artists' ticket limits and that it blocks 200 million automated attempts a day. The Federal Trade Commission alleges that brokers ran hundreds or thousands of accounts under false identities to exceed those limits, and the court hearing the case has quoted an internal email in which a senior executive said the company would turn a blind eye as a matter of policy. Ticketmaster denies this and says the agency has misunderstood its policies.",
        "example_india": "Indian marketplaces publish their own authenticity and verified seller programmes. Rule 5(3)(a) of the E-Commerce Rules 2020 requires a marketplace to display seller details and any aggregated rating. Nothing requires it to report whether its own published protections were actually applied.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what a seller written protection does to willingness to pay or to how long a buyer keeps comparing.",
            "source": "FTC and seven states v Live Nation Entertainment and Ticketmaster, complaint filed 18 September 2025"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by showing the same listing with and without a protection badge and recording price sensitivity and time spent comparing. Not built.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC Annex I points 1 to 4 cover codes of conduct and trust marks supplied by somebody else. A protection the seller wrote itself is reached only by the general prohibition in Article 6."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4, misleading actions."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Act section 5, in the complaint of 18 September 2025."}
        },
        "first_named": None,
        "note": "Every instrument here assumes the badge came from somewhere else. The one in this entry was written by the company whose revenue rises when it is broken, and the first regulator to test that did so in September 2025, twenty six years after the form appeared.",
        "law_family": "consumer"
    },
    {
        "id": "prepaid-float",
        "name": "Prepaid float",
        "layer": "pricing",
        "year": 2001,
        "year_confidence": "documented",
        "mechanism": "Payment and consumption are separated by weeks, so the coffee is free at the moment it is drunk. The money was spent on an earlier day, for nothing in particular.",
        "how": "Money is loaded onto a balance redeemable at one seller, in the same currency and at the same rate, so nothing about the price is disguised. What changes is the order of events. The seller holds the money in the meantime, and the share that is never spent is recognised as revenue.",
        "ancestor": "deferred-pain",
        "ancestor_note": "Deferred pain moves the payment after the purchase so the two are never felt together. This moves it before, which separates them just as effectively, and leaves the money with the seller while it waits.",
        "origin": "The Starbucks Card launched in November 2001 and was extended into the mobile application. Paper gift certificates are the older form and did not accumulate a balance that could be topped up.",
        "example_global": "Starbucks held about 1.8 billion dollars in stored value card liability at the end of its 2024 financial year and recognised 207.6 million dollars of breakage that year, 187.6 million from company operated stores and 20 million from licensed ones. Breakage is the accounting term for money paid in and never spent. Amazon reported close to 3 billion dollars of unredeemed gift card liabilities at the end of 2023.",
        "example_india": "Closed loop wallets and merchant gift cards work the same way. The Reserve Bank of India's Master Directions on Prepaid Payment Instruments set a minimum validity for instruments within their scope, and a balance usable only at the issuing merchant sits largely outside them.",
        "potency": {
            "status": "published",
            "summary": "Gourville and Soman tracked health club members and found attendance peaked in the month a payment was made and fell steadily until the next one, with the pattern repeating at each payment. Consumption followed the timing of payment rather than the amount.",
            "source": "Gourville and Soman 1998, Journal of Consumer Research 25(2), 160 to 174"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by giving one arm a preloaded balance and the other the same amount as cash, then recording what is bought. Needs real money to mean anything, so it is out of scope here.",
        "law": {
            "india": {"status": "grey", "ref": "Reserve Bank of India Master Directions on Prepaid Payment Instruments, which cover validity and redemption for instruments within their scope."},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2016/1065 determines when tax falls due on a single purpose voucher. It is a tax instrument and says nothing about the buyer."},
            "uk": {"status": "grey", "ref": "No statutory minimum validity for a gift voucher. Unfair terms are reached only through the Consumer Rights Act 2015."},
            "us": {"status": "restricted", "ref": "Credit CARD Act 2009, Title IV, which sets a five year minimum validity for store gift cards and limits inactivity fees."}
        },
        "first_named": 2009,
        "note": "The only instruments anywhere that address money paid for something not yet received are a tax directive and an expiry date. None of them asks what separating payment from consumption does to how much is consumed, which is the thing that was measured in 1998 and has not been measured since.",
        "law_family": "consumer"
    },
    {
        "id": "size-name-substitution",
        "name": "Size name substitution",
        "layer": "language",
        "year": 1990,
        "year_confidence": "approximate",
        "mechanism": "The unit is replaced by a proprietary word, so the only comparison still available is within one seller's own menu.",
        "how": "Sizes are named rather than measured. The words carry no quantity, they do not translate to any other shop, and the smallest size offered as standard is given a word that means large. A buyer who wants the cheapest drink has to learn a private vocabulary before they can find it.",
        "ancestor": "descriptor-softening",
        "ancestor_note": "Descriptor softening replaces a fact about a product with a gentler word that still makes a claim. This replaces a measurement with a word that makes no claim at all, so there is nothing to soften and nothing to check.",
        "origin": "Starbucks adopted Italian naming in the late 1980s after Howard Schultz returned from Milan. Tall became the standard smallest size on the board, and the eight ounce Short remained available without being printed on most menus.",
        "example_global": "Three words on the board, Tall, Grande and Venti, none of which is a unit of volume. Venti is the only one that encodes a number, and it encodes it in a language the buyer is not expected to read.",
        "example_india": "Tata Starbucks uses the same three words on Indian boards. The Legal Metrology (Packaged Commodities) Rules 2011 require a net quantity declaration on packaged goods and do not apply to a drink prepared on order.",
        "potency": {
            "status": "untested",
            "summary": "No published test of what removing the unit does to which size is chosen. The nearest adjacent work is on unit pricing in groceries, which measures the opposite arrangement.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same three drinks twice, once labelled in millilitres and once by name, and recording which size is chosen. One screen, and the cheapest unbuilt test in the catalogue after commitment by instalment.",
        "law": {
            "india": {"status": "legal", "ref": "Legal Metrology (Packaged Commodities) Rules 2011 apply to packaged goods and not to a drink prepared on order."},
            "eu": {"status": "legal", "ref": "Directive 98/6/EC requires a unit price for products sold by quantity and does not apply to products supplied in the course of a service."},
            "uk": {"status": "legal", "ref": "Price Marking Order 2004, which exempts food and drink sold for consumption on the premises."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "Thirty six years old, printed on the board in around forty thousand shops, named by no rule anywhere. It is the clearest case in this catalogue of something that is not hidden in the slightest. A buyer can read all three words, work out that none of them is a unit, and still be unable to compare the price of a coffee here with the price of a coffee next door, because the number that would make the comparison possible was never written down.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "ticketmaster",
        "name": "Ticketmaster and Live Nation",
        "sector": "Live events ticketing",
        "reach": "Estimated at 70 to 80 per cent of primary ticket sales in the United States. Buyers spent 82.6 billion dollars through the platform between 2019 and 2024.",
        "founded": 1976,
        "why_here": "This is the one sector where the United States finally named the tactic. The Federal Trade Commission's rule on unfair or deceptive fees took effect on 12 May 2025 and covers exactly two things, live event tickets and short term lodging. Watching what happens in the one place a rule exists is worth more than another example of a place where none does.",
        "layers": {
            "brand": "Protection as a feature. Ticket limits, verified fans and a published figure of 200 million blocked automated attempts a day, all of it addressed to somebody deciding whether the queue is fair.",
            "language": "Service fee, facility charge, order processing. Three names for money that is not optional, none of which is the word price.",
            "pricing": "A headline that is a fraction of the total. The FTC puts mandatory fees at up to 44 per cent of the ticket and at 16.4 billion dollars across six years.",
            "structure": "One company sells the seat, hosts the market where it is resold, and is paid at both ends.",
            "interface": "A queue, a countdown on a held seat, and a total that only assembles itself at the last screen.",
            "story": "The show as the thing you might miss. One date, one venue, one chance, and unlike most scarcity in this catalogue that part is literally true."
        },
        "findings": [
            {
                "tactic": "drip-pricing",
                "grade": "alleged",
                "evidence": "The FTC and seven states allege bait and switch pricing: a low price shown during search, with mandatory fees disclosed late in checkout that can reach up to 44 per cent of the ticket. The complaint puts mandatory fees at 16.4 billion dollars between 2019 and 2024, against 82.6 billion dollars of total spending through the platform. Ticketmaster denies the allegations.",
                "source": "FTC and seven states v Live Nation Entertainment and Ticketmaster, Central District of California, filed 18 September 2025."
            },
            {
                "tactic": "drip-pricing",
                "grade": "regulator",
                "evidence": "The Federal Trade Commission Rule on Unfair or Deceptive Fees, 16 CFR Part 464, took effect on 12 May 2025 and requires the total price to be displayed up front. It applies to live event tickets and short term lodging and to no other sector.",
                "source": "16 CFR Part 464, effective 12 May 2025."
            },
            {
                "tactic": "resale-capture",
                "grade": "alleged",
                "evidence": "The complaint alleges the company collects a fee on the initial sale, a fee on the resale listing and a further fee from the fan who buys the resold seat, amounting to 3.7 billion dollars in resale fees between 2019 and 2024, and that brokers reached the inventory through a company tool called TradeDesk.",
                "source": "FTC and seven states v Live Nation Entertainment and Ticketmaster, filed 18 September 2025."
            },
            {
                "tactic": "advertised-safeguard",
                "grade": "alleged",
                "evidence": "Ticketmaster states publicly that it enforces artists' ticket limits and blocks 200 million automated attempts a day. The FTC alleges brokers used hundreds or thousands of accounts, false identities and proxy addresses to exceed those limits, and that the company profited when they did. Ticketmaster says the agency has a fundamental misunderstanding of its policies.",
                "source": "FTC complaint, 18 September 2025; Ticketmaster public statement, September 2025."
            },
            {
                "tactic": "resale-capture",
                "grade": "court",
                "evidence": "On 28 September 2026 Judge Maame Ewusi-Mensah Frimpong denied the motion to dismiss, holding that the BOTS Act does not preclude platforms from facing liability and rejecting the argument that the statute reaches only brokers and resellers. The order quotes an allegation that a senior executive said the company would turn a blind eye as a matter of policy. It decides that the claims are legally sufficient and decides no question of fact.",
                "source": "Order of Judge Maame Ewusi-Mensah Frimpong, Central District of California, 28 September 2026."
            }
        ],
        "cost": {
            "headline": "Nothing yet, after twelve months",
            "detail": "Filed on 18 September 2025 by the Federal Trade Commission and the attorneys general of Virginia, Utah, Florida, Tennessee, Nebraska, Illinois and Colorado, seeking civil penalties under the BOTS Act at up to 53,000 dollars per violation, consumer redress and injunctive relief. Settlement talks failed the week before filing. The motion to dismiss was denied on 28 September 2026 and the case has only now reached discovery. A separate Department of Justice monopolisation case filed in May 2024 survived its own motion to dismiss on 21 March 2025 and is still running."
        },
        "reading": "Three dates, in order. The BOTS Act was passed in 2016 and for nine years was used against small resellers rather than against the platform they were reselling on. The fees rule took effect on 12 May 2025 and covers two industries, one of which is this one. The complaint was filed four months after that rule took effect and still had to be brought under section 5 and the BOTS Act, because the conduct it describes runs back to 2019 and a rule does not reach backwards. That is what having a rule looks like. The arithmetic is worth doing once. Mandatory fees of 16.4 billion dollars on 82.6 billion dollars of spending is close to a fifth of everything paid, before the 3.7 billion of resale fees on seats the same company had already sold once. But the genuinely new thing in this file is not the money, it is the safeguard. A ticket limit exists so that the sale is fair, it is announced so that buyers believe the sale is fair, and the allegation is that it was not enforced because enforcement cost the company money. If that is established, the limit was not a protection that failed. It was a persuasion method, and the catalogue did not have one of those before. Note the grade on these entries. Four of the five are marked alleged, because Ticketmaster denies everything and nothing has been proved. The court has decided only that the claims may be heard. That distinction is the difference between this file and a newspaper, and it is the reason the alleged grade exists."
    },
    {
        "id": "starbucks",
        "name": "Starbucks",
        "sector": "Coffee retail",
        "reach": "Around 40,000 stores worldwide, and more than 400 in India through the Tata joint venture.",
        "founded": 1971,
        "why_here": "Story and ritual is the one layer of the six that no rule in any of the four jurisdictions has ever reached. This is the company that works almost entirely inside it, and the two methods it is here for are both completely visible, both more than twenty years old, and both lawful everywhere.",
        "layers": {
            "brand": "A third place between home and work, which is a claim about the customer's life and not about coffee.",
            "language": "Tall, Grande and Venti. Proprietary words in place of a unit, so the smallest standard size is named with a word that means large and no size can be compared with any other shop.",
            "pricing": "Paid in advance, into a balance that can only be spent here. Around 1.8 billion dollars of it is sitting unspent.",
            "structure": "The order is placed under a name, made out of sequence and collected at a second counter. The payment is finished before the product exists.",
            "interface": "A rewards balance counted in stars rather than money, earned at one rate and redeemed at another, so its value is never expressed in the currency it was bought with.",
            "story": "The name on the cup, the drink that comes back every autumn, the red cups in November. An annual calendar the customer keeps and the company publishes."
        },
        "findings": [
            {
                "tactic": "prepaid-float",
                "grade": "documented",
                "evidence": "Starbucks reported about 1.8 billion dollars of stored value card liability at the end of its 2024 financial year and recognised 207.6 million dollars of breakage in that year, 187.6 million from company operated stores and 20 million from licensed stores. Breakage was 155 million dollars in 2021. The balance is an interest free loan from customers, and the part never redeemed becomes revenue.",
                "source": "Starbucks annual reporting, financial years 2021 and 2024."
            },
            {
                "tactic": "prepaid-float",
                "grade": "audit",
                "evidence": "A Bankrate survey in July 2023 found that 47 per cent of American adults held at least one unspent gift card or voucher, with an average value of 187 dollars, amounting to about 23 billion dollars across the country.",
                "source": "Bankrate consumer survey, July 2023."
            },
            {
                "tactic": "size-name-substitution",
                "grade": "observed",
                "evidence": "The menu board offers Tall, Grande and Venti. None of the three is a unit of volume and none translates to any competitor's menu. The eight ounce Short remains available and is not printed on most boards, so the smallest size a buyer can see is the one named with a word meaning tall.",
                "source": "Starbucks published menus."
            },
            {
                "tactic": "virtual-currency",
                "grade": "observed",
                "evidence": "Rewards are counted in stars, earned at one rate per unit of spending and redeemed at another set by the company. In February 2023 the number of stars required for several redemptions was raised, repricing balances that customers had already earned.",
                "source": "Starbucks Rewards programme changes, February 2023."
            },
            {
                "tactic": "manufactured-occasion",
                "grade": "observed",
                "evidence": "The Pumpkin Spice Latte was introduced in 2003 and returns on an announced date each autumn. The holiday red cups date from 1997. Neither is a product launch. Both are the same product placed on a calendar the company sets and the customer anticipates.",
                "source": "Starbucks product history, 1997 and 2003."
            }
        ],
        "cost": {
            "headline": "Nothing, anywhere, ever",
            "detail": "No regulator in any of the four jurisdictions has acted against Starbucks over size naming, stored value balances or seasonal scheduling. Unredeemed balances in the United States are governed by state unclaimed property law, which treats the money as abandoned property rather than as a consumer question, and by the five year minimum validity in the Credit CARD Act 2009. Breakage appears in the annual report because accounting standards require the disclosure, not because consumer law does."
        },
        "reading": "The size names are the sharpest single item in this catalogue, because nothing about them is concealed. Three words are printed on a board above the till, in a shop with the lights on, and any customer can see that none of them is a measurement. The effect does not depend on the customer failing to notice. It depends on there being no number to notice, which makes the price of a coffee here impossible to set against the price of a coffee next door. Thirty six years, around forty thousand shops, and not one rule in India, the European Union, the United Kingdom or the United States names it, because every unit pricing law written in those four places exempts a drink prepared to order. The stored value balance is the same argument with a figure attached. Paying in advance is not deception and the rate is one to one, but it separates the payment from the drink by about three weeks, and Gourville and Soman measured in 1998 what that separation does to consumption. Around 1.8 billion dollars sits with the company, and 207.6 million dollars of it was recognised last year as money that will never be collected by the people who paid it. The only legal instruments that touch any of this are a five year expiry rule, a set of state abandoned property statutes and, in Europe, a directive about when the tax falls due. All three are about the money. None of them is about the buyer."
    },
]

add(TACTICS, COMPANIES)
