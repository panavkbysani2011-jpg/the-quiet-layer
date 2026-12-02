"""My last test read maxCells AFTER recompute() overwrites it with baseline.n,
so 100% was trivially true. Compute the TRUE budget from the slider instead."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"]); pg=b.new_page(viewport={"width":1400,"height":1000})
    for url,lab in [("https://finch-heatsink-ruddy.vercel.app/tool.html","LIVE"),
                    ("file:///home/user/fix/tool.html","LOCAL FIXED")]:
        pg.goto(url,wait_until="load"); pg.wait_for_timeout(2500)
        r=pg.evaluate("""()=>{
          const out=[];
          for(const L of ['centre','two']){
            document.getElementById('layout').value=L; applyLayout();
            document.getElementById('preset').value='steel_thin'; applyPreset();
            recompute();
            const trueBudget=Math.floor((+document.getElementById('bud').value/100)*NN);
            out.push({layout:L, trueBudget, controlUses:baseline.n,
                      pct:Math.round(baseline.n/trueBudget*100),
                      fins:baseline.nf, peak:+baseline.peak.toFixed(1)});
          }
          return out;
        }""")
        print(f"--- {lab} ---")
        for x in r:
            print(f"  {x['layout']:<7} budget {x['trueBudget']:>4}  control uses {x['controlUses']:>4} "
                  f"({x['pct']:>3}%)  {x['fins']} fins  {x['peak']} C")
    b.close()
