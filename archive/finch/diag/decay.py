"""Browser oneStep DECAYS the mutation rate:
   rate = b0*(1-0.55*min(gen/260,1))
Python uses a CONSTANT 0.035. With recompute() called per seed the browser's
gen counter also resets. Test constant vs decaying rate, matched effort."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""()=>{
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_forced'; applyPreset();
      const peakOf=m=>{for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch); const T=solveT(mm,1200,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a]; return pk;};

      // hand rolled GA so the rate schedule is fully controlled
      function ga(rateFn, gens){
        initPop();
        let best=1e9;
        for(let g=0; g<gens; g++){
          const rate=rateFn(g);
          const sc=population.map(m=>({m,f:fitness(m)}));
          sc.sort((a,b)=>b.f-a.f);
          const el=Math.max(2,(sc.length/6)|0);
          const nx=sc.slice(0,el).map(s=>Uint8Array.from(s.m));
          const half=Math.max(2,(sc.length/2)|0);
          while(nx.length<sc.length){
            const a=sc[(Math.random()*half)|0].m, b2=sc[(Math.random()*half)|0].m;
            nx.push(mutate(crossover(a,b2),rate));
          }
          population=nx;
          const pk=peakOf(sc[0].m); if(pk<best) best=pk;
        }
        return best;
      }
      recompute();
      const base=baseline.peak;
      const decay=[], flat=[];
      for(let s=0;s<3;s++){
        recompute(); decay.push(+ga(g=>0.035*(1-0.55*Math.min(g/260,1)),300).toFixed(2));
        recompute(); flat .push(+ga(()=>0.035,300).toFixed(2));
      }
      return {base:+base.toFixed(2), decay, flat};
    }""")
    print("baseline           :", out["base"])
    print("decaying rate      :", out["decay"], " best", min(out["decay"]))
    print("constant 0.035     :", out["flat"],  " best", min(out["flat"]))
    for lbl,k in [("decay","decay"),("flat","flat")]:
        imp=(out["base"]-min(out[k]))/out["base"]*100
        print(f"   {lbl:<6} improvement {imp:.2f}%")
    print("python reference   : 143.17 -> 119.47 = 16.55%")
    b.close()
