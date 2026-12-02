# Limitations Audit, Usability Evaluation, and Upgrade Workstream Plan: The Quiet Layer

## 1. Audit Scope, Grounding, and Author Perspective

This document audits the current state of **The Quiet Layer** across its static-first single-page application (`index.html`, `assets/app.js`, `assets/site.css`), static catalogue pages (`catalogue/build.py`), knowledge base (`catalogue/tactics.json`, `catalogue/companies.json`, `catalogue/check.py`, `catalogue/SCHEMA.md`, `catalogue/AUDIT.md`), interactive simulators (`simulator/engine.js`, `simulator/visits.js`, `simulator/simspec.js`, 7 study simulations, 24 visitor simulations), study pipeline (`study/lane.html`, `study/collect.py`, `study/generate_tokens.py`), backend gate (`functions/index.js`, `firestore.rules`), verification suite (`verify_w5.py`, `verify_shell.py`, `verify_study.py`, `simulator/verify_telemetry.py`), and International Baccalaureate (IB) Middle Years Programme (MYP) Personal Project report artefacts (`writeup/build_writeup.py`, `writeup/verify.py`, `writeup/figures.py`, `writeup/WRITE_UP.docx`, `writeup/BIBLIOGRAPHY.docx`).

### 1.1 Grounding in Reference Documents

The audit is grounded directly against the current workspace files and the three primary reference documents:

1. `D:\PP\PP\quiet_layer_full_plan.md`: Master functional, privacy, research-loop, statistical analysis, and IB Criterion B/C documentation specification.
2. `D:\PP\PP\Personal project docs.docx`: Current working draft containing Criterion A (`Ai`, `Aii`, `Aiii`), an unaligned Criterion B draft (`Bi`, `Bii`), and no Criterion C.
3. `D:\PP\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0\MASTER_HANDOFF.md`: Foundational project context, verified research citations, rejected design paths, and standing editorial rules. Note that `MASTER_HANDOFF.md` resides in the workspace root rather than `D:\PP\PP\PP_MASTER_HANDOFF\HO\MASTER_HANDOFF.md`.

Supporting workspace specifications consulted include `WRITEUP_SPEC.md`, `RULES_CORRECTIONS.md`, `STATUS.md`, `PRD.md`, `IDENTITY.md`, and `ATL_EVIDENCE_PLAN.md`.

### 1.2 Author Perspective and Core Thesis

The project is authored by a Grade 10 IB student in Bengaluru who grew up inside a family trade business and launched a small marketing agency (`MASTER_HANDOFF.md` lines 3-41; `D:\PP\PP\quiet_layer_full_plan.md` lines 18-24). Because the author has worked on both sides of commercial transactions, pricing and positioning goods as a seller as well as reading offers as a buyer, the platform rejects one-sided activist framing. Every commercial technique is examined as a **legal business strategy** observed from both sides: why sellers adopt it (unit economics, conversion lift, operational tradeoffs) and how buyers experience it (cognitive load, perceived value, long-term trust cost).

The thesis binding all three components together is stated in `MASTER_HANDOFF.md` (lines 68-83) and `D:\PP\PP\quiet_layer_full_plan.md` (lines 46-53):

> **Persuasion becomes invisible by ageing.** Once a commercial strategy is old enough, it stops looking like marketing and starts looking like ordinary culture. Because regulation targets only what remains visible and resented, older strategies escape statutory rules while newer interface techniques attract enforcement.

This thesis dictates three structural requirements across the upgrade:

1. **Catalogue as structural reference:** Six layers (`brand`, `story`, `language`, `pricing`, `structure`, `interface`) document historical origins and legal status across four jurisdictions (India, EU, UK, US), proving why age rather than effectiveness alone separates regulated from unregulated persuasion.
2. **Simulator as behavioural instrument:** Storefronts measure real clicks, hesitation, dwell, and spend rather than self-reported opinions, testing detectability across single-moment tactics while explicitly preserving methodological boundaries around long-horizon brand conditioning (`MASTER_HANDOFF.md` lines 98-110).
3. **Scorecard as community impact tool (`SC6`):** A single-page diagnostic checklist allows independent shop owners in the author's family and local business community to audit their own checkout flows without coaching (`D:\PP\PP\quiet_layer_full_plan.md` lines 39-44).

---

## 2. Real-World Participant Usability and Retention Audit

Testing the platform against realistic visitor and study-participant journeys reveals nine concrete usability, technical, and engagement risks that cause early drop-off or corrupted data.

### 2.1 Broken Study-Lane Routing (`/study` vs `study/lane.html`)

- **Defect:** `study/lane.html:92` instructs participants to arrive via `"/study?run=your code"`. However, `make-web.py:209` rewrites all non-asset routes (`"/((?!assets/|catalogue/|simulator/|study/|.*\\.).*)"`) to `/index.html`, and `assets/app.js:1382` dispatches `/study` to `study()` (`app.js:1077-1085`). That SPA handler ignores `?run=` entirely and renders a generic static card pointing only to `/sim/flight` (`app.js:1082`). Only direct navigation to `/study/lane.html?run=TOKEN` runs the manifest validator.
- **Retention and Data Impact:** Participants following the documented `/study?run=` link land on a dead-end page, cannot enter their assigned arm, and drop out before consent. Furthermore, `study/lane.html:52-59` (`STUDY`) only lists 6 sims and omits `instagram`, rejecting valid `instagram` participant tokens with `"The code assigns a sim that is not part of the study"` (`study/lane.html:100`).

### 2.2 Fatal Runtime Crash and Non-Adaptive Feed in `simulator/instagram.html`

