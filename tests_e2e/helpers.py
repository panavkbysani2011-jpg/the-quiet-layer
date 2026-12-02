"""Shared opaque-box validation helpers for The Quiet Layer E2E suite."""

from __future__ import annotations

import math
import re
import statistics
import sys
import tempfile
from pathlib import Path
from typing import Any

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph


FORBIDDEN_EM_DASH = chr(0x2014)
FORBIDDEN_EN_DASH = chr(0x2013)
FORBIDDEN_DASHES_RE = re.compile(f"[{FORBIDDEN_EM_DASH}{FORBIDDEN_EN_DASH}]")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")

NAMED_COLORS: dict[str, tuple[int, int, int, float]] = {
    "transparent": (0, 0, 0, 0.0),
    "black": (0, 0, 0, 1.0),
    "white": (255, 255, 255, 1.0),
}

US_SPELLINGS: tuple[str, ...] = (
    "behavior",
    "behaviors",
    "behavioral",
    "behaviorally",
    "color",
    "colors",
    "colored",
    "coloring",
    "favor",
    "favors",
    "favored",
    "favorable",
    "favorably",
    "favorite",
    "favorites",
    "honor",
    "honors",
    "honored",
    "honorable",
    "labor",
    "labors",
    "labored",
    "neighbor",
    "neighbors",
    "neighborhood",
    "humor",
    "rumor",
    "canceled",
    "canceling",
    "traveler",
    "travelers",
    "traveling",
    "traveled",
    "labeled",
    "labeling",
    "modeled",
    "modeling",
    "jewelry",
    "catalog",
    "catalogs",
    "analyze",
    "analyzes",
    "analyzed",
    "analyzing",
    "optimize",
    "optimizes",
    "optimized",
    "optimizing",
    "optimization",
    "personalize",
    "personalizes",
    "personalized",
    "personalizing",
    "personalization",
    "prioritize",
    "prioritizes",
    "prioritized",
    "prioritizing",
    "emphasize",
    "emphasizes",
    "emphasized",
    "emphasizing",
    "standardize",
    "standardized",
    "utilize",
    "utilizes",
    "utilized",
    "utilizing",
    "minimize",
    "minimizes",
    "minimized",
    "minimizing",
    "maximize",
    "maximizes",
    "maximized",
    "maximizing",
    "defense",
    "offense",
    "pretense",
    "center",
    "centers",
    "centered",
    "centering",
)

US_SPELLING_RE = re.compile(
    r"\b(" + "|".join(sorted(US_SPELLINGS, key=len, reverse=True)) + r")\b",
    re.IGNORECASE,
)

PROPER_NOUN_EXEMPTIONS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bU\.?S\.?\s+Department\s+of\s+Labor\b", re.I),
    re.compile(r"\bCenter\s+for\s+[A-Z][A-Za-z&,\s]+"),
    re.compile(r"\bConsumer\s+Reports\s+National\s+Research\s+Center\b", re.I),
    re.compile(r"\bPew\s+Research\s+Center\b", re.I),
    re.compile(r"\bEuropean\s+Consumer\s+Organi[sz]ation\b", re.I),
    re.compile(r"\bAd\s+Age\b", re.I),
)

DARK_PATTERN_RE = re.compile(r"\bdark\s+patterns?\b", re.I)

_CLAUSE_BRIDGE = (
    r"(?:(?!"
    r",\s*(?:and|but|so)\b|"
    r"\b(?:because|since|although|though|while|whereas)\b|"
    r"[;]"
    r").){0,90}?"
)

STATUTORY_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"Consumer\s+Protection\s*\(\s*Dark\s+Patterns\s*\)\s*Guidelines", re.I),
    re.compile(r"Guidelines\s+for\s+Prevention\s+and\s+Regulation\s+of\s+Dark\s+Patterns", re.I),
    re.compile(r"Dark\s+Patterns\s+Guidelines\s*,?\s*2023", re.I),
    re.compile(rf"\bCCPA\b{_CLAUSE_BRIDGE}\bdark\s+patterns?\b", re.I | re.S),
    re.compile(
        rf"\bdark\s+patterns?\b{_CLAUSE_BRIDGE}\b(?:CCPA|13\s+notified|statutory|gazette|notification)\b",
        re.I | re.S,
    ),
    re.compile(
        rf"\b(?:DETOUR\s+Act|Digital\s+Services\s+Act|EU\s+DSA)\b{_CLAUSE_BRIDGE}\bdark\s+patterns?\b",
        re.I | re.S,
    ),
)

_CITATION_SOURCES = (
    r"(?:Brignull|Mathur|Datum\s+Intelligence|MediaNama|FTC\s+v\.?\s+Amazon|darkpatterns\.org|Deceptive\s+Design)"
)
_ASCII_SQ_CH = r"(?:(?!(?<!\w)'|'(?!\w))[^\n])"
_CURLY_SQ_CH = r"(?:(?!(?<!\w)\u2018|\u2019(?!\w))[^\n])"
_QUOTED_DARK_PATTERN = (
    r"(?:"
    rf'"[^"\n]{{0,80}}\bdark\s+patterns?\b[^"\n]{{0,80}}"'
    rf"|\u201c[^\u201c\u201d\n]{{0,80}}\bdark\s+patterns?\b[^\u201c\u201d\n]{{0,80}}\u201d"
    rf"|(?<!\w)'{_ASCII_SQ_CH}{{0,80}}\bdark\s+patterns?\b{_ASCII_SQ_CH}{{0,80}}'(?!\w)"
    rf"|(?<!\w)\u2018{_CURLY_SQ_CH}{{0,80}}\bdark\s+patterns?\b{_CURLY_SQ_CH}{{0,80}}\u2019(?!\w)"
    r")"
)
_ATTRIBUTION_AFTER_DP = (
    r"(?:"
    r"\s*[([]\s*"
    r"|,\s*(?!(?:and|but|so|or|yet|for|nor|because|since|although|though|while|whereas|when|if)\b)"
    r"|\s+(?:(?:coined|defined|named|described|documented|studied|identified|catalogued|cited|noted|reported)\s+)?(?:per|in|by|from)\b"
    r")"
)
CITATION_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"Dark\s+Patterns\s+in\s+India['\u2019]s\s+Online\s+Marketplaces", re.I),
    re.compile(r"Dark\s+Patterns\s+Cloud\s+India['\u2019]s\s+Festive\s+Sales", re.I),
    re.compile(_QUOTED_DARK_PATTERN, re.I),
    re.compile(rf"\b{_CITATION_SOURCES}\b{_CLAUSE_BRIDGE}\bdark\s+patterns?\b", re.I | re.S),
    re.compile(
        rf"\bdark\s+patterns?\b{_ATTRIBUTION_AFTER_DP}{_CLAUSE_BRIDGE}\b{_CITATION_SOURCES}\b",
        re.I | re.S,
    ),
)

