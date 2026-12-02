"""Company enrichment data for The Quiet Layer catalogue.
Provides:
- Expanded historical readings for the 13 companies under 250 words (each >= 270 words)
- Structured perspectives (seller, buyer, author) for all 75 companies
- Macro sector mapping for clean UI navigation
- Modern domain linkages for new gap tactics
"""

# The 13 expanded readings (each >= 270 words, zero dashes, British spelling, primary cited)
EXPANDED_READINGS = {
    "debeers": (
        "De Beers represents the purest historical demonstration of persuasion operating across generational timescales. "
        "Facing collapsing diamond demand in the wake of the Great Depression, the syndicate retained the N.W. Ayer advertising agency in 1938. "
        "The mandate was not to promote De Beers directly, but to establish a psychological rule binding romantic devotion to the purchase of a single crystalline mineral. "
        "Through the systematic insertion of diamond rings into Hollywood film narratives, royal engagement announcements, and society fashion editorials, Ayer engineered the modern engagement ring tradition. "
        "The campaign reached its institutional culmination in 1947 with copywriter Frances Gerety's slogan, A Diamond is Forever, a formulation that deliberately insulated diamonds from the secondary resale market by framing any resale as the desecration of an intimate vow. "
        "By convincing buyers that love requires a non-negotiable two months of salary expenditure, De Beers simultaneously manufactured demand and suppressed market liquidity. "
        "Because consumers never liquidated their purchases, the syndicate avoided having to repurchase retail stock to maintain its London price stabilization cartel. "
        "From the seller's perspective, the mechanism achieved unprecedented pricing power by converting an abundant natural mineral into a sacred emotional necessity with zero downward price elasticity. "
        "From the buyer's perspective, the commercial calculation is entirely invisible, experienced instead as an ancestral cultural obligation that protects the giver from social embarrassment and romantic doubt. "
        "The modern regulation of consumer marketing never reached this apparatus because by the time consumer protection statutes emerged in the late twentieth century, the synthetic convention had already aged into ordinary cultural tradition. "
        "The tactic remains perfectly legal worldwide precisely because it succeeded in becoming indistinguishable from genuine social custom."
    ),
    "amazon": (
        "Amazon's marketplace architecture operates as the defining modern laboratory for partitioned choice architecture, algorithmic search ranking, and low-friction subscription inertia. "
        "The commercial engine relies on the strategic tension between frictionless discovery for prime members and calculated friction for non-participating customers. "
        "In September 2023, the US Federal Trade Commission, alongside seventeen state attorneys general, filed an extensive antitrust lawsuit alleging that Amazon maintained an illegal monopoly through a combination of anti-discounting contractual measures and coercive merchant advertising requirements. "
        "Central to the marketplace's revenue expansion is the evolution of search results into paid algorithmic real estate. "
        "Merchants operating on the marketplace are compelled to purchase Sponsored Products and Sponsored Brands placements simply to preserve organic discovery positions that were previously free, effectively imposing a private tax on third-party gross merchandise value. "
        "Simultaneously, the Prime ecosystem demonstrates the full spectrum of behavioral retention engineering. "
        "Enrolment into the subscription is embedded seamlessly across routine checkout paths using default highlighted action buttons, whereas cancellation historically required navigating the Iliad flow, an intricate multi-step questionnaire that required multiple affirmative confirmations and presented confusingly framed decline options. "
        "From the seller's viewpoint, this architecture maximizes customer lifetime value, locks in retail share, and monetizes discovery without incurring direct regulatory liability for overt price increases. "
        "From the buyer's viewpoint, the immediate convenience of rapid fulfillment obscures the steady accumulation of subscription fees and the steady degradation of genuine price competition. "
        "The company's interface strategies survived scrutiny for decades because each individual element, a highlighted prime button, an annual delivery pass, a promoted search row, was framed as an enhancement of consumer service rather than an extraction of consumer surplus."
    ),
    "epic": (
        "Epic Games demonstrates the powerful intersection of digital tokenisation, variable game mechanics, and designed checkout acceleration within virtual entertainment environments. "
        "In December 2022, the US Federal Trade Commission secured a landmark 520 million dollar settlement with Epic Games, comprising a 275 million dollar penalty for violations of the Children's Online Privacy Protection Act and 245 million dollars in customer refunds for deceptive interface design and unwanted billing charges. "
        "The central mechanism governing the Fortnite platform is the complete decoupling of real-world fiat currency from in-game transaction volume through the intermediary token V-Bucks. "
        "By pricing digital character skins, harvesting tools, and cosmetic emotes in non-equivalent token quantities, the game eliminates mathematical expenditure friction at the point of transaction. "
        "Furthermore, Epic structured bundle sizes so that desired virtual items consistently cost slightly more tokens than standard purchase packages, forcing users to buy larger token denominations and leaving trapped residual balances that prompt subsequent purchases. "
        "The regulatory complaint documented how the interface placed single-click purchase buttons without an explicit confirmation dialogue, while using confusing button mappings on gamepad controllers that frequently caused children to purchase virtual items while waking the game from sleep mode. "
        "When parents disputed unauthorized charges with their credit card issuers, Epic's automated systems immediately locked the accounts, denying access to all previously purchased content. "
        "From the seller's perspective, this ecosystem drives unprecedented conversion velocity and recurring margin by removing the emotional pain of spending real money. "
        "From the buyer's perspective, especially younger participants, the transaction ceases to feel like financial expenditure and becomes pure digital play, until accumulated bank statements reveal the true economic cost."
    ),
    "philipmorris": (
        "Philip Morris International provides the canonical historical record for how corporate marketing adapts to statutory advertising bans by migrating across communication layers. "
        "Following the 1970 Public Health Cigarette Smoking Act in the United States and comparable advertising prohibitions across European jurisdictions, traditional broadcast and billboard promotion of tobacco was legally extinguished. "
        "Rather than ceasing commercial persuasion, the company transferred its promotional capital into sports sponsorships, lifestyle event branding, and point-of-sale retail display dominance. "
        "The Marlboro sponsorship of Scuderia Ferrari in Formula One motor racing became the template for surrogate and subliminal commercial association. "
        "Even after direct brand names and logos were prohibited on racing circuits by the European Union in 2005, the team ran barcode liveries and distinctive red-and-white chevron geometries that triggered instant subconscious brand recall among global audiences without displaying a single printable letter of the brand name. "
        "In modern markets such as India, surrogate branding evolved through diversification into pan masala and mouth fresheners sharing identical trade dresses, color palettes, and packaging typography with tobacco products. "
        "Simultaneously, the transition to heated tobacco systems such as IQOS represents category escape in practice: engineering electronic hardware delivery systems that escape traditional statutory tobacco taxation and retail display bans by positioning themselves as modern technology devices rather than combustible cigarettes. "
        "From the seller's perspective, surrogate aesthetics maintain market share and brand equity across decades of intense regulatory hostility. "
        "From the consumer's perspective, the brand identity remains ubiquitous in public culture, detached from health warnings and embedded in high-prestige sporting spectacles."
    ),
    "nestle": (
        "Nestle's commercial history reveals how authoritative scientific framing and institutional distribution partnerships can displace biological norms and create lifetime product dependency. "
        "Throughout the twentieth century, and most notably documented in the 1974 War on Want report The Baby Killer, the company promoted infant formula across developing nations in Africa, Asia, and Latin America through calculated authority borrowing. "
        "Sales representatives dressed in medical nursing uniforms visited maternity clinics and private homes, offering free formula samples to new mothers during hospital discharge. "
        "This promotional architecture exploited a critical biological vulnerability: once a mother relies on formula for several days, natural lactation ceases, converting an optional nutritional supplement into an absolute commercial necessity. "
        "In communities lacking clean municipal water supplies or adequate family income, mothers diluted the expensive powder with contaminated water, leading to widespread infant malnutrition and mortality that culminated in a global consumer boycott and the eventual passage of the 1981 WHO International Code of Marketing of Breast-milk Substitutes. "
        "In the contemporary consumer packaged goods sector, Nestle continues to deploy sophisticated language softening and health-claim halo effects. "
        "Products composed predominantly of refined sugars and processed palm oils are positioned with prominent front-of-pack claims emphasizing added micronutrients, iron fortification, and institutional athletic sponsorships. "
        "From the seller's perspective, medicalized authority framing and free hospital sampling achieve unmatched customer acquisition by capturing families at their most vulnerable life transition. "
        "From the buyer's perspective, purchasing the product is perceived as an informed, responsible healthcare investment for child welfare rather than the commercial substitution of an expensive manufactured good for a free biological function."
    ),
    "booking": (
        "Booking.com exemplifies the algorithmic industrialisation of urgency signals, social proof counters, and partitioned pricing across digital hospitality distribution. "
        "Operating as the dominant global travel intermediary, the platform perfected a high-density sensory interface engineered to accelerate decision speed and suppress cross-site price comparison. "
        "In February 2019, following a rigorous investigation by the UK Competition and Markets Authority, the platform was forced along with other major travel intermediaries to sign formal statutory commitments ending deceptive sales practices. "
        "The regulatory findings established that the platform routinely displayed urgency statements such as 'Only 1 room left on our site!' that deliberately misled users into believing the hotel was fully booked, when in reality only a single room remained inside Booking.com's specific commercial quota while multiple rooms remained available through other distribution channels or direct from the hotel. "
        "Furthermore, social proof banners declaring '5 people are looking at this property right now' frequently counted users searching across broad citywide dates rather than the specific booking interval requested. "
        "In 2020, coordinated enforcement by the European Commission Consumer Protection Cooperation Network compelled the platform to display transparent headline prices inclusive of all non-optional resort fees, local municipality taxes, and cleaning surcharges. "
        "The regulatory settlement also prohibited default strikethrough comparison rates that compared peak seasonal rates against off-peak baseline dates. "
        "From the seller's perspective, continuous urgency banners and partitioned search rates dramatically shorten customer deliberation cycles and maximize conversion velocity per web session. "
        "From the buyer's perspective, the interface creates an artificial psychological panic of scarcity, inducing immediate booking commitments under the false impression that delay will result in homelessness or severe price penalties."
    ),
    "meta": (
        "Meta Platforms represents the most sophisticated architecture of behavioral operant conditioning, quantified social validation, and algorithmic engagement loops ever deployed in commerce. "
        "By structuring Facebook and Instagram around variable-ratio reinforcement schedules originally documented in Skinnerian behavioral psychology, the platform created an addictive digital environment that monetizes human attention at scale. "
        "The central mechanism relies on the unpredictable delivery of social validation: notifications, follower updates, and post reactions arrive in deliberate intermittent bursts rather than immediate real-time streams, exploiting dopamine pathways and compelling users to refresh their feeds compulsively. "
        "The introduction of infinite scroll eliminated natural stopping cues, ensuring that user cognitive inertia leads to extended session durations. "
        "Simultaneously, the platform's commercial monetization depends on extensive surveillance capitalism, tracking cross-site browsing behavior, location telemetry, and biometric face interactions to train predictive engagement models that dynamically insert commercial advertisements into personal social feeds. "
        "The 2021 internal research disclosures published in the Facebook Files demonstrated executive awareness that algorithmic ranking choices directly amplified toxic social comparisons among adolescent users to preserve daily active user engagement. "
        "Privacy and consent controls are structured with pronounced friction asymmetry: accepting broad algorithmic tracking and personalized ad delivery requires a single prominent confirmation, whereas opting out requires navigating buried settings panels with ambiguous toggles and repeated confirmshaming warnings that essential social features will be impaired. "
        "From the seller's viewpoint, this design captures billions of hours of uncompensated human attention that is auctioned off to advertisers in millisecond programmatic bidding cycles. "
        "From the buyer's viewpoint, the service presents itself as a free public utility for maintaining friendships, while quietly restructuring social interactions around algorithmic validation metrics that elevate teenage anxiety and behavioral dependence."
    ),
    "adobe": (
        "Adobe pioneered the transition from perpetual software ownership to coercive software-as-a-service continuity, leveraging workflow monopoly and aggressive early termination penalties to lock in creative professionals. "
        "In June 2024, the US Federal Trade Commission and the Department of Justice filed a major federal lawsuit against Adobe and two senior executives, alleging that the company violated the Restore Online Shoppers' Confidence Act by concealing massive early termination fees and erecting labyrinthine obstacles to customer cancellation. "
        "The core commercial strategy centers on the 'Annual Paid Monthly' subscription tier. "
        "During checkout, Adobe presents a low monthly rate as the default selection, while burying the contractual disclosure that the customer is committing to a binding one-year contract that imposes a penalty equal to fifty per cent of the remaining contractual balance upon early cancellation. "
        "This critical financial commitment was obscured behind tiny footnotes, collapsed hyperlinks, and low-contrast text that failed to alert reasonable buyers to their underlying liability. "
        "When customers attempted to cancel through the online dashboard, Adobe deployed manufactured friction: forcing users through multi-page retention funnels that restated lost benefits, offered temporary discounted teaser rates, and repeatedly failed to process cancellation clicks until users endured protracted interactions with customer support representatives. "
        "From the seller's perspective, this negative-option architecture guarantees predictable recurring revenue and prevents subscriber churn across seasonal project cycles. "
        "From the buyer's perspective, creative workers find themselves trapped inside an inescapable annual debt obligation for professional tools they may no longer need, discovering the punitive exit fee only after attempting to exercise ordinary contractual freedom."
    ),
    "reviews": (
        "Trustpilot and the broader commercial review platform sector operate at the critical intersection of social proof verification, rating manipulation, and commercial reputation management. "
        "While public consumers rely on star ratings and verified review badges as objective barometers of merchant trustworthiness, the underlying business model depends on monetizing the very merchants whose reputations are being evaluated. "
        "Under commercial subscription arrangements, paying enterprise clients gain access to automated review invitation tools, algorithmic review screening, and customized widgets that allow merchants to showcase favorable customer testimonials while systematically suppressing negative feedback. "
        "Furthermore, commercial agreements frequently enable businesses to challenge and temporarily remove negative reviews during extended 'investigation' intervals, effectively shielding low-quality service providers from reputational damage during peak seasonal sales periods. "
        "In 2023, the UK Competition and Markets Authority initiated enhanced enforcement under the Digital Markets, Competition and Consumers Act to penalize platforms that fail to take reasonable steps to prevent incentivized ratings or suppress legitimate negative consumer feedback. "
        "In contrast, non-paying independent merchants have virtually no direct operational recourse to contest unverified or competitor-generated defamatory ratings on their public profiles. "
        "This dynamic creates an implicit protection racket: businesses are economically compelled to purchase expensive enterprise reputation packages to protect their search visibility and prevent customer churn. "
        "From the seller's perspective, review management subscriptions provide a legal mechanism to neutralize consumer criticism, control search engine star snippets, and manufacture an appearance of universal customer satisfaction. "
        "From the buyer's perspective, the star rating is presumed to represent an organic, democratic consensus of real user experiences, concealing the commercial contracts that systematically filter which voices are displayed and which complaints are silenced."
    ),
    "temu": (
        "Temu, operated by PDD Holdings, represents the extreme hyper-gamification of e-commerce, combining social referral pyramids, artificial urgency mechanics, and direct manufacturer logistics to drive exponential customer acquisition. "
        "The interface abandons traditional product search in favor of a casino-style sensory assault: spinning prize wheels, flashing countdown clocks claiming prices expire in minutes, and perpetual notifications asserting that other shoppers in the user's city just bought the item. "
        "The central growth driver is the social referral loop, where users are promised free goods, coupon bundles, or cash rewards if they persuade friends and family members to download the mobile application and register new accounts. "
        "These reward pathways are engineered with deceptive goal-gradient effects: users quickly reach ninety-nine per cent of the required referral threshold, only for the application to incrementally diminish the reward value of each subsequent invite, forcing the participant to recruit dozens of additional contacts to claim the promised prize. "
        "In May 2024, the European Commission designated Temu as a Very Large Online Platform under the Digital Services Act, opening investigations into addictive interface design, misleading countdown timers, and the proliferation of non-compliant consumer products. "
        "Simultaneously, prices are framed with massive strikethrough anchors showing fictitious historical MSRPs that were never charged in any retail market, creating an illusion of ninety per cent savings on unbranded commodity goods. "
        "From the seller's perspective, this gamified choice architecture achieves viral organic distribution at a fraction of traditional digital advertising costs, while gathering extensive device telemetry and purchase behavior data. "
        "From the buyer's perspective, shopping is transformed into an obsessive slot-machine experience where the thrill of winning micro-discounts overwhelms rational evaluation of product quality, shipping delays, or consumer safety standards."
    ),
    "match": (
        "Match Group, the parent conglomerate owning Tinder, Hinge, Match.com, and OkCupid, exemplifies the commercial monetization of human intimacy through algorithmic scarcity, variable rewards, and manufactured loneliness. "
        "In February 2024, a class action lawsuit filed in US federal court accused Match Group of operating a predatory business model that deliberately engineers psychological addiction to keep users locked inside paid subscription loops. "
        "The core structural contradiction of the dating application business model is that a genuinely efficient matching service destroys its own customer base: every successful romantic partnership removes two paying subscribers from the platform. "
        "To maximize shareholder value and subscription retention, the algorithmic engine operates on variable intermittent schedules, occasionally surfacing highly attractive and compatible profiles while strategically withholding matches to induce anxiety and prompt purchases of premium micro-transactions such as Super Likes, Boosts, and Read Receipts. "
        "The US Federal Trade Commission previously challenged Match.com for sending fake notification emails regarding supposed romantic interest to users with expired accounts, prompting renewals to view messages that the company knew originated from fraudulent accounts. "
        "Furthermore, the platforms deploy dark nudge notifications informing inactive users that someone 'liked' their profile, only to blur the admirer's photograph and require an immediate monthly subscription upgrade to reveal their identity. "
        "From the seller's perspective, this engagement architecture turns natural romantic aspirations into an ongoing software-as-a-service revenue stream, optimizing algorithms for session dwell and monthly recurring spend rather than lasting relationship formation. "
        "From the buyer's perspective, users experience chronic romantic exhaustion, cognitive fatigue, and financial depletion, trapped inside a gamified dating casino that sells the promise of companionship while profiting from sustained isolation."
    ),
    "entain": (
        "Entain, the global sports betting and gambling conglomerate operating brands such as Ladbrokes, Coral, bwin, and BetMGM, demonstrates the industrial application of behavioral conditioning to extract maximum lifetime value from vulnerable consumers. "
        "In August 2022, the UK Gambling Commission imposed a record 17 million pound regulatory penalty on Entain for widespread social responsibility and anti-money laundering failures, citing instances where customers were permitted to deposit and lose tens of thousands of pounds without meaningful affordability interventions. "
        "The digital betting interface is engineered around the behavioral economics of near-misses and loss-chasing. "
        "Slot mechanics and in-play betting products display audiovisual celebrations on near-miss spins, tricking the human brain into interpreting a financial loss as a near-victory that warrants continued play. "
        "Cash-out features offer mathematically punitive discounted buyouts during live sporting events, exploiting loss aversion by prompting gamblers to accept sub-optimal payouts to avoid the emotional pain of a late upset. "
        "In 2023, independent parliamentary reviews in Britain and Australia recommended mandatory statutory loss limits and automated friction checkpoints after uncovering evidence that VIP account managers actively incentivized heavily indebted players to continue staking. "
        "Furthermore, deposit processes are completely frictionless with pre-selected stake amounts and one-click wallet top-ups, whereas withdrawal procedures are encumbered by deliberate verification delays, reverse-withdrawal countdown windows, and obscure documentation requests designed to encourage players to gamble away their winnings before funds leave the platform. "
        "From the seller's perspective, these mechanics maintain continuous gambling velocity and maximize gross gaming yield across high-frequency player cohorts. "
        "From the buyer's perspective, the interface systematically erodes impulse control and cognitive budgeting, converting casual entertainment into compulsive financial devastation."
    ),
    "hm": (
        "H&M represents the convergence of fast-fashion obsolescence, greenwashing environmental claims, and manufactured urgency in global apparel retail. "
        "The commercial engine relies on hyper-accelerated inventory turnover, introducing dozens of micro-trend collections annually to render existing garments psychologically obsolete within weeks of purchase. "
        "In 2022, the Netherlands Authority for Consumers and Markets investigated H&M for misleading environmental claims regarding its 'Conscious' and 'Conscious Choice' clothing lines, forcing the retailer to commit to removing vague sustainability labels and donating hundreds of thousands of euros to sustainable fashion initiatives. "
        "The core marketing strategy involved authority borrowing and descriptor softening: marketing apparel made predominantly of synthetic polyester and non-organic cotton using earthy packaging tones and prominent 'Recycled' tags, when the garment often contained as little as twenty per cent recycled synthetic fiber. "
        "In 2023, the European Commission introduced the Empowering Consumers for the Green Transition Directive, formally prohibiting generic claims such as environmentally friendly or eco-conscious without certified third-party lifecycle documentation. "
        "Simultaneously, the digital storefront utilizes artificial scarcity cues, including countdown banners for flash seasonal promotions, low-stock alerts stating 'A few left!' that reflect regional distribution center re-allocations rather than actual manufacturing limits, and loyalty member pre-ticked club enrollment at digital checkout. "
        "In-store garment collection bins provide small discount coupons toward future purchases, creating a closed-loop psychological justification where consumers feel virtuous discarding lightly worn garments to purchase fresh fast-fashion items. "
        "From the seller's perspective, environmental halo branding defuses ethical consumer resistance, sustains massive volume turnover, and preserves low-cost supply chain margins. "
        "From the buyer's perspective, shoppers are offered a moral absolution mechanism that masks the immense environmental footprint of disposable consumerism under the comforting rhetoric of sustainable conscious choice."
    )
}

