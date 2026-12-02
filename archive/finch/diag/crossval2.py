"""Worst-case agreement between the fixed JS solver and physics2.py across
many designs and every material, so the number quoted on the site is a
measured worst case rather than one lucky sample."""
import sys, numpy as np
sys.path.insert(0, "/home/user/sim")
from playwright.sync_api import sync_playwright
import physics2 as ph

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.goto("file:///home/user/fix/tool.html", wait_until="load")
    pg.wait_for_timeout(2500)

    cases = pg.evaluate("""() => {
      const out=[];
      for(const M of Object.keys(PRESETS)){
        document.getElementById('layout').value='centre'; applyLayout();
        document.getElementById('preset').value=M; applyPreset();
        recompute();
        const set=[['fins',baseline.mask]];
        let g=population[0];
        for(let t=0;t<3;t++){
          for(let a=0;a<NN;a++) tmpMask[a]=(g[a]||source[a])&&!blocked[a]?1:0;
          set.push(['grown'+t, Uint8Array.from(connected(tmpMask,scratch))]);
          g=mutate(g,0.10);
        }
        for(const [tag,m] of set){
          const T=solveT(m,6000,true);
          let pk=-1e9; for(let a=0;a<NN;a++) if(m[a]&&T[a]>pk) pk=T[a];
          out.push({mat:M, tag:tag, N:N, dx:P.dx, k:P.k, tz:P.tz, h:P.h,
                    u:P.u, emis:P.emis, Lflow:P.Lflow, Tinf:P.Tinf, Q:P.Q,
                    mask:Array.from(m), src:Array.from(source), peak:pk});
        }
      }
      return out;
    }""")
    b.close()

worst = 0.0; rows = []
for c in cases:
    N = c["N"]
    mat = ph.Material2(k=c["k"], t_z=c["tz"], h_iso=c["h"], T_inf=c["Tinf"],
                       emis=c["emis"], u_air=c["u"], L_flow=c["Lflow"])
    mask = np.array(c["mask"]).reshape(N, N).astype(bool)
    src = np.array(c["src"]).reshape(N, N).astype(bool)
    Q = np.zeros((N, N)); Q[src & mask] = c["Q"] / (src & mask).sum()
    T = ph.solve2(mask, mat, c["dx"], Q=Q, channel=True, radiation=True,
                  iters=80, tol=1e-12)
    py = float(np.nanmax(T[mask])); d = abs(py - c["peak"])
    worst = max(worst, d)
    rows.append((c["mat"], c["tag"], py, c["peak"], d))

print(f"{'material':<12}{'design':<9}{'python':>11}{'js':>11}{'diff':>10}")
for r in rows:
    print(f"{r[0]:<12}{r[1]:<9}{r[2]:>11.4f}{r[3]:>11.4f}{r[4]:>10.4f}")
print(f"\nWORST CASE DISAGREEMENT: {worst:.4f} C over {len(rows)} cases")
