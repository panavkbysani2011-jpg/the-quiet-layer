# Execution plan: The Quiet Layer app v1

Sits on top of `PRD.md`. The PRD says what to build. This says who
builds it, who verifies it, how each feature is tested, and how the
design holds up. A single model runs this document start to finish.
Nothing in it is a suggestion. Each feature has an owner, a gate, and
a test id, and no step starts until the step it depends on has passed
its gate.

---

## 1. Model allocation, and why

You have four models: Fable, Opus, Sonnet, Haiku. Allocate by the
risk of the work, not by convenience.

| Model | The job | Why this tier |
|---|---|---|
| **Fable** | Architecture decisions, the `common.js` refactor (prompt 2), the design token system, the final taste pass (prompt 12), and acting as the reviewer on every gate a smaller model clears | Wrong calls here are expensive and late. This is the tier for judgment, not for volume |
| **Opus** | The four new study sims (prompt 4), the Firebase layer (prompt 8), the admin function, the replay feature | Traps need arithmetic care and restraint; the Firebase rules are security surface. This is the tier for careful construction |
| **Sonnet** | The pages (home, hub, research, study lane, ethics), the catalogue additions, the a11y pass, the visitor sims | High volume, medium risk, well specced. This is the tier for the bulk of the work |
| **Haiku** | The 404, footer, meta and OG tags, the token generator script, the citation-copy buttons, the "seen in" strip data, PWA manifest, the reduced-motion and high-contrast switches | Mechanical, bounded, cheap to re-run if wrong |

Two rules for running the tier system:
- **A smaller model never sets the spec.** They build against the
  PRD and this document. If they find a gap, the gap goes back to the
  tier above it, not to their own interpretation.
- **The reviewer is one tier up from the builder.** Sonnet work is
  reviewed by Opus. Opus work is reviewed by Fable. Fable work is
  reviewed by you. This is the only structure that catches the
  specific failure a small model has: confidently shipping something
  that is not what was asked.

Skills, named where they fire, so a prompt does not forget them:
- **ui-ux-pro-max**, on every screen a Sonnet or Haiku prompt builds.
  It is in the guardrail block, so it is not optional.
- **impeccable**, the final pass of every page, prompt 12, and again
  before the pilot.
- **responsive-breakpoint-audit**, on the sim files and the hub at
  375, 768, 1024, before prompt 11's a11y gate, because a sim that
  breaks at 375 breaks the study on a phone, which is where the
  participants will run it.
- **cave**, on every build-model diff before it is committed,
  catching the case where a "working" build quietly edited a test
  expectation. The AUDIT.md in the catalogue is the record of
  exactly this failure mode, and it happened once already.

---

## 2. Work packages, segmented and sequenced

Seven packages. A package owns files and ships a gate. No package
starts until its dependency has passed, and no package's work is
split across two models, because a split owner is a package nobody
finished.

| Package | Content | Model | Depends on | Gate (test ids in section 3) |
|---|---|---|---|---|
| P1 Shell | Routes, nav, footer, paper system, 404, PWA manifest, firebase.json | Sonnet, with the 404 and manifest to Haiku | Nothing | T1 to T3, T58 |
| P2 Engine | `common.js` factored out, both sims on it, run code, drop-off flag | Fable builds, Fable reviews | P1 | T4 to T6, verify_telemetry.py unchanged |
| P3 Surfaces | Home, Lab hub, resume card, calm toggle | Sonnet, P3 to Fable review | P2 | T7 to T9 |
| P4 Study sims | Sims 3 to 6, each with constants, screens, control, telemetry case | Opus | P2 | T10 to T13, one block per sim |
| P5 Catalogue | Matrix view, "seen in", contested badge, citation copy, banned-first, scorecard demo | Sonnet, data work to Haiku | P4 | T14 to T19 |
| P6 Backend | Firebase auth, run lifecycle, rules, the admin function, study lane, ethics, cookie card, token generator | Opus, token generator to Haiku | P4 | T20 to T26 |
| P7 Closer | Visitor sims 7 to 13, research page, a11y and switches, replay, final pass | Visitor sims Sonnet, research Sonnet, a11y Sonnet with Fable review, replay Opus, final pass Fable | P5, P6 | T27 to T38 |

