"""Regression E2E tests for cookie consent, progress bars, psych analytics, and 35 sims."""

from __future__ import annotations

import json
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parent.parent
SIMULATOR_FILES = sorted(p.name for p in (REPO_ROOT / "simulator").glob("*.html"))


def _wait_for_app(page) -> None:
    page.wait_for_function(
        "() => (document.querySelector('#app')?.innerHTML.length || 0) > 200"
    )


@pytest.mark.tier1
def test_cookie_consent_banner_flow_and_persistence(desktop_page, base_url):
    """First-visit #qlCookieBanner supports Customize, Essential Only, and Accept All."""
    desktop_page.goto(f"{base_url}/", wait_until="networkidle")
    _wait_for_app(desktop_page)

    banner = desktop_page.locator("#qlCookieBanner")
    assert banner.is_visible(), "Expected #qlCookieBanner visible on first visit"

    # Customize toggle expands custom options
    cust_btn = desktop_page.locator("#qlCookieCustomizeBtn")
    cust_panel = desktop_page.locator("#qlCookieCustom")
    assert cust_panel.get_attribute("hidden") is not None
    cust_btn.click()
    assert cust_panel.get_attribute("hidden") is None
    assert cust_btn.get_attribute("aria-expanded") == "true"

    # Essential Only hides banner and persists mode=essential
    desktop_page.locator("#qlCookieEssential").click()
    assert banner.get_attribute("hidden") is not None
    stored = json.loads(
        desktop_page.evaluate("() => localStorage.getItem('pp_cookie_consent')")
    )
    assert stored["mode"] == "essential"
    assert stored["essential"] is True
    assert stored["behavioral"] is False
    assert stored["analytics"] is False

    # /cookies keeps 3 .ledger .row entries and allows reopening the banner
    desktop_page.goto(f"{base_url}/cookies", wait_until="networkidle")
    _wait_for_app(desktop_page)
    assert desktop_page.locator(".ledger .row").count() == 3
    desktop_page.locator("#openCookieBannerBtn").click()
    assert banner.get_attribute("hidden") is None

    desktop_page.locator("#qlCookieAcceptAll").click()
    assert banner.get_attribute("hidden") is not None
    stored_all = json.loads(
        desktop_page.evaluate("() => localStorage.getItem('pp_cookie_consent')")
    )
    assert stored_all["mode"] == "all"
    assert stored_all["behavioral"] is True
    assert stored_all["analytics"] is True
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
def test_onboarding_progress_bars_and_sync_pill(desktop_page, base_url):
    """Home and /onboarding render .ob-progress-wrap and .sync-pill without overflow."""
    for route in ("/", "/onboarding"):
        desktop_page.goto(f"{base_url}{route}", wait_until="networkidle")
        _wait_for_app(desktop_page)
        assert desktop_page.locator(".ob-progress-wrap").count() >= 1
        assert desktop_page.locator(".ob-progress-track").count() >= 1
        assert desktop_page.locator(".ob-progress-fill").count() >= 1
        assert desktop_page.locator("[data-sync-pill].sync-pill").count() >= 1
        overflow = desktop_page.evaluate(
            "() => document.documentElement.scrollWidth - window.innerWidth"
        )
        assert overflow <= 1, f"Horizontal overflow {overflow}px on {route}"
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
def test_psychological_analytics_render_on_wrapped_and_insights(desktop_page, base_url):
    """Seeded runs render PsychEngine analytics cards on /wrapped and /insights."""
    desktop_page.goto(f"{base_url}/", wait_until="networkidle")
    _wait_for_app(desktop_page)

    sample_runs = [
        {
            "sim": "streaming",
            "arm": "trap",
            "phase": "baseline",
            "ts": 1734000000000,
            "total": 578,
            "optimal": 199,
            "trapsHit": ["prechecked_skip", "renewal_admin_fee"],
            "trapsSeen": ["prechecked_skip", "renewal_admin_fee", "most_popular_tag"],
            "ms": 22000,
            "telemetryExt": {
                "hesitation": {"pauseCount": 2, "totalPauseMs": 3200, "rageClicks": 0}
            },
        },
        {
            "sim": "telco",
            "arm": "trap",
            "phase": "post",
            "ts": 1734000300000,
            "total": 299,
            "optimal": 299,
            "trapsHit": [],
            "trapsSeen": ["charm_99", "decoy_column", "preselected_roaming"],
            "ms": 18000,
            "telemetryExt": {
                "hesitation": {"pauseCount": 1, "totalPauseMs": 1100, "rageClicks": 0}
            },
        },
    ]
    desktop_page.evaluate(
        "(runs) => localStorage.setItem('pp_sessions_v1', JSON.stringify(runs))",
        sample_runs,
    )

    for route in ("/wrapped", "/insights"):
        desktop_page.goto(f"{base_url}{route}", wait_until="networkidle")
        _wait_for_app(desktop_page)
        assert desktop_page.evaluate("() => typeof window.PsychEngine !== 'undefined'")
        assert desktop_page.locator(".psych-grid").count() >= 1, f"Missing .psych-grid on {route}"
        assert desktop_page.locator(".psych-card").count() >= 1, f"Missing .psych-card on {route}"
        overflow = desktop_page.evaluate(
            "() => document.documentElement.scrollWidth - window.innerWidth"
        )
        assert overflow <= 1, f"Horizontal overflow {overflow}px on {route}"

    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier2
