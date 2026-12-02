"""Test the LIVE site by BEHAVIOUR, not by grepping for my variable names.
The user says the bugs are fixed. Verify that claim properly."""
from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"]); pg=b.new_page(viewport={"width":1400,"height":1000})
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("https://finch-heatsink-ruddy.vercel.app/tool.html",wait_until="load")
    pg.wait_for_timeout(3000)

    # 1. order dependence (the radiation bug)
    od = pg.evaluate("""()=>{
      let d=randomDesign(); for(let i=0;i<15;i++) d=mutate(d,0.12);
      const peak=()=>{const T=solveT(d,1200,true);
        let p=-1e9;for(let a=0;a<NN;a++) if(d[a]&&T[a]>p)p=T[a];return p;};
      for(let a=0;a<NN;a++) Tf[a]=P.Tinf;      const cold=peak();
      for(let a=0;a<NN;a++) Tf[a]=P.Tinf+400;  const hot=peak();
      return Math.abs(cold-hot);
    }""")

    # 2. budget fairness (the unfair-control bug)
    bud = pg.evaluate("""()=>{
      document.getElementById('layout').value='two'; applyLayout();
      document.getElementById('preset').value='steel_thin'; applyPreset();
      recompute();
      return {budget:maxCells, used:baseline.n, pct:Math.round(baseline.n/maxCells*100)};
    }""")

    # 3. does archive mode terminate?
    pg.click('[data-mode="me"]'); pg.wait_for_timeout(1200)
    pg.click("#run"); t0=time.time(); stopped=False
    while time.time()-t0<150:
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): stopped=True; break
    gen=pg.evaluate("()=>gen")

    print(f"1. order dependence : {od:.6f}   (0 = radiation bug fixed)")
    print(f"2. control budget   : {bud['used']}/{bud['budget']} = {bud['pct']}%  (100% = fair)")
    print(f"3. archive stops    : {stopped} at round {gen}")
    print(f"   JS errors        : {errs}")
    b.close()
