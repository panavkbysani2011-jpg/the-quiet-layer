"""Research page distinguishes study plans, catalogue data, and results."""

from __future__ import annotations

import pytest


@pytest.mark.tier1
def test_research_zero_state_is_labeled_as_a_plan(desktop_page, base_url):
    desktop_page.goto(f"{base_url}/research", wait_until="networkidle")
    main_text = desktop_page.locator("main").inner_text().lower()

    assert "the plan targets 30 participants across six study simulations" in main_text
    assert "study collection is not open" in main_text
    assert "no participant runs have been received" in main_text
    assert "manifest date in the token file:" in main_text
    assert "these charts summarize the current tactics catalogue" in main_text
    assert "they are not participant study results" in main_text
    assert "planned study analysis" in main_text
    assert "behaviour was recorded, not opinion" not in main_text
    assert "layer vs regulatory status & timeline" not in main_text
    assert desktop_page.page_errors == []
