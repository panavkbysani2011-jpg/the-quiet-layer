"""The storefront list toggle stays visible and communicates its state."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
@pytest.mark.parametrize("page_fixture", ["desktop_page", "mobile_page"])
def test_lab_list_toggle_is_labeled_and_reversible(request, page_fixture, base_url):
    page = request.getfixturevalue(page_fixture)
    page.goto(f"{base_url}/lab", wait_until="networkidle")

    toggle = page.locator("#labCollapseBtn")
    storefront_list = page.locator("#labList")
    assert toggle.is_visible()
    assert toggle.get_attribute("aria-controls") == "labList"
    assert toggle.get_attribute("aria-expanded") == "true"
    assert toggle.inner_text().strip() == "Hide storefront list"
    assert storefront_list.is_visible()

    toggle.click()
    assert toggle.get_attribute("aria-expanded") == "false"
    assert toggle.inner_text().strip() == "Show storefront list"
    assert not storefront_list.is_visible()

    toggle.click()
    assert toggle.get_attribute("aria-expanded") == "true"
    assert toggle.inner_text().strip() == "Hide storefront list"
    assert storefront_list.is_visible()
    assert page.page_errors == []
