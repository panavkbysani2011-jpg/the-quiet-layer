"""Is the two-chip advantage a one-off, or does it hold across materials?
If it holds everywhere, it can be framed as a general finding rather than
an anecdote. Also record how much metal the conventional design wastes."""
from playwright.sync_api import sync_playwright
import time

def run(pg, cap=200):
    pg.click("#run")
    t0=time.time()
    while time.time()-t0 < cap:
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    return pg.evaluate("""()=>({
      h:+document.getElementById('degA').innerText.replace(/[^\\d.]/g,''),
      g:+document.getElementById('degB').innerText.replace(/[^\\d.]/g,''),
      wh:document.getElementById('wA').innerText,
      wg:document.getElementById('wB').innerText})""")

with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1400,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    print(f"{'layout':<10}{'material':<14}{'fins':>8}{'grown':>8}{'gain':>8}{'finWaste':>10}")
    for lay,lab in [("centre","centre"),("two","two"),("three","three")]:
        for mat,ml in [("al_forced","Al 1mm fan"),("steel_thin","Steel .3 fan")]:
            pg.select_option("#layout",lay); pg.wait_for_timeout(400)
            pg.select_option("#preset",mat); pg.wait_for_timeout(1500)
            r=run(pg)
            gain=(r["h"]-r["g"])/r["h"]*100
            print(f"{lab:<10}{ml:<14}{r['h']:>8}{r['g']:>8}{gain:>7.1f}%{r['wh']:>10}", flush=True)
    b.close()
