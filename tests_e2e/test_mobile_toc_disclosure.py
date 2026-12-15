"""Mobile on-page navigation stays compact and follows the primary header."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
@pytest.mark.parametrize("route", ["/catalog", "/companies", "/insights", "/research"])
def test_mobile_table_of_contents_is_collapsed_below_header(
    mobile_page, base_url, route
):
    mobile_page.goto(f"{base_url}{route}", wait_until="networkidle")

    masthead = mobile_page.locator(".masthead")
    sidebar = mobile_page.locator("aside.side")
    main = mobile_page.locator("main")
    details = sidebar.locator("details.side-disclosure")
    summary = details.locator("summary")

    assert masthead.is_visible()
    assert sidebar.is_visible()
    assert summary.is_visible()
    assert not details.evaluate("(element) => element.open")
    positions = mobile_page.evaluate(
        """() => ({
          header: document.querySelector('.masthead').getBoundingClientRect().top,
          toc: document.querySelector('aside.side').getBoundingClientRect().top,
          main: document.querySelector('main').getBoundingClientRect().top
        })"""
    )
    assert positions["header"] < positions["toc"] < positions["main"]

    summary.click()
    assert details.evaluate("(element) => element.open")
    assert details.locator(".side-content li").first.is_visible()
    assert mobile_page.page_errors == []


@pytest.mark.tier1
def test_desktop_table_of_contents_remains_expanded(desktop_page, base_url):
    desktop_page.goto(f"{base_url}/catalog", wait_until="networkidle")
    details = desktop_page.locator("aside.side details.side-disclosure")

    assert details.evaluate("(element) => element.open")
    assert details.locator(".side-content li").first.is_visible()
    assert desktop_page.page_errors == []