- **Defect:** In `simulator/instagram.html:268`, `endScreen` binds `var on = E.on();` (a boolean value). Lines `274`, `286`, and `289` then call `on()` as a function (`var streak = on() ? ...`, `(on() ? "Stay on day 47" : ...)`, `E.log("click", on() ? ...)`). Reaching `endScreen` throws `TypeError: on is not a function` in both tactics and control arms, halting progression before `qSat`, `qRecall`, `qRecognition`, and the reveal screen.
- **Static Simulation Gap:** `POSTS` (`instagram.html:124-137`) is a fixed 12-post list. Liking any post merely toggles `.on` on the single hardcoded `[data-reason]` banner (`instagram.html:214`) and fires one static toast (`"18 people liked your last post"`, `instagram.html:218`). No posts are re-ranked, injected across waves, or weighted by dwell, saves, or scroll-backs, and `enginePred` (`instagram.html:356-362`) emits templated strings rather than genuine behavioural model outputs.
- **Retention Impact:** Participants cannot complete the Instagram study simulation at all, and visitors expecting an adaptive algorithmic feed experience a static mock page.

### 2.3 Malformed HTML Attribute in `simulator/food.html`

- **Defect:** `simulator/food.html:207` builds the priority delivery checkbox with `'<div class="chk"><input type="checkbox" id="prioChk"'+(on()?' checked="checked"':'')+'">'+`, leaving a stray double quote (`">`) inside the rendered markup.
- **Usability Impact:** Produces malformed DOM nodes and visual artefacting next to the priority fee toggle on checkout screen 2.

### 2.4 Cloned Pre-Ticked Checkbox Motif Across 5 of 7 Study Sims

- **Defect:** Five of the seven study simulations insert an identical zero-rupee pre-ticked checkbox motif right before final confirmation (`STATUS.md:187`): `flight.html:464` (`#loyChk`), `handset.html:310` (`#emiChk`), `food.html:237` (`#couponChk`), `hotel.html:206` (`#rateChk`), and `fashion.html:224` (`#memberChk`). This sits atop priced pre-ticked checkboxes in `flight.html:388` (`#insChk`), `food.html:204, 207` (`#tipChk`, `#prioChk`), and `hotel.html:153` (`#bkChk`).
- **Retention Impact:** Participants playing more than one storefront immediately recognise the repeated zero-rupee pre-tick pattern, triggering habituation and artefactual detection inflation across subsequent runs.

### 2.5 Repetitive and Flat Design Across the 24 Visitor Sims

- **Flat Sim Deficit (`8 / 24`):** Direct inspection of `simulator/simspec.js` confirms that 8 of 24 visitor sims (`telco`, `rent`, `usedcar`, `music`, `adfree`, `salon`, `homeservices`, `tutoring`) contain only `options`, `compare`, `note`, and `summary` screens with zero `addons`, `quantities`, `commit`, or `reveal` mechanics. In `simulator/verify_telemetry.py`, all five test scenarios (`defaults`, `avoided`, `one-trap`, `control-nothing`, `control-optimal`) yield the identical total when option 0 is selected because no interactive price-changing trap exists.
- **Structural Repetition:** All 24 visitor sims share `simulator/shop.css` layout geometry and identical subheadings (`visits.js:170`: `"Everything here is optional."`), while `decoy-option` recurs in `15 / 24` specs and `strikethrough-anchor` in `10 / 24` specs. Casual visitors exploring `/lab` lose curiosity after two or three near-identical stores.

### 2.6 Storefront Question Marks Violating House Style (`STATUS.md:133` T73 #9)

- **Defect:** House style forbids question marks on storefront screens so that questions are reserved exclusively for the post-task notice check (`PRD.md:475-477`; `STATUS.md:133`). Four lines in `simulator/subscription.html` (`191`: `"What would you like to do?"`, `219`: `"Keep or cancel?"`, `232`: `"Are you sure?"`, `233`: `"Surely you would prefer to keep your full benefits?"`) and two strings in `simulator/simspec.js` (`52` `wedding`: `"How many guests?"`, `58` `ticket`: `"Walked in without a spot?"`) still contain question marks.

### 2.7 Upfront Friction, Cold-Start Delay, and Stale Badge/Account Copy

- **Homepage Cold-Start:** `home()` (`assets/app.js:249-279`) consists of static blocks (kicker, thesis, lead, 4 `.fig` cells, 3 `.entries` cards, worked flight ledger, 2 static badge indicators) with no interactive preview. A visitor must navigate to `/lab`, open a sim, read a multi-paragraph consent gate (`engine.js:84-108`, defaulting to `"About six minutes"` at `engine.js:93`), complete 3 to 6 checkout screens, and answer 3 mandatory post-task questions (`qSat`, `qRecall`, `qRecognition` at `engine.js:120-178`) before receiving any interactive payoff.
- **Stale Badge Copy and Local Account Illusion:** Two of the five badge definitions in `assets/app.js:1114-1120` contain stale hardcoded copy: `first` (`app.js:1115`) states `"The minimum was 4,549"`, whereas `flight.html:151` `OPTIMAL` is `4,550`; `ledger` (`app.js:1119`) hardcodes `"3 of 11 traps you met were still working on you"`. Meanwhile, `/login` (`app.js:1190-1251`) renders an email and password form (`app.js:1206-1207`) that silently stores `{ email: em }` in `localStorage` (`app.js:1247`) when `window.QL_FIREBASE` is absent, blurring local-device state and cloud auth.

### 2.8 Unlinked `/lab` and `/catalog` Journey Plus Brand Drift

- **Brand Mismatch:** `assets/app.js:477` labels `flight` as `"Nimbus Air"`, whereas `flight.html:229` renders logo `"yatrago"` (`Nimbus Air` is one flight row). Similarly, `app.js:478` labels `fashion` as `"Vaya"`, whereas `fashion.html:223` renders `"Vayva member"`.
- **Disconnected Navigation:** `/lab` (`app.js:343-463`) defaults to `flight` (`app.js:462`), provides no difficulty or method summary, and never links to the `/catalog/:id` methods inside each sim before or alongside the frame. Conversely, `catalogue/tactics.json` leaves `scenario` as `null` on `127 / 138` tactics, so `catalogId()` (`app.js:896`) omits `"Live in the ... sim"` links for `subscription`, `food`, `hotel`, `fashion`, `instagram`, and all 24 visitor sims, and `/catalog` (`app.js:781-796`) lacks a `"Live in simulator"` filter chip.

