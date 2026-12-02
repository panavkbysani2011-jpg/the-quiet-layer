"""Foundational smoke tests for E2E harness, helpers, and baseline SPA health."""

from __future__ import annotations

import re
import sys
import types
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from conftest import inject_battery_mock
from helpers import (
    audit_anti_slop,
    audit_muted_font_sizes,
    audit_wcag_contrast,
    classify_dark_pattern_mentions,
    composite_rgba,
    contrast_ratio,
    find_emojis,
    find_forbidden_dashes,
    find_us_spellings,
    inspect_docx,
    parse_css_color,
    validate_pii_free_telemetry,
)


pytestmark = pytest.mark.smoke
TESTS_DIR = Path(__file__).resolve().parent


def test_wcag_contrast_math_tokens_and_alpha():
    bg_light = "#faf7f2"
    raised_light = "#fdfbf4"
    ink_light = "#4a453d"
    hot_light = "#c2410c"
    muted_light = "#8a8175"

    assert contrast_ratio(ink_light, bg_light) >= 8.5
    assert contrast_ratio(hot_light, bg_light) >= 4.5
    assert contrast_ratio(hot_light, raised_light) >= 4.5
    muted_ratio = contrast_ratio(muted_light, bg_light)
    assert 3.0 <= muted_ratio < 4.5

    # Dark theme muted is >= 4.5:1
    assert contrast_ratio("#9a9284", "#16130f") >= 5.5

    # Alpha compositing over light paper
    wash = parse_css_color("rgba(194, 65, 12, 0.05)")
    comp = composite_rgba(wash, bg_light)
    assert comp[0] >= 240 and comp[1] < 247 and comp[2] < 242
    assert contrast_ratio(ink_light, comp) >= 8.0


def test_audit_muted_font_sizes_on_synthetic_dom(desktop_page):
    desktop_page.set_content(
        """
        <!doctype html>
        <html>
        <head>
          <style>
            :root { --bg: #faf7f2; --muted: #8a8175; --ink: #4a453d; }
            body { background: var(--bg); color: var(--ink); font-family: sans-serif; }
            .ok { color: var(--muted); font-size: 13px; }
            .bad-a { color: var(--muted); font-size: 12px; }
            .bad-b { font-size: 11px; }
          </style>
        </head>
        <body>
          <p class="ok">Thirteen pixel caption passes cleanly</p>
          <p class="bad-a">Twelve pixel muted violation</p>
          <span class="kicker bad-b">Eleven pixel kicker violation</span>
        </body>
        </html>
        """
    )
    hits = audit_muted_font_sizes(desktop_page)
    texts = [h["text"] for h in hits]
    assert "Thirteen pixel caption passes cleanly" not in texts
    assert "Twelve pixel muted violation" in texts
    assert "Eleven pixel kicker violation" in texts


def test_audit_wcag_contrast_on_synthetic_dom(desktop_page):
    desktop_page.set_content(
        """
        <!doctype html>
        <html>
        <head>
          <style>
            :root { --bg: #faf7f2; --muted: #8a8175; }
            body { background: var(--bg); font-family: sans-serif; font-size: 16px; }
            .good { color: #4a453d; }
            .muted-ok { color: var(--muted); font-size: 13px; }
            .bad-low { color: #c0b8ad; }
          </style>
        </head>
        <body>
          <p class="good">Readable body ink</p>
          <p class="muted-ok">Muted text governed by T69</p>
          <p class="bad-low">Unreadable faint body copy</p>
        </body>
        </html>
        """
    )
    hits = audit_wcag_contrast(desktop_page)
    texts = [h["text"] for h in hits]
    assert "Readable body ink" not in texts
    assert "Muted text governed by T69" not in texts
    assert "Unreadable faint body copy" in texts


