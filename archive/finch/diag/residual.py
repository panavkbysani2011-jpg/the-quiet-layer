"""Which answer is correct, 271.25 or 253.04?

Take the temperature field the JS solver produces and evaluate the residual of
the governing equation in float64. The true solution makes every cell balance:
    sum_nb Gc (T_nb - T) + Gv (Tinf - T) + q = 0
Whichever field has a near zero residual is the physical solution.
"""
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
      document.getElementById('layout').value='centre'; applyLayout();
      document.getElementById('preset').value='al_still'; applyPreset();
      recompute();
      let g=population[0];
      for(let a=0;a<NN;a++) tmpMask[a]=(g[a]||source[a])&&!blocked[a]?1:0;
      const m=Uint8Array.from(connected(tmpMask,scratch));
      const out={mask:Array.from(m), src:Array.from(source), N:N, dx:P.dx,
                 k:P.k, tz:P.tz, h:P.h, u:P.u, emis:P.emis, Lflow:P.Lflow,
                 Tinf:P.Tinf, Q:P.Q, hfield:Array.from(hField(m))};
      const T1=solveT(m,1200,true);  out.T_1200=Array.from(T1);
      const T2=solveT(m,150000,true); out.T_150k=Array.from(T2);
      return out;
    }""")
    b.close()

N = d["N"]
mask = np.array(d["mask"]).reshape(N, N).astype(bool)
src  = np.array(d["src"]).reshape(N, N).astype(bool)
hf   = np.array(d["hfield"], dtype=np.float64).reshape(N, N)
dx, k, tz, Tinf, emis = d["dx"], d["k"], d["tz"], d["Tinf"], d["emis"]
Gc = k * tz
q = np.zeros((N, N)); q[src & mask] = d["Q"] / (src & mask).sum()
SIG = 5.670374419e-8

def residual(Tflat, label):
    T = np.array(Tflat, dtype=np.float64).reshape(N, N)
    Tk, Ik = T + 273.15, Tinf + 273.15
    hrad = emis * SIG * (Tk*Tk + Ik*Ik) * (Tk + Ik)
    htot = hf + hrad
    Gv = 2.0 * htot * dx * dx
    R = np.zeros((N, N))
    for di, dj in ((-1,0),(1,0),(0,-1),(0,1)):
        nb = np.roll(np.roll(T, di, 0), dj, 1)
        nbm = np.roll(np.roll(mask, di, 0), dj, 1)
        if di == -1: nbm[-1,:] = False
        if di ==  1: nbm[0,:]  = False
        if dj == -1: nbm[:,-1] = False
        if dj ==  1: nbm[:,0]  = False
        R += np.where(nbm, Gc*(nb - T), 0.0)
    R += Gv*(Tinf - T) + q
    R = np.where(mask, R, 0.0)
    # normalise by the total heat put in, so it reads as a percentage
    scale = q.sum()
    print(f"{label:<28} peak {T[mask].max():8.4f} C   "
          f"max cell imbalance {np.abs(R).max()/scale*100:9.4f}% of Q")

residual(d["T_1200"],  "JS 1200 sweeps")
residual(d["T_150k"],  "JS 150000 sweeps")

mat = ph.Material2(k=k, t_z=tz, h_iso=d["h"], T_inf=Tinf, emis=emis,
                   u_air=d["u"], L_flow=d["Lflow"])
Tpy = ph.solve2(mask, mat, dx, Q=q, channel=True, radiation=True,
                iters=200, tol=1e-13)
residual(np.nan_to_num(Tpy, nan=0.0).ravel(), "Python direct sparse solve")
