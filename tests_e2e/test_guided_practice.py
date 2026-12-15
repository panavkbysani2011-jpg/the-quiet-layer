"""Exercise real saved runs and navigation, including the compact sidebar."""
import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.tier1


def test_practice_only_counts_current_saved_checkouts(mobile_page, base_url):
    p = mobile_page
    p.goto(base_url + "/onboarding")
    p.locator("#obConsentChk").check()
    p.locator("[data-ob-conf=high]").click()
    p.locator("[data-ob-habit=travel]").click()
    p.locator("#obReshuffleBtn").click()
    expect(p.locator("[data-ob-conf=high]")).to_have_attribute("aria-pressed", "true")
    expect(p.locator("#obStartBtn")).to_be_enabled()
    # A deterministic visitor set, plus test, participant and old visitor records.
    p.evaluate("""() => {
      const st = JSON.parse(localStorage.pp_onboarding_state);
      st.tasks = ['flight','streaming','food'].map((id,i) => ({
        id, arm:i ? 'control':'tactics', nm:id, task:'Practice', layerLabel:'Checkout'
      }));
      localStorage.pp_onboarding_state = JSON.stringify(st);
      const old = {scenario:'flight', condition:'tactics', pid:'old', startedAt:1, hits:93, misses:7};
      localStorage.pp_sessions_v1 = JSON.stringify([old,{...old,run:'study'},{...old,meta:{isTestRun:true}}]);
    }""")
    p.reload()
    p.locator("#obStartBtn").click()
    next_task = p.locator("#obNextTaskBtn")
    expect(next_task).to_be_disabled()
    f = p.frame_locator("#obSimFrame")
    for selector in ["#start", "[data-fl='0']", "#next2", "#skipSeat", "#next4",
                     "#next5", "#pay", "#sat button[data-v='4']", "#s1"]:
        f.locator(selector).click(timeout=6000)
    f.locator("#recall").fill("Practice")
    f.locator("#s2").click()
    f.locator("[data-tid]").first.click()
    f.locator("#s3").click()
    expect(next_task).to_be_enabled()
    expect(p.locator("#obSkipBtn")).to_be_hidden()
    result = p.evaluate("JSON.parse(localStorage.pp_sessions_v1).at(-1)")
    assert result["schema"] == "v6"
    p.reload()
    expect(next_task).to_be_enabled()
    next_task.click()
    expect(next_task).to_be_disabled()
    p.locator("#obSkipBtn").click()
    p.locator("#obSkipBtn").click()
    expect(p.locator(".ob-card h2")).to_have_text("1 of 3 tasks saved")
    expect(p.locator(".ob-result small", has_text="Skipped")).to_have_count(2)
    expected = f"You spotted {result['hits']} of {result['hits'] + result['misses']}"
    expect(p.locator(".ob-card")).to_contain_text(expected)
    assert p.page_errors == []


def test_skip_every_task_has_no_score(desktop_page, base_url):
    p = desktop_page
    p.goto(base_url + "/onboarding")
    p.locator("#obConsentChk").check()
    p.locator("[data-ob-conf=low]").click()
    p.locator("[data-ob-habit=subs]").click()
    p.locator("#obStartBtn").click()
    for _ in range(3):
        p.locator("#obSkipBtn").click()
    expect(p.locator(".ob-card h2")).to_have_text("0 of 3 tasks saved")
    expect(p.locator(".ob-card")).to_contain_text("A detection rate is unavailable")
    assert p.evaluate("localStorage.getItem('pp_sessions_v1')") is None


@pytest.mark.parametrize("height", [420, 850])
def test_sidebar_stays_anchored_and_focusable(desktop_page, base_url, height):
    p = desktop_page
    p.set_viewport_size({"width": 1280, "height": height})
    p.add_init_script("localStorage.pp_nav='sidebar'")
    p.goto(base_url + "/catalog")
    close, reopen = p.locator("#sidebarToggleBtn"), p.locator("#sidebarOpenBtn")
    expect(close).to_be_visible()
    p.evaluate("window.scrollTo(0,500)")
    before = close.bounding_box()
    close.click()
    expect(reopen).to_be_focused()
    assert reopen.bounding_box() == before
    p.locator("#settingsBtn").click()
    expect(p.locator("#settingsClose")).to_be_focused()
    p.keyboard.press("Escape")
    expect(p.locator("#settingsBtn")).to_be_focused()
    assert reopen.bounding_box() == before
    reopen.click()
    expect(close).to_be_focused()
    assert close.bounding_box() == before
    for w in [1099, 1024, 961, 768, 640, 375, 320, 1100]:
        p.set_viewport_size({"width": w, "height": height})
        assert p.evaluate("""() => [...document.querySelectorAll('.masthead, nav.main a, .header-tools')]
          .every(e=>e.getBoundingClientRect().right <= innerWidth && e.scrollWidth <= e.clientWidth+1)"""), w
    assert p.page_errors == []


def test_phone_example_and_more_tools(mobile_page, base_url):
    p = mobile_page
    p.goto(base_url + "/")
    expect(p.locator("#exampleTotal")).to_have_text("₹600")
    p.locator("#exampleCover").uncheck()
    expect(p.locator("#exampleTotal")).to_have_text("₹540")
    assert p.evaluate("localStorage.getItem('pp_sessions_v1')") is None
    p.locator("#moreToolsBtn").click()
    expect(p.locator("#accountLink")).to_be_visible()
    p.keyboard.press("Escape")
    expect(p.locator("#accountLink")).to_be_hidden()
    expect(p.locator("#moreToolsBtn")).to_be_focused()
    assert p.page_errors == []