The package split is where the deadline lives. P1 to P6 are the 31
October line from PRD section 11. P7 is the long tail, and its
ordering inside the week is fixed: visitor sims before the research
page before a11y before the final pass, because a11y on a moving
surface is expensive and the final pass is where the taste goes,
which is yours, not the model's.

File ownership, so two models never touch one file:

| Files | Owner, exclusive |
|---|---|
| `lab/common.js` | P2, Fable |
| `lab/sim/*.html` (new) | P4 and P7, one sim per model at a time |
| `lab/index.html`, `lab.html`, `research.html`, `study.html`, `ethics.html`, `admin.html` | P3 and P7, one page at a time |
| `catalogue/build.py` and the two JSONs | P5 only, and JSON edits go through the same gate as AUDIT.md |
| `lab/firebase/` (rules, function, config) | P6, Opus |
| `lab/tokens.css`, `lab/motion.css` | P1, then P7 final pass |

A model that needs a file another package owns requests the change
in the package's queue, it does not make it. That is the whole
discipline of not losing work.

---

## 3. The test matrix, feature by feature

Three test kinds, and every feature carries at least one of them:
- **S, scripted.** A Playwright or python case, in `verify_telemetry.py`
  or a sibling script, run in CI on every commit. The kind that
  catches arithmetic.
- **M, manual checklist.** A numbered list, run by a person, logged in
  `APPENDIX_AI_LOG.md`'s verification section, because the log is the
  record an examiner can read.
- **A, a11y.** The screen reader and keyboard passes of PRD section 9.

The gates. T-ids map to PRD feature numbers so a feature without a
test is visibly absent from this list, which is the point.

**P1 Shell**
- T1 (S+M): every deep link reloads to itself, `/sim/flight`,
  `/catalog`, `/research`, a token link. One scripted pass, one
  manual pass on a phone.
- T2 (M): the three homepage facts recompute. Change one JSON
  number, rebuild, the page shows the new number. Prove it, then
  revert.
- T3 (A): nav and footer keyboard order, 44px targets, focus ring
  visible on paper.
- T58 (M): PWA install on a phone, the catalogue page offline after
  a visit, the sim saying it needs the network.

**P2 Engine**
- T4 (S): `verify_telemetry.py` passes on flight and handset with
  the test expectations byte-identical to before the refactor. The
  gate is the script, not a review.
- T5 (S): the run code is six characters, no `l`, `I`, `O`, `0`,
  `1` together, generated by `common.js`, shown at the X-ray.
- T6 (S): abandon a sim mid-run, close the tab, re-open, the resume
  card on the hub offers the exact screen. Drop-off flag set.

**P3 Surfaces**
- T7 (M): the stranger test, cold start, to a sim in under two
  minutes, timed, logged.
- T8 (M): the calm toggle on a visitor sim routes to its control,
  the control's X-ray shows zero traps and the numbers still add.
- T9 (S): `?run=TOKEN` collapses the hub to one card, the variant is
  the token's, and the other variant is not reachable from that
  screen. This is the study's integrity check. If a participant can
  find the other arm, the study is not a study.

**P4 Study sims, per sim, same three ids with the sim's number**
- T10 (S): five scripted runs per sim in `verify_telemetry.py`:
  all-defaults, all-avoided, one-trap-kept, control-nothing,
  control-optimal. The totals equal the constants' arithmetic, and
  the control differs from the traps only in the traps, verified by
  a DOM diff between the two variants.
- T11 (M): one manual run per sim on a phone at 375, the responsive
  breakpoint audit skill, logged.
- T12 (M): the X-ray's "minimum" is the sim's optimal constant, not
  a typed number, proven by editing the constant and watching it
  move.
- T13 (A): keyboard-only pass to the X-ray, the pre-checked box is a
  real checkbox in the a11y tree, `aria-live` announces screen
  changes.

**P5 Catalogue**
- T14 (S): the matrix counts sum to 138. A count off by one is a
  schema problem, so it is a build check, not a visual one.
- T15 (S): every "seen in" link resolves to a sim that contains the
  tactic. A missing id fails the build, PRD feature 34's rule.
