from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":810},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/user/presentation/index.html",wait_until="load")
    pg.wait_for_timeout(1200)
    n=pg.evaluate("()=>document.querySelectorAll('.slide').length")
    print("slides:",n,"errors:",errs)
    bad=[]
    for s in range(n):
        pg.keyboard.press("Home")
        for _ in range(s): pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(140)
        ov=pg.evaluate("""()=>{const el=document.querySelector('.slide.on');
          return el.scrollHeight>el.clientHeight+2||el.scrollWidth>el.clientWidth+2;}""")
        if ov: bad.append(s+1)
    print("overflowing slides:", bad if bad else "none")
    for s in [2,4,13]:
        pg.keyboard.press("Home")
        for _ in range(s-1): pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(400)
        pg.screenshot(path=f"/home/user/diag/n{s}.png")
    b.close()
