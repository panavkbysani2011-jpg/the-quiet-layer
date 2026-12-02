"""HYPOTHESIS: solveT computes hRad(Tf[a]) at ASSEMBLY time using whatever Tf
holds from the PREVIOUS design's solve. The radiation coefficient is therefore
frozen at a stale value and never iterated, so the answer depends on evaluation
ORDER and does not converge no matter how many sweeps are run.

Test: same design, same sweeps, but Tf deliberately poisoned two ways.
Then repeat with RADIATION off. If the spread collapses, hypothesis confirmed.
"""
import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.goto("file:///home/user/fix/tool.html", wait_until="load")
    pg.wait_for_timeout(2500)

    out = pg.evaluate("""() => {
      const peakOf=(m,it)=>{
        for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch);
        const T=solveT(mm,it,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
        return pk;
      };
      const coldStart=()=>{ for(let a=0;a<NN;a++) Tf[a]=P.Tinf; };
      const hotStart =()=>{ for(let a=0;a<NN;a++) Tf[a]=P.Tinf+400; };

      let D=randomDesign(); for(let j=0;j<15;j++) D=mutate(D,0.12);

      const res={};
      const trial=(label)=>{
        const r={};
        for(const it of [60,600,4000]){
          coldStart(); const c=peakOf(D,it);
          hotStart();  const h=peakOf(D,it);
          r["sweeps_"+it]={cold:+c.toFixed(3), hot:+h.toFixed(3),
                           spread:+Math.abs(c-h).toFixed(3)};
        }
        res[label]=r;
      };

      RADIATION=true;  trial("radiation_ON");
      RADIATION=false; trial("radiation_OFF");
      RADIATION=true;

      // Does an OUTER radiation iteration fix it? Re-assemble hRad from the
      // current field a few times instead of once.
      const outer=(m,inner,nouter)=>{
        for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch);
        let T=null;
        for(let o=0;o<nouter;o++) T=solveT(mm,inner,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
        return pk;
      };
      const cold=()=>{ for(let a=0;a<NN;a++) Tf[a]=P.Tinf; };
      const hot =()=>{ for(let a=0;a<NN;a++) Tf[a]=P.Tinf+400; };
      const conv={};
      for(const no of [1,2,4,8,12]){
        cold(); const c=outer(D,200,no);
        hot();  const h=outer(D,200,no);
        conv["outer_"+no]={cold:+c.toFixed(3), hot:+h.toFixed(3),
                           spread:+Math.abs(c-h).toFixed(3)};
      }
      res.outer_iteration_fix=conv;
      return res;
    }""")
    print(json.dumps(out, indent=1))
    b.close()