- T16 (M): the contested badge is on charm pricing and every
  entry where `potency.status` is contested, and the disagreement
  is visible, not a tooltip.
- T17 (M): citation copy on three entries pastes into a
  bibliography in the house format, no em dashes in the output,
  because the AUDIT.md dash rule applies to generated strings too.
- T18 (M): banned-first sort puts the CCPA thirteen at the top in
  the order of the guideline, not alphabetically.
- T19 (M): scorecard demo, a seller runs their own checkout through
  it, in under five minutes, the presentation opener, timed.

**P6 Backend and study lane**
- T20 (S): a study-lane run creates its doc at consent, updates it
  at each screen, sets completed, totals, trap flags,
  satisfaction, the run code, all in one doc.
- T21 (S): the declined-consent path creates nothing. The check is
  the absence, and absence is what an ethics review will ask about.
- T22 (S): the rules. A client doc cannot read a collection, can
  write and update its own doc only. Two scripted negative cases.
- T23 (M): admin lists, the CSV export opens, every row has the
  schema of PRD section 5's export list, delete by code removes the
  run and the table shows its absence, and the key from the console
  is not in the repo, checked by grep.
- T24 (M): the token generator outputs thirty, dated commit, sim
  and variant encoded, revocable by not sending. The commit date
  is the pre-registration date, and it is the one the research
  page shows.
- T25 (M): the whole study lane on a phone, fresh profile, one
  sitting: token in, consent, task, X-ray, code, delete. Logged.
- T26 (M): the cookie card, Accept and Decline equal weight,
  Decline still runs every sim, the register on ethics names
  exactly the three entries of PRD section 5, no more.

**P7 Closer**
- T27 (S): visitor sims 7 to 13, the T10 to T12 blocks each.
- T28 (M): the research page with zero runs says "collection in
  progress, 0 of 30" and nothing else that is not true. The gate is
  reading the page with an empty collection.
- T29 (S): the scatter shows its points, oldest last, the table
  twin has the same data, and the "awaiting study" region is
  present before data lands. No invented points is the check, and
  it is a scripted assertion on the data source, not a visual one.
  The points do not animate in, the minimal motion spec, they are
  where they are.
- T30 (M): keyboard-only pass through a sim to the X-ray, logged.
- T31 (M): screen reader pass on flight, one X-ray, one method
  page, logged in the AI log's verification section, the scope
  stated honestly.
- T32 (A): reduced motion off, zero content loss, the check is
  that the X-ray's information is identical with motion killed.
- T33 (A): high-contrast toggle holds 7:1 on paper, persisted.
- T34 (M): save-data switch, the two remaining motions (sim
  crossfade, hover) go instant, nothing else, on a throttled
  connection.
- T35 (M): the share card pasted into a plain editor is the
  numbers, not a link to a dashboard.
- T36 (M): the X-ray prints on A4, one page, the hairlines
  survive, check in print preview, not on paper, and note that.
- T37 (M): the replay, traps wearing the hot underline and
  two-word label, the notice question feeds the ranking field in
  the run doc, and the nuance line is on the page, "Knowing a
  tactic is not the same as resisting it."
- T38 (M): the whole-site dash grep returns zero, the AUDIT.md
  rule extended to `lab/`, logged with the count.

The rule that keeps work from being lost: a gate is not passed
until its test id is written in `APPENDIX_AI_LOG.md` with a date
and the model that ran it. An unlogged pass is a failed pass,
because a pass that cannot be shown to an examiner is not a
pass.

---

## 4. The test harness, one script, no sprawl

`verify_telemetry.py` already exists and the sim gates hang on it.
Extend it, do not fork it. Three additions, all in the same file,
because a second test script is where two truths start to live:

1. **Case blocks for sims 3 to 13**, the pattern of the existing
   flight block: the script knows what it clicked and what that
   should cost, reads the session record, fails on a missing rupee
   or a missing click. One block per sim, five runs each, the T10
   and T27 gates.
2. **The DOM diff between trap and control**, per sim: load both
   variants, serialize the screen tree, the diff is the traps and
   nothing else. This is the T10 control check, and it is the
   study's validity gate, not a style check.
