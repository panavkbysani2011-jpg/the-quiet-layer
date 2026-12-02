from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":760,"height":1000},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///home/user/quiz/index.html",wait_until="load")
    pg.wait_for_timeout(600)
    # consent
    pg.check("#consent"); pg.select_option("#age","19 to 30")
    assert not pg.is_disabled("#start"), "start still disabled"
    pg.screenshot(path="/home/user/diag/q1.png")
    pg.click("#start"); pg.wait_for_timeout(300)
    # answer all six, always picking the first option
    for n in range(6):
        t=pg.inner_text("#qnum"); 
        pg.locator(".opt").first.click(); pg.wait_for_timeout(200)
    # sliders
    pg.wait_for_selector("#rSelf")
    pg.eval_on_selector("#rSelf","e=>{e.value=20;e.dispatchEvent(new Event('input'))}")
    pg.eval_on_selector("#rOther","e=>{e.value=75;e.dispatchEvent(new Event('input'))}")
    pg.screenshot(path="/home/user/diag/q2.png")
    pg.click("#finish"); pg.wait_for_timeout(500)
    print("gap:",pg.inner_text("#gapNum"))
    print("head:",pg.inner_text("#rHead"))
    print("lead:",pg.inner_text("#rLead")[:160])
    print("csv:",pg.input_value("#csv"))
    pg.screenshot(path="/home/user/diag/q3.png", full_page=True)
    print("ERRORS:",errs)
    b.close()
