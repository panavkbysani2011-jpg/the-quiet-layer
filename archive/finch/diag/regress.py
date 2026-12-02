"""Full regression: every material preset x every chip layout, radiation and
airflow toggles, checking determinism and physical sanity everywhere."""
import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("file:///home/user/fix/tool.html", wait_until="load")
    pg.wait_for_timeout(2500)

    out = pg.evaluate("""() => {
      const rows=[], bad=[];
      const peakOf=(m)=>{
        for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch);
        const T=solveT(mm,1200,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
        return pk;
      };
      const layouts=[...document.getElementById('layout').options].map(o=>o.value);
      const mats=Object.keys(PRESETS);

      for(const L of layouts){
        for(const M of mats){
          document.getElementById('layout').value=L; applyLayout();
          document.getElementById('preset').value=M; applyPreset();
          recompute();
          const base=baseline.peak;
          let d=population[0];
          const p1=peakOf(d), p2=peakOf(d), p3=peakOf(d);
          const det = Math.max(Math.abs(p1-p2),Math.abs(p1-p3));
          rows.push({layout:L, mat:M, baseline:+base.toFixed(2),
                     rand:+p1.toFixed(2), det:+det.toFixed(6),
                     cells:baseline.n, fins:baseline.nf});
          if(det>1e-3) bad.push("nondeterministic "+L+"/"+M+" "+det);
          if(!isFinite(base)||base<P.Tinf) bad.push("bad baseline "+L+"/"+M+" "+base);
          if(base>2000) bad.push("implausible baseline "+L+"/"+M+" "+base);
          if(baseline.n<=0) bad.push("empty baseline "+L+"/"+M);
        }
      }

      // toggles must change the answer in the physically correct direction
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='steel_thin'; applyPreset();
      recompute();
      const d0=population[0];
      RADIATION=true;  const withRad=peakOf(d0);
      RADIATION=false; const noRad  =peakOf(d0);
      RADIATION=true;
      AIRFLOW=true;    const withAir=peakOf(d0);
      AIRFLOW=false;   const noAir  =peakOf(d0);
      AIRFLOW=true;

      if(!(withRad < noRad))  bad.push("radiation did not cool: "+withRad+" vs "+noRad);
      if(!(withAir > noAir))  bad.push("channel starvation did not heat: "+withAir+" vs "+noAir);

      return {rows, bad,
        radiation:{on:+withRad.toFixed(2), off:+noRad.toFixed(2),
                   delta:+(noRad-withRad).toFixed(2)},
        airflow:{starved:+withAir.toFixed(2), ideal:+noAir.toFixed(2),
                 delta:+(withAir-noAir).toFixed(2)}};
    }""")

    print("PROBLEMS:", out["bad"] if out["bad"] else "none")
    print("radiation:", out["radiation"])
    print("airflow  :", out["airflow"])
    print(f"\n{'layout':<12}{'material':<12}{'base':>9}{'random':>9}{'det':>10}{'cells':>7}{'fins':>6}")
    for r in out["rows"]:
        print(f"{r['layout']:<12}{r['mat']:<12}{r['baseline']:>9}{r['rand']:>9}{r['det']:>10}{r['cells']:>7}{r['fins']:>6}")
    print("\nJS ERRORS:", errs)
    b.close()