3. **A negative case for the research page**: point the page at an
   empty collection, assert the text is "0 of 30" and the scatter
   has no points that are not labelled "awaiting study". The T28
   and T29 gates, scripted, so an eager model cannot decorate an
   empty state with a plausible-looking number.

Run it in CI on every commit to `lab/` and `catalogue/`. A red
build does not deploy. The deploy step is `build.py` for the
catalogue, the static build for `lab/`, and the two scripts green.
That is the entire pipeline. A pipeline with three steps is a
pipeline that will still be running on presentation day.

---

## 5. Design specification, expanded from the three references

The three sites you linked, and what they actually agree on, so the
spec is sourced and not invented:
- **ui.unlumen.com**: Inter as the single UI face, semantic tokens
  (foreground, background), card-based structure, no decoration
  that does not classify.
- **smoothui.dev**: Inter, one hot accent (their pink, ours the
  hot `#c2410c`), card components with real content, not icon
  blocks.
- **skiper-ui.com**: Inter, a near-black on white restraint,
  components doing the visual work, type doing the rest.

All three use Inter. That is the vote. Our display face stays the
design system's serif. The stack, locked:

| Role | Face | Use |
|---|---|---|
| Display | Playfair Display, or Georgia as the fallback, 40 and up | The thesis, the X-ray numbers, the method titles, the masthead |
| UI and body | Inter, 15 to 17px, line height 1.5 to 1.6 | Everything else, every card, every button, every sim screen |
| Numbers | The system mono, or JetBrains Mono if a webfont is allowed, 14px, tabular | Every figure on the site. A number in Inter reads as decoration. A number in mono reads as measured. That is the whole point of the project, set in type |

**The cards, the vocabulary, and the creative layer.** This is the
"as a graphic designer made it" requirement, and it is a card
system with one rule: a card is a specimen, not a container. Every
card answers "what is this, and where did it come from", and it
carries its own label, its own date, and its own state.

- **The company card**, on the audit pages and on home's evidence
  strip. The company's name in display, a hairline rule, the
  finding count in mono, the sector in small caps, and a single
  line drawing of the company's object, one stroke weight, no
  fill, so 75 cards read as a collection, not a wall. A line
  drawing of a diamond, of a burger, of a phone, drawn the same
  way, is the artistic move, and it is cheap: one SVG per sector,
  62 sectors down to about 30 distinct objects, reused across a
  sector's cards.
- **The method card**, on the catalogue and the mechanism hubs.
  The tactic name in display, the mechanism in one sentence, the
  year in mono, the legal chip as a bordered square, not a pill,
  and a 16:6 diagram slot that holds the mechanism's line
  drawing, one state, the same stroke weight as the company
  drawings, so the two card types sit in the same family.
- **The sim card**, on the hub. The task line, the study or
  visitor badge as a square flag, not a round one, and the
  duration in mono.
- **The trap card**, on the X-ray. The three states from PRD 3.4,
  the state square as the only filled shape on the page, because
  a filled square is the visual argument of the product, and
  every other shape is a hairline.
- **The evidence strip**, on home and research. Four rows, the
  thesis table, set like a ledger, in mono, with the year on the
  left and the "noticed today" column on the right, because the
  ledger is the honest form of a data claim, and a ledger is what
  the examiners should see on the first screen.

**The stamp, the unlock, the "fun" done soberly.** You asked for
things that appear as you learn, and the answer that does not break
the study: a **field notes ledger**, local only, never on the
participant path, that records which traps a visitor has run into
across their sims, one small stamp per caught or avoided trap,
set like a passport's stamps, in ink, with a date, and a line at
the end: "3 of 11 traps you met were still working on you." The
stamp is the only thing on the site that is earned, and it is
earned by attention, not by completion, which is the product's
actual subject. The badge is "all traps in this sim avoided",
shown once, in ink, not in gold, because gold is the language of
a casino, and the house style has no casino. Participant runs do
not feed the ledger, because a participant who collects stamps is
a participant who has been gamified, and the PRD's no-scores rule
on the study lane stands.

