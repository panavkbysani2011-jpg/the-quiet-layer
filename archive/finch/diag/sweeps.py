"""How many SOR sweeps are actually needed, and what does a residual-based
stop cost versus the current fixed 60?"""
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
      const designs=[];
      for(let i=0;i<8;i++){ let d=randomDesign();
        for(let j=0;j<15;j++) d=mutate(d,0.12); designs.push(d); }

      const rows=[];
      for(const it of [60,120,240,360,600,900,1500,2500]){
        let worst=0;
        for(const d of designs){
          const v=peakOf(d,it), truth=peakOf(d,6000);
          worst=Math.max(worst,Math.abs(v-truth));
        }
        rows.push({sweeps:it, worst_err:+worst.toFixed(4)});
      }

      // timing
      const t=(it)=>{ const s=performance.now();
        for(const d of designs) peakOf(d,it); return (performance.now()-s)/designs.length; };
      return {rows, ms_60:+t(60).toFixed(2), ms_300:+t(300).toFixed(2),
              ms_600:+t(600).toFixed(2), ms_1200:+t(1200).toFixed(2)};
    }""")
    print(json.dumps(out, indent=1))
    b.close()
