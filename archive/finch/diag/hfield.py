"""Grown designs agree to 0.001 C but radial fins sit at a fixed 0.14 C offset
that no amount of solver work removes. That points at the convection field,
not the solver. Compare h cell by cell for the fin mask."""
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
      document.getElementById('preset').value='al_forced'; applyPreset();
      recompute();
      const m=baseline.mask;
      return {mask:Array.from(m), h:Array.from(hField(m)),
              src:Array.from(source), N:N, dx:P.dx, k:P.k, tz:P.tz, h_iso:P.h,
              u:P.u, emis:P.emis, Lflow:P.Lflow, Tinf:P.Tinf, Q:P.Q,
              choke:chokeGap()};
    }""")
    b.close()

N = d["N"]
mask = np.array(d["mask"]).reshape(N, N).astype(bool)
hjs = np.array(d["h"], dtype=float).reshape(N, N)
mat = ph.Material2(k=d["k"], t_z=d["tz"], h_iso=d["h_iso"], T_inf=d["Tinf"],
                   emis=d["emis"], u_air=d["u"], L_flow=d["Lflow"])
hpy = ph.h_convect(mask, mat, d["dx"])

diff = np.abs(hjs - hpy)[mask]
print(f"JS choke gap : {d['choke']*1000:.4f} mm")
print(f"PY choke gap : {ph.choke_gap(mat)*1000:.4f} mm"
      if hasattr(ph, "choke_gap") else "")
print(f"h field: max abs diff {diff.max():.6f}   mean {diff.mean():.6f}")
print(f"JS  min {hjs[mask].min():.4f} mean {hjs[mask].mean():.4f} max {hjs[mask].max():.4f}")
print(f"PY  min {hpy[mask].min():.4f} mean {hpy[mask].mean():.4f} max {hpy[mask].max():.4f}")

ii, jj = np.where(mask & (np.abs(hjs - hpy) > 1e-4))
print(f"\ncells differing by >1e-4: {len(ii)} of {mask.sum()}")
for i, j in list(zip(ii, jj))[:12]:
    print(f"  ({i:2d},{j:2d})  js {hjs[i,j]:9.5f}   py {hpy[i,j]:9.5f}")
