"""Is the aluminium loss a real physics result or just not enough search?
Give the GA far more compute and several restarts. If it still loses, the
result is physical."""
import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    res={}
    for mat in ["al_forced","al_still","steel_thin"]:
        best=None; human=None
        for trial in range(3):
            pg.select_option("#layout","centre"); pg.wait_for_timeout(200)
            pg.select_option("#preset",mat); pg.wait_for_timeout(1200)
            # heavy search: big population, many generations, no early stop
            r=pg.evaluate("""()=>{
              document.getElementById('pop').value=60;
              document.getElementById('pop').dispatchEvent(new Event('input'));
              initPop();
              let bestPeak=1e9;
              for(let g=0; g<600; g++){
                const m=oneStep();
                for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
                const mm=connected(tmpMask,scratch);
                const T=solveT(mm,1200,AIRFLOW);
                let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
                if(pk<bestPeak) bestPeak=pk;
              }
              return {grown:bestPeak, human:baseline.peak, cells:baseline.n};
            }""")
            if best is None or r["grown"]<best: best=r["grown"]
            human=r["human"]
        res[mat]={"human":round(human,1),"grown_best_of_3":round(best,1),
                  "gain_pct":round((human-best)/human*100,1)}
        print(mat, res[mat], flush=True)
    b.close()
    json.dump(res,open("/home/user/diag/longrun.json","w"),indent=1)
