"""Score the PYTHON-evolved shape using the BROWSER solver, and vice versa.
Separates 'search is weaker' from 'physics differs'."""
import json
from playwright.sync_api import sync_playwright
sh=json.load(open('/tmp/pyshapes.json'))
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""(sh)=>{
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_forced'; applyPreset();
      recompute();
      const score=arr=>{
        const m=Uint8Array.from(arr);
        let n=0; for(let a=0;a<NN;a++) if(m[a]) n++;
        const T=solveT(m,2000,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(m[a]&&T[a]>pk) pk=T[a];
        return {peak:+pk.toFixed(2), cells:n};
      };
      return {py_best:score(sh.best), py_base:score(sh.base),
              browser_base:{peak:+baseline.peak.toFixed(2), cells:baseline.n}};
    }""", sh)
    print("python evolved shape, scored by BROWSER :", out["py_best"])
    print("   python said 119.47")
    print("python baseline shape, scored by BROWSER:", out["py_base"])
    print("   python said 143.17")
    print("browser's own baseline                  :", out["browser_base"])
    b.close()
