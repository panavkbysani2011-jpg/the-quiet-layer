"""Python reaches 119.5 C with pop 24 x 110 generations x 3 seeds.
Browser default stops early via stall>70. Give the browser the SAME effort."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""()=>{
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_forced'; applyPreset();
      const res=[];
      for(const seed of [0,1,2]){
        recompute();
        let best=1e9;
        for(let g=0;g<300;g++){
          const m=oneStep();
          for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
          const mm=connected(tmpMask,scratch);
          const T=solveT(mm,1200,AIRFLOW);
          let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
          if(pk<best) best=pk;
        }
        res.push(+best.toFixed(2));
      }
      return {baseline:+baseline.peak.toFixed(2), runs:res,
              best:Math.min(...res)};
    }""")
    imp=(out["baseline"]-out["best"])/out["baseline"]*100
    print("baseline        :", out["baseline"])
    print("3 seeds         :", out["runs"])
    print("best            :", out["best"])
    print(f"improvement     : {imp:.2f}%")
    print("python got      : 119.47 -> 16.55%")
    b.close()
