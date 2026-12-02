from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1150},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    pg.click('[data-mode="me"]'); pg.wait_for_timeout(1000)
    pg.click("#run")
    for _ in range(150):
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    pg.wait_for_timeout(800)
    pg.screenshot(path="/home/user/diag/final_me.png")
    print("ERRORS:",errs)
    print("bins:",pg.evaluate("()=>archive.size"),"gen:",pg.evaluate("()=>gen"))
    print("modenote:",pg.evaluate("()=>document.getElementById('modenote').innerText")[:200])
    b.close()
