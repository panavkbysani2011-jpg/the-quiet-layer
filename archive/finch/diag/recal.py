"""Budget change moved the designs, so the archive axis windows measured for
269 cell designs no longer fit 425 cell designs. Re-measure them the same way
the code comment says they were measured: many independent restarts with large
mutations, then take the dense p10..p90 region."""
from playwright.sync_api import sync_playwright
import statistics as st
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    res={}
    for mat in ["steel_thin","al_forced"]:
        vals=pg.evaluate("""(mat)=>{
          document.getElementById('layout').value='centre'; applyLayout();
          document.getElementById('preset').value=mat; applyPreset();
          recompute();
          // raw elongation and reach, BEFORE normalisation
          function raw(mask){
            let sy=0,sx=0,sn=0;
            for(let a=0;a<NN;a++) if(source[a]){ sy+=(a/N)|0; sx+=a%N; sn++; }
            const cy=sn?sy/sn:N/2, cx=sn?sx/sn:N/2;
            let n=0,my=0,mx=0;
            for(let i=0;i<N;i++)for(let j=0;j<N;j++){const a=idx(i,j);
              if(!mask[a])continue; my+=i;mx+=j;n++;}
            if(!n) return null; my/=n; mx/=n;
            let vyy=0,vxx=0,vxy=0,rs=0;
            for(let i=0;i<N;i++)for(let j=0;j<N;j++){const a=idx(i,j);
              if(!mask[a])continue;
              const dy=i-my,dx=j-mx; vyy+=dy*dy; vxx+=dx*dx; vxy+=dy*dx;
              rs+=Math.hypot(i-cy,j-cx);}
            vyy/=n;vxx/=n;vxy/=n;
            const tr=vyy+vxx, det=vyy*vxx-vxy*vxy;
            const disc=Math.max(0,tr*tr/4-det);
            const l1=tr/2+Math.sqrt(disc), l2=Math.max(1e-9,tr/2-Math.sqrt(disc));
            return [Math.sqrt(l1/l2), rs/n];
          }
          const el=[], re=[];
          for(let r=0;r<60;r++){
            let d=randomDesign();
            for(let k=0;k<25;k++){
              d=mutate(d,0.25);
              for(let a=0;a<NN;a++) tmpMask[a]=(d[a]||source[a])&&!blocked[a]?1:0;
              const mm=connected(tmpMask,scratch);
              const v=raw(mm); if(v){el.push(v[0]); re.push(v[1]);}
            }
          }
          return {el,re};
        }""", mat)
        el=sorted(vals["el"]); re=sorted(vals["re"])
        q=lambda a,f: a[int(f*(len(a)-1))]
        res[mat]=dict(el_p10=round(q(el,.10),3), el_p90=round(q(el,.90),3),
                      re_p10=round(q(re,.10),3), re_p90=round(q(re,.90),3),
                      n=len(el))
        print(mat, res[mat], flush=True)
    b.close()
