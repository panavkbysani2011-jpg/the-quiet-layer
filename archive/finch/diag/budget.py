"""The browser skips over-budget fin configs instead of trimming them, so the
baseline may use far less metal than allowed. Both sides then get that smaller
number, which handicaps the whole comparison. Quantify it."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""()=>{
      const rows=[];
      for(const M of ['al_still','al_forced','al_thin','steel','steel_thin']){
        document.getElementById('layout').value='centre'; applyLayout();
        document.getElementById('preset').value=M; applyPreset();
        recompute();
        const budget=Math.floor(0.22*NN);
        // what do the fin configs actually cost?
        const costs=[];
        for(const nf of [4,6,8,10,12,16]) for(const w of [1,2,3]){
          const m=radialFins(nf,w);
          let n=0; for(let a=0;a<NN;a++) if(m[a]) n++;
          costs.push({nf,w,n,legal:n<=budget});
        }
        rows.push({mat:M, budget, chosen:baseline.n, nf:baseline.nf, w:baseline.w,
                   used_pct:Math.round(baseline.n/budget*100),
                   costs:costs.filter(c=>c.legal).map(c=>c.n).sort((a,b)=>b-a).slice(0,3),
                   illegal:costs.filter(c=>!c.legal).length});
      }
      return rows;
    }""")
    for r in out:
        print(f"{r['mat']:<12} budget {r['budget']:>4}  baseline uses {r['chosen']:>4} "
              f"({r['used_pct']:>3}%)  {r['nf']} fins w{r['w']}  "
              f"largest legal opts {r['costs']}  {r['illegal']} configs skipped as over budget")
    b.close()
