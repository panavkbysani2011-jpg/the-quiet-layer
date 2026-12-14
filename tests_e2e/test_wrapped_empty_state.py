"""Truthful empty states for the local Wrapped report."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
def test_wrapped_does_not_invent_cohort_or_cost_data(desktop_page, base_url):
    desktop_page.goto(f"{base_url}/", wait_until="networkidle")
    desktop_page.evaluate("() => localStorage.removeItem('pp_sessions_v1')")

    desktop_page.goto(f"{base_url}/wrapped", wait_until="networkidle")
    main_text = desktop_page.locator("main").inner_text()

    assert "No runs yet" in main_text
    assert "No published cohort data is available yet" in main_text
    assert "No local sessions have been recorded yet" in main_text
    assert "54% of participants" not in main_text
    assert "68% of sessions" not in main_text
    assert "Rs 13,920" not in main_text
    assert desktop_page.locator("#quietCostAnnual").inner_text() == "Not available"
    assert desktop_page.locator("#quietCostSlider").is_disabled()
    assert desktop_page.locator("#wrappedSparkline").count() == 0
    assert desktop_page.locator("#wrappedDetectionChart").count() == 0
    assert desktop_page.locator("#benchPausePct").count() == 0
    assert desktop_page.locator("#benchResistPct").count() == 0
    assert desktop_page.page_errors == []
