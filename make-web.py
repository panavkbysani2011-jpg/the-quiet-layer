#!/usr/bin/env python3
"""Assemble the deployable site into web/.

The repo keeps the source of truth in place: the catalogue and the
simulators live in their own folders, the shell lives at the root.
This script copies the pieces a host actually serves into web/ so
Vercel and Firebase can each point at one folder.

Run: py make-web.py
"""

import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, "web")

# (source, destination inside web/). A directory is copied whole. The
# backend ships beside the pages so a single `firebase deploy` carries the
# callable and the rules with the hosting, W5.
COPIES = [
    ("catalogue", "catalogue"),
    ("simulator", "simulator"),
    ("study", "study"),
    ("functions", "functions"),
]

# the shell, file by file, and the two Firestore deploy files
FILES = [
    "index.html", "404.html", "icon.svg", "manifest.webmanifest", "sw.js",
    "firestore.rules", "firestore.indexes.json",
]

# the shell's shared assets, mirrored as-is
ASSETS = [
    ("assets/site.css", "assets/site.css"),
    ("assets/app.js", "assets/app.js"),
    ("assets/psych_engine.js", "assets/psych_engine.js"),
    ("assets/tactic_diagrams.js", "assets/tactic_diagrams.js"),
    ("assets/company_visuals.js", "assets/company_visuals.js"),
    ("assets/firebase-config.js", "assets/firebase-config.js"),
    ("assets/og-card.png", "assets/og-card.png"),
    ("simulator/simspec.js", "assets/simspec.js"),
    ("catalogue/tactics.json", "assets/catalogue/tactics.json"),
    ("catalogue/companies.json", "assets/catalogue/companies.json"),
]


def run_build():
    """Regenerate the three catalogue pages from the two JSONs first,
    so the copy and the data can never drift apart."""
    for py in (sys.executable, "python3", "python", "py"):
        try:
            subprocess.run([py, os.path.join(HERE, "catalogue", "build.py")],
                           check=True, cwd=HERE, stdout=subprocess.DEVNULL)
            print("catalogue build ok")
            return
        except (OSError, subprocess.CalledProcessError):
            continue
    print("warning: could not run catalogue/build.py, copying the existing pages")


def run_check():
    """The standing cross-checker, W3 agent one. Structural failures block
    the build; the claim sweep dispatches to the writer and does not. A
    catalogue that skips the check is the AUDIT.md nine stale claims,
    again, so the sweep that caught them runs on every build, not just on
    a round."""
    for py in (sys.executable, "python3", "python", "py"):
        try:
            r = subprocess.run([py, os.path.join(HERE, "catalogue", "check.py")],
                               cwd=HERE)
            if r.returncode == 1:
                print("cross-checker failed, the build is blocked")
                sys.exit(1)
            print("cross-checker ok")
            return
        except OSError:
            continue
    print("warning: could not run catalogue/check.py, skipping the gate")


def run_w5():
    """The W5 static security gate. It checks the code, not the network,
    and a code check that does not run on the build is a check that
    drifts. The host checks, T51 to T57, run against the deployed URL,
    and that is the live mode, and it is not here, and the not here is
    named, so the builder does not build the not."""
    for py in (sys.executable, "python3", "python", "py"):
        try:
            r = subprocess.run([py, os.path.join(HERE, "verify_w5.py")],
                               cwd=HERE)
            if r.returncode == 1:
                print("W5 gate failed, the build is blocked")
                sys.exit(1)
            print("W5 gate ok")
            return
        except OSError:
            continue
    print("warning: could not run verify_w5.py, skipping the gate")


