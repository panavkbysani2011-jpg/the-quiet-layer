"""Two questions:
1. Does the champion-stall fix stop while the archive is STILL discovering bins?
2. Are archive elites selected by real performance, or by 60-sweep noise?
"""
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
      MODE="me"; initPop();
      const trace=[];
      let stallLocal=0, best=-1e18, stoppedAt=null;

      for(let r=1;r<=900;r++){
        oneStepME();
        const c=archChampion();
        if(c.s>best+1e-4){ best=c.s; stallLocal=0; } else stallLocal++;
        if(stallLocal>70 && stoppedAt===null) stoppedAt=r;
        if(r%100===0) trace.push({round:r, bins:archive.size, tried:archTried,
                                  champ:+(-best).toFixed(2), stall:stallLocal});
      }

      // fidelity: stored 60-sweep score vs converged 4000-sweep truth
      const conv=(m)=>{
        for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch);
        const T=solveT(mm,4000,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
        return pk;
      };
      const rows=[];
      for(const [k,v] of archive) rows.push({k, stored:-v.s, truth:conv(v.m)});

      const byStored=[...rows].sort((a,b)=>a.stored-b.stored);
      const byTruth =[...rows].sort((a,b)=>a.truth -b.truth);

      let maxErr=0, sumErr=0;
      for(const r of rows){ const e=Math.abs(r.stored-r.truth); maxErr=Math.max(maxErr,e); sumErr+=e; }

      return {
        bins_at_stop: stoppedAt, stopped_at_round: stoppedAt,
        bins_at_1400: archive.size,
        trace,
        elite_by_stored_score: +byStored[0].stored.toFixed(2),
        that_design_true_peak: +byStored[0].truth.toFixed(2),
        actual_best_true_peak: +byTruth[0].truth.toFixed(2),
        champion_is_really_best: byStored[0].k===byTruth[0].k,
        mean_score_error: +(sumErr/rows.length).toFixed(3),
        max_score_error: +maxErr.toFixed(3)
      };
    }""")

    print(json.dumps(out, indent=1))
    print("ERRORS:", errs)
    b.close()
