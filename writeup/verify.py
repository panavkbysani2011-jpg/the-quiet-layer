#!/usr/bin/env python3
"""
Checks WRITE_UP.docx before it goes anywhere.

1. Renders an A4 facsimile and counts the pages, because the 15 page limit
   is the hardest constraint in the whole brief.
2. Flags the words and rhythms that make writing read as machine generated.
3. Confirms there is not a single em dash or en dash in the file.
"""

import os
import re
import statistics
import subprocess
import sys

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
DOCX = os.path.join(HERE, "WRITE_UP.docx")
HTML = os.path.join(HERE, ".facsimile.html")
PDF = os.path.join(HERE, ".facsimile.pdf")

BANNED = [
    "delve", "tapestry", "landscape", "leverage", "moreover", "furthermore",
    "realm", "navigate the", "foster", "robust", "seamless", "multifaceted",
    "testament to", "pivotal", "comprehensive", "streamline", "underscore",
    "paramount", "myriad", "plethora", "harness", "unlock", "elevate",
    "game changer", "deep dive", "cutting edge", "state of the art",
    "it is important to note", "it is worth noting", "in today's",
    "ever evolving", "fast paced", "in conclusion", "in summary",
    "first and foremost", "that being said", "a wide range of",
    "when it comes to", "the world of", "crucial", "vital", "showcase",
    "embark", "journey of", "transformative", "holistic", "synergy",
    "resonate", "vibrant", "intricate", "nuanced", "profound", "pave the way",
]


def iter_block_items(parent):
    body = parent.element.body
    for child in body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, parent)
        elif child.tag == qn("w:tbl"):
            yield Table(child, parent)


def cell_fill(cell):
    tcPr = cell._tc.find(qn("w:tcPr"))
    if tcPr is None:
        return None
    shd = tcPr.find(qn("w:shd"))
    if shd is None:
        return None
    v = shd.get(qn("w:fill"))
    return None if v in (None, "auto") else "#" + v


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def to_html(doc):
    css = """
@page { size: A4; margin: 2cm; }
* { box-sizing: border-box; }
body { margin:0; font-family: Georgia, 'Times New Roman', serif; color:#332f2a; }
p { margin:0; }
table { border-collapse: collapse; width:100%; margin: 0 auto 6pt; }
td { vertical-align: top; padding: 4.5pt 5.5pt; border-bottom: 0.5pt solid #d9d1c4;
     border-top: 0.5pt solid #d9d1c4; }
"""
    out = ["<!doctype html><meta charset='utf-8'><style>" + css + "</style><body>"]
    for block in iter_block_items(doc):
        if isinstance(block, Paragraph):
            runs = block.runs
            if not runs and not block.text.strip():
                out.append("<p style='height:6pt'></p>")
                continue
            size = 12.0
            bold = False
            fam = "Georgia"
            for r in runs:
                if r.font.size:
                    size = r.font.size.pt
                bold = bold or bool(r.font.bold)
                if r.font.name:
                    fam = r.font.name
            pf = block.paragraph_format
            sb = pf.space_before.pt if pf.space_before else 0
            sa = pf.space_after.pt if pf.space_after else 8
            ls = pf.line_spacing if isinstance(pf.line_spacing, float) else 1.22
            al = {0: "left", 1: "center", 2: "right", 3: "justify"}.get(
                block.alignment if block.alignment is None else int(block.alignment),
                "left")
            style = ("font-size:%.1fpt;line-height:%.2f;margin:%.1fpt 0 %.1fpt;"
                     "text-align:%s;font-family:%s,serif;%s"
                     % (size, ls, sb, sa, al, fam,
                        "font-weight:700;" if bold else ""))
            inner = []
            for r in runs:
                piece = esc(r.text)
                if r.font.bold:
                    piece = "<b>" + piece + "</b>"
                if r.font.color and r.font.color.rgb:
                    piece = ("<span style='color:#%s'>%s</span>"
                             % (str(r.font.color.rgb), piece))
                inner.append(piece)
            style = style.replace("font-weight:700;", "")
            out.append("<p style='" + style + "'>"
                       + ("".join(inner) or esc(block.text)) + "</p>")
        else:
            out.append("<table>")
            for row in block.rows:
                rh = ""
                try:
                    if row.height:
                        rh = "height:%.2fcm;" % row.height.cm
                except Exception:
                    pass
                out.append("<tr style='" + rh + "'>")
                for cell in row.cells:
                    sz = 11.0
                    for p in cell.paragraphs:
                        for r in p.runs:
                            if r.font.size:
                                sz = r.font.size.pt
                                break
                        break
                    w = cell.width.cm if cell.width else 3
                    bits = []
                    for p in cell.paragraphs:
                        if not p.text.strip():
                            continue
                        bold = any(r.font.bold for r in p.runs)
                        col = None
                        psz = sz
                        for r in p.runs:
                            if r.font.color and r.font.color.rgb:
                                col = "#" + str(r.font.color.rgb)
                            if r.font.size:
                                psz = r.font.size.pt
                            break
                        al = {1: "center", 2: "right"}.get(
                            None if p.alignment is None else int(p.alignment), "left")
                        bits.append("<div style='font-size:%.1fpt;text-align:%s;%s%s'>%s</div>"
                                    % (psz, al, "font-weight:700;" if bold else "",
                                       ("color:%s;" % col) if col else "",
                                       esc(p.text)))
                    fill = cell_fill(cell)
                    out.append("<td style='width:%.2fcm;font-size:%.1fpt;"
                               "line-height:1.16;%s%s'>%s</td>"
                               % (w, sz, rh,
                                  ("background:%s;" % fill) if fill else "",
                                  "".join(bits)))
                out.append("</tr>")
            out.append("</table>")
    out.append("</body>")
    return "\n".join(out)


