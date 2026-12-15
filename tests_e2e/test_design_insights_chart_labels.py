"""Keep long company labels readable in the mobile Insights charts."""

import pytest
from playwright.sync_api import expect


@pytest.mark.tier1
def test_insights_mobile_company_labels_wrap_without_losing_full_table_name(
    mobile_page, base_url
):
    page = mobile_page
    page.set_viewport_size({"width": 390, "height": 844})
    page.goto(f"{base_url}/insights", wait_until="networkidle")
    page.wait_for_function(
        "typeof Chart !== 'undefined' && Chart.getChart('chTopCo')"
    )

    labels = page.evaluate("Chart.getChart('chTopCo').data.labels")
    booking_label = next(
        label
        for label in labels
        if isinstance(label, list) and label[0].startswith("Booking.com")
    )
    assert len(booking_label) == 2
    assert all(len(line) <= 18 for line in booking_label)
    assert page.evaluate(
        "document.documentElement.scrollWidth <= window.innerWidth"
    )

    card = page.locator(".chart-card").filter(has=page.locator("#chTopCo"))
    card.get_by_role("button", name="Show data table").click()
    expect(page.locator("#tblInsCo")).to_contain_text(
        "Booking.com and the hotel booking sites"
    )
    assert page.page_errors == []
