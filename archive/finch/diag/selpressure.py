"""Python: parents drawn from rng.integers(0, max(2, pop//2)) = top 12,
elite=4. Browser oneStep: half = pop/2 = 12, el = pop/6 = 4. Identical.
BUT python passes T into mutate for cold-tip pruning; browser recomputes T
inside mutate with only 40 sweeps. Test whether the 40-sweep T is too crude
to identify cold tips correctly."""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)
    out=pg.evaluate("""()=>{
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_forced'; applyPreset();
      recompute();
      const norm=m=>{for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        return Uint8Array.from(connected(tmpMask,scratch));};
      const d=norm(randomDesign());
      const t40=solveT(d,40,AIRFLOW); const a40=Array.from(t40);
      const t2k=solveT(d,2000,AIRFLOW); const a2k=Array.from(t2k);
      let worst=0, n=0, sum=0;
      for(let a=0;a<NN;a++) if(d[a]){
        const e=Math.abs(a40[a]-a2k[a]); worst=Math.max(worst,e); sum+=e; n++;
      }
      // does 40 sweeps rank tips the same as converged?
      const tips=[];
      for(let a=0;a<NN;a++){
        if(!d[a]||source[a]) continue;
        const i=(a/N)|0,j=a%N; let c=0;
        if(i>0&&d[a-N])c++; if(i<N-1&&d[a+N])c++;
        if(j>0&&d[a-1])c++; if(j<N-1&&d[a+1])c++;
        if(c<=2) tips.push(a);
      }
      const by40=[...tips].sort((x,y)=>a40[x]-a40[y]).slice(0,20);
      const by2k=[...tips].sort((x,y)=>a2k[x]-a2k[y]).slice(0,20);
      const overlap=by40.filter(x=>by2k.includes(x)).length;
      return {worst_err:+worst.toFixed(2), mean_err:+(sum/n).toFixed(2),
              tips:tips.length, coldest20_overlap:overlap};
    }""")
    print("40-sweep field error: worst", out["worst_err"], " mean", out["mean_err"])
    print("tips:", out["tips"], " coldest-20 agreement with converged:",
          out["coldest20_overlap"], "/20")
    b.close()
