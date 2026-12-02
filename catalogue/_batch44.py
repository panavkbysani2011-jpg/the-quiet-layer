#!/usr/bin/env python3
"""Companies 44 and 45: Entain and 888, King."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "limit-set-to-capacity",
        "name": "Limit set to capacity",
        "layer": "structure",
        "year": 2015,
        "year_confidence": "approximate",
        "mechanism": "The protective limit is real, is enforced, and is set at the edge of what the customer can pay. A safeguard calibrated to capacity works as a target.",
        "how": "The seller knows the customer's income, or can infer it from the account. A cap is offered or assigned at or just below that figure. Everything inside the cap is now sanctioned by the protection itself, and a customer who reaches it has triggered nothing.",
        "ancestor": "advertised-safeguard",
        "ancestor_note": "An advertised safeguard is published and not enforced. This one is enforced, and the number it is set to is the entire finding. One fails by not operating, the other works exactly as designed.",
        "origin": "Online gambling deposit limits from the middle of the 2010s, introduced as a consumer protection measure and set by the operator wherever the customer does not set one themselves.",
        "example_global": "The Gambling Commission found that 888 UK had given a customer it knew to be an NHS worker earning 1,400 pounds a month a monthly deposit cap of 1,300 pounds. The same investigation found a policy under which financial checks were carried out only after a customer had deposited 40,000 pounds.",
        "example_india": "Online money games have been prohibited here since August 2025, which removes the question in that sector. Seller assigned caps are common in Indian credit and quick commerce, where a limit set by the lender is presented to the borrower as a protection and simultaneously as the amount available.",
        "potency": {
            "status": "observational",
            "summary": "A cap set at 93 per cent of a known monthly income, established by a regulator in an enforcement action. There is no control group and no need for one: the number is the evidence.",
            "source": "Gambling Commission, enforcement action against 888 UK Limited, 1 March 2022"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same suggested spending limit at two levels on an otherwise identical screen and recording what is spent. A clean anchoring test, and unbuilt.",
        "law": {
            "india": {"status": "banned", "ref": "Promotion and Regulation of Online Gaming Act 2025 for online money games."},
            "eu": {"status": "restricted", "ref": "Gambling regulation is national. Several member states impose statutory deposit limits rather than leaving them to the operator."},
            "uk": {"status": "restricted", "ref": "Gambling Act 2005 licence conditions and codes of practice, including the customer interaction requirements strengthened in 2022, which oblige an operator to identify customers at risk of harm and to act."},
            "us": {"status": "restricted", "ref": "Gambling is regulated state by state, with requirements that vary widely."}
        },
        "first_named": 2022,
        "note": "The instrument that reached this is not a prohibition. The Commission's codes require an operator to identify its own customers at risk and to do something about them, which is an obligation to look rather than an obligation to say. That puts it in the same family as the risk assessment duty under the Digital Services Act and the Consumer Duty, and that family is the only one in this catalogue that reaches a design decision.",
        "law_family": "consumer"
    },
    {
        "id": "progress-wall",
        "name": "Progress wall",
        "layer": "structure",
        "year": 2012,
        "year_confidence": "documented",
        "mechanism": "Progress stops at a point the seller chose. The wall comes down by waiting or by paying, and the price is offered at the instant of greatest frustration.",
        "how": "A renewable resource is attached to attempts. Each failure spends one and the stock refills slowly. When it runs out the next screen holds three options: wait, ask somebody else, or pay. Nothing new is being bought. What is bought is the removal of a delay the product inserted.",
        "ancestor": "virtual-currency",
        "ancestor_note": "A virtual currency changes the unit that money is spent in. This creates the thing the currency is spent on, which is time the product has taken away.",
        "origin": "Candy Crush Saga, launched in 2012, gave players five lives, took one for each failed level and restored one every thirty minutes.",
        "example_global": "Players spent more than 1.33 billion dollars on in app purchases in the game during 2014 alone. The alternatives to paying were waiting half an hour per life or asking a friend, which turns the wall into a recruitment channel as well as a till.",
        "example_india": "Attempt limits and energy systems are standard in Indian mobile games and appear in several learning applications, where a daily cap on attempts is sold back as a subscription. The 2023 guidelines name thirteen patterns and none of them is a wait that can be bought out.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size for a regeneration timer against an unlimited version of the same game. The commercial figures are large and entirely uncontrolled.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by inserting a short enforced wait with a paid bypass in one arm and not the other, and recording both payment and abandonment. Buildable in a browser.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Directive 2005/29/EC, together with the Consumer Protection Cooperation Network's work on in game virtual currencies."},
            "uk": {"status": "restricted", "ref": "Office of Fair Trading principles for online and app based games, January 2014, now carried by the Competition and Markets Authority."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Act section 5, applied to in game purchasing in the 2023 order against Epic Games."}
        },
        "first_named": 2014,
        "note": "Two years from launch to a published set of principles, which is the fastest regulatory response anywhere in this catalogue. The response was a set of principles. No fine, no rule, no requirement, and the mechanic is unchanged fourteen years later.",
        "law_family": "consumer"
    },
    {
        "id": "minority-funded-product",
        "name": "Minority funded product",
        "layer": "pricing",
        "year": 2012,
        "year_confidence": "approximate",
        "mechanism": "Almost nobody pays. The product is free for the large majority and funded by a small minority, so every design decision is scored on the behaviour of the people who do not stop.",
        "how": "Acquisition is cheap and conversion is low, so scale is the requirement rather than margin. Revenue concentrates in a few per cent of users who are identified from behavioural data. Experiments are scored on revenue, which means they are scored on that few per cent, and the product converges on whatever works on them.",
        "ancestor": "penalty-fee-architecture",
        "ancestor_note": "Penalty fee architecture moves the margin onto a charge most customers never incur. This moves the whole business onto a group most users never join, so the product is free for the majority and the majority is not the customer.",
        "origin": "Free to play mobile games from the early 2010s. King reported 2.3 per cent of players as payers in the first quarter of 2015, against 364 million monthly unique users.",
        "example_global": "King's revenue went from 63 million dollars in 2011 to 1.8 billion in 2013, and a one million dollar loss became a 567 million dollar profit across the same period, on a payer rate of around 3 per cent against an industry average of about 5. Academic analysis of the company's own listing documents describes platform data being used to identify high value players, using an industry distinction between targets and waste, with 455 million dollars spent on marketing and sales in 2014 to acquire players at between 50 cents and 12 dollars each.",
        "example_india": "The same distribution runs Indian fantasy sport, trading applications and freemium education. Studies by the securities regulator of individual equity derivatives traders have repeatedly found that the overwhelming majority lose money, which describes the same concentration from the other side.",
        "potency": {
            "status": "observational",
            "summary": "A payer rate of 2.3 per cent. That is a distribution rather than an effect size, and it is the most consequential number about the product.",
            "source": "King Digital Entertainment reporting, 2014 and 2015; Nieborg 2015, Social Media and Society"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable with twenty participants. Measuring a tail requires a sample large enough to contain one, and a two per cent tail needs fifty people before it is expected to appear at all.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "This has a direct consequence for anybody measuring a design, including this project. If the commercial value of a mechanic sits in a small tail, a mean effect measured across an ordinary sample understates it, and the understatement could be large. A study of twenty people cannot see a two per cent tail. That belongs in the limitations of the report rather than in a footnote.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "entain",
        "name": "Entain and 888",
        "sector": "Online and retail gambling",
        "reach": "Entain runs 13 gambling websites including ladbrokes.com and coral.co.uk, and 2,746 betting premises across Britain. 888 UK operated 78 websites.",
        "founded": 1886,
        "why_here": "The protective limit appears here for the fourth time in this catalogue, in a fourth unrelated industry, and in its sharpest form. One operator knew a customer's monthly income and set their monthly deposit cap just below it.",
        "layers": {
            "brand": "Responsible gambling, printed on every page, offered as a tool the customer is invited to use on themselves.",
            "language": "Deposit limit, reality check, time out. The vocabulary of protection, attached to features the customer has to find and switch on.",
            "pricing": "No price at all. The product is the gap between what is staked and what comes back, and that figure is never presented as a total.",
            "structure": "Several brands under one owner, so an account closed at one can be opened at another on the same day.",
            "interface": "An email listing the responsible gambling tools, requiring no reply, recorded internally as a customer interaction.",
            "story": "Leisure. A category word that puts the activity beside cinema tickets rather than beside credit."
        },
        "findings": [
            {
                "tactic": "limit-set-to-capacity",
                "grade": "regulator",
                "evidence": "The Gambling Commission fined 888 UK Limited 9.4 million pounds on 1 March 2022. Among the social responsibility failures, the company gave a customer it knew to be an NHS worker earning 1,400 pounds a month a monthly deposit cap of 1,300 pounds. Its policy triggered financial checks only after a customer had deposited 40,000 pounds. One customer lost 37,000 pounds in six weeks during the pandemic with no interaction, and another spent 65,835 pounds in five months without source of funds checks.",
                "source": "Gambling Commission enforcement action against 888 UK Limited, 1 March 2022."
            },
            {
                "tactic": "advertised-safeguard",
                "grade": "regulator",
                "evidence": "Most of 888's customer interactions consisted of an email setting out the responsible gambling tools and requiring no response from the customer. There was no evidence of the operator proactively restricting accounts where social responsibility concerns had been raised, and where a customer held several accounts they were not managed together, so a limit on one did not apply across the rest.",
                "source": "Gambling Commission enforcement action against 888 UK Limited, 1 March 2022."
            },
            {
                "tactic": "limit-set-to-capacity",
                "grade": "regulator",
                "evidence": "The Commission required Entain to pay 17 million pounds on 17 August 2022, 14 million for its online business and 3 million for its betting shops, the largest enforcement outcome it had reached. One online customer deposited 230,845 pounds across eighteen months, gambling for extended periods overnight, and received a single chat interaction. One deposited 742,000 pounds in fourteen months without adequate source of funds checks. One known to live in social housing deposited 186,000 pounds in six months. One shop customer staked 173,285 pounds and lost 27,753 in a year without being escalated.",
                "source": "Gambling Commission, Entain regulatory settlement, 17 August 2022."
            },
            {
                "tactic": "advertised-safeguard",
                "grade": "regulator",
                "evidence": "A customer blocked by Coral after spending 60,000 pounds in twelve months and failing to provide source of funds was immediately able to open an account with Ladbrokes, owned by the same group, and deposit 30,000 pounds in a single day. The chief executive of the Commission said operators must never place commercial considerations over compliance, and noted it was the second time this operator had fallen foul of the rules.",
                "source": "Gambling Commission, Entain regulatory settlement and statement, 17 August 2022."
            }
        ],
        "cost": {
            "headline": "26.4 million pounds across two operators, both of them second offences",
            "detail": "Seventeen million pounds from Entain in August 2022 and 9.4 million from 888 in March 2022. Both were regulatory settlements rather than fines paid to the exchequer, and the Entain money was directed in its entirety to socially responsible purposes. Both operators had been through enforcement before, 888 for 7.8 million pounds in 2017. Entain also received additional licence conditions requiring a board member to oversee an improvement plan and an independent audit within twelve months."
        },
        "reading": "One line in this file does more work than the rest of it combined. A company that knew a customer was an NHS worker earning 1,400 pounds a month set that customer's monthly deposit cap at 1,300. The protection existed, it was enforced, and it was calibrated to ninety three per cent of the money the customer had. That is not a safeguard that failed. It is a safeguard working to a specification, and the specification was capacity. Everything in this catalogue about disclosure is beside the point against that, because the customer was told the limit, agreed the limit and stayed inside it. Second, the pattern that is now too consistent to be coincidence. A published protection that is not the operating one has turned up in live event ticketing, in options trading eligibility, in cryptocurrency compliance and now in gambling. Four unrelated industries, four different regulators, the same shape. The catalogue only has a name for it because the Ticketmaster file forced one, and the evidence now says it should be the first question on the scorecard rather than one of the later ones. Third, the ratio. One chat interaction against 230,845 pounds deposited over eighteen months by somebody gambling through the night. The regulator's finding is a failure to interact, and interacting would have removed the customer who was funding the operation. That is the conflict the next file in this catalogue describes in numbers."
    },
    {
        "id": "king",
        "name": "King and Candy Crush Saga",
        "sector": "Mobile games",
        "reach": "Candy Crush Saga launched in 2012 and had more than 93 million players by 2014. King reported 364 million monthly unique users across its network in early 2015.",
        "founded": 2003,
        "why_here": "Almost nobody pays. The company reported that 2.3 per cent of its players were payers, which means every design decision in a product used by hundreds of millions of people is scored against the behaviour of the few who do not stop.",
        "layers": {
            "brand": "Bright, sweet and ageless. Nothing in the presentation signals that a purchase is anywhere nearby.",
            "language": "Lives, boosters, gold bars. Money is never the unit.",
            "pricing": "Free, and 97.7 per cent of players pay nothing at all. The entire revenue comes from the remainder.",
            "structure": "Five lives, one lost on each failure, one restored every thirty minutes. Progress stops and there are three ways forward: wait, ask somebody, or pay.",
            "interface": "A failure screen that offers the purchase immediately, at the moment the player is furthest from where they were trying to get to.",
            "story": "A journey along a map with no end, where the next level is always visible and always one attempt away."
        },
        "findings": [
            {
                "tactic": "minority-funded-product",
                "grade": "documented",
                "evidence": "The company reported a payer rate of 2.3 per cent in the first quarter of 2015 against 364 million monthly unique users, and around 3 per cent of a player network above 300 million at the time of its listing, against an industry average of roughly 5 per cent. Revenue rose from 63 million dollars in 2011 to 1.8 billion in 2013, turning a one million dollar loss into a 567 million dollar profit.",
                "source": "King Digital Entertainment listing documents and quarterly reporting, 2014 and 2015."
            },
            {
                "tactic": "minority-funded-product",
                "grade": "documented",
                "evidence": "Published academic analysis of the company's own filings describes platform data being used to single out high value players, drawing on an industry distinction between targets and waste, and records 455 million dollars spent on marketing and sales in 2014 with individual players acquired at between 50 cents and 12 dollars in competitive markets.",
                "source": "Nieborg 2015, Crushing Candy: The Free-to-Play Game in Its Connective Commodity Form, Social Media and Society."
            },
            {
                "tactic": "progress-wall",
                "grade": "observed",
                "evidence": "Players begin with five lives and lose one for each failed level. A life returns every thirty minutes. When they run out, the options are to wait, to request lives from friends, or to buy them. Players spent more than 1.33 billion dollars on in app purchases in the game during 2014.",
                "source": "Game mechanics and King reporting, 2014."
            },
            {
                "tactic": "social-obligation",
                "grade": "observed",
                "evidence": "The free route past the wall is to ask a friend for a life, which converts the paywall into a recruitment channel. The player who declines to pay instead supplies a contact.",
                "source": "Game mechanics, observed 2026."
            },
            {
                "tactic": "progress-wall",
                "grade": "regulator",
                "evidence": "The Office of Fair Trading published eight principles for online and app based games in January 2014, two years after the game launched, requiring among other things that games should not pressure children into purchases, that costs should be disclosed upfront, and that it should not be implied that a payment has been authorised. They were principles. No penalty followed and the mechanic is unchanged.",
                "source": "Office of Fair Trading principles for online and app based games, January 2014."
            }
        ],
        "cost": {
            "headline": "Nothing. The regulator published principles",
            "detail": "No fine, no undertaking and no required change in any of the four jurisdictions. The Office of Fair Trading's eight principles of January 2014 were guidance, issued two years after the game launched, and the lives mechanic they were written about is still in the product."
        },
        "reading": "Two point three per cent. Everything else in this catalogue addresses a buyer, and this product does not really have buyers: it has an audience of hundreds of millions, ninety eight of every hundred of whom are not customers at all, and a small group whose spending pays for the whole thing. The consequence is structural rather than moral. Every experiment run on a free product is scored on revenue, revenue comes from the two per cent, so every experiment is scored on the behaviour of people who do not stop. Over enough iterations the product converges on whatever works on them, and the ninety eight per cent are along for a ride optimised for somebody else. Read the gambling file immediately before this one with that in mind. The Gambling Commission's finding against Entain is a failure to interact with customers showing signs of harm, and the customers showing signs of harm were the ones funding the business. One conversation against 230,845 pounds. The failure and the revenue are the same thing, which is why an obligation to interact is a far sharper instrument than any obligation to disclose. There is also a consequence for this project and it should be said plainly rather than buried. The simulator measures what an average participant does. If the commercial value of a design sits in a small tail, an average understates it, possibly by a great deal, and twenty participants cannot contain a two per cent tail at all. The visibility figures this project produces will be honest about the middle of the distribution and silent about the end of it that pays for everything, and the report should say so."
    },
]

add(TACTICS, COMPANIES)
