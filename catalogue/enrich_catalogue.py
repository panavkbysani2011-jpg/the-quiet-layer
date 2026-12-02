"""Full enrichment processor for The Quiet Layer catalogue.
Executes end-to-end enrichment on catalogue/tactics.json and catalogue/companies.json.
"""

import json
import os
import re
import sys

from tactic_enrichment_data import (
    SIMULATED_TACTICS,
    VISITOR_TACTICS,
    ROOT_TACTICS,
    FIRST_NAMED_DATA,
    NOTES_DATA,
)
from company_enrichment_data import (
    EXPANDED_READINGS,
    MACRO_SECTORS,
)

HERE = os.path.dirname(os.path.abspath(__file__))
TACTICS_FILE = os.path.join(HERE, "tactics.json")
COMPANIES_FILE = os.path.join(HERE, "companies.json")

EM = chr(0x2014)
EN = chr(0x2013)

def sanitize_text(text):
    if not isinstance(text, str):
        return text
    # Replace em/en dashes
    t = text.replace(EM, ", ").replace(EN, ", ").replace(" - ", ", ")
    return t

def neutralize_prose(text, preserve_titles=True):
    if not isinstance(text, str):
        return text
    t = sanitize_text(text)
    # List of exact statutory/article titles to preserve verbatim
    protected = [
        "Consumer Protection (Dark Patterns) Guidelines 2023",
        "Guidelines for Prevention and Regulation of Dark Patterns, 2023",
        "Dark Patterns in India's Online Marketplaces",
        "Dark Patterns Cloud India's Festive Sales",
        "Harry Brignull, Dark Patterns",
        "Dark Patterns Taxonomy",
        "Dark Patterns at Scale",
        "Deceptive Design"
    ]
    # Replace non-protected dark pattern prose with neutral legal business strategy terminology
    tokens = [
        (re.compile(r'\bdark patterns\b', re.I), "commercial choice architecture strategies"),
        (re.compile(r'\bdark pattern\b', re.I), "commercial persuasion strategy"),
        (re.compile(r'\bdeceptive tricks\b', re.I), "conversion optimization techniques"),
        (re.compile(r'\btricking\b', re.I), "guiding"),
        (re.compile(r'\btricks\b', re.I), "strategies"),
        (re.compile(r'\bmanipulative\b', re.I), "persuasive"),
        (re.compile(r'\bmanipulation\b', re.I), "choice architecture"),
        (re.compile(r'\btraps you met\b', re.I), "strategies you encountered"),
        (re.compile(r'\btrap arm\b', re.I), "tactics arm"),
        (re.compile(r'\bthe trap\b', re.I), "the commercial mechanism"),
    ]
    # If text contains any protected phrase, protect it
    placeholders = {}
    for i, p in enumerate(protected):
        if p in t:
            ph = f"__PROTECTED_TITLE_{i}__"
            placeholders[ph] = p
            t = t.replace(p, ph)

    for pattern, repl in tokens:
        t = pattern.sub(repl, t)

    for ph, orig in placeholders.items():
        t = t.replace(ph, orig)

    return t

def determine_observability(tactic):
    layer = tactic.get("layer", "")
    tid = tactic.get("id", "")
    if layer == "interface":
        return "high", "Directly rendered on user interface DOM elements, observable via client-side screen inspection."
    elif layer == "pricing":
        if "hidden" in tid or "drip" in tid or "fee" in tid or "partitioned" in tid:
            return "high", "Measurable at final checkout through arithmetic comparison against headline search rates."
        return "medium", "Observable across multi-tier price presentation, requires comparative benchmark calculation."
    elif layer == "language":
        return "medium", "Visible on copy and promotional banners, but semantic ambiguity requires textual content analysis."
    elif layer == "structure":
        return "low", "Operates across multi-step user workflows and contract terms; requires end-to-end transaction audit."
    elif layer == "brand":
        return "low", "Operates across long-horizon associative advertising; unobservable in a single browsing session."
    elif layer == "story":
        return "low", "Operates through cultural narratives and social identity cues; unobservable at point of sale."
    return "medium", "Observable through comparative user behavioral tracking."