def test_audit_anti_slop_on_synthetic_dom(desktop_page):
    # Clean DOM with 4px card and 2px .cbadge i must pass
    desktop_page.set_content(
        """
        <!doctype html>
        <html>
        <head>
          <style>
            body { font-family: Inter, sans-serif; background: #faf7f2; color: #4a453d; }
            .card { border: 1px solid #e2dbcf; border-radius: 4px; padding: 12px; }
            .cbadge i { display: inline-block; width: 16px; height: 16px; border: 1px solid #1a1815; border-radius: 2px; }
          </style>
        </head>
        <body>
          <div class="card"><span class="cbadge"><i>A</i></span> Clean card text</div>
        </body>
        </html>
        """
    )
    assert audit_anti_slop(desktop_page) == []

    # Slop DOM must trigger multiple distinct rules
    em = chr(0x2014)
    desktop_page.set_content(
        f"""
        <!doctype html>
        <html>
        <head>
          <style>
            body {{ font-family: "Space Grotesk", sans-serif; }}
            .slop-pill {{ border-radius: 12px; background-image: linear-gradient(90deg, #fff, #eee); backdrop-filter: blur(8px); }}
            .card {{ border: 1px solid #ccc; border-left: 4px solid #c2410c; box-shadow: 0 4px 12px rgba(0,0,0,.15); }}
          </style>
        </head>
        <body>
          <div class="card slop-pill">Bad card {em} alert \U0001F525</div>
        </body>
        </html>
        """
    )
    violations = audit_anti_slop(desktop_page)
    rules = {v["rule"] for v in violations}
    assert "max_border_radius" in rules
    assert "no_gradient" in rules
    assert "no_backdrop_filter" in rules
    assert "no_card_box_shadow" in rules
    assert "no_card_left_stripe" in rules
    assert "t68_forbidden_font" in rules
    assert "no_emoji" in rules
    assert "no_forbidden_dash" in rules


def test_find_us_spellings_catches_prose_and_exempts_syntax():
    bad_prose = "The behavioral color cue alters user choices."
    hits = [h["word"].lower() for h in find_us_spellings(bad_prose)]
    assert "behavioral" in hits
    assert "color" in hits

    heading_hits = [h["word"] for h in find_us_spellings("Color: a visual cue")]
    assert "Color" in heading_hits
    assert [h["word"] for h in find_us_spellings("Color: red")] == ["Color"]
    assert [
        h["word"]
        for h in find_us_spellings("The designer chose color: red to signal urgency.")
    ] == ["color"]

    clean_mixed = (
        "Styles use color: #fff; body { color: red; } svg { color: currentColor; } "
        "svg { color: currentColor } a { color: rebeccapurple !important; } "
        "Use background-color: red to emphasize the favorite option. "
        "text-align:center; and route /catalog/false-urgency. "
        "British law addresses unfair trade practices through neutral behaviour analysis."
    )
    assert find_us_spellings(clean_mixed) == []


def test_classify_dark_pattern_mentions():
    sample = (
        "India's Consumer Protection (Dark Patterns) Guidelines 2023 list 13 notified practices. "
        "Harry Brignull coined 'dark patterns' in 2010 in his essay. "
        "Separately, retailers deploy these dark patterns to rush checkout."
    )
    classified = classify_dark_pattern_mentions(sample)
    cats = [c["category"] for c in classified]
    assert cats == ["statutory", "citation", "prose_violation"]

    same_sentence_statutory = (
        "India's Consumer Protection (Dark Patterns) Guidelines 2023 define thirteen practices, "
        "and businesses use dark patterns to pressure shoppers."
    )
    assert [c["category"] for c in classify_dark_pattern_mentions(same_sentence_statutory)] == [
        "statutory",
        "prose_violation",
    ]

    same_sentence_citation = (
        "Harry Brignull coined 'dark patterns' in 2010, and retailers still use dark patterns today."
    )
    assert [c["category"] for c in classify_dark_pattern_mentions(same_sentence_citation)] == [
        "citation",
        "prose_violation",
    ]

    # Possessives and contractions must not act as quote boundaries around dark patterns
    apostrophe_prose_cases = [
        "A seller's use of dark patterns shapes a buyer's decision.",
        "India's rules don't ban dark patterns when it's subtle.",
        "Businesses aren't supposed to use dark patterns as 'urgency' nudges.",
        "Businesses don't admit dark patterns affect a buyer's choice.",
        "Sellers' use of dark patterns shapes buyers' decisions.",
        "A seller\u2019s use of dark patterns shapes a buyer\u2019s decision.",
        "A 'hidden' fee and dark patterns affect a buyer's choice.",
    ]
    for case in apostrophe_prose_cases:
        assert [c["category"] for c in classify_dark_pattern_mentions(case)] == [
            "prose_violation"
        ], f"Misclassified apostrophe prose: {case}"

    # Genuine matched quotes remain citations even with contractions nearby
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "Businesses aren't supposed to use 'dark patterns' as nudges."
        )
    ] == ["citation"]
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "Retailers use 'dark patterns' and buyers' trust drops."
        )
    ] == ["citation"]
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            'The term "dark patterns" was coined in 2010.'
        )
    ] == ["citation"]
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "She cited \u2018dark patterns\u2019 and \u201cdark patterns\u201d in the study."
        )
    ] == ["citation", "citation"]

    # Same-clause causal/conjunctive prose-first must isolate from citation-second,
    # while preserving legitimate attribution prepositions (per, in, by, from)
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "Retailers use dark patterns because Harry Brignull coined dark patterns."
        )
    ] == ["prose_violation", "citation"]
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "Retailers use dark patterns when Harry Brignull coined dark patterns."
        )
    ] == ["prose_violation", "citation"]
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "Retailers use dark patterns and Harry Brignull coined dark patterns."
        )
    ] == ["prose_violation", "citation"]
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "Retailers use dark patterns if Harry Brignull is right."
        )
    ] == ["prose_violation"]
    assert [
        c["category"]
        for c in classify_dark_pattern_mentions(
            "Harry Brignull coined dark patterns because retailers use dark patterns."
        )
    ] == ["citation", "prose_violation"]
    for attr_sentence in (
        "Retailers use dark patterns per Harry Brignull (2010).",
        "Retailers use dark patterns in Mathur et al. (2019).",
        "Retailers use dark patterns by Brignull.",
        "Retailers use dark patterns from Mathur.",
        "Brignull and Mathur studied dark patterns.",
        "dark patterns (Brignull 2010)",
    ):
        assert [
            c["category"] for c in classify_dark_pattern_mentions(attr_sentence)
        ] == ["citation"], f"Lost attribution citation: {attr_sentence}"