FORBIDDEN_PII_KEYS: frozenset[str] = frozenset(
    {
        "email",
        "mail",
        "e_mail",
        "ip",
        "ipv4",
        "ipv6",
        "ipaddress",
        "ip_address",
        "useragent",
        "user_agent",
        "rawuseragent",
        "raw_user_agent",
        "ua",
        "name",
        "username",
        "user_name",
        "firstname",
        "first_name",
        "lastname",
        "last_name",
        "fullname",
        "full_name",
        "phone",
        "phonenumber",
        "phone_number",
        "mobile",
        "address",
        "street",
        "city",
        "postalcode",
        "postal_code",
        "zip",
        "zipcode",
        "uid",
        "userid",
        "user_id",
        "cookie",
        "cookies",
        "password",
        "passwd",
        "secret",
        "authtoken",
        "auth_token",
        "sessiontoken",
        "session_token",
        "accesstoken",
        "access_token",
        "refreshtoken",
        "refresh_token",
        "apikey",
        "api_key",
        "bearer",
        "lat",
        "lng",
        "latitude",
        "longitude",
        "geolocation",
        "geo_location",
        "fingerprint",
        "deviceid",
        "device_id",
        "imei",
        "ssn",
        "aadhaar",
        "pan",
    }
)

FORBIDDEN_PII_KEY_TOKENS: frozenset[str] = frozenset(
    {
        "email",
        "mail",
        "ip",
        "ipv",
        "ipaddress",
        "useragent",
        "ua",
        "phone",
        "mobile",
        "address",
        "street",
        "city",
        "postalcode",
        "zip",
        "uid",
        "userid",
        "cookie",
        "cookies",
        "password",
        "passwd",
        "secret",
        "authtoken",
        "sessiontoken",
        "accesstoken",
        "refreshtoken",
        "apikey",
        "bearer",
        "username",
        "lat",
        "lng",
        "geolocation",
        "latitude",
        "longitude",
        "fingerprint",
        "deviceid",
        "imei",
        "ssn",
        "aadhaar",
        "pan",
        "firstname",
        "lastname",
        "fullname",
    }
)

EMAIL_VALUE_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
IPV4_VALUE_RE = re.compile(
    r"\b(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\b"
)
RAW_UA_VALUE_RE = re.compile(
    r"(?:Mozilla/5\.0|AppleWebKit/\d|Chrome/\d+|Safari/\d+|Edg/\d+|Firefox/\d+)"
)
PHONE_VALUE_RE = re.compile(
    r"(?:\+\d{1,3}[\s-]?\(?\d{2,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4}|\(\d{3}\)\s*\d{3}[\s.-]\d{4})\b"
)

VALID_BATTERY_BUCKETS: frozenset[str | None] = frozenset(
    {None, "0-20", "21-50", "51-80", "81-100"}
)
VALID_VIEWPORT_BUCKETS: frozenset[str] = frozenset({"mobile", "tablet", "desktop"})
VALID_ADAPTIVE_MODES: frozenset[str] = frozenset({"adaptive", "control"})

BANNED_AI_WORDS: tuple[str, ...] = (
    "delve", "tapestry", "landscape", "leverage", "moreover", "furthermore",
    "realm", "navigate the", "foster", "robust", "seamless", "multifaceted",
    "testament to", "pivotal", "comprehensive", "streamline", "underscore",
    "paramount", "myriad", "plethora", "harness", "unlock", "elevate",
    "game changer", "deep dive", "cutting edge", "state of the art",
    "it is important to note", "it is worth noting", "in today's",
    "ever evolving", "fast paced", "in conclusion", "in summary",
    "first and foremost", "that being said", "a wide range of",
    "when it comes to", "the world of", "crucial", "vital", "showcase",
    "embark", "journey of", "transformative", "holistic", "synergy",
    "resonate", "vibrant", "intricate", "nuanced", "profound", "pave the way",
)

STRAND_HEADINGS: tuple[str, ...] = ("Ai", "Aii", "Aiii", "Bi", "Bii", "Ci", "Cii")


def parse_css_color(value: str) -> tuple[int, int, int, float]:
    """Parse hex, rgb(), rgba(), or basic named CSS color into (r, g, b, alpha)."""
    s = value.strip().lower()
    if s in NAMED_COLORS:
        return NAMED_COLORS[s]

    if s.startswith("#"):
        hx = s[1:]
        if len(hx) == 3:
            r = int(hx[0] * 2, 16)
            g = int(hx[1] * 2, 16)
            b = int(hx[2] * 2, 16)
            return (r, g, b, 1.0)
        if len(hx) == 4:
            r = int(hx[0] * 2, 16)
            g = int(hx[1] * 2, 16)
            b = int(hx[2] * 2, 16)
            a = int(hx[3] * 2, 16) / 255.0
            return (r, g, b, a)
        if len(hx) == 6:
            return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16), 1.0)
        if len(hx) == 8:
            return (
                int(hx[0:2], 16),
                int(hx[2:4], 16),
                int(hx[4:6], 16),
                int(hx[6:8], 16) / 255.0,
            )
        raise ValueError(f"Unsupported hex color: {value!r}")

    m = re.match(r"^rgba?\((.+)\)$", s)
    if m:
        inner = m.group(1).strip()
        if "/" in inner:
            rgb_part, alpha_part = [p.strip() for p in inner.split("/", 1)]
            parts = [p for p in re.split(r"[\s,]+", rgb_part) if p]
            a_str = alpha_part
        else:
            parts = [p.strip() for p in re.split(r"[\s,]+", inner) if p]
            a_str = parts[3] if len(parts) == 4 else "1"
        if len(parts) < 3:
            raise ValueError(f"Invalid rgb/rgba color: {value!r}")
        r = int(round(float(parts[0])))
        g = int(round(float(parts[1])))
        b = int(round(float(parts[2])))
        if a_str.endswith("%"):
            alpha = float(a_str[:-1]) / 100.0
        else:
            alpha = float(a_str)
        return (
            max(0, min(255, r)),
            max(0, min(255, g)),
            max(0, min(255, b)),
            max(0.0, min(1.0, alpha)),
        )

    raise ValueError(f"Unsupported CSS color: {value!r}")


