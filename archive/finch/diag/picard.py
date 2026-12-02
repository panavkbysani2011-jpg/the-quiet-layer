"""In still air radiation DOMINATES convection (h_rad ~ 16 vs h_conv ~ 2.2),
which makes plain Picard substitution oscillate: a hot field gives a large
h_rad, which gives a cold field, which gives a small h_rad, and so on.
Print the outer pass sequence to confirm, and test damping as the cure.
"""
import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.goto("file:///home/user/fix/tool.html", wait_until="load")
    pg.wait_for_timeout(2500)

    out = pg.evaluate("""() => {
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_still'; applyPreset();
      recompute();
      let g=population[0];
      for(let a=0;a<NN;a++) tmpMask[a]=(g[a]||source[a])&&!blocked[a]?1:0;
      const mask=Uint8Array.from(connected(tmpMask,scratch));

      const Gc=P.k*P.tz, hm=hField(mask);
      const qCell=P.Q/Math.max(1,countSource());
      const omega=Math.min(1.92,2/(1+Math.sin(Math.PI/N)));
      const T=new Float64Array(NN), dg=new Float64Array(NN), bb=new Float64Array(NN);
      const hr=new Float64Array(NN);

      // alpha = 1 is plain substitution, alpha < 1 damps it
      function run(alpha, nouter, inner){
        for(let a=0;a<NN;a++){ T[a]=mask[a]?P.Tinf:0; hr[a]=0; }
        const seq=[];
        for(let o=0;o<nouter;o++){
          for(let i=0;i<N;i++) for(let j=0;j<N;j++){
            const a=idx(i,j);
            if(!mask[a]){ dg[a]=1; bb[a]=0; T[a]=0; continue; }
            const target=hRad(T[a]);
            hr[a]=hr[a]+alpha*(target-hr[a]);
            const Gv=2*(hm[a]+hr[a])*P.dx*P.dx;
            let d=Gv;
            if(i>0&&mask[a-N]) d+=Gc;
            if(i<N-1&&mask[a+N]) d+=Gc;
            if(j>0&&mask[a-1]) d+=Gc;
            if(j<N-1&&mask[a+1]) d+=Gc;
            dg[a]=d; bb[a]=Gv*P.Tinf+(source[a]?qCell:0);
          }
          for(let it=0;it<inner;it++)
            for(let c=0;c<2;c++)
              for(let i=0;i<N;i++)
                for(let j=(i+c)&1;j<N;j+=2){
                  const a=idx(i,j); if(!mask[a]) continue;
                  let s=bb[a];
                  if(i>0&&mask[a-N]) s+=Gc*T[a-N];
                  if(i<N-1&&mask[a+N]) s+=Gc*T[a+N];
                  if(j>0&&mask[a-1]) s+=Gc*T[a-1];
                  if(j<N-1&&mask[a+1]) s+=Gc*T[a+1];
                  T[a]+=omega*(s/dg[a]-T[a]);
                }
          let pk=-1e9; for(let a=0;a<NN;a++) if(mask[a]&&T[a]>pk) pk=T[a];
          seq.push(+pk.toFixed(3));
        }
        return seq;
      }
      return {
        undamped_alpha_1_0: run(1.0, 20, 1500),
        damped_alpha_0_5  : run(0.5, 20, 1500),
        damped_alpha_0_3  : run(0.3, 20, 1500)
      };
    }""")
    print(json.dumps(out, indent=1))
    b.close()
