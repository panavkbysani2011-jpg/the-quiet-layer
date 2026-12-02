"""Final gate: run the exact file that will be committed."""
import shutil, os
os.makedirs("/tmp/dep", exist_ok=True)
for f in ["index.html","findings.html","style.css","home_grown.png","home_human.png"]:
    shutil.copy(f"/home/user/fix/{f}", f"/tmp/dep/{f}")
shutil.copy("/home/user/deploy/tool.html", "/tmp/dep/tool.html")

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/dep/tool.html",wait_until="load"); pg.wait_for_timeout(2500)

    order = pg.evaluate("""()=>{
      let d=randomDesign(); for(let i=0;i<15;i++) d=mutate(d,0.12);
      const peak=()=>{const T=solveT(d,1200,true);
        let p=-1e9;for(let a=0;a<NN;a++) if(d[a]&&T[a]>p)p=T[a];return p;};
      for(let a=0;a<NN;a++) Tf[a]=P.Tinf;      const cold=peak();
      for(let a=0;a<NN;a++) Tf[a]=P.Tinf+400;  const hot=peak();
      return Math.abs(cold-hot);
    }""")
    print(f"order dependence      : {order:.6f}  (must be ~0)")

    for mode in ["ga","me"]:
        pg.reload(wait_until="load"); pg.wait_for_timeout(2200)
        if mode=="me": pg.click('[data-mode="me"]'); pg.wait_for_timeout(900)
        pg.click("#run")
        stopped=False
        for _ in range(180):
            pg.wait_for_timeout(1000)
            if not pg.evaluate("()=>running"): stopped=True; break
        g=pg.evaluate("()=>gen"); a=pg.evaluate("()=>archive.size")
        print(f"{mode:>3} terminates      : {stopped}  at round {g}"
              + (f", {a} shape types" if mode=="me" else ""))
    print("JS errors             :", errs)
    b.close()
