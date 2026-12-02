"""The radial fin baseline still differs from Python by up to 0.14 C while
grown designs agree to 0.001 C. Fins are long thin one cell wide structures,
which are the slowest possible case for SOR. Test whether more sweeps closes
it, and how much that costs."""
import sys, numpy as np
sys.path.insert(0, "/home/user/sim")
from playwright.sync_api import sync_playwright
import physics2 as ph

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.goto("file:///home/user/fix/tool.html", wait_until="load")
    pg.wait_for_timeout(2500)
    d = pg.evaluate("""() => {
      const res={};
      for(const M of ['al_forced','al_thin','al_still','steel_thin']){
        document.getElementById('layout').value='centre'; applyLayout();
        document.getElementById('preset').value=M; applyPreset();
        recompute();
        const m=baseline.mask, o={};
        for(const it of [900,1200,3000,6000,12000]){
          const t0=performance.now();
          const T=solveT(m,it,true);
          const ms=performance.now()-t0;
          let pk=-1e9; for(let a=0;a<NN;a++) if(m[a]&&T[a]>pk) pk=T[a];
          o["sw"+it]={peak:+pk.toFixed(4), ms:+ms.toFixed(1)};
        }
        res[M]={runs:o, mask:Array.from(m), src:Array.from(source),
                N:N, dx:P.dx, k:P.k, tz:P.tz, h:P.h, u:P.u, emis:P.emis,
                Lflow:P.Lflow, Tinf:P.Tinf, Q:P.Q};
      }
      return res;
    }""")
    b.close()

for M, c in d.items():
    N = c["N"]
    mat = ph.Material2(k=c["k"], t_z=c["tz"], h_iso=c["h"], T_inf=c["Tinf"],
                       emis=c["emis"], u_air=c["u"], L_flow=c["Lflow"])
    mask = np.array(c["mask"]).reshape(N, N).astype(bool)
    src = np.array(c["src"]).reshape(N, N).astype(bool)
    Q = np.zeros((N, N)); Q[src & mask] = c["Q"] / (src & mask).sum()
    T = ph.solve2(mask, mat, c["dx"], Q=Q, channel=True, radiation=True,
                  iters=200, tol=1e-13)
    py = float(np.nanmax(T[mask]))
    print(f"\n{M}   python exact {py:.4f}")
    for k2, v in c["runs"].items():
        print(f"   {k2:>7}  peak {v['peak']:9.4f}  err {abs(v['peak']-py):7.4f}"
              f"  {v['ms']:6.1f} ms")
