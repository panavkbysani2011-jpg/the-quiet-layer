#!/usr/bin/env python3
"""Companies 36 to 38: IKEA, Red Bull, Mondelez."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "assembly-investment",
        "name": "Assembly investment",
        "layer": "story",
        "year": 1956,
        "year_confidence": "documented",
        "mechanism": "Effort put into an object raises its value to the person who put it there. The labour is unpaid, the value accrues to the buyer, and the buyer pays for the opportunity.",
        "how": "The product arrives incomplete. The buyer supplies an afternoon, a tool and some irritation, and at the end owns something partly of their own making. Nothing is claimed about the object and nothing about it changes. What changes is who made it.",
        "ancestor": "manufactured-ritual",
        "ancestor_note": "A manufactured ritual sets an occasion for buying. This makes the buyer a participant in production, so the finished object carries their own labour and stops being comparable on price with a finished one.",
        "origin": "IKEA began shipping furniture flat from 1956, after an employee took the legs off a table to fit it into a car. The reason was the cost of transport. The effect on how buyers valued the result was identified much later.",
        "example_global": "Norton, Mochon and Ariely found that people who assembled a plain storage box were willing to pay substantially more for it than people offered the same box already built, and valued their own output as highly as an expert's. The authors named the effect after the company.",
        "example_india": "Self assembly furniture and build your own formats are now standard in Indian retail and online. No Indian instrument addresses a product sold incomplete, because there is no claim inside it that could be false.",
        "potency": {
            "status": "published",
            "summary": "Builders valued a box they had assembled far above the identical box already made, and rated their own work as highly as an expert's, across several controlled experiments.",
            "source": "Norton, Mochon and Ariely 2012, Journal of Consumer Psychology 22(3), 453 to 460"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session, but it needs a physical object and a table rather than a browser, so it sits outside what this build can run.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "Peer reviewed since 2012, named after the company that uses it, and untouched by any rule in any of the four jurisdictions. There is nothing for a rule to grip: no claim, no fee, no default and no omission. The buyer does the work and the work is the persuasion, which makes this the limit case for the whole catalogue.",
        "law_family": "consumer"
    },
    {
        "id": "puffery-shelter",
        "name": "Puffery shelter",
        "layer": "language",
        "year": 1893,
        "year_confidence": "documented",
        "mechanism": "The claim is pitched above the level at which it could be false. A statement no reasonable person would take literally sits outside advertising law, and does its work regardless.",
        "how": "The headline asserts something untestable: it gives you wings, it is the best, nothing else comes close. Nothing underneath it can be disproved because nothing underneath it is a measurement. The checkable claims are moved into smaller type where they are modest and supported, and the persuasion happens at the top of the page.",
        "ancestor": None,
        "ancestor_note": None,
        "origin": "English courts separated a serious promise from a trader's boast during the nineteenth century, and Carlill v Carbolic Smoke Ball Company in 1893 is the case usually cited for where the line falls. Advertising organised itself around that line afterwards.",
        "example_global": "The 2013 class action over Red Bull's advertising did not turn on whether the drink gives anybody wings. That was accepted as puffery and therefore not actionable. What survived was the comparative claim that the product improved concentration, performance and reaction speed beyond an ordinary dose of caffeine, which is a statement with a truth value. The company settled for 13 million dollars in October 2014, denied wrongdoing, and undertook that future claims about functional benefits would be medically or scientifically supported. The slogan was never touched and is still in use.",
        "example_india": "Indian law follows the same line. The Consumer Protection Act 2019 defines a misleading advertisement by reference to false description, false guarantee and deliberate concealment, and obvious exaggeration that no reasonable consumer would read literally falls outside it.",
        "potency": {
            "status": "untested",
            "summary": "No published comparison between an untestable slogan and a modest supported claim for the same product. The doctrine protecting it is over a century old and has never been tested empirically.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by running the same product with an untestable slogan in one arm and a modest supported claim in the other, and recording the purchase. One screen.",
        "law": {
            "india": {"status": "legal", "ref": "Consumer Protection Act 2019 section 2(28). Exaggeration no reasonable consumer would take literally is outside the definition of a misleading advertisement."},
            "eu": {"status": "legal", "ref": "Directive 2005/29/EC Article 5(3) and recital 18 apply the average consumer standard, which excludes claims nobody would take at face value."},
            "uk": {"status": "legal", "ref": "The average consumer test carried into the Digital Markets, Competition and Consumers Act 2024."},
            "us": {"status": "legal", "ref": "Puffery is a recognised defence to a Lanham Act and Federal Trade Commission Act claim, on the ground that no reasonable buyer would rely on it."}
        },
        "first_named": 1893,
        "note": "The only entry in which the law names the method in order to permit it. Every other exemption in this catalogue is an accident of drafting, a threshold not met or a word not used. This one is deliberate, more than a century old, and shared by all four jurisdictions. Route two of the five routes this project documents, that a tactic survives when it makes no falsifiable claim, is not a gap in the law. It is a doctrine, with a date.",
        "law_family": "consumer"
    },
    {
        "id": "category-creation",
        "name": "Category creation",
        "layer": "brand",
        "year": 1987,
        "year_confidence": "approximate",
        "mechanism": "A new category removes the comparison. There is no established price for a kind of thing that did not exist, and no competitor's version to set it against.",
        "how": "The product launches as a kind rather than as a brand. Container, serving size, shelf position and vocabulary are all new, so the nearest existing product is never presented as the alternative and the price is not read as a premium over anything.",
        "ancestor": "invented-condition",
        "ancestor_note": "An invented condition manufactures a problem and sells the cure. This manufactures the category and lets the buyer supply the problem themselves, which is cheaper and much harder to disprove.",
        "origin": "Red Bull launched in Austria in 1987 and in the United States in 1997, in a 250 millilitre can rather than a soft drink bottle, chilled, sold singly, at a price with no reference point in that aisle.",
        "example_global": "A 250 millilitre can carries 80 milligrams of caffeine. A standard twelve ounce cup of coffee carries around 150. The can is priced well above the coffee. The comparison that would make that visible requires treating coffee as the alternative, which is exactly what the category name denies.",
        "example_india": "Energy drinks are regulated here as caffeinated beverages under FSSAI standards, which cap the caffeine content. That is a composition rule. No instrument in any of the four jurisdictions addresses the creation of a category as a pricing method.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what presenting a product as a new kind rather than as a variant does to the price a buyer will accept.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same item once as a new category and once as a variant of a familiar one, holding the price constant, and recording acceptance. One screen.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "There is no rule anywhere against inventing a category and it is hard to imagine a workable one. What this entry records is that the pricing consequence is large and entirely unmeasured. A drink with roughly half the caffeine of a cup of coffee sells for several times the price, and the comparison is unavailable because the name of the category says it is a different sort of thing.",
        "law_family": "consumer"
    },
    {
        "id": "quantity-reduction",
        "name": "Quantity reduction",
        "layer": "pricing",
        "year": 1970,
        "year_confidence": "approximate",
        "mechanism": "The price stays exactly where the buyer remembers it and the quantity moves instead, so the increase happens in a number nobody memorised.",
        "how": "The pack keeps its shape, its shelf position and its price. The weight falls. The unit price rises and the figure the buyer compares is unchanged, because almost nobody carries the gram count of a chocolate bar in their head.",
        "ancestor": "charm-pricing",
        "ancestor_note": "Charm pricing works on the leftmost digit of the price. This leaves the price completely alone and works on the number beside the weight, which fewer people read and nobody remembers from last time.",
        "origin": "Packaged grocery and confectionery, where pack weights have been trimmed during periods of input cost inflation since at least the 1970s.",
        "example_global": "Toblerone bars sold in the United Kingdom were changed in November 2016 by widening the gaps between the triangles, taking the 400 gram bar to 360 grams and the 170 gram bar to 150 grams, at an unchanged price. The change was reversed in 2018.",
        "example_india": "Indian packaged goods fix the price point and move the grammage, so five and ten rupee packs are resized as costs change. The Legal Metrology (Packaged Commodities) Rules 2011 require net quantity to be declared on the pack, which makes the quantity visible to anyone who reads it and does not require anybody to be told that it changed.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of how often a pack size change is noticed. The French rule in force since July 2024 is the first instrument anywhere capable of generating that data and no results have been published.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same product at the same price in two sizes across two screens and recording whether the change is reported afterwards. This is the closest any unbuilt test comes to the visibility measurement the project is built around.",
        "law": {
            "india": {"status": "legal", "ref": "Legal Metrology (Packaged Commodities) Rules 2011 require net quantity to be declared. Nothing requires a change in it to be flagged."},
            "eu": {"status": "grey", "ref": "No Union instrument. France made the change notifiable by the Order of 16 April 2024, in force from 1 July 2024, and Hungary, Romania and Italy have adopted their own measures. Elsewhere it is assessed case by case under the general prohibition on misleading practices."},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2024,
        "note": "Fifty four years from first use to first naming, and the naming happened in one member state rather than at Union level. The European Commission then objected that requiring the information on each affected product was not proportionate, and that national labelling requirements are a major internal market barrier that seriously undermines the free movement of goods. France kept the rule by allowing a sign near the product instead of a label on it.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "ikea",
        "name": "IKEA",
        "sector": "Furniture retail",
        "reach": "More than 450 stores worldwide, with Indian stores in Hyderabad, Mumbai and Bengaluru since 2018.",
        "founded": 1943,
        "why_here": "The only company here whose central method has a name in the academic literature taken from the company itself. It is also the one method in the catalogue that works by making the buyer do more work rather than less, which is the opposite of everything else in these files.",
        "layers": {
            "brand": "Swedish, stated through the product names rather than in the advertising. Every item carries a word most buyers cannot pronounce and remember anyway.",
            "language": "Names instead of model numbers, which removes the comparison a model number invites.",
            "pricing": "A headline item priced below anything else in its category and positioned at the start of the route.",
            "structure": "One marked path through the showroom with the exit at the end of it, so the customer passes everything because there is no other way out.",
            "interface": "A flat pack, an allen key and an afternoon, after which the object is partly the buyer's own work.",
            "story": "A home you built. The furniture is the evidence."
        },
        "findings": [
            {
                "tactic": "assembly-investment",
                "grade": "documented",
                "evidence": "Norton, Mochon and Ariely ran a series of controlled experiments in which participants who assembled a plain storage box were willing to pay substantially more for it than participants offered the same box ready made, and rated their own work as highly as an expert's. The authors named the effect after this company.",
                "source": "Norton, Mochon and Ariely 2012, Journal of Consumer Psychology 22(3), 453 to 460."
            },
            {
                "tactic": "journey-lengthening",
                "grade": "observed",
                "evidence": "The showroom is laid out as a single marked route with the tills at the end. Shortcuts exist and are not signposted at the entrance. The buyer who wants one item walks past the whole catalogue to reach it.",
                "source": "IKEA store layout, observed 2026."
            },
            {
                "tactic": "unbundling",
                "grade": "observed",
                "evidence": "Assembly and delivery are removed from the headline price and sold back separately. The buyer who declines both supplies the labour and the transport, which is the condition under which the valuation effect operates.",
                "source": "IKEA pricing, observed 2026."
            }
        ],
        "cost": {
            "headline": "Nothing, anywhere",
            "detail": "No regulator in India, the European Union, the United Kingdom or the United States has examined store layout, flat packing or self assembly as a commercial method. There is no instrument that would apply, because none of these involves a claim, a fee, a default or an omission."
        },
        "reading": "Every other method in this catalogue reduces what the buyer has to do. The default is chosen for them, the fee appears after the decision, the confirmation step is removed, the exit is made longer. This one goes the other way: the buyer is handed an unfinished object and a tool, and the extra work is the mechanism. That inversion is worth more than it looks, because it means the whole family of remedies built on reducing friction has nothing to say here. A rule requiring clearer disclosure, a shorter cancellation route or a visible total addresses none of it. Second, the evidence is unusually strong by the standards of this catalogue. It is a controlled experiment, in a peer reviewed journal, replicated across several designs, and the effect is named after the company. Compare that with the streak counter, where the only numbers belong to the company selling the product. Third, where the law sits: nowhere, and for a good reason rather than a bad one. There is no claim to be false, no fee to be hidden, no box to be pre ticked and nothing withheld. A rule would have to prohibit selling things unassembled. This is the limit case for the project's thesis. The argument running through these files is that regulators reach the transaction and stop at the design. Here the design is the entire product and there is no transaction left to reach. Last, the store itself. Every interface in this catalogue is a screen that can be changed overnight by one person committing a file. This one was poured in concrete, which makes it the slowest moving persuasive surface here and the only one a regulator could inspect without logging in."
    },
    {
        "id": "redbull",
        "name": "Red Bull",
        "sector": "Energy drinks",
        "reach": "Global sales exceeded 5 billion dollars in 2014. Launched in Austria in 1987 and in the United States in 1997.",
        "founded": 1987,
        "why_here": "This file settles something the catalogue has been circling since the first entry. One of the five documented routes to a method being left alone is that it makes no claim anybody can falsify. That route is not an oversight by a drafter. It has a name in law, it is more than a century old, and all four jurisdictions apply it deliberately.",
        "layers": {
            "brand": "A category rather than a product. The can, the volume and the vocabulary were all new, so there was no shelf price to be measured against.",
            "language": "Gives you wings. A sentence pitched exactly above the level at which it could be false.",
            "pricing": "Several times the price of a coffee that contains nearly twice the caffeine.",
            "structure": "A small can sold singly and chilled, in a format built for repetition rather than for the weekly shop.",
            "interface": "A can face that is itself the advertisement, which makes the chiller cabinet the medium.",
            "story": "Extreme sport, sponsored rather than depicted. The company buys the events and the events supply the claim nobody has to make in writing."
        },
        "findings": [
            {
                "tactic": "puffery-shelter",
                "grade": "court",
                "evidence": "Benjamin Careathers filed a class action in the Southern District of New York on 16 January 2013 alleging false advertising under more than thirty state consumer protection statutes. The slogan itself was not the issue: a claim that a drink gives you wings is puffery, defined as exaggeration or subjective praise that cannot be scientifically verified and that no reasonable buyer would treat as literally true, and puffery is not actionable. What remained was the comparative claim that the product improved concentration, performance and reaction speed beyond an ordinary dose of caffeine.",
                "source": "Careathers v Red Bull North America Inc, Southern District of New York, filed 16 January 2013."
            },
            {
                "tactic": "puffery-shelter",
                "grade": "court",
                "evidence": "Red Bull settled in October 2014 for 13 million dollars covering United States purchasers between 1 January 2002 and 3 October 2014, offering 10 dollars in cash or 15 dollars of product with no proof of purchase required. The fund was capped, so payouts fell below 10 dollars as claims came in. The company denied wrongdoing, said it settled to avoid the cost and distraction of litigation, and undertook that all future claims about functional benefits would be medically or scientifically supported. The slogan was not changed and remains in use.",
                "source": "Careathers v Red Bull North America Inc, settlement notice, October 2014; final approval hearing, May 2015."
            },
            {
                "tactic": "category-creation",
                "grade": "observed",
                "evidence": "A 250 millilitre can contains 80 milligrams of caffeine against roughly 150 milligrams in a standard twelve ounce cup of coffee, and sells at several times the price. The complaint cited the New York Times, Nutrition Reviews and the European Food Safety Authority journal for the proposition that the effect comes from caffeine alone rather than from taurine, guarana or any other ingredient.",
                "source": "Careathers v Red Bull North America Inc, complaint, January 2013."
            }
        ],
        "cost": {
            "headline": "13 million dollars, about a quarter of one per cent of a year's sales",
            "detail": "Thirteen million dollars against global sales above 5 billion dollars in 2014, which is roughly 0.26 per cent of one year's revenue. No regulator brought an action. The case was private, it covered only United States purchasers, and the undertaking it produced concerned the claims that were already actionable before it started."
        },
        "reading": "The sentence that sells this product has never been in legal jeopardy and never could be. Puffery is not a loophole somebody forgot to close. It is a doctrine, settled in English courts in the nineteenth century, applied in all four jurisdictions, and it says that a claim is outside advertising law precisely when no reasonable person would believe it. The more extravagant the statement, the safer it is. That is the second of the five routes this project has documented and it now has a date, a name and a line of authority behind it, which changes what the project can honestly say about it: this is not regulators failing to reach something, it is regulators having decided, deliberately and a long time ago, not to. What was reachable here is instructive by contrast. The company said its drink did more than coffee, and that is a measurable proposition about a physical quantity, so it was actionable. The parallel with the H and M file is exact. An environmental claim became reachable because recycled content is a percentage somebody holds. A performance claim became reachable because caffeine is measurable in milligrams. In both cases the law found the number and stopped there. Finally, the arithmetic nobody is required to show anybody. Eighty milligrams of caffeine in the can against roughly a hundred and fifty in a cup of coffee, at several times the price. Both figures are public and neither appears anywhere near the other. Making that comparison means accepting coffee as the alternative, and the entire function of calling the product an energy drink is that it is not in the same category as a coffee."
    },
    {
        "id": "mondelez",
        "name": "Mondelez",
        "sector": "Packaged food",
        "reach": "Owner of Cadbury, Toblerone and Oreo, with large Indian operations through Cadbury India. The group in its present form dates from 2012.",
        "founded": 2012,
        "why_here": "The only method in the catalogue where the price does not move at all. Everything else here changes what the buyer pays or what they are told. This changes the thing and leaves the number alone.",
        "layers": {
            "brand": "Shapes people can draw from memory. A triangular bar and a purple wrapper, both of which survive a change in what is inside them.",
            "language": "Nothing is said. This is the only entry where the language layer is genuinely empty, because the method works by not making any statement at all.",
            "pricing": "Unchanged, which is the whole of it.",
            "structure": "The pack keeps its footprint and its shelf position, so nothing on the display signals that anything happened.",
            "interface": "A shelf edge label carrying a unit price almost nobody reads and a selling price everybody does.",
            "story": "Continuity. The bar your parents bought, which is a claim about sameness made by a product that is no longer the same."
        },
        "findings": [
            {
                "tactic": "quantity-reduction",
                "grade": "observed",
                "evidence": "Toblerone bars sold in the United Kingdom were changed in November 2016 by widening the gaps between the triangles, reducing the 400 gram bar to 360 grams and the 170 gram bar to 150 grams while the price stayed the same. The shape of the pack was unchanged. The change was reversed in 2018.",
                "source": "Product specification changes, United Kingdom, November 2016 and 2018."
            },
            {
                "tactic": "quantity-reduction",
                "grade": "regulator",
                "evidence": "France made the practice notifiable by the Order of 16 April 2024, in force from 1 July 2024. Shops of more than 400 square metres must display a notice for two months, on the packaging or on a label placed close to the product, stating how the quantity has changed and how the price per unit of measurement has risen, in the same font size as the selling price. Shops below 400 square metres, online sellers, manufacturers, unpackaged food and food of variable quantity are all exempt.",
                "source": "France, Order of 16 April 2024, in force 1 July 2024."
            },
            {
                "tactic": "quantity-reduction",
                "grade": "regulator",
                "evidence": "The European Commission objected. It said that requiring the information to be displayed directly on each affected product did not seem proportionate, and that national labelling requirements constitute a major internal market barrier and seriously undermine the free movement of goods. The French rule survived because it allows the notice to be placed on a sign near the product as an alternative to a label on the pack. Hungary, Romania and Italy have adopted their own measures.",
                "source": "European Commission observations on national shrinkflation measures, 2024 to 2025."
            },
            {
                "tactic": "quantity-reduction",
                "grade": "observed",
                "evidence": "Carrefour placed warnings on affected products in its French stores in 2023, before any rule required it, which establishes that the disclosure was operationally possible a year before it became compulsory.",
                "source": "Carrefour in store labelling, France, 2023."
            }
        ],
        "cost": {
            "headline": "Nothing, from anybody, anywhere",
            "detail": "No penalty, no undertaking and no finding against any manufacturer in any of the four jurisdictions. The only regulatory consequence anywhere is a French display requirement that falls on the shop rather than on the maker, runs for two months, and exempts small shops, online sellers and manufacturers."
        },
        "reading": "This is the method with no statement in it. Nothing printed on the pack is false, and in all four jurisdictions the correct weight is on it by law. What is missing is not the quantity, it is the comparison with the same pack three months ago, and no labelling rule anywhere has historically required a product to describe its own past. That makes the French order genuinely novel in this catalogue: it is the first instrument here that requires disclosure of a change rather than of a state. Every other disclosure obligation in these thirty eight files asks what is true now. This one asks what used to be true, and it is the only one that does. Then the objection, which is the most revealing document in the file. The European Commission told France that putting the notice on each product was not proportionate and that national labelling requirements are a major internal market barrier that seriously undermines the free movement of goods. The rule survived only because France permits a sign near the product instead of a label on it. A consumer information rule and a free trade rule pulled against each other and the resolution was a question about where the notice is printed. Nothing else in this catalogue shows the ceiling on national consumer protection that plainly. Carrefour had already been doing it voluntarily since 2023, which disposes of any argument that the requirement was impractical. And the Indian version is not a response to inflation at all, it is the normal design of the market: the price point is the constant, the grammage is the variable, and a five rupee pack has meant different amounts of the same product for decades."
    },
]

add(TACTICS, COMPANIES)
