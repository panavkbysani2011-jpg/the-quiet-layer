# Appendix: Log of Artificial Intelligence Tool Use

Prepared for the International Baccalaureate (IB) Middle Years Programme (MYP) Personal Project assessment of **The Quiet Layer**. This appendix records which AI tools were used, which parts of the project received AI assistance, and how every output was verified, corrected, or overridden through human judgement.

## Record Scope and Traceability

Exact chat transcripts and prompt-by-prompt timestamps are omitted from this log because repository git history tracks only an earlier abandoned prototype (`232fdcd` through `cba95ea`), whereas **The Quiet Layer** workspace files remain untracked in git. Every workflow stage, defect discovery, and human override recorded below maps directly to dated workspace audit and verification files (`STATUS.md`, `MASTER_HANDOFF.md`, `RULES_CORRECTIONS.md`, `WRITEUP_SPEC.md`, `catalogue/AUDIT.md`, and `catalogue/CHECK_LOG.md`). Student-specific chat details that sit outside workspace records are marked for direct confirmation prior to submission.

---

## 1. Tools Used and Build Window

| Tool / Assistant | Role in Project | Verified Period |
|---|---|---|
| `[Student to confirm exact AI assistant name(s) and model(s)]` | Research structuring, JSON schema scaffolding, cross-check scripting, web SPA and simulator code generation, automated verification scripts, IB formatting checks | Late September 2026 to 26 November 2026 (`[Student to confirm exact session dates]`) |
| Local verification toolchain (Python, Node.js, Playwright, `catalogue/check.py`, `simulator/verify_telemetry.py`, `verify_w5.py`, `writeup/verify.py`) | Deterministic structural validation, headless browser click-stream replay, security/privacy static gating, and A4 facsimile typography checks | 1 November 2026 to 26 November 2026 |

---

## 2. Task-by-Task AI Assistance vs Human Judgement, Verification, and Overrides

### 2.1 Catalogue Schema and Research Cross-Checking

- **Files affected:** `catalogue/SCHEMA.md`, `catalogue/tactics.json`, `catalogue/companies.json`, `catalogue/check.py`, `catalogue/AUDIT.md`, `catalogue/CHECK_LOG.md`.
- **What AI assisted with:** Drafted the six-layer taxonomy schema (`brand`, `story`, `language`, `pricing`, `structure`, `interface`), formatted `138` tactic entries and `75` company audits (`358` findings) into valid JSON, and generated `catalogue/check.py` to enforce required fields, DAG ancestry checks, four-jurisdiction legal citations, word-form numeric claim checks, and the `T50` fault-injection selftest.
- **What I decided, verified, and overrode:**
  1. **Rejected interface-only narrowing (`MASTER_HANDOFF.md` §5):** Overrode initial AI framing that restricted the project to checkout interface patterns, establishing that interface cues represent only the final seconds of persuasion shaped over years by branding, ritual, language, and pricing structure.
  2. **Caught silent re-narrowing to activist framing (`MASTER_HANDOFF.md` §5, §12):** Rejected AI drafts that framed practices solely as manipulative tricks, enforcing neutral dual-sided analysis of legal business strategies observed from both seller and buyer perspectives.
  3. **Originated the core age-vs-visibility thesis (`MASTER_HANDOFF.md` §3, §12):** Supplied the historical-origin lens demonstrating that persuasion becomes invisible as it ages into culture, escaping regulation while newer interface tactics remain visible and regulated.
  4. **Caught stale comparative claims and duplicate text (`catalogue/AUDIT.md`, `catalogue/CHECK_LOG.md`):** Across `58` dated verification runs (`2026-11-01` to `2026-11-26`), systematic auditing caught **9 false comparative claims** in early company readings (`Zomato`, `Coca-Cola`, `Purdue and McKinsey`, `TikTok`, `Juul`, `Airbnb`, `Tesla`, `Patanjali`, `Wonga`), **2 duplicated six-word passages** (`Lloyds`/`TikTok` and `Entain`/`Binance`), and stale internal counts in `Lloyds` (`27` corrected to `73`) and the `Nestle` pricing layer.

### 2.2 Simulator, Adaptive Engine, and Web Architecture

