"""The storefront list toggle stays visible and communicates its state."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
@pytest.mark.parametrize(
    ("page_fixture", "initially_expanded"),
    [("desktop_page", True), ("mobile_page", False)],
)
def test_lab_list_toggle_is_labeled_and_reversible(
    request, page_fixture, initially_expanded, base_url
):
    page = request.getfixturevalue(page_fixture)
    page.goto(f"{base_url}/lab", wait_until="networkidle")

    toggle = page.locator("#labCollapseBtn")
    storefront_list = page.locator("#labList")
    assert toggle.is_visible()
    assert toggle.get_attribute("aria-controls") == "labList"
    assert toggle.get_attribute("aria-expanded") == str(initially_expanded).lower()
    assert toggle.inner_text().strip() == (
        "Hide storefront list" if initially_expanded else "Show storefront list"
    )
    assert storefront_list.is_visible() is initially_expanded

    toggle.click()
    assert toggle.get_attribute("aria-expanded") == str(not initially_expanded).lower()
    assert storefront_list.is_visible() is not initially_expanded

    toggle.click()
    assert toggle.get_attribute("aria-expanded") == str(initially_expanded).lower()
    assert storefront_list.is_visible() is initially_expanded
    assert page.page_errors == []