**The artistic register, named so the next model does not drift.**
Mid-century editorial: warm paper, a serif that has opinions, a
sans that has none, mono for the numbers, hairlines for the
structure, one stroke weight for every drawing, and the two
accents doing all the meaning. The references to look at, the
three you linked plus one for the card vocabulary: smoothui's
cards for the content rule, and the Swiss grid for the spacing,
because a card system without a grid is a pile. The movement is a
constraint, not a costume: no drop shadows above 1px, no glass,
no gradient, no rounded corner above 4px, because a pill shape is
the visual mark of a template, and the project studies templates.

**Readability, the colours added so text is easy to read.** The
design system's palette, with the reading contrast stated, because
warm paper is where text gets weak:
- Ink on paper, `#1a1815` on `#faf7f2`, about 13:1, the body text
  at 15 to 17px.
- Body brown on paper, `#4a453d` on `#faf7f2`, about 7:1, the
  comfortable reading colour, not the weak one.
- Muted for captions, `#8a8175`, 3.5:1, which passes large text
  only, so captions are 13px and up, never 11.
- Hot for traps, `#c2410c`, 4.9:1, passes at text size, and it is
  still the only warm colour on the page, so its meaning holds.
- Cool for results and "caught", `#0d7a6f`, 4.6:1, passes.
- The third accent, `#a16207`, for a state only, sparingly, per
  the design system's own rule, because three accents is the
  ceiling and the system says so.
- The background is paper, with a 2 percent grain if a texture is
  wanted, behind, never under, live text, and the grain is the
  colour-graded ground you asked for, done at the texture layer,
  not the text layer, because text on a pattern is where warm
  paper goes wrong.

The type colour rule: numbers are ink, captions are muted, body
is brown, and a number that needs a state is hot or cool, never
brown, because brown on a figure reads as a footnote, and a
footnote on the X-ray's two numbers would bury the product's
finding.

**The tint system, added 27 October: cards carry their own
information in colour, on a page that reads like an empty
notebook.** The page itself stays the warm paper, `#faf7f2`, with
a single light rule every 8 px only where a section needs a field
line, no random rules, no margin decoration. The rule is present
to carry a label, absent everywhere else. That is the notebook:
the structure is the faintest thing on the page, and the content
outweighs it.

The card tints, each one a wash of an existing accent, not a new
hue, so the palette stays two inks and a paper plus tints:

| Card | Tint, the wash | The information the tint carries |
|---|---|---|
| Method card, layer brand or story | Paper, no tint | The unremarkable, which is the point, these layers look ordinary on purpose |
| Method card, layer pricing or language | A three percent hot wash, about `#c2410c` at three percent on paper | Money and words are where the quiet layer hides, so the card says so before it is read |
| Method card, layer structure | A four percent cool wash | Deals, not screens, the tint separates the two card families in the catalogue |
| Method card, layer interface | A five percent hot wash, the strongest, with the hot hairline | The measured layer, the one the study runs, and the strongest tint is the right place for it |
| Company card | Paper, no tint, the sector drawing carries its distinction | 75 tinted cards would be a wall of colour, and the notebook rule is that a page with everything highlighted highlights nothing |
| Trap card, caught | A four percent cool wash | The reader dodged it, the cool ink that the design system already assigns to results |
| Trap card, unknown | Paper, no tint, the half-filled square is the marker | The hinge state gets no colour, because a colour would take a side, and this state is the one that has not |
| Trap card, hit | A five percent hot wash, the hot filled square | The interface got them, and it is the only filled shape on the page, per the card spec above |
| Sim card, study | A three percent cool wash | Part of the study, the cool family |
| Sim card, visitor | Paper | For a visitor, on purpose, the calm one |
| Evidence strip rows | No tint, mono on paper, the ledger rule under the header | A ledger that is tinted is a receipt, and the point is that it is a ledger |

The tints are washes, not fills: the same text colours sit on them,
and the contrast rule is re-run at the wash, not the pure paper.
At three to five percent the ink on paper figure, about 13:1, still
holds, and that is why the washes stay under five, a number the
check below uses.

