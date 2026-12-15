"""Mobile Lab keeps the selected simulator ahead of the long storefront list."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
def test_mobile_lab_prioritizes_selected_simulator(mobile_page, base_url):
    mobile_page.add_init_script(
        "localStorage.setItem('pp_lab_autocollapse', 'off')"
    )
    mobile_page.goto(f"{base_url}/lab", wait_until="networkidle")

    lab = mobile_page.locator(".lab")
    toggle = mobile_page.locator("#labCollapseBtn")
    storefront_list = mobile_page.locator("#labList")
    simulator = mobile_page.locator("#labDetail iframe.simframe:visible")

    assert lab.evaluate("(element) => element.classList.contains('collapsed')")
    assert toggle.get_attribute("aria-expanded") == "false"
    assert not storefront_list.is_visible()
    assert simulator.is_visible()
    assert mobile_page.locator("#labDetail h2").evaluate(
        "(element) => element.getBoundingClientRect().top"
    ) < mobile_page.evaluate("window.innerHeight")

    toggle.click()
    assert toggle.get_attribute("aria-expanded") == "true"
    assert storefront_list.is_visible()
    assert storefront_list.evaluate(
        "(element) => element.getBoundingClientRect().height"
    ) <= 420

    storefront_list.locator(".row[data-sim]").first.click()
    assert toggle.get_attribute("aria-expanded") == "false"
    assert not storefront_list.is_visible()
    assert simulator.is_visible()
    assert mobile_page.page_errors == []
