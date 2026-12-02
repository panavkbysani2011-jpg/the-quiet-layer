"""Solver agrees to 0.0000 C, yet the browser SEARCH lands at 142.5 C where
Python reaches 119.5 C on the same case. Check whether the browser's designs
are actually spending the full 425 cell budget."""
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
      const count=m=>{let n=0;for(let a=0;a<NN;a++) if(m[a])n++;return n;};
      const grown=m=>{for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        return count(connected(tmpMask,scratch));};
      const init=population.map(grown);
      // run the GA and watch cell counts
      const trace=[];
      for(let g=0;g<250;g++){
        const m=oneStep();
        if(g%50===0||g===249) trace.push({gen:g, cells:grown(m)});
      }
      return {budget:maxCells, baselineCells:baseline.n,
              initial_min:Math.min(...init), initial_max:Math.max(...init),
              initial_mean:Math.round(init.reduce((a,b)=>a+b)/init.length),
              trace};
    }""")
    print("budget allowed      :", out["budget"])
    print("baseline uses       :", out["baselineCells"])
    print("initial pop cells   : min %d  mean %d  max %d"
          %(out["initial_min"],out["initial_mean"],out["initial_max"]))
    for t in out["trace"]:
        print(f"   gen {t['gen']:>4}  best design uses {t['cells']:>4} cells "
              f"({t['cells']/out['budget']*100:.0f}% of budget)")
    b.close()
