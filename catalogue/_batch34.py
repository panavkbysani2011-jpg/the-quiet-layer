#!/usr/bin/env python3
"""Companies 34 and 35: Binance, Harley-Davidson."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "jurisdiction-absence",
        "name": "Jurisdiction absence",
        "layer": "structure",
        "year": 2017,
        "year_confidence": "approximate",
        "mechanism": "The seller has no address. Every rule in this catalogue begins by asking where the trader is, and this answers the question with nothing.",
        "how": "No headquarters is declared, the operating entities are spread across territories chosen for what they do not require, and the people running it move when pressure arrives. The buyer cannot name the law that governs their purchase, and no regulator can assume the first step of applying its own.",
        "ancestor": "intermediary-targeting",
        "ancestor_note": "Intermediary targeting works on who stands between the seller and the buyer. This works on where the seller stands, which removes the question of who is between them, because there is nobody and nowhere.",
        "origin": "Cryptocurrency exchanges from around 2017, operating globally from the start with no declared place of establishment.",
        "example_global": "Binance was founded in 2017 and ran without a stated headquarters. Its founder told an interviewer in 2020 that wherever he sat was going to be the Binance office. China, Singapore and Malta were way stations, an attempt to establish in London failed, and he moved to Dubai in 2021. The company pleaded guilty in November 2023 and paid 4.3 billion dollars, among the largest corporate penalties ever imposed in the United States. The prosecution's statement of the conspiracy's purpose was to let the exchange gain market share and profit as quickly as possible.",
        "example_india": "India reached it through the payments and reporting system rather than through consumer law. The Financial Intelligence Unit issued show cause notices to offshore exchanges in December 2023 and their sites were blocked in January 2024. Binance registered as a reporting entity later that year after paying a penalty reported at 18.82 crore rupees.",
        "potency": {
            "status": "untested",
            "summary": "There is no effect size, because the method does not act on a buyer's decision. What it changes is which rules exist at the moment the decision is made, and that is not something an experiment can measure.",
            "source": "United States v Changpeng Zhao and Binance Holdings, Western District of Washington, plea agreements of 21 November 2023"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable. The variable is the legal system, not the screen.",
        "law": {
            "india": {"status": "restricted", "ref": "Prevention of Money Laundering Act 2002 as extended to virtual digital asset service providers in March 2023, which requires offshore providers serving Indian users to register with the Financial Intelligence Unit."},
            "eu": {"status": "restricted", "ref": "Regulation (EU) 2023/1114 on markets in crypto assets, which requires an authorised establishment in the Union to serve Union customers."},
            "uk": {"status": "restricted", "ref": "Financial Services and Markets Act 2000 financial promotion rules extended to cryptoassets from October 2023."},
            "us": {"status": "restricted", "ref": "Bank Secrecy Act and the International Emergency Economic Powers Act, applied extraterritorially in the November 2023 plea."}
        },
        "first_named": 2023,
        "note": "Every instrument here was written in the same two year window and every one of them works by forcing an address to exist before service is allowed. That is the right shape of answer, and it arrived six years after the problem. For the six years in between, the question of which of the four jurisdictions applied had no answer at all.",
        "law_family": "consumer"
    },
    {
        "id": "community-as-product",
        "name": "Community as product",
        "layer": "story",
        "year": 1983,
        "year_confidence": "documented",
        "mechanism": "The company organises the customer's social life around the purchase, so leaving the product means leaving people.",
        "how": "The seller creates and funds the club, the rallies, the chapters and the membership card. What is bought is the machine, what is kept is the group, and the cost of switching to a competitor stops being money and becomes the friendships formed through ownership.",
        "ancestor": "manufactured-ritual",
        "ancestor_note": "A manufactured ritual sets an occasion the buyer repeats alone or with family. This builds a standing population of other owners and a calendar of events for them, so the ritual has witnesses and a register.",
        "origin": "Harley-Davidson formed the Harley Owners Group in 1983, taking a nickname that had existed since the 1920s and turning it into a factory sponsored club.",
        "example_global": "The group reports over a million members across 131 countries and is the largest factory sponsored motorcycle club in the world. Two ethnographies in the Journal of Consumer Research, by Schouten and McAlexander in 1995 and Muniz and O'Guinn in 2001, used these owners as their primary case and established brand community as a category in the academic literature.",
        "example_india": "Royal Enfield runs the same structure here through factory organised rides and owner clubs, and it is the clearest Indian instance of a purchase that comes with a social group attached. No consumer instrument in any of the four jurisdictions addresses a seller organising its customers.",
        "potency": {
            "status": "observational",
            "summary": "Two peer reviewed ethnographies describe the mechanism in detail and neither measures it against a control, because there is no version of these owners who bought the same machine without the club.",
            "source": "Schouten and McAlexander 1995, Journal of Consumer Research 22(1), 43 to 61; Muniz and O'Guinn 2001, Journal of Consumer Research 27(4), 412 to 432"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism is other people, accumulated over years.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "Forty three years old, more than a million participants, described in two peer reviewed papers, and not named by any instrument in any of the four jurisdictions. It is the strongest demonstration in the catalogue that the law has no concept for a seller that organises its customers rather than addressing them.",
        "law_family": "consumer"
    },
    {
        "id": "sensory-signature",
        "name": "Sensory signature",
        "layer": "brand",
        "year": 1994,
        "year_confidence": "documented",
        "mechanism": "A non visual property of the product carries the identity. Sound, smell or texture is recognised before any word is read, and recognition happens below the level at which a claim can be evaluated.",
        "how": "An engineering characteristic is cultivated rather than corrected: an exhaust note, a door closing, a scent pumped into a shop floor. Nothing is asserted. The buyer identifies the maker without being told who it is, which means no statement exists for anybody to check.",
        "ancestor": "identity-transfer",
        "ancestor_note": "Identity transfer attaches a person's character to a product through an image and a sentence. This removes the sentence, so the association is made by the ear or the nose and there is nothing in it to agree or disagree with.",
        "origin": "Harley-Davidson filed United States trademark application 74/485,223 on 1 February 1994 for the exhaust sound of its motorcycles, produced by common crankpin V twin engines in use.",
        "example_global": "Thirteen parties including Honda, Yamaha, Suzuki and Kawasaki opposed the application, arguing that any 45 degree V twin sharing a crankpin produces the same cadence because the firing intervals require it. After six years Harley-Davidson withdrew the application in June 2000, calling it a practical business decision, and continued to use the sound in its advertising. The 2017 Milwaukee-Eight engine was tuned partly to preserve the cadence as emissions limits tightened.",
        "example_india": "Sound marks are registrable in India and the Trade Marks Rules 2017 set out how to file one, requiring an audio file and musical notation. The provision exists. Almost nothing commercial has gone through it.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size for a sound or scent used as an identifier. The only quantity on record here is six years of opposition proceedings and the cost of them.",
            "source": "United States Patent and Trademark Office application 74/485,223, filed 1 February 1994, withdrawn June 2000"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by running the same purchase screen with and without a completion sound and recording the choice. Adjacent to the completion animation arm, and unbuilt.",
        "law": {
            "india": {"status": "legal", "ref": "Trade Marks Act 1999 and the Trade Marks Rules 2017 permit sound marks. Nothing restricts the use of a sensory cue in selling."},
            "eu": {"status": "legal", "ref": "Regulation (EU) 2017/1001 permits sound marks. There is no restriction on their use."},
            "uk": {"status": "legal", "ref": "Trade Marks Act 1994 permits sound marks."},
            "us": {"status": "legal", "ref": "Lanham Act registration is available for sound marks and was not granted here."}
        },
        "first_named": None,
        "note": "The only entry in the catalogue where a company spent six years asking a government to let it own a persuasion method, and lost, and kept the method. The law that engaged with it was trademark law, which asks who may use a thing, and no instrument anywhere asks what using it does.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "binance",
        "name": "Binance",
        "sector": "Cryptocurrency exchange",
        "reach": "The largest cryptocurrency exchange in the world by volume. Founded in 2017 and operated for six years without declaring a headquarters.",
        "founded": 2017,
        "why_here": "Every entry in this catalogue begins by asking which of the four jurisdictions applies. This is the one where the answer, for six years, was none of them, by design. It is the structural limit of the whole project stated as a business model.",
        "layers": {
            "brand": "Scale as proof. The largest exchange in the world, which is the one claim a buyer can check and the one that says nothing about safety.",
            "language": "Compliance, as a word used in public materials at the same time as the conduct the plea later described.",
            "pricing": "Low visible fees on an exchange whose revenue the buyer has no way to reconstruct.",
            "structure": "No declared place of establishment. Entities spread across territories chosen for what they did not require, and principals who moved when pressure arrived.",
            "interface": "An application identical in every country, which is the point: one product, one screen, and no version of it that has been approved by anybody.",
            "story": "Early, global and outside the system. The absence of a regulator presented as a feature rather than as a gap."
        },
        "findings": [
            {
                "tactic": "jurisdiction-absence",
                "grade": "court",
                "evidence": "Changpeng Zhao pleaded guilty in federal court in Seattle on 21 November 2023 to anti money laundering failures, admitting to skirting United States regulations and evading sanctions laws. The complaint stated that the purpose of the conspiracy was to allow the exchange to gain market share and profit as quickly as possible. Binance agreed to pay 4.3 billion dollars and Zhao 50 million personally, with a further 150 million to the Commodity Futures Trading Commission in a separate case.",
                "source": "United States v Binance Holdings Ltd and Changpeng Zhao, Western District of Washington, plea agreements of 21 November 2023."
            },
            {
                "tactic": "jurisdiction-absence",
                "grade": "documented",
                "evidence": "Zhao told an interviewer in 2020 that wherever he sat was going to be the Binance office. China, Singapore and Malta were used as way stations, an attempt to establish a base in London failed, and he moved to Dubai in 2021. Under the plea he steps down and is barred from involvement for three years, after which the agreement allows a return once the independent compliance monitorship ends. He retains a stake of around 90 per cent.",
                "source": "CoinDesk interview, 2020; plea agreement, November 2023; Forbes, November 2023."
            },
            {
                "tactic": "advertised-safeguard",
                "grade": "court",
                "evidence": "The company maintained public compliance messaging across the same period in which the plea records deliberate evasion of the rules those messages referred to. This is the third unrelated industry in this catalogue where a safeguard was published and the published version was not the operating one, after live event ticket limits and options trading eligibility screening.",
                "source": "United States v Binance Holdings Ltd, statement of facts, November 2023."
            },
            {
                "tactic": "jurisdiction-absence",
                "grade": "regulator",
                "evidence": "India reached the company through the reporting system rather than through consumer law. The Financial Intelligence Unit issued show cause notices to offshore exchanges in December 2023 and access to their sites was blocked in January 2024. Binance subsequently registered as a reporting entity after paying a penalty reported at 18.82 crore rupees.",
                "source": "Financial Intelligence Unit India, December 2023 and 2024; Ministry of Electronics and Information Technology blocking orders, January 2024."
            }
        ],
        "cost": {
            "headline": "4.3 billion dollars, and the founder kept 90 per cent",
            "detail": "A corporate penalty of 4.3 billion dollars, among the largest ever imposed in the United States, 50 million personally from the founder in the criminal case and 150 million to the Commodity Futures Trading Commission in a separate action, a three year independent compliance monitorship, and the founder's removal from the company for three years. He retained a stake of around 90 per cent, estimated at 15 billion dollars at the time of the plea, and the plea agreement contemplates a return to the company once the monitorship ends."
        },
        "reading": "The method here is not on a screen. It is the absence of a place. Every instrument quoted across these thirty four files, from the Indian guidelines of 2023 to the Clean Air Act, starts by establishing that a trader is doing something within a territory. Remove the territory and the question of which rule applies has no answer, which is not a loophole inside a system but the hinge the system turns on. For six years that was the answer, and the founder said as much in a published interview: wherever he sat was the office. What eventually worked is worth noting precisely, because it is the same shape in all four jurisdictions and it arrived in the same two year window. The European markets in crypto assets regulation, the Indian money laundering registration requirement, the British financial promotion rules and the American prosecution all operate by forcing an address to exist before a service may be offered. None of them regulates a single thing the application does. They regulate whether there is anybody to regulate. That is the most basic possible remedy and it took six years to arrive, which gives a rough measure of how long the gap stays open. And the third industry now. A protection was published and the published version was not the operating one. Ticketmaster's purchase limits, Robinhood's options eligibility screening, and here a compliance programme. Three unrelated sectors, three regulators, the same shape of finding. The catalogue only has a name for it because the Ticketmaster file forced one, and on the evidence it should probably be the first thing a scorecard asks about."
    },
    {
        "id": "harley",
        "name": "Harley-Davidson",
        "sector": "Motorcycles",
        "reach": "Founded in Milwaukee in 1903. The Harley Owners Group reports over a million members in 131 countries and is the largest factory sponsored motorcycle club in the world.",
        "founded": 1903,
        "why_here": "Brand and identity has the fewest entries of the six layers, and story and ritual has never been reached by any rule. This company works almost entirely in both, and in 1994 it did something no other company here has done: it asked a government to grant it ownership of a persuasion method.",
        "layers": {
            "brand": "A sound. The uneven idle of a 45 degree V twin sharing one crankpin, which the company spent six years trying to register as a trademark.",
            "language": "The nickname taken back. Hog was slang from the 1920s and became the name of the owners' club in 1983.",
            "pricing": "A premium over mechanically comparable machines, paid for the parts of the product that cannot be specified on a data sheet.",
            "structure": "Chapters attached to dealerships, so the social group and the point of sale are the same place.",
            "interface": "Rallies, patches, a membership card and a register of members. The interface is other owners.",
            "story": "A continuous history since 1903, with the war years and the bad years included rather than edited out."
        },
        "findings": [
            {
                "tactic": "sensory-signature",
                "grade": "documented",
                "evidence": "Harley-Davidson filed application 74/485,223 on 1 February 1994 for the exhaust sound produced by common crankpin V twin engines in use. Thirteen parties including Honda, Yamaha, Suzuki and Kawasaki opposed it, arguing that the cadence follows from the firing intervals of that engine layout rather than from anything the company had done. The application was withdrawn in June 2000 after six years, described by the company as a practical business decision.",
                "source": "United States Patent and Trademark Office application 74/485,223, filed 1 February 1994, withdrawn June 2000."
            },
            {
                "tactic": "sensory-signature",
                "grade": "observed",
                "evidence": "The company kept the association without the registration. The phrase describing the idle remains in advertising, dealer material and merchandise, and the Milwaukee-Eight engine introduced in 2017 was tuned partly to preserve the cadence as emissions limits tightened. Competitors did not take the sound, because no competitor would advertise its machine as sounding like somebody else's.",
                "source": "Harley-Davidson product and marketing materials, 2000 to 2026."
            },
            {
                "tactic": "community-as-product",
                "grade": "documented",
                "evidence": "The Harley Owners Group was formed in 1983 and reports over a million members across 131 countries, organised in chapters attached to dealerships. Two ethnographies in the Journal of Consumer Research, by Schouten and McAlexander in 1995 and Muniz and O'Guinn in 2001, took these owners as their primary case and established brand community as a category in the consumer research literature.",
                "source": "Schouten and McAlexander 1995, Journal of Consumer Research 22(1), 43 to 61; Muniz and O'Guinn 2001, Journal of Consumer Research 27(4), 412 to 432."
            },
            {
                "tactic": "manufactured-tradition",
                "grade": "observed",
                "evidence": "Continuity is the product claim. A founding date of 1903 is displayed on the tank badge, and the difficult decades are included in the official history rather than removed from it, which makes the account harder to dispute and easier to believe.",
                "source": "Harley-Davidson corporate history and product marking."
            }
        ],
        "cost": {
            "headline": "Six years of legal fees, paid by the company, to a government that said no",
            "detail": "No regulator in India, the European Union, the United Kingdom or the United States has ever acted against this company over any method in this file. The only money that moved was Harley-Davidson's own, spent across six years of opposition proceedings on an application it withdrew. The outcome of the legal process was that the company does not own the sound and uses it anyway."
        },
        "reading": "This file is the inverse of every enforcement story in the catalogue, and that is why it is worth the space. Somewhere else in these files a regulator is trying to establish that a company did something. Here a company spent six years trying to establish that it owned something, and the answer was no, and nothing changed. The opposition's argument is the interesting part. Honda, Yamaha, Suzuki and Kawasaki did not say the sound was unimportant. They said it was a consequence of two pistons sharing a crankpin on a 45 degree vee, firing at uneven intervals, and that any manufacturer choosing that layout would produce it. Physics made the mark, so nobody could own it. The company withdrew, kept the association, and seventeen years later tuned a new engine to preserve the cadence through tighter emissions rules, which tells you what it thought the sound was worth without a certificate. The second method here is the one the law has no concept for at all. The Harley Owners Group has existed since 1983, has more than a million members, is funded by the manufacturer, and meets in chapters attached to the dealerships. The cost of switching to another motorcycle is not the price difference. It is the people. Two peer reviewed ethnographies describe exactly how that works and neither measures it, because there is no control group of owners who bought the same machine without the club. Across all four jurisdictions there is no instrument that addresses a seller organising its customers rather than addressing them, and a project arguing that the law reaches transactions and stops at design should record that this is the furthest from a transaction anything here gets."
    },
]

add(TACTICS, COMPANIES)