**The readable sim palette, the second half of the revision.**
The sim storefronts run on phones, in daylight, by participants who
must not be distracted, and warm paper is where small text goes
weak. The sim ground is therefore not the paper, it is a plainer
one, and the sim keeps its ordinary-shop feel, which the flight
sim already does:
- Sim background: `#eef1f5`, the flight sim's existing grey,
  not the paper. The paper is the lab. The sim is the shop. A
  participant who notices the surface change has noticed the
  simulation, and noticing the simulation is not the point of the
  data.
- Sim text: `#1f2733` on `#ffffff` cards, about 13:1, the
  readable figure. Body `#54606f` on white is 4.9:1, passes, and
  is the flight sim's muted colour, already chosen by the file
  itself.
- The sim's one accent, the shop's own, stays the sim's blue
  `#15399b` for the shop's chrome, because a shop with the
  project's accent on its buttons has announced what it is, and a
  shop that announces what it is is not a shop. The project's hot
  and cool accents appear in a sim in exactly one place, the
  X-ray, which is not the shop, and everywhere else the sim is in
  its own palette.
- The lab chrome around the sim, the task brief card, the consent
  card, the footer, is paper and ink, so the register change is
  visible, the shop ends and the study begins, and the change of
  register is the change of meaning, stated in design.

The check, tied to T33's a11y gate: a contrast pass on the paper,
on each wash, and on the sim's three text pairs, at 15, 13 and 11
point, all at 4.5:1 or better, with the two known exceptions,
captions on paper at 3.5:1 large-text-only and the muted sim
colour at 4.9:1, both recorded on the pass. A wash that fails at
its tint drops to the next lower step, three, four, five percent,
not to a new colour.

---

## 6. The run, recalculated 29 October

The original version of this section dated the build to 27 to 31
October. Two days have passed, and STATUS.md has no passed lines,
so the plan is behind itself, and a plan that does not say that
out loud is the AUDIT.md failure, nine claims true when written
and false by the time the work finished. This is the recalculation,
and the two days left run the four models in parallel, because
the allocation was always for parallel tracks, and solo days were
the first version's error.

**What the deadline now means.** 31 October is the school's
deadline, and what it holds is fixed: a deployable app, the two
existing sims hosted, the catalogue hosted, the research page
honestly empty, and the slides screenshotted from the live
site. What it does not hold is the full study, and the plan says
so in the report's wording, "collection begins after the
presentation", because a study that starts the morning of the
presentation is a study whose numbers arrive after the examiner
has read the report, and the report says that, which is the same
as saying nothing. The pilot and the thirty participants run in
November, against the version that is deployed, not against a
branch.

**Day 1, 30 October, four parallel tracks.**

- Track A, Fable, all day: P2, `common.js` out of the two sims,
  the verify_telemetry gate unchanged. This is the day's
  load-bearing work. Every other track's new work hangs on it,
  and a track that starts before its dependency's gate has passed
  is rework, so tracks B to D start at the files P2 does not
  touch, and they do not merge into the sims until 16:00.
- Track B, Sonnet, all day: P1 shell on top of the existing two
  sim files unmodified, home, hub, hosting of the three catalogue
  pages, T1 to T3. The shell wraps the sims, it does not wait
  for common.js, because the wrap is the deadline item and the
  engine is the quality item, and both ship.
- Track C, Opus, all day: P6, Firebase, auth, the run lifecycle,
  the rules, the admin function, T20 to T23. No sim dependency.
  The study lane pages wait for the sim merge, because the lane
  must point at sims that pass their gate, not at sims that
  pass it tomorrow.
- Track D, Haiku, all day: the 404, the footer, meta, PWA
  manifest, the token generator, the citation copy buttons, T58
  and the T24 generator, which is the pre-registration commit
  when it runs, and it runs today, not tomorrow, because a
  hypothesis locked on the 31st is a hypothesis the study cannot
  claim to have been written before it started.
- 16:00, the merge: P2 lands, the two sims move onto common.js,
  verify_telemetry re-runs, and Fable reviews tracks B and D,
  the two that are not load-bearing but are user-facing.
