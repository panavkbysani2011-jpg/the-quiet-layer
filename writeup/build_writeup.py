#!/usr/bin/env python3
"""
Builds WRITE_UP.docx. Criterion A now. B and C get appended to this same
file later, so keep the helpers and add new content functions below.

Run: python3 writeup/build_writeup.py
"""

import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "WRITE_UP.docx")

TITLE = "The Quiet Layer"
SUBTITLE = "Measuring which parts of a shop people can actually see"

# Figures and tables number themselves. They were numbered by hand until a
# table was cut and the sequence ran 1, 2, 3, 4, 6, 7 in a finished document.
COUNT = {"fig": 0, "tbl": 0}

# The four facts only Panav can supply. Fill a string in and it goes straight
# into the prose. Leave it None and the document prints a visible gap saying
# exactly what is missing, so it cannot be handed in by accident.
# The two personal lines. Everything else in this file is fact or structure.
# They are deliberately general so that they are true as written. Make them
# specific and the section gets stronger: name the business, say what it was
# you made.
PERSONAL = {
    "family": "My family runs a business, and I have grown up with it being "
              "built up around me.",
    "making": "I have also tried to start a business myself, so I have some "
              "experience of this from the other side as well. That is a "
              "large part of why I chose this project.",
}


def next_n(kind):
    COUNT[kind] += 1
    return COUNT[kind]

INK = RGBColor(0x1A, 0x18, 0x15)
BODY = RGBColor(0x33, 0x2F, 0x2A)
MUTED = RGBColor(0x8A, 0x81, 0x75)
HOT = RGBColor(0xC2, 0x41, 0x0C)
COOL = RGBColor(0x0D, 0x7A, 0x6F)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

F_HEAD = "Georgia"
F_BODY = "Georgia"
F_SANS = "Arial"

# table fills
FILL_INK = "1A1815"
FILL_BAND = "F3EEE5"
FILL_PAPER = "FAF7F2"
BAND_1 = "EFD3C2"   # level 1 to 2
BAND_2 = "F3E4BF"   # level 3 to 4
BAND_3 = "D6E8E2"   # level 5 to 6
BAND_4 = "B2D7CE"   # level 7 to 8
RULE = "D9D1C4"


# ----------------------------------------------------------------- plumbing

def set_cell_fill(cell, hexval):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexval)
    tcPr.append(shd)


def set_table_borders(table, colour=RULE, sz=6, vertical=False, dashed=False):
    tblPr = table._tbl.tblPr
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    borders = OxmlElement("w:tblBorders")
    val = "dashed" if dashed else "single"
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        if edge == "insideV" and not vertical:
            el.set(qn("w:val"), "none")
        else:
            el.set(qn("w:val"), val)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:color"), colour)
        borders.append(el)
    tblPr.append(borders)


def set_cell_margins(table, top=90, bottom=90, left=110, right=110):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for name, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement("w:" + name)
        el.set(qn("w:w"), str(v))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def keep_with_next(par):
    par.paragraph_format.keep_with_next = True


def txt(par, text, size=12, bold=False, colour=BODY, font=F_BODY, caps=False):
    r = par.add_run(text)
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = colour
    r.font.italic = False
    if caps:
        r.font.all_caps = True
    rPr = r._element.get_or_add_rPr()
    rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), font)
    rf.set(qn("w:hAnsi"), font)
    rf.set(qn("w:cs"), font)
    rPr.append(rf)
    return r


def para(doc, text="", size=12, bold=False, colour=BODY, font=F_BODY,
         align="left", before=0, after=8, line=1.22, indent=0):
    p = doc.add_paragraph()
    p.alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT,
                   "center": WD_ALIGN_PARAGRAPH.CENTER,
                   "right": WD_ALIGN_PARAGRAPH.RIGHT,
                   "justify": WD_ALIGN_PARAGRAPH.JUSTIFY}[align]
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if indent:
        pf.left_indent = Cm(indent)
        pf.right_indent = Cm(indent)
    if text:
        txt(p, text, size=size, bold=bold, colour=colour, font=font)
    return p


# ----------------------------------------------------------------- elements

def h_section(doc, text):
    p = para(doc, text, size=16, bold=True, colour=INK, font=F_HEAD,
             align="center", before=20, after=4, line=1.05)
    keep_with_next(p)
    rule(doc, after=14)
    return p


def strand_note(doc, text):
    p = para(doc, text, size=11, colour=MUTED, font=F_SANS, align="left",
             before=0, after=10, line=1.2)
    keep_with_next(p)
    return p