@pytest.mark.parametrize("sim_file", SIMULATOR_FILES)
def test_all_35_storefronts_load_cleanly(desktop_page, base_url, sim_file):
    """Every simulator/*.html loads with 0 errors, 0 horizontal overflow, and telemetry."""
    desktop_page.route(
        "**/favicon.ico",
        lambda route: route.fulfill(status=204, body=""),
    )
    desktop_page.goto(f"{base_url}/simulator/{sim_file}", wait_until="networkidle")
    assert desktop_page.title().strip() != ""
    assert desktop_page.evaluate(
        "() => document.documentElement.scrollWidth <= window.innerWidth"
    )
    assert desktop_page.evaluate(
        "() => typeof window.SimTelemetry !== 'undefined' || typeof window.SimEngine !== 'undefined'"
    )
    start_btn = desktop_page.locator("#start")
    if start_btn.count() > 0 and start_btn.first.is_visible():
        start_btn.first.click()
        desktop_page.wait_for_timeout(120)
        assert desktop_page.evaluate(
            "() => document.documentElement.scrollWidth <= window.innerWidth"
        )
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
@pytest.mark.parametrize(
    "sim_file",
    [
        "adfree.html",
        "electronics.html",
        "grocery.html",
        "insurance.html",
        "telco.html",
        "ticket.html",
    ],
)
def test_compare_table_sims_zero_nested_overflow_mobile(mobile_page, base_url, sim_file):
    """Compare-table sims have zero nested horizontal scroll at 375x812 mobile."""
    mobile_page.route(
        "**/favicon.ico",
        lambda route: route.fulfill(status=204, body=""),
    )
    mobile_page.set_viewport_size({"width": 375, "height": 812})
    mobile_page.goto(f"{base_url}/simulator/{sim_file}", wait_until="networkidle")
    mobile_page.locator("#start").click()
    mobile_page.wait_for_timeout(150)

    assert mobile_page.evaluate(
        "() => document.documentElement.scrollWidth <= window.innerWidth"
    )
    nested = mobile_page.evaluate(
        """() => {
            const bad = [];
            for (const el of document.querySelectorAll('*')) {
                const cs = getComputedStyle(el);
                if ((cs.overflowX === 'auto' || cs.overflowX === 'scroll') && el.scrollWidth > el.clientWidth + 2) {
                    bad.push(el.tagName + '.' + el.className + '(' + el.scrollWidth + '>' + el.clientWidth + ')');
                }
            }
            return bad;
        }"""
    )
    assert nested == [], f"Nested horizontal scroll on {sim_file} at 375x812: {nested}"
    assert mobile_page.page_errors == []
    assert mobile_page.console_errors == []
