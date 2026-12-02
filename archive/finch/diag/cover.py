from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":900,"height":1300},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/user/design/cover.html",wait_until="load")
    pg.wait_for_timeout(1200)
    pg.locator(".page").screenshot(path="/home/user/design/cover.png")
    pg.pdf(path="/home/user/design/cover.pdf", format="A4", print_background=True)
    print("errors:",errs,"| cover.png + cover.pdf written")
    b.close()
