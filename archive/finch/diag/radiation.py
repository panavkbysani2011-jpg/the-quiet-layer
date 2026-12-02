"""Do different thermal regimes produce MEASURABLY different shapes?
If yes, the project is literally adaptive radiation: one algorithm, many
morphologies, each fitted to its environment. Measure elongation and reach
of the evolved winner in each regime."""
from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1400,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    print(f"{'regime':<26}{'elong':>8}{'reach':>8}{'compact':>9}{'peak':>9}")
    for mat,lab in [("al_still","Al 1mm STILL air"),
                    ("al_forced","Al 1mm fan"),
                    ("steel_thin","Steel 0.3mm strong fan")]:
        pg.select_option("#layout","centre"); pg.wait_for_timeout(300)
        pg.select_option("#preset",mat); pg.wait_for_timeout(1500)
        pg.click("#run")
        t0=time.time()
        while time.time()-t0<200:
            pg.wait_for_timeout(1000)
            if not pg.evaluate("()=>running"): break
        r=pg.evaluate("""()=>{
          // rebuild champion mask
          const sc=population.map(m=>({m,f:fitness(m)}));
          sc.sort((a,b)=>b.f-a.f);
          const m=sc[0].m;
          for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
          const mm=connected(tmpMask,scratch);
          let sy=0,sx=0,sn=0;
          for(let a=0;a<NN;a++) if(source[a]){sy+=(a/N)|0;sx+=a%N;sn++;}
          const cy=sy/sn, cx=sx/sn;
          let n=0,my=0,mx=0;
          for(let i=0;i<N;i++)for(let j=0;j<N;j++){const a=idx(i,j);
            if(!mm[a])continue; my+=i;mx+=j;n++;}
          my/=n;mx/=n;
          let vyy=0,vxx=0,vxy=0,rs=0,perim=0;
          for(let i=0;i<N;i++)for(let j=0;j<N;j++){const a=idx(i,j);
            if(!mm[a])continue;
            const dy=i-my,dx=j-mx; vyy+=dy*dy;vxx+=dx*dx;vxy+=dy*dx;
            rs+=Math.hypot(i-cy,j-cx);
            let open=0;
            if(i===0||!mm[a-N])open++; if(i===N-1||!mm[a+N])open++;
            if(j===0||!mm[a-1])open++; if(j===N-1||!mm[a+1])open++;
            perim+=open;
          }
          vyy/=n;vxx/=n;vxy/=n;
          const tr=vyy+vxx,det=vyy*vxx-vxy*vxy;
          const disc=Math.max(0,tr*tr/4-det);
          const l1=tr/2+Math.sqrt(disc),l2=Math.max(1e-9,tr/2-Math.sqrt(disc));
          const T=solveT(mm,1200,AIRFLOW);
          let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk)pk=T[a];
          // compactness: perimeter per cell. low = blobby, high = branchy
          return {el:Math.sqrt(l1/l2), reach:rs/n, per:perim/n, peak:pk};
        }""")
        print(f"{lab:<26}{r['el']:>8.2f}{r['reach']:>8.2f}{r['per']:>9.2f}{r['peak']:>9.1f}", flush=True)
    b.close()