def run_collect():
    """Turn any exported session records into the research snapshot the
    page reads. Until a participant export exists there is nothing to
    collect, so the snapshot is the honest zero, which is the state the
    page should show. The manifest must exist first, so regenerate the
    tokens if the owner has not yet run the generator."""
    manifest = os.path.join(HERE, "study", "tokens", "latest.json")
    if not os.path.exists(manifest):
        for py in (sys.executable, "python3", "python", "py"):
            try:
                subprocess.run([py, os.path.join(HERE, "study", "generate_tokens.py")],
                               check=True, cwd=HERE, stdout=subprocess.DEVNULL)
                break
            except (OSError, subprocess.CalledProcessError):
                continue
    sessions = os.path.join(HERE, "study", "sessions.json")
    out = os.path.join(WEB, "study", "research.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = [sys.executable, os.path.join(HERE, "study", "collect.py"),
           "--sessions", sessions, "--manifest", manifest, "--out", out]
    try:
        subprocess.run(cmd, check=True, cwd=HERE, stdout=subprocess.DEVNULL)
        print("research snapshot", "populated" if os.path.exists(sessions) else "honest zero")
    except (OSError, subprocess.CalledProcessError) as e:
        print("collect skipped, writing honest zero:", e)
        json.dump({"open": False, "count": 0}, open(out, "w"))


def main():
    if os.path.exists(WEB):
        shutil.rmtree(WEB)
    os.makedirs(WEB)

    run_build()
    run_check()
    run_w5()

    for src, dst in COPIES:
        s = os.path.join(HERE, src)
        if not os.path.exists(s):
            continue
        # python stays in the repo; the host only serves the output. The
        # cross-checker's dispatch log is an internal research working, not
        # a page, so it does not ship. The scratch batch folders, the
        # _deepen fragments and the _respec spec work, are working too,
        # the merged data is what ships.
        if src == "catalogue":
            ignore = shutil.ignore_patterns("*.py", "CHECK_LOG.md", "_deepen")
        elif src == "simulator":
            ignore = shutil.ignore_patterns("*.py", "_respec")
        else:
            ignore = shutil.ignore_patterns("*.py")
        shutil.copytree(s, os.path.join(WEB, dst), ignore=ignore)
        print("copied", src)

    for f in FILES:
        s = os.path.join(HERE, f)
        if os.path.exists(s):
            shutil.copy2(s, os.path.join(WEB, f))
        else:
            print("missing", f)

    # the shared assets, including the two JSONs mirrored for the shell
    for src, dst in ASSETS:
        s = os.path.join(HERE, src)
        out = os.path.join(WEB, dst)
        if not os.path.exists(s):
            print("missing", src)
            continue
        d = os.path.dirname(out)
        if d and not os.path.exists(d):
            os.makedirs(d)
        shutil.copy2(s, out)

    run_collect()

    # the hosting configs, generated from the source of truth.
    write_vercel()
    write_firebase()
    write_seo_files()

    print("wrote", WEB, "with", len(os.listdir(WEB)), "top level entries")


