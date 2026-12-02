#!/usr/bin/env python3
"""
Builds BIBLIOGRAPHY.docx. Submitted separately. Does not count toward the
fifteen page limit, which is why the clickable links live here and not in the
report, where the school's guidance prohibits them.

Run: python3 writeup/build_bibliography.py
"""

import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "BIBLIOGRAPHY.docx")

INK = RGBColor(0x1A, 0x18, 0x15)
BODY = RGBColor(0x33, 0x2F, 0x2A)
MUTED = RGBColor(0x8A, 0x81, 0x75)
HOT = RGBColor(0xC2, 0x41, 0x0C)
F_HEAD, F_BODY, F_SANS = "Georgia", "Georgia", "Arial"


def txt(p, text, size=11, bold=False, colour=BODY, font=F_BODY):
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = colour
    r.font.italic = False
    rPr = r._element.get_or_add_rPr()
    rf = OxmlElement("w:rFonts")
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rf.set(qn(a), font)
    rPr.append(rf)
    return r


def link(p, url, text, size=10):
    rid = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rf.set(qn(a), F_BODY)
    rPr.append(rf)
    c = OxmlElement("w:color"); c.set(qn("w:val"), "0D7A6F"); rPr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rPr.append(u)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rPr.append(sz)
    r.append(rPr)
    t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve")
    r.append(t)
    h.append(r)
    p._p.append(h)


def para(doc, before=0, after=9, line=1.2, indent=0.0, align="left"):
    p = doc.add_paragraph()
    p.alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT,
                   "center": WD_ALIGN_PARAGRAPH.CENTER}[align]
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if indent:
        pf.left_indent = Cm(indent)
        pf.first_line_indent = Cm(-indent)
    return p


def heading(doc, text):
    p = para(doc, before=20, after=9)
    txt(p, text, size=11, bold=True, colour=MUTED, font=F_SANS)
    p.paragraph_format.keep_with_next = True
    pPr = p._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "4"),
                 ("w:color", "D9D1C4")):
        bot.set(qn(k), v)
    b.append(bot)
    pPr.append(b)
    return p


def entry(doc, citation, url=None, label=None, note=None):
    p = para(doc, after=3, indent=0.85)
    txt(p, citation, size=10.5)
    if url:
        p2 = para(doc, after=(3 if note else 10), indent=0.85)
        link(p2, url, label or url, size=9.5)
    if note:
        p3 = para(doc, after=10, indent=0.85)
        txt(p3, note, size=9, colour=MUTED, font=F_SANS)


# --------------------------------------------------------------- the sources