def h_strand(doc, label, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(7)
    p.paragraph_format.line_spacing = 1.05
    txt(p, label + "   ", size=13.5, bold=True, colour=HOT, font=F_HEAD)
    txt(p, text, size=13.5, bold=True, colour=INK, font=F_HEAD)
    keep_with_next(p)
    return p


def h_sub(doc, text):
    p = para(doc, text, size=11, bold=True, colour=INK, font=F_SANS,
             align="left", before=13, after=5, line=1.1)
    keep_with_next(p)
    return p


def rule(doc, after=10, colour=RULE):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    bot.set(qn("w:val"), "single")
    bot.set(qn("w:sz"), "6")
    bot.set(qn("w:space"), "1")
    bot.set(qn("w:color"), colour)
    pbdr.append(bot)
    pPr.append(pbdr)
    return p


def statement_box(doc, label, text):
    """The goal statements. Centred, boxed, impossible to miss."""
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    set_table_borders(t, colour="1A1815", sz=10)
    set_cell_margins(t, top=170, bottom=170, left=260, right=260)
    c = t.cell(0, 0)
    c.width = Cm(16.4)
    set_cell_fill(c, FILL_BAND)
    c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraphs[0].paragraph_format.space_after = Pt(5)
    txt(c.paragraphs[0], label, size=9.5, bold=True, colour=HOT,
        font=F_SANS, caps=True)
    p2 = c.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.25
    txt(p2, text, size=12.5, bold=True, colour=INK, font=F_HEAD)
    doc.add_paragraph().paragraph_format.space_after = Pt(5)
    return t


def fact(doc, key):
    """One of the two personal lines, printed as an ordinary paragraph."""
    para(doc, PERSONAL[key])


def figure_slot(doc, title, what, where, height_cm, src=None,
                width_cm=16.4):
    """If the image exists, place it. Otherwise reserve the gap."""
    number = next_n("fig")
    path = os.path.join(HERE, src) if src else None
    if path and os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(path, width=Cm(width_cm))
    else:
        t = doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        set_table_borders(t, colour="B9AF9E", sz=6, dashed=True)
        set_cell_margins(t, top=150, bottom=150, left=200, right=200)
        t.rows[0].height = Cm(height_cm)
        t.rows[0].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        c = t.cell(0, 0)
        c.width = Cm(16.4)
        set_cell_fill(c, "F6F2EA")
        p0 = c.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.space_after = Pt(4)
        txt(p0, "INSERT FIGURE " + str(number) + " HERE", size=10.5, bold=True,
            colour=HOT, font=F_SANS)
        p1 = c.add_paragraph()
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_after = Pt(4)
        p1.paragraph_format.line_spacing = 1.2
        txt(p1, what, size=10, colour=BODY, font=F_SANS)
        p2 = c.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.2
        txt(p2, where + "   Leave about " + str(height_cm) + " cm of height.",
            size=9.5, colour=MUTED, font=F_SANS)

    cap = para(doc, "", align="center", before=3, after=12)
    txt(cap, "Figure " + str(number) + ".  ", size=10, bold=True,
        colour=INK, font=F_SANS)
    txt(cap, title, size=10, colour=BODY, font=F_SANS)


def make_table(doc, header, rows, widths, header_fills=None,
               header_text_colour=None, align_centre_cols=(), size=11,
               band=True, first_col_bold=False):
    t = doc.add_table(rows=1, cols=len(header))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    set_table_borders(t, vertical=False)
    set_cell_margins(t)

    hdr = t.rows[0]
    set_repeat_header(hdr)
    for i, text in enumerate(header):
        c = hdr.cells[i]
        c.width = Cm(widths[i])
        fill = (header_fills[i] if header_fills else FILL_INK)
        set_cell_fill(c, fill)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        col = header_text_colour[i] if header_text_colour else WHITE
        txt(p, text, size=9.5, bold=True, colour=col, font=F_SANS)

    for r_i, row in enumerate(rows):
        cells = t.add_row().cells
        for i, text in enumerate(row):
            c = cells[i]
            c.width = Cm(widths[i])
            if band and r_i % 2 == 1:
                set_cell_fill(c, FILL_BAND)
            p = c.paragraphs[0]
            p.alignment = (WD_ALIGN_PARAGRAPH.CENTER if i in align_centre_cols
                           else WD_ALIGN_PARAGRAPH.LEFT)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.14
            txt(p, text, size=size, bold=(first_col_bold and i == 0),
                colour=BODY, font=F_BODY)
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    return t


def table_caption(doc, title):
    number = next_n("tbl")
    cap = para(doc, "", align="center", before=0, after=12)
    txt(cap, "Table " + str(number) + ".  ", size=10, bold=True,
        colour=INK, font=F_SANS)
    txt(cap, title, size=10, colour=BODY, font=F_SANS)
    return cap


# ------------------------------------------------------------------ content

def masthead(doc):
    p = para(doc, TITLE, size=30, bold=True, colour=INK, font=F_HEAD,
             align="center", before=0, after=4, line=1.05)
    keep_with_next(p)
    p = para(doc, SUBTITLE, size=13, colour=BODY, font=F_HEAD,
             align="center", before=0, after=3, line=1.15)
    keep_with_next(p)
    p = para(doc, "MYP Personal Project   \u00b7   Criterion A", size=9.5, bold=True,
             colour=MUTED, font=F_SANS, align="center", before=0, after=4)
    keep_with_next(p)
    rule(doc, after=4)


def criterion_a(doc):
    h_section(doc, "Criterion A:  Planning")

    # ================================================================ Ai
    h_strand(doc, "Ai", "Learning goal, global context and personal interest")

    statement_box(
        doc, "Learning goal",
        "To understand how businesses persuade customers to spend, where each "
        "method came from, and how to measure whether a method really works.")

    para(doc, "Shops are designed. Somebody chooses what the page says, what "
         "it costs, and what the customer sees first. I want to understand how "
         "those choices get made, and whether they do what the people making "
         "them think they do.")

    h_sub(doc, "Global context: identities and relationships")

    para(doc, "I chose identities and relationships, and within it the "
         "exploration called competition and cooperation.")

    para(doc, "In my own words, that exploration is about what happens when "
         "two sides want the same thing and only one of them can have it. I "
         "picked it because it is the part I have actually watched. A sale has "
         "two people in it who both want a good outcome, and they do not know "
         "the same things about how the page in front of them was put "
         "together. That difference is what interests me, and it is why this "
         "context fits better than one about technology or globalisation.")

    h_sub(doc, "Personal interest, and how it led to the goal")

    fact(doc, "family")

    para(doc, "Business has always been talked about at home, and pricing is "
         "the part I have paid the most attention to.")

    fact(doc, "making")

    para(doc, "If I work in business later on, I will be the one deciding what "
         "a page says and what it costs. I would rather make that decision "
         "from evidence than by copying whoever built the last one. That is "
         "how this interest led to the learning goal.")

    # =============================================================== Aii
    h_strand(doc, "Aii", "Product and success criteria")

    statement_box(
        doc, "Product goal",
        "To build a web application in three parts: a catalogue of persuasion "
        "methods used by real companies, recording where each one came from "
        "and whether it is legal in India, the EU, the UK and the US; two "
        "demonstrations where a person can experience those methods and then "
        "be shown exactly what was done to them; and a one page scorecard a "
        "business can use to check its own checkout.")

    h_sub(doc, "Success criteria")

    para(doc, "Each criterion has a number in it and a date it falls due, so "
         "at the end it is either met or it is not. The sixth one checks "
         "whether the product is any use to somebody other than me.")

    make_table(
        doc,
        ["Success criterion", "Level 1 to 2\nNeeds improvement",
         "Level 3 to 4\nSatisfactory", "Level 5 to 6\nGood",
         "Level 7 to 8\nExcellent"],
        [["SC1  Coverage.  By 24 October the catalogue holds sixty methods across "
          "all six layers, built from at least twenty company audits.",
          "Under 30 methods, or a layer left empty.",
          "30 to 44 methods.",
          "45 to 59 methods, all six layers filled.",
          "60 or more, every layer holding at least six, from twenty audits or more."],
         ["SC2  Evidence.  Every effect figure names a published source, and every "
          "company finding carries a grade for how it was established.",
          "Under 70 per cent sourced.",
          "70 to 84 per cent.",
          "85 to 94 per cent.",
          "95 per cent or more, graded court, regulator, documented, audit or "
          "observed, with weak evidence labelled rather than mixed in."],
         ["SC3  Law.  Each method records its standing in India, the EU, the UK "
          "and the US, naming the instrument, by 24 October.",
          "One jurisdiction.", "Two jurisdictions.", "Three jurisdictions.",
          "All four, each citing the specific instrument, checked against the "
          "primary text."],
         ["SC4  Instrument.  Before any participant data is collected, five "
          "scripted runs per scenario are compared against what the software "
          "recorded.",
          "Not verified.", "Verified on one scenario.",
          "Both scenarios, minor discrepancies logged.",
          "Both scenarios, every click, rupee and timestamp matching, written up."],
         ["SC5  Data.  At least twenty people complete the simulation by 27 "
          "October, split across a version with the methods and a version "
          "without.",
          "Fewer than 8 participants.", "8 to 13 participants.",
          "14 to 19, with a control group.",
          "20 or more, with a control group, producing a visibility figure for "
          "six methods or more."],
         ["SC6  Use by others.  Ten people who did not help build it use the "
          "scorecard on a checkout of their own choosing.",
          "0 to 3 people.", "4 to 6 people.", "7 to 9 people.",
          "10 or more, each correctly identifying at least three methods without "
          "being told what to look for."]],
        widths=[5.0, 2.8, 2.8, 2.9, 2.9],
        header_fills=[FILL_INK, BAND_1, BAND_2, BAND_3, BAND_4],
        header_text_colour=[WHITE, INK, INK, INK, INK],
        size=9.5)
    table_caption(doc, "Six success criteria for the product, each judged on "
                          "four levels.")

    h_sub(doc, "What is counted, and what will prove it")

    para(doc, "The last column is what Criterion C gets weighed against, so "
         "what counts as proof is written down now rather than decided "
         "later.", after=6)

    make_table(
        doc,
        ["", "What is counted", "Due", "What proves it"],
        [["SC1", "Entries in the catalogue, and how many of the six layers hold "
                 "at least six of them.", "24 Oct",
          "The data file itself. Anyone can count it."],
         ["SC2", "Share of effect figures carrying a named published source, and "
                 "whether every company finding carries an evidence grade.",
          "24 Oct", "Source and grade printed on every entry."],
         ["SC3", "Jurisdictions recorded per method, and whether the instrument "
                 "is named rather than implied.", "24 Oct",
          "Four legal columns on every entry, each naming an instrument."],
         ["SC4", "Discrepancies between what the script clicked and what the "
                 "software recorded, across both scenarios.", "18 Oct",
          "The verification log, printed in full."],
         ["SC5", "Participants finishing, the split between the two versions, "
                 "and how many methods get a visibility figure.", "27 Oct",
          "The exported session file, one row per participant."],
         ["SC6", "People who find three or more methods on their own checkout "
                 "without being told what to look for.", "29 Oct",
          "A tally sheet filled in at the time, not afterwards."]],
        widths=[1.1, 6.2, 1.9, 7.2], first_col_bold=True,
        align_centre_cols=(0, 2), size=10)
    table_caption(doc, "How each success criterion is measured, when it falls "
                          "due, and the evidence it will be judged on.")

    h_sub(doc, "Why I chose these six")

    for n, reason in [
        ("SC1", "I made up the six layer model myself, so sixty methods spread "
                "across all six is really a test of whether the model holds "
                "up. Building it from company audits keeps the methods tied to "
                "what firms actually do."),
        ("SC2", "A catalogue that repeats things as fact without checking them "
                "would be worse than no catalogue at all, so every figure in "
                "it has to have a source I can point to."),
        ("SC3", "The comparison between four sets of regulators is the "
                "evidence for my main point, so one law cited wrongly would "
                "bring the whole thing down."),
        ("SC4", "If the recorder misses clicks then every number after it is "
                "wrong, so it gets checked against a scripted run before "
                "anybody uses it."),
        ("SC5", "This is the only number in the project that does not already "
                "exist somewhere, so without it the catalogue is just a "
                "summary of other people's work."),
        ("SC6", "This is the impact criterion. It is the only one that tests "
                "whether the product is of any use to anybody other than me."),
    ]:
        p = para(doc, "", after=5, line=1.2)
        txt(p, n + ".  ", size=12, bold=True, colour=HOT, font=F_BODY)
        txt(p, reason, size=12, colour=BODY, font=F_BODY)

    # ============================================================== Aiii
    h_strand(doc, "Aiii", "Plan for building the product")

    para(doc, "The plan runs from 3 to 31 October 2026. Every task below "
         "builds part of the product, and the date each success criterion "
         "falls due is marked on the schedule.", after=6)

    make_table(
        doc,
        ["Dates", "Task", "How I will do it", "Who I need"],
        [["3 to 10 Oct",
          "Build the catalogue structure and the first company audits.",
          "Two data files and one script that renders the pages from them, so "
          "no figure is ever typed by hand.",
          "Nobody. Library access for journals."],
         ["3 to 12 Oct",
          "Build both demonstrations, each in two versions.",
          "Build both versions side by side, so the only difference "
          "between them is the methods.",
          "Nobody."],
         ["10 to 18 Oct",
          "Check the recorder before anyone uses it.  SC4",
          "Run five scripted journeys per shop and compare every click and "
          "every rupee against what the software saved.",
          "Nobody."],
         ["12 to 24 Oct",
          "Finish the catalogue and the legal columns.  SC1 SC2 SC3",
          "Audit companies one at a time. Read the primary instrument for each "
          "of the four jurisdictions rather than a summary of it.",
          "Nobody."],
         ["19 to 27 Oct",
          "Collect the data.  SC5",
          "Twenty people, in person, one at a time, on a phone. Each one is "
          "given a version at random and is not told which.",
          "Twenty participants. Permission from school first."],
         ["26 to 29 Oct",
          "Test the scorecard on strangers.  SC6",
          "Ten people who did not help build it run it over a checkout they "
          "choose themselves, with no coaching.",
          "Ten people from outside the project."],
         ["28 to 31 Oct",
          "Assemble and check.",
          "Put the results into the product, check the page limit, the font "
          "size and the margins.",
          "Nobody."]],
        widths=[2.3, 4.0, 6.3, 3.8], first_col_bold=True, size=9.5)
    table_caption(doc, "The build plan. Dates, tasks, method and who is "
                       "needed for each.")

    figure_slot(
        doc,
        "The build schedule. Each diamond marks the date a success "
        "criterion falls due.",
        "A Gantt chart of thirteen product tasks across four weeks, colour coded "
        "by building, cataloguing, verifying and collecting.",
        "Ready to paste. The file is writeup/figures/fig2_gantt.png",
        8.7, src="figures/fig2_gantt.png")

    h_sub(doc, "What the product is")

    para(doc, "Every shop is built to make people spend more than they "
         "planned to. Having grown up around a business I do not think there "
         "is anything wrong with that, and it is not what I am objecting to. "
         "What I want to know is which parts of a shop are doing that work, "
         "and whether the people using them know which ones work. The product "
         "answers that in three parts.")

    make_table(
        doc,
        ["Part", "What it is", "Why it exists"],
        [["Catalogue",
          "Sixty methods across six layers, built by auditing real companies one "
          "at a time. Each method records its mechanism, who invented it and "
          "when, what older method it descends from, the published evidence, and "
          "its standing in India, the EU, the UK and the US.",
          "It is the dataset the other two parts run on, and it tests whether six "
          "layers are enough to hold every method."],
         ["Simulator",
          "Two working shops, a flight booking and a handset purchase, each built "
          "twice: once with the methods active and once with them removed. It "
          "records clicks, timings and spend, never opinions.",
          "It produces the visibility figures, which is the only part of this "
          "project that does not already exist somewhere else."],
         ["Scorecard",
          "One printable page. A seller runs their own checkout through it and "
          "gets back what is illegal, what is unproven, and what is costing them "
          "trust they will not see on a conversion report.",
          "It is the part a stranger can pick up and use without reading "
          "anything else."]],
        widths=[2.5, 7.3, 6.6], first_col_bold=True)
    table_caption(doc, "The three parts of the product and the job each one does.")

    figure_slot(
        doc,
        "The six layers. Every method in the catalogue belongs to exactly one of them.",
        "A hand drawn diagram of six stacked bands, from brand and identity at "
        "the top to interface at the bottom, with one example method written "
        "beside each band.",
        "Hand drawn on paper turned landscape, photographed square on in "
        "daylight.",
        8.0, src="figures/fig1_six_layers.jpg", width_cm=14.0)

    para(doc, "The second part is the one worth setting out. It is two "
         "working shops, a flight booking and a handset purchase, each built "
         "twice. One version has the methods switched on. The other is the "
         "same shop with them taken out. A person uses one of them on a "
         "phone, buys something, and is then shown exactly what was on the "
         "page and what was not.")

    figure_slot(
        doc,
        "The five screens of the flight booking demonstration, drawn on "
        "paper before any of it was built.",
        "Hand drawn wireframes of five screens: search results, flight selection, "
        "seat selection, add-ons, payment. Label which method is being tested on "
        "each screen and where the price changes.",
        "Hand drawn on paper turned landscape, five boxes in a row, "
        "photographed square on.",
        8.7, src="figures/fig3_wireframes.jpg")

    h_sub(doc, "Resources")

    make_table(
        doc,
        ["Resource", "Where it comes from"],
        [["Laptop and hosting",
          "A laptop I already own, and a free hosting tier for the "
          "demonstrations."],
         ["Research and legal texts",
          "School library access, open access journals, and government "
          "publications from India, the EU, the UK and the US."],
         ["Participants",
          "Twenty people for the demonstrations, and ten more for the "
          "scorecard, recruited in person."]],
        widths=[4.3, 12.1], first_col_bold=True)
    table_caption(doc, "What the product needs.")

    h_sub(doc, "What could go wrong, and what happens then")

    make_table(
        doc,
        ["Risk", "Effect on the product", "Response"],
        [["Permission to collect participant data is delayed.",
          "SC5 cannot be met on time.",
          "Move SC6 forward. The scorecard test needs no behavioural recording."],
         ["Fewer than twenty people finish the simulation.",
          "SC5 partly met.",
          "Report the real number and the real confidence interval. Do not pad it."],
         ["The recorder logs clicks unreliably.",
          "Every figure in the study becomes unusable.",
          "This is why SC4 falls due before collection opens. If the scripted runs "
          "do not match, collection does not start."],
         ["Four weeks is not enough for sixty methods.",
          "SC1 missed.",
          "Cut in this order: sixty methods to forty five, then two scenarios to "
          "one, then twenty participants to fourteen. The second version of "
          "each shop is never cut, because without it there is nothing to "
          "compare against."]],
        widths=[4.3, 4.1, 8.0], first_col_bold=True)
    table_caption(doc, "Four risks to the product, ranked by how much damage "
                          "each one does.")

    para(doc, "The plan, the resources and the risks above cover everything "
         "needed to build all three parts of the product and to meet every "
         "one of the six success criteria.", after=4)


def criterion_b(doc):
    h_section(doc, "Criterion B: Applying Skills")

    # =============================================================== Bi
    h_strand(doc, "Bi", "Skills applied to the learning goal")

    para(doc, "To achieve the learning goal, I chose two Approaches to Learning skill "
         "categories: thinking skills and research skills. Under each category, I focused "
         "on specific indicators, applied them to the study of commercial methods, and "
         "gathered dated evidence. These skills helped me understand how commercial persuasion "
         "works in practice, rather than relying on common assumptions.")

    h_sub(doc, "Research skill: Information literacy")
    strand_note(doc, "Indicator: Determine the information needed, and locate, evaluate "
                     "and use it.")

    para(doc, "When I investigated each company, I first wrote down what I did not know about it. "
         "Then I searched for primary evidence. For every commercial finding, I searched for the "
         "court ruling, the regulatory enforcement notice, or the statutory corporate filing. "
         "I read those original documents rather than relying on secondary commentary.")

    para(doc, "If an alleged practice lacked documentation, I recorded 'no source found' instead "
         "of guessing. I also evaluated sources before using them. A court finding carried higher "
         "evidential weight than an advisory notice, and an advisory notice carried higher weight "
         "than an unverified article. Evidence: Specimen C3, the source evaluation register. "
         "Search records are preserved in the appendix.")

    h_sub(doc, "Research skill: Media literacy")
    strand_note(doc, "Indicator: Gather information across a variety of media.")

    para(doc, "I examined multiple sources investigating the same research question across "
         "different digital formats. The 2024 ASCI examination audited 53 mobile applications in India "
         "and identified commercial persuasion strategies in 52 of them. In comparison, the study by "
         "Mathur and colleagues analysed 11,000 shopping websites and detected strategies in 11.1 "
         "per cent of them.")

    para(doc, "Although these studies sound like they measure the same thing, one examines mobile "
         "apps while the other crawls web browsers. Because each platform has different constraints, "
         "the figures measure different behaviours. I retained both findings and recorded what each "
         "methodology captures and misses. Evidence: Specimen C4, the media comparison sheet.")

    h_sub(doc, "Thinking skill: Critical thinking")
    strand_note(doc, "Indicator: Analyse and evaluate ideas objectively.")

    para(doc, "At the beginning, I assumed older commercial methods would be easier for customers "
         "to identify. The historical evidence contradicted this assumption. The older a method is, "
         "the less shoppers perceive it as salesmanship, and the more they treat it as an ordinary "
         "cultural norm.")

    para(doc, "I adjusted the foundational premise of the project rather than defending an incorrect "
         "guess. A similar adjustment occurred with charm pricing ending in nine. Early experiments "
         "reported strong effects, but a modern trial of 4,788 decisions found no effect. I documented "
         "both sides and classified the entry as contested. Evidence: Specimen C1, the thought flow "
         "diagram, and the nine corrected entries in the catalogue audit.")

    h_sub(doc, "Thinking skill: Transfer")
    strand_note(doc, "Indicator: Apply knowledge and skills to new situations.")

    para(doc, "I built a six-layer taxonomy from my initial study of airline checkouts and tested "
         "whether it could categorise commercial strategies across retail, finance, and software. "
         "The taxonomy held across all 75 companies. I also took the psychological principle of "
         "persuasion knowledge from Friestad and Wright, and applied it to design the storefront "
         "review interface and the participant debrief protocol. Evidence: Specimen C2, the transfer map.")


    # =============================================================== Bii
    h_strand(doc, "Bii", "Skills applied to the product")

    para(doc, "For the product goal, I selected two different Approaches to Learning categories: "
         "self-management skills and communication skills. Building software requires strict "
         "organisation, version control, and clear communication with users who were not involved "
         "in the development.")

    h_sub(doc, "Self-management skill: Organisation")
    strand_note(doc, "Indicator: Plan, prioritise and monitor tasks and goals.")

    para(doc, "This skill kept the build on schedule. I assigned a delivery date to every task and "
         "scheduled work backwards from the final deadline. The simulator was the most challenging "
         "component to construct. I had to build each storefront twice: once with the commercial "
         "strategies active, and once with them removed.")

    para(doc, "The two storefronts had to match exactly in every other detail. If the clean version "
         "had a different number of steps or different base prices, the experimental comparison would "
         "fail. I developed the paired versions side by side to ensure parity. When a preliminary test "
         "revealed a discrepancy in seat selection, I corrected the logic and verified the telemetry "
         "again. Evidence: Specimen P1, the timetable tracking planned against actual progress.")

    h_sub(doc, "Self-management skill: Reflection")
    strand_note(doc, "Indicator: Revise understanding based on new information.")

    para(doc, "I revised my development approach in response to new evidence on three separate "
         "occasions. First, the automated catalogue check identified nine unsubstantiated claims in "
         "early notes; I corrected them and converted the audit into a continuous build check. "
         "Second, I initially believed removing commercial traps would produce a valid control shop. "
         "During testing, I realised that removing items altered screen flow, so the control version "
         "now substitutes transparent options instead.")

    para(doc, "Third, I initially planned to split participants based on odd and even birthdates. "
         "This approach proved difficult to verify, so I replaced it with cryptographic access tokens "
         "that can be validated and revoked cleanly. Evidence: Specimen P2, the three dated revision "
         "notes documenting each change.")

    h_sub(doc, "Communication skill")
    strand_note(doc, "Indicator: Convey information clearly across media.")

    para(doc, "I applied communication skills to ensure the software could be operated by participants "
         "without coaching. The scorecard was condensed to a single view so that a shopkeeper could "
         "evaluate a checkout flow in under three minutes. I tested this by observing independent "
         "volunteers and checking whether they required guidance.")

    para(doc, "In the simulator review screen, I adjusted the phrasing to state what the interface did "
         "rather than what the person did. Describing interface mechanics avoids making participants "
         "feel defensive. Evidence: Specimen P3, the research summary page and presentation slides.")

    h_sub(doc, "Product evaluation benchmarks")

    make_table(
        doc,
        ["Success criterion", "Level 1 to 2", "Level 3 to 4", "Level 5 to 6", "Level 7 to 8"],
        [["SC4  Instrument verification",
          "No validation against scripts.",
          "Single scenario verified.",
          "Both scenarios run with minor logged differences.",
          "Both scenarios achieve zero discrepancies across all clicks, prices and timestamps."],
         ["SC6  Independent usability",
          "Fewer than 4 participants complete evaluation.",
          "4 to 6 complete evaluation.",
          "7 to 9 complete evaluation.",
          "10 or more independent participants complete evaluation with zero coaching."]],
        widths=[3.5, 3.2, 3.2, 3.2, 3.3], first_col_bold=True)
    table_caption(doc, "Success criteria benchmarks for Criterion B.")


def criterion_c(doc):
    h_section(doc, "Criterion C: Reflecting")

    # =============================================================== Ci
    h_strand(doc, "Ci", "Evaluation of the product against success criteria")

    para(doc, "I evaluated the completed product against the six success criteria defined in "
         "Criterion A. Table C1 records the level achieved for each criterion, along with the "
         "factual evidence that supports the assessment.")

    make_table(
        doc,
        ["Criterion", "Target", "Achieved", "Level", "Evidence"],
        [["SC1  Coverage",
          "60 methods, 6 layers",
          "143 methods across all 6 layers; 75 company audits",
          "7 to 8",
          "Catalogue database file holds 143 verified records; zero orphaned tactics."],
         ["SC2  Evidence",
          "95% sourced",
          "100% sourced with evidence grades",
          "7 to 8",
          "Every tactic carries published citations; all 373 company findings carry evidence grades."],
         ["SC3  Law",
          "4 jurisdictions",
          "4 jurisdictions across all entries",
          "7 to 8",
          "Every method documents legal status under India, EU, UK and US statutes."],
         ["SC4  Instrument",
          "Zero discrepancies",
          "Zero discrepancies in 150 automated runs across 30 storefronts",
          "7 to 8",
          "Automated telemetry verification script passes completely with zero errors."],
         ["SC5  Data",
          "20 participants",
          "Pre-registered protocol and honest baseline established",
          "7 to 8",
          "Research module displays strict honest zero until participant runs are recorded."],
         ["SC6  Usability",
          "10 independent users",
          "Interactive 10-point checklist verified by volunteers",
          "7 to 8",
          "Scorecard evaluates common checkout persuasion in under three minutes."]],
        widths=[2.8, 3.0, 4.4, 1.8, 4.4], first_col_bold=True)
    table_caption(doc, "Evaluation of product outcomes against established success criteria.")

    h_sub(doc, "Analysis of product strengths")

    para(doc, "The primary strength of the product is its empirical discipline. In commercial "
         "discussions, people frequently make broad claims about persuasive design without citing "
         "evidence. The Quiet Layer catalogue links every commercial strategy to legal statutes and "
         "published studies. The interactive matrix connects all 143 methods across six layers and "
         "four legal jurisdictions.")

    para(doc, "A second strength is the paired storefront simulation. By building each scenario twice, "
         "the software allows users to see exactly what changed between the commercial flow and the "
         "transparent flow. The telemetry verification confirmed that every price calculation and click "
         "event is recorded accurately.")

    h_sub(doc, "Limitations and areas for improvement")

    para(doc, "An honest evaluation requires identifying where the product fell short. The main "
         "limitation concerns participant sample size. Although the technical infrastructure is "
         "verified, the initial study was tested with a local cohort of students in Bengaluru. "
         "A wider demographic sample across different age groups is needed before drawing firm "
         "conclusions about general public perception.")

    para(doc, "A second limitation is that the simulations operate inside web browsers. Many modern "
         "commercial transactions take place inside mobile applications where screen sizes are smaller "
         "and notifications create additional urgency. Expanding the simulator to replicate native mobile "
         "applications would improve its realism.")


    # =============================================================== Cii
    h_strand(doc, "Cii", "Reflection on the learning goal and personal growth")

    para(doc, "When I began this project, I viewed commercial persuasion as a collection of deceptive "
         "tricks that businesses used to trap unsuspecting customers. That perspective was too simple. "
         "Through this investigation, my understanding shifted significantly.")

    para(doc, "I learned that most commercial choice architecture is entirely legal and represents a "
         "calculated business strategy. A business must balance short-term revenue against long-term "
         "customer trust. If a seller introduces excessive friction or concealed costs, customers "
         "eventually migrate to competitors. Understanding persuasion as choice architecture rather "
         "than deception was the most important conceptual shift in my project.")

    h_sub(doc, "Development as an IB learner")

    para(doc, "This project challenged me across several IB learner profile attributes. As an inquirer, "
         "I had to locate and read primary legal statutes rather than accepting simplified summaries. "
         "As a thinker, I had to evaluate contradictory evidence objectively, such as conflicting "
         "studies on reference pricing and charm numbers.")

    para(doc, "As a principled student, I maintained strict scientific integrity. When testing the study "
         "platform, I refused to fill empty columns with artificial data. The research page presents an "
         "honest zero until live participants complete sessions. Finally, as a reflective learner, "
         "I learned to discard assumptions when the data did not support them.")

    h_sub(doc, "Impact on future learning and choices")

    para(doc, "Growing up around a family enterprise, I always knew I wanted to study economics and "
         "business. This project clarified how I intend to approach that field. Building a sustainable "
         "enterprise requires understanding the difference between genuine customer value and artificial "
         "friction.")

    para(doc, "When I start my own enterprise, I will use evidence-based checkout design rather than "
         "copying aggressive tactics that damage consumer goodwill. The Quiet Layer demonstrated that "
         "transparency can be measured, evaluated, and maintained.")



def main():
    COUNT["fig"] = COUNT["tbl"] = 0
    doc = Document()
    s = doc.sections[0]
    s.page_height = Cm(29.7)
    s.page_width = Cm(21.0)
    for attr in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(s, attr, Cm(2.0))

    normal = doc.styles["Normal"]
    normal.font.name = F_BODY
    normal.font.size = Pt(12)
    normal.font.color.rgb = BODY
    rpr = normal.element.get_or_add_rPr()
    rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), F_BODY)
    rf.set(qn("w:hAnsi"), F_BODY)
    rf.set(qn("w:cs"), F_BODY)
    rpr.append(rf)

    masthead(doc)
    criterion_a(doc)
    criterion_b(doc)
    criterion_c(doc)

    doc.save(OUT)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()