def write_seo_files():
    """Generate robots.txt and sitemap.xml for the deployed public routes."""
    from xml.sax.saxutils import escape

    base = "https://project-773ba.web.app"
    robots = "\n".join([
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin",
        "Disallow: /study",
        "Disallow: /login",
        "Disallow: /withdrawal",
        "",
        f"Sitemap: {base}/sitemap.xml",
        "",
    ])
    with open(os.path.join(WEB, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)

    core_routes = [
        ("/", "1.0"),
        ("/lab", "0.9"),
        ("/catalog", "0.9"),
        ("/companies", "0.9"),
        ("/spot", "0.8"),
        ("/quiz", "0.8"),
        ("/insights", "0.8"),
        ("/research", "0.8"),
        ("/scorecard", "0.7"),
        ("/wrapped", "0.7"),
        ("/badges", "0.6"),
        ("/ethics", "0.6"),
        ("/privacy", "0.5"),
        ("/cookies", "0.5"),
    ]
    urls = list(core_routes)

    tactics_path = os.path.join(HERE, "catalogue", "tactics.json")
    if os.path.exists(tactics_path):
        with open(tactics_path, "r", encoding="utf-8") as f:
            tactics = json.load(f).get("tactics", [])
        for t in tactics:
            tid = t.get("id")
            if tid:
                urls.append((f"/catalog/{tid}", "0.7"))

    companies_path = os.path.join(HERE, "catalogue", "companies.json")
    if os.path.exists(companies_path):
        with open(companies_path, "r", encoding="utf-8") as f:
            comps = json.load(f).get("companies", [])
        for c in comps:
            cid = c.get("id")
            if cid:
                urls.append((f"/companies/{cid}", "0.7"))

    app_js_path = os.path.join(HERE, "assets", "app.js")
    if os.path.exists(app_js_path):
        with open(app_js_path, "r", encoding="utf-8") as f:
            app_txt = f.read()
        m_sims = re.search(r"var SIMS = \[(.*?)\];", app_txt, re.S)
        if m_sims:
            for sid in re.findall(r'\{\s*id:\s*"([^"]+)"', m_sims.group(1)):
                urls.append((f"/sim/{sid}", "0.7"))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for path, prio in urls:
        loc = escape(base + path)
        lines.append(f"  <url><loc>{loc}</loc><priority>{prio}</priority></url>")
    lines.append("</urlset>")

    with open(os.path.join(WEB, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("seo files ok:", len(urls), "sitemap urls")


def write_vercel():
    """Vercel. A URL that looks like a file (the two sims, the static
    catalogue) rewrites to itself, so the file serves or a real 404.
    Everything else rewrites to index.html, which the History API
    router, T1, and the two static subfolders have no collision, the
    SPA uses /catalog, the static build lives under /catalogue. HSTS
    matches the Firebase config, T52."""
    cfg = {
        "cleanUrls": True,
        "headers": [
            {"source": "/(.*)", "headers": [
                {"key": "Strict-Transport-Security",
                 "value": "max-age=63072000; includeSubDomains; preload"},
                {"key": "X-Content-Type-Options", "value": "nosniff"},
                {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}
            ]},
            {"source": "/sw.js", "headers": [
                {"key": "Cache-Control", "value": "no-cache, max-age=0, must-revalidate"}
            ]},
            {"source": "/assets/catalogue/(.*)", "headers": [
                {"key": "Cache-Control", "value": "public, max-age=3600"}
            ]}
        ],
        "rewrites": [
            {"source": "/((?!assets/|catalogue/|simulator/|study/|.*\\.).*)",
             "destination": "/index.html"}
        ]
    }
    with open(os.path.join(WEB, "vercel.json"), "w") as f:
        json.dump(cfg, f, indent=2)


def write_firebase():
    """Firebase: the same split, in its syntax. Static files in the
    public folder are matched before rewrites, so the catalogue and the
    two sims serve themselves, and the single catchall below turns
    every other route into the SPA, which is what the History API
    needs, T1."""
    cfg = {
        # W5. The deploy is three pieces, one project: the hosting, the
        # callable, and the rules. A deploy that ships the hosting and not
        # the callable is the split the study depends on, and the split
        # is not a deployment.
        "firestore": {
            "rules": "firestore.rules",
            "indexes": "firestore.indexes.json"
        },
        "functions": {
            "source": "functions",
            "codebase": "default",
            "runtime": "nodejs20"
        },
        "hosting": {
            "public": ".",
            "ignore": ["firebase.json", "**/.*", "functions/**"],
            "rewrites": [
                {"source": "**", "destination": "/index.html"}
            ],
            "headers": [
                {
                    "source": "**/*.html",
                    "headers": [
                        {"key": "Strict-Transport-Security",
                         "value": "max-age=63072000; includeSubDomains; preload"},
                        {"key": "X-Content-Type-Options", "value": "nosniff"},
                        {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}
                    ]
                },
                {
                    "source": "sw.js",
                    "headers": [
                        {"key": "Cache-Control", "value": "no-cache, max-age=0, must-revalidate"}
                    ]
                },
                {
                    "source": "assets/catalogue/*.json",
                    "headers": [
                        {"key": "Cache-Control", "value": "public, max-age=3600"}
                    ]
                }
            ]
        }
    }
    with open(os.path.join(WEB, "firebase.json"), "w") as f:
        json.dump(cfg, f, indent=2)


if __name__ == "__main__":
    main()
