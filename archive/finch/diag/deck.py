from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":810},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/user/presentation/index.html",wait_until="load")
    pg.wait_for_timeout(900)
    n=pg.evaluate("()=>document.querySelectorAll('.slide').length")
    print("slides:",n,"errors:",errs)
    for s in [3,5,8,10]:
        for _ in range(s-1): pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(450)
        pg.screenshot(path=f"/home/user/diag/slide{s}.png")
        pg.keyboard.press("Home"); pg.wait_for_timeout(250)
    # overflow check
    for s in range(n):
        pg.keyboard.press("Home")
        for _ in range(s): pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(120)
        ov=pg.evaluate("""()=>{const el=document.querySelector('.slide.on');
          return el.scrollHeight>el.clientHeight+2||el.scrollWidth>el.clientWidth+2;}""")
        if ov: print("  OVERFLOW on slide",s+1)
    print("overflow scan done")
    b.close()