---

## 3. Information Density and Gate Compliance Across Every Page and Flow

Table 1 summarises verified density, UI, content, and verification-gate defects across every route, static page, and test script.

| Route / Component | Verified Limitation or Gate Failure | Source Location & Measurement |
|---|---|---|
| `/` (Home) | Stale hardcoded counts (`"138 methods"`, `"30 people"`) in static copy and meta description; zero interactive micro-preview | `assets/app.js:254, 263, 264, 1421`; `index.html:7` |
| `/lab` & `/sim/:id` | Hardcodes `SIM_SCREENS.food` as 3 screens (`["Menu", "Checkout", "Placed"]`) while `food.html` has 4; hardcodes `SIM_SCREENS[id] = ["Choose", "Extras", "Pay"]` for all 24 visitor sims despite 17 distinct mixes in `simspec.js` (including 4-screen `meal`); brand drift (`Nimbus Air`/`Vaya`) | `assets/app.js:473, 477-478, 486`; `simulator/simspec.js` |
| `/catalog` | Missing 6x8 Layer x Mechanism/Status matrix; retains placeholder `"The 6 by 8 matrix view is the next build on this list"`; missing `"Live in simulator"` filter chip; hardcoded `138` in title/meta | `assets/app.js:781-810, 1396, 1423` |
| `/catalog/:id` | Renders raw multi-paragraph `mechanism_long` (`1,680` to `7,530` chars, median `2,613`) and `impact` (`779` to `3,386` chars, median `1,242`) without a top TL;DR 4-fact strip, Seller/Buyer/Author perspectives, or section index; `"Seen in"` lists company names as plain text rather than links to `/companies/:id`; `scenario` link missing for `127/138` tactics | `assets/app.js:817-907`; `catalogue/tactics.json` |
| `/companies` | Fragments 75 companies under **73 distinct sector headings** (`71` sectors contain 1 company), creating a 73-item sidebar and sparse grids with no search input, grade filter, or layer filter | `assets/app.js:909-939`; `catalogue/companies.json` |
| `/companies/:id` | Drops `co.layers` entirely (present in JSON and static `build.py:477-481`); renders finding tactic names as plain `<b>` text (`app.js:952`) rather than clickable links to `/catalog/:id`; omits Seller/Buyer/Author synthesis | `assets/app.js:942-981` |
| `/scorecard` | Stub card linking out to static `/catalogue/scorecard.html` instead of an interactive SPA diagnostic checklist | `assets/app.js:984-994` |
| `/catalogue/*.html` (static) | Standalone inline CSS (`-apple-system`, `Georgia`, no dark mode, no SPA masthead); drops `mechanism_long`, `research`, and `impact`; contains **13 `T69` muted/small-text rules `< 13px`** (`10px`, `11px`, `11.5px`, `12.5px`) | `catalogue/build.py:117-203, 231-560` |
| `/research` & `study/collect.py` | Omits 7th study sim (`instagram`) and 4th lock-in traps; omits Age-vs-Visibility scatter plot and table twin (`T29`, listed in sidebar at `app.js:1004` yet absent from `fillResearch()`); omits take rate, Clopper-Pearson 95% exact binomial CIs, Benjamini-Hochberg 5% FDR, median spend + 10,000-resample bootstrap 95% CI + Mann-Whitney U + Cliff's delta, belief gap count, and honest box | `assets/app.js:1001-1074`; `study/collect.py:39-220`; `study/generate_tokens.py:31`; `D:\PP\PP\quiet_layer_full_plan.md` §§1.6, 4 |
| `/study` | Ignores `?run=TOKEN` and routes to static flight link; `study/lane.html` omits `instagram` and has 3 `T69` `<13px` rules (`11px`, `12px`) | `assets/app.js:1077-1085, 1382`; `study/lane.html:19, 52-59, 92, 125, 177` |
| `/badges`, `/404`, `/privacy`, `/ethics` | Stale badge thresholds (`4,549`, `3 of 11`); `/404` and `404.html` hardcode `138` and `30`; `/privacy` and `/ethics` do not yet disclose extended behavioural/battery telemetry signals | `assets/app.js:720-739, 1088-1120, 1362-1363`; `404.html:37-38` |
| `T69` 13px Muted Floor | Violations in SPA mobile nav (`12px`), `catalogue/build.py` (13 rules `10-12.5px`), `study/lane.html` (3 rules `11-12px`), `simulator/shop.css` (`10-12.5px`), and all 7 study sim HTMLs (`9-12.5px`) | `assets/site.css:242`; `catalogue/build.py:117-203`; `study/lane.html:19, 125, 177`; `simulator/shop.css:34, 45, 61, 73, 101, 105`; `simulator/flight.html:59` |
| US Spelling & Framing | `Personal project docs.docx` contains `organized` (2) and `catalog` (1); `app.js:1498` uses `catalog` in prose comments and `/catalog` routes; `tactics.json` and `companies.json` contain `31` authorial `"dark pattern"` prose occurrences alongside `8` exact publication/statutory titles (proper US titles like `"World Health Organization"`, `"Artwork Personalization at Netflix"`, `"American Express Co. v Italian Colors Restaurant"`, and `"West Virginia University Center..."` are preserved as verbatim source citations) | `Personal project docs.docx`; `catalogue/tactics.json`; `catalogue/companies.json`; `assets/app.js:1498` |
| `verify_w5.py` | Enforces `T59`, `T60`/`T60b` (strictly 6 fields), `T58b`, `T26` (3 `row()` calls in `cookies()`), `T65` (2 fields on `/accounts/{uid}`), `T23` (4 footer links, no `/admin`), and `T53`, but lacks scripted `T66` contrast, `T69` 13px muted floor, `T70` anti-slop/zero-dash, and non-citation `"dark pattern"` checks | `verify_w5.py:1-234`; `STATUS.md:90-98` |
| `verify_shell.py` & `verify_study.py` | Both invoke bare `pw.chromium.launch()` without the Edge/Chrome fallback used in `simulator/verify_telemetry.py:710-716`, crashing on Windows ICU (`icu_util.cc:237`); `verify_shell.py:27-32` omits `/companies/:id`, `/sim/instagram`, and `/sim/instagram/xray`; `verify_study.py` omits `instagram` and hardcodes `"6 study sims"` (`line 212`) | `verify_shell.py:27-32, 90`; `verify_study.py:73, 137, 211-215` |

