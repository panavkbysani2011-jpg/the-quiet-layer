#!/usr/bin/env python3
"""Company 48: The LEGO Group."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "retirement-scarcity",
        "name": "Retirement scarcity",
        "layer": "pricing",
        "year": 2000,
        "year_confidence": "approximate",
        "mechanism": "Supply is ended on an announced date, so the expected price of units already sold begins to rise. A buyer who understands that buys two.",
        "how": "The seller stops producing, publicly and permanently. Nothing is held back from the current market and the shelf price does not move. What changes is the expected future price of the object in the buyer's hands, which turns a purchase into a holding and makes a second unit rational.",
        "ancestor": "supply-withholding",
        "ancestor_note": "Withholding supply keeps existing stock off the market to hold the price up. This releases all of it and then stops making any more, which moves the price of units the buyer already owns rather than the price on the shelf.",
        "origin": "The LEGO Group has withdrawn sets permanently rather than discounting them for decades, and a secondary market of real scale developed from around the turn of the century.",
        "example_global": "Dobrynskaya and Kishilova studied 2,322 sets released between 1987 and 2015, comparing primary prices with completed secondary sales of new unopened sets. The average return was 10 to 11 per cent a year nominal and about 8 per cent real, with a standard deviation of 25 to 28 per cent. Secondary prices typically begin rising two to three years after a set is retired, and annual returns range from minus 50 to plus 600 per cent. Over the period the sets outperformed large stocks, bonds, gold, stamps and wine.",
        "example_india": "Limited and numbered releases work the same way in Indian trainers, watches and cricket memorabilia. No instrument in any of the four jurisdictions addresses a seller announcing that a product will stop existing.",
        "potency": {
            "status": "published",
            "summary": "An average annual return of 10 to 11 per cent nominal across 2,322 products over twenty eight years, with the rise beginning two to three years after supply ends.",
            "source": "Dobrynskaya and Kishilova 2022, LEGO: The toy of smart investors, Research in International Business and Finance 59"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by telling one arm that the item is being withdrawn on a stated date and recording quantity purchased rather than whether a purchase is made. Unbuilt, and unusually clean because the dependent variable is a number rather than a yes.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "A product bought mostly for children has a published annual rate of return in a finance journal, and no rule anywhere treats it as anything but a toy. The method is also unusually honest: the retirement is announced, the date is public and nothing is concealed. It belongs here precisely because it shows that a method can be entirely transparent and still change both what is bought and how much of it.",
        "law_family": "consumer"
    },
    {
        "id": "collection-completion",
        "name": "Collection completion",
        "layer": "story",
        "year": 2010,
        "year_confidence": "documented",
        "mechanism": "The set is incomplete and the gap is visible. What is sold is not the item but the closing of the gap, and the item arrives at random so the gap cannot be closed directly.",
        "how": "Items are sold in an opaque package as part of a numbered series. The buyer cannot choose, so completing the series takes repeat purchases and produces duplicates. The value of what is already owned rises as the set fills, which makes the last few both the hardest to get and the most worth getting.",
        "ancestor": "variable-reward",
        "ancestor_note": "A variable reward makes the next outcome uncertain inside an activity. This makes it uncertain inside a purchase, and ties the uncertainty to a set the buyer can see is unfinished.",
        "origin": "Collectible minifigures sold in opaque bags as numbered series from 2010, following a much older tradition of sealed trading cards and sticker albums.",
        "example_global": "The identical mechanic in software has been regulated. Belgium's gaming commission ruled in April 2018 that paid loot boxes are games of chance, with penalties up to 800,000 euros. China has required odds disclosure since May 2017. The Netherlands reversed its own gambling classification in March 2022, and the British regulator's position is that items which cannot be cashed out are unlikely to be caught. A physical blind bag is a toy in all four jurisdictions.",
        "example_india": "Sealed trading cards, sticker albums and blind box toys are sold freely here. The Promotion and Regulation of Online Gaming Act 2025 defines an online money game by reference to stakes and applies only online, so the identical purchase made in a shop is untouched by it.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size for a randomised item inside a visible set against the same item sold openly. The regulatory argument about the software version has run for eight years without anybody producing one.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by selling the same item once openly and once at random inside a numbered series, and recording the number of purchases. One screen, and a direct test of the mechanic Belgium classified as gambling.",
        "law": {
            "india": {"status": "legal", "ref": "The 2025 Act reaches online money games defined by stakes. A physical sealed series is outside it."},
            "eu": {"status": "grey", "ref": "Belgium treats the software version as a game of chance. The Netherlands reversed its classification in 2022. There is no Union position, and no member state treats the physical version as anything but a toy."},
            "uk": {"status": "legal", "ref": "The Gambling Commission's position is that items which cannot be converted into money are unlikely to be caught by the Gambling Act 2005."},
            "us": {"status": "legal", "ref": "No state has legislated on the software version, let alone the physical one."}
        },
        "first_named": 2018,
        "note": "The same purchase is a game of chance on a screen in Belgium and a toy in a cardboard bag everywhere. Nothing the buyer does differs: money is paid, the item is random, the set is visible and unfinished. What differs is the medium, which is the same finding as the electronic cigarette file. The rule names a thing rather than a behaviour, and the behaviour simply moves.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "lego",
        "name": "The LEGO Group",
        "sector": "Toys",
        "reach": "Sets released since 1987 change hands in tens of thousands of secondary market transactions a day. The company withdraws sets permanently rather than discounting them.",
        "founded": 1932,
        "why_here": "The only product in this catalogue with a published, peer reviewed annual rate of return. A toy that appreciates at ten to eleven per cent a year has stopped being only a toy, and the thing that does it is a decision the company takes about supply after the sale is finished.",
        "layers": {
            "brand": "Permanence. A brick made in 1958 still fits one made today, which is a compatibility promise and also a reason never to throw any of them away.",
            "language": "Retired, rather than discontinued. A word describing an honourable end instead of a commercial decision, and one that announces a date to the market.",
            "pricing": "A primary price the company sets and a secondary price everybody else sets, with the second starting to rise two to three years after the first disappears.",
            "structure": "Sets withdrawn permanently on a known schedule, so a buyer who wants one later cannot have one at any price the company controls.",
            "interface": "An opaque bag. The collectible minifigure line, from 2010, does not let the buyer see which figure they are buying.",
            "story": "The completed set, the completed series, and a box that is worth more unopened than opened."
        },
        "findings": [
            {
                "tactic": "retirement-scarcity",
                "grade": "documented",
                "evidence": "Dobrynskaya and Kishilova examined 2,322 sets released between 1987 and 2015, comparing primary market prices with completed secondary sales of new unopened sets. The average return was 10 to 11 per cent a year nominal and about 8 per cent real, with a standard deviation of 25 to 28 per cent and positive skew. Secondary prices typically begin to rise two to three years after a set is retired. Over the period studied the sets outperformed large stocks, bonds, gold, stamps and wine.",
                "source": "Dobrynskaya and Kishilova 2022, LEGO: The toy of smart investors, Research in International Business and Finance 59."
            },
            {
                "tactic": "retirement-scarcity",
                "grade": "documented",
                "evidence": "The distribution is wide and informative. Annual returns run from minus 50 to plus 600 per cent. Small and very large sets appreciate faster than medium ones, because small sets often carry unique parts or figures and large ones are made in smaller numbers. The best performing sets in the sample returned over a thousand per cent across eight to ten years.",
                "source": "Dobrynskaya and Kishilova 2022; secondary market price data, SSRN 3999078."
            },
            {
                "tactic": "collection-completion",
                "grade": "observed",
                "evidence": "Collectible minifigures have been sold since 2010 in opaque bags as numbered series. The buyer pays before knowing which figure they are receiving, duplicates are unavoidable, and the series is designed to be completed.",
                "source": "Product line observed, 2010 to 2026."
            },
            {
                "tactic": "collection-completion",
                "grade": "court",
                "evidence": "The same mechanic in software has been reached. Belgium's gaming commission ruled in April 2018 that paid loot boxes are games of chance, carrying penalties up to 800,000 euros, and China has required odds disclosure since May 2017. The Netherlands reversed its own classification in March 2022. A sealed bag on a shelf is a toy in all four jurisdictions.",
                "source": "Belgian Gaming Commission, April 2018; Chinese odds disclosure requirement, effective 1 May 2017; Netherlands Council of State, March 2022."
            },
            {
                "tactic": "supply-withholding",
                "grade": "observed",
                "evidence": "Retirement is the supply decision. Nothing is held back while a set is in production, and nothing is ever produced again once it is not. The announcement of the date is what the secondary market trades on.",
                "source": "Company product lifecycle practice."
            }
        ],
        "cost": {
            "headline": "Nothing, anywhere, and nothing alleged",
            "detail": "No regulator in India, the European Union, the United Kingdom or the United States has acted against this company over retirement, secondary market pricing or blind bags. There is no enforcement column to fill. The only regulatory interest anywhere in the mechanic appears in the software version of it, in a different industry."
        },
        "reading": "Start with the number, because nothing else in this catalogue has one like it. Ten to eleven per cent a year, nominal, over twenty eight years, across two thousand three hundred products, in a peer reviewed finance journal, for a thing bought mainly for children. That is not an accident of collector enthusiasm. It is what a permanent, announced end to supply does to the price of units already in circulation, and the commercial consequence runs backwards into the shop: a buyer who understands it buys two, and the second one is never opened. The purchase doubles for a reason the toy itself has nothing to do with. Note also how clean the method is. The retirement is announced, the date is public, nothing is hidden and nothing is misstated. This is a transparent method with a measured effect, which is the combination the project keeps looking for and almost never finds. Second, the bag. A randomised paid item inside a visible, incomplete, numbered set is a game of chance in Belgium when it is on a screen, and a toy when it is cardboard. The buyer does exactly the same thing in both cases: pays, receives something unknown, and sees which gap in the series is still open. What differs is the medium. That is the electronic cigarette finding again, from the opposite direction, and two files pointing the same way is enough to state it plainly: a rule that names a product rather than a behaviour will be answered by moving the behaviour into a product the rule does not name. Last, set this beside the second entry ever written into this catalogue. De Beers and this company both manage scarcity, and both are descended from the same 1888 method. De Beers withheld stones that already existed in order to hold the price up, and its agency wrote in 1953 that old diamonds were in safe hands only when held by individuals who would never sell them. The point was to suppress the secondary market. Here the company does the reverse: it ends production and allows a secondary market to flourish, and the secondary market is precisely what makes the primary purchase feel like an investment. One method, two opposite uses, a hundred and thirty eight years apart, and only one of them has ever been to court."
    },
]

add(TACTICS, COMPANIES)