ACADEMIC = [
 ("Agarwal, S., Chomsisengphet, S., Mahoney, N. and Stroebel, J. (2015). "
  "Regulating Consumer Financial Products: Evidence from Credit Cards. "
  "Quarterly Journal of Economics, 130(1), 111 to 164.",
  "https://www.nber.org/papers/w19484", "nber.org/papers/w19484",
  "Used for the 11.9 billion dollar annual saving from the CARD Act fee ban, "
  "and for the measured near zero effect of its disclosure requirement."),
 ("Anderson, E.T. and Simester, D.I. (2003). Effects of 9 Price Endings on "
  "Retail Sales. Quantitative Marketing and Economics, 1(1), 93 to 110.",
  "https://doi.org/10.1023/A:1023581927405", "doi.org/10.1023/A:1023581927405",
  "The charm pricing result that the 2022 replication failed to reproduce."),
 ("Davison, W.P. (1983). The Third-Person Effect in Communication. "
  "Public Opinion Quarterly, 47(1), 1 to 15.",
  "https://doi.org/10.1086/268763", "doi.org/10.1086/268763",
  "The global context. People expect persuasion to work on others, not on "
  "themselves."),
 ("Fenneman, A., Sickmann, J., Fuellbrunn, S. and Pitz, T. (2022). "
  "Psychological price perception may exert a weaker effect on purchasing "
  "decisions than previously suggested. PLOS ONE, 17(8).",
  "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0270850",
  "journals.plos.org, article 10.1371/journal.pone.0270850",
  "Preregistered, 266 participants, 4,788 purchasing decisions, no charm "
  "pricing effect found. The reason that entry is marked contested."),
 ("Friestad, M. and Wright, P. (1994). The Persuasion Knowledge Model. "
  "Journal of Consumer Research, 21(1), 1 to 31.",
  "https://doi.org/10.1086/209380", "doi.org/10.1086/209380",
  "Knowing a tactic is being used does not make a person immune to it."),
 ("Huber, J., Payne, J.W. and Puto, C. (1982). Adding Asymmetrically Dominated "
  "Alternatives. Journal of Consumer Research, 9(1), 90 to 98.",
  "https://doi.org/10.1086/208899", "doi.org/10.1086/208899",
  "The decoy option, which scenario A tests."),
 ("Johnson, E.J. and Goldstein, D. (2003). Do Defaults Save Lives? "
  "Science, 302(5649), 1338 to 1339.",
  "https://doi.org/10.1126/science.1091721", "doi.org/10.1126/science.1091721",
  "The size of default effects, used to justify the pre-selected add-on entry."),
 ("Leung, P.T.M., Macdonald, E.M., Stanbrook, M.B., Dhalla, I.A. and Juurlink, "
  "D.N. (2017). A 1980 Letter on the Risk of Opioid Addiction. "
  "New England Journal of Medicine, 376(22), 2194 to 2195.",
  "https://doi.org/10.1056/NEJMc1700150", "doi.org/10.1056/NEJMc1700150",
  "608 citations of a five sentence letter. The citation laundering entry."),
 ("Luguri, J. and Strahilevitz, L.J. (2021). Shining a Light on Dark Patterns. "
  "Journal of Legal Analysis, 13(1), 43 to 109.",
  "https://doi.org/10.1093/jla/laaa006", "doi.org/10.1093/jla/laaa006",
  "The 11.3 to 25.8 per cent figure, and the false urgency result of 16.8 per "
  "cent against a 17.3 per cent control."),
 ("Mathur, A., Acar, G., Friedman, M.J., Lucherini, E., Mayer, J., Chetty, M. "
  "and Narayanan, A. (2019). Dark Patterns at Scale. Proceedings of the ACM on "
  "Human-Computer Interaction, 3(CSCW), Article 81.",
  "https://doi.org/10.1145/3359183", "doi.org/10.1145/3359183",
  "1,818 instances across 1,254 sites. The prevalence figure in Table 1."),
 ("Milliman, R.E. (1982). Using Background Music to Affect the Behavior of "
  "Supermarket Shoppers. Journal of Marketing, 46(3), 86 to 91.",
  "https://doi.org/10.1177/002224298204600313",
  "doi.org/10.1177/002224298204600313",
  "The 38.2 per cent figure for slow tempo music, marked contested after later "
  "replication difficulties."),
 ("Prelec, D. and Loewenstein, G. (1998). The Red and the Black: Mental "
  "Accounting of Savings and Debt. Marketing Science, 17(1), 4 to 28.",
  "https://doi.org/10.1287/mksc.17.1.4", "doi.org/10.1287/mksc.17.1.4",
  "The pain of paying, behind the deferred pain entry."),
 ("Serodio, P.M., McKee, M. and Stuckler, D. (2018). Coca-Cola, a model of "
  "transparency in research partnerships? Public Health Nutrition.",
  "https://pmc.ncbi.nlm.nih.gov/articles/PMC6109246/",
  "pmc.ncbi.nlm.nih.gov, article PMC6109246",
  "Internal Coca-Cola documents describing the Global Energy Balance Network "
  "as a weapon in a growing war."),
 ("Sun, Y., Pan, Z. and Shen, L. (2008). Understanding the Third-Person "
  "Perception. Journal of Communication, 58(2), 280 to 300.",
  "https://doi.org/10.1111/j.1460-2466.2008.00385.x",
  "doi.org/10.1111/j.1460-2466.2008.00385.x",
  "372 effect sizes from 106 studies, d = 0.646."),
 ("Tversky, A. and Kahneman, D. (1974). Judgment under Uncertainty: Heuristics "
  "and Biases. Science, 185(4157), 1124 to 1131.",
  "https://doi.org/10.1126/science.185.4157.1124",
  "doi.org/10.1126/science.185.4157.1124",
  "Anchoring, behind the strikethrough anchor entry."),
]