def _to_rgba_tuple(
    color: str | tuple[int, int, int] | tuple[int, int, int, float],
) -> tuple[int, int, int, float]:
    if isinstance(color, str):
        return parse_css_color(color)
    if len(color) == 3:
        return (int(color[0]), int(color[1]), int(color[2]), 1.0)
    if len(color) == 4:
        return (int(color[0]), int(color[1]), int(color[2]), float(color[3]))
    raise ValueError(f"Invalid color tuple: {color!r}")


def composite_rgba(
    fg: str | tuple[int, int, int] | tuple[int, int, int, float],
    bg: str | tuple[int, int, int] | tuple[int, int, int, float],
) -> tuple[int, int, int]:
    """Composite foreground RGBA over opaque background RGB."""
    fr, fg_c, fb, fa = _to_rgba_tuple(fg)
    br, bg_c, bb, _ = _to_rgba_tuple(bg)
    r = round(fr * fa + br * (1.0 - fa))
    g = round(fg_c * fa + bg_c * (1.0 - fa))
    b = round(fb * fa + bb * (1.0 - fa))
    return (max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)))


def relative_luminance(
    rgb: str | tuple[int, int, int] | tuple[int, int, int, float],
) -> float:
    """Compute WCAG 2.1 relative luminance for an sRGB color."""
    r, g, b, _ = _to_rgba_tuple(rgb)

    def _chan(v: int) -> float:
        c = v / 255.0
        if c <= 0.04045:
            return c / 12.92
        return math.pow((c + 0.055) / 1.055, 2.4)

    return 0.2126 * _chan(r) + 0.7152 * _chan(g) + 0.0722 * _chan(b)


def contrast_ratio(
    fg: str | tuple[int, int, int] | tuple[int, int, int, float],
    bg: str | tuple[int, int, int] | tuple[int, int, int, float],
) -> float:
    """Compute WCAG 2.1 contrast ratio between fg and bg (alpha-compositing fg over bg)."""
    bg_rgba = _to_rgba_tuple(bg)
    fg_rgba = _to_rgba_tuple(fg)
    bg_rgb = (bg_rgba[0], bg_rgba[1], bg_rgba[2])
    if fg_rgba[3] < 1.0:
        fg_rgb = composite_rgba(fg_rgba, bg_rgb)
    else:
        fg_rgb = (fg_rgba[0], fg_rgba[1], fg_rgba[2])

    l1 = relative_luminance(fg_rgb)
    l2 = relative_luminance(bg_rgb)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def audit_wcag_contrast(page: Any) -> list[dict[str, Any]]:
    """Inspect live DOM text elements for WCAG 2.1 T66 contrast compliance."""
    js = r"""
    () => {
      function parseCol(str) {
        if (!str || str === 'transparent') return [0, 0, 0, 0];
        const m = str.match(/rgba?\(([^)]+)\)/i);
        if (!m) return null;
        const parts = m[1].trim().split(/[\s,/]+/).filter(Boolean).map(Number);
        if (parts.length < 3) return null;
        return [parts[0], parts[1], parts[2], parts.length >= 4 ? parts[3] : 1];
      }
      function blend(fg, bg) {
        const a = fg[3];
        return [
          Math.round(fg[0] * a + bg[0] * (1 - a)),
          Math.round(fg[1] * a + bg[1] * (1 - a)),
          Math.round(fg[2] * a + bg[2] * (1 - a)),
          1
        ];
      }
      function relLum(rgb) {
        const f = v => {
          const c = v / 255;
          return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
        };
        return 0.2126 * f(rgb[0]) + 0.7152 * f(rgb[1]) + 0.0722 * f(rgb[2]);
      }
      function ratio(fg, bg) {
        const l1 = relLum(fg), l2 = relLum(bg);
        return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
      }
      function resolveVarColor(varName) {
        const val = getComputedStyle(document.documentElement).getPropertyValue(varName).trim();
        if (!val) return null;
        const probe = document.createElement('span');
        probe.style.color = val;
        probe.style.display = 'none';
        document.body.appendChild(probe);
        const computed = getComputedStyle(probe).color;
        probe.remove();
        return parseCol(computed);
      }
      function isVisible(el) {
        const st = getComputedStyle(el);
        if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) {
          return false;
        }
        const rect = el.getBoundingClientRect();
        return rect.width > 0 && rect.height > 0;
      }
      function effectiveBg(el) {
        const chain = [];
        let cur = el;
        while (cur && cur.nodeType === 1) {
          chain.unshift(cur);
          cur = cur.parentElement;
        }
        let bg = [255, 255, 255, 1];
        for (const node of chain) {
          const c = parseCol(getComputedStyle(node).backgroundColor);
          if (c && c[3] > 0) {
            bg = c[3] >= 0.999 ? [c[0], c[1], c[2], 1] : blend(c, bg);
          }
        }
        return bg;
      }
      function selectorOf(el) {
        const tag = el.tagName.toLowerCase();
        const id = el.id ? '#' + el.id : '';
        const cls = typeof el.className === 'string' && el.className.trim()
          ? '.' + el.className.trim().split(/\s+/).slice(0, 3).join('.')
          : '';
        return tag + id + cls;
      }

      const mutedRgb = resolveVarColor('--muted');
      const violations = [];
      const all = document.body ? document.body.querySelectorAll('*') : [];
      for (const el of all) {
        const tag = el.tagName.toLowerCase();
        if (['script', 'style', 'noscript', 'svg', 'path', 'iframe'].includes(tag)) continue;
        if (!isVisible(el)) continue;
        let hasDirectText = false;
        for (const n of el.childNodes) {
          if (n.nodeType === 3 && n.textContent.trim().length > 0) {
            hasDirectText = true;
            break;
          }
        }
        if (!hasDirectText) continue;

        const st = getComputedStyle(el);
        const fgRaw = parseCol(st.color);
        if (!fgRaw || fgRaw[3] === 0) continue;
        const bg = effectiveBg(el);
        const fg = fgRaw[3] < 0.999 ? blend(fgRaw, bg) : fgRaw;

        const fs = parseFloat(st.fontSize) || 16;
        const fw = parseInt(st.fontWeight, 10) || 400;
        const isLarge = fs >= 24.0 || (fs >= 18.66 && fw >= 700);
        const isMuted = mutedRgb
          ? (Math.abs(fgRaw[0] - mutedRgb[0]) <= 1 &&
             Math.abs(fgRaw[1] - mutedRgb[1]) <= 1 &&
             Math.abs(fgRaw[2] - mutedRgb[2]) <= 1)
          : false;
        const required = (isLarge || isMuted) ? 3.0 : 4.5;
        const r = ratio(fg, bg);
        if (r + 1e-6 < required) {
          violations.push({
            selector: selectorOf(el),
            text: (el.innerText || '').trim().slice(0, 60),
            fg: st.color,
            bg: `rgb(${bg[0]}, ${bg[1]}, ${bg[2]})`,
            ratio: Math.round(r * 100) / 100,
            required,
            fontSize: fs,
            fontWeight: fw,
            isMuted
          });
        }
      }
      return violations;
    }
    """
    return page.evaluate(js)