- **Files affected:** `assets/app.js`, `assets/site.css`, `catalogue/build.py`, `simulator/engine.js`, `simulator/visits.js`, `simulator/simspec.js`, `simulator/instagram.html`, 6 storefront study HTMLs, 24 visitor HTMLs, `study/lane.html`, `study/collect.py`, `study/generate_tokens.py`, `functions/index.js`, `firestore.rules`.
- **What AI assisted with:** Generated initial vanilla HTML, CSS, and JavaScript for the 18-route SPA router, static HTML catalogue builder, shared `SimEngine` session recorder, 7 study simulations, 24 data-driven visitor simulations, Firebase callable/security rules, and the `study/collect.py` analysis pipeline.
- **What I decided, verified, and overrode:**
  1. **1 November 2026 layout rejection (`STATUS.md` lines 57-88):** Inspected the live local build and rejected the initial homepage alignment, colour contrast behaviour, and off-axis login card, driving the `W6` token and layout pass.
  2. **2 November 2026 architecture and UX overhaul (`STATUS.md` lines 100-122):** Rejected the 9,300px single-list catalogue in favour of six two-column layer card sections, rejected full-page reloads in `/lab` in favour of stateful in-panel simulator slots, rejected thin method detail pages, restored a Home link to the navigation bar, replaced the square `D` theme button with a sun/moon toggle, and specified the Instagram feed algorithm simulation (`84` signals and predictive readouts).
  3. **10 November 2026 depth and uniqueness pass (`STATUS.md` lines 175-188):** Directed a deep content pass expanding every tactic with `mechanism_long`, `research`, and `impact` sections (`10` November density pass) and requiring non-cloning storefront mechanics across the 31 simulations.

### 2.3 Automated Verification and Defect Discovery

- **Scripts and gates used:** `simulator/verify_telemetry.py`, `verify_w5.py`, `verify_shell.py`, `verify_study.py`, `catalogue/check.py`.
- **Defects surfaced by independent verification:**
  1. **`C3` seat-link obstruction fault (`WRITEUP_SPEC.md` lines 345-347; `D:\PP\PP\quiet_layer_full_plan.md` lines 596-600):** On its initial run, `simulator/verify_telemetry.py` caught an interface obstruction in `simulator/flight.html` where the fixed total bar overlapped the free seat option, preventing a buyer from selecting the cheapest choice. Fixing that layout prevented genuine UI obstruction from being mismeasured as participant behaviour.
  2. **Zero-rupee addon truthiness bug (`STATUS.md` line 30):** `simulator/verify_telemetry.py` flagged a renderer defect in `simulator/visits.js` on the `meal` visitor simulation where testing price truthiness instead of `id in s.addons` made a zero-rupee pre-ticked auto-renewal box untickable.
  3. **Missing visitor `refresh()` and screen-entry logging (`STATUS.md` line 185):** Re-running `simulator/verify_telemetry.py` after adding four new visitor screen types caught a missing `refresh(E)` call (which left totals stale on toggle) and missing `enterScreen` calls (which omitted first-click timing).
  4. **Typography, contrast, and house-style gates (`STATUS.md` lines 90-173):** Running `verify_w5.py` alongside `T66` contrast, `T69` 13px muted-text floor, `T70` anti-slop, and `T73` UI audits caught **33 sub-13px muted captions** that failed contrast on the light paper ground and **2 storefront question marks** violating house style.

### 2.4 IB Report Structure, Rule Alignment, and Integrity Boundaries

- **Files affected:** `RULES_CORRECTIONS.md`, `WRITEUP_SPEC.md`, `writeup/build_writeup.py`, `writeup/verify.py`, `writeup/figures.py`, `writeup/WRITE_UP.docx`, `writeup/BIBLIOGRAPHY.docx`.
- **What AI assisted with:** Drafted Criterion A report scaffolding in `writeup/build_writeup.py`, wrote `writeup/verify.py` to count paginated A4 facsimile pages and detect AI-tell phrasing, and compiled `BIBLIOGRAPHY.docx`.
- **What I decided, verified, and overrode:**
  1. **School handbook and cheat-sheet overrides (`RULES_CORRECTIONS.md` lines 8-250):** Overrode earlier AI report templates to remove the cover page and table of contents, strip all hyperlinks from `WRITE_UP.docx` (since examiners mark static page images), cut Criterion B from four or five ATL clusters down to **two** (`Critical thinking`: *"Revise understanding based on new information"*; `Transfer`: *"Apply skills and knowledge in unfamiliar situations"*), restrict `Aiii` strictly to building the product, and enforce SMART, justified success criteria (`SC1-SC6`).
  2. **Algorithmic prose gating (`writeup/verify.py`):** Enforced zero em-dashes and en-dashes, zero occurrences across `53` banned AI-style words and phrases, and a minimum sentence-length standard deviation of `6` words so edited prose stays varied and natural.
  3. **Non-fabrication boundaries (`MASTER_HANDOFF.md` §6, lines 183-190; `WRITEUP_SPEC.md` §7.2):** Refused any fabrication of a retrospective process journal, personal anecdotes, or unmeasured participant `visibility` figures (`study_pct` remains `null` until real consented participant data is collected).

---

## 3. Declaration of Ownership

Every architectural decision, framing correction, thesis claim, and verification criterion in **The Quiet Layer** has been reviewed and approved by the student author. All code, data files, and report arguments can be explained and defended without reliance on AI assistance. `[Student to review every row above and confirm exact AI assistant names and session dates before final submission.]`