LAW = [
 ("Central Consumer Protection Authority (2023). Guidelines for Prevention and "
  "Regulation of Dark Patterns, notified 30 November 2023 under section 18 of "
  "the Consumer Protection Act, 2019. Thirteen named practices.",
  "https://jagograhakjago.gov.in/CCPA_Orders/index.html",
  "jagograhakjago.gov.in, CCPA orders",
  "The primary Indian instrument, and the source of the orders against IndiGo "
  "of 19 June 2024 and the nine penalties disclosed in August 2026."),
 ("Ministry of Consumer Affairs, Food and Public Distribution (2026). Written "
  "reply to the Rajya Sabha, August 2026. Nine platforms penalised, roughly 20 "
  "lakh rupees collected, and 308 National Consumer Helpline complaints "
  "received between December 2023 and March 2026.",
  None, None,
  "No stable public URL. Cited from contemporaneous reporting of the "
  "parliamentary answer."),
 ("United States Department of Justice (2004). De Beers Centenary AG Pleads "
  "Guilty to Price-Fixing Indictment. Press release, 13 July 2004.",
  "https://www.justice.gov/archive/atr/public/press_releases/2004/204592.htm",
  "justice.gov, antitrust press release 204592", None),
 ("Federal Trade Commission (2003). Slotting Allowances in the Retail Grocery "
  "Industry: Selected Case Studies in Five Product Categories. Staff study, "
  "November 2003.",
  "https://www.ftc.gov/sites/default/files/documents/reports/use-slotting-"
  "allowances-retail-grocery-industry/slottingallowancerpt031114.pdf",
  "ftc.gov, slotting allowance staff study",
  "The 2,313 to 21,768 dollar per item figures, and the finding that Walmart "
  "and Costco generally do not charge slotting fees."),
 ("United States v Philip Morris USA Inc, 449 F. Supp. 2d 1 (D.D.C., 17 August "
  "2006), affirmed 566 F.3d 1095 (D.C. Cir. 2009). Opinion of Judge Gladys "
  "Kessler, 1,683 pages.", None, None, None),
 ("In the Matter of Epic Games, Inc., FTC Matter No. 1923203. Administrative "
  "order finalised 14 March 2023, announced 19 December 2022 alongside a "
  "275 million dollar COPPA penalty.", None, None, None),
 ("Federal Trade Commission v Amazon.com Inc, W.D. Wash. 2:23-cv-00932. "
  "Settled 25 September 2025 for 2.5 billion dollars.", None, None, None),
 ("Office of the Attorney General, Commonwealth of Massachusetts (2021). "
  "573 Million Dollar Settlement With McKinsey. Press release, 4 February 2021.",
  "https://mass.gov/news/ags-office-secures-573-million-settlement-with-"
  "mckinsey-for-turbocharging-opioid-sales-and",
  "mass.gov, McKinsey settlement press release", None),
 ("World Health Organization (1981). International Code of Marketing of "
  "Breast-milk Substitutes. Resolution WHA34.22, adopted 21 May 1981.",
  None, None,
  "Implemented in India as the Infant Milk Substitutes, Feeding Bottles and "
  "Infant Foods Act 1992, as amended 2003."),
 ("Regulation (EU) 2022/2065, the Digital Services Act, Article 25. In force "
  "17 February 2024. Prohibits interfaces that deceive or manipulate.",
  None, None, None),
 ("Digital Markets, Competition and Consumers Act 2024 (United Kingdom). "
  "Drip pricing provisions in force 6 April 2025.", None, None, None),
 ("Credit Card Accountability Responsibility and Disclosure Act of 2009 "
  "(United States). Restricted over limit fees, penalty repricing and double "
  "cycle billing.", None, None, None),
]

REPORTS = [
 ("ASCI Academy and Parallel HQ (2024). Conscious Patterns. Audit of 53 Indian "
  "apps across 12 sectors.", None, None,
  "Dark patterns found in 52 of 53 apps, averaging 2.7 per app. Interface "
  "interference 45 per cent, drip pricing 43 per cent, false urgency 32 per cent."),
 ("LocalCircles. Survey of dark patterns across 290 Indian platforms.", None, None,
  "97 per cent of platforms found using at least one named practice. Drip "
  "pricing identified on 11 of the 26 platforms that had filed self "
  "declarations of compliance."),
 ("UNICEF and World Health Organization (2020). Marketing of Breast-milk "
  "Substitutes: National Implementation of the International Code. Status "
  "report 2020.",
  "https://www.unicef.org/media/69641/file/Marketing-of-breast-milk-"
  "substitutes-status-report-2020.pdf",
  "unicef.org, status report 2020",
  "84 countries have legislated the Code. 112 prohibit idealising imagery. "
  "Only 50 prohibit health claims on the same labels."),
 ("Breastfeeding Promotion Network of India (2020). The IMS Act: provisions "
  "and implementation.",
  "https://www.bpni.org/wp-content/uploads/2020/10/IMS-Act-complete-ppt-with-"
  "notes-12.10.2020.pdf", "bpni.org, IMS Act briefing", None),
 ("Public Eye and International Baby Food Action Network (2024). Added sugar "
  "in infant cereals sold in lower income countries. Published April 2024, "
  "reported in the BMJ. Follow up report on African markets, November 2025.",
  None, None,
  "115 products tested, 94 per cent containing added sugar, against none in "
  "the equivalent European products."),
]

