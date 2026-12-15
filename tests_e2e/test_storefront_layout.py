"""Responsive and keyboard access checks for a shared visitor storefront."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
@pytest.mark.parametrize("width", [320, 375, 768, 1280])
def test_storefront_fits_phone_to_desktop(mobile_page, base_url, width):
    mobile_page.set_viewport_size({"width": width, "height": 800})
    mobile_page.goto(f"{base_url}/simulator/ticket.html", wait_until="networkidle")
    mobile_page.locator("#start").click()
    mobile_page.locator(".topbar").wait_for()

    assert mobile_page.locator(".topbar").is_visible()
    assert mobile_page.evaluate(
        "document.documentElement.scrollWidth <= window.innerWidth"
    )
    assert mobile_page.locator("button:visible").count() > 0
    if width <= 620:
        button_width = mobile_page.locator(".bar .go2").evaluate(
            "el => el.getBoundingClientRect().width"
        )
        assert button_width >= width - 24


@pytest.mark.tier1
def test_storefront_controls_have_keyboard_focus_ring(mobile_page, base_url):
    mobile_page.set_viewport_size({"width": 320, "height": 800})
    mobile_page.goto(f"{base_url}/simulator/ticket.html", wait_until="networkidle")
    first_button = mobile_page.locator("button:visible").first
    first_button.focus()

    assert first_button.evaluate(
        "el => getComputedStyle(el).outlineStyle !== 'none' "
        "&& parseFloat(getComputedStyle(el).outlineWidth) >= 2"
    )
