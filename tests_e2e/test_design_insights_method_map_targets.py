"""Verify Insights method-map links remain accessible at each viewport size."""

import pytest
from playwright.sync_api import expect


@pytest.mark.tier1
@pytest.mark.parametrize(
    ("width", "minimum_target"),
    [(390, 44), (320, 44), (1280, 24)],
)
def test_insights_method_map_targets_and_links(
    mobile_page, base_url, width, minimum_target
):
    page = mobile_page
    page.set_viewport_size({"width": width, "height": 844})
    page.goto(f"{base_url}/insights", wait_until="networkidle")
    page.wait_for_function("document.querySelectorAll('#insightsMap a').length > 0")

    metrics = page.evaluate(
        """() => {
          const links = [...document.querySelectorAll('#insightsMap a')];
          const rects = links.map(link => link.getBoundingClientRect());
          return {
            count: links.length,
            minWidth: Math.min(...rects.map(rect => rect.width)),
            minHeight: Math.min(...rects.map(rect => rect.height)),
            unnamed: links.filter(link => !link.getAttribute('aria-label')).length,
            companyLinkCount: document.querySelectorAll('.insights-company-link').length,
            smallestCompanyLinkHeight: Math.min(
              ...[...document.querySelectorAll('.insights-company-link')]
                .map(link => link.getBoundingClientRect().height)
            ),
            documentWidth: document.documentElement.scrollWidth,
            viewportWidth: window.innerWidth
          };
        }"""
    )
    assert metrics["count"] > 0
    assert metrics["minWidth"] >= minimum_target, metrics
    assert metrics["minHeight"] >= minimum_target, metrics
    assert metrics["unnamed"] == 0
    assert metrics["companyLinkCount"] > 0
    assert metrics["smallestCompanyLinkHeight"] >= minimum_target, metrics
    assert metrics["documentWidth"] <= metrics["viewportWidth"], metrics

    if width == 390:
        first = page.locator("#insightsMap a").first
        method_name = first.get_attribute("aria-label")
        first.click()
        expect(page.locator("h1")).to_contain_text(method_name)

    assert page.page_errors == []
