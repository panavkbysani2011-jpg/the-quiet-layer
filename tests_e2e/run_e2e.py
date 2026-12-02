#!/usr/bin/env python3
"""CLI entrypoint for The Quiet Layer E2E test suite."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

import pytest


TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent

PYTEST_VALUE_OPTS: frozenset[str] = frozenset(
    {
        "-k",
        "-m",
        "-c",
        "-o",
        "-p",
        "-W",
        "-n",
        "-r",
        "--tb",
        "--maxfail",
        "--rootdir",
        "--confcutdir",
        "--basetemp",
        "--junitxml",
        "--junit-xml",
        "--junit-prefix",
        "--capture",
        "--show-capture",
        "--color",
        "--code-highlight",
        "--durations",
        "--durations-min",
        "--ignore",
        "--ignore-glob",
        "--deselect",
        "--override-ini",
        "--import-mode",
        "--assert",
        "--pythonwarnings",
        "--log-level",
        "--log-format",
        "--log-date-format",
        "--log-cli-level",
        "--log-cli-format",
        "--log-cli-date-format",
        "--log-file",
        "--log-file-level",
        "--log-file-format",
        "--log-file-date-format",
        "--asyncio-mode",
        "--dist",
        "--tx",
    }
)


def _is_under_tests_dir(target: str) -> bool:
    file_part = target.split("::", 1)[0]
    if not file_part:
        return False
    try:
        resolved = Path(file_part).resolve()
    except OSError:
        return False
    return resolved == TESTS_DIR or TESTS_DIR in resolved.parents


def _analyze_remaining_args(
    remaining: list[str],
) -> tuple[list[str], bool, bool]:
    """Identify explicit pytest targets, -c config override, and -p conftest."""
    explicit_targets: list[str] = []
    has_config_flag = False
    has_conftest_plugin = False
    skip_next_opt: str | None = None
    after_double_dash = False

    for arg in remaining:
        if after_double_dash:
            if "::" in arg or Path(arg).exists():
                explicit_targets.append(arg)
            continue

        if skip_next_opt is not None:
            if skip_next_opt == "-p" and arg == "conftest":
                has_conftest_plugin = True
            skip_next_opt = None
            continue

        if arg == "--":
            after_double_dash = True
            continue

        if arg.startswith("-"):
            if arg == "-c" or arg.startswith("-c") or arg.startswith("--config-file"):
                has_config_flag = True
            if arg in ("-pconftest", "-p=conftest"):
                has_conftest_plugin = True
            if "=" not in arg and arg in PYTEST_VALUE_OPTS:
                skip_next_opt = arg
            continue

        if "::" in arg or Path(arg).exists():
            explicit_targets.append(arg)

    return explicit_targets, has_config_flag, has_conftest_plugin


def default_web_root(repo_root: Path = REPO_ROOT) -> Path:
    web_dir = repo_root / "web"
    if (web_dir / "index.html").is_file():
        return web_dir
    return repo_root


class JsonReportPlugin:
    """Native pytest plugin collecting test outcomes without external deps."""

    def __init__(self, web_root: Path) -> None:
        self.web_root = str(web_root)
        self.started_at = time.time()
        self.records: dict[str, dict] = {}
        self.exit_code = 0

    def pytest_runtest_logreport(self, report: pytest.TestReport) -> None:
        nodeid = report.nodeid
        entry = self.records.setdefault(
            nodeid,
            {
                "nodeid": nodeid,
                "outcome": "unknown",
                "duration_sec": 0.0,
                "phases": {},
                "message": "",
            },
        )
        entry["duration_sec"] = round(
            entry["duration_sec"] + float(getattr(report, "duration", 0.0)), 6
        )
        entry["phases"][report.when] = report.outcome

        if report.when == "setup":
            if report.failed:
                entry["outcome"] = "error"
                entry["message"] = getattr(report, "longreprtext", "") or ""
            elif report.skipped:
                entry["outcome"] = "skipped"
                entry["message"] = getattr(report, "longreprtext", "") or ""
        elif report.when == "call":
            if report.failed:
                entry["outcome"] = "failed"
                entry["message"] = getattr(report, "longreprtext", "") or ""
            elif report.skipped:
                entry["outcome"] = "skipped"
                entry["message"] = getattr(report, "longreprtext", "") or ""
            else:
                entry["outcome"] = "passed"
        elif report.when == "teardown":
            if report.failed:
                if entry["outcome"] in ("unknown", "passed"):
                    entry["outcome"] = "error"
                msg = getattr(report, "longreprtext", "") or ""
                if msg:
                    entry["message"] = (entry["message"] + "\n" + msg).strip()

    def pytest_sessionfinish(self, session: pytest.Session, exitstatus: int) -> None:
        self.exit_code = int(exitstatus)

    def build_summary(self) -> dict:
        tests = list(self.records.values())
        counts = {"passed": 0, "failed": 0, "skipped": 0, "error": 0, "unknown": 0}
        for item in tests:
            key = item["outcome"]
            counts[key] = counts.get(key, 0) + 1
        return {
            "total": len(tests),
            "passed": counts["passed"],
            "failed": counts["failed"],
            "skipped": counts["skipped"],
            "error": counts["error"],
            "duration_sec": round(time.time() - self.started_at, 6),
            "exit_code": self.exit_code,
            "web_root": self.web_root,
            "tests": tests,
        }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run The Quiet Layer opaque-box E2E test suite."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--self-test",
        action="store_true",
        help="Run foundational smoke checks (-m smoke).",
    )
    mode.add_argument(
        "--tier",
        type=int,
        choices=[1, 2, 3, 4],
        help="Run a specific test tier (-m tier{N}).",
    )
    parser.add_argument(
        "--web-root",
        type=Path,
        default=None,
        help="Root directory to serve over HTTP (defaults to <repo>/web if built).",
    )
    parser.add_argument(
        "--json-report",
        type=Path,
        default=None,
        help="Write structured JSON test summary to this path.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args, remaining = parser.parse_known_args(argv)

    web_root = (
        args.web_root.resolve()
        if args.web_root is not None
        else default_web_root().resolve()
    )
    os.environ["E2E_WEB_ROOT"] = str(web_root)

    explicit_targets, has_config_flag, has_conftest_plugin = _analyze_remaining_args(
        remaining
    )
    conftest_active = (
        not explicit_targets
        or has_conftest_plugin
        or any(_is_under_tests_dir(target) for target in explicit_targets)
    )

    pytest_args: list[str] = []
    if not has_config_flag:
        pytest_args.extend(["-c", str(TESTS_DIR / "pytest.ini")])
    if conftest_active:
        pytest_args.append(f"--web-root={web_root}")

    if args.self_test:
        pytest_args.extend(["-m", "smoke"])
    elif args.tier is not None:
        pytest_args.extend(["-m", f"tier{args.tier}"])

    pytest_args.extend(remaining)
    if not explicit_targets:
        pytest_args.append(str(TESTS_DIR))

    plugin = JsonReportPlugin(web_root=web_root)
    exit_code = pytest.main(pytest_args, plugins=[plugin])

    if args.json_report is not None:
        report_path = args.json_report
        report_path.parent.mkdir(parents=True, exist_ok=True)
        summary = plugin.build_summary()
        summary["exit_code"] = int(exit_code)
        report_path.write_text(
            json.dumps(summary, indent=2), encoding="utf-8"
        )

    return int(exit_code)


if __name__ == "__main__":
    sys.exit(main())
