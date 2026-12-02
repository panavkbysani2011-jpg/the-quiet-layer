"""Python: grow to >=97% then TRIM DOWN to exactly max_cells.
Browser: growTo(floor(maxCells*0.98)) and never trims up.
So browser designs may sit permanently BELOW budget while the control uses
100%. Measure the population's actual fill across generations."""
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
      const cnt=m=>{for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch); let n=0;
        for(let a=0;a<NN;a++) if(mm[a]) n++; return n;};
      const rows=[];
      for(let g=0;g<60;g++){
        const rate=0.035;
        const sc=population.map(m=>({m,f:fitness(m)}));
        sc.sort((a,b)=>b.f-a.f);
        if(g%15===0){
          const c=population.map(cnt);
          rows.push({g, best_cells:cnt(sc[0].m),
                     mean:Math.round(c.reduce((a,b)=>a+b)/c.length),
                     max:Math.max(...c)});
        }
        const nx=sc.slice(0,4).map(s=>Uint8Array.from(s.m));
        while(nx.length<24){
          const i=(Math.random()*12)|0, j=(Math.random()*12)|0;
          nx.push(mutate(crossover(sc[i].m,sc[j].m),rate));
        }
        population=nx;
      }
      return {budget:maxCells, cap98:Math.floor(maxCells*0.98), rows};
    }""")
    print("budget:", out["budget"], "  growTo cap (98%):", out["cap98"])
    for r in out["rows"]:
        print(f"   gen {r['g']:>3}  best {r['best_cells']:>4}  mean {r['mean']:>4}  max {r['max']:>4}")
    b.close()