def audit_muted_font_sizes(page: Any, min_px: float = 13.0) -> list[dict[str, Any]]:
    """Audit visible muted-color text elements against T69 (>= 13px floor)."""
    js = r"""
    (minPx) => {
      function parseCol(str) {
        if (!str) return null;
        const m = str.match(/rgba?\(([^)]+)\)/i);
        if (!m) return null;
        const parts = m[1].trim().split(/[\s,/]+/).filter(Boolean).map(Number);
        return parts.length >= 3 ? [parts[0], parts[1], parts[2]] : null;
      }
      function resolveVarColor(varName) {
        const val = getComputedStyle(document.documentElement).getPropertyValue(varName).trim();
        if (!val) return null;
        const probe = document.createElement('span');
        probe.style.color = val;
        probe.style.display = 'none';
        document.body.appendChild(probe);
        const computed = getComputedStyle(probe).color;
        probe.remove();
        return parseCol(computed);
      }
      function isVisible(el) {
        const st = getComputedStyle(el);
        if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) {
          return false;
        }
        const rect = el.getBoundingClientRect();
        return rect.width > 0 && rect.height > 0;
      }
      function selectorOf(el) {
        const tag = el.tagName.toLowerCase();
        const id = el.id ? '#' + el.id : '';
        const cls = typeof el.className === 'string' && el.className.trim()
          ? '.' + el.className.trim().split(/\s+/).slice(0, 3).join('.')
          : '';
        return tag + id + cls;
      }

      const mutedClasses = new Set(['muted', 'kicker', 'grp', 'cap', 'shead', 'chead', 'ck', 'mhead']);
      const resolvedMuted = resolveVarColor('--muted');
      const knownMuted = resolvedMuted ? [resolvedMuted] : [[138, 129, 117], [154, 146, 132]];
      const violations = [];
      const all = document.body ? document.body.querySelectorAll('*') : [];

      for (const el of all) {
        const tag = el.tagName.toLowerCase();
        if (['script', 'style', 'noscript', 'svg', 'path', 'iframe'].includes(tag)) continue;
        if (!isVisible(el)) continue;

        let hasDirectText = false;
        for (const n of el.childNodes) {
          if (n.nodeType === 3 && n.textContent.trim().length > 0) {
            hasDirectText = true;
            break;
          }
        }
        const clsList = typeof el.className === 'string'
          ? el.className.trim().split(/\s+/).filter(Boolean)
          : [];
        const hasMutedClass = clsList.some(c => mutedClasses.has(c));
        const textVal = (el.innerText || '').trim();
        if (!hasDirectText && !(hasMutedClass && textVal.length > 0)) continue;

        const st = getComputedStyle(el);
        const rgb = parseCol(st.color);
        const matchesMutedColor = rgb
          ? knownMuted.some(m =>
              Math.abs(rgb[0] - m[0]) <= 1 &&
              Math.abs(rgb[1] - m[1]) <= 1 &&
              Math.abs(rgb[2] - m[2]) <= 1
            )
          : false;

        if (!matchesMutedColor && !hasMutedClass) continue;

        const fs = parseFloat(st.fontSize) || 0;
        if (fs + 1e-6 < minPx) {
          violations.push({
            selector: selectorOf(el),
            text: textVal.slice(0, 60),
            fontSize: fs,
            color: st.color,
            classes: clsList
          });
        }
      }
      return violations;
    }
    """
    return page.evaluate(js, float(min_px))


def find_forbidden_dashes(text: str) -> list[dict[str, Any]]:
    """Return matches for forbidden em-dashes and en-dashes in text."""
    hits: list[dict[str, Any]] = []
    for m in FORBIDDEN_DASHES_RE.finditer(text):
        start = max(0, m.start() - 25)
        end = min(len(text), m.end() + 25)
        hits.append(
            {
                "char": m.group(0),
                "codepoint": f"U+{ord(m.group(0)):04X}",
                "index": m.start(),
                "context": text[start:end],
            }
        )
    return hits