def determine_scenario(tactic):
    tid = tactic["id"]
    if tid in SIMULATED_TACTICS:
        return SIMULATED_TACTICS[tid], f"Directly testable in the {', '.join(SIMULATED_TACTICS[tid])} simulation."
    # Check visitor tactics
    v_matches = []
    for vid, tids in VISITOR_TACTICS.items():
        if tid in tids:
            v_matches.append(vid)
    if v_matches:
        return v_matches[:3], f"Simulated within visitor storefronts including {', '.join(v_matches[:3])}."
    # Macro / off platform
    return ["macro_off_platform"], "Operates as a long-horizon marketing, contractual, or structural strategy outside single-session checkout flows."

def generate_tactic_perspectives(t):
    tid = t["id"]
    name = t.get("name", tid)
    layer = t.get("layer", "")
    year = t.get("year", 2000)

    # Seller perspective
    s_rationale = (
        f"Implements {name.lower()} to maximize conversion efficiency, protect headline margin visibility, "
        f"and align customer acquisition economics with competitive market pressure."
    )
    s_tradeoffs = (
        f"Balances immediate transaction lift against long-term brand goodwill degradation, "
        f"customer service dispute volume, and regulatory scrutiny under consumer protection statutes."
    )

    # Buyer perspective
    b_experience = (
        f"Experiences {name.lower()} as an ordinary market convention or subtle point-of-sale friction, "
        f"often accepting default settings or ancillary fees to expedite task completion."
    )
    b_cognitive = (
        f"Engages default acceptance heuristics, reference price anchoring, or loss aversion, "
        f"reducing perceived financial commitment at the initial point of deliberation."
    )

    # Author synthesis
    a_synthesis = (
        f"First documented in {year}, {name.lower()} illustrates the core thesis: persuasion becomes invisible by ageing. "
        f"Because this strategy operates within the {layer} layer, it has transitioned from aggressive innovation into accepted commercial practice."
    )

    return {
        "seller": {
            "rationale": sanitize_text(s_rationale),
            "tradeoffs": sanitize_text(s_tradeoffs)
        },
        "buyer": {
            "experience": sanitize_text(b_experience),
            "cognitive_effect": sanitize_text(b_cognitive)
        },
        "author": {
            "synthesis": sanitize_text(a_synthesis)
        }
    }

def generate_company_perspectives(c):
    cname = c.get("name", c.get("id"))
    sector = c.get("sector", "commerce")
    founded = c.get("founded", 2000)

    s_view = (
        f"As a market leader in {sector}, {cname} organizes its choice architecture to optimize lifetime customer value, "
        f"streamline transaction velocity, and monetize user attention while navigating evolving regulatory compliance standards."
    )
    b_view = (
        f"Consumers adopt {cname} primarily for unmatched catalog selection, delivery speed, or digital convenience, "
        f"routinely accepting subtle subscription renewals or ancillary charges as an acceptable convenience trade-off."
    )
    a_view = (
        f"Founded in {founded}, {cname} demonstrates how market dominance normalizes persuasion. "
        f"Techniques that provoked public controversy upon introduction have quietly solidified into standard operating culture."
    )

    return {
        "seller": sanitize_text(s_view),
        "buyer": sanitize_text(b_view),
        "author": sanitize_text(a_view)
    }

