import json
import re
from pathlib import Path

ROOT = Path(r"D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0")
COMPANIES_PATH = ROOT / "catalogue" / "companies.json"
TACTICS_PATH = ROOT / "catalogue" / "tactics.json"

data = json.loads(COMPANIES_PATH.read_text(encoding="utf-8"))
tactics_data = json.loads(TACTICS_PATH.read_text(encoding="utf-8"))
tactic_names = {t["id"]: t["name"] for t in tactics_data["tactics"]}
layer_names = tactics_data.get("layers", {})

ROLE_MAP = {
    "E-Commerce & Retail": (
        "Marketplace & margin architecture",
        "Shopper checkout friction",
        "Regulatory & market precedent",
    ),
    "Fintech, Banking & Credit": (
        "Issuer & fee margin logic",
        "Cardholder & borrower environment",
        "Consumer finance & regulatory lens",
    ),
    "Food, Beverages & Dining": (
        "Menu, portion & delivery economics",
        "Diner & grocery cue exposure",
        "Labelling & fee scrutiny",
    ),
    "Media, Entertainment & Social": (
        "Attention & subscription retention",
        "Viewer & user autonomy cost",
        "Platform governance & disclosure",
    ),
    "Travel, Aviation & Mobility": (
        "Yield management & ancillary unbundling",
        "Passenger booking pressure",
        "Fare transparency & enforcement",
    ),
    "Software, Tech & Hardware": (
        "Ecosystem lock-in & recurring revenue",
        "User & admin switching cost",
        "Competition & interoperability",
    ),
    "Gaming, Gambling & Sports": (
        "Virtual economy & engagement loop",
        "Player spend & time distortion",
        "Consumer & youth safeguards",
    ),
    "Apparel, Luxury & Sportswear": (
        "Scarcity, brand aura & drop cadence",
        "Shopper aspiration & urgency",
        "Marketing & claim accountability",
    ),
    "Pharmaceuticals & Healthcare": (
        "Formulary & patent positioning",
        "Patient & clinician asymmetry",
        "Clinical & pricing scrutiny",
    ),
    "Education & Learning": (
        "Enrolment funnel & retention cadence",
        "Learner & family commitment risk",
        "Outcomes & disclosure oversight",
    ),
    "Consumer Goods & Packaged Products": (
        "Shelf architecture & unit-size margin",
        "Household replenishment habit",
        "Pack-claim & weight oversight",
    ),
    "Specialised Services & Tobacco": (
        "Retention, switching & habit engineering",
        "Client & consumer exit barrier",
        "Statutory & litigation record",
    ),
}

def clean_prose(text: str) -> str:
    text = text.replace("\u2014", ", ").replace("\u2013", "-")
    text = re.sub(r"\s+", " ", text).strip()
    return text

for co in data["companies"]:
    macro = co.get("macro_sector", "E-Commerce & Retail")
    r1, r2, r3 = ROLE_MAP.get(macro, (
        "Commercial architecture",
        "Buyer decision environment",
        "Market & regulatory context",
    ))
    findings = co.get("findings", [])
    court_n = sum(1 for f in findings if f.get("grade") == "court")
    reg_n = sum(1 for f in findings if f.get("grade") == "regulator")
    t_list = [tactic_names.get(f["tactic"], f["tactic"]) for f in findings[:3] if f.get("tactic")]
    t_str = ", ".join(t_list) if t_list else "multi-layer choice design"
    raw_layers = co.get("layers") or {}
    layer_keys = list(raw_layers.keys()) if isinstance(raw_layers, dict) else list(raw_layers)
    layers_str = ", ".join(layer_names.get(l, l) for l in layer_keys[:3]) or "multiple commercial layers"
    cost_head = (co.get("cost") or {}).get("headline", "").rstrip(".")
    cost_det = (co.get("cost") or {}).get("detail", "").rstrip(".")
    founded = co.get("founded", "")
    reach = co.get("reach", "")

    p1_summary = clean_prose(
        f"{co['name']} ({co.get('sector', macro)}) embeds {t_str} across {layers_str} to defend unit margins and retain recurring demand."
    )
    p1_detail = clean_prose(
        f"Operating scale: {reach}." if reach else "Commercial objective: lifetime value and conversion stability."
    )

    p2_summary = clean_prose(
        f"People encountering {co['name']} weigh convenience and speed against hidden friction: {cost_head}."
        if cost_head else
        f"People encountering {co['name']} navigate layered defaults and pricing cues that shift comparison effort onto the buyer."
    )
    p2_detail = clean_prose(cost_det + "." if cost_det else "Key exposure occurs during checkout, renewal, or tier selection.")

    grade_parts = []
    if court_n:
        grade_parts.append(f"{court_n} court-established")
    if reg_n:
        grade_parts.append(f"{reg_n} regulator-documented")
    if not grade_parts:
        grade_parts.append("documented and audit-observed")
    grade_desc = " and ".join(grade_parts)

    p3_summary = clean_prose(
        f"Founded in {founded}, {co['name']} carries {grade_desc} entries in this audit. {co.get('reading', '')}"
    )

    co["perspectives"] = {
        r1: {"summary": p1_summary, "detail": p1_detail},
        r2: {"summary": p2_summary, "detail": p2_detail},
        r3: {"summary": p3_summary, "detail": f"Macro sector: {macro}."},
    }

COMPANIES_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Updated perspectives for {len(data['companies'])} companies.")