def test_validate_pii_free_telemetry_accepts_clean_and_rejects_pii():
    clean_supported = {
        "scenario": "flight",
        "pid": "fl_abc123",
        "run": "run_001",
        "condition": "tactics",
        "startedAt": 1700000000000,
        "durationMs": 42000,
        "total": 1800,
        "satisfaction": 4,
        "freeRecall": "user note",
        "telemetryExt": {
            "battery": {"supported": True, "levelBucket": "21-50", "charging": False},
            "scroll": {
                "maxDepthPct": 85.0,
                "reversals": 3,
                "avgVelocityPxPerSec": 210.5,
                "peakVelocityPxPerSec": 640.0,
            },
            "hesitation": {
                "preClickHoverMsByScreen": {"s1": 450},
                "optionChangesByScreen": {"s1": 2},
                "idleGapsOver2s": 1,
                "rageClicks": 0,
            },
            "context": {
                "inputModality": "mouse",
                "viewportBucket": "desktop",
                "tabSwitches": 0,
                "reducedMotion": False,
            },
            "adaptiveTrace": {
                "engineVersion": "1.0.0",
                "conditionMode": "adaptive",
                "waveCount": 2,
                "rerankedIds": ["p3", "p1"],
                "topSignals": ["dwell", "likes"],
                "scoreSummary": {"urgencyAffinity": 0.4},
            },
        },
    }
    clean_fallback = {
        **clean_supported,
        "telemetryExt": {
            **clean_supported["telemetryExt"],
            "battery": {"supported": False, "levelBucket": None, "charging": None},
        },
    }
    assert validate_pii_free_telemetry([clean_supported, clean_fallback], require_ext=True) == []

    bad_records = [
        {"scenario": "flight", "email": "alice@example.com"},
        {"scenario": "flight", "ip": "192.168.1.10"},
        {"scenario": "flight", "rawUserAgent": "Mozilla/5.0 (Windows NT 10.0)"},
        {"scenario": "flight", "meta": {"note": "contact bob@example.org"}},
        {"scenario": "flight", "meta": {"user_email": "bob_handle"}},
        {"scenario": "flight", "clientIp": "opaque_token"},
        {"scenario": "flight", "email1": "opaque"},
        {"scenario": "flight", "phone2": "opaque"},
        {"scenario": "flight", "userAuthToken": "tok_123"},
        {"scenario": "flight", "sessiontoken": "tok_456"},
        {"scenario": "flight", "sessionToken": "tok_456"},
        {"scenario": "flight", "accessToken": "tok_789"},
        {"scenario": "flight", "apiKey": "key_1"},
        {"scenario": "flight", "userName": "alice"},
        {"scenario": "flight", "userGeoLocation": "london"},
        {"scenario": "flight", "userLatitude": 51.5},
        {"scenario": "flight", "userLongitude": -0.1},
        {"scenario": "flight", "ipv4": "opaque"},
        {"scenario": "flight", "userLat": 51.5},
        {"scenario": "flight", "userLng": -0.1},
        {"scenario": "flight", "userCity": "london"},
    ]
    for bad in bad_records:
        errs = validate_pii_free_telemetry(bad, require_ext=False)
        assert len(errs) >= 1, f"Expected PII rejection for {bad}"

    # Benign keys containing substring overlaps (ip/pan/script/token) must not false-positive
    benign_record = {
        **clean_supported,
        "script": "v1",
        "skip": 0,
        "adaptiveMode": "adaptive",
        "description": "non-PII summary",
        "shipMethod": "standard",
        "spanCount": 4,
        "tokenCount": 3,
        "waveCount": 2,
    }
    assert validate_pii_free_telemetry(benign_record, require_ext=True) == []

    # Battery supported=True requires non-null levelBucket and bool charging
    bad_battery_supported = {
        **clean_supported,
        "telemetryExt": {
            **clean_supported["telemetryExt"],
            "battery": {"supported": True, "levelBucket": None, "charging": None},
        },
    }
    assert len(validate_pii_free_telemetry(bad_battery_supported, require_ext=True)) >= 2

    # Battery supported=False requires null levelBucket and null charging
    bad_battery_unsupported = {
        **clean_supported,
        "telemetryExt": {
            **clean_supported["telemetryExt"],
            "battery": {"supported": False, "levelBucket": "21-50", "charging": False},
        },
    }
    assert len(validate_pii_free_telemetry(bad_battery_unsupported, require_ext=True)) >= 2


