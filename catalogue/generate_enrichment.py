"""Comprehensive enrichment script for The Quiet Layer catalogue.
Enriches tactics.json and companies.json to satisfy M2 / R2 requirements:
- Populates visibility as {"study_pct": null, "observability": "low"|"medium"|"high", "note": str}
- Populates scenario and scenario_note
- Populates missing first_named and note fields
- Sets ancestor: "foundational" with ancestor_note for root tactics
- Adds multi-perspective analysis (seller, buyer, author) to all tactics and companies
- Expands 13 sub-250-word company readings
- Neutralises authorial "dark pattern" prose into objective commercial strategy language
- Adds 5 modern domain gap tactics with complete schemas and company linkages
- Enforces zero em/en-dashes and British spelling
"""

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
TACTICS_PATH = os.path.join(HERE, "tactics.json")
COMPANIES_PATH = os.path.join(HERE, "companies.json")

EM = chr(0x2014)
EN = chr(0x2013)

def strip_dashes(text):
    if not isinstance(text, str):
        return text
    return text.replace(EM, ", ").replace(EN, ", ").replace(" - ", ", ")

def ensure_clean_text(obj):
    if isinstance(obj, str):
        return strip_dashes(obj)
    elif isinstance(obj, list):
        return [ensure_clean_text(item) for item in obj]
    elif isinstance(obj, dict):
        return {k: ensure_clean_text(v) for k, v in obj.items()}
    return obj

print("Starting catalogue enrichment script...")
