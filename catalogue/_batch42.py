#!/usr/bin/env python3
"""Companies 42 and 43: Wonga, Hermes."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "fabricated-authority",
        "name": "Fabricated authority",
        "layer": "language",
        "year": 2008,
        "year_confidence": "documented",
        "mechanism": "The claim is not about the product. It is about who is speaking. An institution that does not exist is invoked, and the recipient complies with the institution rather than with the seller.",
        "how": "A letter arrives on the notepaper of a law firm, an agency or a recovery service. The body of the letter may be accurate about the debt. The name at the top is invented, and in some cases the cost of sending it is charged to the person who received it.",
        "ancestor": "authority-borrowing",
        "ancestor_note": "Authority borrowing puts a real doctor or a real laboratory behind a claim. This invents the body outright, which is cheaper, faster and carries no risk of the body withdrawing its support.",
        "origin": "Documented in British consumer credit. Between October 2008 and November 2010 Wonga sent customers in arrears letters purporting to come from law firms called Chainey, D'Amato and Shannon and Barker and Lowe Legal Recoveries. Neither existed.",
        "example_global": "The Financial Conduct Authority found the practice unfair and misleading and ordered compensation of 2.6 million pounds to around 45,000 customers in June 2014. In some cases charges had been added to accounts to cover the administration of the letters. The practice had been uncovered by the Office of Fair Trading in 2011.",
        "example_india": "Indian digital lending applications have been the subject of repeated Reserve Bank of India and police action over recovery messages sent in the names of bodies that do not exist, and over contact with a borrower's phone contacts. The RBI's digital lending guidelines of September 2022 require recovery agents to be identified to the borrower at the point of onboarding.",
        "potency": {
            "status": "observational",
            "summary": "Forty five thousand people received the letters and the regulator found that they had the effect of exacerbating an already difficult situation. There is no control, and there could not ethically be one.",
            "source": "Financial Conduct Authority, Wonga redress agreement, June 2014"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable. Sending somebody a letter from a law firm that does not exist is not something a study may do.",
        "law": {
            "india": {"status": "banned", "ref": "Reserve Bank of India digital lending guidelines, September 2022, and the Indian Penal Code provisions on cheating and impersonation."},
            "eu": {"status": "banned", "ref": "Directive 2005/29/EC Annex I point 2 and point 4, on displaying a trust mark or claiming an endorsement the trader does not have."},
            "uk": {"status": "banned", "ref": "Financial Conduct Authority consumer credit sourcebook CONC 7, and the banned practices carried into the Digital Markets, Competition and Consumers Act 2024."},
            "us": {"status": "banned", "ref": "Fair Debt Collection Practices Act 1977, 15 U.S.C. 1692e, which prohibits the false representation that a communication is from an attorney."}
        },
        "first_named": 1977,
        "note": "Prohibited by name in the United States since 1977 and plainly unlawful everywhere else, and it still ran in Britain for two years. The regulator that found it could not fine the company, because the conduct predated the transfer of payday lending to its supervision, and it chose compensation over a criminal referral in order to move faster. The most clearly illegal entry in the catalogue produced no penalty at all.",
        "law_family": "consumer"
    },
    {
        "id": "deliberation-compression",
        "name": "Deliberation compression",
        "layer": "structure",
        "year": 2007,
        "year_confidence": "approximate",
        "mechanism": "The transaction completes faster than the decision can be reconsidered. No deadline is imposed and none is needed, because the process finishes before second thoughts arrive.",
        "how": "Application, approval and disbursement are collapsed into minutes. There is no appointment, no counter and no interval in which anybody would naturally stop and read. Speed is advertised as the benefit, and the benefit is real. What is removed is the pause.",
        "ancestor": "payment-moment-removal",
        "ancestor_note": "Payment moment removal takes away the instant at which money is felt leaving. This takes away the interval before the commitment is made. One removes the feeling, the other removes the time in which the feeling would have arrived.",
        "origin": "Online short term lending from around 2007, where the selling point was money in a bank account within fifteen minutes of an application.",
        "example_global": "Wonga lent to about a million people a year in the United Kingdom on that basis. The Financial Conduct Authority concluded that the company had not taken adequate steps to assess whether customers could repay, and 330,000 customers in arrears of thirty days or more had their balances written off in October 2014.",
        "example_india": "India has the clearest rule of the four. The Reserve Bank's digital lending guidelines of September 2022 require a cooling off or look up period during which a borrower may exit a digital loan by repaying the principal and a proportionate cost, without penalty. That is an instrument that puts the interval back.",
        "potency": {
            "status": "untested",
            "summary": "No published experiment varying the time between application and disbursement while holding the terms constant. The regulatory response in two jurisdictions has been to reinstate an interval, without measuring what the interval does.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by inserting a short enforced pause before a confirmation in one arm and not the other, and recording completion and later regret. One screen, and directly buildable in the existing flight scenario.",
        "law": {
            "india": {"status": "restricted", "ref": "Reserve Bank of India digital lending guidelines, September 2022, requiring a cooling off period during which a borrower may exit without penalty."},
            "eu": {"status": "restricted", "ref": "Directive 2008/48/EC and the Consumer Credit Directive (EU) 2023/2225, which give a fourteen day right of withdrawal from a credit agreement."},
            "uk": {"status": "restricted", "ref": "Consumer Credit Act 1974 section 66A, fourteen day right of withdrawal, and the Financial Conduct Authority cap on high cost short term credit in force from 2 January 2015."},
            "us": {"status": "legal", "ref": "Payday lending is a matter of state law and is permitted in a minority of states, with rate limits that vary."}
        },
        "first_named": 2008,
        "note": "Three of the four jurisdictions answer this by giving back time after the event, through a right to withdraw. India is the only one whose instrument is framed around the period itself. Neither approach has been measured, and a withdrawal right that nobody exercises is a disclosure by another name.",
        "law_family": "consumer"
    },
    {
        "id": "allocation-as-status",
        "name": "Allocation as status",
        "layer": "brand",
        "year": 1984,
        "year_confidence": "approximate",
        "mechanism": "The seller refuses to sell, and the refusal is the product. Scarcity is enforced by discretion rather than by price, so the right to buy becomes the thing being competed for.",
        "how": "The item is not displayed, cannot be ordered and has no queue anybody can join. Access is decided by a salesperson on the basis of what the customer has already spent on other things. The listed price stops being the price of obtaining the object, and the difference between the two is never stated anywhere.",
        "ancestor": "supply-withholding",
        "ancestor_note": "Supply withholding restricts how much of a thing exists, which moves the market price for everybody. This allocates an existing object person by person, which moves nothing in the market and everything about who the buyer has to become.",
        "origin": "Luxury leather goods from the 1980s, where the most sought after bags were never put on a shelf and were offered rather than sold.",
        "example_global": "A proposed class action filed in the Northern District of California in March 2024 alleged that Hermes conditioned access to Birkin and Kelly bags on a sufficient purchase history of scarves, jewellery, footwear and home goods, and described the listed price as concealing a hidden lottery. Judge James Donato dismissed it with prejudice on 17 September 2025, on the third attempt, holding that the plaintiffs had not defined a plausible market or shown harm to competition. He wrote that it may be that Hermes reserves the bag for its highest paying customers, but that in itself is not an antitrust violation.",
        "example_india": "Allocation by relationship is familiar in Indian jewellery, automobiles and property, where waiting lists and preferential release to existing customers are normal. No Indian instrument addresses who a seller may choose to sell to, outside the prohibited grounds of discrimination.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what a discretionary allocation does to total spending by a customer pursuing access. The court record contains the allegation and no quantity.",
            "source": "Cavalleri v Hermes International, Northern District of California, 3:24-cv-01707"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by gating one item behind a spending threshold in one arm and selling it openly in the other, and recording total spend. One screen, and unbuilt.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": "Selective distribution is permitted under Regulation (EU) 2022/720 where criteria are objective and applied uniformly, which addresses which retailers may sell rather than which customers may buy."},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": "Dismissed with prejudice as an antitrust claim in September 2025. A court has now stated that reserving a product for the highest paying customers is not in itself a violation."}
        },
        "first_named": None,
        "note": "Most entries here are lawful because no rule has reached them. This one is lawful because a court was asked and said so. That is a stronger position than silence, and it is worth recording that the ground was not that the conduct did not happen. The judge assumed it did and held that it is not an antitrust violation, because antitrust protects competition rather than customers.",
        "law_family": "competition"
    },
]

COMPANIES = [
    {
        "id": "wonga",
        "name": "Wonga",
        "sector": "Short term consumer credit",
        "reach": "About a million customers a year in the United Kingdom at its peak, with roughly 3.8 million of 4 million loans made to British borrowers. The company entered administration in 2018.",
        "founded": 2007,
        "why_here": "Two reasons. It contains the most straightforwardly illegal conduct in the catalogue, which produced no penalty. And the rule that ended the industry it led is the cleanest price based design rule any of the four jurisdictions has written.",
        "layers": {
            "brand": "Puppets and bright colours on daytime television, for a product whose annual rate was quoted in four figures.",
            "language": "Quick cash. A phrase describing the speed of the service rather than the cost of it.",
            "pricing": "A daily rate on a small sum, which is the one presentation of interest that cannot be compared with anything else a borrower has seen.",
            "structure": "Application, approval and money in the account inside minutes, with no interval in which anybody would stop and reconsider.",
            "interface": "A slider for the amount and a slider for the days, which turns a credit decision into two gestures.",
            "story": "Normality. A small loan between paydays, presented as an ordinary feature of an ordinary month."
        },
        "findings": [
            {
                "tactic": "fabricated-authority",
                "grade": "regulator",
                "evidence": "Between October 2008 and November 2010 the company sent customers in arrears letters purporting to come from law firms named Chainey, D'Amato and Shannon and Barker and Lowe Legal Recoveries. Neither firm existed. In some cases charges were added to customer accounts to cover the administration of sending them. The Financial Conduct Authority ordered 2.6 million pounds of compensation to around 45,000 customers in June 2014. Its director of supervision said the misconduct was very serious because it exacerbated an already difficult situation for people in arrears.",
                "source": "Financial Conduct Authority redress agreement with Wonga, June 2014; practice uncovered by the Office of Fair Trading in 2011."
            },
            {
                "tactic": "fabricated-authority",
                "grade": "regulator",
                "evidence": "No penalty was imposed. The conduct predated the transfer of payday lending to the Financial Conduct Authority in April 2014, so the regulator had no power to fine. It also decided against a criminal referral at that stage, on the ground that a compensation scheme could be set up faster, and the matter was later passed to the police. A member of parliament asked publicly why the police were not already investigating.",
                "source": "Financial Conduct Authority statement, June 2014; parliamentary comment, June 2014."
            },
            {
                "tactic": "deliberation-compression",
                "grade": "regulator",
                "evidence": "The FCA asked in April 2014 for information about relending rates, where the same person borrows repeatedly, and concluded that the company had not taken adequate steps to assess whether customers could afford to repay. On 2 October 2014, under a voluntary agreement, 330,000 customers who were thirty days or more in arrears had their balances written off, a total of 220 million pounds. A further 45,000 between zero and twenty nine days in arrears had interest and charges waived and were given four months to repay. The company was required to appoint a skilled person to monitor its lending decisions.",
                "source": "Financial Conduct Authority and Wonga voluntary agreement, 2 October 2014."
            },
            {
                "tactic": "penalty-fee-architecture",
                "grade": "regulator",
                "evidence": "The FCA capped the sector rather than the company. From 2 January 2015 interest and fees may not exceed 0.8 per cent per day of the amount borrowed, default fees are capped at 15 pounds, and the total a borrower can be required to repay is capped at 100 per cent of the amount borrowed. Its chief executive called it a giant leap forward for people who struggle to repay every year.",
                "source": "Financial Conduct Authority price cap on high cost short term credit, announced July 2014, in force 2 January 2015."
            }
        ],
        "cost": {
            "headline": "2.6 million pounds of compensation, 220 million pounds of debt written off, and no fine",
            "detail": "Compensation of 2.6 million pounds to around 45,000 customers for the letters, and 220 million pounds of balances written off for 330,000 customers in arrears, at a cost to the company of about 35 million pounds. No regulatory fine was imposed for either matter. Profits for 2013 fell 53 per cent to 39.7 million pounds, with remediation costing 18.8 million. The company entered administration in 2018."
        },
        "reading": "Start with the letters, because they settle an argument that runs through this whole catalogue. Almost every entry here describes something that is lawful, or arguably lawful, or lawful because nobody wrote a rule. This one is not. Sending a debtor a letter on the notepaper of a law firm that does not exist has been prohibited by name in American federal statute since 1977 and is plainly unlawful in all four jurisdictions. It ran for two years, was uncovered by one regulator in 2011, was acted on by a different one in 2014, and produced no fine, because the conduct happened before payday lending moved into that regulator's remit and it chose a faster compensation scheme over a criminal referral. The clearest illegality in the catalogue is also one of the least punished, and the reason is jurisdictional timing rather than anything about the conduct. Then the cap, which is the other reason this file is here. From 2 January 2015 the cost of a payday loan in Britain was limited by formula: 0.8 per cent a day, 15 pounds for a default, and never more than double what was borrowed. That is not a disclosure, not a warning and not a list of banned phrasings. It is three numbers applied to an entire market, in the same family as the insurance renewal rule and the sugar levy. It is also the only rule in this catalogue that can be fully complied with by arithmetic, which means compliance can be audited without anybody reading a screen. The sector contracted sharply afterwards and this company was gone within four years. Whether borrowers were better off is a genuinely open question that the catalogue cannot answer, because nobody has published what happened to the people who stopped being able to borrow."
    },
    {
        "id": "hermes",
        "name": "Hermes",
        "sector": "Luxury goods",
        "reach": "Sales rose 9 per cent to 3.9 billion euros in the second quarter of 2025 alone. The bags at the centre of this file are not displayed in stores and cannot be bought online.",
        "founded": 1837,
        "why_here": "Every other company here is trying to sell something. This one is being sued for refusing to, and in September 2025 a federal judge held that refusing to sell a product to anyone but your highest paying customers is not unlawful. That is a court stating the method is permitted, which is rarer and stronger than an absence of rules.",
        "layers": {
            "brand": "Scarcity maintained by hand. The production constraint is real and the allocation of the constrained output is a decision.",
            "language": "Offered, not sold. The verb does the work, because an offer can be withheld and a sale cannot.",
            "pricing": "A listed price in five figures that is not the price of obtaining the object, and a difference between the two that is never written down anywhere.",
            "structure": "No shelf, no website, no queue and no published criteria. Access runs through a salesperson who knows what the customer has spent.",
            "interface": "A shop in which the thing most people came for is not visible and cannot be asked for directly without saying something about yourself.",
            "story": "Deservedness. The buyer is not purchasing an object, they are being found eligible for one."
        },
        "findings": [
            {
                "tactic": "allocation-as-status",
                "grade": "court",
                "evidence": "Three consumers filed a proposed class action in the Northern District of California in March 2024, alleging that access to Birkin and Kelly bags was conditioned on a sufficient purchase history of ancillary goods including scarves, jewellery, footwear and home products, that the bags are neither displayed in stores nor available online, and that the listed price concealed what they called a hidden lottery which inflated the real cost.",
                "source": "Cavalleri, Glinoga and Yang v Hermes International, Northern District of California, 3:24-cv-01707-JD, filed March 2024."
            },
            {
                "tactic": "allocation-as-status",
                "grade": "court",
                "evidence": "Judge James Donato dismissed the federal claims with prejudice on 17 September 2025, at the plaintiffs' third attempt. He held that they had not defined a plausible product market, having relied on dated academic articles and general luxury consumption reports to describe a market for elitist luxury handbags in the United States, and had not shown harm to competition in any tied market. He wrote that it may be, as the plaintiffs suggest, that Hermes reserves the Birkin bag for its highest paying customers, but that in itself is not an antitrust violation.",
                "source": "Order of Judge James Donato, 17 September 2025."
            },
            {
                "tactic": "allocation-as-status",
                "grade": "court",
                "evidence": "The company's position was that no mandatory purchase requirement exists, that customers without a purchase history can still buy a bag, that any such requirement would not be unlawful in any event, and that the antitrust laws do not punish companies for creating more desirable products than anyone else. It framed the practice as lawful selective selling and brand management rather than coercion. The plaintiffs appealed to the Ninth Circuit and the company filed an answering brief in 2026.",
                "source": "Hermes filings, May 2024 and 2026."
            },
            {
                "tactic": "supply-withholding",
                "grade": "observed",
                "evidence": "The constraint on output is genuine, because the bags are made by hand, which separates this from the De Beers case where supply was withheld from an abundant stock. What is discretionary is not how many exist but who is permitted to buy one.",
                "source": "Company production practice and court filings, 2024 to 2025."
            }
        ],
        "cost": {
            "headline": "Nothing, and a judgment saying so",
            "detail": "No penalty, no settlement and no undertaking. The federal claims were dismissed with prejudice, meaning they cannot be refiled, and the court declined to take the remaining state law claims. No regulator in India, the European Union, the United Kingdom or the United States has examined the practice."
        },
        "reading": "The sentence to keep is the judge's: it may be that Hermes reserves the Birkin bag for its highest paying customers, but that in itself is not an antitrust violation. Read it carefully, because it does not say the practice does not happen. It assumes it does and holds that the law being invoked is not pointed at it. Antitrust protects competition. The plaintiffs were complaining about what the arrangement did to them as buyers, and that is a consumer question brought under a competition statute, which is why it failed three times. There is a general point in that, and it is the same one the parity clause file made from the other direction. Booking.com's contract with hotels was reached easily by competition law, because it restricted what other sellers could do. This arrangement is not reached at all, because it restricts only what buyers must do. The dividing line is not harm, visibility or scale. It is whether a competitor is affected. Second, this is the only method in the catalogue that works by refusing the transaction. Everything else in these forty three files is an attempt to make a sale happen, and almost every remedy anywhere is built on the assumption that the seller wants to sell and the buyer needs protecting from the pitch. There is no pitch here. The salesperson does not persuade anybody of anything; they decline, and the customer increases their offer. No consumer protection instrument in any of the four jurisdictions has a concept for that, because every one of them starts from a commercial practice directed at a consumer, and a refusal is not a practice directed at anybody."
    },
]

add(TACTICS, COMPANIES)
