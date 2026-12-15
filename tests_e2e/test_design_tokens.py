"""The Vercel-neutral defaults coexist with the preserved storage panel styling."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
def test_default_accent_and_corner_radius_are_bounded(desktop_page, base_url):
    desktop_page.add_init_script(
        "localStorage.removeItem('pp_accent'); "
        "localStorage.setItem('pp_corner_px', '24')"
    )
    desktop_page.goto(f"{base_url}/lab", wait_until="networkidle")

    root = desktop_page.locator("html")
    assert root.get_attribute("data-accent") == "blue"
    assert root.evaluate(
        "(element) => element.style.getPropertyValue('--corner')"
    ) == "8px"

    desktop_page.locator("#settingsBtn").click()
    radius = desktop_page.locator("#cornerRoundingSlider")
    assert radius.get_attribute("max") == "8"
    assert radius.input_value() == "8"


@pytest.mark.tier1
@pytest.mark.parametrize(
    ("theme", "expected_background", "expected_accent"),
    [
        ("light", "#faf7f2", "#c2410c"),
        ("dark", "#16130f", "#e06730"),
    ],
)
def test_storage_settings_keep_their_existing_palette(
    desktop_page, base_url, theme, expected_background, expected_accent
):
    desktop_page.goto(f"{base_url}/lab", wait_until="networkidle")
    desktop_page.locator("#settingsBtn").click()
    desktop_page.locator("html").evaluate(
        "(element, theme) => element.setAttribute('data-theme', theme)", theme
    )
    storage_section = desktop_page.locator(
        ".settings-section[data-setting-sec~='storage']"
    )

    tokens = storage_section.evaluate(
        """element => {
          const styles = getComputedStyle(element);
          return {
            background: styles.getPropertyValue("--bg").trim(),
            accent: styles.getPropertyValue("--accent").trim()
          };
        }"""
    )
    assert tokens == {
        "background": expected_background,
        "accent": expected_accent,
    }
