import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1100},device_scale_factor=2)
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    pg.click('[data-mode="me"]'); pg.wait_for_timeout(800)
    pg.click("#run")
    for _ in range(120):
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    pg.wait_for_timeout(600)
    pg.screenshot(path="/home/user/diag/me_done.png", full_page=False)
    print("archive bins:", pg.evaluate("()=>archive.size"))
    print("gen:", pg.evaluate("()=>gen"))
    print("done text:", pg.evaluate("()=>document.getElementById('done').innerText")[:300])
    b.close()
