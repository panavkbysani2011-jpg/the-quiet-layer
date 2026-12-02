from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":810},device_scale_factor=2)
    pg.goto("file:///home/user/presentation/index.html",wait_until="load")
    pg.wait_for_timeout(1000)
    for s in [13]:
        pg.keyboard.press("Home")
        for _ in range(s-1): pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(400)
        pg.screenshot(path=f"/home/user/diag/f{s}.png")
    print("ok")
    b.close()
