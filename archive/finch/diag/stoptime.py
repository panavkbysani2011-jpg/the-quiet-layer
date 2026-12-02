"""My 75s cap was too short for the two-chip case. Measure how long the
FIXED file actually takes to stop, so I report it honestly."""
from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1400,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    pg.select_option("#layout","two"); pg.wait_for_timeout(2000)
    pg.click("#run"); t0=time.time()
    while time.time()-t0 < 240:
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    el=time.time()-t0
    print(f"stopped after {el:.0f}s at round {pg.evaluate('()=>gen')}")
    print("final:", pg.evaluate("()=>document.getElementById('verd').innerText"))
    b.close()
