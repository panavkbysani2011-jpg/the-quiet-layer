"""Python keeps a GLOBAL best (bestm) across all generations and reports it.
Browser elite = top 4 of CURRENT population only. If a good design is lost,
the browser cannot recover it. Also: does the browser's elite actually
survive intact? Test by tracking whether best-so-far ever gets WORSE."""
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
      const seq=[]; let regress=0, prevTop=-1e18;
      for(let g=0;g<60;g++){
        const sc=population.map(m=>({m,f:fitness(m)}));
        sc.sort((a,b)=>b.f-a.f);
        if(g>0 && sc[0].f < prevTop-1e-6) regress++;
        prevTop=sc[0].f;
        if(g%10===0) seq.push({g, top:+(-sc[0].f).toFixed(2)});
        const nx=sc.slice(0,4).map(s=>Uint8Array.from(s.m));
        while(nx.length<24){
          const i=(Math.random()*12)|0, j=(Math.random()*12)|0;
          nx.push(mutate(crossover(sc[i].m,sc[j].m),0.035));
        }
        population=nx;
      }
      // KEY TEST: does re-evaluating an unchanged elite give the same score?
      const e=Uint8Array.from(population[0]);
      const f1=fitness(e), f2=fitness(e), f3=fitness(e);
      return {seq, regressions:regress,
              elite_repeat:[+(-f1).toFixed(4),+(-f2).toFixed(4),+(-f3).toFixed(4)]};
    }""")
    for s in out["seq"]: print(f"   gen {s['g']:>3}  top {s['top']}")
    print("generations where top got WORSE:", out["regressions"])
    print("same elite scored 3x:", out["elite_repeat"])
    b.close()
