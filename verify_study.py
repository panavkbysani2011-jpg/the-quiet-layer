#!/usr/bin/env python3
"""
W2. The participant pipeline gate: the capture path, end to end.

The study pipeline is five links, and a link that is not tested is the
honest zero forever:

  manifest token -> consent lane -> the instrumented run, the record
  carries the run code -> the export, the session json -> the collector,
  the five pre-specified outputs -> the research page.

The gate exercises all five against the built web/ folder, with a real
headless run, not a fixture: the lane is driven by the browser, the sim
run is scripted through the engine like a participant, and the record the
engine actually wrote is what the collector reads. A link that breaks is
the one named.

Phase A, the lane. A tactics token arrives at the sim with c=tactics and
the run code on the URL, and a control token arrives with c=control. The
decline path hands off with no run code at all, so a record from it has
no code and cannot enter the study, T25: the declined-consent path
creates nothing collectible. The arm is the manifest's, T24, and a lane
that hardcodes the arm breaks the pre-registered split.

Phase B, the run. A scripted flight run in each arm, through the engine,
completes the three questions, and the record the engine stored is the
record the collector will see. The run code is stamped on the record, the
condition agrees with the arm the manifest assigned, and the first click
timings are present.

Phase C, the collector. Four records in, one real tactics run, one real
control run, one visitor run with no code, and one record whose arm does
not agree with its manifest token, the tampered row. The collector keeps
the two, drops the other two, and the five outputs are populated from
the two. The honest zero path: an empty session file returns the T28
words verbatim, and a word off is a fail, because the words are the
commit.

Run: python verify_study.py
"""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, "web")
MANIFEST = os.path.join(WEB, "study", "tokens", "latest.json")

FAILS = []