def find_emojis(text: str) -> list[dict[str, Any]]:
    """Return matches for emojis/pictographs in text."""
    hits: list[dict[str, Any]] = []
    for m in EMOJI_RE.finditer(text):
        start = max(0, m.start() - 20)
        end = min(len(text), m.end() + 20)
        hits.append(
            {
                "char": m.group(0),
                "index": m.start(),
                "context": text[start:end],
            }
        )
    return hits


def audit_anti_slop(page: Any) -> list[dict[str, Any]]:
    """Audit SPA chrome for T70 anti-slop, T68 fonts, dashes, and emojis."""
    js = r"""
    () => {
      function isVisible(el) {
        const st = getComputedStyle(el);
        if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) {
          return false;
        }
        const rect = el.getBoundingClientRect();
        return rect.width > 0 && rect.height > 0;
      }
      function selectorOf(el) {
        const tag = el.tagName.toLowerCase();
        const id = el.id ? '#' + el.id : '';
        const cls = typeof el.className === 'string' && el.className.trim()
          ? '.' + el.className.trim().split(/\s+/).slice(0, 3).join('.')
          : '';
        return tag + id + cls;
      }

      const violations = [];
      const all = document.body ? document.body.querySelectorAll('*') : [];
      for (const el of all) {
        const tag = el.tagName.toLowerCase();
        if (['script', 'style', 'noscript', 'svg', 'path', 'circle', 'rect', 'line', 'polygon', 'polyline', 'iframe'].includes(tag)) {
          continue;
        }
        if (!isVisible(el)) continue;

        const st = getComputedStyle(el);
        const sel = selectorOf(el);

        const radii = [
          parseFloat(st.borderTopLeftRadius) || 0,
          parseFloat(st.borderTopRightRadius) || 0,
          parseFloat(st.borderBottomRightRadius) || 0,
          parseFloat(st.borderBottomLeftRadius) || 0
        ];
        const maxR = Math.max(...radii);
        if (maxR > 4.05) {
          violations.push({
            rule: 'max_border_radius',
            selector: sel,
            detail: `max border-radius ${maxR}px > 4px`
          });
        }

        const bgImg = (st.backgroundImage || '').toLowerCase();
        if (bgImg.includes('linear-gradient') || bgImg.includes('radial-gradient') || bgImg.includes('conic-gradient')) {
          violations.push({
            rule: 'no_gradient',
            selector: sel,
            detail: `gradient backgroundImage: ${st.backgroundImage}`
          });
        }

        const bdf = (st.backdropFilter || st.webkitBackdropFilter || 'none').toLowerCase();
        if (bdf && bdf !== 'none') {
          violations.push({
            rule: 'no_backdrop_filter',
            selector: sel,
            detail: `backdropFilter: ${bdf}`
          });
        }

        const isCard = el.classList.contains('card');
        if (isCard) {
          const isFocused = document.activeElement === el || el.matches(':focus-within');
          if (!isFocused && st.boxShadow && st.boxShadow !== 'none') {
            violations.push({
              rule: 'no_card_box_shadow',
              selector: sel,
              detail: `resting .card boxShadow: ${st.boxShadow}`
            });
          }
          const blw = parseFloat(st.borderLeftWidth) || 0;
          const btw = parseFloat(st.borderTopWidth) || 0;
          const brw = parseFloat(st.borderRightWidth) || 0;
          const bbw = parseFloat(st.borderBottomWidth) || 0;
          if (blw > 1.05 && (blw > btw || blw > brw || blw > bbw)) {
            violations.push({
              rule: 'no_card_left_stripe',
              selector: sel,
              detail: `resting .card asymmetric border-left ${blw}px`
            });
          }
        }

        const ff = (st.fontFamily || '').toLowerCase();
        if (ff.includes('space grotesk') || ff.includes('instrument serif')) {
          violations.push({
            rule: 't68_forbidden_font',
            selector: sel,
            detail: `forbidden fontFamily: ${st.fontFamily}`
          });
        }
      }

      const bodyText = document.body ? (document.body.innerText || '') : '';
      return { violations, bodyText };
    }
    """
    res = page.evaluate(js)
    violations: list[dict[str, Any]] = list(res["violations"])
    body_text = res["bodyText"]

    for hit in find_emojis(body_text):
        violations.append(
            {
                "rule": "no_emoji",
                "selector": "body",
                "detail": f"emoji {hit['char']!r} near {hit['context']!r}",
            }
        )
    for hit in find_forbidden_dashes(body_text):
        violations.append(
            {
                "rule": "no_forbidden_dash",
                "selector": "body",
                "detail": f"dash {hit['codepoint']} near {hit['context']!r}",
            }
        )
    return violations


def _sanitize_prose_for_spelling(text: str) -> str:
    cleaned = text
    cleaned = re.sub(r"https?://[^\s'\"<>)\]]+", " ", cleaned)
    cleaned = re.sub(
        r"(?:style|color|align|href|src|data-[a-z-]+)\s*=\s*['\"][^'\"]*['\"]",
        " ",
        cleaned,
        flags=re.I,
    )
    cleaned = re.sub(
        r"(?<![A-Za-z-])(?:background-color|border-color|outline-color|fill|stroke|text-align|align-items|justify-content|place-items)\s*:\s*[^;\n}]+",
        " ",
        cleaned,
        flags=re.I,
    )
    cleaned = re.sub(
        r"(?<![A-Za-z-])color\s*:\s*(?:#[0-9a-fA-F]{3,8}|(?:rgba?|hsla?|var)\([^)]*\)|[A-Za-z]+(?=\s*(?:!important)?\s*(?:[;}]|$)))",
        " ",
        cleaned,
    )
    cleaned = re.sub(r"(?<![A-Za-z0-9_])/[a-z0-9_/-]+", " ", cleaned)
    cleaned = re.sub(r"--[a-z0-9-]+", " ", cleaned, flags=re.I)
    for pat in PROPER_NOUN_EXEMPTIONS:
        cleaned = pat.sub(" ", cleaned)
    return cleaned


