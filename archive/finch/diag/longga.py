"""Every operator matches Python. Maybe the browser GA is simply slower to
converge and 110 generations is not enough. Run 600 generations."""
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
      const seq=[]; let best=-1e18;
      for(let g=0;g<600;g++){
        const rate=0.035*(1-0.55*Math.min(g/260,1));
        const sc=population.map(m=>({m,f:fitness(m)}));
        sc.sort((a,b)=>b.f-a.f);
        if(sc[0].f>best) best=sc[0].f;
        if(g%100===0||g===599) seq.push({g, best:+(-best).toFixed(2)});
        const nx=sc.slice(0,4).map(s=>Uint8Array.from(s.m));
        while(nx.length<24){
          const i=(Math.random()*12)|0, j=(Math.random()*12)|0;
          nx.push(mutate(crossover(sc[i].m,sc[j].m),rate));
        }
        population=nx;
      }
      return {seq, baseline:+baseline.peak.toFixed(2)};
    }""")
    print("baseline:", out["baseline"])
    for s in out["seq"]: print(f"   gen {s['g']:>4}  best {s['best']}")
    b.close()
