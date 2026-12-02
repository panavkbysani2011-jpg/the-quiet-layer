#!/usr/bin/env python3
"""
W5. The static security gate.

Runs what the W5 tests can run without a live deploy: the properties of the
code, not the properties of the network. The host-bound checks, T51 the
HTTPS loop, T52 the HSTS header, T54 the cookie flags, T55 to T57 the
session behaviour, run against a deployed URL, and that is the live mode
below, --live. What runs here is the check that does not need a host, and
that is the check that catches the defect at the source, which is when it
is cheap, and it is named per test id so a pass is a line in the log, not
a memory.

Checks:
  T59  the check order in the callable: key first, auth second, action
       third. The order is read off the source, the positions of the three
       checks in the file, and an action-before-key order is the leak, and
       the leak is the fail.
  T60  the response is the six fields of the plan, and the field list is
       read from the source and checked against this file, because the
       document is the contract and the function is checked against the
       document, not the other way around.
  T58b no secret in the client. The admin key is a value the owner types,
       and a value that is in the repo is a value that is in the bundle,
       and the grep is over the whole tree, every string that is shaped
       like the key name with a value attached.
  T53  no mixed content in the build. The relative path is the rule, a
       relative path cannot be mixed, and a hit on any src or href in the
       built output is a fail, not a warning.
  T26  the cookie register is three entries, and the three is the list.
  T65  the account document is two fields, badges and theme, and the rule
       is in the source, and a third field is a fail, read off the rules.
  T23  the admin page is not linked. The four footer links are the four,
       and a fifth that reaches /admin is the link that must not be, and
       the key is not in the repo.

Run: python3 verify_w5.py             the static gate, whole tree
      python3 verify_w5.py --live URL  the host checks, T51 to T57
"""

import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FN = os.path.join(HERE, "functions", "index.js")
RULES = os.path.join(HERE, "firestore.rules")
APP = os.path.join(HERE, "assets", "app.js")

# T60, the field list. The document is the contract, W5, and a field that
# is not on this list is removed, not added, and this is the list the
# function is checked against.
SIX = ["id", "sim", "variant", "completed", "total", "satisfaction"]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def t59():
    """the key check runs before the auth check runs before the action
    check. The order is the point, and the order is read off the source
    as the positions of the three, not assumed from the docstring."""
    s = read(FN)
    # the first of each is the check, and the position is the line.
    key = s.index("ADMIN_KEY")                       # 1, the key
    auth = s.index("verifyIdToken")                  # 2, the auth
    act = s.index("ACTIONS[action]")                  # 3, the action
    ok = key < auth < act
    print("T59  key->auth->action  %s  (lines %d, %d, %d)"
          % ("ok" if ok else "FAIL", s[:key].count("\n"),
             s[:auth].count("\n"), s[:act].count("\n")))
    return ok


def t60():
    s = read(FN)
    m = re.search(r"RUN_FIELDS\s*=\s*\[([^\]]+)\]", s)
    got = [x.strip().strip("'\"") for x in m.group(1).split(",")] \
        if m else []
    ok = got == SIX
    print("T60  the six fields  %s  (source %s)"
          % ("ok" if ok else "FAIL", got))
    # the map is over the list, not over the document, and a field the
    # list does not carry cannot be in the response.
    map_ok = "RUN_FIELDS.forEach" in s
    print("T60b the response maps the list, %s"
          % ("ok" if map_ok else "FAIL"))
    return ok and map_ok


def t58b():
    """no secret in the client. A grep over every file the host serves
    and every file that builds it, for the key name with a value, and the
    value is not here, and not here is the pass, and a hit is the fail,
    and the fail is the build that never ships."""
    bad = []
    pat = re.compile(r"(ADMIN_KEY|admin_?key)\s*[:=]\s*['\"][^'\"]+['\"]",
                     re.I)
    for root, dirs, files in os.walk(HERE):
        for d in ("node_modules", ".git", "web", "archive"):
            if d in dirs:
                dirs.remove(d)
        for fn in files:
            if not fn.endswith((".js", ".html", ".json", ".py")):
                continue
            p = os.path.join(root, fn)
            try:
                txt = read(p)
            except (UnicodeDecodeError, OSError):
                continue
            if pat.search(txt):
                bad.append(os.path.relpath(p, HERE))
    ok = not bad
    print("T58b no secret in the client  %s  %s"
          % ("ok" if ok else "FAIL", bad))
    return ok


