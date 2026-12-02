#!/usr/bin/env python3
"""Builds the class presentation as one self contained HTML file.

Every image is embedded as a data URI so the deck works offline, on a school
projector, with no network and no missing files. Every image is also something
this project produced: a screenshot of the live product, or a chart drawn from
the catalogue files at render time. No stock photography.
"""

import base64
import io
import os
import re

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img")
OUT = os.path.join(HERE, "index.html")

# name: (max width, quality). Screenshots of text stay a little wider.
PLAN = {
    "pay_control": 760, "pay_tactics": 760,
    "extras_control": 720, "extras_tactics": 720,
    "sim_fares": 700, "sim_extras": 700,
    "catalogue_top": 1500, "scorecard": 1420,
    "entry_rename": 620, "entry_strip": 1100,
    "chart_lag": 1700, "chart_layers": 1600, "chart_plan": 1700,
}

DATA = {}


def crop_strip():
    """The four values row from one catalogue entry, where visibility is blank."""
    src = Image.open(os.path.join(IMG, "entry_rename.png"))
    w, h = src.size
    sc = h / 1570.0
    src.crop((0, int(934 * sc), w, int(1278 * sc))).save(
        os.path.join(IMG, "entry_strip.png"))


def pack():
    for name, maxw in PLAN.items():
        p = os.path.join(IMG, name + ".png")
        im = Image.open(p).convert("RGB")
        if im.width > maxw:
            im = im.resize((maxw, round(im.height * maxw / im.width)),
                           Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=88, optimize=True, progressive=True)
        DATA[name] = "data:image/jpeg;base64," + \
            base64.b64encode(buf.getvalue()).decode()
        print("  %-16s %4dx%-4d %5d KB" % (name, im.width, im.height,
                                           len(buf.getvalue()) // 1024))


def im(name, cls=""):
    return '<img class="%s" src="%s" alt="">' % (cls, DATA[name])


CSS = """
:root{
  --paper:#faf7f2; --ink:#1a1815; --ink2:#4a453d; --ink3:#8a8175;
  --rule:#e2dbcf; --hot:#c2410c; --cool:#0d7a6f; --amber:#a16207;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden}
body{background:#12100e;font-family:"Inter","Helvetica Neue",Arial,sans-serif;
  display:flex;align-items:center;justify-content:center}
#stage{width:100vw;height:100vh;position:relative;background:var(--paper);
  display:flex;align-items:center;justify-content:center;overflow:hidden}
.slide{display:none;width:100%;height:100%;padding:5.5vh 6.5vw 7.5vh;
  flex-direction:column;justify-content:center;align-items:flex-start}
.slide.on{display:flex}
.slide.mid{justify-content:center}
.num{font-family:ui-monospace,"SF Mono",Menlo,monospace;
  font-size:clamp(9px,.92vw,13px);letter-spacing:.2em;color:var(--ink3);
  margin-bottom:2.2vh;flex:none;text-transform:uppercase}
h1{font-family:Georgia,"Times New Roman",serif;font-weight:600;
  font-size:clamp(42px,8.4vw,120px);line-height:.96;letter-spacing:-.035em;
  color:var(--ink);margin-bottom:3vh}
h2{font-family:Georgia,"Times New Roman",serif;font-weight:600;
  font-size:clamp(23px,3.55vw,50px);line-height:1.1;letter-spacing:-.022em;
  color:var(--ink);max-width:22ch;margin-bottom:2.4vh}
h2.wide{max-width:30ch}
h2.sm{font-size:clamp(19px,2.75vw,39px);max-width:34ch;margin-bottom:2.2vh}
p{font-size:clamp(13px,1.62vw,22px);line-height:1.52;color:var(--ink2);
  max-width:44ch;margin-bottom:1.7vh}
p.lead{font-family:Georgia,serif;font-size:clamp(17px,2.45vw,34px);
  color:var(--ink);max-width:27ch;line-height:1.3;margin-bottom:2.4vh}
p.cap{font-size:clamp(11px,1.22vw,17px);color:var(--ink3);max-width:64ch;
  line-height:1.5;margin-top:2.2vh;margin-bottom:0}
b{color:var(--ink);font-weight:600}
.hot{color:var(--hot)} .cool{color:var(--cool)} .amb{color:var(--amber)}
.rule{height:1px;background:var(--rule);width:100%;margin:2.6vh 0}
.row{display:flex;gap:3.2vw;align-items:flex-start;width:100%}
.row.mid{align-items:center}
.row.ctr{justify-content:center}
.pan{display:flex;flex-direction:column;align-items:flex-start}
.pan.ctr{align-items:center;text-align:center}
.who{font-family:ui-monospace,Menlo,monospace;font-size:clamp(8px,.95vw,13px);
  letter-spacing:.16em;text-transform:uppercase;color:var(--ink3);
  margin-bottom:1.1vh}
.who.h{color:var(--hot)} .who.c{color:var(--cool)}
.pan img{display:block;border:1px solid var(--rule);background:#fff;
  max-width:100%}
.phone img{height:46vh;width:auto;max-width:24vw}
.big{font-family:Georgia,serif;font-size:clamp(24px,3.9vw,54px);line-height:1;
  letter-spacing:-.03em;color:var(--ink);margin-top:1.5vh}
.big.h{color:var(--hot)}
.note{font-size:clamp(10px,1.12vw,15px);color:var(--ink3);margin-top:.8vh;
  line-height:1.4;max-width:24ch;text-align:center}
.full img{width:100%;max-height:58vh;object-fit:contain;object-position:left top;
  border:1px solid var(--rule)}
.tall img{height:58vh;width:auto;border:1px solid var(--rule)}
.full.nb img{border:none;background:transparent}
.wideimg{width:100%}
.wideimg img{width:100%;max-height:48vh;object-fit:contain;border:none;
  background:transparent}
.capw{max-width:84ch !important}
.three{display:flex;gap:3.4vw;width:100%;align-items:flex-start}
.three .c{flex:1}
.three .n{font-family:ui-monospace,Menlo,monospace;font-size:clamp(9px,1vw,13px);
  letter-spacing:.16em;color:var(--hot);margin-bottom:1.1vh}
.three h3{font-family:Georgia,serif;font-size:clamp(17px,2.25vw,32px);
  margin-bottom:1.1vh;line-height:1.14;color:var(--ink);font-weight:600}
.three p{font-size:clamp(11px,1.28vw,18px);max-width:26ch;margin-bottom:0}
ul{list-style:none;max-width:46ch}
li{font-size:clamp(13px,1.6vw,22px);line-height:1.45;color:var(--ink2);
  padding-left:1.5em;text-indent:-1.5em;margin-bottom:1.5vh}
ul li::before{content:"\\00B7\\00A0\\00A0";color:var(--hot);font-weight:700}
table{border-collapse:collapse;width:100%;font-size:clamp(11px,1.32vw,19px)}
th{font-family:ui-monospace,Menlo,monospace;font-size:clamp(8px,.88vw,12px);
  letter-spacing:.14em;text-transform:uppercase;color:var(--ink3);
  text-align:left;font-weight:500;padding:0 1.4vw .9vh 0;
  border-bottom:1px solid var(--rule)}
td{padding:1.05vh 1.4vw 1.05vh 0;border-bottom:1px solid var(--rule);
  color:var(--ink2);vertical-align:top}
td.k{color:var(--ink);font-weight:600;white-space:nowrap}
td.d{font-family:ui-monospace,Menlo,monospace;color:var(--ink3);
  font-size:.88em;white-space:nowrap}
td.ok{color:var(--cool);font-weight:600;white-space:nowrap}
td.todo{color:var(--hot);font-weight:600;white-space:nowrap}
.atl{border-left:2px solid var(--hot);padding-left:1.5vw;max-width:46ch}
.atl .t{font-family:ui-monospace,Menlo,monospace;
  font-size:clamp(9px,1vw,13px);letter-spacing:.16em;color:var(--ink3);
  text-transform:uppercase;margin-bottom:.9vh}
.atl .q{font-family:Georgia,serif;font-style:italic;color:var(--ink);
  font-size:clamp(15px,2vw,28px);line-height:1.26;margin-bottom:1.1vh}
.atl p{font-size:clamp(11px,1.32vw,18px);max-width:44ch;margin-bottom:0}
#nav{position:absolute;bottom:2.4vh;right:2.6vw;display:flex;gap:1.1vw;
  align-items:center;font-family:ui-monospace,Menlo,monospace;
  font-size:clamp(9px,.95vw,13px);color:var(--ink3)}
#nav button{border:1px solid var(--rule);background:transparent;
  color:var(--ink2);font:inherit;padding:.45em .85em;cursor:pointer;
  border-radius:2px}
#nav button:hover{background:#f2ede4}
#bar{position:absolute;top:0;left:0;height:3px;background:var(--hot);
  transition:width .28s ease;z-index:9}
"""


def slides():
    s = []

    s.append("""
<section class="slide on">
  <div class="num">MYP Personal Project &middot; Panav K Bysani &middot; Grade 10</div>
  <h1>The Quiet<br>Layer</h1>
  <p class="lead">Measuring which parts of a shop people can actually see.</p>
</section>""")

    s.append("""
<section class="slide">
  <div class="num">Where this started</div>
  <h2 class="sm">Same flight. Same date. Same seat, free at check in.</h2>
  <div class="row">
    <div class="pan phone ctr">
      <div class="who c">Nothing pre&nbsp;selected</div>
      %s
      <div class="big">&#8377;4,550</div>
    </div>
    <div class="pan phone ctr">
      <div class="who h">Every default accepted</div>
      %s
      <div class="big h">&#8377;5,748</div>
    </div>
    <div class="pan" style="max-width:30ch">
      <p class="cap" style="margin-top:0">A difference of <b>&#8377;1,198</b>,
        and not one screen told a lie.</p>
      <p class="cap">Two boxes were ticked before I arrived. A free option was
        styled as a grey link. The convenience fee appeared only on the last
        page.</p>
      <p class="cap">Both of these are screens from the simulator I built for
        this project.</p>
    </div>
  </div>
</section>""" % (im("pay_control"), im("pay_tactics")))

    s.append("""
<section class="slide">
  <div class="num">Why I chose this</div>
  <h2>A few of my own purchases did not end where I expected them to.</h2>
  <p>I have agreed to something because a timer was running, found an item in a
    basket I did not put there, and seen the real total for the first time at
    the payment screen.</p>
  <p>I want to work in business and marketing. That eventually means being the
    person who decides what a page says and what it costs. I would rather find
    out now which of these methods genuinely change what people do, and which
    only look as though they do.</p>
  <p class="cap">That is also why it is worth anyone else's time. A seller who
    knows which methods are noticed can stop paying for the ones that are not
    working, and a buyer who can name a method has a far better chance of
    seeing it.</p>
</section>""")

    s.append("""
<section class="slide">
  <div class="num">Global context</div>
  <h1 style="font-size:clamp(30px,5.4vw,76px)">Identities and<br>relationships</h1>
  <p>A sale is a relationship between two parties who are each supposed to know
    what is happening.</p>
  <p>Almost every method in this project works by changing what one side knows.
    The question nobody has answered is whether the other side can tell.</p>
</section>""")

    s.append("""
<section class="slide">
  <div class="num">The problem</div>
  <h2 class="sm">The methods are documented. What people notice is not.</h2>
  <div class="pan full">%s</div>
  <p class="cap capw">Three of these four values can be looked up in a law report or
    a journal. The fourth is empty in every entry, and it is the one that
    decides whether the other three matter. A method that works and is noticed
    is expensive, because the sale arrives with resentment attached. A method
    that works and is not noticed is cheap.</p>
</section>""" % im("catalogue_top"))

    s.append("""
<section class="slide">
  <div class="num">Learning goal</div>
  <p class="lead">To learn how commercial persuasion works, where each method
    came from, and how to measure a claim about human behaviour properly
    instead of assuming it is true.</p>
  <div class="rule"></div>
  <p class="cap" style="margin-top:0">The second half is the harder half. One
    of the best known findings in this field, that prices ending in nine sell
    more, failed to replicate in a preregistered study of 266 people and 4,788
    decisions. Another, false urgency, performed marginally <b>below</b> doing
    nothing at all when it was tested against a control.</p>
</section>""")

    s.append("""
<section class="slide">
  <div class="num">Product goal</div>
  <h2 class="wide">A web application in three parts.</h2>
  <div class="three">
    <div class="c">
      <div class="n">01</div>
      <h3>Catalogue</h3>
      <p>Persuasion methods with their origin, their evidence and their legal
         standing in India, the EU, the UK and the US.</p>
    </div>
    <div class="c">
      <div class="n">02</div>
      <h3>Simulator</h3>
      <p>Two mock shops that put a person inside a real purchase and record
         what they do rather than what they say.</p>
    </div>
    <div class="c">
      <div class="n">03</div>
      <h3>Scorecard</h3>
      <p>One printable page a seller can run their own checkout through,
         without reading anything else.</p>
    </div>
  </div>
  <p class="cap">The catalogue explains, the simulator measures, and the
    scorecard is the only part a busy person would ever use. All three have to
    exist or none of them is worth building.</p>
</section>""")

    s.append("""
<section class="slide">
  <div class="num">Product, part one</div>
  <h2 class="sm">138 methods, audited one company at a time.</h2>
  <div class="row">
    <div class="pan tall" style="flex:0 0 auto">%s</div>
    <div class="pan" style="flex:1">
      %s
      <p class="cap" style="margin-top:2vh">Each entry carries its mechanism,
        the year it was first used commercially, where it descends from, a
        global and an Indian example, the published evidence for whether it
        works, and its status in four jurisdictions.</p>
      <p class="cap" style="margin-top:1vh">The hatched cell is the point of
        the whole project. It is empty in all 138.</p>
    </div>
  </div>
</section>""" % (im("entry_rename"), im("entry_strip")))

    s.append("""
<section class="slide">
  <div class="num">What the catalogue found</div>
  <h2 class="sm">A method is normally in use for years before any rule names it.</h2>
  <div class="pan wideimg">%s</div>
  <p class="cap capw">Across 75 companies, the clearest finding is also the
    cheapest to state. When the European Union banned the words light and mild
    on cigarette packs in 2003, the packs became gold, blue and silver, the
    filter ventilation was unchanged, and a year after the American ban
    <b>92 per cent</b> of smokers said finding their usual brand was still
    easy. Name a word and you get a new word.</p>
</section>""" % im("chart_lag"))

    s.append("""
<section class="slide">
  <div class="num">What the catalogue found</div>
  <h2 class="sm">One of the six layers has never been reached by any rule, anywhere.</h2>
  <div class="pan wideimg">%s</div>
  <p class="cap capw">Story and ritual is the layer where a product attaches itself
    to an occasion: the diamond at an engagement, the toy inside the meal, the
    streak you do not want to break. Fourteen methods, no rule in any of the
    four jurisdictions. Courts have reached it. No rule names anything in it.</p>
</section>""" % im("chart_layers"))

    s.append("""
<section class="slide">
  <div class="num">Product, part two</div>
  <h2 class="sm">A shop that does not exist, which records what people do rather than what they say.</h2>
  <div class="row">
    <div class="pan phone ctr">
      <div class="who">Step 1, choose a flight</div>%s</div>
    <div class="pan phone ctr">
      <div class="who">Step 3, choose a seat</div>%s</div>
    <div class="pan" style="max-width:24ch">
      <p class="cap" style="margin-top:0">The clock is counting down and
        nothing expires. A seat is free at check in and the link saying so is
        grey. Every click, every price and the time between them is written to
        a log.</p>
      <p class="cap">Afterwards the participant is asked what they noticed,
        from a list that includes three methods which were never on the page.
        Those are there so false alarms can be subtracted.</p>
    </div>
  </div>
</section>""" % (im("sim_fares"), im("sim_extras")))

    s.append("""
<section class="slide">
  <div class="num">The part I will not cut</div>
  <h2 class="sm">Every scenario is built twice.</h2>
  <div class="row">
    <div class="pan phone ctr">
      <div class="who c">Control</div>%s
      <div class="note">Nothing pre&nbsp;ticked. Fee shown from the start.</div>
    </div>
    <div class="pan phone ctr">
      <div class="who h">With the methods</div>%s
      <div class="note">Two boxes ticked. One labelled recommended.</div>
    </div>
    <div class="pan" style="max-width:26ch">
      <p class="cap" style="margin-top:0">Identical items. Identical prices.
        One difference.</p>
      <p class="cap">If the plan has to be cut I will drop a scenario, then
        drop participants. The control version is never cut, because without
        it there is no way to know whether anything on the right changed
        anything at all.</p>
    </div>
  </div>
</section>""" % (im("extras_control"), im("extras_tactics")))

    s.append("""
<section class="slide">
  <div class="num">Product, part three</div>
  <h2 class="sm">One page, for the person who decides what the checkout does.</h2>
  <div class="pan full">%s</div>
  <p class="cap capw">Open your own purchase flow, start at the first screen, finish
    at payment, and tick what you find. The verdict column is written from the
    legal data, so it updates itself when the catalogue does.</p>
</section>""" % im("scorecard"))

    s.append("""
<section class="slide">
  <div class="num">Success criteria</div>
  <h2 class="wide">Six, each with a number and a date.</h2>
  <table>
    <tr><th>Criterion</th><th>Measured by</th><th>Due</th><th>Status</th></tr>
    <tr><td class="k">1 &nbsp;Coverage</td><td>60 methods across all six layers,
      from at least 20 company audits</td><td class="d">24 Oct</td>
      <td class="ok">Met, 138 from 75</td></tr>
    <tr><td class="k">2 &nbsp;Evidence</td><td>Every entry carries a named,
      dated source and a graded strength</td><td class="d">24 Oct</td>
      <td class="ok">Met</td></tr>
    <tr><td class="k">3 &nbsp;Law</td><td>Status in India, the EU, the UK and
      the US, each with a named instrument</td><td class="d">24 Oct</td>
      <td class="ok">Met</td></tr>
    <tr><td class="k">4 &nbsp;Instrument</td><td>Five scripted runs per
      scenario, zero discrepancies between screen and log</td>
      <td class="d">18 Oct</td><td class="ok">Passed once, to rerun</td></tr>
    <tr><td class="k">5 &nbsp;Data</td><td>At least 20 participants through
      both versions</td><td class="d">27 Oct</td><td class="todo">Not started</td></tr>
    <tr><td class="k">6 &nbsp;Use by others</td><td>10 people outside the
      project find 3 or more methods in their own checkout, unaided</td>
      <td class="d">29 Oct</td><td class="todo">Not started</td></tr>
  </table>
  <p class="cap">Criterion six is the one that tests whether this is useful to
    anybody but me. If an outsider cannot find three methods in a shop they
    already use, the scorecard has failed whatever the catalogue says.</p>
</section>""")

    s.append("""
<section class="slide">
  <div class="num">Timeline &middot; 25 days left</div>
  <h2 class="wide">The research is done. The measurement is not.</h2>
  <div class="pan wideimg">%s</div>
  <p class="cap capw">The binding constraint is participants, because every figure
    this project exists to produce depends on people going through the
    simulator. Nothing else on this chart can substitute for it.</p>
</section>""" % im("chart_plan"))

    s.append("""
<section class="slide">
  <div class="num">How I am acquiring the ATL skills</div>
  <h2 class="wide">Two skills, and where each one was forced on me.</h2>
  <div class="row" style="gap:4vw">
  <div class="atl" style="flex:1">
    <div class="t">Thinking &middot; Critical thinking</div>
    <div class="q">&ldquo;Revise understanding based on new information and
      evidence.&rdquo;</div>
    <p>My first conclusion was that regulators reach the transaction and stop
      at the design. At 63 companies that was too strong and I replaced it. At
      72 companies one file contradicted the replacement, so I narrowed it
      again. Three versions, each one forced by a company that did not fit.</p>
  </div>
  <div class="atl" style="border-color:var(--amber);flex:1">
    <div class="t">Research &middot; Information literacy</div>
    <div class="q">&ldquo;Evaluate and select information sources based on
      their appropriateness to specific tasks.&rdquo;</div>
    <p>Six grades, from a court judgment down to an unadjudicated allegation.
      One regulator's report is graded at the weakest grade because it is not
      public, is denied and has never been tested. One widely quoted figure
      stayed in the catalogue with a note saying its original source could not
      be traced, rather than being repeated as fact.</p>
  </div>
</section>""")

    s.append("""
<section class="slide">
  <div class="num">Where it stands today</div>
  <h2 class="sm">The catalogue is finished. The column it exists to fill is still empty.</h2>
  <div class="row" style="gap:4.5vw;margin-top:1vh">
    <div class="pan"><div class="who c">Built and checked</div>
      <ul style="margin-top:1.4vh">
        <li>138 methods, 75 company audits, 358 findings</li>
        <li>Two shops, each built twice, 10 scripted runs, zero discrepancies</li>
        <li>One scorecard, generated from the data rather than typed</li>
      </ul>
    </div>
    <div class="pan"><div class="who h">Still to do</div>
      <ul style="margin-top:1.4vh">
        <li>Twenty people through the simulator</li>
        <li>Ten outsiders through the scorecard</li>
        <li>138 visibility figures, currently zero</li>
      </ul>
    </div>
  </div>
  <div class="rule"></div>
  <p class="lead" style="margin-bottom:0">Thank you. I am happy to take
    questions.</p>
</section>""")

    return "\n".join(s)


JS = """
<div id="nav">
  <span id="pos">1 / 1</span>
  <button id="prev">&#8592;</button>
  <button id="next">&#8594;</button>
  <button id="fs">Full screen</button>
</div>
<script>
var sl = document.querySelectorAll('.slide'), i = 0;
function go(n){
  i = Math.max(0, Math.min(sl.length - 1, n));
  for (var k = 0; k < sl.length; k++) sl[k].className = 'slide' + (k === i ? ' on' : '');
  document.getElementById('pos').textContent = (i + 1) + ' / ' + sl.length;
  document.getElementById('bar').style.width = ((i + 1) / sl.length * 100) + '%';
}
document.addEventListener('keydown', function(e){
  if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') { go(i + 1); e.preventDefault(); }
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') { go(i - 1); e.preventDefault(); }
  if (e.key === 'Home') go(0);
  if (e.key === 'End') go(sl.length - 1);
  if (e.key === 'f' || e.key === 'F') {
    if (document.fullscreenElement) document.exitFullscreen();
    else document.documentElement.requestFullscreen();
  }
});
document.getElementById('next').onclick = function(){ go(i + 1); };
document.getElementById('prev').onclick = function(){ go(i - 1); };
document.getElementById('fs').onclick = function(){
  if (document.fullscreenElement) document.exitFullscreen();
  else document.documentElement.requestFullscreen();
};
document.getElementById('stage').addEventListener('click', function(e){
  if (e.target.closest('#nav')) return;
  go(e.clientX < window.innerWidth * 0.26 ? i - 1 : i + 1);
});
go(0);
</script>
"""


def main():
    crop_strip()
    pack()
    html = ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
            "<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<title>The Quiet Layer, Personal Project</title>\n"
            "<style>" + CSS + "</style>\n</head>\n<body>\n"
            "<div id=\"stage\">\n<div id=\"bar\"></div>\n"
            + slides() + "\n" + JS + "\n</div>\n</body>\n</html>\n")

    for ch in ("\u2014", "\u2013"):
        if ch in html:
            raise SystemExit("banned dash in deck")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    n = len(re.findall(r'<section class="slide', html))
    print("\nwrote index.html  %d slides  %.1f MB" % (n, len(html) / 1e6))


if __name__ == "__main__":
    main()
