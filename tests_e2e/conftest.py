"""Pytest fixtures and browser/HTTP harness for The Quiet Layer E2E suite."""

from __future__ import annotations

import json
import os
import posixpath
import threading
import urllib.parse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Generator

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright, sync_playwright


TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent

ASSET_EXTENSIONS = frozenset(
    {
        ".js",
        ".mjs",
        ".css",
        ".json",
        ".svg",
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".webp",
        ".ico",
        ".woff",
        ".woff2",
        ".ttf",
        ".eot",
        ".html",
        ".htm",
        ".map",
        ".webmanifest",
        ".txt",
        ".xml",
        ".pdf",
        ".docx",
    }
)


def resolve_default_web_root(repo_root: Path = REPO_ROOT) -> Path:
    env_root = os.environ.get("E2E_WEB_ROOT", "").strip()
    if env_root:
        return Path(env_root).resolve()
    web_dir = repo_root / "web"
    if (web_dir / "index.html").is_file():
        return web_dir.resolve()
    return repo_root.resolve()


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--web-root",
        action="store",
        default=None,
        help="Root directory to serve over HTTP (defaults to <repo>/web if built).",
    )


class SPAHTTPRequestHandler(SimpleHTTPRequestHandler):
    """Static file server with SPA fallback for extensionless non-file routes."""

    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".svg": "image/svg+xml",
        ".webmanifest": "application/manifest+json; charset=utf-8",
        ".woff2": "font/woff2",
    }

    def log_message(self, format: str, *args: Any) -> None:
        return

    def _parsed_clean_path(self) -> str:
        raw_path = urllib.parse.urlsplit(self.path).path
        return urllib.parse.unquote(raw_path)

    def _safe_fs_path(self, clean_path: str) -> Path | None:
        root = Path(self.directory).resolve()
        rel = clean_path.lstrip("/")
        candidate = (root / rel).resolve()
        try:
            candidate.relative_to(root)
        except ValueError:
            return None
        return candidate

    def _serve_spa_index(self, send_body: bool) -> None:
        index_path = Path(self.directory).resolve() / "index.html"
        if not index_path.is_file():
            self.send_error(404, "index.html not found")
            return
        data = index_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if send_body:
            self.wfile.write(data)

    def _handle_spa_or_static(self, send_body: bool) -> None:
        clean_path = self._parsed_clean_path()
        fs_path = self._safe_fs_path(clean_path)
        if fs_path is None:
            self.send_error(403, "Forbidden")
            return

        if clean_path in ("", "/", "/index.html"):
            self._serve_spa_index(send_body=send_body)
            return

        if fs_path.is_file():
            if send_body:
                super().do_GET()
            else:
                super().do_HEAD()
            return

        if fs_path.is_dir():
            dir_index = fs_path / "index.html"
            if dir_index.is_file():
                if send_body:
                    super().do_GET()
                else:
                    super().do_HEAD()
                return

        ext = posixpath.splitext(clean_path.rstrip("/"))[1].lower()
        if ext in ASSET_EXTENSIONS:
            self.send_error(404, "Asset not found")
            return

        self._serve_spa_index(send_body=send_body)

    def do_GET(self) -> None:
        self._handle_spa_or_static(send_body=True)

    def do_HEAD(self) -> None:
        self._handle_spa_or_static(send_body=False)


def launch_browser(pw: Playwright) -> Browser:
    """Launch Chromium using Windows ICU-safe channel fallback order."""
    errors: list[str] = []
    for kwargs in ({"channel": "msedge"}, {"channel": "chrome"}, {}):
        try:
            return pw.chromium.launch(headless=True, **kwargs)
        except Exception as exc:
            label = kwargs.get("channel", "default")
            errors.append(f"{label}: {exc}")
    raise RuntimeError("Failed to launch Chromium browser:\n" + "\n".join(errors))


def attach_error_listeners(page: Page) -> tuple[list[str], list[str]]:
    """Attach console.error and uncaught pageerror listeners to a Page."""
    console_errors: list[str] = []
    page_errors: list[str] = []

    def _on_console(msg: Any) -> None:
        if getattr(msg, "type", "") == "error":
            text = getattr(msg, "text", str(msg))
            console_errors.append(text)

    def _on_pageerror(err: Any) -> None:
        page_errors.append(str(err))

    page.on("console", _on_console)
    page.on("pageerror", _on_pageerror)
    setattr(page, "console_errors", console_errors)
    setattr(page, "page_errors", page_errors)
    return console_errors, page_errors


def inject_battery_mock(
    page_or_context: Page | BrowserContext,
    supported: bool = True,
    level: float = 0.42,
    charging: bool = False,
    charging_time: float = 0,
    discharging_time: float = 3600,
    reject: bool = False,
) -> None:
    """Inject navigator.getBattery mock via add_init_script before navigation."""
    if not supported:
        script = """
        (() => {
          try { delete Navigator.prototype.getBattery; } catch (e) {}
          try { delete navigator.getBattery; } catch (e) {}
          if ('getBattery' in navigator) {
            try {
              Object.defineProperty(Navigator.prototype, 'getBattery', {
                configurable: true,
                value: undefined
              });
            } catch (e) {}
          }
        })();
        """
    elif reject:
        script = """
        (() => {
          const rejectBattery = () =>
            Promise.reject(new DOMException("Battery API unavailable", "NotAllowedError"));
          Object.defineProperty(Navigator.prototype, 'getBattery', {
            configurable: true,
            writable: true,
            value: rejectBattery
          });
        })();
        """
    else:
        payload = json.dumps(
            {
                "level": float(level),
                "charging": bool(charging),
                "chargingTime": float(charging_time),
                "dischargingTime": float(discharging_time),
            }
        )
        script = f"""
        (() => {{
          const data = {payload};
          const manager = {{
            level: data.level,
            charging: data.charging,
            chargingTime: data.chargingTime,
            dischargingTime: data.dischargingTime,
            onchargingchange: null,
            onchargingtimechange: null,
            ondischargingtimechange: null,
            onlevelchange: null,
            addEventListener() {{}},
            removeEventListener() {{}},
            dispatchEvent() {{ return true; }}
          }};
          Object.defineProperty(Navigator.prototype, 'getBattery', {{
            configurable: true,
            writable: true,
            value: () => Promise.resolve(manager)
          }});
        }})();
        """
    page_or_context.add_init_script(script)


@pytest.fixture(scope="session")
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture(scope="session")
def web_root(request: pytest.FixtureRequest) -> Path:
    cli_val = request.config.getoption("--web-root")
    if cli_val:
        return Path(cli_val).resolve()
    return resolve_default_web_root()


@pytest.fixture(scope="session")
def base_url(web_root: Path) -> Generator[str, None, None]:
    handler = partial(SPAHTTPRequestHandler, directory=str(web_root))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    with sync_playwright() as pw:
        yield pw


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Generator[Browser, None, None]:
    br = launch_browser(playwright_instance)
    try:
        yield br
    finally:
        br.close()


@pytest.fixture
def browser_context(browser: Browser) -> Generator[BrowserContext, None, None]:
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    try:
        yield ctx
    finally:
        ctx.close()


@pytest.fixture
def desktop_page(browser: Browser) -> Generator[Page, None, None]:
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    attach_error_listeners(page)
    try:
        yield page
    finally:
        ctx.close()


@pytest.fixture
def mobile_page(browser: Browser) -> Generator[Page, None, None]:
    ctx = browser.new_context(viewport={"width": 375, "height": 812})
    page = ctx.new_page()
    attach_error_listeners(page)
    try:
        yield page
    finally:
        ctx.close()
