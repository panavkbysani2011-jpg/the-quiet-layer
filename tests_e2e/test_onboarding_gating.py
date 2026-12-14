"""Onboarding cannot start before consent and both calibration choices."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
def test_onboarding_start_requires_all_three_inputs(desktop_page, base_url):
    desktop_page.goto(f"{base_url}/onboarding", wait_until="networkidle")
    start = desktop_page.locator("#obStartBtn")

    assert start.is_disabled()
    assert desktop_page.locator("#obStartHint").inner_text() == "Confirm consent to continue."

    desktop_page.locator("#obConsentChk").check()
    assert start.is_disabled()
    assert desktop_page.locator("#obStartHint").inner_text() == "Choose your confidence level."

    desktop_page.locator("[data-ob-conf='moderate']").click()
    assert start.is_disabled()
    assert desktop_page.locator("#obStartHint").inner_text() == "Choose the checkout type you use most."

    desktop_page.locator("[data-ob-habit='travel']").click()
    assert start.is_enabled()
    assert desktop_page.locator("#obStartHint").inner_text() == "Ready. Begin your three tasks."

    start.click()
    desktop_page.wait_for_selector("#obSimFrame")
    assert desktop_page.page_errors == []
