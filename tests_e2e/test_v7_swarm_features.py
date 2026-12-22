"""E2E regression suite for Swarm v7 features (cookie consent, PsychEngine, mobile 35-sim scroll)."""

from __future__ import annotations

import json
import pytest
from playwright.sync_api import expect


def _wait_app(page) -> None:
    page.wait_for_function(
        "() => (document.querySelector('#app')?.innerHTML.length || 0) > 200"
    )


@pytest.mark.tier1
def test_v7_cookie_banner_and_consent_gating(desktop_page, base_url):
    page = desktop_page
    page.goto(f"{base_url}/", wait_until="networkidle")
    _wait_app(page)
    banner = page.locator("#qlCookieBanner")
    expect(banner).to_be_visible()

    # Essential only disables behavioral tracking cleanly
    page.locator("#qlCookieEssential").click()
    expect(banner).to_be_hidden()
    saved = page.evaluate("() => JSON.parse(localStorage.getItem('pp_cookie_consent') || '{}')")
    assert saved.get("essential") is True
    assert saved.get("behavioral") is False

    # /cookies keeps exact 3 .ledger .row entries (T26) and allows reopening banner
    page.goto(f"{base_url}/cookies", wait_until="networkidle")
    _wait_app(page)
    assert page.locator(".ledger .row").count() == 3
    page.locator("#openCookieBannerBtn").click()
    expect(banner).to_be_visible()
    page.locator("#qlCookieAcceptAll").click()
    saved_all = page.evaluate("() => JSON.parse(localStorage.getItem('pp_cookie_consent') || '{}')")
    assert saved_all.get("behavioral") is True
    assert page.page_errors == []


@pytest.mark.tier1
def test_v7_wrapped_psych_engine_and_sync_pill(desktop_page, base_url):
    page = desktop_page
    page.goto(f"{base_url}/", wait_until="networkidle")
    page.evaluate(
        """() => {
          localStorage.setItem('pp_cookie_consent', JSON.stringify({
            version: 1, mode: 'all', essential: true, behavioral: true, analytics: true, updatedAt: Date.now()
          }));
          localStorage.setItem('pp_sessions_v1', JSON.stringify([
            {
              id: 'r1', scenario: 'flight', condition: 'tactics', completed: true,
              total: 6200, optimal: 4900, hits: 1, misses: 3, durationMs: 42000,
              telemetryExt: { activeDwellMs: 28000, pauseCount: 3, mouseDitherCount: 4, hesitationIndex: 62, battery: { level: 0.9 } },
              traps: [{ tactic: 'false-urgency', caught: false }, { tactic: 'drip-pricing', caught: false }]
            },
            {
              id: 'r2', scenario: 'hotel', condition: 'tactics', completed: true,
              total: 4100, optimal: 3800, hits: 3, misses: 1, durationMs: 29000,
              telemetryExt: { activeDwellMs: 24000, pauseCount: 1, mouseDitherCount: 1, hesitationIndex: 28 },
              traps: [{ tactic: 'false-urgency', caught: true }]
            }
          ]));
        }"""
    )
    page.goto(f"{base_url}/wrapped", wait_until="networkidle")
    _wait_app(page)
    assert page.locator(".psych-grid, .psych-card").count() >= 1
    assert page.locator(".ql-sync-pill").count() >= 1
    # Battery telemetry must stay researcher-only
    assert "battery" not in page.locator("#app").inner_text().lower()
    assert page.page_errors == []


@pytest.mark.tier1
@pytest.mark.parametrize(
    "sim_file",
    ["adfree.html", "electronics.html", "grocery.html", "insurance.html", "telco.html", "ticket.html"],
)
def test_v7_mobile_compare_sims_zero_nested_overflow(mobile_page, base_url, sim_file):
    page = mobile_page
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(f"{base_url}/simulator/{sim_file}", wait_until="networkidle")
    page.wait_for_timeout(150)
    overflow = page.evaluate(
        """() => {
          const docOv = document.documentElement.scrollWidth - window.innerWidth;
          const nested = [...document.querySelectorAll('*')].filter(el => {
            const st = getComputedStyle(el);
            return (st.overflowX === 'auto' || st.overflowX === 'scroll') && (el.scrollWidth - el.clientWidth > 2);
          }).map(el => el.tagName + ':' + el.className + '(' + el.scrollWidth + '>' + el.clientWidth + ')');
          return { docOv, nested };
        }"""
    )
    assert overflow["docOv"] <= 1, f"Document overflow in {sim_file}: {overflow}"
    assert overflow["nested"] == [], f"Nested scrollbars in {sim_file}: {overflow}"
    assert page.page_errors == []


@pytest.mark.tier1
def test_v7_hover_popover_and_plot_zoom(desktop_page, base_url):
    page = desktop_page
    page.goto(f"{base_url}/", wait_until="networkidle")
    _wait_app(page)
    page.locator("a.step-card[href='/catalog']").hover()
    pop = page.locator("#qlHoverPopover")
    expect(pop).to_have_class("ql-hover-pop show")
    expect(pop).to_be_visible()
    assert "143" in pop.inner_text()
    page.keyboard.press("Escape")
    expect(pop).not_to_have_class("ql-hover-pop show")

    page.goto(f"{base_url}/insights", wait_until="networkidle")
    _wait_app(page)
    bar = page.locator(".ql-zoom-bar[data-for='plotScatter']")
    expect(bar).to_be_visible()
    bar.locator("[data-z='in']").click()
    assert "115%" in bar.locator("[data-z='reset']").inner_text()
    assert page.page_errors == []
