#!/usr/bin/env python3
"""Companies 29 to 31: Volkswagen, the funeral market, home and motor insurance renewal pricing."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "test-condition-detection",
        "name": "Test condition detection",
        "layer": "structure",
        "year": 1995,
        "year_confidence": "approximate",
        "mechanism": "The product behaves differently when it can tell it is being measured. The published figure is then true of the test and false of everything else.",
        "how": "Software watches for the signature of an inspection: a fixed drive cycle, a steering wheel that never turns, a pattern of pedal inputs. While those conditions hold, the product runs the way the rule requires. When they stop, it stops.",
        "ancestor": "doubt-manufacturing",
        "ancestor_note": "Doubt manufacturing attacks a measurement after it has been taken, by funding an argument about it. This passes the measurement instead, which removes the argument. One produces a controversy, the other produces a certificate.",
        "origin": "American emissions enforcement in the 1990s. General Motors settled a defeat device case over Cadillac engines in 1995, and in October 1998 seven heavy duty diesel engine makers entered consent decrees worth about a billion dollars over software that cut emissions controls outside the test cycle.",
        "example_global": "Volkswagen fitted around 11 million vehicles with software that recognised laboratory test conditions and ran the pollution controls only while the test was running. On the road the cars emitted nitrogen oxides at up to 40 times the American limit. The statement of facts in the 2017 guilty plea dates the cheating to 2006.",
        "example_india": "India moved to Bharat Stage VI standards in April 2020 and introduced real driving emissions requirements from April 2023, which test the vehicle outside the laboratory. No Indian defeat device case has been brought. Volkswagen was ordered by the National Green Tribunal in 2019 to deposit 500 crore rupees over the affected cars sold here.",
        "potency": {
            "status": "untested",
            "summary": "There is no effect size to report, because the method does not act on a buyer. It acts on the instrument. The measurable quantity is the gap between the test figure and the road figure, which here was up to forty times.",
            "source": "United States Environmental Protection Agency notice of violation, 18 September 2015"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable here, and it is the one entry that tests this project rather than the other way round. A participant who knows they are being watched is the human form of a product that knows the test has started.",
        "law": {
            "india": {"status": "banned", "ref": "Central Motor Vehicles Rules and the Bharat Stage VI standards, with real driving emissions testing from April 2023."},
            "eu": {"status": "banned", "ref": "Regulation (EC) 715/2007 Article 5(2), which prohibits defeat devices, with narrow exceptions."},
            "uk": {"status": "banned", "ref": "Retained Regulation (EC) 715/2007 and the Road Vehicles (Approval) Regulations."},
            "us": {"status": "banned", "ref": "Clean Air Act and the Environmental Protection Agency's defeat device rules, enforced in consent decrees with seven heavy duty engine makers in October 1998."}
        },
        "first_named": 1998,
        "note": "Banned in all four jurisdictions, with precedent and a nine figure penalty behind it eight years before Volkswagen began. A named prohibition that had already been enforced did not prevent eleven million vehicles. This is the strongest evidence in the catalogue against the idea that naming a practice is what stops it.",
        "law_family": "consumer"
    },
    {
        "id": "purchase-at-incapacity",
        "name": "Purchase at incapacity",
        "layer": "structure",
        "year": 1963,
        "year_confidence": "approximate",
        "mechanism": "The sale happens at the one moment when the buyer cannot compare, cannot postpone and cannot be seen to be economising.",
        "how": "The seller does not create the moment. It arranges to be present at it, through a hospital, a care home, a coroner, a breakdown, a hospital discharge. Everything the buyer would normally do, which is to look at three prices and sleep on it, is unavailable, and attempting it carries a social cost.",
        "ancestor": "proxy-purchase",
        "ancestor_note": "A proxy purchase makes the price a statement about the buyer's regard for somebody else. This adds the condition that the somebody else has just died, so there is no time to compare and no acceptable way to be seen comparing.",
        "origin": "Jessica Mitford's account of the American funeral industry in 1963 set out the structure in full: the sale conducted within hours of a death, by a firm already holding the body.",
        "example_global": "The Competition and Markets Authority found after a two year investigation that customer engagement was low because of the intrinsically challenging circumstances surrounding the purchase of a funeral, and that because customers are so insensitive to price, the lack of effective competition had produced higher prices than it would otherwise expect.",
        "example_india": "Hospital attached pharmacies, ambulance operators and cremation services occupy the same moment here. The Clinical Establishments Act 2010 applies in some states and requires rates to be displayed. There is no national rule about who may approach a family at the point of a death.",
        "potency": {
            "status": "observational",
            "summary": "A regulator's finding that buyers in this market are insensitive to price, and that prices rose accordingly. There is no control group, because there is no version of a bereavement in which the buyer has a week to shop.",
            "source": "Competition and Markets Authority, funerals market investigation, final report, 18 December 2020"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable, and should not be. The mechanism requires a participant in genuine distress.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "restricted", "ref": "Funerals Market Investigation Order 2021, which prohibits payments, gifts or exchanges of service with hospitals, hospices and care homes, and the solicitation of business through coroner and police contracts."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Funeral Rule, 16 CFR Part 453, in force since 1984, which requires price information to be given over the telephone and before any selection is made."}
        },
        "first_named": None,
        "note": "No rule in any of the four jurisdictions names the timing. The United Kingdom regulated the route by which the seller reaches the moment, by banning referral payments, and the United States regulated what must be said once the seller is there. Neither addresses the fact that the decision is being taken by somebody who cannot take it.",
        "law_family": "consumer"
    },
    {
        "id": "opaque-bundle",
        "name": "Opaque bundle",
        "layer": "pricing",
        "year": 1963,
        "year_confidence": "approximate",
        "mechanism": "The package is quoted as one figure and its parts are never priced, so there is nothing a buyer can decline without appearing to decline the whole thing.",
        "how": "Goods and services are sold together at a single price. No component carries its own number, so the buyer cannot tell which parts are cheap, which are expensive and which are optional. Removing anything requires asking what it costs, and asking is the part that is made uncomfortable.",
        "ancestor": "manufactured-ritual",
        "ancestor_note": "A manufactured ritual establishes what a proper occasion requires. The opaque bundle then prices the whole of that occasion as one object, so declining any part of it reads as declining the occasion.",
        "origin": "Documented in the American funeral trade by Jessica Mitford in 1963, which led the Federal Trade Commission to require itemised price lists in its Funeral Rule, in force from 1984.",
        "example_global": "The CMA's 2021 Order requires funeral directors to give a standardised price list before the customer commits, and crematorium operators to publish standard, unattended and reduced fee prices. The United States imposed the equivalent requirement in 1984, thirty seven years earlier.",
        "example_india": "Wedding, hospital and funeral packages are all quoted as single figures here. The Consumer Protection (E-Commerce) Rules 2020 require a total price with a break up for goods sold online, and nothing requires an itemised quotation for a service arranged in person.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what itemising a bundle does to total spend. The FTC has required it for forty two years in one industry and has not published a before and after.",
            "source": "Federal Trade Commission Funeral Rule, 16 CFR Part 453"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by quoting the same package once as a single figure and once as a priced list, and recording the total chosen. One screen, and a strong candidate for a third scenario.",
        "law": {
            "india": {"status": "legal", "ref": "The E-Commerce Rules 2020 require a total price with a break up for online sales and say nothing about services arranged in person."},
            "eu": {"status": "restricted", "ref": "Directive 2011/83/EU Article 5, which requires the main characteristics and the total price to be given before a contract is concluded."},
            "uk": {"status": "restricted", "ref": "Funerals Market Investigation Order 2021, standardised price disclosure."},
            "us": {"status": "restricted", "ref": "Federal Trade Commission Funeral Rule, 16 CFR Part 453, in force since 1984, requiring an itemised general price list."}
        },
        "first_named": 1984,
        "note": "One of the few entries where the same remedy exists in two jurisdictions with thirty seven years between them, and neither regulator has published what it changed. A rule that has been in force since 1984 in one country should by now have an answer attached to it.",
        "law_family": "consumer"
    },
    {
        "id": "inertia-pricing",
        "name": "Inertia pricing",
        "layer": "pricing",
        "year": 2000,
        "year_confidence": "approximate",
        "mechanism": "The price rises for the customer who does nothing, and the cheapest price in the market is reserved for somebody who has never been a customer.",
        "how": "Each renewal is quoted above the last, in steps small enough not to trigger a search. New business is sold below cost and funded by the people who stayed. Models estimate which customers are least likely to switch, and those customers are moved the furthest.",
        "ancestor": "penalty-fee-architecture",
        "ancestor_note": "A penalty fee charges for breaking a rule. This charges for keeping to the arrangement, which inverts it. The customer who does exactly what the contract contemplates is the one who pays most.",
        "origin": "United Kingdom general insurance from around 2000, where annual renewal and automatic payment made the step increase invisible.",
        "example_global": "The Financial Conduct Authority found that in 2018 six million loyal policyholders would have saved 1.2 billion pounds had they paid the average price for their actual risk. From 1 January 2022 insurers have been prohibited from quoting a renewing customer more than the equivalent new business price. The FCA estimated the rule would save consumers 4.2 billion pounds over ten years.",
        "example_india": "Indian motor insurance is renewed annually and third party premiums are set by the regulator, which removes the practice from that component. Health insurance renewal loading on age and claims is permitted and disclosed. No Indian rule addresses pricing the same customer higher for having stayed.",
        "potency": {
            "status": "contested",
            "summary": "The regulator's 1.2 billion pound figure for a single year is a measurement of the gap. The 4.2 billion pound saving is a forecast made before the rule took effect. After the ban, motor premiums rose about 40 per cent against 2022 and home premiums were projected 30 per cent higher, with claims inflation running at the same time and no published analysis separating the two.",
            "source": "Financial Conduct Authority general insurance pricing practices market study, September 2020, and policy statement, May 2021"
        },
        "visibility": None,
        "testable": False,
        "scenario": None,
        "testable_note": "Not testable in one session. The mechanism is a sequence of annual prices, and the thing being exploited is the year between them.",
        "law": {
            "india": {"status": "legal", "ref": None},
            "eu": {"status": "legal", "ref": None},
            "uk": {"status": "banned", "ref": "Financial Conduct Authority general insurance pricing practices rules, in force from 1 January 2022, requiring a renewal price no higher than the equivalent new business price."},
            "us": {"status": "legal", "ref": "State insurance regulation varies. A handful of states restrict price optimisation in rate filings. There is no federal rule."}
        },
        "first_named": 2021,
        "note": "The clearest design rule in the catalogue. Not a disclosure and not a warning: a prohibition on a pricing algorithm with a formula attached, applied to a whole market on one day. Whether it worked is still unknown, which is exactly why it is here.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "volkswagen",
        "name": "Volkswagen",
        "sector": "Motor vehicles",
        "reach": "Around 11 million vehicles worldwide were fitted with the software, including about 580,000 in the United States. At least 22 countries opened investigations.",
        "founded": 1937,
        "why_here": "A project about measuring persuasion has to look at the one company that built a product which could tell when it was being measured. Everything else in this catalogue concerns what a buyer can see. This concerns what an instrument can see, and what happens when the thing being tested knows the test has started.",
        "layers": {
            "brand": "German engineering. A national reputation standing in for an inspection the buyer has no way to carry out.",
            "language": "Clean diesel. Two words that put a measurable physical claim into the slot where the industry had previously put an unmeasurable one.",
            "pricing": "A premium paid for the environmental claim, by buyers choosing the more expensive option on principle.",
            "structure": "Software that recognised the conditions of a laboratory test, from a fixed drive cycle to a steering wheel that never turned, and ran the pollution controls only while those conditions held.",
            "interface": "A dashboard that reported nothing, because on the road there was nothing being reported.",
            "story": "Driving without the guilt. The product solved a moral problem rather than a transport one."
        },
        "findings": [
            {
                "tactic": "test-condition-detection",
                "grade": "court",
                "evidence": "Volkswagen pleaded guilty on 11 January 2017 to three criminal counts including conspiracy to defraud the United States and obstruction of justice, and agreed to 4.3 billion dollars in criminal and civil fines, of which 2.8 billion was the criminal fine, the largest ever imposed on a carmaker in the United States. The plea came with three years of probation, an independent compliance monitor, and a statement of facts dating the cheating to 2006. On the road the affected cars emitted nitrogen oxides at up to 40 times the American limit.",
                "source": "United States v Volkswagen AG, Eastern District of Michigan, plea agreement of 11 January 2017; EPA notice of violation, 18 September 2015."
            },
            {
                "tactic": "test-condition-detection",
                "grade": "documented",
                "evidence": "The discrepancy was found by accident. Researchers at West Virginia University, working with the International Council on Clean Transportation, measured the cars on the road in May 2014 expecting to confirm that European clean diesel technology worked. A company engineer admitted the defeat device to regulators on 3 September 2015, the EPA published its notice on 18 September, Volkswagen admitted the scale on 22 September, and Martin Winterkorn resigned the next day.",
                "source": "International Council on Clean Transportation and West Virginia University Center for Alternative Fuels, Engines and Emissions, 2014; EPA timeline, 2015."
            },
            {
                "tactic": "descriptor-softening",
                "grade": "regulator",
                "evidence": "The Federal Trade Commission brought a separate deceptive advertising case in March 2016 over the Clean Diesel campaign, which had sold the cars on low emissions and high mileage. Consumer redress for the advertising claims was folded into the civil settlement approved later that year.",
                "source": "Federal Trade Commission v Volkswagen Group of America, March 2016."
            },
            {
                "tactic": "test-condition-detection",
                "grade": "court",
                "evidence": "Liability spread well beyond the United States. Group litigation in England and Wales involving around 91,000 claimants settled for 193 million pounds. Germany's Federal Court of Justice held that manufacturers using unlawful emissions devices could be liable for between 5 and 15 per cent of a vehicle's purchase price. Rupert Stadler, the former chief executive of Audi, was convicted in June 2023.",
                "source": "Volkswagen NOx Emissions Group Litigation, England and Wales; German Federal Court of Justice, 2023; Munich Regional Court, June 2023."
            }
        ],
        "cost": {
            "headline": "More than 25 billion dollars in the United States alone",
            "detail": "A civil settlement of 14.7 billion dollars was agreed on 28 June 2016 and approved by Judge Charles Breyer in October 2016, providing up to 10.03 billion for buybacks and owner compensation and 4.7 billion for emissions offset and clean vehicle programmes. The criminal plea added 4.3 billion in January 2017. Total American costs exceeded 25 billion dollars and global costs exceeded 31 billion euros. Volkswagen stopped selling diesel vehicles in the United States in November 2016 and its share price fell by about a third in the weeks after the disclosure."
        },
        "reading": "Three things follow from a product that can see the test. First, the published measurement was not wrong. Every emissions figure Volkswagen reported was a true account of what the car did under those exact conditions. The number was accurate and meaningless, which is a harder problem than a lie, because an accurate number carries a certificate. Second, it was found by people trying to prove the opposite. West Virginia University and the International Council on Clean Transportation went to measure these cars on the road in order to show that European clean diesel worked and should be adopted more widely in America. The only reason anybody looked outside the laboratory is that somebody wanted a good result. Nobody was auditing. Third, and this is the part that should unsettle anyone who thinks the answer is better rules, defeat devices were already prohibited in every one of the four jurisdictions, and had already been enforced. Seven heavy duty engine makers signed consent decrees worth about a billion dollars in October 1998. Volkswagen began in 2006, eight years later, and fitted the software to eleven million vehicles. A named prohibition with precedent and a nine figure penalty behind it did not prevent any of it. This entry also tests the project rather than the other way round. The simulator records what a person does in a mock shop and then asks what they noticed. A participant who knows they are being observed is the human version of a car that knows the drive cycle has started, and the standard name for it is the Hawthorne effect. The defences built in are that behaviour is recorded before any explanation is given, and that the recognition question includes three methods that were never on the screen so that false alarms can be subtracted. Neither is a complete answer, and this file is the right place to say so."
    },
    {
        "id": "funerals",
        "name": "Dignity and Co-op Funeralcare",
        "sector": "Funeral services",
        "reach": "The two largest funeral providers in the United Kingdom. Dignity in its present form dates from 1994 and is the only listed company in the sector. The Co-operative has arranged funerals since the early twentieth century.",
        "founded": 1994,
        "why_here": "The Competition and Markets Authority spent more than two years on this market and concluded that the problem was not a shortage of information. It then imposed an information remedy, and wrote in its own report why it had to.",
        "layers": {
            "brand": "Local names kept on local shopfronts after the business was bought. The buyer believes they are using the firm that buried their grandparents, which is why the Order now requires the ultimate owner to be disclosed.",
            "language": "Attended and unattended, simple and traditional. Words describing a level of respect rather than a list of goods, so the cheaper option sounds like less care.",
            "pricing": "A package quoted as one figure. The CMA found customers so insensitive to price that competition had not held prices down.",
            "structure": "The seller arrives through a hospital, a care home, a coroner or the police, at the hour when the buyer is least able to compare anything.",
            "interface": "A room, a folder and a person waiting. No screen, no back button and no second visit.",
            "story": "What the deceased would have wanted. The only product specification in this catalogue that cannot be checked with the person who set it."
        },
        "findings": [
            {
                "tactic": "purchase-at-incapacity",
                "grade": "regulator",
                "evidence": "The CMA found low levels of customer engagement caused by the intrinsically challenging circumstances surrounding the purchase of a funeral, together with a lack of easily comparable information on price and quality. It stated that because customers are so insensitive to price, it is not surprising that the lack of effective competition has resulted in higher prices than it would expect.",
                "source": "Competition and Markets Authority, funerals market investigation, final report, 18 December 2020."
            },
            {
                "tactic": "purchase-at-incapacity",
                "grade": "regulator",
                "evidence": "The inquiry group considered price control and decided against it. Its stated view was that measures to improve the competitive process, while valuable, were unlikely to be sufficient, because the circumstances following a bereavement mean consumers have significant difficulty engaging with the purchase at all. It also recorded that the pandemic had prevented it from developing the pricing remedies it might otherwise have pursued.",
                "source": "Competition and Markets Authority, funerals market investigation, final report, 18 December 2020, and review of market outcomes, 27 January 2023."
            },
            {
                "tactic": "intermediary-targeting",
                "grade": "regulator",
                "evidence": "The Order prohibits any exchange of services with, or payment, benefit or gift to, hospitals, hospices, care homes or similar institutions, and prohibits soliciting business through coroner and police contracts. Funeral directors must also disclose any material interest in a price comparison website in the sector.",
                "source": "Funerals Market Investigation Order 2021."
            },
            {
                "tactic": "opaque-bundle",
                "grade": "regulator",
                "evidence": "Funeral directors must disclose a standardised price list in advance of any commitment, including whether a deposit is required, and crematorium operators must publish the price of a standard attended service, an unattended service and any reduced fee service. The United States imposed an equivalent itemised price list requirement in 1984.",
                "source": "Funerals Market Investigation Order 2021; Federal Trade Commission Funeral Rule, 16 CFR Part 453."
            },
            {
                "tactic": "unverifiable-virtue",
                "grade": "regulator",
                "evidence": "The CMA found a lack of visibility to customers of the quality of care given to the deceased, and recommended that government establish an inspection and registration regime for funeral directors. A recommendation is not a remedy, and none has been created.",
                "source": "Competition and Markets Authority, funerals market investigation, final report, 18 December 2020."
            }
        ],
        "cost": {
            "headline": "Nothing, from anybody",
            "detail": "No penalty, no fine and no undertaking from any company. The outcome of a two year market investigation was a legally binding Order requiring disclosure, implemented in June 2021, a prohibition on referral payments, and a recommendation to government that an inspection regime be created. Price controls were considered and dropped. The CMA's own review of outcomes in January 2023 found prices stable and said it was too early to draw a conclusion."
        },
        "reading": "The most useful sentence any regulator has written for this project is in this report, and it is an admission. The inquiry group said that improving the competitive process was unlikely to be sufficient, because people arranging a funeral have significant difficulty engaging with the purchase at all. That is a regulator stating that the remedy it was about to impose would probably not solve the problem it had just identified. It imposed it anyway, for a reason also recorded in the report: the alternative was price control, price control needed a stable market and a developed methodology, and the pandemic had taken both. So the remedy was the one that could be built, not the one that would work. That is not cynicism and it is not a failure of will. It is a structural fact about how regulation gets made, and this is the only file in the catalogue where it is written down by the regulator itself. Everything else in the entry follows from it. The Order requires prices to be disclosed, ownership to be disclosed, and referral payments to stop. Every one of those is addressed to a buyer who, by the regulator's own finding, is not in a position to use the information. The one remedy pointed at the actual mechanism, which is that the seller is standing in the room within hours of a death, is the prohibition on paying hospitals and care homes for referrals. That is a rule about how the seller gets there, and it is the right shape. The United States, meanwhile, required itemised funeral price lists in 1984 after Jessica Mitford's book, and the United Kingdom required them in 2021. Thirty seven years, the same remedy, and neither country has published what it changed."
    },
    {
        "id": "insurance-renewal",
        "name": "Home and motor insurance renewal pricing",
        "sector": "General insurance",
        "reach": "The whole of the United Kingdom home and motor insurance market. The second entry here that is a market rather than a company, because the practice was industry wide and the regulator named no single firm.",
        "founded": 2000,
        "why_here": "The best available test of whether banning a design works. A regulator identified a pricing practice, measured its cost, prohibited it outright instead of requiring a disclosure, published an expected saving, and then watched premiums rise by about 40 per cent.",
        "layers": {
            "brand": "Loyalty, used as a word in advertising by firms whose pricing models treated it as a predictor of how much more a customer would pay.",
            "language": "Renewal. A word for continuing that sounds like no decision at all.",
            "pricing": "The price rises every year for doing nothing, and the cheapest price in the market is reserved for somebody who has never been a customer.",
            "structure": "Automatic renewal, so the new price takes effect without any action by the person paying it.",
            "interface": "A letter or an email with a number in it, arriving at a moment the customer did not choose.",
            "story": "Nothing at all. This is one of very few entries with an empty story layer, which is worth recording: it is pure arithmetic, and it worked for twenty years."
        },
        "findings": [
            {
                "tactic": "inertia-pricing",
                "grade": "regulator",
                "evidence": "The FCA's market study found that in 2018 six million loyal policyholders would have saved 1.2 billion pounds between them had they paid the average price for their actual risk. Many firms raised prices for existing customers at each renewal.",
                "source": "Financial Conduct Authority, general insurance pricing practices market study, September 2020."
            },
            {
                "tactic": "personalised-pricing",
                "grade": "regulator",
                "evidence": "The FCA found that many firms offered below cost prices to attract new customers and used sophisticated processes to target their best deals at customers they judged unlikely to switch in future, who would therefore pay more. The estimate being made was not of willingness to pay but of propensity to leave.",
                "source": "Financial Conduct Authority, general insurance pricing practices market study, September 2020."
            },
            {
                "tactic": "inertia-pricing",
                "grade": "regulator",
                "evidence": "From 1 January 2022 insurers must offer a renewing customer a price no higher than the equivalent new business price for the same risk and sales channel, and may not offer new customers discounts or cash equivalent incentives at the expense of renewing ones. Rules on systems and controls, product governance and premium finance took effect from the end of September 2021. The FCA estimated the package would save consumers 4.2 billion pounds over ten years, revised up from an earlier 3.7 billion.",
                "source": "Financial Conduct Authority policy statement on general insurance pricing practices, May 2021."
            },
            {
                "tactic": "subscription-trap",
                "grade": "regulator",
                "evidence": "The same package required firms to give customers an easy way to stop a policy renewing automatically, on the same footing as the pricing rules and from the same date.",
                "source": "Financial Conduct Authority, general insurance pricing practices rules, in force 1 January 2022."
            },
            {
                "tactic": "inertia-pricing",
                "grade": "audit",
                "evidence": "After the ban, insurers brought new business quotes up to renewal levels. Motor premiums were running about 40 per cent above 2022 by mid 2023 and home premiums were projected about 30 per cent higher by the end of that year. Claims inflation was running hard over the same period and no published analysis separates the two effects. Retention rates rose. The FCA's chief executive indicated in February 2024 that the reforms would be evaluated.",
                "source": "Industry price indices, 2023; Financial Conduct Authority statements, February 2024."
            }
        ],
        "cost": {
            "headline": "No penalty, and a 4.2 billion pound figure that is a forecast",
            "detail": "No firm was fined. The FCA's published saving of 4.2 billion pounds over ten years was an estimate produced before the rules took effect and is still quoted as though it were a result. The measured figure in the file is the 1.2 billion pounds that six million policyholders overpaid in 2018 relative to the average price for their risk, which describes the problem rather than the remedy."
        },
        "reading": "This is the entry that stops the catalogue concluding too neatly, and it is here for that reason. Three points, in order of how uncomfortable they are. First, it is the clearest design rule in the collection. Not a disclosure, not a warning, not a list of named patterns: a prohibition on a pricing algorithm with a formula attached, applied to an entire market on a single day. If the argument running through this project is that rules reaching design work better than rules reaching sentences, this is the test case the argument asked for. Second, the number everybody quotes is a forecast. Four point two billion pounds over ten years was modelled before the rule existed. It is repeated in press coverage as an achievement and it is a projection. Third, what actually happened is unresolved. Motor premiums rose about 40 per cent. Part of that is the rule working exactly as designed, because new customers had been sold below cost and that subsidy has ended, so the headline price had to rise towards the real one. Part of it is claims inflation, which was severe over the same period. Nobody has separated the two, and the regulator announced in 2024 that it would evaluate its own intervention, which means that as of today the best designed rule in this catalogue has no measured outcome. There is a direct lesson for this project in that. The figure quoted most often in these files is the 87.56 per cent fall in Indian complaints about unwanted telecom charges after the consent step was moved outside the seller's control. That figure comes from one before and after comparison, on complaint counts, in two consecutive months, with no control group. This entry is what that kind of evidence looks like when something else is moving at the same time."
    },
]

add(TACTICS, COMPANIES)
