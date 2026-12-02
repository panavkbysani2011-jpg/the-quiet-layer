"""Browser fitness uses 240 sweeps. Python uses a DIRECT SPARSE SOLVE (exact).
If 240 sweeps misranks designs, the GA climbs the wrong hill. Measure the
fitness error and test whether raising it changes the search outcome."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""()=>{
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_forced'; applyPreset();
      recompute();
      // how wrong is a 240-sweep peak vs converged, on evolved-like designs?
      let d=randomDesign(); const errs=[];
      for(let i=0;i<25;i++){
        d=mutate(d,0.035);
        for(let a=0;a<NN;a++) tmpMask[a]=(d[a]||source[a])&&!blocked[a]?1:0;
        const mm=Uint8Array.from(connected(tmpMask,scratch));
        const t1=solveT(mm,240,AIRFLOW);
        let p1=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&t1[a]>p1) p1=t1[a];
        const t2=solveT(mm,4000,AIRFLOW);
        let p2=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&t2[a]>p2) p2=t2[a];
        errs.push(Math.abs(p1-p2));
      }
      errs.sort((a,b)=>b-a);
      return {worst:+errs[0].toFixed(4), median:+errs[12].toFixed(4)};
    }""")
    print("fitness solver error at 240 sweeps: worst", out["worst"], " median", out["median"])
    b.close()
