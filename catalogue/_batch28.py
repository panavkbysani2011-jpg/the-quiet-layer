#!/usr/bin/env python3
"""Company 28: Google."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "default-placement-purchase",
        "name": "Default placement purchase",
        "layer": "structure",
        "year": 2002,
        "year_confidence": "approximate",
        "mechanism": "The outcome when nobody chooses is bought. The default is the largest single effect in the behavioural literature, and this is the market in it.",
        "how": "A company pays a device maker, a browser or a carrier to be the thing that happens if the user does nothing. No claim is made, nothing is recommended, and the setting can be changed in two taps. Almost nobody changes it.",
        "ancestor": "ranking-for-payment",
        "ancestor_note": "Paid ranking buys a position in a list the buyer is reading. This buys the outcome when the buyer reads nothing at all, which is why it costs more.",
        "origin": "Search distribution agreements from the early 2000s. The agreement that made Google the default in Apple's Safari browser is the largest of them.",
        "example_global": "Judge Amit Mehta found on 5 August 2024 that Google is a monopolist, and that it has acted as one to maintain its monopoly, in general search services and in search text advertising. Court records put the payment to Apple at 20 billion dollars in 2022 and total payments for distribution at 26.3 billion dollars in 2021. Google handles about 90 per cent of American search queries.",
        "example_india": "The Competition Commission of India fined Google 1,337.76 crore rupees on 20 October 2022 over the Android ecosystem and directed that users be allowed to choose their default search engine during initial device setup. The NCLAT upheld the penalty and that direction on 29 March 2023 while setting four other directions aside.",
        "potency": {
            "status": "published",
            "summary": "Organ donation consent ran above 85 per cent in countries where participation was the default and below 30 per cent in neighbouring countries with similar cultures where it was not. A gap of roughly 55 percentage points, produced by nothing on the page.",
            "source": "Johnson and Goldstein 2003, Science 302(5649), 1338 to 1339"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by pre-selecting one of two equivalent options and recording how often it is changed. The handset scenario could carry it directly as a third arm.",
        "law": {
            "india": {"status": "restricted", "ref": "Competition Act 2002 section 4. CCI order of 20 October 2022 requiring a choice of default search engine at device setup, upheld by the NCLAT on 29 March 2023."},
            "eu": {"status": "restricted", "ref": "Regulation 2022/1925 Article 6(3), which requires gatekeepers to let users change defaults easily and to present choice screens for default search engines and browsers."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024, strategic market status regime."},
            "us": {"status": "legal", "ref": "The remedies order of 2 September 2025 bans exclusive default agreements and expressly permits Google to keep paying for placement. A mandatory choice screen was sought and refused."}
        },
        "first_named": 2022,
        "note": "A United States court found that paying for defaults was the mechanism by which an illegal monopoly was maintained, and then declined to stop the payments. The remedy reached exclusivity, which is a term in a contract, and left the default, which is a design decision, where it was. India ordered a choice screen in 2022 and the order survived appeal. The United States was asked for one in 2025 and said no.",
        "law_family": "competition"
    },
    {
        "id": "self-preferencing",
        "name": "Self preferencing",
        "layer": "structure",
        "year": 2008,
        "year_confidence": "approximate",
        "mechanism": "The platform is both the referee and a player. The position is not sold to anybody, it is taken, and the buyer reads it as the platform's judgement about relevance.",
        "how": "A platform that ranks products also sells one. Its own offer is given placement that no competitor can buy at any price, and rivals are demoted by the same system. Nothing carries a label, because nothing was paid for.",
        "ancestor": "ranking-for-payment",
        "ancestor_note": "Paid ranking sells the order of a list to whoever bids most. This withdraws one bidder from the auction entirely. The platform's own product holds a position competitors cannot buy at any price, so there is no market price for what was taken.",
        "origin": "Comparison shopping inside general search results from around 2008, which is the conduct the European Commission examined in the Google Shopping case.",
        "example_global": "The European Commission fined Google 2.42 billion euros in June 2017 for giving its own comparison shopping service prominent placement in general search results while demoting rivals by the same algorithm. The Court of Justice dismissed the final appeal in September 2024, seven years later.",
        "example_india": "The CCI's Android order of October 2022 found that Google's licensing conditions secured mandatory pre-installation and prominent placement for its own applications on Indian Android devices, and directed that manufacturers no longer be required to pre-install a bundle of Google applications. The NCLAT upheld that direction in March 2023.",
        "potency": {
            "status": "untested",
            "summary": "No published measure of what self preferencing does to choice, separately from the quality of the product being preferred. The Commission established the conduct and the demotion of rivals, not an effect size.",
            "source": "European Commission, Google Shopping decision, 27 June 2017"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable by placing the same product first and fifth in otherwise identical result lists and recording which is chosen. Not built.",
        "law": {
            "india": {"status": "restricted", "ref": "Competition Act 2002 section 4, applied in the CCI's Android order of 20 October 2022."},
            "eu": {"status": "banned", "ref": "Regulation 2022/1925 Article 6(5), which prohibits a gatekeeper from treating its own services more favourably in ranking than those of third parties."},
            "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024, conduct requirements under the strategic market status regime."},
            "us": {"status": "legal", "ref": "No rule. The American Innovation and Choice Online Act was introduced in 2021 and never came to a vote."}
        },
        "first_named": 2022,
        "note": "Article 6(5) of the Digital Markets Act is one of very few provisions in these twenty eight files that bans a design rather than requiring a sentence. It does not say a platform must disclose that it ranks itself first. It says it may not.",
        "law_family": "competition"
    },
]

COMPANIES = [
    {
        "id": "google",
        "name": "Google",
        "sector": "Search and advertising",
        "reach": "About 90 per cent of general search queries in the United States and a comparable share in India. Found by a United States court to hold monopoly power in general search services and in search text advertising.",
        "founded": 1998,
        "why_here": "The largest advertising business ever built, and its central method is not an advertisement. It is the arrangement that decides what happens when a person does nothing at all. A court has now put a price on that, in an open market, in a judgment: twenty billion dollars in one year to one partner.",
        "layers": {
            "brand": "A verb. The product is so completely identified with the activity that using it is not experienced as having chosen it.",
            "language": "Results, not listings. The word says the page is an answer rather than an inventory.",
            "pricing": "Free to the person using it. The entire cost falls on a party who is not in the room.",
            "structure": "Default placement bought from device makers, browsers and carriers, so the question of which search engine to use is settled before the box is opened.",
            "interface": "Paid results in the same typeface, in the same column as unpaid ones, above them, with a small label.",
            "story": "Access to everything, offered by a company whose revenue depends on which part of everything appears first."
        },
        "findings": [
            {
                "tactic": "default-placement-purchase",
                "grade": "court",
                "evidence": "After a nine week trial beginning in September 2023, Judge Amit Mehta issued an opinion of about 280 pages on 5 August 2024 holding that Google had unlawfully maintained monopoly power in general search services and search text advertising under section 2 of the Sherman Act, principally through exclusionary distribution agreements. Court records put the payment to Apple for default placement in Safari at 20 billion dollars in 2022, and total payments to distribution partners at 26.3 billion dollars in 2021.",
                "source": "United States et al. v Google LLC, District of Columbia, memorandum opinion of 5 August 2024."
            },
            {
                "tactic": "default-placement-purchase",
                "grade": "court",
                "evidence": "The remedies judgment of 2 September 2025 rejected divestiture of Chrome and of Android, refused to order a consumer facing choice screen, banned exclusive distribution agreements for Search, Chrome, Assistant and Gemini, required search index and user interaction data to be shared with qualified competitors, and expressly allowed Google to keep paying for placement, on the reasoning that stopping the payments would impose substantial harms on distribution partners. Revenue share may not be conditioned on keeping a product installed for more than a year, so contracts are rebid annually. The judgment runs for six years under a technical committee. Alphabet shares rose 8 per cent.",
                "source": "United States et al. v Google LLC, remedies judgment of 2 September 2025 and final judgment detail of 5 December 2025."
            },
            {
                "tactic": "default-placement-purchase",
                "grade": "regulator",
                "evidence": "The Competition Commission of India imposed a penalty of 1,337.76 crore rupees on 20 October 2022 for abuse of dominance across the Android ecosystem, and directed that users be given a choice of default search engine during initial device setup and that manufacturers not be forced to pre-install a bundle of applications. The NCLAT upheld the penalty and six directions on 29 March 2023 in a 189 page order, setting four others aside. Google paid in full. Cross appeals are before the Supreme Court.",
                "source": "Competition Commission of India order of 20 October 2022; NCLAT judgment of 29 March 2023."
            },
            {
                "tactic": "self-preferencing",
                "grade": "court",
                "evidence": "The European Commission fined Google 2.42 billion euros in June 2017 for placing its own comparison shopping service prominently in general search results while demoting competing services through the same ranking system. The Court of Justice dismissed the final appeal in September 2024.",
                "source": "European Commission decision of 27 June 2017; Court of Justice judgment, September 2024."
            },
            {
                "tactic": "forced-action",
                "grade": "regulator",
                "evidence": "The CCI separately fined Google 936.44 crore rupees in October 2022 for requiring app developers to use Google Play Billing for paid apps and in app purchases. The NCLAT upheld that finding in March 2025 and reduced the penalty to 216.69 crore, holding that the CCI should have calculated it on the relevant turnover of the Play Store business, averaging 3,095.6 crore rupees, rather than on Google's average total Indian turnover of 13,377.65 crore.",
                "source": "Competition Commission of India order of 25 October 2022; NCLAT judgment, March 2025."
            },
            {
                "tactic": "interface-interference",
                "grade": "regulator",
                "evidence": "France's data protection authority fined Google 150 million euros in December 2021 because refusing cookies on its sites took more clicks than accepting them. The finding was about the number of clicks on each side of a choice, not about what either option did.",
                "source": "Commission Nationale de l'Informatique et des Libertes, decision of December 2021."
            }
        ],
        "cost": {
            "headline": "More than 8 billion euros in Europe, 1,554 crore rupees in India, nothing at all in the United States",
            "detail": "The European Commission fined Google 2.42 billion euros over comparison shopping in June 2017, upheld on final appeal in September 2024, 4.34 billion over Android in July 2018, reduced to 4.125 billion on appeal in 2022, and 1.49 billion over AdSense in March 2019. India took 1,337.76 crore rupees on Android and 216.69 crore on Play Store billing after reduction. The American case produced no financial penalty of any kind, because the Department of Justice sought injunctive relief rather than damages, and the remedy it won permits the payments at the centre of the case to carry on. Both sides have appealed and the D.C. Circuit is not expected to hear argument before late 2026."
        },
        "reading": "Twenty billion dollars is the number this project has been looking for. Every entry here is an attempt to find out what a piece of commercial persuasion is worth to the person doing it, and almost all of them have to infer it from revenue or from a penalty. This one was priced in an open market between two of the largest companies on earth and the figure is recorded in a judgment. Twenty billion dollars in 2022 to one partner, 26.3 billion across all partners in 2021, for the right to be what happens when nobody chooses. No claim is made to anybody. Nothing is recommended. The court itself observed that a user can change the setting at no cost and with minimal effort. It is still worth more in a single year than the lifetime penalties against every other company in this catalogue combined. Then the remedy, which states the thesis more plainly than anything else in these twenty eight files. A court held that paying for defaults was the mechanism by which an illegal monopoly was maintained. Thirteen months later the same judge banned exclusivity, ordered data sharing, refused both divestitures, refused a choice screen, and expressly permitted the payments to continue, because stopping them would harm the partners receiving them. Exclusivity is a term in a contract. A default is a design decision. The remedy reached the first and left the second standing. India is the control for that. The CCI ordered in October 2022 exactly what the American court refused in September 2025: a screen at device setup where the user picks a search engine. The NCLAT upheld it in March 2023 while striking down four of the CCI's other directions, so it survived the part of the process where overreaching remedies usually die. Same mechanism, same company, two jurisdictions, opposite answers three years apart, and nobody has measured what the Indian choice screen actually did. Finally, why it is worth so much. Johnson and Goldstein compared organ donation consent across neighbouring European countries with similar populations and found participation above 85 per cent where it was the default and below 30 per cent where it was not. Fifty five percentage points, from nothing on the page. The flight booking scenario built for this project moves a person by 1,198 rupees using six tactics at once, all of them visible, all of them on the screen. A default moves more than half a population, and there is nothing there to notice."
    },
]

add(TACTICS, COMPANIES)
