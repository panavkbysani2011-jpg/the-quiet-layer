"""Cross-validate the FIXED JavaScript solver against physics2.py.

Exports a mask + all parameters from the browser, solves the identical
problem in Python, compares peak temperature. The site claims the two
implementations agree to 0.0001 C, so that claim must still hold after
the radiation fix.
"""
import json, sys, numpy as np
sys.path.insert(0, "/home/user/sim")
from playwright.sync_api import sync_playwright
import physics2 as ph

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.goto("file:///home/user/fix/tool.html", wait_until="load")
    pg.wait_for_timeout(2500)

    data = pg.evaluate("""() => {
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='steel_thin'; applyPreset();
      recompute();
      const out=[];
      // radial fin baseline, a well defined shape both sides can build
      const m = baseline.mask;
      const T = solveT(m, 4000, true);
      let pk=-1e9; for(let a=0;a<NN;a++) if(m[a]&&T[a]>pk) pk=T[a];

      // also a grown design
      let g=population[0];
      for(let a=0;a<NN;a++) tmpMask[a]=(g[a]||source[a])&&!blocked[a]?1:0;
      const gm=connected(tmpMask,scratch);
      const T2=solveT(gm,4000,true);
      let pk2=-1e9; for(let a=0;a<NN;a++) if(gm[a]&&T2[a]>pk2) pk2=T2[a];

      return {N:N, dx:P.dx, k:P.k, tz:P.tz, h:P.h, u:P.u, emis:P.emis,
              Lflow:P.Lflow, Tinf:P.Tinf, Q:P.Q,
              mask:Array.from(m), peak:pk,
              mask2:Array.from(gm), peak2:pk2,
              src:Array.from(source)};
    }""")
    b.close()

N = data["N"]
mat = ph.Material2(k=data["k"], t_z=data["tz"], h_iso=data["h"],
                  T_inf=data["Tinf"], emis=data["emis"],
                  u_air=data["u"], L_flow=data["Lflow"])
src = np.array(data["src"]).reshape(N, N).astype(bool)
nsrc = src.sum()

for tag, mkey, pkey in [("radial fins", "mask", "peak"),
                        ("grown design", "mask2", "peak2")]:
    mask = np.array(data[mkey]).reshape(N, N).astype(bool)
    Q = np.zeros((N, N))
    Q[src & mask] = data["Q"] / nsrc
    T = ph.solve2(mask, mat, data["dx"], Q=Q, channel=True, radiation=True,
                  iters=60, tol=1e-10)
    py = float(np.nanmax(T[mask]))
    js = data[pkey]
    print(f"{tag:>14}  python {py:10.4f}   js {js:10.4f}   diff {abs(py-js):.4f}")
