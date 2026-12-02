"""Run the LIVE site and the FIXED file on the identical setup, and report
what a user actually sees."""
from playwright.sync_api import sync_playwright
import time

def trial(pg, label):
    pg.wait_for_timeout(2500)
    pg.select_option("#layout","two"); pg.wait_for_timeout(2000)
    pg.click("#run")
    t0=time.time(); stopped=False
    while time.time()-t0 < 75:
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): stopped=True; break
    human=pg.evaluate("()=>document.getElementById('degA').innerText")
    grown=pg.evaluate("()=>document.getElementById('degB').innerText")
    waste=pg.evaluate("()=>document.getElementById('wA').innerText")
    cells=pg.evaluate("()=>baseline.n"); budget=pg.evaluate("()=>maxCells")
    print(f"\n--- {label} ---")
    print(f"  stops by itself : {stopped}")
    print(f"  conventional    : {human}   (using {cells}/{budget} cells = {round(cells/budget*100)}% of budget)")
    print(f"  optimised       : {grown}")
    print(f"  fins wasting    : {waste} of metal never gets hot")

with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1400,"height":1000})
    pg.goto("https://finch-heatsink-ruddy.vercel.app/tool.html",wait_until="load")
    trial(pg,"LIVE SITE (what your teacher opens today)")
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    trial(pg,"FIXED FILE (sitting on my machine, not deployed)")
    b.close()
