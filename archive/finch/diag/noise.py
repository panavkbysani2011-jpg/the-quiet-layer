"""Test whether fitness() is deterministic. solveT warm-starts from a shared
global Tf, so the SAME mask may score differently depending on what was
evaluated immediately before it."""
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
      const res = {};

      // one fixed design
      const A = randomDesign();
      // a very different design, used to poison the warm start
      let B = randomDesign();
      for(let i=0;i<40;i++) B = mutate(B, 0.30);

      // A evaluated 12 times in a row, no interference
      const clean = [];
      for(let i=0;i<12;i++) clean.push(fitness(A));

      // A evaluated alternating with B (realistic search order)
      const dirty = [];
      for(let i=0;i<12;i++){ fitness(B); dirty.push(fitness(A)); }

      res.clean_first = clean[0];
      res.clean_last  = clean[clean.length-1];
      res.clean_spread = Math.max(...clean) - Math.min(...clean);
      res.dirty_spread = Math.max(...dirty) - Math.min(...dirty);
      res.clean_vs_dirty = Math.abs(clean[clean.length-1] - dirty[dirty.length-1]);
      res.clean = clean.map(v=>+v.toFixed(4));
      res.dirty = dirty.map(v=>+v.toFixed(4));

      // what the 60-sweep fitness believes vs a converged 1200-sweep solve
      const conv = (m) => {
        for(let a=0;a<NN;a++) tmpMask[a]=(m[a]||source[a])&&!blocked[a]?1:0;
        const mm=connected(tmpMask,scratch);
        const T=solveT(mm,4000,AIRFLOW);
        let pk=-1e9; for(let a=0;a<NN;a++) if(mm[a]&&T[a]>pk) pk=T[a];
        return pk;
      };
      res.fitness_peak_60  = -fitness(A);
      res.true_peak_4000   = conv(A);
      return res;
    }""")

    print(json.dumps(out, indent=1))
    print("ERRORS:", errs)
    b.close()
