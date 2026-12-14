"""Visitor run summaries require explicit, account-specific consent."""

from __future__ import annotations

import json

import pytest


def _send_completed_run(page):
    page.evaluate(
        """() => window.postMessage({
          type: "pp_complete",
          scenario: "flight",
          condition: "tactics",
          total: 5200
        }, window.location.origin)"""
    )


def _queue(page):
    return page.evaluate(
        """() => JSON.parse(localStorage.getItem("ql_sync_queue") || "[]")"""
    )


def _install_fake_firebase(page, auth_uid: str):
    page.add_init_script(
        f"""window.QL_FIREBASE = {{
          apiKey: "test-key", authDomain: "test.local", projectId: "test-project"
        }};
        window.__firebaseWrites = [];
        function testCollection(path) {{
          return {{
            doc: function (id) {{
              var docPath = path + "/" + String(id);
              return {{
                collection: function (name) {{ return testCollection(docPath + "/" + name); }},
                set: function (value) {{
                  window.__firebaseWrites.push({{path: docPath, value: value}});
                  return Promise.resolve();
                }}
              }};
            }}
          }};
        }}
        window.firebase = {{
          initializeApp: function () {{}},
          auth: function () {{
            return window.__testAuth = {{
              currentUser: {{uid: {json.dumps(auth_uid)}, email: "test@example.test"}},
              getRedirectResult: function () {{ return Promise.resolve(null); }},
              signOut: function () {{ return Promise.resolve(); }}
            }};
          }},
          firestore: function () {{ return {{collection: testCollection}}; }}
        }};"""
    )


@pytest.mark.tier1
def test_run_summary_sync_is_off_by_default_even_when_signed_in(desktop_page, base_url):
    desktop_page.add_init_script(
        """localStorage.setItem("quietlayer-account", JSON.stringify({
          uid: "account-a", email: "a@example.test"
        }));"""
    )
    desktop_page.goto(f"{base_url}/lab", wait_until="networkidle")

    _send_completed_run(desktop_page)

    assert _queue(desktop_page) == []
    desktop_page.goto(f"{base_url}/login", wait_until="networkidle")
    toggle = desktop_page.locator("#runSummarySyncChk")
    assert toggle.is_enabled()
    assert not toggle.is_checked()
    assert "Off. Run summaries stay on this device." in desktop_page.locator(
        "#runSummarySyncStatus"
    ).inner_text()


@pytest.mark.tier1
def test_opted_in_queue_is_account_tagged_and_preserves_legacy_items(desktop_page, base_url):
    existing_queue = [
        {"id": "legacy", "type": "session", "payload": {"scenario": "old"}, "ts": 1},
        {"id": "other-account", "accountUid": "account-b", "type": "session", "payload": {}, "ts": 2},
    ]
    desktop_page.add_init_script(
        f"""localStorage.setItem("quietlayer-account", JSON.stringify({{
          uid: "account-a", email: "a@example.test"
        }}));
        localStorage.setItem("pp_run_summary_sync_uid", JSON.stringify("account-a"));
        localStorage.setItem("ql_sync_queue", JSON.stringify({json.dumps(existing_queue)}));"""
    )
    desktop_page.goto(f"{base_url}/lab", wait_until="networkidle")

    _send_completed_run(desktop_page)

    queue = _queue(desktop_page)
    assert [item["id"] for item in queue[:2]] == ["legacy", "other-account"]
    new_item = queue[2]
    assert new_item["accountUid"] == "account-a"
    assert new_item["type"] == "session"
    assert new_item["payload"] == {
        "scenario": "flight",
        "condition": "tactics",
        "total": 5200,
    }


@pytest.mark.tier1
def test_another_accounts_opt_in_does_not_authorize_current_account(desktop_page, base_url):
    desktop_page.add_init_script(
        """localStorage.setItem("quietlayer-account", JSON.stringify({
          uid: "account-b", email: "b@example.test"
        }));
        localStorage.setItem("pp_run_summary_sync_uid", JSON.stringify("account-a"));"""
    )
    desktop_page.goto(f"{base_url}/lab", wait_until="networkidle")

    _send_completed_run(desktop_page)

    assert _queue(desktop_page) == []


@pytest.mark.tier1
def test_account_toggle_uploads_minimal_summary_after_opt_in(desktop_page, base_url):
    desktop_page.add_init_script(
        """localStorage.setItem("quietlayer-account", JSON.stringify({
          uid: "account-a", email: "a@example.test"
        }));"""
    )
    _install_fake_firebase(desktop_page, "account-a")
    desktop_page.goto(f"{base_url}/login", wait_until="networkidle")

    toggle = desktop_page.locator("#runSummarySyncChk")
    assert toggle.is_enabled()
    assert not toggle.is_checked()
    toggle.check()
    desktop_page.wait_for_function(
        """() => JSON.parse(localStorage.getItem("pp_run_summary_sync_uid") || "null") === "account-a" """
    )

    _send_completed_run(desktop_page)
    desktop_page.wait_for_function("() => window.__firebaseWrites.length === 1")

    write = desktop_page.evaluate("() => window.__firebaseWrites[0]")
    assert write["path"].startswith("users/account-a/sync_events/")
    assert set(write["value"]) == {"type", "payload", "ts"}
    assert write["value"]["payload"] == {
        "scenario": "flight",
        "condition": "tactics",
        "total": 5200,
    }

    toggle.uncheck()
    desktop_page.wait_for_function(
        """() => JSON.parse(localStorage.getItem("pp_run_summary_sync_uid") || "null") === "" """
    )
    _send_completed_run(desktop_page)
    assert len(desktop_page.evaluate("() => window.__firebaseWrites")) == 1
    assert _queue(desktop_page) == []


@pytest.mark.tier1
def test_queue_for_different_authenticated_user_stays_local(desktop_page, base_url):
    desktop_page.add_init_script(
        """localStorage.setItem("quietlayer-account", JSON.stringify({
          uid: "account-a", email: "a@example.test"
        }));
        localStorage.setItem("pp_run_summary_sync_uid", JSON.stringify("account-a"));
        localStorage.setItem("ql_sync_queue", JSON.stringify([{
          id: "queued-for-a", accountUid: "account-a", type: "session",
          payload: {scenario: "old", condition: "tactics", total: 1}, ts: 1
        }]));"""
    )
    _install_fake_firebase(desktop_page, "account-b")
    desktop_page.goto(f"{base_url}/lab", wait_until="networkidle")

    _send_completed_run(desktop_page)

    assert desktop_page.evaluate("() => window.__firebaseWrites") == []
    assert [item["accountUid"] for item in _queue(desktop_page)] == [
        "account-a",
        "account-a",
    ]
