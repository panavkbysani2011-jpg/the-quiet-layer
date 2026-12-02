#!/usr/bin/env python3
"""Screenshots of the three parts of the product, for the class presentation.

Everything in the deck should be something the project produced. These are the
live artefacts, photographed rather than described, which is the only way an
audience can tell in six minutes that the thing exists.
"""

import os
import sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "img")
os.makedirs(OUT, exist_ok=True)


def url(p):
    return "file://" + os.path.join(ROOT, p)


SHOTS = [
    # name, url, viewport, clip or full, optional pre-actions
    ("sim_screen1.png", url("simulator/flight.html") + "?c=tactics", (430, 880), None, []),
    ("sim_seats.png", url("simulator/flight.html") + "?c=tactics", (430, 880), None,
     ["#btn-go", "#btn-go", "#btn-go"]),
    ("catalogue_top.png", url("catalogue/index.html"), (1500, 1000), None, []),
    ("companies_entry.png", url("catalogue/companies.html"), (1400, 1050), None, []),
    ("scorecard.png", url("catalogue/scorecard.html"), (1300, 1000), None, []),
]


def main():
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, u, vp, clip, clicks in SHOTS:
            pg = b.new_page(viewport={"width": vp[0], "height": vp[1]},
                            device_scale_factor=2)
            pg.goto(u, wait_until="networkidle")
            pg.wait_for_timeout(900)
            for sel in clicks:
                try:
                    pg.click(sel, timeout=1500)
                    pg.wait_for_timeout(500)
                except Exception as e:
                    print("  click skipped %s: %s" % (sel, str(e)[:60]))
            path = os.path.join(OUT, name)
            pg.screenshot(path=path, full_page=False)
            print("wrote", name, os.path.getsize(path) // 1024, "KB")
            pg.close()
        b.close()


if __name__ == "__main__":
    main()
