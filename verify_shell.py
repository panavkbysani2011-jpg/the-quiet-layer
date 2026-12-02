#!/usr/bin/env python3
"""
W1. The shell render gate.

Routing is proven by the HTTP rewrites in make-web, the catchall. This is
the check that a 200 that paints an empty app is still a fail. It loads
every route in a real browser, and a route that does not fill the app is
the route that is broken, and the broken route is the one named, not the
batch. A console error is a load failure, and a load failure is the fail,
and the fail is the build that does not ship.

Run against the deployed build, not the source, because the source is
not what hosts, and the host is the check.

Run: python verify_shell.py [base]
     base defaults to a scratch server on the web build.
"""

import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

ROUTES = [
    "/", "/lab", "/sim/flight", "/sim/flight/xray", "/catalog",
    "/catalog/false-urgency", "/companies", "/scorecard", "/research",
    "/study", "/ethics", "/badges", "/login", "/withdrawal", "/cookies",
    "/privacy", "/admin",
]

# the route that is not a route. The 404, the house style one.
UNKNOWN = "/this-route-does-not-exist"


def serve(root, port):
    import http.server
    import functools
    import threading

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=root, **kw)

        def send_error(self, code, *args, **kw):
            # the catchall, T1. Anything that is not a real file is the SPA.
            with open(os.path.join(root, "index.html"), "rb") as f:
                body = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            p = self.path.split("?")[0]
            f = os.path.join(root, p.lstrip("/"))
            if p in ("/", "/index.html") or (os.path.exists(f) and not os.path.isdir(f)):
                return super().do_GET()
            return self.send_error(404)

        def log_message(self, *a):
            pass

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port),
                                          functools.partial(Handler))
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    return srv, "http://127.0.0.1:%d" % port


def main():
    web = os.path.join(HERE, "web")
    if not os.path.isdir(web):
        print("web build missing. run: py make-web.py")
        return 1
    base = sys.argv[1] if len(sys.argv) > 1 else None
    srv = None
    if not base:
        srv, base = serve(web, 4431)
    time.sleep(0.4)

    from playwright.sync_api import sync_playwright

    def launch_browser(pw):
        for kw in ({"channel": "msedge"}, {"channel": "chrome"}, {}):
            try:
                return pw.chromium.launch(**kw)
            except Exception:
                continue
        return pw.chromium.launch()

    ok = 0
    bad = []
    with sync_playwright() as pw:
        br = launch_browser(pw)
        pg = br.new_page(viewport={"width": 1280, "height": 800})
        errs = []

        def on_err(m):
            errs.append(getattr(m, "message", None) or str(m))

        pg.on("pageerror", on_err)

        for r in ROUTES + [UNKNOWN]:
            errs.clear()
            pg.goto(base + r)
            pg.wait_for_timeout(400)   # the fetch of the two JSONs
            app = pg.eval_on_selector("#app", "el => el.innerHTML.length")
            title = pg.title()
            contented = app > 200
            clean = len(errs) == 0
            passed = contented and clean
            ok += 1 if passed else 0
            mark = "OK  " if passed else "FAIL"
            if not passed:
                bad.append(r)
            tshow = (title[:28] + "...") if len(title) > 28 else title
            print("%s  %-22s app %5d chars  title %s  %s"
                  % (mark, r, app, tshow,
                     "console clean" if clean else "console: " + " | ".join(errs[:3])))

        br.close()

    if srv:
        srv.shutdown()

    print("\nshell render gate: %d of %d routes load and paint, no console errors."
          % (ok, len(ROUTES) + 1))
    if bad:
        print("FAIL: " + ", ".join(bad))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
