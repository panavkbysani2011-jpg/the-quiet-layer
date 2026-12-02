"""Reproduce the 'infinite loop, never improves' report in both modes."""
import sys, json, time
from playwright.sync_api import sync_playwright

TARGET = sys.argv[1] if len(sys.argv) > 1 else "file:///tmp/finchrepo/flinch/tool.html"
MODE   = sys.argv[2] if len(sys.argv) > 2 else "me"
SECS   = float(sys.argv[3]) if len(sys.argv) > 3 else 45.0

with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(TARGET, wait_until="load")
    pg.wait_for_timeout(2500)

    if MODE == "me":
        pg.click('[data-mode="me"]')
        pg.wait_for_timeout(1200)

    pg.click("#run")
    t0 = time.time()
    samples = []
    while time.time() - t0 < SECS:
        pg.wait_for_timeout(1500)
        s = pg.evaluate("""() => ({
            gen: gen, running: running, stall: stall, converged: converged,
            bestFit: bestFit, archSize: archive.size, archTried: archTried,
            mode: MODE,
            degB: document.getElementById('degB').innerText,
            degA: document.getElementById('degA').innerText,
            phase: document.getElementById('phase').innerText,
            subB: document.getElementById('subB').innerText,
            runBtn: document.getElementById('run').innerText
        })""")
        s["t"] = round(time.time() - t0, 1)
        samples.append(s)

    final = pg.evaluate("() => ({running: running, gen: gen, converged: converged})")
    print(json.dumps({"target": TARGET, "mode": MODE, "samples": samples,
                      "final": final, "errors": errs}, indent=1))
    b.close()