---

## 4. Missing Elements and Proposed Additions Across All Four Pillars

### 4.1 Pillar 1: Catalogue Knowledge Base (`catalogue/`)

1. **Unpopulated Metadata Across 138 Tactics (`catalogue/tactics.json`):**
   - `visibility`: `138 / 138` are `null`. Per `PROJECT.md` Interface Contract 1, `visibility` must become a structured object `{ "study_pct": null, "observability": "low"|"medium"|"high", "note": string }`, keeping `study_pct: null` strictly unfabricated until real `/study` data lands while recording qualitative observability and rationale for every tactic.
   - `scenario`: `127 / 138` are `null` (`11` are scalar strings: `8` `"flight"`, `3` `"handset"`). `unbundling` and `manufactured-inconvenience` point only to `"flight"` even though `subscription.html` implements `manufactured-inconvenience`. Meanwhile, `17` unique tactic IDs are cited in `simulator/simspec.js` and `4` in `instagram.html` (`19` unique IDs in the deduplicated union), yet `12` live simulated tactics remain `scenario: null`. Every tactic must hold a non-empty `scenario` array of valid simulator IDs (`["flight", "hotel"]`) or `["macro_off_platform"]` paired with a non-empty `scenario_note` when the mechanism operates outside storefront UI.
   - `first_named`: `61 / 138` are `null` (`77` populated). Every entry requires a documented year and attribution or earliest documented commercial/regulatory naming record.
   - `note`: `23 / 138` are `null` (`115` populated). Every entry requires a substantive analytical note (`>= 40` characters) recording boundary conditions, replication limits, or dating nuances.
   - `ancestor` and `ancestor_note`: `16 / 138` are `null` (`manufactured-tradition`, `identity-transfer`, `invented-condition`, `charm-pricing`, `decoy-option`, `drip-pricing`, `preselected-addon`, `subscription-trap`, `interface-interference`, `manufactured-ritual`, `strikethrough-anchor`, `supply-withholding`, `variable-reward`, `virtual-currency`, `shelf-position-purchase`, `puffery-shelter`). Root tactics must record `ancestor: "foundational"` with a populated `ancestor_note`, and `catalogue/check.py` must recognise `"foundational"` without breaking DAG cycle validation.
   - `potency`: Currently `22` `published`, `4` `contested` (`charm-pricing`, `pace-manipulation`, `scarcity-counter`, `inertia-pricing`), `49` `observational`, and `63` `untested` (of which **19** explicitly hold `"No source exists"` in `potency.source`, versus `"sixteen"` noted in `D:\PP\PP\quiet_layer_full_plan.md:410`). All 19 `"No source exists"` entries and all 4 `contested` entries require a fresh primary-source sweep.
   - `disguised-advertisement` Dating Resolution: `tactics.json` records `year: 1998` (`GoTo.com` paid search) with `year_confidence: "documented"`, `first_named: 2007`, and `note: null`, whereas `catalogue/SCHEMA.md:119-124`, `catalogue/AUDIT.md:277-280`, and `D:\PP\PP\quiet_layer_full_plan.md:418-422` establish Procter and Gamble's daily radio soap dramas for Oxydol in **1933** (`65` years earlier). Updating `year` to `1933` and documenting the `1933` radio to `1998` paid-search lineage in `origin` and `note` resolves this discrepancy.
2. **Multi-Perspective Coverage and Neutral Framing:**
   - `0 / 138` tactics and `0 / 75` companies currently include structured `perspectives`. Adding `perspectives: { "seller": { "rationale", "tradeoffs" }, "buyer": { "experience", "cognitive_effect" }, "author": { "synthesis" } }` to every tactic and company embeds the author's two-sided business-and-psychology perspective directly into the data model.
   - Of the `39` total `"dark pattern"` matches (`16` in `tactics.json`, `23` in `companies.json`), `8` are exact statutory or publication titles (`Consumer Protection (Dark Patterns) Guidelines 2023`, Brignull `'Dark Patterns'`, Datum Intelligence `'Dark Patterns in India's Online Marketplaces'`, MediaNama `'Dark Patterns Cloud India's Festive Sales'`) and **31** (`10` in `tactics.json`, `21` in `companies.json`) are authorial prose framing. Those `31` prose occurrences must be rewritten into neutral legal-business-strategy prose, enforced by `catalogue/check.py`.
3. **Sub-250-Word Company Readings and Domain Gaps (`catalogue/companies.json`):**
   - **13 companies** fall below the `250`-word floor: **6** are below `220` words (`debeers` `122`, `amazon` `125`, `epic` `167`, `philipmorris` `180`, `nestle` `204`, `booking` `214`) and **7** sit between `220` and `240` words (`adobe` `220`, `meta` `220`, `reviews` `221`, `temu` `226`, `match` `229`, `entain` `238`, `hm` `240`). All `13` must be expanded to `>= 250` words with primary citations.
   - **Missing modern domains:** Add new tactics and company audits covering: (a) **AI and agentic commerce** (sponsored LLM shopping recommendations, automated personalised bundle synthesis), (b) **BNPL and split-pay credit framing** (Klarna, Simpl, No-Cost EMI zero-interest illusions), (c) **quick-commerce multi-fee stacking** (small-cart, handling, rain/surge, and platform fees across Blinkit/Zepto), (d) **SaaS seat-creep and B2B auto-uplift lock-in** (Figma, Slack, Adobe cancellation/seat flows), and (e) **wellness/edtech retention loops** (Noom, BetterHelp, Cult.fit).