def check(label, ok, detail=""):
    print("%s  %s%s" % ("OK  " if ok else "FAIL", label, ("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(label)


def pick_tokens():
    m = json.load(open(MANIFEST, encoding="utf-8"))
    t = next(x for x in m["tokens"] if x["sim"] == "flight" and x["variant"] == "tactics")
    c = next(x for x in m["tokens"] if x["sim"] == "flight" and x["variant"] == "control")
    return m, t, c


def launch_browser(pw):
    for kw in ({"channel": "msedge"}, {"channel": "chrome"}, {}):
        try:
            return pw.chromium.launch(**kw)
        except Exception:
            continue
    return pw.chromium.launch()


def phase_a(base):
    """the lane, driven. A token picks the arm; a decline picks nothing."""
    from playwright.sync_api import sync_playwright
    _m, t, c = pick_tokens()
    with sync_playwright() as pw:
        br = launch_browser(pw)
        pg = br.new_page()
        pg.goto(base + "/study/lane.html?run=" + t["token"])
        pg.click("#yes")
        pg.click("#go")
        pg.wait_for_url("**/simulator/flight.html*")
        u = pg.url
        check("A.1  tactics token lands in the tactics arm, coded",
              ("?c=tactics&run=" in u), u)
        check("A.2  the run code on the URL is the manifest's token",
              "run=" + t["token"] in u, "")

        pg2 = br.new_page()
        pg2.goto(base + "/study/lane.html?run=" + c["token"])
        pg2.click("#yes")
        pg2.click("#go")
        pg2.wait_for_url("**/simulator/flight.html*")
        u2 = pg2.url
        check("A.3  control token lands in the control arm, coded",
              ("?c=control&run=" in u2), u2)
        check("A.4  the control run carries the manifest's token",
              "run=" + c["token"] in u2, "")

        pg3 = br.new_page()
        pg3.goto(base + "/study/lane.html?run=" + t["token"])
        pg3.click("#no")
        pg3.click("#go")
        pg3.wait_for_url("**/simulator/flight.html*")
        u3 = pg3.url
        check("A.5  decline hands off to the control arm",
              ("?c=control" in u3), u3)
        check("A.6  the declined handoff carries no run code, T25",
              "run=" not in u3, u3)
        br.close()
    return t, c


def _script_flight(page, url):
    """the canonical flight path: start, flight 0, skip seats, no extras,
    pay, then the three questions, the way the telemetry gate drives it."""
    page.goto(url)
    page.click("#start")
    page.click('[data-fl="0"]')
    page.click("#next2")
    page.click("#skipSeat")
    page.click("#next4")
    page.click("#next5")
    page.click("#pay")
    page.click('#sat button[data-v="4"]')
    page.click("#s1")
    page.fill("#recall", "scripted study run")
    page.click("#s2")
    boxes = page.query_selector_all("[data-tid]")
    for b in boxes[:2]:
        b.click()
    page.click("#s3")
    page.wait_for_selector(".tally")


def phase_b(base, t, c):
    """the instrumented run, both arms. The record the engine stores is
    the record the collector reads, so the gate reads it out of the
    engine's own storage, not a fixture."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = launch_browser(pw)
        out = {}
        for arm, tok in (("tactics", t), ("control", c)):
            pg = br.new_page()
            _script_flight(pg, "%s/simulator/flight.html?c=%s&run=%s" % (base, arm, tok["token"]))
            recs = json.loads(pg.evaluate("localStorage.getItem('pp_sessions_v1')"))
            pg.close()
            r = recs[-1]
            out[arm] = r
            check("B.1 run code stamped on the record, " + arm,
                  r.get("run") == tok["token"], str(r.get("run")))
            check("B.2 condition agrees with the arm, " + arm,
                  r.get("condition") == arm, str(r.get("condition")))
            check("B.3 first click timings present, " + arm,
                  any(k in r.get("firstClickMsByScreen", {}) for k in ("1", "2", "3", "4", "5")),
                  str(list(r.get("firstClickMsByScreen", {}))))
            check("B.4 the three question fields are on the record, " + arm,
                  r.get("satisfaction") is not None and r.get("freeRecall")
                  and r.get("reported") is not None, "")
        br.close()
    return out


def phase_c(out, t, c):
    """the collector. Two real records, one visitor, one tampered row in;
    the five outputs and the honest zero out."""
    d = tempfile.mkdtemp(prefix="ql_study")
    sessions = os.path.join(d, "sessions.json")
    rep = os.path.join(d, "report.json")
    zero = os.path.join(d, "zero.json")
    empty = os.path.join(d, "empty.json")

    visitor = dict(out["tactics"])
    visitor["run"] = None
    visitor["pid"] = "V-FAKE"
    tampered = dict(out["tactics"])
    tampered["condition"] = "control"   # its token is a tactics token

    json.dump([out["tactics"], out["control"], visitor, tampered],
              open(sessions, "w", encoding="utf-8"), indent=1)
    json.dump([], open(empty, "w", encoding="utf-8"))

    r = subprocess.run([sys.executable, os.path.join(HERE, "study", "collect.py"),
                        "--sessions", sessions, "--manifest", MANIFEST, "--out", rep],
                       capture_output=True, text=True, cwd=HERE)
    report = json.load(open(rep, encoding="utf-8"))
    check("C.1  the collector ran clean", r.returncode == 0,
          r.stderr.strip().splitlines()[-1] if r.stderr else "")
    check("C.2  the study is open with two runs, the visitor and the tampered row dropped",
          report.get("open") is True and report.get("n_runs") == 2, str(report.get("n_runs")))
    check("C.3  the commit date is the manifest's",
          report.get("manifest_date") == json.load(open(MANIFEST, encoding="utf-8"))["hypothesis"]["date"], "")
    flight_rows = [x for x in report.get("ranking", []) if x["sim"] == "flight"]
    check("C.4  the detection ranking carries all six flight traps",
          len(flight_rows) == 6, str(len(flight_rows)))
    check("C.5  the ranking counts the two runs per trap",
          all(x["n"] == 2 for x in flight_rows), "")
    sd = report.get("spend_delta", {}).get("flight", {})
    check("C.6  the spend delta has both arm means and a difference",
          sd.get("tactics_mean") is not None and sd.get("control_mean") is not None
          and sd.get("delta") is not None, str(sd))
    check("C.7  the satisfaction gap is a count",
          isinstance(report.get("satisfaction_gap"), int), str(report.get("satisfaction_gap")))
    nv = report.get("notice_vs_report", {})
    check("C.8  the notice against the label carries the false alarm count",
          isinstance(nv.get("false_alarms"), int) and nv.get("n") == 2, str(nv))
    fc = report.get("first_click", {}).get("flight", {})
    check("C.9  first click per screen has a median",
          any("median_ms" in v for v in fc.values()), str(sorted(fc)))

    r2 = subprocess.run([sys.executable, os.path.join(HERE, "study", "collect.py"),
                         "--sessions", empty, "--manifest", MANIFEST, "--out", zero],
                        capture_output=True, text=True, cwd=HERE)
    z = json.load(open(zero, encoding="utf-8"))
    expected_zero = ("Collection is not open. This page will show the detection "
                     "ranking across the 6 study sims, in 30 participants, the "
                     "trap arm and the control arm. It is not open yet. The number "
                     "below is not a placeholder for a finding. It is the count of "
                     "runs received, and it is zero.")
    check("C.10  the honest zero is the T28 words verbatim",
          z.get("open") is False and z.get("line") == expected_zero, "")
    check("C.11  the zero's count is the count, not a placeholder",
          z.get("count") == 0, "")
    return out


def main():
    if not os.path.isdir(WEB):
        print("web build missing. run: py make-web.py")
        return 1
    import http.server
    import functools
    import threading
    root = WEB

    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=root, **kw)

        def do_GET(self):
            p = self.path.split("?")[0]
            f = os.path.join(root, p.lstrip("/"))
            if p in ("/", "/index.html") or (os.path.exists(f) and not os.path.isdir(f)):
                return super().do_GET()
            with open(os.path.join(root, "index.html"), "rb") as fh:
                body = fh.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *a):
            pass

    srvr = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H))
    threading.Thread(target=srvr.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % srvr.server_address[1]

    print("study pipeline gate  (web build at %s)" % base)
    t, c = phase_a(base)
    out = phase_b(base, t, c)
    phase_c(out, t, c)
    srvr.shutdown()

    print("\nstudy pipeline gate: %s"
          % ("FAIL, " + ", ".join(FAILS) if FAILS else "PASS, all links hold"))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
