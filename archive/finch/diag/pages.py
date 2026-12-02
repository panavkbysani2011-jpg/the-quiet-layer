from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    for f in ["index","findings","tool"]:
        pg=b.new_page(viewport={"width":1440,"height":1000})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.goto(f"file:///home/user/fix/{f}.html",wait_until="load")
        pg.wait_for_timeout(2000)
        ov=pg.evaluate("()=>document.documentElement.scrollWidth>window.innerWidth+2")
        print(f"{f:>9}.html  errors={errs}  h-overflow={ov}")
        pg.close()
    # mobile
    pg=b.new_page(viewport={"width":412,"height":900})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load"); pg.wait_for_timeout(2000)
    print("mobile 412 overflow:",pg.evaluate("()=>document.documentElement.scrollWidth>414"))
    b.close()
