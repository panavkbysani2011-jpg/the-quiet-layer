#!/usr/bin/env python3
"""Companies 60 and 61: HP, Shein."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "consumable-lock",
        "name": "Consumable lock",
        "layer": "structure",
        "year": 1984,
        "year_confidence": "approximate",
        "mechanism": "The device is sold at or below cost and the thing it consumes is made technically exclusive. The real price is paid monthly for years, and cannot be shopped.",
        "how": "Hardware is priced to be bought. The cartridge, pod or refill carries a chip the device checks before it will work. The check can be tightened by a firmware update at any point after the device is in the house, and the owner discovers this when a cheaper cartridge stops working.",
        "ancestor": "planned-obsolescence",
        "ancestor_note": "Planned obsolescence shortens the life of the object so a replacement has to be bought. This leaves the object working indefinitely and makes the thing it consumes exclusive, so the replacement is bought every month instead of every few years.",
        "origin": "Inkjet printing from the middle of the 1980s. The chief executive of the largest manufacturer described the model plainly from a conference stage in 2024: the company loses money on the hardware and makes money on the supplies, and is investing in the customer every time a printer is sold.",
        "example_global": "HP's Dynamic Security caused printers to reject third party cartridges carrying non HP chips, displaying an error message stating that the cartridge was damaged or missing. A class action in the Northern District of California settled for a 1.5 million dollar fund with final judgment on 25 April 2019, and a prohibition on reinstating the feature in the printers at issue. The Italian competition authority fined the company 10 million euros on 17 November 2020, the maximum available to it. A further settlement with European consumer organisations in September 2022 created a fund of up to 1.35 million dollars for owners in four countries, with no admission of fault.",
        "example_india": "Cartridge locking works the same way here and no Indian instrument addresses it. The Consumer Protection Act 2019 would reach a false error message as a misrepresentation. Nothing addresses a device that checks who manufactured its consumable.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what the lock does to total spending across the life of a device. The company's own description of the model is the clearest evidence available and is a statement of intent rather than a measurement.",
            "source": "In re HP Printer Firmware Update Litigation, 5:16-cv-05820, Northern District of California; Autorita Garante della Concorrenza e del Mercato decision, 17 November 2020"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable on one screen by pricing the same device with open and with locked consumables and recording the choice, which measures whether buyers price the lock at all.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "restricted", "ref": "Directive (EU) 2024/1799 prohibits manufacturers from using hardware or software techniques to impede independent repair. It addresses repair rather than consumables."},
            "uk": {"status": "legal", "ref": None},
            "us": {"status": "restricted", "ref": "The 2019 class settlement prohibits reinstating the feature on the printer models at issue and nothing beyond them."}
        },
        "first_named": 2024,
        "note": "Forty years from the business model to the first instrument that comes close, and that instrument is about repair rather than consumables. The model itself is not the finding here, because it is openly described by the people running it. The finding is that the lock can be tightened by a software update after the device is already in somebody's house, and that the message shown when it bites told the owner their cartridge was broken.",
        "law_family": "consumer"
    },
    {
        "id": "unhonoured-choice",
        "name": "Unhonoured choice",
        "layer": "interface",
        "year": 2018,
        "year_confidence": "approximate",
        "mechanism": "The choice is offered, taken correctly and recorded, and the system does the other thing. Every other method in this catalogue acts on the decision. This one acts after it.",
        "how": "A preference is collected through an interface that looks compliant. The setting is stored and displayed back. The behaviour does not change, or changes and reverts, or was already irrelevant because the thing the question governs had happened before the question was asked.",
        "ancestor": "interface-interference",
        "ancestor_note": "Interface interference makes the choice hard to find and hard to take. This lets the buyer find it and take it, and then does not act on it, which is cheaper to build and far harder to notice.",
        "origin": "Consent banners after the General Data Protection Regulation became applicable in 2018, where the question was put while the trackers were already running.",
        "example_global": "France's data protection authority fined Shein's Irish subsidiary 150 million euros on 3 September 2025 under Article 82 of the French Data Protection Act. Advertising cookies were placed on devices immediately on arrival, before the banner appeared, and in some cases cookies were placed even after users had opted out. The regulator cited failures to inform, to respect user choices and to provide an adequate withdrawal mechanism, and set the penalty against roughly 12 million French visitors a month. Google was fined 325 million euros the same day on related grounds.",
        "example_india": "The Digital Personal Data Protection Act 2023 requires consent to be free, specific, informed, unconditional and unambiguous, given by a clear affirmative action, with a right to withdraw. No Indian authority has yet tested whether a recorded preference is acted on.",
        "potency": {
            "status": "untested",
            "summary": "No published effect size, and the mechanism is unusual in that measuring it is trivial. Set the preference and inspect what the machine stores. A regulator did exactly that in an inspection in August 2023.",
            "source": "Commission Nationale de l'Informatique et des Libertes, decision of 3 September 2025"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable directly and without participants, by taking the choice and then inspecting what the site actually stores. It is the cheapest measurement in the catalogue and the only one that needs no people at all.",
        "law": {
            "india": {"status": "restricted", "ref": "Digital Personal Data Protection Act 2023, consent and withdrawal requirements."},
            "eu": {"status": "banned", "ref": "Regulation 2016/679 Article 7 and the ePrivacy rules as transposed, applied by the French authority in September 2025."},
            "uk": {"status": "restricted", "ref": "Privacy and Electronic Communications Regulations 2003 and the UK General Data Protection Regulation."},
            "us": {"status": "restricted", "ref": "California requires businesses to honour opt out preference signals, enforced against a retailer in 2022."}
        },
        "first_named": 2009,
        "note": "The rule came first. Consent for cookies has been required in Europe since the 2009 amendment to the ePrivacy Directive, and the banner only became universal in 2018, which means the banner was built in answer to the rule and then, on the regulator's findings, did not do what it said. This is also the only method in the catalogue that can be measured without a single participant: set the preference, inspect the machine, compare. Every other visibility question in this project needs people.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "hp",
        "name": "HP",
        "sector": "Printing hardware",
        "reach": "Printers sold worldwide. The feature at issue was delivered by firmware update to machines already in people's homes and offices.",
        "founded": 1939,
        "why_here": "The business model is openly described by the people running it and nobody suggests it is improper. What drew enforcement was not the model but a software update that reached into devices already sold and told their owners a working cartridge was broken.",
        "layers": {
            "brand": "Reliability, attached to a device whose behaviour can be changed remotely after purchase.",
            "language": "Dynamic Security. A name for a lock, chosen from the vocabulary of protection.",
            "pricing": "Cheap hardware and expensive supplies. The chief executive said in 2024 that the company loses money on the hardware and makes money on the supplies.",
            "structure": "A chip in the cartridge and a check in the printer, with the check updatable over the internet at any time.",
            "interface": "An error message stating that the cartridge is damaged or missing, which is a statement about the cartridge rather than about the printer.",
            "story": "Protecting the quality of the printing experience, which is the reason given for a mechanism whose effect is to narrow who may sell the ink."
        },
        "findings": [
            {
                "tactic": "consumable-lock",
                "grade": "court",
                "evidence": "A consolidated class action in the Northern District of California alleged that a firmware update was written and transmitted for the purpose of disabling third party cartridges, and that the resulting error message falsely told owners the cartridge was damaged or missing. The settlement, finally approved on 25 April 2019, created a cash fund of 1.5 million dollars and prohibited the company from reinstalling or reactivating the feature in the printers at issue.",
                "source": "In re HP Printer Firmware Update Litigation, No. 5:16-cv-05820-EJD-SVK, Northern District of California, final judgment 25 April 2019."
            },
            {
                "tactic": "consumable-lock",
                "grade": "regulator",
                "evidence": "The Italian competition authority concluded on 17 November 2020 that the company was liable on equivalent charges and imposed a fine of 10 million euros, the maximum available to it, together with a warning.",
                "source": "Autorita Garante della Concorrenza e del Mercato, decision of 17 November 2020."
            },
            {
                "tactic": "consumable-lock",
                "grade": "documented",
                "evidence": "A settlement with European consumer organisations on 7 September 2022 established a fund of up to 1.35 million dollars for owners of listed printer models in Belgium, Italy, Spain and Portugal who had the feature enabled between 1 September 2016 and 17 November 2020. The agreement records that it is not an acknowledgement of fault by the company or of groundlessness by the consumer bodies.",
                "source": "Euroconsumers and HP settlement, 7 September 2022."
            },
            {
                "tactic": "consumable-lock",
                "grade": "documented",
                "evidence": "The model is stated publicly. At a conference in 2024 the chief executive said the company loses money on the hardware and makes money on the supplies, and that it is investing in the customer every time a printer is sold. A European Commission report in 2023 warned that such practices could breach consumer rights, and the right to repair directive adopted in 2024 prohibits using hardware or software techniques to impede independent repair.",
                "source": "Chief executive remarks, World Economic Forum, 2024; European Commission report, 2023; Directive (EU) 2024/1799."
            }
        ],
        "cost": {
            "headline": "10 million euros in Italy, and under 3 million dollars across two settlement funds",
            "detail": "A 1.5 million dollar fund in the United States with final judgment in April 2019, a fine of 10 million euros in Italy in November 2020 at the statutory maximum, and a fund of up to 1.35 million dollars across four European countries in September 2022 with no admission of fault. The European Commission had closed a competition inquiry in November 2016 after the company published an optional firmware update removing the feature and third party manufacturers adapted their own chips."
        },
        "reading": "Separate the two things in this file, because only one of them was ever in trouble. The business model is cheap hardware and expensive supplies, it is stated openly by the chief executive from a stage at Davos, and no regulator in any of the four jurisdictions has suggested that selling a device below cost and making the margin on the refill is improper. It is not hidden, it is not denied and it has been in plain sight for forty years. What drew the enforcement was narrower and far more interesting: a software update, sent to devices already in people's homes, that changed what the device would accept, and an error message telling the owner that a perfectly good cartridge was damaged. The first is a pricing structure. The second is a statement about a physical object that was not true, delivered by a machine the owner already owned. Regulators reached the second and left the first alone, which is the same division that runs through the whole catalogue. Note the sizes. Ten million euros in Italy was the statutory maximum, which means the rule ran out before the conduct did. The two consumer funds together come to under three million dollars across five countries and several years of printers. And note what the European Commission accepted in 2016: the company had apologised, published an optional update removing the feature, and the third party manufacturers had redesigned their chips to get around it. The market solved the compatibility problem faster than any regulator did, and the feature came back anyway."
    },
    {
        "id": "shein",
        "name": "Shein",
        "sector": "Ultra fast fashion",
        "reach": "Around 12 million visitors a month in France alone. Reported sales of 23 billion dollars in 2022.",
        "founded": 2008,
        "why_here": "One regulator counted the discounts. Fifty seven per cent of the promotions it examined showed no actual reduction and eleven per cent were price increases. That is the first time in this catalogue that anybody has put a percentage on a struck through price.",
        "layers": {
            "brand": "Price, and nothing else. There is no origin story, no maker and no heritage to examine.",
            "language": "Environmental claims the company could not substantiate when asked, attached to a business built on volume.",
            "pricing": "A struck through figure on almost everything, against a prior price that in most of the sampled cases did not exist.",
            "structure": "A range so large and so fast moving that an individual item accumulates almost no price history, which is the only record a reference price rule can be checked against.",
            "interface": "A consent banner that collected a choice, and trackers that ran regardless of it.",
            "story": "Newness. The catalogue is the product, and nothing in it is expected to be there next month."
        },
        "findings": [
            {
                "tactic": "strikethrough-anchor",
                "grade": "regulator",
                "evidence": "The French consumer authority fined the company 40 million euros on 3 July 2025 for deceptive pricing and unsubstantiated environmental claims, accepted through a settlement approved by the Paris public prosecutor. Its investigation found that 57 per cent of the promotions examined showed no actual discount and that 11 per cent represented a price increase.",
                "source": "Direction generale de la concurrence, de la consommation et de la repression des fraudes, settlement of 3 July 2025."
            },
            {
                "tactic": "unhonoured-choice",
                "grade": "regulator",
                "evidence": "France's data protection authority fined the company's Irish subsidiary 150 million euros on 3 September 2025. Advertising cookies were placed on devices immediately on arrival, before the banner was shown, and in some cases cookies were placed even after users had opted out. The regulator found failures to inform, to honour user choices and to provide an adequate way to withdraw consent, and set the penalty against roughly 12 million French visitors a month.",
                "source": "Commission Nationale de l'Informatique et des Libertes, decision of 3 September 2025."
            },
            {
                "tactic": "interface-interference",
                "grade": "regulator",
                "evidence": "The same decision found the consent banners non compliant in their construction, with the options presented unevenly. The authority noted that it had been publishing decisions on the same breach since 2020, so the requirements could not have been unknown, and that the company brought itself into compliance during the procedure.",
                "source": "Commission Nationale de l'Informatique et des Libertes, decision of 3 September 2025."
            },
            {
                "tactic": "unverifiable-virtue",
                "grade": "regulator",
                "evidence": "The July 2025 settlement also covered environmental claims the company could not substantiate, including statements about reducing greenhouse gas emissions. An Italian authority separately imposed a fine of about one million euros over environmental claims in August 2025, and a Californian settlement of 700,000 dollars over misleading promotions followed in the same month.",
                "source": "DGCCRF settlement, July 2025; Italian competition authority, August 2025; California settlement, August 2025."
            },
            {
                "tactic": "unhonoured-choice",
                "grade": "documented",
                "evidence": "The company firmly contests the privacy decision and has said it will appeal to the Conseil d'Etat and to the Court of Justice of the European Union, calling the fine totally disproportionate given its current compliance and corrective measures, and saying the severity appears motivated by political considerations rather than a fair application of the rules. It also said no warning was issued before the formal notice.",
                "source": "Company statement, 3 September 2025."
            }
        ],
        "cost": {
            "headline": "About 191 million euros in France in two months",
            "detail": "Forty million euros from the consumer authority on 3 July 2025 and 150 million from the data protection authority on 3 September 2025, plus about one million in Italy and 700,000 dollars in California. The consumer fine was settled with the prosecutor. The privacy fine is under appeal. France has also proposed legislation aimed at ephemeral fashion, including an advertising ban and an obligation to inform buyers of the environmental impact of a garment."
        },
        "reading": "The number that matters here is 57 per cent. A regulator took the promotions on a website and checked each one against the price history, and found that in more than half of them nothing had been discounted at all, and that in another eleven per cent the price had gone up. Everywhere else in this catalogue the struck through price is described, denounced, prohibited and occasionally enforced against, and nobody has ever said what proportion of them are real. One authority did the counting and the answer was that most of them are not. That is a measurement of exactly the kind this project exists to produce, and it took an inspection rather than an experiment. Second, the privacy decision contains something new. The problem was not only that the banner was built to steer the answer, which is the ordinary finding. It was that in some cases the cookies went on after the user had opted out. Every method in this catalogue works on a decision. This one works after the decision has been taken correctly, which makes the entire apparatus of choice architecture beside the point: there is no interface fix for a preference that is recorded and ignored. It is also, and this is worth noting for the project's own method, the one thing here that can be measured with no participants at all. Set the preference, look at what the machine stores, compare. Third, the structural point underneath both findings. A range this large and this fast turns over before a price history can accumulate, and a reference price rule can only be enforced against a history. The French authority got its 57 per cent by sampling, because sampling is the only method available when the catalogue changes faster than anybody can read it."
    },
]

add(TACTICS, COMPANIES)