- 18:00, the evidence row: the plan-versus-actual table gets its
  first three lines, P1, P2, P6, each with its one word for why
  the day differs from the plan, which is the reflection the
  meeting asked for, and it is written the same day, because a
  reflection written on the 31st is a justification, and the
  difference between the two is that one of them admits the
  slip.

**Day 2, 31 October.**
- 09:00 to 12:00, Opus: sims 3 and 4, study sims, each with its
  telemetry case block, T10 to T12 per sim. Sims 5 and 6 move
  to November, the cut list, and STATUS.md carries the two lines,
  dated, because a cut that is not written down is a cut that
  gets undone by the next session, which re-reads the plan, sees
  six study sims, and builds 5 and 6 on the 4th of November,
  two days into a study that is already running on four, and the
  data from the two late sims is not comparable with the early
  ones, because the early ones were run on a different version of
  the app. That is the specific harm of an unlogged cut.
- 12:00 to 15:00, Sonnet: the research page, the study lane, the
  cookie card, T28, the honest empty state, because the collection
  starts in November, the page must say so, and the page that
  says it is the page that is not embarrassed on the 31st.
- 15:00 to 17:00, Fable: the final pass, impeccable, the whole
  site, the dash grep, T38, and the one hour of the stranger
  read, a model that has not touched the project since P1,
  because a stranger who has read the plan is not a stranger.
- 17:00 to 18:00: deploy, the slides screenshotted from the live
  site, and STATUS.md's two passed lines for the day.

**November, the study, the order of it.**
1. The pilot on five, the day after the deadline, not before,
   because the pilot's job is to find the word a participant
   misreads, and a word found the morning of the 31st cannot be
   fixed without re-running the two sims' telemetry gate, which
   is a day of rework on presentation day. The pilot runs on the
   deployed version, and its findings are dated against the
   deploy commit, so a fix after the pilot is a version bump the
   report can name.
2. Sims 5 and 6, Opus, one day, with their gates, and the
   research page's empty region closes on the two late sims only
   if the early four have finished collection, because a scatter
   with six sims' points from two different app versions is two
   charts pretending to be one.
3. The token issue, the thirty, after the pilot fixes land,
   because a token issued against a version the pilot then
   changes is a hypothesis the pilot amended, and the whole
   weight of the pre-registration is that it did not.
4. Collection, three days. The analysis, one day, against the
   pre-specified outputs in PRD section 6. The visibility column
   of the 138 entries fills on the six study sims' tactics, and
   the other 114 stay null, because the column is null by
   design, and filling it with visitor telemetry would be the
   AUDIT.md's nine claims all over again, a number that looks
   measured and is not, and the difference is the project.

**The evidence, running through both days, from
`ATL_EVIDENCE_PLAN.md` section 5, not re-listed here.** The two
things that change on the recalculation: the C1 thought flow
diagram moves from the 28th to the 30th, the morning of Track A,
because it is drawn from the rejection table, which takes two
hours, and the 31st has no hours, so it is a person's morning,
not a model's task. And the indicator list from the school was
due on the 28th and is not in the repo, so it is the first
action of the 30th, before the specimens, because a specimen
that quotes an indicator the school does not use is an error the
examiner will see, and the fix on the 31st is a rewrite, and a
rewrite is not a thing that happens in the last two hours.

---

## 7. The no-work-lost ledger

Every package, at its gate, writes one line to a new
`STATUS.md` at the repo root: the package, the date, the gate's
test ids, the model that built it, the model that reviewed it, and
the next package's start condition. `STATUS.md` is the document
that answers "what is left" in one read, and it is the thing this
whole plan exists to make unnecessary to re-derive in a new
session, because a new session that cannot tell what is done will
redo what is done and miss what is not, and both failures look the
same from outside.

The rule for the ledger: a line is written when the gate passes,
not when the work is scheduled, and a scheduled line is a promise,
and this repo's history, the AUDIT.md's nine stale claims, is a
record of what promises do to a catalogue by the time it is
finished. A passed line carries a test id and a date. Any other
line is not a line.

---

End. The next artefact is P1's prompt: the guardrail block from
PRD section 10, plus this document's section 5 as the design
attach, and the ui-ux-pro-max skill named in the prompt body,
because a skill that is not named in the prompt is a skill the
model does not use.
