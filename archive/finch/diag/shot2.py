from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1050},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/user/deploy/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    pg.select_option("#layout","two"); pg.wait_for_timeout(2000)
    pg.click("#run")
    for _ in range(180):
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    pg.wait_for_timeout(800)
    pg.screenshot(path="/home/user/diag/two_chip.png")
    print("errors:",errs)
    print("verdict:",pg.evaluate("()=>document.getElementById('verd').innerText"))
    print("human:",pg.evaluate("()=>document.getElementById('degA').innerText"),
          "waste:",pg.evaluate("()=>document.getElementById('wA').innerText"))
    print("grown:",pg.evaluate("()=>document.getElementById('degB').innerText"),
          "waste:",pg.evaluate("()=>document.getElementById('wB').innerText"))
    b.close()
