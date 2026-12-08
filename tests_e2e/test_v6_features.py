"""E2E verification suite for Quiet Layer v6 features (Items 89-95)."""

from __future__ import annotations

import json
import time

import pytest


def _wait_for_app(page) -> None:
    page.wait_for_function(
        "() => (document.querySelector('#app')?.innerHTML.length || 0) > 200"
    )


@pytest.mark.tier1
def test_v6_chart_lifecycle_cleanup(desktop_page, base_url):
    """Charts register in Chart.instances / destroyAllCharts and clean up across routes & theme toggles."""
    for route in ("/insights", "/wrapped", "/research", "/insights", "/"):
        desktop_page.goto(f"{base_url}{route}", wait_until="networkidle")
        _wait_for_app(desktop_page)
        desktop_page.wait_for_timeout(200)

    # Toggle theme on /insights to verify destroyAllCharts() runs before re-render
    desktop_page.goto(f"{base_url}/insights", wait_until="networkidle")
    _wait_for_app(desktop_page)
    theme_btn = desktop_page.locator("#themeBtn")
    if theme_btn.count() > 0:
        theme_btn.click()
        desktop_page.wait_for_timeout(200)
        theme_btn.click()
        desktop_page.wait_for_timeout(200)

    # Navigate away to / and verify Chart.instances has 0 active instances
    desktop_page.goto(f"{base_url}/", wait_until="networkidle")
    _wait_for_app(desktop_page)
    active_count = desktop_page.evaluate(
        "() => (window.Chart && window.Chart.instances) ? Object.keys(window.Chart.instances).length : 0"
    )
    assert active_count == 0, f"Expected 0 leaked Chart.instances on /, got {active_count}"
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
def test_v6_stepper_no_rage_clicks_or_option_changes(desktop_page, base_url):
    """Rapid clicks on #qplus/#qmin in a visits.js sim must not trigger rageClicks or optionChanges."""
    desktop_page.route(
        "**/favicon.ico",
        lambda route: route.fulfill(status=204, body=""),
    )
    desktop_page.goto(f"{base_url}/simulator/grocery.html?test=1", wait_until="networkidle")
    desktop_page.wait_for_selector("#start")
    desktop_page.locator("#start").click()
    desktop_page.wait_for_timeout(150)

    # Advance through screens until #qplus appears (max 6 steps)
    for _ in range(6):
        if desktop_page.locator("#qplus").count() > 0:
            break
        if desktop_page.locator("#next").count() > 0:
            desktop_page.locator("#next").click()
        elif desktop_page.locator(".pickc").count() > 0:
            desktop_page.locator(".pickc").first.click()
        elif desktop_page.locator(".opt").count() > 0:
            desktop_page.locator(".opt").first.click()
            if desktop_page.locator("#next").count() > 0:
                desktop_page.locator("#next").click()
        desktop_page.wait_for_timeout(150)

    assert desktop_page.locator("#qplus").count() > 0, "Expected #qplus stepper in grocery sim"
    assert desktop_page.locator("#qmin").count() > 0, "Expected #qmin stepper in grocery sim"

    # Rapidly click + and - 6 times each
    for _ in range(6):
        desktop_page.locator("#qplus").click()
    for _ in range(6):
        desktop_page.locator("#qmin").click()

    # Finish the remaining screens to reach post-sim questions
    for _ in range(6):
        if desktop_page.locator("[data-v='4']").count() > 0:
            break
        if desktop_page.locator("#pay").count() > 0:
            desktop_page.locator("#pay").click()
        elif desktop_page.locator("#next").count() > 0:
            desktop_page.locator("#next").click()
        elif desktop_page.locator("#keep").count() > 0:
            desktop_page.locator("#keep").click()
        elif desktop_page.locator(".pickc").count() > 0:
            desktop_page.locator(".pickc").first.click()
        else:
            break
        desktop_page.wait_for_timeout(150)

    # Complete post-sim questions so SimEngine.save() persists pp_sessions_v1
    if desktop_page.locator("[data-v='4']").count() > 0:
        desktop_page.locator("[data-v='4']").click()
        desktop_page.locator("#s1").click()
        desktop_page.wait_for_timeout(150)
    if desktop_page.locator("#s2").count() > 0:
        desktop_page.locator("#s2").click()
        desktop_page.wait_for_timeout(150)
    if desktop_page.locator("#s3").count() > 0:
        desktop_page.locator("#s3").click()
        desktop_page.wait_for_timeout(200)

    desktop_page.wait_for_timeout(300)
    sessions_raw = desktop_page.evaluate("() => localStorage.getItem('pp_sessions_v1')")
    assert sessions_raw, "Expected saved session in pp_sessions_v1"
    sessions = json.loads(sessions_raw)
    last = sessions[-1]
    tel = last.get("telemetryExt") or {}
    hes = tel.get("hesitation") or {}
    assert hes.get("rageClicks", 0) == 0, f"Stepper triggered rageClicks: {hes}"
    opt_changes = hes.get("optionChangesByScreen") or {}
    # Screen 1 has the initial .pickc selection; screen 2+ (stepper) must have 0 optionChanges
    stepper_opt_changes = sum(v for k, v in opt_changes.items() if str(k) != "1") if isinstance(opt_changes, dict) else 0
    assert stepper_opt_changes == 0, f"Stepper triggered optionChangesByScreen: {opt_changes}"
    assert hes.get("stepperAdjustments", 0) >= 10, f"Expected stepperAdjustments >= 10, got {hes}"
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
def test_v6_catalog_sort_compare_and_reset(desktop_page, base_url):
    """/catalog sorting (Newest, Most Cited), Tactic Compare modal, and Reset Filters."""
    desktop_page.goto(f"{base_url}/catalog", wait_until="networkidle")
    _wait_for_app(desktop_page)

    # Sort: Newest
    desktop_page.select_option("#mSort", "newest")
    desktop_page.wait_for_timeout(150)
    assert "sort=newest" in desktop_page.url

    # Sort: Most Cited
    desktop_page.select_option("#mSort", "cited")
    desktop_page.wait_for_timeout(150)
    assert "sort=cited" in desktop_page.url

    # Tactic Compare (open modal via toolbar button -> select 2 tactics -> compare)
    desktop_page.locator("#openTacticCompareBtn").click()
    desktop_page.wait_for_timeout(150)
    opt_values = desktop_page.evaluate(
        "() => Array.from(document.querySelectorAll('#cmpTacA option')).map(o => o.value).filter(Boolean).slice(0, 2)"
    )
    assert len(opt_values) == 2
    desktop_page.select_option("#cmpTacA", opt_values[0])
    desktop_page.select_option("#cmpTacB", opt_values[1])
    desktop_page.locator("#cmpTacOpenBtn").click()
    desktop_page.wait_for_timeout(150)

    is_hidden = desktop_page.locator("#tacticCompareModal").get_attribute("hidden")
    assert is_hidden is None, "Expected #tacticCompareModal to be visible"
    body_text = desktop_page.locator("#tacticCompareBody").inner_text()
    assert len(body_text.strip()) > 40, "Expected comparison content in #tacticCompareBody"
    desktop_page.locator("#tacticCompareClose").click()
    assert desktop_page.locator("#tacticCompareModal").get_attribute("hidden") is not None

    # Reset Filters from empty state
    desktop_page.fill("#mSearch", "zzzznonexistentquery999")
    desktop_page.wait_for_timeout(150)
    assert desktop_page.locator("#mEmpty").is_visible()
    desktop_page.locator("#mResetFiltersBtn").click()
    desktop_page.wait_for_timeout(150)
    assert desktop_page.locator("#mSearch").input_value() == ""
    assert not desktop_page.locator("#mEmpty").is_visible()
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
def test_v6_companies_sector_filter_and_report_bug(desktop_page, base_url):
    """/companies sector filter and Settings -> Report Bug modal work cleanly."""
    desktop_page.goto(f"{base_url}/companies", wait_until="networkidle")
    _wait_for_app(desktop_page)

    assert desktop_page.locator("[data-grade='court']").count() == 0
    sector_btn = desktop_page.locator("#cSectorChips .chip[data-sector]:not([data-sector='all'])").first
    assert sector_btn.count() == 1
    sector_val = sector_btn.get_attribute("data-sector")
    sector_btn.click()
    desktop_page.wait_for_timeout(150)
    assert "on" in (sector_btn.get_attribute("class") or "").split()
    assert f"sector={sector_val}" in desktop_page.url or "sector=" in desktop_page.url

    # Settings -> Report Bug & Obsidian Studio switch
    desktop_page.locator("#settingsBtn").click()
    desktop_page.wait_for_timeout(150)
    desktop_page.locator("[data-set-design='studio']").click()
    assert desktop_page.evaluate("() => document.documentElement.getAttribute('data-design')") == "studio"
    desktop_page.evaluate("() => document.getElementById('reportBugBtn').scrollIntoView({block:'center'})")
    desktop_page.locator("#reportBugBtn").click()
    assert desktop_page.locator("#bugReportModal").get_attribute("hidden") is None
    desktop_page.fill("#bugDesc", "Test layout check on /companies")
    desktop_page.locator("#bugReportForm button[type='submit']").click()
    desktop_page.wait_for_timeout(150)
    assert desktop_page.locator("#bugReportModal").get_attribute("hidden") is not None
    saved = desktop_page.evaluate("() => localStorage.getItem('ql_bug_reports_v1')")
    assert saved and "Test layout check on /companies" in saved

    # Verify /wrapped loads cleanly without duplicated Quiz/Spot cards
    desktop_page.goto(f"{base_url}/wrapped", wait_until="networkidle")
    _wait_for_app(desktop_page)
    assert desktop_page.locator("text=5-Axis Frustration Breakdown").count() == 1
    assert desktop_page.locator("text=Persuasion Literacy Quiz").count() == 1

    # Verify Left Sidebar mode on /wrapped is 248px wide, has 0px horizontal overflow, and collapses/expands cleanly
    desktop_page.locator("#settingsBtn").click()
    desktop_page.wait_for_timeout(150)
    desktop_page.evaluate("() => document.querySelector(\"[data-set-nav='sidebar']\").scrollIntoView({block:'center'})")
    desktop_page.locator("[data-set-nav='sidebar']").click()
    desktop_page.locator("#settingsClose").click()
    desktop_page.wait_for_timeout(200)
    mast_w = desktop_page.evaluate("() => document.querySelector('.masthead').getBoundingClientRect().width")
    overflow = desktop_page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
    tools_overlap = desktop_page.evaluate(
        "() => { const rs = Array.from(document.querySelectorAll('.header-tools .toggle')).map(e => e.getBoundingClientRect()); return rs.some((a, i) => rs.some((b, j) => i < j && !(a.right <= b.left || b.right <= a.left || a.bottom <= b.top || b.bottom <= a.top))); }"
    )
    assert mast_w >= 230, f"Expected sidebar width >= 230px, got {mast_w}"
    assert overflow <= 1, f"Expected <=1px horizontal overflow in sidebar mode, got {overflow}"
    assert not tools_overlap, "Expected zero overlap between .header-tools icons in sidebar mode"
    desktop_page.locator("#sidebarToggleBtn").click()
    desktop_page.wait_for_timeout(220)
    assert desktop_page.locator("#sidebarOpenBtn").is_visible()
    desktop_page.locator("#sidebarOpenBtn").click()
    desktop_page.wait_for_timeout(220)
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
def test_v6_withdrawal_removes_seeded_local_run(desktop_page, base_url):
    """/withdrawal form removes a seeded local run from pp_sessions_v1 cleanly."""
    desktop_page.route(
        "**/withdrawRun",
        lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body='{"ok":false,"localOnly":true}',
        ),
    )
    desktop_page.goto(f"{base_url}/", wait_until="networkidle")
    desktop_page.evaluate(
        """() => {
            const seeded = [{
                id: 'QL-V6TEST',
                run: 'QL-V6TEST',
                sim: 'grocery',
                variant: 'tactics',
                completed: 1,
                total: 999,
                satisfaction: 4
            }];
            localStorage.setItem('pp_sessions_v1', JSON.stringify(seeded));
        }"""
    )

    desktop_page.goto(f"{base_url}/withdrawal", wait_until="networkidle")
    _wait_for_app(desktop_page)
    assert "QL-V6TEST" in desktop_page.locator("#withdrawList").inner_text()

    desktop_page.fill("#withdrawCodeInput", "QL-V6TEST")
    desktop_page.locator("#withdrawSubmitBtn").click()
    desktop_page.wait_for_timeout(400)

    remaining = json.loads(
        desktop_page.evaluate("() => localStorage.getItem('pp_sessions_v1') || '[]'")
    )
    assert all((r.get("run") != "QL-V6TEST" and r.get("id") != "QL-V6TEST") for r in remaining)
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
def test_v6_a11y_skip_link_and_ctrl_k_highlight(desktop_page, base_url):
    """Skip-to-main link exists and Ctrl+K highlights matched terms with <mark>."""
    desktop_page.goto(f"{base_url}/", wait_until="networkidle")
    _wait_for_app(desktop_page)

    assert desktop_page.locator("a.skip-link[href='#main-content']").count() == 1
    assert desktop_page.locator("#main-content").count() == 1

    desktop_page.keyboard.press("Control+k")
    desktop_page.wait_for_timeout(150)
    desktop_page.fill("#cmdSearchInput", "urgency")
    desktop_page.wait_for_timeout(150)
    marks = desktop_page.locator("#cmdSearchList mark").count()
    assert marks > 0, "Expected <mark> highlights in #cmdSearchList for query 'urgency'"
    assert desktop_page.page_errors == []
    assert desktop_page.console_errors == []


@pytest.mark.tier1
@pytest.mark.parametrize("surface", ["light", "dark"])
def test_v6_mobile_zero_horizontal_overflow(mobile_page, base_url, surface):
    """0px horizontal overflow on 375x812 mobile across key routes in light and dark mode."""
    routes = ("/", "/lab", "/catalog", "/companies", "/wrapped", "/insights", "/research", "/admin")
    mobile_page.goto(f"{base_url}/", wait_until="networkidle")
    mobile_page.evaluate(
        "(s) => { localStorage.setItem('ql_theme_v1', s); document.documentElement.setAttribute('data-surface', s); }",
        surface,
    )

    for route in routes:
        mobile_page.goto(f"{base_url}{route}", wait_until="networkidle")
        _wait_for_app(mobile_page)
        mobile_page.wait_for_timeout(150)
        dims = mobile_page.evaluate(
            "() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })"
        )
        assert dims["sw"] <= dims["iw"], (
            f"Horizontal overflow on {route} ({surface}): scrollWidth={dims['sw']} > innerWidth={dims['iw']}"
        )

    assert mobile_page.page_errors == []
    assert mobile_page.console_errors == []