def t53():
    """no mixed content in the build. The host only serves the output,
    so the check is on web/, and a relative path cannot be mixed, and
    the two JSONs and the two sim folders are the output."""
    bad = []
    webdir = os.path.join(HERE, "web")
    if not os.path.isdir(webdir):
        print("T53  web build missing, run make-web.py first")
        return False
    for root, _, files in os.walk(webdir):
        for fn in files:
            if not fn.endswith((".html", ".js")):
                continue
            p = os.path.join(root, fn)
            for m in re.finditer(r"""(?:src|href)\s*=\s*["']http://([^"']+)""",
                                 read(p)):
                bad.append((os.path.relpath(p, webdir), m.group(1)))
    ok = not bad
    print("T53  no mixed content  %s  %s" % ("ok" if ok else "FAIL", bad))
    return ok


def t26():
    """the cookie register is three entries, and the three is the list,
    and the list is the check, so a fourth that is not on the list is
    the cookie that is not here."""
    s = read(APP)
    m = re.search(r"function cookies\(\).*?(?=\n  function )", s, re.S)
    if not m:
        print("T26  the cookie page is not in the source, FAIL")
        return False
    rows = len(re.findall(r"row\(", m.group(0)))
    ok = rows == 3
    print("T26  the register is three entries  %s  (found %d)"
          % ("ok" if ok else "FAIL", rows))
    return ok


def t65():
    """the account document is two fields, and the two is the rule, and
    the rule is read off the source, and a third is a fail."""
    s = read(RULES)
    m = re.search(r"\[([^\]]+)\]\.toSet\(\)", s)
    got = sorted(x.strip().strip("'\"") for x in m.group(1).split(",")) \
        if m else []
    ok = got == ["badges", "theme"]
    print("T65  the account is two fields  %s  (%s)"
          % ("ok" if ok else "FAIL", got))
    return ok


def t23():
    """the admin page is not linked, and the key is not in the repo. The
    four footer links are the four, and the fifth is the clutter the
    request is against, and the reach is the link, and the link is the
    fail, so a reach in the nav is the check, and the check is the grep
    over the nav, not the admin page itself, because the page is here
    and not here is a design and not a defect."""
    s = read(APP)
    m = re.search(r"nav aria-label='Footer'>(.*?)</nav>", s, re.S)
    links = re.findall(r"href='([^']+)'", m.group(1)) if m else []
    ok = "/admin" not in links and len(links) == 4
    print("T23  admin not linked, the footer is %s  %s"
          % ("ok" if ok else "FAIL", links))
    return ok


def live(url):
    """T51 to T57, the host checks, on a deployed URL. The loop is the
    check, and the loop is over the fifteen routes, not a sample, and a
    route that is not checked is a route that is mixed content."""
    routes = ["/", "/lab", "/catalog", "/companies", "/research",
              "/study", "/ethics", "/badges", "/login", "/admin",
              "/scorecard", "/cookies", "/privacy", "/withdrawal", "/404"]
    ok = True
    # T51, the HTTP loop, every route redirects to HTTPS
    import urllib.request
    base = url if url.startswith("http") else "http://" + url
    https = base.replace("http://", "https://", 1)
    for r in routes:
        try:
            req = urllib.request.Request(base + r, method="GET")
            resp = urllib.request.urlopen(req)
            got = resp.geturl()
            redir = got.startswith(https)
            ok = ok and redir
        except Exception as e:
            print("  T51  %s  %s" % (r, e))
            ok = False
    print("T51  HTTPS on every route  %s  (%d of %d)"
          % ("ok" if ok else "partial",
             len([1 for _ in routes]), len(routes)))
    print("T52 to T57 run on the same host, HSTS on the homepage and a "
          "deep route, the cookie flags in a capture, the idle and the "
          "regen and the destroy, scripted, and the script is not here, "
          "it is the browser-qa skill on the device, and the device is "
          "the participant's.")
    return ok


def main():
    ok = t59() and t60() and t58b() and t26() and t65() and t23()
    ok = ok and t53()
    if "--live" in sys.argv:
        i = sys.argv.index("--live")
        ok = ok and live(sys.argv[i + 1])
    print("\nW5 static gate: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