def test_catalogue_failure_is_recoverable_without_losing_practice(browser, base_url):
    p = browser.new_page(service_workers="block")
    try:
        url = "**/assets/catalogue/tactics.json"
        p.route(url, lambda route: route.fulfill(status=503, json={"offline": True}))
        p.goto(base_url + "/onboarding", wait_until="networkidle")
        p.locator("#obConsentChk").check()
        p.goto(base_url + "/catalog")
        expect(p.locator("#retryCatalogue")).to_be_visible()
        p.unroute(url)
        p.locator("#retryCatalogue").click()
        expect(p.locator(".mcard").first).to_be_visible()
        p.goto(base_url + "/onboarding")
        expect(p.locator("#obConsentChk")).to_be_checked()
    finally:
        p.close()


def test_wrapped_uses_recorded_ticks_and_only_scored_visitors(desktop_page, base_url):
    p = desktop_page
    p.goto(base_url + "/")
    p.evaluate("""() => {
      const run = {scenario:'flight', condition:'tactics', total:110, optimal:100,
        hits:2, misses:3, durationMs:1000, secondTicks:[{s:1, activeMs:430, frust:17}],
        telemetryExt:{activeDwellMs:430, hesitation:{longHesitationStalls:2}}};
      localStorage.pp_sessions_v1 = JSON.stringify([run, {...run,run:'study',hits:99},
        {...run,meta:{isTestRun:true},hits:77}, {scenario:'food',condition:'control'}]);
    }""")
    p.goto(base_url + "/wrapped")
    expect(p.locator("#wrappedSparkline tbody td")).to_have_text(["1", "43%", "17"])
    expect(p.locator(".detection-row")).to_have_count(1)
    expect(p.locator(".detection-row")).to_contain_text("2 spotted, 3 missed")
    expect(p.locator("#quietCostSlider")).to_have_attribute("data-avg-delta", "10")
    expect(p.locator(".frust-axis", has_text="Decision stalls")).to_contain_text("2")
    assert p.page_errors == []


def test_storefront_cannot_replace_offline_home(browser, base_url):
    ctx = browser.new_context()
    try:
        p = ctx.new_page()
        p.goto(base_url + "/")
        p.evaluate("navigator.serviceWorker.ready.then(() => true)")
        p.wait_for_function("!!navigator.serviceWorker.controller")
        p.goto(base_url + "/simulator/ticket.html?c=tactics")
        expect(p.locator("#start")).to_be_visible()
        p.wait_for_function("caches.match('/simulator/ticket.html').then(Boolean)")
        ctx.set_offline(True)
        p.goto(base_url + "/onboarding")
        expect(p.locator("#obConsentChk")).to_be_visible()
        assert p.locator("#start").count() == 0
    finally:
        ctx.close()


def test_launch_preference_and_lab_progress(desktop_page, base_url):
    p = desktop_page
    p.add_init_script("localStorage.setItem('pp_start_route','/lab')")
    p.goto(base_url + "/")
    expect(p.locator("#labDoneCount")).to_have_text("0 / 31 completed")
    expect(p.locator(".lab-exposure")).to_contain_text("Unscored")
    frame = p.locator("iframe.simframe").first
    frame_id = frame.element_handle().content_frame()
    frame_id.wait_for_selector("#start")
    frame_id.evaluate("""() => {
      localStorage.pp_sessions_v1 = JSON.stringify([
        {scenario:'flight',condition:'tactics',hits:2,misses:1},
        {scenario:'hotel',run:'participant'},
        {scenario:'food',meta:{isTestRun:true}}
      ]);
    }""")
    expect(p.locator("#labDoneCount")).to_have_text("1 / 31 completed")
    expect(p.locator(".lab-exposure")).to_contain_text("33%")
    expect(p.locator("#labList .row.is-done")).to_have_count(1)
    expect(p.locator("#labList .row.is-done")).to_have_attribute("data-sim", "flight")
    frame_id.evaluate("localStorage.removeItem('pp_sessions_v1')")
    expect(p.locator("#labDoneCount")).to_have_text("0 / 31 completed")
    expect(p.locator("#labList .row.is-done")).to_have_count(0)
    p.get_by_role("link", name="Home", exact=True).click()
    expect(p.locator("#exampleTotal")).to_be_visible()
    p.goto(base_url + "/onboarding")
    expect(p.locator("#obConsentChk")).to_be_visible()
    assert p.page_errors == []


@pytest.mark.parametrize("demo", ["seat_creep", "consent_maze", "ai_assistant", "streak_freeze"])
def test_standalone_demo_opens_from_lab_and_direct_link(mobile_page, base_url, demo):
    p = mobile_page
    p.set_viewport_size({"width": 320, "height": 740})
    for route in ("/lab?sim=" + demo, "/sim/" + demo):
        p.goto(base_url + route)
        frame = p.frame_locator("iframe.simframe").first
        expect(frame.locator("#btn-baseline")).to_be_visible()
        frame.locator("#btn-baseline").click()
        expect(frame.locator("#btn-baseline")).to_have_class("btn active")
        assert frame.locator("body").evaluate(
            "e => e.ownerDocument.documentElement.scrollWidth <= e.ownerDocument.documentElement.clientWidth"
        )
        expect(p.locator(".armToggle")).to_have_count(0)
        expect(p.locator("main")).to_contain_text("does not count towards scored checkouts")
        assert p.page_errors == []
