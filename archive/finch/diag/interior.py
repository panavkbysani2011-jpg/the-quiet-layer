"""KEY DIFFERENCE FOUND?
Python crossover: regrow to 97%, then if OVER budget remove RANDOM cells
from anywhere (m & ~source), then reconnect. That random interior removal can
punch HOLES in the middle of a blob, which is how branches/channels form.
Browser: only ever prunes TIPS (nb<=2). It can never open an interior hole.
Test: add interior hole-punching to the browser and see if it reaches 119."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""()=>{
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_forced'; applyPreset();

      const norm=m=>{for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        return Uint8Array.from(connected(tmpMask,scratch));};

      // crossover that mimics python: regrow to 97% then random-trim to budget
      function xover2(a1,a2){
        const m=new Uint8Array(NN);
        const vert=Math.random()<0.5, cut=1+((Math.random()*(N-2))|0);
        for(let i=0;i<N;i++) for(let j=0;j<N;j++){
          const a=idx(i,j);
          const useB=vert?(j>=cut):(i>=cut);
          m[a]=(useB?a2[a]:a1[a])||source[a]?1:0;
          if(blocked[a]) m[a]=0;
        }
        connected(m,scratch); m.set(scratch);
        growTo(m, Math.ceil(maxCells*0.97));
        // RANDOM removal from anywhere, python style
        let n=0; for(let a=0;a<NN;a++) if(m[a]) n++;
        let over=n-maxCells;
        if(over>0){
          const cand=[];
          for(let a=0;a<NN;a++) if(m[a]&&!source[a]) cand.push(a);
          for(let k=0;k<over&&cand.length;k++){
            const r=(Math.random()*cand.length)|0;
            m[cand[r]]=0; cand[r]=cand[cand.length-1]; cand.pop();
          }
          connected(m,scratch); m.set(scratch);
        }
        return m;
      }

      function run(xf, gens){
        initPop();
        let best=-1e18;
        for(let g=0;g<gens;g++){
          const rate=0.035*(1-0.55*Math.min(g/260,1));
          const sc=population.map(m=>({m,f:fitness(m)}));
          sc.sort((a,b)=>b.f-a.f);
          if(sc[0].f>best) best=sc[0].f;
          const nx=sc.slice(0,4).map(s=>Uint8Array.from(s.m));
          while(nx.length<24){
            const i=(Math.random()*12)|0, j=(Math.random()*12)|0;
            nx.push(mutate(xf(sc[i].m,sc[j].m),rate));
          }
          population=nx;
        }
        return +(-best).toFixed(2);
      }
      recompute();
      const base=+baseline.peak.toFixed(2);
      const old=run(crossover,150);
      recompute();
      const neu=run(xover2,150);
      return {base, old_crossover:old, python_style:neu};
    }""")
    print("baseline           :", out["base"])
    print("browser crossover  :", out["old_crossover"])
    print("python-style xover :", out["python_style"])
    print("python target      : 119.47")
    b.close()
