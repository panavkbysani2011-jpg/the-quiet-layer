"""Primary navigation stays readable at phone, tablet, and desktop widths."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
@pytest.mark.parametrize(
    ("width", "max_nav_rows"),
    [(375, 2), (640, 2), (768, 1), (960, 1), (961, 1), (1024, 1), (1180, 1), (1440, 1)],
)
def test_header_has_stable_brand_and_navigation_rows(desktop_page, base_url, width, max_nav_rows):
    desktop_page.set_viewport_size({"width": width, "height": 850})
    desktop_page.goto(f"{base_url}/lab", wait_until="networkidle")
    layout = desktop_page.evaluate(
        """() => {
          const nav = document.querySelector("nav.main");
          const rows = [...nav.querySelectorAll("a")]
            .map((link) => Math.round(link.getBoundingClientRect().top))
            .sort((a, b) => a - b)
            .filter((top, index, values) => index === 0 || top - values[index - 1] > 4);
          return {
            rows: rows.length,
            brandHeight: document.querySelector(".masthead .name").getBoundingClientRect().height,
            navLinkHeights: [...nav.querySelectorAll("a")].map((link) => link.getBoundingClientRect().height),
            clientWidth: document.documentElement.clientWidth,
            scrollWidth: document.documentElement.scrollWidth
          };
        }"""
    )

    assert layout["rows"] <= max_nav_rows
    assert layout["brandHeight"] <= 60
    assert layout["scrollWidth"] <= layout["clientWidth"]
    if width <= 640:
        assert all(height >= 44 for height in layout["navLinkHeights"])

    desktop_page.locator("html").evaluate(
        "(html) => html.setAttribute('data-nav-icons', 'compact')"
    )
    primary = desktop_page.get_by_role("navigation", name="Primary")
    for label in ("Home", "Lab", "Catalogue", "Companies", "Insights", "Wrapped", "Research"):
        assert primary.get_by_role("link", name=label, exact=True).is_visible()
    assert desktop_page.page_errors == []
