"""al_still disagrees with Python by up to 6.2 C while every other material
agrees to ~0.005 C. Two candidate causes:
  (a) SOR has not converged: still air has tiny h, so G_cond/G_conv is huge
      and the iteration is very slow.
  (b) the natural convection air speed estimate differs between the two.
Distinguish by pushing the sweep count far up and by checking the h field.
"""
import sys, numpy as np, json
sys.path.insert(0, "/home/user/sim")
from playwright.sync_api import sync_playwright
import physics2 as ph

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.goto("file:///home/user/fix/tool.html", wait_until="load")
    pg.wait_for_timeout(2500)

    d = pg.evaluate("""() => {
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_still'; applyPreset();
      recompute();
      let g=population[0];
      for(let a=0;a<NN;a++) tmpMask[a]=(g[a]||source[a])&&!blocked[a]?1:0;
      const m=Uint8Array.from(connected(tmpMask,scratch));
      const peaks={};
      for(const it of [1200,6000,20000,60000,150000]){
        const T=solveT(m,it,true);
        let pk=-1e9; for(let a=0;a<NN;a++) if(m[a]&&T[a]>pk) pk=T[a];
        peaks["sw_"+it]=+pk.toFixed(4);
      }
      // ratio that governs SOR difficulty
      const Gc=P.k*P.tz, Gv=2*P.h*P.dx*P.dx;
      const hm=hField(m);
      let hmin=1e9,hmax=-1e9,hsum=0,n=0;
      for(let a=0;a<NN;a++) if(m[a]){ hmin=Math.min(hmin,hm[a]);
        hmax=Math.max(hmax,hm[a]); hsum+=hm[a]; n++; }
      return {peaks, Gc:Gc, Gv:Gv, ratio:Gc/Gv,
              h_min:+hmin.toFixed(4), h_max:+hmax.toFixed(4),
              h_mean:+(hsum/n).toFixed(4),
              mask:Array.from(m), src:Array.from(source),
              N:N, dx:P.dx, k:P.k, tz:P.tz, h:P.h, u:P.u, emis:P.emis,
              Lflow:P.Lflow, Tinf:P.Tinf, Q:P.Q};
    }""")
    b.close()

print("JS peak vs sweep count:", json.dumps(d["peaks"], indent=1))
print(f"G_cond/G_conv = {d['ratio']:.0f}   (large means slow SOR)")
print(f"JS h field: min {d['h_min']}  mean {d['h_mean']}  max {d['h_max']}")

N = d["N"]
mat = ph.Material2(k=d["k"], t_z=d["tz"], h_iso=d["h"], T_inf=d["Tinf"],
                   emis=d["emis"], u_air=d["u"], L_flow=d["Lflow"])
mask = np.array(d["mask"]).reshape(N, N).astype(bool)
src = np.array(d["src"]).reshape(N, N).astype(bool)
Q = np.zeros((N, N)); Q[src & mask] = d["Q"] / (src & mask).sum()
hpy = ph.h_convect(mask, mat, d["dx"])
print(f"PY h field: min {np.nanmin(hpy[mask]):.4f}  mean {np.nanmean(hpy[mask]):.4f}"
      f"  max {np.nanmax(hpy[mask]):.4f}")
T = ph.solve2(mask, mat, d["dx"], Q=Q, channel=True, radiation=True,
              iters=80, tol=1e-12)
print(f"PY peak (direct sparse solve, exact): {float(np.nanmax(T[mask])):.4f}")