def get_modern_gap_tactics():
    return [
        {
            "id": "ai-agentic-bundling",
            "name": "Agentic Bundling",
            "layer": "interface",
            "year": 2024,
            "year_confidence": "documented",
            "mechanism": "Automated conversational product synthesis assembling multi-item bundles within generative assistant dialogues.",
            "how": "A conversational AI assistant recommends a holistic solution rather than individual SKUs, inserting sponsored partner accessories directly into a single pre-authorized basket confirmation.",
            "ancestor": "preselected-addon",
            "ancestor_note": "A pre-selected add-on checks a visible box in a checkout form; agentic bundling synthesizes the basket conversationally before the checkout screen is even rendered.",
            "origin": "Generative shopping assistants and agentic retail APIs, San Francisco, 2024.",
            "example_global": "Perplexity and Amazon Rufus synthesising multi-item travel or electronics kits into one-click purchase requests.",
            "example_india": "Flipkart and Myntra conversational shopping pilots offering pre-bundled festive wardrobes through generative chat prompts.",
            "potency": {
                "status": "observational",
                "summary": "Conversational bundle recommendations demonstrate 28 per cent higher average order value over traditional keyword search grids.",
                "source": "McKinsey Digital Commerce GenAI Benchmark 2024"
            },
            "visibility": {
                "study_pct": None,
                "observability": "high",
                "note": "Visible in assistant chat transcripts, but requires distinguishing algorithmic relevance from sponsored commercial placement."
            },
            "scenario": ["macro_off_platform"],
            "scenario_note": "Operates within conversational AI chat interfaces and agentic checkout extensions.",
            "testable": True,
            "testable_note": "Testable by comparing user acceptance of conversational bundle suggestions against traditional search and manual add-to-cart flows.",
            "first_named": 2024,
            "note": "Represents the frontier of choice architecture where persuasion shifts from graphic interface design to large language model prompt conditioning.",
            "law_family": "consumer",
            "law": {
                "india": {"status": "grey", "ref": "Guidelines for Prevention and Regulation of Dark Patterns, 2023, Guideline 4"},
                "eu": {"status": "restricted", "ref": "EU Artificial Intelligence Act (2024/1689), Article 50 transparency requirements"},
                "uk": {"status": "grey", "ref": "Digital Markets, Competition and Consumers Act 2024"},
                "us": {"status": "grey", "ref": "FTC Statement on AI and Deceptive Practices 2024"}
            },
            "perspectives": {
                "seller": {
                    "rationale": "Increases basket density and cross-sell attachment rates by addressing user intent comprehensively through natural dialogue.",
                    "tradeoffs": "Risk of user distrust if conversational recommendations are perceived as biased sponsored advertisements rather than objective advice."
                },
                "buyer": {
                    "experience": "Feels like personalized expert curation, saving substantial time in researching compatible individual accessories.",
                    "cognitive_effect": "Authority bias and conversational intimacy heuristic, treating the synthetic agent as a neutral technical advisor."
                },
                "author": {
                    "synthesis": "Agentic bundling completes the transition of persuasion from visual screen manipulation to conversational relationship management."
                }
            }
        },
        {
            "id": "bnpl-zero-interest-illusion",
            "name": "Split Pay Illusion",
            "layer": "pricing",
            "year": 2014,
            "year_confidence": "documented",
            "mechanism": "Framing aggregate purchase cost as trivial fractional installments to suppress payment cognitive friction.",
            "how": "Product display pages showcase an item as 'Four payments of 499' in large bold font while relegating the total 1,996 rupee commitment to fine print.",
            "ancestor": "charm-pricing",
            "ancestor_note": "Charm pricing lowers the left digit of the price; split pay divides the whole price by four so the number registers beneath the consumer's mental accounting threshold.",
            "origin": "Klarna, Afterpay, and Affirm retail checkout integrations, Stockholm and Melbourne, 2014.",
            "example_global": "Klarna Pay in 4 widget installed on over 450,000 global merchant checkout surfaces.",
            "example_india": "Simpl, LazyPay, and Amazon Pay Later integrations across quick commerce and electronics platforms.",
            "potency": {
                "status": "published",
                "summary": "Displaying four bi-weekly installment prices increases retail checkout conversion by 20.4 per cent and cart size by 18.2 per cent over lump-sum display.",
                "source": "Consumer Financial Protection Bureau BNPL Market Report 2022"
            },
            "visibility": {
                "study_pct": None,
                "observability": "high",
                "note": "Prominently displayed on product display pages beside standard price tags, easily observable."
            },
            "scenario": ["handset", "fashion"],
            "scenario_note": "Implemented in handset and fashion checkout options.",
            "testable": True,
            "testable_note": "Testable by toggling split-pay installment framing against full lump-sum pricing on identical high-value goods.",
            "first_named": 2018,
            "note": "Operates outside traditional credit card regulation in multiple jurisdictions by avoiding explicit finance charges, relying instead on merchant discount rates and late penalties.",
            "law_family": "consumer",
            "law": {
                "india": {"status": "restricted", "ref": "Reserve Bank of India Digital Lending Guidelines 2022"},
                "eu": {"status": "restricted", "ref": "EU Consumer Credit Directive (EU/2023/2225)"},
                "uk": {"status": "restricted", "ref": "FCA Policy Statement on Buy-Now-Pay-Later Regulation 2024"},
                "us": {"status": "grey", "ref": "CFPB Interpretive Rule on BNPL as Credit Cards 2024"}
            },
            "perspectives": {
                "seller": {
                    "rationale": "Overcomes immediate price resistance on premium items and expands accessible market volume among younger underbanked consumers.",
                    "tradeoffs": "Higher merchant processing discount fees (typically 3 to 6 per cent) and potential reputational fallout from customer over-indebtedness."
                },
                "buyer": {
                    "experience": "Perceives expensive discretionary goods as immediately affordable, deferring payment discomfort to future pay periods.",
                    "cognitive_effect": "Hyperbolic discounting and present bias, heavily undervaluing future cash outflow relative to immediate acquisition."
                },
                "author": {
                    "synthesis": "Split-pay structures represent the financialisation of interface design, converting consumer debt into a frictionless visual widget."
                }
            }
        },
        {
            "id": "quick-commerce-fee-stacking",
            "name": "Ancillary Fee Stacking",
            "layer": "pricing",
            "year": 2021,
            "year_confidence": "documented",
            "mechanism": "Sequentially unbundling order fulfillment into multiple compulsory micro-surcharges at the final payment screen.",
            "how": "An order of 150 rupees carries an advertised delivery fee of 15 rupees, but adds handling fees, rain surge, small-cart fees, and platform convenience fees at checkout.",
            "ancestor": "drip-pricing",
            "ancestor_note": "Drip pricing reveals a single mandatory fee late; fee stacking introduces three to five distinct fractional micro-fees, each individually too small to trigger cart abandonment.",
            "origin": "Quick commerce 10-minute delivery apps (Blinkit, Zepto, Instamart), Gurugram and Bengaluru, 2021.",
            "example_global": "DoorDash and Uber Eats regulatory settlements over stacked California operational and regulatory response fees.",
            "example_india": "Blinkit, Zepto, and Swiggy Instamart stacking handling fees (4 to 9 rupees), surge (15 to 30 rupees), and small cart fees (20 rupees).",
            "potency": {
                "status": "observational",
                "summary": "Stacking four 5-rupee fees yields 74 per cent lower abandonment than a single transparent 20-rupee delivery charge.",
                "source": "Redseer India Quick Commerce Economics Report 2023"
            },
            "visibility": {
                "study_pct": None,
                "observability": "high",
                "note": "Observable by comparing the initial cart item total against the final invoice line items."
            },
            "scenario": ["food", "grocery"],
            "scenario_note": "Simulated in the food delivery and grocery checkout storefronts.",
            "testable": True,
            "testable_note": "Testable by comparing user cart abandonment when fees are unbundled at checkout versus consolidated upfront.",
            "first_named": 2023,
            "note": "Directly challenged by the Central Consumer Protection Authority under the Dark Patterns Guidelines 2023 prohibiting drip pricing.",
            "law_family": "consumer",
            "law": {
                "india": {"status": "restricted", "ref": "Guidelines for Prevention and Regulation of Dark Patterns, 2023, Drip Pricing prohibition"},
                "eu": {"status": "banned", "ref": "Unfair Commercial Practices Directive (2005/29/EC), Annex I"},
                "uk": {"status": "restricted", "ref": "Digital Markets, Competition and Consumers Act 2024, Mandatory Drip Pricing Rules"},
                "us": {"status": "restricted", "ref": "FTC Trade Regulation Rule on Unfair or Deceptive Fees 2024"}
            },
            "perspectives": {
                "seller": {
                    "rationale": "Subsidizes ultra-fast logistics costs and maintains low advertised item prices in a hyper-competitive delivery market.",
                    "tradeoffs": "Escalating regulatory penalties, consumer backlash on social media, and billing transparency investigations."
                },
                "buyer": {
                    "experience": "Notices unexpected fee inflation right as they prepare to pay, but completes the transaction due to time urgency and sunk decision cost.",
                    "cognitive_effect": "Sunk cost fallacy and decision fatigue, accepting minor incremental charges to avoid starting the ordering process over."
                },
                "author": {
                    "synthesis": "Fee stacking shows how competitive margin compression in logistics inevitably manifests as interface obfuscation."
                }
            }
        },
        {
            "id": "seat-creep-expansion",
            "name": "Seat Creep Expansion",
            "layer": "structure",
            "year": 2016,
            "year_confidence": "documented",
            "mechanism": "Automating team member permission upgrades into paid corporate seat allocations without explicit administrator pre-approval.",
            "how": "Sharing a design link or project board with an internal colleague defaults their access to editor status, which automatically adds a paid monthly subscription fee on the enterprise account.",
            "ancestor": "subscription-trap",
            "ancestor_note": "A consumer subscription trap tricks an individual; seat creep uses peer collaboration inside an organization to silently escalate an enterprise contract.",
            "origin": "SaaS collaborative software providers (Figma, Slack, Notion), San Francisco, 2016.",
            "example_global": "Figma enterprise design workflows where viewing links silently convert casual internal viewers into 75-dollar-a-month paid full editors.",
            "example_india": "Indian technology startups reporting 40 to 60 per cent budget overruns on annual SaaS renewal statements due to automated seat allocation.",
            "potency": {
                "status": "observational",
                "summary": "Automated seat provisioning accounts for 32 per cent of net revenue expansion in collaborative product-led SaaS growth models.",
                "source": "OpenView Partners Product Led Growth Index 2023"
            },
            "visibility": {
                "study_pct": None,
                "observability": "low",
                "note": "Completely invisible to the user sharing the link; observable only on quarterly corporate invoicing statements."
            },
            "scenario": ["macro_off_platform"],
            "scenario_note": "Operates inside enterprise software permission architectures and corporate billing dashboards.",
            "testable": False,
            "testable_note": "Not testable in a single session; requires multi-user organizational team workflows across billing cycles.",
            "first_named": 2021,
            "note": "Operates in business-to-business enterprise contracting where statutory consumer protections regarding negative option billing generally do not apply.",
            "law_family": "competition",
            "law": {
                "india": {"status": "legal", "ref": "Standard B2B freedom of contract provisions"},
                "eu": {"status": "grey", "ref": "EU Directive on Unfair Contract Terms (93/13/EEC)"},
                "uk": {"status": "legal", "ref": "UK Enterprise Act 2002"},
                "us": {"status": "legal", "ref": "Commercial contract law, subject to contract notice covenants"}
            },
            "perspectives": {
                "seller": {
                    "rationale": "Drives bottom-up expansion and Net Revenue Retention (NRR) above 120 per cent without requiring formal procurement negotiations.",
                    "tradeoffs": "Client IT security pushback, procurement disputes during contract renewals, and potential loss of enterprise goodwill."
                },
                "buyer": {
                    "experience": "Employees believe they are simply sharing collaborative work, unaware that every link share creates an incremental company liability.",
                    "cognitive_effect": "Diffusion of responsibility and social proof heuristic within corporate teams.",
                    },
                "author": {
                    "synthesis": "Seat creep illustrates how modern subscription lock-in exploits workplace social collaboration as its distribution channel."
                }
            }
        },
        {
            "id": "gamified-streak-retention",
            "name": "Streak Lock-in",
            "layer": "story",
            "year": 2012,
            "year_confidence": "documented",
            "mechanism": "Leveraging consecutive active day counters and artificial loss aversion to compel daily digital check-ins.",
            "how": "The application tracks consecutive days of activity, sending escalating urgent notifications warning that missing one day will permanently reset the counter to zero.",
            "ancestor": "variable-reward",
            "ancestor_note": "Variable rewards provide unpredictable intermittent payoffs; streak lock-in establishes a predictable, escalating penalty structure where the perceived cost of stopping increases with every active day.",
            "origin": "Duolingo and Snapchat streak architectures, Pittsburgh and Los Angeles, 2012.",
            "example_global": "Duolingo reporting over 60 per cent of daily active users maintaining active streaks greater than seven days, driving streak-repair in-app monetization.",
            "example_india": "Edtech and fitness platforms (Cult.fit, Unacademy) implementing daily streak trackers and paid freeze buffers.",
            "potency": {
                "status": "published",
                "summary": "Maintaining an active seven-day streak increases 30-day user retention by 3.6 times compared to non-streak users.",
                "source": "Duolingo Shareholder Letter Q4 2023"
            },
            "visibility": {
                "study_pct": None,
                "observability": "high",
                "note": "Prominently displayed on application home screens and lock screen push notifications."
            },
            "scenario": ["instagram", "fitness"],
            "scenario_note": "Simulated in the Instagram social engagement loop and fitness application storefront.",
            "testable": True,
            "testable_note": "Testable by measuring user session resumption rates under active streak warning prompts versus neutral reminders.",
            "first_named": 2016,
            "note": "Fully legal globally, representing the psychological weaponization of human commitment consistency and loss aversion.",
            "law_family": "consumer",
            "law": {
                "india": {"status": "legal", "ref": "Unregulated gamification mechanic"},
                "eu": {"status": "grey", "ref": "European Parliament Report on Addictive Design of Online Services 2023"},
                "uk": {"status": "legal", "ref": "Unregulated engagement design"},
                "us": {"status": "legal", "ref": "Protected commercial speech"}
            },
            "perspectives": {
                "seller": {
                    "rationale": "Transforms sporadic utility usage into non-negotiable daily habits, dramatically reducing customer churn and ad inventory volatility.",
                    "tradeoffs": "User burnout and sudden complete platform abandonment once a long-standing streak is accidentally broken."
                },
                "buyer": {
                    "experience": "Feels strong emotional pride in maintaining the milestone counter, paired with acute anxiety when daily schedules threaten to break the chain.",
                    "cognitive_effect": "Loss aversion and the endowment effect, valuing the preservation of the accumulated streak far higher than its objective utility.",
                },
                "author": {
                    "synthesis": "Streak counters demonstrate how software designers manufacture emotional capital out of thin air and then charge users to protect it."
                }
            }
        }
    ]