### 4.2 Pillar 2: Web Interface and Information Density (`assets/app.js`, `assets/site.css`, `catalogue/build.py`)

1. **Homepage Micro-Interaction (within `T41` 2-Viewport Budget):** Add a compact 2-tab `"Seller view vs Buyer view"` or 1-step `"Spot the strategy"` preview card on `/` linking directly to `/catalog/:id` and `/lab`, giving immediate engagement before a full 3-to-6-minute simulation.
2. **Dynamic DB Counts and Accurate Screen Maps:** Eliminate all hardcoded `138`, `75`, `30`, `6`, `4,549`, and `3 of 11` strings across `assets/app.js`, `index.html`, and `404.html`. Compute all totals from `DB.tactics` and `DB.companies`, derive `SIM_SCREENS` for all 24 visitor sims from `VISITOR_SPECS` (plus 4 screens for `food`), align `SIM_BRANDS` (`yatrago`, `Vayva`), and add `"Methods in this storefront"` links in `/lab` and `/sim/:id`.
3. **High-Density Catalogue and Company Views:**
   - `/catalog`: Build the **6x8 Layer x Mechanism/Jurisdiction Matrix** (`app.js:808`), add a `"Live in simulator"` filter chip, and support matrix-cell click filtering.
   - `/catalog/:id`: Add a top **TL;DR 4-Fact Strip** (Age, Potency, Law summary, Visibility), a **3-Tab/3-Band Perspective Panel** (`Seller strategy`, `Buyer experience`, `Author synthesis`), a collapsible/anchored section index before `mechanism_long`, and clickable `/companies/:id` links in `"Seen in"`.
   - `/companies` and `/companies/:id`: Add search input plus grade and layer filter chips on `/companies` while grouping or collapsing the 73 sector buckets cleanly; restore `co.layers` on `/companies/:id`, link every finding tactic name (`app.js:952`) to `/catalog/:id`, and render the company's `perspectives` block.
   - `/scorecard`: Replace the stub (`app.js:984-994`) with an interactive client-side checkout scorecard inside the SPA (preserving the print button and offline/static `/catalogue/scorecard.html` parity).
