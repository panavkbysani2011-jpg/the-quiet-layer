#!/usr/bin/env python3
"""Companies 74 and 75: Procter and Gamble, Unilever.

Two mechanisms left, and they are a pair.

Self reported delivery is the Flipkart problem with the parties swapped. There
the regulator asked the seller to grade itself; here the seller of attention
defines the unit of attention, counts it and reports the count to the buyer.
It is in this catalogue because the buyer in that transaction had seven billion
dollars a year and chose to run the test, which almost nobody in these files
has ever done.

Rename retained product is the single clearest test of the thesis the whole
collection has been building. A rule prohibits a word. The word is removed.
Everything else, including the belief, stays. It is also the only new entry in
this round with a published potency, because it has been measured four times in
four countries and the answer was the same every time.

This batch also closes the last orphan. Invented condition, 1921, cited by no
company across seventy three files, lands on Febreze.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _add import add

TACTICS = [
    {
        "id": "self-reported-delivery",
        "name": "Self reported delivery",
        "layer": "structure",
        "year": 1996,
        "year_confidence": "approximate",
        "mechanism": "The seller of attention defines the unit of attention, counts it, and reports the count to the buyer. Every figure the buyer could use to judge whether the purchase worked is produced by the party being judged.",
        "how": "An impression is defined by a trade body whose members sell impressions. The platform logs it, applies its own filter for fraudulent traffic and reports the total. The buyer holds no instrument of its own, so a dispute about whether anything was seen becomes a dispute about whose log to believe.",
        "ancestor": "proxy-independence",
        "ancestor_note": "Proxy independence funds a body that carries the seller's message under its own letterhead, so a claim gains a source. This funds a body that writes the definition the seller's performance will be measured against. The letterhead is not carrying the claim, it is setting the test.",
        "origin": "Display advertising from the mid 1990s, when the impression became the unit of trade and the serving, counting and reporting of impressions all sat with the party selling the space.",
        "example_global": "On 29 January 2017 Marc Pritchard, chief brand officer of the largest advertiser in the world, told the Interactive Advertising Bureau's annual leadership meeting that the industry had a media supply chain that was murky at best and fraudulent at worst, with too many players grading their own homework. He set five conditions for continuing to buy: one accredited viewability standard, third party verification accredited by the Media Rating Council, certification against fraud, agency contracts open to audit, and withdrawal of spending from anyone who refused.",
        "example_india": "India measures television audiences through the Broadcast Audience Research Council, an industry body owned by the broadcasters, advertisers and agencies it measures. In October 2020 it suspended ratings for the entire news genre after Mumbai police alleged that panel homes had been bribed; its own former chief executive was later named in a chargesheet. Ratings for individual news channels resumed on 17 March 2022, about seventeen months later. There is no equivalent instrument for digital advertising in India at all.",
        "potency": {
            "status": "observational",
            "summary": "Procter and Gamble cut digital spending by more than 100 million dollars between April and June 2017 and by about 200 million across the year, reducing spend with several large platforms by 20 to 50 per cent. Its chief financial officer told investors the cut produced no negative impact on the growth rate, and the following year the company reported that reallocating the money raised total reach by 10 per cent. There is no control group, so this is a before and after comparison inside one firm. Its weight comes from the direction of the incentive: the party with the strongest reason to find an effect reported none.",
            "source": "Procter and Gamble disclosures to investors, 2017, and Marc Pritchard at the Association of National Advertisers media conference, March 2018"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session in a reduced form. Show the same audience figure attributed once to the platform selling the advertisement and once to an independent auditor, and record how much each group believes it.",
        "law": {
            "india": {"status": "restricted", "ref": "Policy Guidelines for Television Rating Agencies in India, Ministry of Information and Broadcasting, 10 January 2014, which require registration and limit cross holdings between a rating agency and the broadcasters it measures. Nothing comparable exists for digital advertising."},
            "eu": {"status": "restricted", "ref": "Articles 26 and 39 of Regulation (EU) 2022/2065, requiring per advertisement disclosure and a public advertisement repository for very large platforms, and Article 37, which requires those platforms to submit to independent annual audits."},
            "uk": {"status": "grey", "ref": "No statutory requirement for independent verification of advertising delivery. The position rests on industry self regulation through JICWEBS and on the Advertising Standards Authority, which rules on content rather than on counting."},
            "us": {"status": "legal", "ref": None}
        },
        "first_named": None,
        "note": "The same shape as self certified compliance in the Flipkart file, with the parties swapped. There a regulator asked sellers to grade themselves for the benefit of shoppers. Here sellers grade themselves for the benefit of a buyer, and the buyer is not a household but a brand manager with a budget. The difference that matters is that this buyer could afford to run the test, and the result of running it was that 200 million dollars of the purchase turned out to be doing nothing measurable.",
        "law_family": "consumer"
    },
    {
        "id": "rename-retained-product",
        "name": "Rename retained product",
        "layer": "brand",
        "year": 2003,
        "year_confidence": "documented",
        "mechanism": "A rule prohibits a word. The word is removed and the product, the price, the shelf position and the belief the word carried all stay exactly where they were.",
        "how": "The banned term is replaced by a colour, a near synonym or a new brand name chosen to be read the same way. Buyers who knew the old name map the new one onto it. Buyers who did not read the replacement as intended, because the replacement was selected for that.",
        "ancestor": "descriptor-softening",
        "ancestor_note": "Descriptor softening puts a comparative adjective on the pack that asserts nothing testable, and the buyer supplies the meaning. This is what happens on the day that adjective is prohibited. The parent entry was first named in 2003 and the child appeared the same year, on the same packs, carrying the same meaning in a different medium.",
        "origin": "Cigarette manufacturers, after Article 7 of Directive 2001/37/EC prohibited low tar, light, ultra light and mild in the European Union with effect from 30 September 2003.",
        "example_global": "Marlboro Light became Marlboro Gold, Marlboro Mild became Marlboro Blue and Marlboro Ultra Light became Marlboro Silver. Researchers at the Harvard School of Public Health found that filter ventilation, the physical property that makes a cigarette light, was unchanged in each category after the renaming, and that no application had been made for the renamed products to be assessed as new products. A Philip Morris brochure issued to retailers read: some cigarette and smokeless packaging is changing, but the product remains the same. For trade use only, not to be shown or distributed to consumers.",
        "example_india": "On 25 June 2020 Hindustan Unilever said it would remove fair, fairness, white and whitening from the marketing of its skin care range, and on 2 July it renamed Fair and Lovely as Glow and Lovely, with the men's range becoming Glow and Handsome. No change of formulation was announced. The brand had been on sale in India since the mid 1970s, holds the largest share of the Indian skin cream market and takes over 2,000 crore rupees a year.",
        "potency": {
            "status": "published",
            "summary": "Measured repeatedly and the answer does not move. One year after the American prohibition took effect, 92 per cent of smokers said identifying their usual brand was somewhat or very easy, with 82 per cent saying very easy. Across more than 8,000 smokers in four countries, smokers of gold, silver, blue and purple brands were more likely than smokers of red or black brands to believe their own brand might be less harmful. A survey of 21,600 smokers between 2002 and 2009 found the prohibitions produced only a short lived fall in the false belief, which the authors attributed largely to the public education campaigns that accompanied them rather than to the prohibitions themselves.",
            "source": "Connolly and Alpert, Tobacco Control, March 2013; Mutti, Hammond, Borland, Cummings, O'Connor and Fong, Addiction 106(6), 2011, 1166 to 1175; Yong and others, Addiction, 2011"
        },
        "visibility": None,
        "testable": True,
        "scenario": None,
        "testable_note": "Testable in one session and one of the cleanest designs available. Show two groups the same product under the prohibited name and under its replacement, and ask which is milder, safer or lighter.",
        "law": {
            "india": {"status": "grey", "ref": "The Advertising Standards Council of India guidelines on advertising skin lightening and fairness products, effective 2014, prohibit communicating discrimination or reinforcing negative stereotyping on the basis of skin colour, but reach the advertisement rather than the name. The schedule to the Drugs and Magic Remedies (Objectionable Advertisements) Act 1954 does not list fairness of skin, and a 2020 draft amendment that would have added it, with imprisonment of up to five years, was not enacted."},
            "eu": {"status": "banned", "ref": "Article 13 of Directive 2014/40/EU, which prohibits any element on tobacco packaging suggesting that a product is less harmful, and expressly extends to colours and figurative signs as well as to texts. This is the earlier word ban of 2003 being rewritten to reach its own replacement."},
            "uk": {"status": "banned", "ref": "The Standardised Packaging of Tobacco Products Regulations 2015, in force 20 May 2016, which removed colour, typeface and brand imagery from cigarette packaging entirely, leaving only the name in a prescribed font."},
            "us": {"status": "restricted", "ref": "Section 911 of the Family Smoking Prevention and Tobacco Control Act 2009, which prohibited light, mild and low from June 2010 and requires authorisation for modified risk claims. The colours were not reached and the Harvard study found the renamed products were never submitted for assessment."}
        },
        "first_named": 2014,
        "note": "The three jurisdictions that have tried this learned the same thing in sequence and at different speeds. The European Union prohibited the words in 2003, watched them become colours, and in 2014 rewrote the rule to cover colours and figurative signs. The United Kingdom went further in 2016 and removed the design. The United States prohibited the words in 2010 and has not reached the colours. India has no rule naming the claim at all, and the renaming there was voluntary, announced in the same week as two competitors and three weeks into a global protest movement.",
        "law_family": "consumer"
    },
]

COMPANIES = [
    {
        "id": "pg",
        "name": "Procter and Gamble",
        "sector": "Consumer goods",
        "reach": "The largest advertiser in the world by historical spend, with advertising costs of 7.1 billion dollars in 2017. Around five billion people use its brands.",
        "founded": 1837,
        "why_here": "Seventy three files have asked what a buyer can see. This one asks what the person buying the persuasion can see, and the answer turned out to be almost nothing. In 2017 the biggest advertiser on earth said publicly that the companies selling it attention were grading their own homework, cut 200 million dollars of spending to find out whether it mattered, and reported that it did not.",
        "layers": {
            "brand": "Fifty or so brands that most households could not name as a single company, which is deliberate: the portfolio competes with itself on the shelf and the parent carries no risk.",
            "language": "Nose blindness. Odour events. Named conditions in the company's own vocabulary, reported to the press as findings about how homes smell.",
            "pricing": "Premium against private label across almost every category, defended by advertising rather than by formulation, which is why the question of whether advertising works is the whole business.",
            "structure": "A media supply chain the company described as murky at best, where the agency, the exchange, the platform and the verifier were in some cases the same group.",
            "interface": "A mobile newsfeed on which the company's own measured average viewing time for an advertisement was 1.7 seconds.",
            "story": "The daily serial. The company funded and produced fifteen minute radio dramas from 1933, which is how soap operas got their name, and ran one of them for seventy two years."
        },
        "findings": [
            {
                "tactic": "self-reported-delivery",
                "grade": "documented",
                "evidence": "Speaking at the Interactive Advertising Bureau's annual leadership meeting on 29 January 2017, Marc Pritchard said the industry had a media supply chain that was murky at best and fraudulent at worst, with poor standards adoption, too many players grading their own homework, too many hidden touches and too many holes to allow criminals to rip us off. He set five conditions: a single viewability standard, third party verification accredited by the Media Rating Council, certification against fraud through the Trustworthy Accountability Group, agency contracts transparent and open to audit, and withdrawal of spending from any supplier that declined.",
                "source": "Transcript of Marc Pritchard's address to the IAB Annual Leadership Meeting, 29 January 2017, reported by CNBC and AdAge."
            },
            {
                "tactic": "self-reported-delivery",
                "grade": "documented",
                "evidence": "The company then measured what the spending was producing. The average viewing time for one of its advertisements in a mobile newsfeed was 1.7 seconds, which Pritchard described as little more than a glance. It cut digital spending by more than 100 million dollars between April and June 2017 and by about 200 million across the year, reduced spend with several large platforms by 20 to 50 per cent, and cut the number of sites it advertised on from roughly 1,565 to roughly 1,251 between January and August, eventually working from a list of about 200 verified partners.",
                "source": "Reuters, 1 March 2018, reporting Pritchard at the Association of National Advertisers media conference; MediaRadar site counts for January to August 2017."
            },
            {
                "tactic": "self-reported-delivery",
                "grade": "documented",
                "evidence": "The result is the part worth keeping. Chief financial officer Jon Moeller told investors that cutting the spending had produced no negative impact on the growth rate, which the company read as evidence that the money had been largely ineffective. Reallocating it raised total reach by 10 per cent. Overall advertising costs barely moved, from 7.2 billion dollars in 2016 to 7.1 billion in 2017, so this was a reallocation rather than a saving, and the measured outcome was that the reallocation was free.",
                "source": "Procter and Gamble fourth quarter results commentary, July 2017; Marc Pritchard, Association of National Advertisers, March 2018."
            },
            {
                "tactic": "invented-condition",
                "grade": "observed",
                "evidence": "Febreze launched in 1996 as an odour eliminator and sold poorly, because a household that cannot smell its own house does not believe it has a problem. The 2014 campaign solved that by naming the problem. Nose blindness is the proposition that your home smells and you are the only person who cannot tell, which converts the absence of a symptom into evidence of the condition. The company reports research finding that 74 per cent of Americans are concerned about how their homes smell, and uses the internal term odour events for the moments its products are sold against.",
                "source": "Febreze noseblind campaign, 2014; Procter and Gamble North America air care research cited in the Wall Street Journal, 2021."
            },
            {
                "tactic": "manufactured-ritual",
                "grade": "documented",
                "evidence": "The company sponsored and produced daily fifteen minute radio dramas from 1933, beginning with Ma Perkins, and the genre took its name from the soap manufacturers who paid for it. Guiding Light ran from 1937 to 2009, seventy two years, which makes it the longest running drama in broadcast history. The product was not placed inside the story. The story was the appointment, the appointment was daily, and the brand owned the appointment.",
                "source": "Broadcast histories of Ma Perkins and Guiding Light; Procter and Gamble Productions corporate records."
            },
            {
                "tactic": "proxy-independence",
                "grade": "documented",
                "evidence": "The standard the company demanded was itself written by the sellers' trade body. The Media Rating Council viewability threshold counts an advertisement as viewable if at least half its pixels are on screen for one second, or two seconds for video. That is a definition of having been seen that almost no human act of reading would satisfy, and it is the definition the buyer accepted as the improvement. At the time of the speech neither of the two largest platforms held full accreditation for all of their advertising products.",
                "source": "Media Rating Council viewability standard; contemporary reporting on platform accreditation status, 2017."
            }
        ],
        "cost": {
            "headline": "No penalty. The buyer enforced the rule itself, with its own money",
            "detail": "No regulator in any of the four jurisdictions required any of this. There was no finding, no fine and no order. The change came from one customer withdrawing spending and saying publicly why, and by December 2017 Pritchard assessed the industry as about 80 per cent of the way through the changes he had asked for. The Media Rating Council accreditation step was still outstanding."
        },
        "reading": "This is the only file in the collection where the person being persuaded had enough money to run the experiment, and it is worth being precise about what the experiment found. It did not find that advertising does not work. It found that 200 million dollars of a particular kind of advertising, bought through a chain in which the seller defined the unit, counted the unit and reported the count, produced no measurable change in the growth rate of the company buying it. The chief financial officer said so to investors, which is the one audience a company cannot comfortably mislead. Then the money went into channels with verified reach and total reach rose by 10 per cent, so the finding is not that the spending was wasted in general but that it was wasted there. Read that next to the Flipkart file, because the two are the same object seen from opposite sides. In India a regulator told platforms to examine themselves against thirteen named practices and publish the answer, and got back twenty six sentences saying yes. Here a buyer was told by the platforms how many people had seen its advertisements, and the figure was produced by the platforms. Six words from the speech do the work: too many players grading their own homework. The difference between the two cases is not the mechanism, it is the remedy available. A shopper cannot audit a checkout. A company spending seven billion dollars a year can, and did, and the method that beat the problem was not a disclosure requirement but a withdrawal of custom with the reason stated in public. The second half of the file is older and sharper. Febreze is the entry that finally gives invented condition a company, after seventy three files in which the oldest surviving method in the language layer had no owner. The 1921 original named halitosis and sold the cure. The 2014 version is harder, because it names a condition whose defining feature is that the sufferer cannot detect it. Nose blindness cannot be disconfirmed by the buyer, since the buyer's inability to smell anything is the symptom. That is puffery shelter built out of biology rather than out of grammar, and there is no rule anywhere against it. One correction belongs on the record. This catalogue dates disguised advertisement to 1998 and the online native advertisement. Ma Perkins went out in 1933, paid for and produced by a soap company, and Guiding Light ran for seventy two years on the same arrangement. The 1998 date describes a medium, not a method, and it should be revisited before this is submitted."
    },
    {
        "id": "unilever",
        "name": "Unilever",
        "sector": "Consumer goods",
        "reach": "Around 400 brands sold in 190 countries. Hindustan Unilever is one of India's largest listed consumer companies and Glow and Lovely is the largest selling skin cream in the country.",
        "founded": 1929,
        "why_here": "The thesis this catalogue has spent seventy four files assembling is that a rule naming a word reaches the word. This is the file where that is not an inference. A word was prohibited, the word was removed, nothing else changed, and four separate studies went and measured whether the belief the word carried had gone with it. It had not.",
        "layers": {
            "brand": "Two brands in the same portfolio selling opposite propositions to the same household, which is only a contradiction if you think a company sells a view rather than a product.",
            "language": "Fair became Glow. One syllable swapped for one syllable, in a market where glow has meant the same thing as fair since at least 2014.",
            "pricing": "A sachet priced for a daily wage, which is what put a skin cream into households that buy shampoo one wash at a time.",
            "structure": "A shade card printed on the pack, so the buyer could track progress against a scale the seller had drawn. It was withdrawn before the rename rather than with it.",
            "interface": "The pack face. For a product bought in a kirana shop in under ten seconds, the pack is the entire interface and the name is most of the pack.",
            "story": "The job interview, the marriage proposal, the audition. Three decades of advertising in which the outcome was always social and the obstacle was always the applicant's skin."
        },
        "findings": [
            {
                "tactic": "rename-retained-product",
                "grade": "documented",
                "evidence": "On 25 June 2020 Hindustan Unilever said it would remove the words fair, fairness, white and whitening from the marketing of its skin care range. On 2 July it announced that Fair and Lovely would be renamed Glow and Lovely and the men's range Glow and Handsome. The statements addressed the name and the vocabulary of the advertising. No change of formulation was announced then or since, and the company's own framing was that future innovations would deliver on the new proposition, which places any product change after the renaming rather than with it.",
                "source": "Hindustan Unilever statements of 25 June and 2 July 2020; Reuters and The Hindu BusinessLine reporting of 2 July 2020."
            },
            {
                "tactic": "rename-retained-product",
                "grade": "audit",
                "evidence": "The replacement word was not new and was not chosen at random. The Advertising Standards Council of India's 2014 guidelines on skin lightening advertising prohibited communicating discrimination or reinforcing negative stereotyping on the basis of skin colour, and the brand's advertising shifted towards glow from that point, dropping depictions of radical change in skin tone and withdrawing the shade card before the rename rather than as part of it. By 2020 the substitute had already been running in the market for six years, which means the rename did not require the buyer to learn anything.",
                "source": "ASCI Guidelines for Advertising of Skin Lightening or Fairness Improvement Products, effective 2014, and contemporary analysis of the brand's advertising from 2014 onwards."
            },
            {
                "tactic": "rename-retained-product",
                "grade": "documented",
                "evidence": "The sequence matters because it dates the pressure rather than the policy. The announcement came in the same week as two competitors: Johnson and Johnson said on 19 June 2020 that it would stop selling skin whitening creams worldwide, and L'Oreal said on 26 June that it would remove white, fair and light from its product names. Emami then threatened legal action against Hindustan Unilever over the name Glow and Handsome, which it had applied to its own men's fairness cream the previous week. Three companies arrived at the same replacement word within days of each other and two of them went to law over it.",
                "source": "Forbes, 2 July 2020; Reuters, 2 July 2020."
            },
            {
                "tactic": "idealised-imagery",
                "grade": "audit",
                "evidence": "The 2014 guidelines were written against a specific advertising form rather than against a claim. They prohibit showing people with darker skin as unhappy, depressed or disadvantaged, and require that advertising not reinforce negative stereotyping on the basis of colour. Three decades of campaigns for the brand had used exactly that structure: a job interview, a marriage proposal or an audition in which the applicant's skin is the obstacle and the cream is the resolution. The rule reached the depiction. It did not reach the product or the proposition.",
                "source": "ASCI Guidelines effective 2014 and the consumer complaints council decisions applying them."
            },
            {
                "tactic": "unverifiable-virtue",
                "grade": "observed",
                "evidence": "The same portfolio carries the Dove Campaign for Real Beauty, running since 2004 on the proposition that the beauty industry manufactures the dissatisfaction it sells against, and in March 2021 Unilever removed the word normal from the packaging of its personal care brands. Both were presented as positions on beauty standards. Neither was presented as a position on the product that holds the largest share of the Indian skin cream market, and the company has given the reason openly: a spokesperson said halting production of skin lightening products altogether risked an influx of unsafe alternatives.",
                "source": "Dove Campaign for Real Beauty materials from 2004; Unilever Positive Beauty announcement of March 2021; Unilever statement to Forbes, 2 July 2020."
            },
            {
                "tactic": "descriptor-softening",
                "grade": "court",
                "evidence": "The parent method has already been reached in this catalogue by the Philip Morris file, where a comparative adjective on a cigarette pack was prohibited in three of the four jurisdictions. What the tobacco cases establish, and what makes this file more than an Indian advertising dispute, is the measured answer to what happens next. One year after the American prohibition, 92 per cent of smokers said identifying their usual brand remained somewhat or very easy, and the filter ventilation of each renamed variant was unchanged.",
                "source": "Connolly and Alpert, Tobacco Control, March 2013, cross referenced to the Philip Morris file."
            }
        ],
        "cost": {
            "headline": "Zero, in a market the company still leads",
            "detail": "No Indian regulator required the change, no penalty was imposed and no finding was made. The 2014 guidelines are self regulatory and reach the advertisement rather than the product. The 2020 draft amendment to the Drugs and Magic Remedies (Objectionable Advertisements) Act 1954, which would have added fairness of skin to the schedule of prohibited claims with imprisonment of up to five years, was not enacted. The brand continues to take over 2,000 crore rupees a year."
        },
        "reading": "This is the last file in the catalogue and it is the one that tests the catalogue. Every reading since the De Beers entry has circled the same claim: a rule that names a word reaches the word and stops. That has mostly been an inference drawn from what regulators wrote and what companies did next. Here it is a measurement, taken four times, in four countries, by people who had no stake in this argument. The European Union prohibited light and mild on cigarette packs from September 2003. The manufacturers replaced them with gold, blue and silver. Harvard researchers then checked the one physical property that makes a cigarette light, the percentage of filter ventilation, and found it unchanged in every renamed variant, with no application made to have the renamed products assessed. A year after the American prohibition, 92 per cent of smokers said finding their usual brand was still easy and 82 per cent said very easy. Across four countries and eight thousand smokers, people who bought gold, silver, blue and purple packs were more likely to think their own brand might be less harmful than people who bought red and black. And a survey of twenty one thousand six hundred smokers over seven years found the prohibitions produced only a short lived fall in the belief, which the authors attributed mainly to the education campaigns that ran alongside them. The rule removed the word. The word was not what was doing the work. Set the Indian case next to that and the shape is identical with one jurisdiction's worth of difference. Fair and Lovely had been sold here since the mid 1970s. In 2014 a self regulatory body reached the advertisement, prohibiting depictions of darker skin as a disadvantage, and the brand moved from fair to glow, dropped the dramatic before and after, and withdrew the shade card. By the time the name formally changed in July 2020 the substitute had been running for six years, so nothing had to be explained to anybody. The company announced a change of name and a change of vocabulary. It did not announce a change of formulation. The men's name was contested in court by a competitor within a week. Nobody required any of it. What distinguishes the two is what the rule did afterwards. The European Union watched the colours arrive and in 2014 rewrote Article 13 to cover colours and figurative signs as well as texts, which is the only instance in this entire collection of a rule being amended specifically to reach its own evasion. The United Kingdom went further in 2016 and removed the pack design. The United States prohibited the words in 2010 and has not moved since. India has not named the claim at all: the 2020 draft that would have added fairness of skin to a 1954 Act was never enacted, so the only instrument reaching this product is a voluntary code about pictures. Seventy five company files, and the clearest finding in all of them is the cheapest to state. Name a word and you get a new word. Name a design and you reach a design. The only jurisdiction that has ever closed this loop did it by writing the second rule eleven years after the first, which is a reasonable estimate of how long it takes anybody to notice."
    },
]

add(TACTICS, COMPANIES)