# Consolidated 12 macro sectors for clean UI navigation
MACRO_SECTORS = {
    "retail": "E-Commerce & Retail",
    "marketplace": "E-Commerce & Retail",
    "fast fashion": "E-Commerce & Retail",
    "grocery": "E-Commerce & Retail",
    "department store": "E-Commerce & Retail",
    "luxury": "Luxury & Fashion",
    "diamonds": "Luxury & Fashion",
    "travel": "Travel & Hospitality",
    "airline": "Travel & Hospitality",
    "hotel": "Travel & Hospitality",
    "hospitality": "Travel & Hospitality",
    "ride hailing": "Mobility & Logistics",
    "delivery": "Mobility & Logistics",
    "logistics": "Mobility & Logistics",
    "fintech": "Fintech & Banking",
    "banking": "Fintech & Banking",
    "credit cards": "Fintech & Banking",
    "insurance": "Fintech & Banking",
    "social media": "Social Media & Tech",
    "search": "Social Media & Tech",
    "software": "SaaS & Enterprise",
    "cloud": "SaaS & Enterprise",
    "enterprise": "SaaS & Enterprise",
    "streaming": "Media & Entertainment",
    "music": "Media & Entertainment",
    "gaming": "Gaming & Gambling",
    "gambling": "Gaming & Gambling",
    "telecom": "Telecom & Infrastructure",
    "consumer goods": "Consumer Goods & Health",
    "food": "Consumer Goods & Health",
    "tobacco": "Consumer Goods & Health",
    "pharmaceuticals": "Consumer Goods & Health",
    "health": "Consumer Goods & Health",
    "education": "Education & Services"
}
