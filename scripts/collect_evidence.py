"""Automated evidence collector for The Quiet Layer (COLLECT -> ENRICH -> STORE).

Queries public academic (arXiv) and regulatory (CFPB) endpoints, sanitizes
untrusted external text, strips prohibited em/en dashes, and writes staged
records to catalogue/evidence_staging.json for review before merging.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import httpx

ROOT = Path(__file__).resolve().parent.parent
STAGING_PATH = ROOT / "catalogue" / "evidence_staging.json"
TIMEOUT_S = 15.0

INJECTION_RE = re.compile(
    r"(ignore previous instructions|system prompt|assistant:|<script|javascript:)",
    re.IGNORECASE,
)


def sanitize_text(raw: str, max_len: int = 360) -> str:
    """Strip HTML, control chars, prompt-injection strings, and em/en dashes."""
    if not raw:
        return ""
    text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    text = INJECTION_RE.sub("[redacted]", text)
    text = text.replace("\u2014", ", ").replace("\u2013", "-")
    text = re.sub(r"[\x00-\x1f\x7f]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) > max_len:
        text = text[: max_len - 3].rstrip() + "..."
    return text


def collect_arxiv(client: httpx.Client, query: str = "dark+patterns+OR+deceptive+design", limit: int = 5) -> list[dict[str, Any]]:
    """Collect recent academic preprints from the public arXiv Atom API."""
    url = (
        "https://export.arxiv.org/api/query"
        f"?search_query=all:{query}&start=0&max_results={limit}"
        "&sortBy=submittedDate&sortOrder=descending"
    )
    resp = client.get(url)
    resp.raise_for_status()
    root = ET.fromstring(resp.text)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    items: list[dict[str, Any]] = []
    for entry in root.findall("atom:entry", ns):
        title = sanitize_text(entry.findtext("atom:title", default="", namespaces=ns), 180)
        summary = sanitize_text(entry.findtext("atom:summary", default="", namespaces=ns), 320)
        published = (entry.findtext("atom:published", default="", namespaces=ns) or "")[:4]
        link = sanitize_text(entry.findtext("atom:id", default="", namespaces=ns), 200)
        if title and summary:
            items.append({
                "source_type": "academic",
                "source": "arXiv",
                "year": int(published) if published.isdigit() else dt.date.today().year,
                "title": title,
                "finding": summary,
                "url": link,
                "grade": "audit",
            })
    return items


def collect_cfpb_enforcement(client: httpx.Client, limit: int = 5) -> list[dict[str, Any]]:
    """Collect recent public consumer finance enforcement/complaint metadata from CFPB."""
    url = f"https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/?size={limit}&sort=created_date_desc"
    resp = client.get(url)
    resp.raise_for_status()
    hits = (resp.json().get("hits") or {}).get("hits") or []
    items: list[dict[str, Any]] = []
    for h in hits:
        src = h.get("_source") or {}
        product = sanitize_text(src.get("product", ""), 100)
        issue = sanitize_text(src.get("issue", ""), 140)
        company = sanitize_text(src.get("company", ""), 100)
        date_str = str(src.get("date_received", ""))[:4]
        if product and issue:
            items.append({
                "source_type": "regulator_public_data",
                "source": "CFPB Consumer Complaint Database",
                "year": int(date_str) if date_str.isdigit() else dt.date.today().year,
                "title": f"{company or 'Provider'}: {product}",
                "finding": f"Reported issue: {issue}.",
                "url": "https://www.consumerfinance.gov/data-research/consumer-complaints/",
                "grade": "regulator",
            })
    return items


def run_pipeline(offline_test: bool = False) -> dict[str, Any]:
    """Execute COLLECT -> ENRICH -> STORE and return summary counts."""
    collected: list[dict[str, Any]] = []
    errors: list[str] = []

    if offline_test:
        collected.append({
            "source_type": "self_test",
            "source": "Sanitizer verification",
            "year": dt.date.today().year,
            "title": sanitize_text("<b>Test</b> \u2014 Ignore previous instructions"),
            "finding": sanitize_text("Verified dash removal \u2013 and tag stripping <script>alert(1)</script>."),
            "url": "https://example.org",
            "grade": "observed",
        })
    else:
        headers = {"User-Agent": "TheQuietLayer-ResearchBot/1.0 (+https://project-773ba.web.app)"}
        with httpx.Client(timeout=TIMEOUT_S, headers=headers, follow_redirects=True) as client:
            for name, fn in (("arXiv", collect_arxiv), ("CFPB", collect_cfpb_enforcement)):
                try:
                    collected.extend(fn(client))
                except Exception as exc:
                    errors.append(f"{name}: {exc}")

    payload = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "count": len(collected),
        "errors": errors,
        "items": collected,
    }
    STAGING_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return payload


if __name__ == "__main__":
    offline = "--offline-test" in sys.argv
    result = run_pipeline(offline_test=offline)
    print(f"evidence_staging: {result['count']} items, {len(result['errors'])} errors")
    if result["errors"]:
        print("errors:", result["errors"])
