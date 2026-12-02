"""Python reports SCORE (peak + penalty). Browser displays TRUE PEAK.
Compare both consistently, and also check the browser's penalty maths."""
import json
from playwright.sync_api import sync_playwright
sh=json.load(open('/tmp/pyshapes.json'))
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""(sh)=>{
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_forced'; applyPreset();
      recompute();
      const pyBest=Uint8Array.from(sh.best);
      // browser fitness on python's shape
      const f=fitness(pyBest);
      // true peak
      let n=0; for(let a=0;a<NN;a++) if(pyBest[a]) n++;
      const T=solveT(pyBest,2000,AIRFLOW);
      let pk=-1e9; for(let a=0;a<NN;a++) if(pyBest[a]&&T[a]>pk) pk=T[a];
      // thin fraction, browser definition
      let thin=0;
      for(let a=0;a<NN;a++){
        if(!pyBest[a]||source[a]) continue;
        const i=(a/N)|0,j=a%N; let c=0;
        if(i>0&&pyBest[a-N])c++; if(i<N-1&&pyBest[a+N])c++;
        if(j>0&&pyBest[a-1])c++; if(j<N-1&&pyBest[a+1])c++;
        if(c<2) thin++;
      }
      return {browser_fitness_score:+(-f).toFixed(3),
              browser_true_peak:+pk.toFixed(3),
              browser_thin_frac:+(thin/n).toFixed(4),
              cells:n};
    }""", sh)
    print("PYTHON evolved shape:")
    print("  python score (peak+penalty) : 119.473")
    print("  python TRUE peak            : 118.617")
    print("  python thin fraction        : 0.0682")
    print("  browser score on same shape :", out["browser_fitness_score"])
    print("  browser TRUE peak           :", out["browser_true_peak"])
    print("  browser thin fraction       :", out["browser_thin_frac"])
    b.close()
