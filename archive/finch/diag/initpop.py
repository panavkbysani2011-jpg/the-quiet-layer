"""Python's initial population already sits at 153-160 C. What does the
browser's initial population look like on the identical problem?"""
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
      const peaks=[], cells=[];
      for(const m of population){
        for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch);
        let n=0; for(let a=0;a<NN;a++) if(mm[a]) n++;
        const T=solveT(mm,1500,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
        peaks.push(+pk.toFixed(1)); cells.push(n);
      }
      peaks.sort((a,b)=>a-b);
      return {best6:peaks.slice(0,6), worst:peaks[peaks.length-1],
              budget:maxCells, cellmin:Math.min(...cells), cellmax:Math.max(...cells)};
    }""")
    print("browser initial population, best 6 :", out["best6"])
    print("worst                              :", out["worst"])
    print("budget", out["budget"], " cells used", out["cellmin"], "to", out["cellmax"])
    print()
    print("python initial population, best 6  : [153.6, 154.7, 158.3, 159.3, 159.8, 160.0]")
    b.close()