4. **Full `/research` Visuals, Statistical Outputs, and Privacy Disclosures:**
   - Render the SVG **Age-vs-Visibility scatter plot** (`year` vs `visibility`, with `"awaiting study"` state when `open === false`) paired with a toggleable `"View the numbers"` table twin (`T29`).
   - Surface all extended statistical outputs from `study/collect.py` (Clopper-Pearson 95% exact binomial CIs on visibility and take rate, Benjamini-Hochberg 5% FDR, mean and median spend with 10,000-resample bootstrap 95% CI, Mann-Whitney U, Cliff's delta, belief gap count, and the **Honest Box** covering dropped sessions, power limits, and the 3 permanently untestable claimant-facing tactics: `litigation-deterrence`, `liability-partition`, `approval-as-shield`).
   - Disclose every newly captured `telemetryExt` signal on `/privacy` and `/ethics` while keeping `cookies()` in `assets/app.js:693-714` at **strictly 3 `row()` calls** (`T26`).
5. **Unified CSS Tokens and Automated Gate Enforcement:** Lift all `<13px` muted text in `assets/site.css:242`, `catalogue/build.py`, `study/lane.html`, `simulator/shop.css`, and the 7 study HTMLs to `>= 13px` (`T69`), align `catalogue/build.py` tokens with `site.css`, script `T66`/`T69`/`T70`/non-citation `"dark pattern"` checks into `verify_w5.py`, and add Edge/Chrome browser fallback + missing routes to `verify_shell.py` and `verify_study.py`.

### 4.3 Pillar 3: Non-Repetitive Simulator, Adaptive Algorithm, and Extended Telemetry (`simulator/`, `study/`, `functions/`)

1. **Fix Crashes and Eliminate Repetition Across All 31 Sims:**
   - Fix `simulator/instagram.html:268, 274, 286, 289` (`on` boolean vs `on()` call) and `simulator/food.html:207` stray attribute quote.
   - Remove all storefront question marks in `simulator/subscription.html:191, 219, 232-233` and `simulator/simspec.js:52, 58` (`wedding`, `ticket`).
   - Replace the cloned zero-rupee pre-ticked checkbox motif across `flight`, `handset`, `food`, `hotel`, and `fashion` with domain-authentic interactions, and upgrade the **8 flat visitor sims** (`telco`, `rent`, `usedcar`, `music`, `adfree`, `salon`, `homeservices`, `tutoring`) in `simulator/simspec.js` so every visitor sim has genuine price/commitment mechanics (`addons`, `quantities`, `commit`, or `reveal`) with strict control-arm parity.
2. **Client-Side Instagram-Style Adaptive Algorithm (`simulator/adaptive.js`):**
   - Implement `window.AdaptiveEngine.create(opts)` tracking live behavioural weights (`dwell`, `scrollReversals`, `hesitation`, `likes`, `saves`, `optionSwitches`, `priceSensitivity`, `urgencyAffinity`).
   - Upgrade `instagram.html` into a **multi-wave adaptive feed** where Wave 2 and Wave 3 re-rank posts and surface targeted commercial/urgency items dynamically based on live dwell, likes, saves, poll choices, scroll-backs, and hesitation, updating `"Why you are seeing this"` explanations with observed behavioural reasons.
   - Integrate `AdaptiveEngine` into `visits.js` and study sims in `tactics` mode to surface subtle adaptive ordering/emphasis cues while keeping `condition === "control"` deterministically neutral.
3. **Extended PII-Free Telemetry (`simulator/telemetry.js` + `simulator/engine.js`):**
   - Attach `TelemetryCollector` only after explicit consent (`Decline` / `#leave` writes zero telemetry).
   - Capture `telemetryExt`: bucketed `battery` (`navigator.getBattery()` wrapped safely with graceful fallback when unsupported or rejected), `scroll` (max depth %, reversals, average and peak velocity), `hesitation` (pre-click hover ms by screen, option changes by screen, idle gaps > 2s, rage clicks), `context` (input modality, viewport bucket, tab switches, reduced-motion preference), and `adaptiveTrace` (engine version, condition mode, wave count, re-ranked IDs, top signals, score summary).
   - Disclose every category explicitly in `engine.js` consent bullets and `study/lane.html` consent screen.
4. **7-Sim Study Pipeline and Extended W5 Backend Contract:**
   - Reconcile `STUDY_SIMS` to all 7 study sims (adding `instagram` + 4th lock-in traps) across `study/generate_tokens.py`, `study/lane.html`, `study/collect.py`, `verify_study.py`, and `simulator/verify_telemetry.py`.
   - Extend `RUN_FIELDS` in `functions/index.js:40` and `verify_w5.py:55` strictly to the 10 anonymized summary fields specified in `PROJECT.md` Interface Contract 2, adding an explicit PII-key ban while preserving `T59`, `T58b`, `T65` (`['badges', 'theme']`), `T26` (3 rows), and `T23` (4 footer links).

### 4.4 Pillar 4: IB Personal Project Criteria and Report Sync (`writeup/`)

1. **Reconcile Scope Counts and `Personal project docs.docx` vs `WRITE_UP.docx`:**
   - Both `Personal project docs.docx` (`P[19]`, `P[46]`) and `writeup/build_writeup.py` (`lines 398-403, 416-421, 587-599`) state `"sixty persuasion strategies"`, `"at least twenty company audits"`, and `"two working shops"`, contradicting both the live workspace (`138+` methods, `75+` companies, `358+` findings, `31` sims) and `Personal project docs.docx` `P[183]` (`"each of the 75 companies"`). `writeup/build_writeup.py` must pull counts dynamically from the final JSON and study outputs.
2. **Enforce `RULES_CORRECTIONS.md` and `WRITEUP_SPEC.md` Constraints:**
   - **Two ATL skills total** (`RULES_CORRECTIONS.md:77-94, 237-250`): replace the 4 ATL clusters in `Personal project docs.docx` (`P[180]-[201]`) with **Critical thinking** (indicator: *"Revise understanding based on new information"*) for `Bi` and **Transfer** (indicator: *"Apply skills and knowledge in unfamiliar situations"*) for `Bii`.
   - **Criterion A (`Ai`, `Aii`, `Aiii`):** Restrict `Aiii` strictly to building the product (zero learning-goal or report-writing rows), ensure every `SC1-SC6` row is SMART and justified, and replace the 2 generic lines in `build_writeup.py:35-41` (`PERSONAL`) with the 4 specific student-supplied facts (`WRITEUP_SPEC.md:433-441`).
   - **Criterion C (`Ci`, `Cii`):** Write `Ci` (impact + concrete forward consequence for every learning point) and `Cii` (explicit `SC1-SC6` table reporting met/missed status, measured figures, and both a strength and a weakness per criterion).
   - **Figures and Format:** Place `fig2_lag.png` (built in `writeup/figures.py:56-109` but unplaced in `build_writeup.py`), `figB1`-`figB3`, `B4` (`verify_telemetry.py` terminal capture), `B5` (student-annotated source photo), and `C3` (flight seat-link obstruction before/after evidence). Enforce `15` pages max, `12 pt` font, `2 cm` margins, zero cover page, zero TOC, zero hyperlinks, British spelling, zero dashes, zero `BANNED` AI-tell words, and `stdev_len >= 6` in `writeup/verify.py`, raising `n <= 7` (`verify.py:260`) to `n <= 15` and adding Edge/Chrome Playwright fallback.
   - **AI Appendix:** Replace `APPENDIX_AI_LOG.md` completely (completed in Milestone 1).

---

## 5. Detailed Workstream Execution Plans (M2, M3, M4, M5)

### 5.1 Workstream M2: Catalogue Deep Research and Multi-Perspective Enrichment (`M2_catalogue`)

- **Dependencies:** M1 complete.
- **Target Files:** `catalogue/tactics.json`, `catalogue/companies.json`, `catalogue/check.py`, `catalogue/SCHEMA.md`, `catalogue/AUDIT.md`.
- **Interface Contract Requirements (`PROJECT.md` §1):**
  - Every tactic in `tactics.json` (`138` existing + `6-10` gap entries across AI/agentic commerce, BNPL, quick-commerce fee stacking, SaaS lock-in, wellness/edtech):
    - `visibility`: non-null `{ "study_pct": null, "observability": "low"|"medium"|"high", "note": string }` (`study_pct` strictly `null` until real `/study` data exists).
    - `first_named`: non-empty string (year + attribution or earliest documented naming record; resolve all `61` nulls).
    - `note`: non-empty analytical string (`>= 40` chars; resolve all `23` nulls).
    - `ancestor`: valid existing tactic ID or `"foundational"` for true roots (resolve all `16` nulls + `ancestor_note`).
    - `scenario`: non-empty array of valid `SIMS` IDs (`["flight", "hotel"]`) or `["macro_off_platform"]` with `scenario_note` (fix `unbundling`, `manufactured-inconvenience`, and link all simulated tactics).
    - `disguised-advertisement`: update `year` to `1933` (P&G radio soap dramas) and document the `1933` radio to `1998` GoTo.com paid-search lineage in `origin` and `note`.
    - `potency`: verify all `19` `"No source exists"` entries and all `4` `contested` entries (`charm-pricing`, `pace-manipulation`, `scarcity-counter`, `inertia-pricing`).
    - `perspectives`: `{ "seller": { "rationale": string, "tradeoffs": string }, "buyer": { "experience": string, "cognitive_effect": string }, "author": { "synthesis": string } }`.
  - Every company in `companies.json` (`75` existing + `5+` gap companies):
    - `reading`: `>= 250` words with primary/secondary citations (expanding all `13` sub-250-word entries: the `6` below `220` words [`debeers`, `amazon`, `epic`, `philipmorris`, `nestle`, `booking`] plus the `7` in `220-240` words [`adobe`, `meta`, `reviews`, `temu`, `match`, `entain`, `hm`]).
    - `perspectives`: same structured `{ seller, buyer, author }` object.
    - `findings[]`: valid `tactic` ID, valid evidence grade, verifiable `source` and `evidence`.
  - Neutral Framing and Checker (`catalogue/check.py` + `SCHEMA.md` + `AUDIT.md`):
    - Rewrite all `31` authorial `"dark pattern"` prose occurrences (`10` tactics + `21` companies) into neutral legal-business-strategy prose, preserving only the `8` exact statutory/paper/report titles.
    - Enforce `perspectives`, non-null `visibility` object, `first_named`, `note`, `"foundational"` root support in DAG, `>= 250`-word `reading`, zero dashes (`T38`), British spelling, and non-citation `"dark pattern"` prose rejection in `catalogue/check.py` while keeping `T50` `--selftest` passing.
- **Verification Commands:** `python catalogue/check.py` and `python catalogue/check.py --selftest` (both exit `0`, zero structural/claim errors).

### 5.2 Workstream M3: Non-Repetitive Simulator, Adaptive Algorithm, and Telemetry (`M3_simulator_telemetry`)

- **Dependencies:** M1 complete (parallel with M2; final `scenario` tag cross-check with M2 before M4).
- **Target Files:** `simulator/adaptive.js` (new), `simulator/telemetry.js` (new), `simulator/engine.js`, `simulator/visits.js`, `simulator/simspec.js`, `simulator/instagram.html`, `simulator/flight.html`, `simulator/handset.html`, `simulator/subscription.html`, `simulator/food.html`, `simulator/hotel.html`, `simulator/fashion.html`, `simulator/shop.css`, `simulator/verify_telemetry.py`, `study/lane.html`, `study/generate_tokens.py`, `study/collect.py`, `verify_study.py`, `functions/index.js`.
- **Interface Contract Requirements (`PROJECT.md` §2):**
  - Fix `instagram.html:268, 274, 286, 289` (`on` boolean vs `on()`) and `food.html:207` stray quote; remove all storefront question marks (`subscription.html:191, 219, 232-233`, `simspec.js:52, 58`); lift `shop.css` and 7 study sim `<13px` muted styles to `>= 13px` (`T69`).
  - Differentiate the 5 cloned zero-rupee pre-ticked checkbox traps across study sims and upgrade the `8 / 24` flat visitor sims (`telco`, `rent`, `usedcar`, `music`, `adfree`, `salon`, `homeservices`, `tutoring`) in `simspec.js` with real price/commitment mechanics and strict control-arm parity.
  - Implement `simulator/adaptive.js` (`window.AdaptiveEngine.create(opts)`) updating behavioural weights (`dwell`, `scrollReversals`, `hesitation`, `likes`, `saves`, `optionSwitches`, `priceSensitivity`, `urgencyAffinity`) to drive multi-wave post re-ranking and targeted surfacing in `instagram.html` plus subtle adaptive cues in `visits.js`/study sims, with deterministic neutral output when `condition === "control"`.
  - Implement `simulator/telemetry.js` attached by `SimEngine` strictly after explicit consent (`Decline` writes zero telemetry), populating `telemetryExt`:
    - `battery`: `{ supported: boolean, levelBucket: "0-20"|"21-50"|"51-80"|"81-100"|null, charging: boolean|null }` via safe `navigator.getBattery()` wrapper with graceful unsupported/rejected fallback.
    - `scroll`: `{ maxDepthPct: number, reversals: number, avgVelocityPxPerSec: number, peakVelocityPxPerSec: number }`.
    - `hesitation`: `{ preClickHoverMsByScreen: object, optionChangesByScreen: object, idleGapsOver2s: number, rageClicks: number }`.
    - `context`: `{ inputModality: string, viewportBucket: "mobile"|"tablet"|"desktop", tabSwitches: number, reducedMotion: boolean }`.
    - `adaptiveTrace`: `{ engineVersion: string, conditionMode: "adaptive"|"control", waveCount: number, rerankedIds: string[], topSignals: string[], scoreSummary: object }`.
  - Disclose every `telemetryExt` field in `engine.js` consent bullets and `study/lane.html`.
  - Reconcile `STUDY_SIMS` to all 7 study sims (`["flight", "handset", "subscription", "food", "hotel", "fashion", "instagram"]`) across `study/generate_tokens.py`, `study/lane.html`, `study/collect.py` (adding 4th lock-in traps + Clopper-Pearson 95% CIs + BH 5% FDR + median/bootstrap 95% CI/Mann-Whitney U/Cliff's delta + take rate + belief gap + honest box + `T28` 7-sim honest zero), `verify_study.py`, and `simulator/verify_telemetry.py` (adding `instagram.html` full replay, adaptive divergence test across distinct histories, and `navigator.getBattery` fallback tests).
  - Extend `RUN_FIELDS` in `functions/index.js:40` to `['id', 'sim', 'variant', 'completed', 'total', 'satisfaction', 'adaptiveMode', 'hesitationMs', 'scrollReversals', 'batteryBucket']` while preserving `T59` (`ADMIN_KEY < verifyIdToken < ACTIONS`), `T58b`, `T65` (`['badges', 'theme']`), `T26`, and `T23`.
- **Verification Commands:** `python simulator/verify_telemetry.py`, `python verify_study.py` (with Edge/Chrome fallback), `python study/collect.py --sessions <fixture> --manifest study/tokens/latest.json --out web/study/research.json`.

### 5.3 Workstream M4: Web UI, Information Density, and Standing Gates (`M4_web_ui_gates`)

- **Dependencies:** M2 and M3 complete.
- **Target Files:** `assets/app.js`, `assets/site.css`, `index.html`, `404.html`, `catalogue/build.py`, `make-web.py`, `verify_shell.py`, `verify_w5.py`.
- **Interface Contract Requirements (`PROJECT.md` §3):**
  - Fix `/study?run=` SPA routing (`app.js:1077`) to forward tokens cleanly to `/study/lane.html?run=...`.
  - Add compact interactive homepage preview within `T41` 2-viewport budget (`app.js:249-279`).
  - Eliminate all hardcoded stale counts (`138`, `75`, `30`, `6`, `4,549`, `3 of 11`) across `app.js`, `index.html`, and `404.html`; derive `SIM_SCREENS` from `VISITOR_SPECS`; fix `SIM_BRANDS` (`yatrago`, `Vayva`); link `/lab` and `/sim/:id` directly to `/catalog/:id`.
  - Build the 6x8 matrix and `"Live in simulator"` chip on `/catalog`; add TL;DR 4-fact strip, Seller/Buyer/Author perspectives, section index, and clickable `/companies/:id` links on `/catalog/:id`; add search/grade/layer filters and collapsed sector grouping on `/companies`; restore `co.layers`, clickable finding->tactic links, and company perspectives on `/companies/:id`; replace `/scorecard` stub with interactive SPA checklist + print view.
  - Render `/research` Age-vs-Visibility SVG scatter plot + table twin (`T29`) and full `web/study/research.json` statistical suite + honest box.
  - Disclose all `telemetryExt` signals on `/privacy` and `/ethics` while keeping `cookies()` (`app.js:693-714`) at **strictly 3 `row()` calls** (`T26`).
  - Align `catalogue/build.py` tokens with `site.css`, lift all `<13px` muted text (`site.css:242`, `build.py:117-203`, `lane.html:19, 125, 177`) to `>= 13px` (`T69`), add Edge/Chrome fallback and missing routes (`/companies/amazon`, `/sim/instagram`, `/sim/instagram/xray`) to `verify_shell.py`, and script `T66`, `T69`, `T70`, zero-dash, extended 10-field `RUN_FIELDS` + PII-key ban (`T60`/`T60b`), and non-citation `"dark pattern"` prose checks into `verify_w5.py`.
- **Verification Commands:** `python make-web.py`, `python verify_w5.py`, `python verify_shell.py` (with rendered mobile 375px and desktop 1280px checks).

### 5.4 Workstream M5: IB Personal Project Write-Up and Deliverable Sync (`M5_ib_writeup_sync`)

- **Dependencies:** M4 complete.
- **Target Files:** `writeup/build_writeup.py`, `writeup/figures.py`, `writeup/verify.py`, `writeup/build_bibliography.py`, `writeup/WRITE_UP.docx`, `writeup/BIBLIOGRAPHY.docx`.
- **Requirements:**
  - Sync all product metrics dynamically from `catalogue/tactics.json`, `catalogue/companies.json`, and `web/study/research.json` (removing `"sixty"`, `"twenty"`, and `"two"`).
  - Enforce **2 ATL skills** (`Critical thinking`: *"Revise understanding based on new information"*; `Transfer`: *"Apply skills and knowledge in unfamiliar situations"*) across `Bi` and `Bii`, restrict `Aiii` strictly to building the product, write `Ci` (impact + consequence) and `Cii` (complete `SC1-SC6` met/missed + strength and weakness per criterion), and place `fig2_lag.png`, `figB1`-`figB3`, and `B4`.
  - Update `writeup/figures.py` and `writeup/build_bibliography.py` with enriched M2/M3/M4 outputs and citations (keeping all URLs in `BIBLIOGRAPHY.docx` and zero hyperlinks in `WRITE_UP.docx`).
  - Update `writeup/verify.py`: raise page cap from `7` to `15`, add Edge/Chrome Playwright fallback, and enforce `dashes == 0`, `BANNED` `== 0`, `stdev_len >= 6`, and British spelling.
- **Verification Commands:** `python writeup/figures.py`, `python writeup/build_writeup.py`, `python writeup/build_bibliography.py`, `python writeup/verify.py`.

### 5.5 Mandatory Student-Owned Inputs (`[Student input required]`)

The following items cannot be fabricated by automated agents and require direct student input before final IB submission:

1. **`[Student input required]` Four concrete personal facts (`WRITEUP_SPEC.md` §7.2, `writeup/build_writeup.py` `PERSONAL`):**
   - What Panav made and tried to sell, roughly when, and how far it progressed.
   - A specific purchase that annoyed him, where it occurred, what it cost versus what he expected, and what action he took.
   - A specific belief about persuasion or pricing that turned out to be wrong, and roughly when he discovered it.
   - Who he would hand the scorecard to as a named kind of person or business role.
2. **`[Student input required]` Criterion B figure `B5` (`D:\PP\PP\quiet_layer_full_plan.md` §5.1):** A photograph of one printed research source annotated in pen by hand.
3. **`[Student input required]` Criterion C figure `C3` (`D:\PP\PP\quiet_layer_full_plan.md` §5.2; `WRITEUP_SPEC.md` §5.5):** Before-and-after visual evidence of the flight seat-link obstruction fault (where the fixed total bar covered the free seat option) if historical screenshots exist outside git, or explicit documentation of the `verify_telemetry.py` fault record if earlier screenshots were not archived.
4. **`[Student input required]` Live Participant Ethics Execution and Confirmation (`APPENDIX_AI_LOG.md` & `study/`):** Confirmation of exact AI assistant names and session dates for the AI log table, plus actual participant collection under school ethics sign-off if real human study numbers are to replace `study_pct: null` and the honest-zero state.