def find_us_spellings(text: str) -> list[dict[str, Any]]:
    """Find unambiguous US spellings in user-visible prose while ignoring CSS/routes/British nouns."""
    cleaned = _sanitize_prose_for_spelling(text)
    hits: list[dict[str, Any]] = []
    for m in US_SPELLING_RE.finditer(cleaned):
        word = m.group(1)
        start = max(0, m.start() - 25)
        end = min(len(cleaned), m.end() + 25)
        hits.append(
            {
                "word": word,
                "index": m.start(),
                "context": cleaned[start:end].strip(),
            }
        )
    return hits


def _sentence_bounds(text: str, pos: int) -> tuple[int, int]:
    """Return (start, end) of the sentence containing pos, avoiding splits on v. or et al."""
    boundaries = [0]
    for m in re.finditer(r"(?<!\bv)(?<!et al)(?<!\bU\.S)(?<!\b[A-Z])[.?!](?:\s+|$)|\n+", text):
        boundaries.append(m.end())
    boundaries.append(len(text))

    start = 0
    end = len(text)
    for idx in range(len(boundaries) - 1):
        if boundaries[idx] <= pos < boundaries[idx + 1]:
            start = boundaries[idx]
            end = boundaries[idx + 1]
            break
    return start, end


def classify_dark_pattern_mentions(text: str) -> list[dict[str, Any]]:
    """Classify every 'dark pattern(s)' mention into statutory, citation, or prose_violation."""
    results: list[dict[str, Any]] = []
    for m in DARK_PATTERN_RE.finditer(text):
        sent_start, sent_end = _sentence_bounds(text, m.start())
        sentence = text[sent_start:sent_end]
        rel_start = m.start() - sent_start
        rel_end = m.end() - sent_start

        in_statutory = any(
            sm.start() <= rel_start and rel_end <= sm.end()
            for pat in STATUTORY_PATTERNS
            for sm in pat.finditer(sentence)
        )
        if in_statutory:
            category = "statutory"
        else:
            in_citation = any(
                cm.start() <= rel_start and rel_end <= cm.end()
                for pat in CITATION_PATTERNS
                for cm in pat.finditer(sentence)
            )
            category = "citation" if in_citation else "prose_violation"

        win_start = max(sent_start, m.start() - 60)
        win_end = min(sent_end, m.end() + 60)
        results.append(
            {
                "match": m.group(0),
                "start": m.start(),
                "end": m.end(),
                "category": category,
                "context": text[win_start:win_end].strip(),
            }
        )
    return results


def _split_key_tokens(key: str) -> list[str]:
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", key)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    tokens: list[str] = []
    for raw_tok in re.split(r"[^A-Za-z0-9]+", s.lower()):
        tok = re.sub(r"\d+$", "", raw_tok)
        if tok:
            tokens.append(tok)
    return tokens


def _has_forbidden_pii_token(key: str) -> bool:
    tokens = _split_key_tokens(key)
    if any(tok in FORBIDDEN_PII_KEY_TOKENS for tok in tokens):
        return True
    return any(
        (tokens[idx] + tokens[idx + 1]) in FORBIDDEN_PII_KEY_TOKENS
        for idx in range(len(tokens) - 1)
    )


def _check_string_pii(value: str, path: str, errors: list[str]) -> None:
    if EMAIL_VALUE_RE.search(value):
        errors.append(f"PII email pattern detected at {path}: {value!r}")
    if IPV4_VALUE_RE.search(value):
        errors.append(f"PII IPv4 pattern detected at {path}: {value!r}")
    if RAW_UA_VALUE_RE.search(value):
        errors.append(f"PII raw userAgent marker detected at {path}: {value!r}")
    if PHONE_VALUE_RE.search(value):
        errors.append(f"PII phone pattern detected at {path}: {value!r}")


def _walk_pii(obj: Any, path: str, errors: list[str], key_name: str = "") -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            k_str = str(k)
            k_norm = k_str.strip().lower()
            child_path = f"{path}.{k_str}" if path else k_str
            if k_norm in FORBIDDEN_PII_KEYS or _has_forbidden_pii_token(k_str):
                errors.append(f"Forbidden PII key {k_str!r} at {child_path}")
            _walk_pii(v, child_path, errors, key_name=k_norm)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _walk_pii(item, f"{path}[{idx}]", errors, key_name=key_name)
    elif isinstance(obj, str):
        if key_name != "freerecall":
            _check_string_pii(obj, path or "<root>", errors)


