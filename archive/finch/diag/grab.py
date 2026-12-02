"""Capture clean, large images of the two canvases for the two-chip case."""
from playwright.sync_api import sync_playwright
import time, os
os.makedirs("/home/user/presentation/img", exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1500,"height":1000},device_scale_factor=3)
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    pg.select_option("#layout","two"); pg.wait_for_timeout(400)
    pg.select_option("#preset","steel_thin"); pg.wait_for_timeout(2000)
    pg.click("#run")
    t0=time.time()
    while time.time()-t0<200:
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    pg.wait_for_timeout(600)
    pg.locator("#cvA").screenshot(path="/home/user/presentation/img/two_human.png")
    pg.locator("#cvB").screenshot(path="/home/user/presentation/img/two_grown.png")
    print("two chips:", pg.evaluate("()=>document.getElementById('degA').innerText"),
          "vs", pg.evaluate("()=>document.getElementById('degB').innerText"),
          "| waste", pg.evaluate("()=>document.getElementById('wA').innerText"))

    # single centred chip, for the contrast slide
    pg.select_option("#layout","centre"); pg.wait_for_timeout(2000)
    pg.click("#run"); t0=time.time()
    while time.time()-t0<200:
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    pg.wait_for_timeout(600)
    pg.locator("#cvA").screenshot(path="/home/user/presentation/img/one_human.png")
    pg.locator("#cvB").screenshot(path="/home/user/presentation/img/one_grown.png")
    print("one chip:", pg.evaluate("()=>document.getElementById('degA').innerText"),
          "vs", pg.evaluate("()=>document.getElementById('degB').innerText"),
          "| waste", pg.evaluate("()=>document.getElementById('wA').innerText"))
    b.close()
