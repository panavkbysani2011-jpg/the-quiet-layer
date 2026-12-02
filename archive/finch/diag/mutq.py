"""Hill-climb with ONLY mutation, from an identical start, and see how far
each implementation's mutate() can descend. Isolates mutation quality from
population dynamics."""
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
      // greedy hill climb, 2600 evaluations = same as GA 24x110
      let cur=randomDesign(); let curF=fitness(cur);
      const trace=[];
      for(let i=0;i<2600;i++){
        const c=mutate(cur,0.035);
        const f=fitness(c);
        if(f>curF){ curF=f; cur=c; }
        if(i%400===0) trace.push({i, peak:+(-curF).toFixed(2)});
      }
      trace.push({i:2600, peak:+(-curF).toFixed(2)});
      return {trace, baseline:+baseline.peak.toFixed(2)};
    }""")
    print("baseline:", out["baseline"])
    for t in out["trace"]:
        print(f"   eval {t['i']:>5}  best {t['peak']}")
    print("python GA reached 119.47 (score) / 118.6 (true) in 2640 evals")
    b.close()