def _validate_telemetry_ext(ext: Any, path: str, errors: list[str]) -> None:
    if not isinstance(ext, dict):
        errors.append(f"{path} must be a dict, got {type(ext).__name__}")
        return
    for req_section in ("battery", "scroll", "hesitation", "context", "adaptiveTrace"):
        if req_section not in ext:
            errors.append(f"{path} missing required section {req_section!r}")

    bat = ext.get("battery")
    if isinstance(bat, dict):
        supported = bat.get("supported")
        level_bucket = bat.get("levelBucket")
        charging = bat.get("charging")
        if not isinstance(supported, bool):
            errors.append(f"{path}.battery.supported must be bool")
        if level_bucket not in VALID_BATTERY_BUCKETS:
            errors.append(f"{path}.battery.levelBucket invalid: {level_bucket!r}")
        if charging is not None and not isinstance(charging, bool):
            errors.append(f"{path}.battery.charging invalid: {charging!r}")
        if supported is True:
            if level_bucket is None or level_bucket not in VALID_BATTERY_BUCKETS:
                errors.append(
                    f"{path}.battery.levelBucket must be non-null when supported is True"
                )
            if not isinstance(charging, bool):
                errors.append(
                    f"{path}.battery.charging must be bool when supported is True"
                )
        elif supported is False:
            if level_bucket is not None:
                errors.append(
                    f"{path}.battery.levelBucket must be None when supported is False"
                )
            if charging is not None:
                errors.append(
                    f"{path}.battery.charging must be None when supported is False"
                )
    elif bat is not None:
        errors.append(f"{path}.battery must be a dict")

    scr = ext.get("scroll")
    if isinstance(scr, dict):
        for k in ("maxDepthPct", "reversals", "avgVelocityPxPerSec", "peakVelocityPxPerSec"):
            val = scr.get(k)
            if not isinstance(val, (int, float)) or isinstance(val, bool) or val < 0:
                errors.append(f"{path}.scroll.{k} must be non-negative number, got {val!r}")
    elif scr is not None:
        errors.append(f"{path}.scroll must be a dict")

    hes = ext.get("hesitation")
    if isinstance(hes, dict):
        if not isinstance(hes.get("preClickHoverMsByScreen"), dict):
            errors.append(f"{path}.hesitation.preClickHoverMsByScreen must be a dict")
        if not isinstance(hes.get("optionChangesByScreen"), dict):
            errors.append(f"{path}.hesitation.optionChangesByScreen must be a dict")
        for k in ("idleGapsOver2s", "rageClicks"):
            val = hes.get(k)
            if not isinstance(val, int) or isinstance(val, bool) or val < 0:
                errors.append(f"{path}.hesitation.{k} must be non-negative int")
    elif hes is not None:
        errors.append(f"{path}.hesitation must be a dict")

    ctx = ext.get("context")
    if isinstance(ctx, dict):
        if not isinstance(ctx.get("inputModality"), str) or not ctx.get("inputModality"):
            errors.append(f"{path}.context.inputModality must be non-empty str")
        if ctx.get("viewportBucket") not in VALID_VIEWPORT_BUCKETS:
            errors.append(f"{path}.context.viewportBucket invalid: {ctx.get('viewportBucket')!r}")
        ts = ctx.get("tabSwitches")
        if not isinstance(ts, int) or isinstance(ts, bool) or ts < 0:
            errors.append(f"{path}.context.tabSwitches must be non-negative int")
        if not isinstance(ctx.get("reducedMotion"), bool):
            errors.append(f"{path}.context.reducedMotion must be bool")
    elif ctx is not None:
        errors.append(f"{path}.context must be a dict")

    trace = ext.get("adaptiveTrace")
    if isinstance(trace, dict):
        if not isinstance(trace.get("engineVersion"), str) or not trace.get("engineVersion"):
            errors.append(f"{path}.adaptiveTrace.engineVersion must be non-empty str")
        if trace.get("conditionMode") not in VALID_ADAPTIVE_MODES:
            errors.append(f"{path}.adaptiveTrace.conditionMode invalid: {trace.get('conditionMode')!r}")
        wc = trace.get("waveCount")
        if not isinstance(wc, int) or isinstance(wc, bool) or wc < 0:
            errors.append(f"{path}.adaptiveTrace.waveCount must be non-negative int")
        if not isinstance(trace.get("rerankedIds"), list):
            errors.append(f"{path}.adaptiveTrace.rerankedIds must be list")
        if not isinstance(trace.get("topSignals"), list):
            errors.append(f"{path}.adaptiveTrace.topSignals must be list")
        if not isinstance(trace.get("scoreSummary"), dict):
            errors.append(f"{path}.adaptiveTrace.scoreSummary must be dict")
    elif trace is not None:
        errors.append(f"{path}.adaptiveTrace must be a dict")


def validate_pii_free_telemetry(
    records: dict[str, Any] | list[dict[str, Any]],
    require_ext: bool = False,
) -> list[str]:
    """Validate pp_sessions_v1 / telemetryExt / RUN_FIELDS records are strictly PII-free."""
    errors: list[str] = []
    if isinstance(records, dict):
        items = [records]
    elif isinstance(records, list):
        items = records
    else:
        return [f"records must be dict or list, got {type(records).__name__}"]

    for idx, rec in enumerate(items):
        prefix = f"record[{idx}]"
        if not isinstance(rec, dict):
            errors.append(f"{prefix} must be dict, got {type(rec).__name__}")
            continue
        _walk_pii(rec, prefix, errors)
        if "telemetryExt" in rec:
            _validate_telemetry_ext(rec["telemetryExt"], f"{prefix}.telemetryExt", errors)
        elif require_ext:
            errors.append(f"{prefix} missing required telemetryExt")

    return errors


def _iter_docx_blocks(doc: Document):
    body = doc.element.body
    for child in body.iterchildren():
        if child.tag == qn("w:p"):
            yield Paragraph(child, doc)
        elif child.tag == qn("w:tbl"):
            yield Table(child, doc)


def _docx_to_html(doc: Document) -> str:
    css = (
        "@page { size: A4; margin: 2cm; }\n"
        "* { box-sizing: border-box; }\n"
        "body { margin:0; font-family: Georgia, 'Times New Roman', serif; color:#332f2a; }\n"
        "p { margin:0; }\n"
        "table { border-collapse: collapse; width:100%; margin: 0 auto 6pt; }\n"
        "td { vertical-align: top; padding: 4.5pt 5.5pt; border-bottom: 0.5pt solid #d9d1c4; "
        "border-top: 0.5pt solid #d9d1c4; }\n"
    )
    out = ["<!doctype html><meta charset='utf-8'><style>" + css + "</style><body>"]

    def esc(s: str) -> str:
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    for block in _iter_docx_blocks(doc):
        if isinstance(block, Paragraph):
            runs = block.runs
            if not runs and not block.text.strip():
                out.append("<p style='height:6pt'></p>")
                continue
            size = 12.0
            fam = "Georgia"
            for r in runs:
                if r.font.size:
                    size = r.font.size.pt
                if r.font.name:
                    fam = r.font.name
            pf = block.paragraph_format
            sb = pf.space_before.pt if pf.space_before else 0
            sa = pf.space_after.pt if pf.space_after else 8
            ls = pf.line_spacing if isinstance(pf.line_spacing, float) else 1.22
            al = {0: "left", 1: "center", 2: "right", 3: "justify"}.get(
                block.alignment if block.alignment is None else int(block.alignment),
                "left",
            )
            style = (
                f"font-size:{size:.1f}pt;line-height:{ls:.2f};margin:{sb:.1f}pt 0 {sa:.1f}pt;"
                f"text-align:{al};font-family:{fam},serif;"
            )
            inner = []
            for r in runs:
                piece = esc(r.text)
                if r.font.bold:
                    piece = f"<b>{piece}</b>"
                if r.font.color and r.font.color.rgb:
                    piece = f"<span style='color:#{r.font.color.rgb}'>{piece}</span>"
                inner.append(piece)
            out.append(f"<p style='{style}'>{''.join(inner) or esc(block.text)}</p>")
        else:
            out.append("<table>")
            for row in block.rows:
                out.append("<tr>")
                for cell in row.cells:
                    w = cell.width.cm if cell.width else 3.0
                    bits = [f"<div>{esc(p.text)}</div>" for p in cell.paragraphs if p.text.strip()]
                    out.append(f"<td style='width:{w:.2f}cm;font-size:11pt;'>{''.join(bits)}</td>")
                out.append("</tr>")
            out.append("</table>")
    out.append("</body>")
    return "\n".join(out)


