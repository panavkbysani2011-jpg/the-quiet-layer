"""Verify Lab selection state and restrained split-arm labels."""

from playwright.sync_api import expect


def test_lab_selection_is_announced_without_accent_stripes(desktop_page, base_url):
    page = desktop_page
    page.goto(f"{base_url}/lab", wait_until="networkidle")
    page.wait_for_function(
        "document.querySelector('#labList .row[data-sim=\"flight\"][aria-pressed=\"true\"]')"
    )

    rows = page.locator("#labList .row[data-sim]")
    current = page.locator("#labList .row[data-sim][aria-pressed='true']")
    expect(current).to_have_count(1)
    current_id = current.get_attribute("data-sim")
    target = rows.nth(0)
    if target.get_attribute("data-sim") == current_id:
        target = rows.nth(1)

    target.click()
    expect(page.locator(f"#labList .row[data-sim='{current_id}']")).to_have_attribute(
        "aria-pressed", "false"
    )
    expect(target).to_have_attribute("aria-pressed", "true")
    expect(target).to_have_class("row sel")
    expect(target).to_have_css("border-left-width", "0px")

    active_slot = page.locator("#labDetail .simSlot:visible")
    active_slot.locator(".armToggle [data-arm='split']").click()
    for label in page.locator(".sim-split-label").all():
        expect(label).to_have_css("border-top-width", "0px")

    assert page.page_errors == []
