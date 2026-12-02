#!/usr/bin/env python3
"""Companies 39 to 41: TikTok, Temu, Juul Labs."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "reward-for-attention",
        "name": "Reward for attention",
        "layer": "interface",
        "year": 2024,
        "year_confidence": "documented",
        "mechanism": "The direction of payment reverses. The user is paid, in points, for the behaviour the platform sells, which removes the last remaining reason to stop.",
        "how": "A meter on the screen fills as the user watches, likes, follows and invites. Points convert into vouchers. Nothing is bought and no claim is made. What is being purchased is the user's time, at a price the user can watch going up.",
        "ancestor": "variable-reward",
        "ancestor_note": "A variable reward is unpredictable and sits inside the activity. This is a schedule of payments, denominated and visible, for time spent. One makes the activity uncertain, the other makes it a job.",
        "origin": "TikTok Lite launched in France and Spain in April 2024 with a Task and Reward programme awarding points for watching videos, liking content, following creators and inviting friends.",
        "example_global": "The European Commission requested a risk assessment on 17 April 2024 and gave TikTok 24 hours. None was produced. Formal proceedings opened on 22 April with notice of an intention to suspend the programme, TikTok suspended it voluntarily on 24 April, and on 5 August 2024 the Commission made binding a commitment to withdraw it permanently from the European Union and not to launch anything that would circumvent the withdrawal. It was the first case closed under the Digital Services Act, 105 days after opening, and the first time the Commission accepted commitments from a designated platform.",
        "example_india": "Indian applications pay users in coins, scratch cards and referral credit for time spent and for invitations, across payments, short video and shopping. The 2023 guidelines name thirteen patterns and none of them is paying a user to keep using something.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size anywhere. The Commission did not require one before acting, which is the point of the instrument it used: the obligation was on the platform to produce the assessment, not on the regulator to produce the evidence.",
            "source": "European Commission decision of 5 August 2024 making TikTok's commitments binding"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by paying one arm in points for time spent and recording session length against a control. Straightforward, and unbuilt.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "banned", "ref": "Regulation (EU) 2022/2065 Articles 34 and 35. The commitments made binding on 5 August 2024 prohibit the programme and any circumvention of its withdrawal."},
            "uk": {"status": "legal", "ref": "The Online Safety Act 2023 addresses content and the protection of children, not reward schemes."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2024,
        "note": "Banned across the European Union, for one company, by binding commitment, with no fine, no litigation and no finding of deception, 105 days after proceedings opened. It remains lawful everywhere else, including in the United Kingdom, whose Online Safety Act was passed the previous year and regulates what is shown rather than what is paid for.",
        "law_family": "consumer"
    },
    {
        "id": "single-item-feed",
        "name": "Single item feed",
        "layer": "interface",
        "year": 2016,
        "year_confidence": "documented",
        "mechanism": "The set is never shown. One item is selected and presented, so there is no comparison to make and no list to finish, only continue or stop.",
        "how": "The screen holds exactly one thing, full width, with no page number and no edges. The next thing is chosen by the system out of everything available, using what the user did in the last few seconds. Infinite scroll removed the end of the page. This removes the page.",
        "ancestor": "stopping-cue-removal",
        "ancestor_note": "Stopping cue removal takes away the bottom of the list. This takes away the list. A scrolling feed still shows a set the reader is moving through; a one item feed shows a decision that has already been taken for them.",
        "origin": "Douyin in China from 2016 and TikTok internationally from 2017, where the default view was a single full screen video chosen by the recommender rather than a feed of accounts the user had followed.",
        "example_global": "The European Commission opened formal proceedings on 19 February 2024 into systemic risks including rabbit hole effects produced by the recommender system, age verification and the protection of minors. Those proceedings are still open. A finding of breach carries exposure of up to 6 per cent of worldwide annual turnover.",
        "example_india": "TikTok has been blocked in India since 29 June 2020 under section 69A of the Information Technology Act 2000, in an order covering 59 applications, on grounds of sovereignty and data security. The design was not the reason. Indian short video applications adopted the same single item feed immediately afterwards and none has been examined.",
        "potency": {
            "status": "untested",
            "summary": "No published controlled comparison between a single item feed and a scrolling list. The nearest controlled work measures interface features in trading applications, which is a different setting and a different population.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by presenting identical content once as a chosen single item and once as a scrollable list, and recording session length and later recall. Not built.",
        "law": {
            "india": {"status": "banned", "ref": "Section 69A of the Information Technology Act 2000, blocking order of 29 June 2020, on grounds unrelated to design."},
            "eu": {"status": "restricted", "ref": "Regulation (EU) 2022/2065 Articles 34, 35 and 38. Article 38 requires at least one recommender option not based on profiling. Formal proceedings opened 19 February 2024."},
            "uk": {"status": "restricted", "ref": "Online Safety Act 2023, duties relating to content harmful to children."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2022,
        "note": "India is the only one of the four jurisdictions to have removed it completely, and it did so for reasons that had nothing to do with what it does to attention. Every Indian application that filled the gap uses the same feed, and none has been looked at.",
        "law_family": "consumer"
    },
    {
        "id": "gamified-discount",
        "name": "Gamified discount",
        "layer": "interface",
        "year": 2018,
        "year_confidence": "approximate",
        "mechanism": "The price is won rather than offered. A discount obtained by playing feels like property, and walking away without spending it feels like losing something already owned.",
        "how": "A wheel is spun, a prize is claimed, a coupon drops into the basket with a countdown on it. The discounted figure may simply be the ordinary price. What has changed is that the buyer did something to obtain it, so abandoning the basket now costs them a win rather than nothing.",
        "ancestor": "variable-reward",
        "ancestor_note": "A variable reward keeps a user inside a product by making the next outcome uncertain. This puts the same schedule in front of the price, so the thing being won is the transaction itself.",
        "origin": "Chinese group buying marketplaces in the late 2010s, where wheels, claimed prizes and expiring basket coupons became standard furniture on a product page, and their international versions from 2022.",
        "example_global": "The Consumer Protection Cooperation Network's preliminary findings indicate that Temu engages in fake discounts, misleading reviews and gamification of shopping. A separate strand of the Commission's Digital Services Act investigation, still open, covers the use of addictive design features and the transparency of recommender systems.",
        "example_india": "The 2023 guidelines name thirteen patterns, including false urgency and drip pricing, and none of them is a discount won by playing. Indian quick commerce and payment applications put scratch cards and spin wheels on the same screens as a price.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size comparing a flat discount with the identical discount presented as a prize.",
            "source": "No source exists"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by offering the same price as a flat discount in one arm and as a spun prize in the other, and recording completion and basket size. One screen, and among the strongest unbuilt candidates in the catalogue.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Regulation (EU) 2022/2065 Article 25, which prohibits interfaces that deceive or manipulate, together with the Consumer Protection Cooperation Network's ongoing action."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024 Part 4."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": 2022,
        "note": "Four years from the mechanic becoming standard to a rule that could reach it, which is fast by the standards of this catalogue. What the rule reaches is the interface being manipulative, which is a judgement rather than a description, and no regulator has yet had to say what makes a wheel manipulative and a coupon not.",
        "law_family": "consumer"
    },
    {
        "id": "category-escape",
        "name": "Category escape",
        "layer": "structure",
        "year": 2007,
        "year_confidence": "approximate",
        "mechanism": "The product is built to fall outside the definition that would regulate it. The behaviour is unchanged and the category is not.",
        "how": "An existing rule names a product. A new product is designed to do the same job without meeting the definition: not a cigarette, not a security, not a taxi, not a bank. Everything the rule prohibited becomes lawfully available again, until somebody writes a new definition.",
        "ancestor": "descriptor-softening",
        "ancestor_note": "Descriptor softening changes the word attached to a product so the buyer reads it differently. This changes the product so the rule does not read it at all. One works on the customer, the other on the definition.",
        "origin": "Electronic cigarettes reaching western markets from around 2007, which sat outside American tobacco advertising restrictions because those restrictions named cigarettes.",
        "example_global": "The Master Settlement Agreement of 1998 prohibited cartoons, billboards, transit advertising, brand merchandise, sponsorship and free samples, for cigarettes. All of them were lawfully available to a product that was not one. The multistate settlement of 6 September 2022 restored the same list, clause by clause, for one company, by agreement.",
        "example_india": "India answered by removing the category. The Prohibition of Electronic Cigarettes Act 2019 bars production, manufacture, import, export, transport, sale, distribution, storage and advertisement outright, three years before the American settlement put the advertising rules back one clause at a time.",
        "potency": {
            "status": "untested",
            "summary": "There is no effect size, because the method does not act on a buyer. What it changes is which rules exist at the moment of sale. The measurable quantity is the gap, and here it was twenty four years.",
            "source": "Master Settlement Agreement 1998; multistate settlement with Juul Labs, 6 September 2022"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable. The variable is a statutory definition.",
        "law": {
            "india": {"status": "banned", "ref": "Prohibition of Electronic Cigarettes Act 2019, which bans the category outright."},
            "eu": {"status": "restricted", "ref": "Directive 2014/40/EU Article 20, which brought electronic cigarettes inside the tobacco products framework."},
            "uk": {"status": "restricted", "ref": "Tobacco and Related Products Regulations 2016, with further measures in progress."},
            "us": {"status": "restricted", "ref": "Food and Drug Administration deeming rule of 2016, bringing electronic cigarettes under the Family Smoking Prevention and Tobacco Control Act 2009."}
        },
        "first_named": 2014,
        "note": "The gap is the whole finding. Nothing about the selling behaviour changed between 1998 and 2022. What changed was whether the product met a definition, and for most of those years it did not. A rule that names a product can always be answered by making something that is not that product, and the only jurisdiction here that closed the answer rather than chasing it is India, which banned the category.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "tiktok",
        "name": "TikTok",
        "sector": "Short video",
        "reach": "Designated a very large online platform under the Digital Services Act, a status applying to services with more than 45 million monthly users in the European Union. Blocked in India since June 2020.",
        "founded": 2016,
        "why_here": "The strongest counter-example in the catalogue. A regulator reached a design feature that made no claim, hid no fee and deceived nobody, and had it permanently withdrawn from twenty seven countries in 105 days. If the argument of this project were that design is simply beyond reach, this file would end it.",
        "layers": {
            "brand": "No brand in the usual sense. The product is other people's videos and the company's name appears as a watermark.",
            "language": "For You. Two words that assign authorship of the selection to the person who did not make it.",
            "pricing": "Free, and in the Lite version the direction of payment reversed: the user earned points for watching.",
            "structure": "One video at a time, selected rather than chosen, with no set to compare it against and no list to reach the end of.",
            "interface": "A full screen with no edges and no page number. The only two actions are continue and stop, and stopping requires a decision that nothing on screen ever prompts.",
            "story": "Participation. Every viewer is a possible maker, which turns an audience into a supply chain."
        },
        "findings": [
            {
                "tactic": "reward-for-attention",
                "grade": "regulator",
                "evidence": "TikTok Lite launched in France and Spain in April 2024 with a Task and Reward programme paying points for watching videos, liking content, following creators and inviting friends. The Commission requested the risk assessment on 17 April with a 24 hour deadline and none was provided. Formal proceedings opened on 22 April with notice of an intention to suspend the programme, TikTok suspended it voluntarily on 24 April, and on 5 August 2024 the Commission made binding a commitment to withdraw it from the European Union permanently and not to launch any programme circumventing that withdrawal.",
                "source": "European Commission, decision of 5 August 2024 under Regulation (EU) 2022/2065."
            },
            {
                "tactic": "reward-for-attention",
                "grade": "regulator",
                "evidence": "The ground was not deception. The Commission's objection was that the programme had launched without a prior diligent assessment of the risks it entailed, particularly the addictive effect of the rewards, and without effective mitigating measures. Margrethe Vestager said design features with addictive effects put the wellbeing of users at risk and that the decision sent a clear message to the entire social media industry. The programme was open only to users over 18, and the Commission noted that TikTok lacks effective age verification.",
                "source": "European Commission press release and statement, 5 August 2024."
            },
            {
                "tactic": "single-item-feed",
                "grade": "regulator",
                "evidence": "A separate set of formal proceedings, opened on 19 February 2024 and still running, covers systemic risks arising from the recommender system including rabbit hole effects, age verification and the protection of minors. A finding of breach carries exposure of up to 6 per cent of worldwide annual turnover.",
                "source": "European Commission, formal proceedings opened 19 February 2024."
            },
            {
                "tactic": "single-item-feed",
                "grade": "regulator",
                "evidence": "India removed the product entirely. A blocking order under section 69A of the Information Technology Act 2000, dated 29 June 2020 and covering 59 applications, took it off Indian networks on grounds of sovereignty and data security. No Indian authority has examined what the feed does to attention, and the Indian applications that replaced it use the same design.",
                "source": "Ministry of Electronics and Information Technology, blocking order of 29 June 2020."
            },
            {
                "tactic": "stopping-cue-removal",
                "grade": "regulator",
                "evidence": "The same February 2024 proceedings cover the absence of effective measures against behavioural addiction, which in this product means the absence of any natural end point: no page, no list and no bottom of the feed.",
                "source": "European Commission, formal proceedings opened 19 February 2024."
            }
        ],
        "cost": {
            "headline": "No money at all, and a feature removed from a continent",
            "detail": "No fine was imposed and no finding of deception was made. What happened instead was that a feature launched in two member states in April 2024 was permanently withdrawn from all twenty seven by August, under commitments that are legally binding and whose breach would itself be a breach of the Digital Services Act. The February 2024 proceedings on the recommender system remain open, with exposure of up to 6 per cent of worldwide turnover."
        },
        "reading": "This file forces the project's own argument to become more precise, which is the most useful thing a file can do. The thesis as it stood was that regulators reach the transaction and stop at the design. Here a regulator reached a design feature directly, in 105 days, and killed it across a continent. The mechanism it used is the part worth understanding, because it is not a prohibition. The Digital Services Act nowhere says that a rewards programme is unlawful. It says a designated platform must assess the systemic risks of a feature before launching it, and must mitigate what it finds. TikTok was asked for the assessment and could not produce one. The feature died because the measurement did not exist. Now put that beside the only two other instruments in these thirty nine files that have reached a design decision rather than a form of words. Section 140A of the Consumer Credit Act 1974 asks whether a relationship was unfair and names no practice at all. The Financial Conduct Authority's Consumer Duty requires a firm to test whether its own interface leaves customers able to decide properly. The Digital Services Act requires a platform to assess a feature's risk before it ships. All three oblige somebody to look, rather than obliging somebody to say. That is the family, and it is the correct statement of what this catalogue has found: rules that require disclosure reach wording, rules that require measurement reach design. It is also, precisely, what the product of this project is for. The speed matters too. A hundred and five days from opening to permanent withdrawal, with no fine, no litigation and no finding of deception. Set that against the Amazon cancellation flow, which ran from 2017 and settled in September 2025, the Match messages, which stopped in 2018 and were resolved in 2025, and the Adobe plan, which ran from 2012 to 2026. And then India, where none of this applies, because the product has been unavailable since June 2020 for reasons that had nothing to do with any of it."
    },
    {
        "id": "temu",
        "name": "Temu",
        "sector": "Online marketplace",
        "reach": "Designated a very large online platform under the Digital Services Act in May 2024, four months before the first compliance deadline.",
        "founded": 2022,
        "why_here": "The first company fined under the Digital Services Act for a failure of assessment rather than a failure of behaviour. What it paid for was not selling any particular thing. It was for not having looked properly.",
        "layers": {
            "brand": "Price as the only claim. Nothing is said about who made anything, and no maker is named.",
            "language": "A slogan about spending like somebody far richer, protected by exactly the doctrine that protects giving you wings.",
            "pricing": "A struck through figure on every item and a running basket discount that moves while the basket is open.",
            "structure": "A marketplace of traders the buyer cannot identify, with the platform positioned as neither the seller nor the maker.",
            "interface": "Wheels, timers, claimed prizes and a coupon that expires in the cart. The discount is won rather than offered.",
            "story": "Abundance. The feed does not end and neither does the sale."
        },
        "findings": [
            {
                "tactic": "gamified-discount",
                "grade": "regulator",
                "evidence": "A Consumer Protection Cooperation Network action running alongside the Commission's own investigation produced preliminary findings that the platform engages in fake discounts, misleading reviews and gamification of shopping. The Digital Services Act prohibits manipulative interface design in Article 25.",
                "source": "Consumer Protection Cooperation Network preliminary findings, 2024 to 2025."
            },
            {
                "tactic": "gamified-discount",
                "grade": "regulator",
                "evidence": "The Commission fined Temu 200 million euros on 28 May 2026, concluding a nineteen month investigation and confirming preliminary findings of 28 July 2025 that the company had breached Article 34 by failing to assess the systemic risks arising on its marketplace. The October 2024 assessment was found inaccurate and to have relied on general industry information rather than on anything specific to its own platform. That is the same obligation under which addictive design features are assessed, and the strand covering them remains open.",
                "source": "European Commission decision of 28 May 2026; preliminary findings of 28 July 2025."
            },
            {
                "tactic": "gamified-discount",
                "grade": "regulator",
                "evidence": "Open strands of the investigation cover the effectiveness of mitigation measures, the use of addictive design features, the transparency of the recommender system and access to data for researchers. Commissioner Henna Virkkunen said the company was far from assessing risks for its users at the standards the Act requires.",
                "source": "European Commission statements, July 2025."
            },
            {
                "tactic": "strikethrough-anchor",
                "grade": "regulator",
                "evidence": "Fake discounts are among the practices named in the parallel consumer protection action. The European reference price rule, requiring a prior price to be the lowest applied in the previous thirty days, has been in force since 28 May 2022 and applies to every item on the platform.",
                "source": "Consumer Protection Cooperation Network findings; Directive 2019/2161 price indication rules."
            },
            {
                "tactic": "ranking-for-payment",
                "grade": "regulator",
                "evidence": "The transparency of the recommendation system is one of the four strands still under investigation. The obligation under the Act is to explain the main parameters, which is the same remedy taken from hotel booking sites in 2019 and written into Indian e-commerce rules in 2020.",
                "source": "European Commission, Digital Services Act proceedings, October 2024 onwards."
            }
        ],
        "cost": {
            "headline": "200 million euros, for an inadequate assessment",
            "detail": "The fine of 28 May 2026 concluded a nineteen month investigation opened in October 2024, and rested on Article 34 of the Digital Services Act. Exposure under the Act runs to 6 per cent of worldwide annual turnover. The company said the decision rested on its first assessment under the Act and did not reflect the current state of its systems. The strands covering addictive design, mitigation measures and recommender transparency are still open."
        },
        "reading": "Set this file against TikTok and the pair tells you what the assessment duty actually does. Both were reached under the same article of the same regulation, and both were asked the same question: show the assessment you made before you did this. TikTok could not, withdrew the feature within days, and the case closed in 105 days with no fine. Temu produced an assessment the Commission found inaccurate and built on general industry information rather than its own marketplace, argued the point for nineteen months, and paid 200 million euros. The obligation is identical and the two outcomes bracket what it is worth. Second, and less comfortable, is the order in which the strands moved. The investigation opened in October 2024 with four lines of inquiry: illegal products, mitigation measures, addictive design features and recommender transparency. The one that produced a fine inside two years is the one about physical objects that can hurt somebody, found by a mystery shopping exercise that bought baby toys and small electronics. The design strand, which is the subject of this catalogue, is still open. Even inside a single investigation, under a single article, with one regulator and one company, the harm that can be picked up and weighed moved first. That is the thesis in miniature, and it survives the TikTok counter-example rather than being contradicted by it."
    },
    {
        "id": "juul",
        "name": "Juul Labs",
        "sector": "Electronic cigarettes",
        "reach": "The dominant American vaping brand at its peak, with Altria holding a 35 per cent stake. Settlements reached with 37 states and Puerto Rico.",
        "founded": 2015,
        "why_here": "The 2022 settlement reads like the tobacco Master Settlement Agreement of 1998, re-enacted twenty four years later for a product that had been built to sit outside it. It is the clearest case in the catalogue of a rule that regulates a category rather than a behaviour.",
        "layers": {
            "brand": "Technology rather than tobacco. The object looked like a memory stick and charged from a laptop.",
            "language": "Vapour. A word chosen so that nothing in the sentence is a thing that burns.",
            "pricing": "A device bought once and pods bought indefinitely.",
            "structure": "Nicotine salts, which allow a high concentration to be inhaled without the harshness that would normally stop a beginner.",
            "interface": "A pod that clicks in and gives no reading of how much has been used, so there is no unit and no stopping point.",
            "story": "Switching. The product was positioned as the end of something rather than the beginning of it."
        },
        "findings": [
            {
                "tactic": "category-escape",
                "grade": "court",
                "evidence": "The multistate settlement of 6 September 2022, worth 438.5 million dollars across 34 states and territories, bars youth marketing, cartoons, depicting anyone under 35, paid product placement, brand merchandise, sponsorship and naming rights, billboards, public transport advertising, paid influencers, free samples, and social media advertising other than testimonials by people over 35 carrying no health claims. Advertising is permitted only where at least 85 per cent of the audience is adult. Nearly every clause restates a restriction that had applied to cigarettes since 1998.",
                "source": "Multistate settlement with Juul Labs, 6 September 2022, led by Connecticut and Oregon."
            },
            {
                "tactic": "dependence-by-design",
                "grade": "regulator",
                "evidence": "The Connecticut attorney general's statement said the company relentlessly marketed to underage youth, manipulated the chemical composition of the product to be palatable to inexperienced users, used an inadequate age verification process and misled consumers about nicotine content and addictiveness. Sixteen years earlier a federal court found that every aspect of a cigarette is precisely tailored to deliver an addictive dose. The same finding, a different product, and this time settled without admission.",
                "source": "Statement of the Connecticut Attorney General, 6 September 2022; United States v Philip Morris USA Inc, 449 F. Supp. 2d 1 (D.D.C. 2006)."
            },
            {
                "tactic": "idealised-imagery",
                "grade": "regulator",
                "evidence": "The Texas attorney general's account of the multistate investigation was that the company became dominant by wilfully running an advertising campaign that appealed to youth, for a product that was both illegal for them to buy and unhealthy for them to use.",
                "source": "Statement of the Texas Attorney General, September 2022."
            },
            {
                "tactic": "category-escape",
                "grade": "court",
                "evidence": "A separate settlement of 1.7 billion dollars in December 2022 resolved more than 5,000 actions brought by school districts, local governments and individuals in multidistrict litigation in Northern California, on the claim that the products were more addictive than advertised. Around 10,000 plaintiffs were covered. The company denied targeting minors and admitted no wrongdoing. Florida separately recovered 79 million dollars.",
                "source": "In re Juul Labs Marketing, Sales Practices and Products Liability Litigation, Northern District of California, December 2022."
            },
            {
                "tactic": "category-escape",
                "grade": "regulator",
                "evidence": "The Food and Drug Administration issued marketing denial orders in June 2022 requiring the company to stop selling in the United States. The Court of Appeals for the District of Columbia Circuit temporarily blocked them, the agency then placed its own decision on hold pending further review, and the orders were not rescinded. The products stayed on sale throughout.",
                "source": "Food and Drug Administration marketing denial orders, June 2022; D.C. Circuit stay."
            }
        ],
        "cost": {
            "headline": "Around 2.2 billion dollars, and the rules that already existed",
            "detail": "Four hundred and thirty eight and a half million dollars to 34 states and territories in September 2022, 1.7 billion to settle more than 5,000 private actions in December 2022, and 79 million to Florida separately. Settlements were reached with 37 states and Puerto Rico. The company said the settlement terms were aligned with business practices it had begun implementing after a company wide reset in the autumn of 2019, three years before the agreement."
        },
        "reading": "Read the settlement as a list and it stops being a settlement. No cartoons. No billboards. No transit advertising. No brand merchandise. No sponsorship or naming rights. No free samples. Every one of those was prohibited for cigarettes by the Master Settlement Agreement in November 1998. Every one of them was lawfully available to this company, because it did not sell cigarettes. In September 2022 a group of states put the same list back, clause by clause, for one firm, by agreement rather than by statute, twenty four years after the first version. Nothing about the behaviour needed to change across those twenty four years. What changed was whether the product met a definition, and for most of that period it did not. That is the method this file is here to name, and it is a method rather than an accident: a rule that names a product can always be answered by building something that is not that product. The second half is the chemistry, and it is the sharpest cross reference in the catalogue. In 2006 a federal judge found after a trial running to 1,683 pages that every aspect of a cigarette is precisely tailored to deliver an addictive dose. In 2022 a state attorney general said this company manipulated the chemical composition of its product to be palatable to inexperienced users. Same finding, sixteen years apart, two products, and the second one was settled with no admission of anything. Only one jurisdiction answered the method rather than chasing it. India prohibited the entire category in 2019, before any of the American settlements, banning production, import, sale, storage and advertisement in a single statute. Whatever else that is, it is the only response in these forty one files that does not require a regulator to redraft a definition every time somebody invents a new object."
    },
]

add(TACTICS, COMPANIES)