def inspect_docx(docx_path: str | Path, render_pdf: bool = False) -> dict[str, Any]:
    """Inspect a DOCX deliverable for layout, hyperlinks, dashes, AI-tell words, and burstiness."""
    path = Path(docx_path)
    doc = Document(str(path))

    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    table_cells: list[str] = []
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                txt = cell.text.strip()
                if txt:
                    table_cells.append(txt)

    full_text = " ".join(paragraphs + table_cells)
    margins_cm = [
        {
            "top": round(sec.top_margin.cm, 2) if sec.top_margin else None,
            "bottom": round(sec.bottom_margin.cm, 2) if sec.bottom_margin else None,
            "left": round(sec.left_margin.cm, 2) if sec.left_margin else None,
            "right": round(sec.right_margin.cm, 2) if sec.right_margin else None,
        }
        for sec in doc.sections
    ]

    rel_hyperlinks = sum(
        1 for rel in doc.part.rels.values() if "hyperlink" in rel.reltype.lower()
    )
    xml_hyperlinks = len(doc.element.body.findall(".//" + qn("w:hyperlink")))

    low = full_text.lower()
    banned_hits: list[tuple[str, int]] = []
    for w in BANNED_AI_WORDS:
        count = len(re.findall(r"\b" + re.escape(w) + r"\b", low))
        if count:
            banned_hits.append((w, count))

    prose_paras = [p for p in paragraphs if len(p.split()) > 12]
    sents: list[str] = []
    for p in prose_paras:
        sents.extend([s.strip() for s in re.split(r"(?<=[.?!])\s+", p) if s.strip()])
    lens = [len(s.split()) for s in sents]

    runs_of_three = 0
    for i in range(len(lens) - 2):
        window = lens[i : i + 3]
        if max(window) - min(window) <= 3:
            runs_of_three += 1

    dashes = find_forbidden_dashes(full_text)

    strands_found = [
        strand
        for strand in STRAND_HEADINGS
        if any(re.search(rf"\b{strand}\b", p) for p in paragraphs)
    ]

    pdf_pages: int | None = None
    if render_pdf:
        import asyncio
        import concurrent.futures
        import importlib.util
        from pypdf import PdfReader
        from playwright.sync_api import sync_playwright

        conftest_path = (Path(__file__).resolve().parent / "conftest.py").resolve()
        existing_conftest = sys.modules.get("conftest")
        if (
            existing_conftest is not None
            and getattr(existing_conftest, "__file__", None)
            and Path(existing_conftest.__file__).resolve() == conftest_path
            and hasattr(existing_conftest, "launch_browser")
        ):
            launch_browser = existing_conftest.launch_browser
        else:
            conftest_mod = sys.modules.get("_tests_e2e_conftest")
            if conftest_mod is None or not hasattr(conftest_mod, "launch_browser"):
                spec = importlib.util.spec_from_file_location(
                    "_tests_e2e_conftest", conftest_path
                )
                if spec is None or spec.loader is None:
                    raise ImportError(
                        f"Could not load launch_browser from {conftest_path}"
                    )
                conftest_mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(conftest_mod)
                sys.modules["_tests_e2e_conftest"] = conftest_mod
            launch_browser = conftest_mod.launch_browser

        html = _docx_to_html(doc)

        def _render_pdf_sync() -> int:
            with tempfile.TemporaryDirectory(prefix="ql_docx_") as tmpdir:
                html_file = Path(tmpdir) / "facsimile.html"
                pdf_file = Path(tmpdir) / "facsimile.pdf"
                html_file.write_text(html, encoding="utf-8")
                with sync_playwright() as pw:
                    br = launch_browser(pw)
                    try:
                        pg = br.new_page()
                        pg.goto(html_file.as_uri())
                        pg.pdf(
                            path=str(pdf_file),
                            format="A4",
                            margin={"top": "2cm", "bottom": "2cm", "left": "2cm", "right": "2cm"},
                            print_background=True,
                        )
                    finally:
                        br.close()
                return len(PdfReader(str(pdf_file)).pages)

        try:
            asyncio.get_running_loop()
            has_running_loop = True
        except RuntimeError:
            has_running_loop = False

        if has_running_loop:
            with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
                pdf_pages = pool.submit(_render_pdf_sync).result()
        else:
            pdf_pages = _render_pdf_sync()

    return {
        "path": str(path),
        "paragraph_count": len(paragraphs),
        "table_cell_count": len(table_cells),
        "paragraphs": paragraphs,
        "table_cells": table_cells,
        "margins_cm": margins_cm,
        "rel_hyperlinks": rel_hyperlinks,
        "xml_hyperlinks": xml_hyperlinks,
        "hyperlink_count": max(rel_hyperlinks, xml_hyperlinks),
        "dash_count": len(dashes),
        "dashes": dashes,
        "banned_hits": banned_hits,
        "sentence_count": len(lens),
        "mean_len": round(statistics.mean(lens), 1) if lens else 0.0,
        "stdev_len": round(statistics.pstdev(lens), 1) if len(lens) > 1 else 0.0,
        "flat_runs_of_three": runs_of_three,
        "strands_found": strands_found,
        "pdf_pages": pdf_pages,
    }
