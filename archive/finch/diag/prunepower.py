"""Python prunes up to n_ops=33 cells then REGROWS to budget.
Browser: nPrune = random*ops where ops = rate*NN*0.5 = 0.035*1936*0.5 = 33.
Same. BUT python's mutate ALSO does a second unconditional regrow loop to
0.97*max_cells, then crossover trims. Check how many cells the browser's
mutate actually CHANGES per call."""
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
      const norm=m=>{for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        return Uint8Array.from(connected(tmpMask,scratch));};
      let d=norm(randomDesign());
      const diffs=[], xdiffs=[];
      for(let i=0;i<40;i++){
        const c=norm(mutate(d,0.035));
        let ch=0; for(let a=0;a<NN;a++) if(c[a]!==d[a]) ch++;
        diffs.push(ch);
        d=c;
      }
      // crossover disruption
      let p1=norm(randomDesign()), p2=norm(randomDesign());
      for(let i=0;i<20;i++){
        const c=norm(crossover(p1,p2));
        let ch=0; for(let a=0;a<NN;a++) if(c[a]!==p1[a]) ch++;
        xdiffs.push(ch);
      }
      const mean=a=>Math.round(a.reduce((x,y)=>x+y)/a.length);
      return {mutate_cells_changed:mean(diffs),
              crossover_cells_changed:mean(xdiffs), budget:maxCells};
    }""")
    print("budget:", out["budget"])
    print("mutate changes    ~", out["mutate_cells_changed"], "cells per call")
    print("crossover changes ~", out["crossover_cells_changed"], "cells per call")
    print("python n_ops max  = 33 prune + up to 33 grow")
    b.close()
