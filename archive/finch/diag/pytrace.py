"""Does the browser's GA (crossover+mutation, pop 24) match Python's
trajectory generation by generation? Python: gen0 153.6, gen10 129.3,
gen25 126.2, gen50 121.7, gen109 119.5"""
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
      const marks=[0,10,25,50,80,109];
      const trace=[]; let best=-1e18;
      for(let g=0;g<110;g++){
        const rate=0.035*(1-0.55*Math.min(g/260,1));
        const sc=population.map(m=>({m,f:fitness(m)}));
        sc.sort((a,b)=>b.f-a.f);
        if(sc[0].f>best) best=sc[0].f;
        if(marks.includes(g)) trace.push({g, best:+(-best).toFixed(2)});
        const el=4;
        const nx=sc.slice(0,el).map(s=>Uint8Array.from(s.m));
        while(nx.length<24){
          const i=(Math.random()*12)|0, j=(Math.random()*12)|0;
          nx.push(mutate(crossover(sc[i].m,sc[j].m),rate));
        }
        population=nx;
      }
      return {trace, baseline:+baseline.peak.toFixed(2)};
    }""")
    print("baseline:", out["baseline"])
    py={0:153.62,10:129.27,25:126.16,50:121.74,80:120.42,109:119.47}
    print(f"{'gen':>5}{'browser':>10}{'python':>10}")
    for t in out["trace"]:
        print(f"{t['g']:>5}{t['best']:>10}{py.get(t['g'],''):>10}")
    b.close()
