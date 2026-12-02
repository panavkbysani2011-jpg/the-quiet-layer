#!/usr/bin/env python3
"""Companies 64 to 68: Visa and Mastercard, McDonald's, BP, Johnson and Johnson, Diageo.

The first tier of the five missing mechanisms. Each one adds a method the
catalogue had no entry for: a cost hidden from the payer by a contract between
other parties, the silencing of the people who would describe a method, the
transfer of a seller's cost to the buyer's conscience, the partition of a
company so that the liable half can fail, and the advertisement of a permitted
product under the identical branding of a prohibited one.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "contract-hidden-cost",
        "name": "Contract hidden cost",
        "layer": "pricing",
        "year": 1974,
        "year_confidence": "approximate",
        "mechanism": "A charge is set by a contract between two parties, neither of which is the buyer, levied on a third, and a rule inside the same contract forbids that third party from telling the buyer it exists.",
        "how": "The fee is agreed between the network and the issuing bank. It is paid by the merchant's bank and recovered from the merchant. The merchant is then bound by the acceptance agreement not to surcharge, not to steer and in some versions not to disclose the rate. The buyer sees one price and no line item.",
        "ancestor": "opaque-bundle",
        "ancestor_note": "An opaque bundle hides components inside one price that the seller still controls and could itemise if asked. Here the seller does not set the charge, cannot refuse it and is contractually prevented from naming it, so the concealment survives even a merchant who wants to be open.",
        "origin": "The operating rules of the four party card networks in the United States in the early 1970s, written when authorisation was done by telephone and against a background of state usury ceilings that made differential pricing by payment method legally awkward.",
        "example_global": "On 27 June 2025 the Competition Appeal Tribunal in London held unanimously that the default multilateral interchange fees of Visa and Mastercard infringe Article 101(1) of the Treaty on the Functioning of the European Union. Commercial card fees were a restriction by object, consumer card fees a restriction by effect. The tribunal described the fee as a non negotiable floor under the merchant service charge.",
        "example_india": "India removed the charge by statute rather than capping it. Section 269SU of the Income-tax Act, inserted by the Finance Act 2019, read with section 10A of the Payment and Settlement Systems Act 2007, made it unlawful from 1 January 2020 to levy any charge, including the merchant discount rate, on payments made through UPI or RuPay debit. The rate before the ban was capped at around 0.30 per cent. Parliament removed that statutory lock on 10 August 2026.",
        "potency": {
            "status": "published",
            "summary": "The second trial of the same proceedings measured where the money went. The tribunal found acquirer pass on to merchants of 100 per cent on interchange plus contracts and 85 per cent on blended contracts, and merchant pass on to consumers of zero in every sector analysed except cash services at 100 per cent, insurance underwriting at 46.7 per cent and travel intermediaries at 47.5 per cent.",
            "source": "Merchant Interchange Fee Umbrella Proceedings, Judgment (Trial 2), 18 February 2026, [2026] CAT 11"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The charge is invisible by construction and the participant has no counterfactual price to compare against.",
        "law": {
            "india": {"status": "restricted", "ref": "Section 269SU of the Income-tax Act 1961 and section 10A of the Payment and Settlement Systems Act 2007, which set the merchant discount rate at zero for UPI and RuPay debit from 1 January 2020. The Taxation and Other Laws (Amendment) Act 2026, passed on 10 August 2026, replaced the statutory bar with a power to notify which modes stay protected."},
            "eu": {"status": "restricted", "ref": "Regulation (EU) 2015/751, in force 9 December 2015. Article 3 caps debit interchange at 0.2 per cent and Article 4 caps credit at 0.3 per cent. Article 10 restricts the honour all cards rule and Article 11(2) prohibits any rule preventing merchants from informing payers about interchange fees and merchant service charges."},
            "uk": {"status": "restricted", "ref": "The retained Interchange Fee Regulation, supervised by the Payment Systems Regulator, alongside the Competition Appeal Tribunal findings of 27 June 2025 and 18 February 2026."},
            "us": {"status": "restricted", "ref": "Section 1075 of the Dodd-Frank Act, the Durbin Amendment, implemented by Federal Reserve Regulation II from 1 October 2011, capping debit interchange for issuers above 10 billion dollars at 21 cents plus 0.05 per cent with a 1 cent fraud adjustment. Credit interchange is uncapped."}
        },
        "first_named": 2015,
        "note": "This is the only entry in the catalogue where a rule had to be written to abolish a contractual prohibition on telling the buyer the truth. Article 11(2) of the European regulation does not require disclosure. It forbids anyone from forbidding disclosure, which is a different and rarer kind of instrument, and it was necessary because the networks had spent four decades making non disclosure a term of trade.",
        "law_family": "competition"
    },
    {
        "id": "litigation-deterrence",
        "name": "Litigation deterrence",
        "layer": "structure",
        "year": 1984,
        "year_confidence": "uncertain",
        "mechanism": "The method is not applied to the buyer at all. It is applied to the people who would otherwise describe the method to the buyer, and it works through the cost of defending rather than through the chance of losing.",
        "how": "A claim is issued against a critic who cannot fund a defence. The merits are secondary because the process is the penalty. Where the defendant must prove the truth of each statement, the burden alone decides most cases before any judge reads them.",
        "ancestor": "correction-asymmetry",
        "ancestor_note": "Correction asymmetry lets the claim run and makes sure the retraction never reaches the people who saw it. This removes the step before: the criticism is never published, or is published once and then withdrawn, so there is nothing to correct.",
        "origin": "Identified as a pattern by Penelope Canan and George Pring at the University of Denver, who studied United States cases through the 1970s and 1980s and named it the strategic lawsuit against public participation in 1988.",
        "example_global": "McDonald's served writs on two unwaged London activists on 20 September 1990. The trial ran for 313 court days between 28 June 1994 and 13 December 1996, preceded by 28 interlocutory applications, with 40,000 pages of documents and 130 oral witnesses. It is the longest trial of any kind in English legal history. The defendants were refused legal aid and raised about 35,000 pounds; McDonald's legal costs were estimated at 10 million.",
        "example_india": "India has no anti-SLAPP statute. On 22 March 2024 the Supreme Court set aside an ex parte order requiring Bloomberg to take down an article about Zee Entertainment, held that the three fold test for an injunction cannot be recited mechanically, and used the term SLAPP in terms, warning that interim relief is the chokehold available to litigants with economic power.",
        "potency": {
            "status": "untested",
            "summary": "No controlled measure exists and by the nature of the method none can. The outcome of interest is an article that was never written, and nobody counts those. The documented effects are procedural: trial length, cost ratio and the absence of legal aid.",
            "source": "No source exists"
        },
        "visibility": False,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session and not visible to a buyer at any point. The buyer's only exposure is the absence of information they never knew was withheld.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2024/1069 of 11 April 2024, in force 6 May 2024, transposition due 7 May 2026. It covers civil claims with cross border implications only, which leaves domestic cases outside it."},
            "uk": {"status": "restricted", "ref": "Sections 194 and 195 of the Economic Crime and Corporate Transparency Act 2023, in force June 2025, which give a statutory definition and an early dismissal route but only for proceedings concerning the public interest in combating economic crime. Section 1(2) of the Defamation Act 2013 separately requires a body trading for profit to show serious financial loss."},
            "us": {"status": "restricted", "ref": "No federal statute. More than half of the states have their own anti-SLAPP laws, beginning with California Code of Civil Procedure section 425.16 in 1992."}
        },
        "first_named": 1992,
        "note": "This is the clearest case in the catalogue of being named early and reached late. A United States state put the term in a statute two years after the McDonald's writs were served. Thirty four years on there is still no federal law, no Indian law, and the two European instruments each carve out most of the cases: the European one is limited to cross border claims and the English one to economic crime.",
        "law_family": "consumer"
    },
    {
        "id": "responsibility-transfer",
        "name": "Responsibility transfer",
        "layer": "story",
        "year": 2004,
        "year_confidence": "documented",
        "mechanism": "A cost the seller creates is restated as the sum of the buyer's choices, and the buyer is given an instrument for measuring their own share of it. Measuring is experienced as acting.",
        "how": "The seller funds a vocabulary and a calculator. The arithmetic is honest at the level of the individual and says nothing about the level at which the cost is produced. A buyer who finishes the calculation has done something, and what they have done is accept the framing.",
        "ancestor": "invented-condition",
        "ancestor_note": "An invented condition names a state of the buyer as a defect and sells them the cure. This names the buyer as the cause and sells them nothing, which is why it is cheaper and why it has never been regulated. The intermediate form is the 1971 Keep America Beautiful litter campaign, funded by packaging manufacturers, which moved a disposal problem onto the person holding the wrapper.",
        "origin": "British Petroleum and the agency Ogilvy and Mather, as part of the Beyond Petroleum rebrand. The calculator went live in 2004 and the slogan attached to it was an instruction to go on a low carbon diet.",
        "example_global": "The calculator recorded about 278,000 users in 2004 and the phrase personal carbon footprint entered general use within a few years. The accurate version of the history matters: the ecological footprint was devised by William Rees and Mathis Wackernagel in the early 1990s and online carbon calculators existed before 2004, including one built for the National Energy Foundation in 1999. BP did not invent the measure. It bought the measure a vocabulary and an audience.",
        "example_india": "No Indian instrument addresses it. The Central Consumer Protection Authority issued Guidelines for the Prevention and Regulation of Greenwashing on 15 October 2024 under section 18(2)(l) of the Consumer Protection Act 2019, and the Advertising Standards Council of India issued green claims guidelines effective 15 February 2024. Both govern what a seller may claim about its own product. Neither governs what a seller may tell a buyer about the buyer.",
        "potency": {
            "status": "untested",
            "summary": "No controlled study of what completing a footprint calculation does to a person's support for sector level measures. The commonly quoted figures describe who produced the emissions, not what the campaign achieved.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session. Show one group a personal footprint calculator before a question about who should bear the cost of a change, and the other group the question alone, then compare the answers.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "Directive (EU) 2024/825 came into application on 27 September 2026 and added point 4c to the blacklist in the Unfair Commercial Practices Directive, banning any claim that a product has a neutral, reduced or positive environmental effect where the claim rests on offsetting. That is a rule about what the seller may say about the seller. Nine days after it took effect, nothing anywhere prevents the same seller from publishing a tool that measures the buyer.",
        "law_family": "consumer"
    },
    {
        "id": "liability-partition",
        "name": "Liability partition",
        "layer": "structure",
        "year": 2017,
        "year_confidence": "documented",
        "mechanism": "A company is divided so that the liabilities sit in one half and the operations in the other. The half holding the liabilities can then use a procedure meant for failing businesses, while the half holding the business continues without interruption.",
        "how": "A divisive merger under Texas law splits an entity in two and allocates assets and obligations between them. The obligations side is funded by agreement rather than by assets, so it is solvent on paper. It then files for reorganisation, which halts every claim against it at once.",
        "ancestor": "category-escape",
        "ancestor_note": "Category escape builds a product that falls outside the definition a rule uses, so the rule never applies. This builds a company that falls inside the definition a different rule uses, so a second rule applies instead. The first evades a prohibition; the second recruits a protection.",
        "origin": "The Texas divisive merger provision has been available since 1989. Its first use to separate mass tort liability was by Georgia-Pacific in 2017, which created Bestwall for asbestos claims.",
        "example_global": "In October 2021 Johnson and Johnson divided its consumer subsidiary, allocating all talc liabilities and a funding agreement to LTL Management and the operating business to a new entity. LTL filed for Chapter 11 two days later, freezing roughly 38,000 claims. On 30 January 2023 the Third Circuit dismissed the filing as not made in good faith, holding that a debtor without financial distress has no valid bankruptcy purpose. Judge Thomas Ambro described the 61.5 billion dollar funding agreement as a backstop not unlike a cash machine disguised as a contract.",
        "example_india": "No equivalent exists. Section 230 of the Companies Act 2013 permits schemes of arrangement but requires tribunal sanction and creditor approval in advance, and the Insolvency and Bankruptcy Code 2016 has no mass tort channel. The method depends on a specific American combination of state merger law and federal bankruptcy law.",
        "potency": {
            "status": "observational",
            "summary": "The measurable effect is time. Claims were stayed from October 2021 and the second filing was dismissed in July 2023, so the operating business traded through roughly twenty months of frozen litigation while keeping its credit rating. No trial outcome was changed, because no trials took place.",
            "source": "In re LTL Management LLC, 64 F.4th 84 (3d Cir. 2023), and the subsequent dismissals of July 2023 and March 2025"
        },
        "visibility": False,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session and not visible to a buyer at any point. It operates years after the purchase and is addressed to claimants rather than to customers.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "grey", "ref": "No statute names it. Three filings have been dismissed on the judge made good faith requirement: In re LTL Management LLC, 64 F.4th 84 (3d Cir. 30 January 2023); the second LTL case dismissed by Chief Judge Michael Kaplan on 28 July 2023; and Red River Talc LLC dismissed by Judge Christopher Lopez on 31 March 2025."}
        },
        "first_named": None,
        "note": "The Third Circuit dismissed the filing and in the same opinion encouraged lawyers to be inventive and managers to experiment with novel solutions. That sentence is the finding. A court closed one route and left the method lawful, which is why the company tried twice more.",
        "law_family": "consumer"
    },
    {
        "id": "surrogate-branding",
        "name": "Surrogate branding",
        "layer": "brand",
        "year": 1995,
        "year_confidence": "documented",
        "mechanism": "Advertising the product is prohibited, so a different product carrying the identical name, colours and typeface is advertised instead. The prohibition holds and the brand reaches the audience anyway.",
        "how": "A permitted item is launched under the restricted brand: soda, bottled water, music, playing cards, glassware. The advertisement describes the permitted item and shows nothing prohibited. Everything carrying the association, the name and the palette and the endorser, is present, and nothing that would breach the rule is.",
        "ancestor": "identity-transfer",
        "ancestor_note": "Identity transfer attaches a self image to a product so that buying it says something about the buyer. This detaches the brand from its product entirely and ships it on a second product that nobody is expected to buy, which is why the test of whether it is genuine turns out to be a sales figure.",
        "origin": "Indian liquor and tobacco companies, immediately after Rule 7 of the Cable Television Networks Rules 1994 and the Cable Television Networks (Regulation) Act 1995 prohibited direct and indirect promotion of alcohol and tobacco on cable services.",
        "example_global": "The method follows prohibitions rather than countries. Tobacco sponsorship of motor sport ran on the same logic for decades. In India the catalogue of vehicles is unusually plain: Bagpiper club soda and cassettes, Royal Challenge mineral water and golf accessories, Imperial Blue music CDs, Officer's Choice playing cards, Kingfisher bottled water, Smirnoff cassettes.",
        "example_india": "The Central Consumer Protection Authority defined the term in Indian law for the first time in clause 2(h) of its Guidelines of 9 June 2022 and prohibited the practice in clause 6, with penalties to 10 lakh rupees and 50 lakh for repeat contraventions, and endorsement bans of one to three years. On 7 October 2022 it issued notices to six brands. On 19 March 2024 it issued a directive requiring three years of figures on brand extension turnover and promotional spend.",
        "potency": {
            "status": "untested",
            "summary": "A figure circulates that 42 of 50 people in Indian surveys could identify the actual liquor or tobacco product behind a surrogate advertisement. The primary study could not be traced. That is worth recording precisely because recognition is the measure this whole catalogue lacks, and the one case where somebody claims to have taken it is the one case that cannot be checked.",
            "source": "No traceable source exists for the recognition figure"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session and one of the cleanest designs available. Show the advertisement without the product name and ask what is being sold.",
        "law": {
            "india": {"status": "banned", "ref": "Rule 7(2)(viii) of the Cable Television Networks Rules 1994, which prohibits advertising that promotes directly or indirectly the production, sale or consumption of alcohol or tobacco, with a proviso for genuine brand extensions added on 9 August 2006; and clauses 2(h) and 6 of the Central Consumer Protection Authority Guidelines of 9 June 2022."},
            "eu": {"status": "restricted", "ref": "Directive 2003/33/EC bans tobacco advertising and sponsorship including indirect forms. Alcohol advertising is governed by Articles 9 and 22 of the Audiovisual Media Services Directive and by national law, which varies: France's Loi Evin is the strictest."},
            "uk": {"status": "restricted", "ref": "The Tobacco Advertising and Promotion Act 2002 covers brandsharing by regulations made under section 11. Alcohol is handled by the Committee of Advertising Practice codes rather than by statute."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 1994,
        "note": "This is the eighth entry where the rule predates the practice. Rule 7 said directly or indirectly in 1994 and the method has run for over thirty years inside those four words. What finally produced movement was not a stronger prohibition but a measurement: the Advertising Standards Council of India set numeric tests for a genuine brand extension, and in March 2024 the regulator asked the companies to supply the turnover of the soda and the money spent advertising it, side by side.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "cards",
        "name": "Visa and Mastercard",
        "sector": "Payment networks",
        "reach": "Most card payments on earth. The two networks together carried over 31.4 billion transactions in the United Kingdom alone in 2024, and the American class covered more than twelve million merchants.",
        "founded": 1958,
        "why_here": "Every other file in this catalogue is about a price the buyer can see and a choice the buyer makes. This is the one where a charge is agreed between two parties the buyer has never dealt with, levied on a third, and kept off the buyer's screen by a term in a contract the buyer has never read. For forty years the merchant was contractually forbidden to mention it.",
        "layers": {
            "brand": "Two logos on the door, read by the buyer as a guarantee of acceptance and safety rather than as the mark of a pricing agreement.",
            "language": "Interchange, assessment, scheme fee, merchant service charge. Four words for money moving in one direction, none of which appears on a receipt.",
            "pricing": "A percentage of every transaction, set centrally by each network, capped at 0.2 and 0.3 per cent in Europe, uncapped on American credit cards where the average is around 2 per cent.",
            "structure": "Honour all cards, no surcharge, no steering. Three rules in the acceptance agreement, each of which removes a decision the merchant would otherwise be able to put in front of the buyer.",
            "interface": "One total at the terminal. There is no field for the fee because the merchant is not the one charging it.",
            "story": "Tap and go. The method is sold as the removal of friction, and the removal of the price signal is part of what the friction was."
        },
        "findings": [
            {
                "tactic": "contract-hidden-cost",
                "grade": "court",
                "evidence": "On 27 June 2025 the Competition Appeal Tribunal held unanimously, in proceedings brought by hundreds of merchants, that the default multilateral interchange fees of Visa and Mastercard infringe Article 101(1) of the Treaty on the Functioning of the European Union. Commercial card and inter-regional fees were a restriction by object; consumer card fees a restriction by effect. The tribunal found the default fee acts as a non negotiable floor under the merchant service charge and said there is no purpose it serves that free market interaction could not achieve. Both networks disagree and were granted permission to appeal in March 2026.",
                "source": "Merchant Interchange Fee Umbrella Proceedings, [2025] CAT 37, 27 June 2025."
            },
            {
                "tactic": "contract-hidden-cost",
                "grade": "regulator",
                "evidence": "Article 11(2) of Regulation (EU) 2015/751 prohibits any rule in a licensing agreement, in scheme rules, or in an acquirer to merchant agreement that prevents merchants from informing payers about interchange fees and merchant service charges. The European legislature did not require anybody to disclose anything. It had to legislate to stop the networks from forbidding disclosure, which establishes that the prohibition on telling the buyer was a term of trade rather than an inference.",
                "source": "Regulation (EU) 2015/751 on interchange fees for card-based payment transactions, Article 11(2), in force 9 December 2015."
            },
            {
                "tactic": "contract-hidden-cost",
                "grade": "regulator",
                "evidence": "India abolished the charge rather than capping it. Section 269SU of the Income-tax Act, inserted by the Finance Act 2019, read with section 10A of the Payment and Settlement Systems Act 2007, set the merchant discount rate at zero on UPI and RuPay debit from 1 January 2020 for businesses above 50 crore rupees of turnover. In August 2020 the Central Board of Direct Taxes ordered banks to refund charges collected since that date. On 10 August 2026 Parliament passed the Taxation and Other Laws (Amendment) Bill, removing the statutory lock and replacing it with a power to notify which modes remain protected. No rate has been set.",
                "source": "Finance Act 2019; Central Board of Direct Taxes circular, August 2020; Taxation and Other Laws (Amendment) Act 2026, passed 10 August 2026, assented thereafter."
            },
            {
                "tactic": "standard-asymmetry",
                "grade": "court",
                "evidence": "The honour all cards rule requires a merchant accepting one card of a brand to accept every card of that brand, including premium and rewards cards carrying higher fees. Article 10 of the European regulation disapplied it across categories in 2015. In the United States it survived the 2019 settlement and was one of the five grounds on which Judge Margo Brodie rejected the earlier injunctive settlement. The November 2025 proposal would split the card universe into standard consumer, premium consumer and commercial tiers. Objectors including Walmart and the National Retail Federation argue the concession is illusory because premium rewards cards account for roughly 85 per cent of cards in issue.",
                "source": "In re Payment Card Interchange Fee and Merchant Discount Antitrust Litigation, MDL No. 1720 (E.D.N.Y.); summary of the November 2025 proposed settlement, American Bar Association Antitrust Law Section."
            },
            {
                "tactic": "contract-hidden-cost",
                "grade": "court",
                "evidence": "The American damages settlement was approved on 13 December 2019 at 5.54 billion dollars, covering merchants who accepted the cards between 1 January 2004 and 25 January 2019, and was affirmed by the Second Circuit on 15 March 2023. It was the largest all cash antitrust settlement in United States history at the time. The right to surcharge took effect on 27 January 2013, the first time in almost thirty years that American merchants could pass the cost on, and ten states still prohibited it.",
                "source": "In re Payment Card Interchange Fee and Merchant Discount Antitrust Litigation, final approval 13 December 2019, affirmed 15 March 2023."
            },
            {
                "tactic": "unilateral-repricing",
                "grade": "regulator",
                "evidence": "The Payment Systems Regulator found that the two networks raised their core scheme and processing fees to acquirers by at least 25 per cent since 2017, adding at least 170 million pounds a year to the cost borne by United Kingdom businesses. Those fees sit outside the interchange caps, which is the mechanism: the regulated component was fixed and the unregulated component next to it moved.",
                "source": "Payment Systems Regulator market review of card scheme and processing fees, cited in reporting of the Competition Appeal Tribunal judgment, 2025."
            },
            {
                "tactic": "opaque-bundle",
                "grade": "regulator",
                "evidence": "Article 9 of Regulation (EU) 2015/751 requires acquirers to charge merchant service charges individually specified by card category and brand, unless the merchant asks in writing for a blended charge. The default before the regulation was the blend, which is why a merchant could not separate the part set by the network from the part set by its own bank, and therefore could not tell the buyer which was which even where it was permitted to.",
                "source": "Regulation (EU) 2015/751, Article 9."
            }
        ],
        "cost": {
            "headline": "5.54 billion dollars, and the open question of who was actually out of pocket",
            "detail": "The American cash settlement was 5.54 billion dollars, with a further injunctive settlement valued at about 38 billion through 2031 by two court appointed economists. In Europe the caps have been in force since December 2015 and the average merchant service charge on four party cards fell from about 1.4 per cent to around 0.7 per cent by 2020. The London tribunal has found liability and quantified pass on; an exemption trial and an appeal are still to come."
        },
        "reading": "The temptation with this file is to say that the buyer pays in the end. The tribunal looked at exactly that question for five months and came back with a different answer. In the Trial 2 judgment of 18 February 2026 it held that the acquiring banks passed the fee to merchants almost in full, 100 per cent on interchange plus contracts and 85 per cent on blended ones, and that the merchants did not pass it to customers. Visa and Mastercard had to prove a direct causative link between the overcharge and downstream prices, and for every sector analysed except cash transfers, insurance underwriting and travel intermediaries they could not. Pricing by reference to competitors, or against an earnings target, or through an automated revenue system, was held to break the chain. The tribunal said so while acknowledging the practical reality that over the long run merchants recover all their costs or go out of business. So the honest statement is narrower than the obvious one and more interesting. A charge of roughly 2 per cent on American credit transactions is set by two companies, levied on a party who cannot refuse it, and was for four decades covered by a contractual ban on mentioning it. Whether it reaches any particular price on any particular shelf is unprovable, and has now been found unproven in the most expensive attempt anybody has made. That is the actual shape of the quiet layer. Not a hidden surcharge the buyer is tricked into paying, but a cost whose incidence cannot be traced at all, which is why no disclosure rule could fix it and why the instruments that did anything were structural. Europe capped the number. India set it to zero by statute for two payment rails and then, on 10 August 2026, took the lock off again. The United States let merchants surcharge in 2013 and most large retailers declined to, because telling the customer costs the retailer more than the fee does. Three jurisdictions, three different answers, and only one of them, Article 11(2), addressed the thing this catalogue exists to study: the rule that stopped anybody from saying."
    },
    {
        "id": "mcdonalds",
        "name": "McDonald's",
        "sector": "Fast food",
        "reach": "More than 40,000 restaurants in over 100 countries. In India the business runs through two regional franchise partners and has operated since 1996.",
        "founded": 1955,
        "why_here": "The catalogue has 126 methods for persuading people and, until this entry, none for stopping the people who describe them. McDonald's spent nine years and an estimated 10 million pounds suing two unwaged activists over a leaflet, produced the longest trial in English legal history, lost at Strasbourg in 2005, and declined to collect the damages it won.",
        "layers": {
            "brand": "Arches visible from a road at speed, a clown, a playground and a birthday. The brand is addressed to a child and the transaction is with an adult.",
            "language": "Happy. Meal. The compound is the claim, and neither word is checkable.",
            "pricing": "A value menu that anchors the whole board low, with margin recovered on the drink, the side and the upsell question asked at every till.",
            "structure": "The toy is inside the meal, so the item being chosen and the item being wanted are different items.",
            "interface": "A drive through lane with a menu board read in seconds, and since 2015 a touchscreen kiosk that asks the upsell question without a person having to.",
            "story": "The treat. A visit framed as an occasion, which is what makes refusing it a refusal of the occasion rather than of the food."
        },
        "findings": [
            {
                "tactic": "litigation-deterrence",
                "grade": "court",
                "evidence": "Writs were served on Helen Steel and David Morris on 20 September 1990. The trial before Mr Justice Bell ran for 313 court days between 28 June 1994 and 13 December 1996, preceded by 28 interlocutory applications, with 40,000 pages of documentary evidence and 130 oral witnesses. The appeal hearing lasted a further 23 days. It remains the longest trial of any kind in English legal history. Legal aid was unavailable for defamation, so the defendants represented themselves.",
                "source": "Steel and Morris v United Kingdom, application no. 68416/01, European Court of Human Rights, 15 February 2005, summary of facts."
            },
            {
                "tactic": "litigation-deterrence",
                "grade": "court",
                "evidence": "On 15 February 2005 the European Court of Human Rights held unanimously that the United Kingdom had violated Article 6(1) and Article 10. The court found that the denial of legal aid in proceedings of this complexity deprived the defendants of the opportunity to present their case and produced an unacceptable inequality of arms, and that the proceedings and the damages award together were a disproportionate interference with freedom of expression. It awarded 57,000 pounds against the government, more than the 40,000 pounds McDonald's had been awarded against the pair.",
                "source": "Steel and Morris v United Kingdom, ECtHR, 15 February 2005."
            },
            {
                "tactic": "litigation-deterrence",
                "grade": "documented",
                "evidence": "The asymmetry is the mechanism and it is on the record. McDonald's legal spend was estimated at 10 million pounds. The defendants raised about 35,000 pounds through a support campaign. The company won on the libel points the defendants could not prove and announced that it did not plan to collect the 40,000 pounds, which means the money was never the object. The leaflet was reproduced worldwide during the trial.",
                "source": "Contemporary reporting of the McLibel trial and the ECtHR summary of facts, 2005."
            },
            {
                "tactic": "proxy-purchase",
                "grade": "court",
                "evidence": "In his judgment of 19 June 1997 Mr Justice Bell found against McDonald's on several of its own contentions, holding that the company exploited children through its advertising strategy, that its marketing pretended to a positive nutritional benefit which the food did not match, that it was culpably responsible for cruelty to animals in its supply chain, and that it paid low wages which helped depress wages in the catering trade. These are findings of an English court against the claimant, reached in a case the claimant brought and won.",
                "source": "McDonald's Corporation v Steel and Morris, High Court, judgment of 19 June 1997."
            },
            {
                "tactic": "occasion-capture",
                "grade": "observed",
                "evidence": "The Happy Meal, introduced in 1979, places a collectable toy inside a food purchase. The item driving the request and the item being sold are different, and the toy rotates on a schedule tied to film releases, so the occasion renews itself without the food changing. The same structure appears in the birthday party offer and in the playground attached to the building.",
                "source": "Company product history, observed on the live Indian menu in 2026."
            },
            {
                "tactic": "identity-transfer",
                "grade": "regulator",
                "evidence": "The United Kingdom restrictions on advertising less healthy food took effect voluntarily on 1 October 2025 and in law on 5 January 2026: no such advertising on television between 5.30am and 9pm, and no paid online advertising at any hour, for businesses with 250 or more employees across thirteen named product categories. In September 2025 the government made the Advertising (Less Healthy Food and Drink) (Brand Advertising Exemption) Regulations 2025. An advertisement is in scope only if an in scope product is identifiable in it. Brand only advertising is exempt.",
                "source": "Health and Care Act 2022 advertising provisions, in force 5 January 2026, and the Brand Advertising Exemption Regulations 2025."
            }
        ],
        "cost": {
            "headline": "Won the case, lost the argument, paid for both",
            "detail": "McDonald's won 60,000 pounds at first instance, reduced to 40,000 on appeal on 31 March 1999, and did not collect it. Its own costs were estimated at 10 million pounds. The United Kingdom government paid 57,000 pounds to the defendants in 2005. The Defamation Act 2013 followed, requiring a body trading for profit to show serious financial loss before it can sue."
        },
        "reading": "Read this file next to the Delta file and the Disney file, because the three of them are the catalogue's only record of what happens when a company is pushed back on in public. Delta reversed a loyalty change in five weeks after hundreds of emails and the direction of travel did not change. Disney withdrew an arbitration argument in days and the clause stayed in the contract. McDonald's is the third and the hardest, because here the company won. It obtained a judgment, and the judgment is the problem. In the course of winning, an English judge found on the evidence that the company exploited children in its advertising, that its marketing claimed a nutritional benefit the food did not have, and that it was culpably responsible for animal cruelty. Those sentences exist because two people with no lawyers forced a trial that no regulator would ever have run. No consumer authority in any of the four jurisdictions has ever compelled a fast food company to defend its nutritional advertising for 313 days under cross examination. It took a libel claim the company brought itself. The mechanism added here is the one the rest of the catalogue takes for granted. Everything else in these files assumes somebody is free to describe the method. Litigation deterrence is the method for removing that person, and it is the only entry where the target is not the buyer. It is also the one with the strangest legal history. California named it in statute in 1992, two years after the writs in this case were served, which makes it one of the fastest namings in the collection. Thirty four years later there is still no United States federal law, no Indian law at all, and the two European instruments each exclude most of the cases they appear to cover: the 2024 directive reaches only cross border civil claims, and sections 194 and 195 of the English Act of 2023 reach only proceedings about economic crime. A method can be named early, named often, and still be unreachable, and this is the cleanest example of it. The last finding is the one to keep. The United Kingdom banned advertising the burger to children and exempted advertising the brand. For a business whose proposition to a child is a clown, a playground, a toy and an arch, the rule reaches the part that was never doing the work."
    },
    {
        "id": "bp",
        "name": "BP",
        "sector": "Oil and gas",
        "reach": "One of the largest non state oil companies, with retail fuel sites in dozens of countries. In India it operates fuel retail through a joint venture with Reliance.",
        "founded": 1909,
        "why_here": "In 2004 an oil company published a tool that invited every individual to calculate their personal responsibility for climate change. Twenty two years later the phrase it popularised is in ordinary use, no rule in any of the four jurisdictions addresses it, and the catalogue had no entry for the mechanism at all.",
        "layers": {
            "brand": "A green and yellow sunburst replacing a shield, adopted in 2000, and a name shortened to two letters so that the word petroleum stops being said.",
            "language": "Beyond. The whole claim is carried by a preposition, which asserts a direction without asserting an arrival.",
            "pricing": "Unchanged. Nothing in the campaign touched the price of a litre, which is the point: the cost being discussed is not on the forecourt.",
            "structure": "The calculator sits on the seller's own website, so the measurement of the buyer's responsibility is produced, hosted and bounded by the party being measured.",
            "interface": "A questionnaire about commuting, diet and travel, returning a single number attached to the person who answered it.",
            "story": "A low carbon diet. The metaphor converts a question about industrial production into a question about personal discipline, and discipline is something the buyer can be good or bad at."
        },
        "findings": [
            {
                "tactic": "responsibility-transfer",
                "grade": "documented",
                "evidence": "BP launched an online carbon footprint calculator in 2004 as part of the Beyond Petroleum repositioning run with Ogilvy and Mather, a campaign reported at around 200 million dollars. The calculator asked individuals to work out how commuting, food shopping and travel contributed to global heating, and the accompanying slogan told them it was time to go on a low carbon diet. It recorded roughly 278,000 users in its first year. The company relaunched the calculator in 2019.",
                "source": "Contemporary campaign material and the Ogilvy case study for the Beyond Petroleum repositioning."
            },
            {
                "tactic": "responsibility-transfer",
                "grade": "documented",
                "evidence": "The claim that BP invented the carbon footprint is not accurate and the inaccurate version is the one usually repeated. The ecological footprint was devised by William Rees and Mathis Wackernagel in the early 1990s, and online carbon calculators predate 2004, including one written for the National Energy Foundation in the United Kingdom in 1999. What BP supplied was distribution. Academic work on the campaign describes advertisements that explain the concept while assigning responsibility for climate impact to the individual, with the company presented as already acting.",
                "source": "Julie Doyle's analysis of the BP advertising campaign; Brigitte Nerlich on the term's first usages; Wackernagel and Rees on the ecological footprint."
            },
            {
                "tactic": "quantified-validation",
                "grade": "observed",
                "evidence": "The output is a single number about the person who answered. Every other instance of a seller supplied self measurement in this catalogue returns something the buyer wants to see go up: steps, streaks, a score. This one returns a number the buyer wants to see go down, and the shape is identical. The seller defines the metric, the seller hosts the measurement, the buyer does the work and the buyer owns the result.",
                "source": "Observed on the live calculator, 2026."
            },
            {
                "tactic": "unverifiable-virtue",
                "grade": "documented",
                "evidence": "Beyond Petroleum is a claim with no test attached. It does not say what proportion of capital expenditure is outside oil and gas, by when, or measured how. The company retained the initials and dropped the words they stood for, so the brand asserts a direction of travel while the registered name asserts nothing at all.",
                "source": "Company rebrand of 2000 and contemporary analysis of the campaign."
            },
            {
                "tactic": "harm-offsetting",
                "grade": "regulator",
                "evidence": "Offsetting was the commercial continuation of the same idea: the buyer measures their footprint, then buys credits against it. Directive (EU) 2024/825 came into application on 27 September 2026 and added a new point 4c to Annex I of the Unfair Commercial Practices Directive, prohibiting outright any claim that a product has a neutral, reduced or positive effect on the environment where that claim is based on offsetting, regardless of the quality or certification of the credits. India issued greenwashing guidelines on 15 October 2024 requiring carbon neutral claims to be backed by credible certification or independent third party verification.",
                "source": "Directive (EU) 2024/825, Annex I point 4c, applicable 27 September 2026; Central Consumer Protection Authority Guidelines for the Prevention and Regulation of Greenwashing, 15 October 2024."
            }
        ],
        "cost": {
            "headline": "Nothing, anywhere, for twenty two years",
            "detail": "No regulator in India, the European Union, the United Kingdom or the United States has taken any action over the carbon footprint calculator or the vocabulary it popularised. Enforcement in this area has been directed entirely at claims a seller makes about its own products. BP has faced substantial penalties over other matters, most of all the 2010 Deepwater Horizon settlements, and none of them touches this."
        },
        "reading": "The useful thing about this file is the correction inside it. The widely repeated claim is that BP invented the carbon footprint to shift blame. It did not invent it. Rees and Wackernagel built the ecological footprint in the early 1990s, carbon calculators existed by 1999, and BP arrived in 2004 with a budget. Getting that right matters here more than it would elsewhere, because the exaggerated version makes the mechanism sound like a conspiracy and the accurate version makes it sound like what it is, which is ordinary marketing applied to an idea that was already public and already true at the individual level. Nothing in the calculator is false. Your commute does have emissions. The arithmetic is honest. That is precisely why no rule touches it. Compare the dates. On 27 September 2026, nine days before this entry was written, the European Union began enforcing an outright ban on telling a buyer that a product is carbon neutral because credits were purchased. That is a rule about a sentence the seller says about the seller's own goods, and it is a strong rule: no substantiation defence, no exception for high quality credits. It reaches a claim. It does not reach a calculator, because a calculator makes no claim. It asks a question and returns the buyer's own answer. India's greenwashing guidelines of October 2024 do the same thing from the other side, demanding certification behind words like carbon neutral and clean, and they too govern what is said about the product. This is the disclosure versus measurement distinction running in reverse, and it is the sharpest version of it in the catalogue. Everywhere else, a measurement based rule reaches further than a disclosure based one because it obliges somebody to look. Here the seller got there first. The seller built the measurement, chose the unit, set the boundary at the individual, and handed the instrument to the buyer. A person who has completed the calculation has looked, has a number, and has been given a frame in which the number is theirs. There is no rule anywhere against that, and it is not obvious what one would say."
    },
    {
        "id": "jnj",
        "name": "Johnson and Johnson",
        "sector": "Healthcare and consumer health",
        "reach": "One of the largest healthcare companies in the world. Johnson's Baby Powder was sold for over a century and withdrawn from North America in 2020 and globally in 2023.",
        "founded": 1886,
        "why_here": "Four entries in this catalogue describe a seller arranging to be outside a rule's reach. This is the first that describes a seller arranging to be outside its own claimants' reach by splitting itself in half. The liabilities went into a new company with a funding agreement instead of assets, that company filed for bankruptcy, and roughly 38,000 claims stopped moving.",
        "layers": {
            "brand": "A baby. The most protected customer imaginable, used as the mark of the product's safety for a hundred years.",
            "language": "Divisive merger. The statutory term for the step, which describes a corporate reorganisation and does not describe what is being divided.",
            "pricing": "Not where the method operates. The powder was cheap and the method addresses what happens long after it is bought.",
            "structure": "A Texas divisive merger allocating talc liabilities and a funding agreement to one entity and the operating business to another, followed two days later by a Chapter 11 petition.",
            "interface": "A bankruptcy docket. The claimant's case does not get dismissed, it gets stayed, and the stay is produced by a filing rather than by a ruling.",
            "story": "An equitable and efficient resolution for all claimants, which is how the step is described, and which is also a fair description of what a trust can do if a court lets it."
        },
        "findings": [
            {
                "tactic": "liability-partition",
                "grade": "documented",
                "evidence": "In October 2021, with more than 38,000 talc suits pending, Johnson and Johnson divided its consumer subsidiary under Texas law. LTL Management received the talc liabilities, about 6 million dollars in cash, and a funding agreement entitling it to call on the parent and the new operating company up to the value of that company, measured at 61.5 billion dollars. The operating business received essentially everything else. Two days later LTL filed for Chapter 11 in the Western District of North Carolina; the case was transferred to New Jersey over its objection.",
                "source": "In re LTL Management LLC, 64 F.4th 84 (3d Cir. 2023), statement of facts."
            },
            {
                "tactic": "liability-partition",
                "grade": "court",
                "evidence": "On 30 January 2023 the Third Circuit reversed the bankruptcy court and directed dismissal, holding that a debtor not suffering financial distress cannot show that its petition serves a valid bankruptcy purpose. Judge Thomas Ambro wrote that LTL had a funding backstop not unlike a cash machine disguised as a contract. The court noted that the five years of talc litigation before the filing had cost about 4.5 billion dollars, under 7.5 per cent of LTL's assets on the petition date, and that the company's own October 2021 accounting figure for the liability was 2.4 billion over the following two years.",
                "source": "In re LTL Management LLC, 64 F.4th 84 (3d Cir. 30 January 2023)."
            },
            {
                "tactic": "liability-partition",
                "grade": "court",
                "evidence": "The method was attempted three times. LTL filed again roughly two hours after the dismissal order, with a revised funding agreement and an 8.9 billion dollar trust proposal; Chief Judge Michael Kaplan dismissed that on 28 July 2023. A third entity, Red River Talc LLC, filed in the Southern District of Texas on 20 September 2024 with a plan of over 8 billion dollars across 25 years and a claimant vote recorded at 83 per cent against a 75 per cent threshold. Judge Christopher Lopez rejected it on 31 March 2025. The company said it would not appeal and would return to the tort system.",
                "source": "Bankruptcy court dockets, D.N.J. and S.D. Tex., 2023 to 2025."
            },
            {
                "tactic": "manufactured-inconvenience",
                "grade": "court",
                "evidence": "What the method produced was time, not a verdict. The automatic stay froze the pending claims from October 2021, and the extension of the injunction to non debtor third parties reached the parent and the operating company as well. Roughly 38,000 cases did not move for about twenty months across the first two filings. During that period the parent traded normally and kept its credit rating. No claim was adjudicated and no finding on the merits was made either way.",
                "source": "Third Circuit opinion of 30 January 2023 and the multidistrict litigation docket in N.D. Cal."
            },
            {
                "tactic": "idealised-imagery",
                "grade": "observed",
                "evidence": "The product carrying the liability was marketed for over a century on a single image of a newborn. There is no claim to disprove in a photograph of a baby, which is why the brand layer survived the litigation almost untouched while the product was withdrawn from North America in 2020 and worldwide in 2023.",
                "source": "Product archives and the 2020 and 2023 withdrawal announcements."
            }
        ],
        "cost": {
            "headline": "Three dismissals, no penalty, and no finding either way",
            "detail": "Every one of the three filings was dismissed. No fine was imposed for making them and no court held that the divisive merger itself was unlawful. The Third Circuit expressly declined to decide whether a divisive merger to excise the liability of a product gone bad contradicts the purposes of the Bankruptcy Code, calling that a question for another day and another case."
        },
        "reading": "The sentence worth lifting out of the Third Circuit opinion is not the one about the cash machine. It is the one near the end, where the court, having just dismissed the filing, encourages lawyers to be inventive and managers to experiment with novel solutions. A court closed one route and declined to say the method was wrong, which is exactly why the company tried twice more and why the question it raises is still open everywhere else. The good faith requirement the Third Circuit applied is judge made. It is not in the Bankruptcy Code. Two of the three dismissals turned on the same point, and the point is close to absurd on its face: the filing failed because the funding agreement was too generous. Had the new entity been given less money it would have been in genuine distress and eligible, and had it been given much less the transfer could have been unwound as a fraudulent conveyance. The lawful window is narrow and it exists. Set this beside three neighbours in the catalogue. Jurisdiction absence answers the question every rule begins with, where is the trader, by having no answer. Terms reach extension stretches a clause written for one relationship across a different one. Category escape builds a product that falls outside a definition. Liability partition is the fourth member and the most complete, because it does not evade a rule at all. It recruits one. The company qualifies for a protection written for businesses that are failing by manufacturing a business that is failing, and the operating half never pauses. Note what the catalogue cannot say here. There is no Indian, European or British equivalent, and that is not restraint on the part of those jurisdictions. The method depends on a particular joint between Texas merger law and American federal bankruptcy law, and no comparable joint exists elsewhere. The honest version of this entry is therefore not that three jurisdictions prohibit it. It is that three jurisdictions have no occasion to, and the one that does has nothing on its books that names it."
    },
    {
        "id": "diageo",
        "name": "Diageo and Indian surrogate advertising",
        "sector": "Alcoholic drinks",
        "reach": "Diageo is the largest spirits company in the world. In India it operates through United Spirits, whose brands include McDowell's No. 1, Royal Challenge, Signature and Antiquity. Direct advertising of alcohol has been prohibited on Indian television since the mid 1990s.",
        "founded": 1997,
        "why_here": "The seventh entry here that is a practice as much as a company. A total advertising ban has been in force for thirty years and the brands have been on television the whole time, attached to soda, bottled water, music and playing cards. What finally moved the regulator was not a stricter prohibition but a request for two numbers.",
        "layers": {
            "brand": "The entire method. Name, colour, typeface and endorser are carried across to a permitted product, and nothing else needs to travel.",
            "language": "Brand extension, the permitted term, against surrogate advertisement, the prohibited one. The same advertisement is one or the other depending on a turnover figure.",
            "pricing": "The soda is priced to sell at all, not to make money. A product that nobody is meant to buy cannot be priced as though somebody will.",
            "structure": "A separate registered product with its own tax registration, trademark and distribution, built so that the advertisement has something lawful to be about.",
            "interface": "A thirty second film in which the glass is never filled, and a sponsorship board at a music festival or a cricket ground.",
            "story": "Men will be men. Entire campaign worlds built around a mood, where the product does not appear because the product cannot appear."
        },
        "findings": [
            {
                "tactic": "surrogate-branding",
                "grade": "regulator",
                "evidence": "Rule 7(2)(viii) of the Cable Television Networks Rules 1994 prohibits advertising that promotes directly or indirectly the production, sale or consumption of cigarettes, tobacco, wine, alcohol, liquor or other intoxicants. A proviso inserted on 9 August 2006 permits advertisements using a brand name or logo shared with a prohibited product, subject to conditions including that the storyboard depict only the product being advertised. The Central Consumer Protection Authority defined surrogate advertisement in Indian law for the first time in clause 2(h) of its Guidelines of 9 June 2022 and prohibited it in clause 6, across every medium rather than cable alone.",
                "source": "Cable Television Networks Rules 1994, Rule 7; Central Consumer Protection Authority Guidelines for Prevention of Misleading Advertisements, 9 June 2022."
            },
            {
                "tactic": "surrogate-branding",
                "grade": "regulator",
                "evidence": "On 19 March 2024 the Central Consumer Protection Authority issued a two page directive to liquor brands requiring, for the previous three years, a list of products marketed under the same brand as an alcoholic beverage, the revenue and turnover of both the alcohol and the extension, and the money spent promoting the extension, including event sponsorship, award ceremonies, music festivals and payments to celebrities and influencers. The stated purpose was to establish the correlation between actual sales of the extension and the money spent promoting it. The accompanying principle was that turnover and distribution should be in proportion to advertising spend.",
                "source": "Central Consumer Protection Authority directive of 19 March 2024, reported at the time and summarised in legal commentary of May 2024."
            },
            {
                "tactic": "surrogate-branding",
                "grade": "audit",
                "evidence": "The Advertising Standards Council of India sets the numeric tests. For a product on the market more than two years, turnover must exceed 5 crore rupees a year nationally or 1 crore a year in each state where distribution is established, and availability must reach at least 10 per cent of the leading brand's market share in the metropolitan areas where the advertisement runs. Advertising spend is capped against sales on a taper: up to 200 per cent of turnover in years one and two, 100 per cent in year three, 50 per cent in year four and 30 per cent thereafter. Its complaints council has upheld complaints against United Spirits advertisements for McDowell's No. 1 drinking water and for the Johnnie Walker sponsorship on the ground that the figures demonstrating a genuine extension were not supplied.",
                "source": "ASCI Guidelines for Qualification of Brand Extension Product or Service and consumer complaints council decisions."
            },
            {
                "tactic": "paid-testimony",
                "grade": "regulator",
                "evidence": "Draft rules reported in August 2024 and guidance issued in October 2024 extend liability to the endorser. The consumer affairs secretary stated that where an advertisement is found to be surrogate and misleading, those endorsing it will be held responsible. Penalties reach 50 lakh rupees, with endorsement bans of one to three years. Notices went to six brands on 7 October 2022 and to a further group including Bacardi, Pernod Ricard, United Breweries, Radico Khaitan and William Grant and Sons in October 2024.",
                "source": "Reuters, 4 August 2024, interview with consumer affairs secretary Nidhi Khare; Mint reporting of 2 and 30 October 2024."
            },
            {
                "tactic": "sensory-signature",
                "grade": "observed",
                "evidence": "Colour does the work the words cannot. Reuters described surrogate advertising as showing less desirable items garbed in logos and hues linked to the key product. The regulator's own instruction to the industry asks that advertisements contain no cues of the restricted category, naming tag lines and layouts, and that they not unduly suppress the name of the extension actually being advertised. Both halves of that sentence describe a palette rather than a claim.",
                "source": "Reuters, 4 August 2024; Central Consumer Protection Authority directive of 19 March 2024."
            }
        ],
        "cost": {
            "headline": "Thirty years of prohibition, notices to eleven brands, no adjudicated penalty",
            "detail": "The prohibition has been in force since 1994. Notices were issued in October 2022 and October 2024, information was demanded in March 2024, and draft rules extending liability to endorsers were circulated in August 2024. No liquor company in India has been fined under the surrogate advertising provisions. The Advertising Standards Council of India can only ask for an advertisement to be withdrawn, and companies comply."
        },
        "reading": "Start with the four words that have been on the statute book since 1994: directly or indirectly. The rule anticipated the method before the method existed, which makes this the eighth entry in the catalogue where the instrument predates the practice, and much the longest running. Thirty years of a total prohibition, and a whisky brand's name has been on Indian television continuously throughout. That is the strongest available answer to the idea that prohibitions fail because they are too narrow. This one was drafted as broadly as English permits and it did not matter, because the question it poses, is this advertisement promoting alcohol, is a question about intention, and intention is the one thing an advertisement never contains. Now look at what the regulator actually did in March 2024, because it is the most interesting document in this file. It did not tighten the prohibition. It asked each company for two numbers over three years: the turnover of the soda, and the money spent advertising the soda. The test that follows is arithmetic. If a company spends more promoting a mineral water than the mineral water earns, the water is not the product. The Advertising Standards Council had already put the tapers in writing, 200 per cent of turnover in the first two years falling to 30 per cent after the fourth, along with a 5 crore rupee floor and a 10 per cent availability test. Nobody has to read the advertisement's mind. This belongs with the four instruments in the Lloyds file that reach a design decision rather than a form of words, and it is the first one in that family outside the United Kingdom and the European Union. Like them it obliges somebody to look rather than to say. Unlike them it asks for a ratio, which makes it the closest thing in the catalogue to a scorecard question. And it is the fifth Indian instrument to regulate a number rather than a sentence, alongside the telecom consent gateway, the stent ceiling price, the coaching denominator requirement and the insurance surrender value formula. One caution belongs here. The information was demanded in March 2024, the draft rules were reported in August 2024 and no outcome has been published. The method is still running. A measurement rule with no published measurement is, so far, the same thing as a disclosure."
    },
]

add(TACTICS, COMPANIES)
