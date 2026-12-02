from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/user/quiz/index.html",wait_until="load")
    pg.wait_for_timeout(500)
    ov=pg.evaluate("()=>document.documentElement.scrollWidth>392")
    print("390px horizontal overflow:",ov,"| errors:",errs)
    b.close()