def test_inspect_docx_on_existing_writeup(repo_root):
    docx_path = repo_root / "writeup" / "WRITE_UP.docx"
    assert docx_path.is_file(), f"Missing baseline writeup at {docx_path}"
    info = inspect_docx(docx_path, render_pdf=False)
    assert info["paragraph_count"] > 10
    assert info["hyperlink_count"] == 0
    assert info["dash_count"] == 0
    assert len(info["margins_cm"]) >= 1
    for m in info["margins_cm"]:
        assert m["top"] == pytest.approx(2.0, abs=0.05)
        assert m["bottom"] == pytest.approx(2.0, abs=0.05)
        assert m["left"] == pytest.approx(2.0, abs=0.05)
        assert m["right"] == pytest.approx(2.0, abs=0.05)
    assert "Ai" in info["strands_found"]
    assert "Aii" in info["strands_found"]
    assert "Aiii" in info["strands_found"]


def test_inspect_docx_render_pdf_isolated_from_foreign_conftest(repo_root, monkeypatch):
    docx_path = repo_root / "writeup" / "WRITE_UP.docx"
    assert docx_path.is_file(), f"Missing baseline writeup at {docx_path}"

    foreign_conftest = types.ModuleType("conftest")
    foreign_conftest.__file__ = str(repo_root / "external_suite_mock" / "conftest.py")
    monkeypatch.setitem(sys.modules, "conftest", foreign_conftest)
    monkeypatch.delitem(sys.modules, "_tests_e2e_conftest", raising=False)

    info = inspect_docx(docx_path, render_pdf=True)
    assert isinstance(info["pdf_pages"], int) and info["pdf_pages"] >= 1