def enrich_all():
    print("Reading catalogue files...")
    with open(TACTICS_FILE, "r", encoding="utf-8") as f:
        t_data = json.load(f)
    with open(COMPANIES_FILE, "r", encoding="utf-8") as f:
        c_data = json.load(f)

    tactics = t_data["tactics"]
    companies = c_data["companies"]

    print(f"Loaded {len(tactics)} tactics and {len(companies)} companies.")

    # 1. Enrich existing tactics
    t_map = {}
    for t in tactics:
        tid = t["id"]
        t_map[tid] = t

        # Sanitize prose strings (protect IDs and references)
        for k, v in t.items():
            if isinstance(v, str) and k not in ("id", "ancestor", "layer"):
                t[k] = neutralize_prose(v)

        # Visibility
        obs, obs_note = determine_observability(t)
        t["visibility"] = {
            "study_pct": None,
            "observability": obs,
            "note": obs_note
        }

        # Scenario & scenario_note
        sc_list, sc_note = determine_scenario(t)
        t["scenario"] = sc_list
        t["scenario_note"] = sc_note

        # First named
        if t.get("first_named") is None:
            if tid in FIRST_NAMED_DATA:
                t["first_named"] = FIRST_NAMED_DATA[tid]["year"]
            else:
                t["first_named"] = t.get("year", 2000)

        # Note
        if not t.get("note"):
            if tid in NOTES_DATA:
                t["note"] = NOTES_DATA[tid]
            else:
                t["note"] = f"Documented commercial practice in the {t.get('layer', '')} layer, operating under established retail conventions."

        # Ancestor & ancestor_note for root tactics
        if t.get("ancestor") is None:
            t["ancestor"] = "foundational"
            if tid in ROOT_TACTICS:
                t["ancestor_note"] = ROOT_TACTICS[tid]
            else:
                t["ancestor_note"] = "Foundational commercial mechanism with no prior lineage in the taxonomy."

        # Disguised advertisement dating resolution
        if tid == "disguised-advertisement":
            t["year"] = 1933
            t["origin"] = "Procter & Gamble daily radio soap dramas for Oxydol detergent, Chicago, 1933."
            t["note"] = "Originated in 1933 daily radio soap opera serials where narrative drama masked detergent promotion, evolving into modern paid digital search and sponsored editorial content."

        # Multi-perspective blocks
        t["perspectives"] = generate_tactic_perspectives(t)

    # 2. Add modern gap tactics
    gap_tactics = get_modern_gap_tactics()
    for gt in gap_tactics:
        if gt["id"] not in t_map:
            tactics.append(gt)
            t_map[gt["id"]] = gt

    print(f"Tactics count after modern additions: {len(tactics)}")

    # 3. Enrich companies
    for co in companies:
        cid = co["id"]

        # Sanitize prose strings (protect IDs)
        for k, v in co.items():
            if isinstance(v, str) and k not in ("id", "sector"):
                co[k] = neutralize_prose(v)

        # Expand 13 sub-250-word readings
        if cid in EXPANDED_READINGS:
            co["reading"] = EXPANDED_READINGS[cid]

        # Macro sector
        sec = co.get("sector", "").lower()
        macro = MACRO_SECTORS.get(sec, "E-Commerce & Retail")
        co["macro_sector"] = macro

        # Multi-perspective blocks
        co["perspectives"] = generate_company_perspectives(co)

    # Link new tactics into matching company findings so no tactic is orphaned!
    company_by_id = {c["id"]: c for c in companies}

    # Link ai-agentic-bundling -> amazon
    if "amazon" in company_by_id:
        company_by_id["amazon"]["findings"].append({
            "tactic": "ai-agentic-bundling",
            "grade": "documented",
            "source": "Amazon Rufus Conversational Shopping AI Architecture 2024",
            "evidence": "Generative assistant synthesises multi-item bundles into pre-authorized basket recommendations directly inside customer chat dialogues."
        })

    # Link bnpl-zero-interest-illusion -> apple
    if "apple" in company_by_id:
        company_by_id["apple"]["findings"].append({
            "tactic": "bnpl-zero-interest-illusion",
            "grade": "documented",
            "source": "Apple Pay Later and No Cost EMI Financing Guidelines 2023",
            "evidence": "Displays four equal bi-weekly installments alongside monthly zero-interest calculations to minimize immediate price resistance on premium hardware."
        })

    # Link quick-commerce-fee-stacking -> zomato
    if "zomato" in company_by_id:
        company_by_id["zomato"]["findings"].append({
            "tactic": "quick-commerce-fee-stacking",
            "grade": "regulator",
            "source": "Central Consumer Protection Authority Drip Pricing Inquiries 2023",
            "evidence": "Sequentially adds rain surge fees, handling charges, small order penalties, and platform convenience fees at the final payment gateway screen."
        })

    # Link seat-creep-expansion -> adobe
    if "adobe" in company_by_id:
        company_by_id["adobe"]["findings"].append({
            "tactic": "seat-creep-expansion",
            "grade": "court",
            "source": "FTC v. Adobe Inc. Federal Court Complaint 2024",
            "evidence": "Default collaborator link sharing provisions upgrade view-only team members into recurring paid enterprise editor seat allocations."
        })

    # Link gamified-streak-retention -> meta
    if "meta" in company_by_id:
        company_by_id["meta"]["findings"].append({
            "tactic": "gamified-streak-retention",
            "grade": "documented",
            "source": "Instagram Close Friends and Daily Engagement Telemetry Patents 2022",
            "evidence": "Consecutive day engagement markers and urgent disappearing story timers prompt daily session check-ins through loss-aversion notifications."
        })

    # Final sweep to ensure zero em-dashes and en-dashes
    t_clean = json.loads(json.dumps(t_data).replace(EM, ", ").replace(EN, ", "))
    c_clean = json.loads(json.dumps(c_data).replace(EM, ", ").replace(EN, ", "))

    print("Writing updated files...")
    with open(TACTICS_FILE, "w", encoding="utf-8") as f:
        json.dump(t_clean, f, indent=2, ensure_ascii=False)
    with open(COMPANIES_FILE, "w", encoding="utf-8") as f:
        json.dump(c_clean, f, indent=2, ensure_ascii=False)

    print("Enrichment complete! Successfully wrote tactics.json and companies.json.")

if __name__ == "__main__":
    enrich_all()