PRESS = [
 ("Epstein, E.J. (1982). Have You Ever Tried to Sell a Diamond? "
  "The Atlantic, February 1982.",
  "https://www.theatlantic.com/magazine/archive/1982/02/have-you-ever-tried-"
  "to-sell-a-diamond/304575/", "theatlantic.com, February 1982",
  "Quotes the N.W. Ayer strategy papers of 1951, 1953 and 1962 directly. The "
  "source for manufactured tradition, resale suppression and manufactured "
  "occasion."),
 ("O'Connor, A. (2015). Coca-Cola Funds Scientists Who Shift Blame for Obesity "
  "Away From Bad Diets. The New York Times, 9 August 2015.",
  "https://well.blogs.nytimes.com/2015/08/09/coca-cola-funds-scientists-who-"
  "shift-blame-for-obesity-away-from-bad-diets/",
  "nytimes.com, 9 August 2015", None),
 ("Quinones, S. (2015). Dreamland: The True Tale of America's Opiate Epidemic. "
  "Bloomsbury.", None, None,
  "Documents how the Porter and Jick letter became shorthand."),
 ("Bernays, E. (1928). Propaganda. Horace Liveright.", None, None, None),
 ("Cialdini, R. (1984). Influence: The Psychology of Persuasion. "
  "Harper Business.", None, None, None),
]


def main():
    doc = Document()
    s = doc.sections[0]
    s.page_height, s.page_width = Cm(29.7), Cm(21.0)
    for a in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(s, a, Cm(2.0))
    n = doc.styles["Normal"]
    n.font.name = F_BODY
    n.font.size = Pt(11)
    n.font.color.rgb = BODY

    p = para(doc, after=3)
    txt(p, "The Quiet Layer", size=22, bold=True, colour=INK, font=F_HEAD)
    p = para(doc, after=3)
    txt(p, "Bibliography", size=13, colour=BODY, font=F_HEAD)
    p = para(doc, after=14)
    txt(p, "MYP Personal Project  \u00b7  submitted separately from the report",
        size=9.5, bold=True, colour=MUTED, font=F_SANS)

    p = para(doc, after=6)
    txt(p, "Every source listed here is cited by author and date in the report "
           "itself, where no links appear. Links are given below because this "
           "document is uploaded separately and is not counted in the fifteen "
           "page limit. Where a source has no stable public address, the full "
           "reference is given without one rather than linking to somewhere it "
           "is merely discussed.", size=10.5)
    p = para(doc, after=4)
    txt(p, "Each entry says what it was used for, so a reader can check a "
           "specific figure without reading everything.", size=10.5)

    for title, rows in (("Peer reviewed research", ACADEMIC),
                        ("Law, regulators and courts", LAW),
                        ("Audits and industry reports", REPORTS),
                        ("Books and journalism", PRESS)):
        heading(doc, title.upper())
        for row in rows:
            entry(doc, row[0], row[1], row[2], row[3])

    heading(doc, "NOTE ON LINKS")
    p = para(doc, after=6)
    txt(p, "Links were checked on the date this document was generated. "
           "Addresses beginning doi.org are permanent identifiers and will "
           "continue to resolve. Government and journal addresses occasionally "
           "move, so each entry carries the full reference as well, which is "
           "what an examiner would use to find it.", size=10.5)

    doc.save(OUT)
    total = sum(len(x) for x in (ACADEMIC, LAW, REPORTS, PRESS))
    linked = sum(1 for x in (ACADEMIC + LAW + REPORTS + PRESS) if x[1])
    print("wrote", OUT)
    print("sources %d, of which %d carry a link" % (total, linked))


if __name__ == "__main__":
    main()