def page_count(doc):
    with open(HTML, "w", encoding="utf-8") as f:
        f.write(to_html(doc))
    code = (
        "from playwright.sync_api import sync_playwright\n"
        "with sync_playwright() as p:\n"
        "    b = None\n"
        "    for kw in ({'channel':'msedge'}, {'channel':'chrome'}, {}):\n"
        "        try:\n"
        "            b = p.chromium.launch(**kw); break\n"
        "        except Exception: pass\n"
        "    if b is None: b = p.chromium.launch()\n"
        "    pg = b.new_page()\n"
        "    pg.goto(r'file://%s')\n"
        "    pg.pdf(path=r'%s', format='A4', margin={'top':'2cm','bottom':'2cm',"
        "'left':'2cm','right':'2cm'}, print_background=True)\n"
        "    b.close()\n" % (HTML, PDF)
    )
    subprocess.run([sys.executable, "-c", code], check=True)
    from pypdf import PdfReader
    pages = len(PdfReader(PDF).pages)
    code2 = ("from playwright.sync_api import sync_playwright\n"
             "with sync_playwright() as p:\n"
             "    b = None\n"
             "    for kw in ({'channel':'msedge'}, {'channel':'chrome'}, {}):\n"
             "        try:\n"
             "            b = p.chromium.launch(**kw); break\n"
             "        except Exception: pass\n"
             "    if b is None: b = p.chromium.launch()\n"
             "    pg = b.new_page()\n"
             "    pg.goto(r'file://%s')\n"
             "    print(pg.evaluate('document.body.scrollHeight'))\n"
             "    b.close()\n" % HTML)
    out = subprocess.run([sys.executable, "-c", code2], capture_output=True,
                         text=True).stdout.strip()
    content = float(out) / (25.7 / 2.54 * 96)
    return pages, content


def language_check(doc):
    text = " ".join(p.text for p in doc.paragraphs if p.text.strip())
    for t in doc.tables:
        for r in t.rows:
            for c in r.cells:
                text += " " + c.text
    low = text.lower()

    hits = []
    for w in BANNED:
        n = len(re.findall(r"\b" + re.escape(w) + r"\b", low))
        if n:
            hits.append((w, n))

    prose = [p.text.strip() for p in doc.paragraphs
             if len(p.text.split()) > 12]
    sents = []
    for p in prose:
        sents += [s.strip() for s in re.split(r"(?<=[.?!])\s+", p) if s.strip()]
    lens = [len(s.split()) for s in sents]

    runs_of_three = 0
    for i in range(len(lens) - 2):
        a, b, c = lens[i:i + 3]
        if max(a, b, c) - min(a, b, c) <= 3:
            runs_of_three += 1

    dashes = len(re.findall("[\u2014\u2013]", text))

    return {
        "banned_hits": hits,
        "sentences": len(lens),
        "mean_len": round(statistics.mean(lens), 1) if lens else 0,
        "stdev_len": round(statistics.pstdev(lens), 1) if len(lens) > 1 else 0,
        "shortest": min(lens) if lens else 0,
        "longest": max(lens) if lens else 0,
        "flat_runs_of_three": runs_of_three,
        "dashes": dashes,
    }


def main():
    doc = Document(DOCX)
    n, content = page_count(doc)
    r = language_check(doc)

    print("PAGES, as paginated                    ", n)
    print("CONTENT, if nothing had to break        %.1f pages" % content)
    print("  The gap between the two is whitespace forced by blocks that")
    print("  cannot split across a page: tables and the reserved figure gaps.")
    print("  Word paginates differently from this facsimile, so check the")
    print("  real count in Word once the images are in.")
    print()
    print("DASHES (em or en)                      ", r["dashes"],
          "   <- must be 0")
    print("AI tell words found                    ",
          r["banned_hits"] if r["banned_hits"] else "none")
    print()
    print("Sentences measured                     ", r["sentences"])
    print("Mean sentence length                   ", r["mean_len"], "words")
    print("Standard deviation                     ", r["stdev_len"],
          "   <- under 6 reads as machine written")
    print("Shortest / longest                     ",
          str(r["shortest"]) + " / " + str(r["longest"]), "words")
    print("Runs of three similar length sentences ", r["flat_runs_of_three"])

    ok = (r["dashes"] == 0 and not r["banned_hits"] and r["stdev_len"] >= 6
          and n <= 15)
    print()
    print("RESULT:", "pass" if ok else "needs attention")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