def test_tests_e2e_hygiene_no_dashes_and_no_secrets():
    secret_id_re = re.compile(
        r"(" + "ADMIN" + "_" + "KEY" + r"|" + "admin" + "_?" + "key" + r")",
        re.I,
    )
    for path in sorted(TESTS_DIR.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        if path.suffix not in {".py", ".ini", ".js", ".html", ".json", ".md"}:
            continue
        text = path.read_text(encoding="utf-8")
        assert find_forbidden_dashes(text) == [], f"Forbidden dash in {path.name}"
        assert find_emojis(text) == [], f"Emoji in {path.name}"
        assert not secret_id_re.search(text), f"Forbidden key literal in {path.name}"


def test_spa_http_fallback_and_missing_asset_404(base_url):
    for spa_path in ("/catalog", "/companies/booking.com"):
        with urllib.request.urlopen(f"{base_url}{spa_path}") as resp:
            assert resp.status == 200
            body = resp.read().decode("utf-8", errors="replace")
            assert "<!doctype html" in body.lower()

    for asset_path in ("/assets/nonexistent-smoke-check.js", "/assets/missing.js"):
        with pytest.raises(urllib.error.HTTPError) as exc_info:
            urllib.request.urlopen(f"{base_url}{asset_path}")
        assert exc_info.value.code == 404


def test_desktop_spa_routes_and_gates(desktop_page, base_url):
    for route in ("/", "/catalog", "/lab", "/cookies"):
        desktop_page.goto(f"{base_url}{route}", wait_until="networkidle")
        desktop_page.wait_for_function(
            "() => (document.querySelector('#app')?.innerHTML.length || 0) > 200"
        )

    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []

    # T26: /cookies must have 3 .ledger .row entries
    desktop_page.goto(f"{base_url}/cookies", wait_until="networkidle")
    desktop_page.wait_for_selector(".ledger .row")
    assert desktop_page.locator(".ledger .row").count() == 3

    # T66, T69, T70 clean on desktop / and /catalog
    for route in ("/", "/catalog"):
        desktop_page.goto(f"{base_url}{route}", wait_until="networkidle")
        desktop_page.wait_for_function(
            "() => (document.querySelector('#app')?.innerHTML.length || 0) > 200"
        )
        assert audit_muted_font_sizes(desktop_page) == []
        assert audit_wcag_contrast(desktop_page) == []
        assert audit_anti_slop(desktop_page) == []


def test_mobile_spa_home_loads_cleanly(mobile_page, base_url):
    mobile_page.goto(f"{base_url}/", wait_until="networkidle")
    mobile_page.wait_for_function(
        "() => (document.querySelector('#app')?.innerHTML.length || 0) > 200"
    )
    assert mobile_page.page_errors == []
    assert mobile_page.console_errors == []
    overflow = mobile_page.evaluate(
        "() => document.documentElement.scrollWidth <= window.innerWidth"
    )
    assert overflow is True


def test_inject_battery_mock_all_three_modes(browser, base_url):
    # 1. Supported battery manager
    ctx1 = browser.new_context(viewport={"width": 1280, "height": 800})
    try:
        page1 = ctx1.new_page()
        inject_battery_mock(
            page1,
            supported=True,
            level=0.42,
            charging=False,
            charging_time=0,
            discharging_time=3600,
            reject=False,
        )
        page1.goto(f"{base_url}/", wait_until="domcontentloaded")
        res1 = page1.evaluate(
            """async () => {
              const b = await navigator.getBattery();
              return {
                level: b.level,
                charging: b.charging,
                chargingTime: b.chargingTime,
                dischargingTime: b.dischargingTime,
                hasAdd: typeof b.addEventListener === 'function',
                hasRemove: typeof b.removeEventListener === 'function'
              };
            }"""
        )
        assert res1 == {
            "level": 0.42,
            "charging": False,
            "chargingTime": 0,
            "dischargingTime": 3600,
            "hasAdd": True,
            "hasRemove": True,
        }
    finally:
        ctx1.close()

    # 2. Unsupported (undefined / deleted)
    ctx2 = browser.new_context(viewport={"width": 1280, "height": 800})
    try:
        page2 = ctx2.new_page()
        inject_battery_mock(page2, supported=False)
        page2.goto(f"{base_url}/", wait_until="domcontentloaded")
        res2 = page2.evaluate(
            "() => ({ inNav: 'getBattery' in navigator, typeOf: typeof navigator.getBattery })"
        )
        assert res2["inNav"] is False
        assert res2["typeOf"] == "undefined"
    finally:
        ctx2.close()

    # 3. Rejected Promise
    ctx3 = browser.new_context(viewport={"width": 1280, "height": 800})
    try:
        page3 = ctx3.new_page()
        inject_battery_mock(page3, supported=True, reject=True)
        page3.goto(f"{base_url}/", wait_until="domcontentloaded")
        res3 = page3.evaluate(
            """async () => {
              try {
                await navigator.getBattery();
                return { rejected: false };
              } catch (err) {
                return { rejected: true, name: err.name, message: err.message };
              }
            }"""
        )
        assert res3["rejected"] is True
        assert res3["name"] == "NotAllowedError"
    finally:
        ctx3.close()
