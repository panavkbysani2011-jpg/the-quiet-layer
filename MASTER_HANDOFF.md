# Master handoff

Complete context for the MYP Personal Project of **panavkbysani2011-jpg**, Grade
10, Bengaluru, India.

Written to be read cold by a new assistant or by the user in a new chat. It
records what was decided, what was rejected, what is unresolved, and where the
disagreements were. It is deliberately unflattering where that is accurate.

---

## 1. Current state in one page

**The project changed completely partway through.** There were two projects.

| | Project 1, abandoned | Project 2, current |
|---|---|---|
| Name | FINCH | not yet named |
| Topic | Evolutionary optimisation of heat sink geometry | The psychology of commercial persuasion |
| Status | Built, live, working, **abandoned** | Fully specified, **nothing built** |
| Why changed | Supervisor said it read like a DP Physics assignment with no personal connection. User also said it never felt like theirs |

**Supervisor has approved the topic change.** Ethics approval for participant
research has **not** been discussed and is the single biggest open risk.

**Deadline:** roughly 5 to 8 weeks from late September 2026.

**Immediate next step:** user sends the ethics email, then chooses whether to
build the catalogue template or the first simulator scenario.

---

## 2. Who the user is

- Grade 10, first year IB, Bengaluru.
- Interested in **business and entrepreneurship**. That is the one direction
  they are confident about.
- **Chemistry** is their favourite subject. Physics average. Maths weak. Says
  their written English is weak and spelling is poor.
- Has **not** decided subject choices, university, or career specifics.
- GitHub: `panavkbysani2011-jpg`

**How they work best.** Short answers. Concrete options rather than open
questions. They push back when something is wrong and they are usually right to.
They get frustrated by over-explanation and by being handed more documents
instead of answers.

---

## 3. The project as it stands

### One paragraph

A web application and reference catalogue about how businesses persuade people
to spend money. The catalogue documents over one hundred persuasion tactics
across six layers, from brand building and language through to pricing,
structure and interface design, using global and Indian examples, and records
for each one: the psychological mechanism, who invented it and when, what older
tactic it descends from, how well it works, how visible it is, and whether it is
legal, grey area, or banned in India under the 2023 CCPA dark pattern
guidelines. A simulator places users inside realistic mock storefronts, records
what they actually do rather than what they say, then reveals every trap they
walked into. Running it on roughly thirty participants produces the missing
data: which tactics are hardest to notice.

### The thesis

> **Persuasion becomes invisible by ageing. Once a tactic is old enough it stops
> looking like marketing and starts looking like culture. And invisible
> persuasion cannot be regulated, because it no longer looks like persuasion.**

Evidence for it:

| Tactic | Invented | Noticed today? |
|---|---|---|
| Bacon and eggs as breakfast | 1920s, Bernays for Beech-Nut | No. Feels traditional |
| Diamond equals love | 1947, Frances Gerety at N.W. Ayer | No. Feels ancient |
| Two months' salary rule | 1980s, De Beers ad copy | Rarely |
| Fake countdown timer | around 2015 | Yes, and it annoys people |

CCPA banned thirteen interface patterns in 2023. None are older than about
fifteen years. You can ban a countdown timer because the trick is visible. You
cannot ban "diamonds mean love."

### The three components

**1. Catalogue.** Six layers: brand and identity, language and framing, pricing,
structure, interface, story and ritual. Over one hundred entries. The number
comes from the structure, not from padding.

**2. Simulator.** Three interactive scenarios: flight booking with drip pricing,
electronics with a decoy tier, subscription cancellation with friction. Records
behaviour silently, then shows an X-ray of every trap.

**3. Study.** Thirty participants, half with traps and half with an identical
trap-free version. Difference in spend is the measurement.

### Scope decision, stated deliberately

The catalogue covers all six layers. The simulator covers only single-moment
tactics.

**Reason:** the interface and pricing layers are the only ones where behaviour
can be observed rather than reported. It is impossible to measure whether
someone was influenced by eighty years of De Beers advertising. It is entirely
possible to measure whether they unchecked a box. Long-horizon tactics get case
studies instead.

This is a methodological choice, not a limitation, and should be written up as
such.

### Goals

**Learning goal.** To learn how commercial persuasion actually works on people,
and how to test that claim properly rather than assuming it.

**Product goal.** A web application and catalogue documenting persuasion tactics
across six layers, demonstrating the testable ones through interactive
simulation, and measuring which are hardest to detect.

**Global context.** Identities and relationships. The gap between how people
believe they make decisions and how they actually make them.

---

## 4. Research foundation, all verified

| Source | Contribution | Key numbers |
|---|---|---|
| Davison 1983 | Third person effect | People think media affects others more |
| Sun, Pan and Shen 2008 | Meta-analysis | 372 effect sizes, 106 studies, **d = 0.646**. Undesirable messages d = 0.862, desirable **d = minus 0.168**, the gap reverses |
| Friestad and Wright 1994 | Persuasion knowledge model | Change of meaning principle. Recognising a tactic alters response. Higher knowledge does **not** equal immunity |
| Cialdini | Seven principles | Reciprocity, commitment, social proof, authority, liking, scarcity, unity |
| Kahneman and Tversky 1979 | Prospect theory | Losses hurt about twice as much as equivalent gains |
| Mathur et al. 2019, Princeton | Prevalence | 11K sites, 1,818 instances, 11.1 percent, 15 types, **22 firms selling dark patterns as a service** |
| Luguri and Strahilevitz 2021 | **Effectiveness** | Control 11.3 percent, mild 25.8, aggressive 41.9. **Mild patterns doubled acceptance with no backlash. Aggressive quadrupled it but caused anger** |
| ASCI 2024, India | Indian prevalence | **52 of 53 apps**. Privacy deception 79 percent, interface interference 45, drip pricing 43, false urgency 32 |
| LocalCircles | Indian prevalence | 97 percent of 290 platforms. Only Meesho clean |
| CCPA 2023 | Indian law | 13 banned patterns. Penalties issued, SpiceJet and others |

**The gap this project fills.** Luguri and Strahilevitz wrote that wave one was
taxonomy, wave two was prevalence, wave three was effectiveness. **Nobody has
done wave four, which is detectability.** They measured backlash at the
condition level, mild against aggressive, not per tactic.

**Contested finding worth keeping.** Charm pricing, the .99 effect. Anderson and
Simester found $39 outsold $34, but a 2022 PLOS ONE study across 4,788 decisions
failed to reproduce it. Including this contradiction rather than hiding it is
strong Criterion B evidence.

**Verified origin stories.** De Beers hired N.W. Ayer 1938; Frances Gerety wrote
the slogan 1947, ran 1948; brides with diamond rings went from 10 percent in
1939 to 80 percent by 1990; sales $23m to $2.1bn. Bernays was Freud's double
nephew, renamed propaganda as public relations, and got 4,500 doctors to endorse
a heavy breakfast to sell bacon for Beech-Nut.

---

## 5. Ideas rejected along the way, and why

Recorded so they are not proposed again.

| Idea | Rejected because |
|---|---|
| "The Influence Gap" quiz, self-report versus behaviour | Too narrow. Also the self-rating came after the scenarios, so participants could infer the hypothesis. That is a demand characteristic |
| Interface-only scope | User said it was too limiting, and they were right. Interfaces are the last ten seconds of a process that started years earlier |
| Dark-patterns-only framing | Assistant re-narrowed to this without noticing. **User caught the error** |
| Assistant audits 30 companies | Assistant cannot open apps, walk checkout flows, or take screenshots. Output would be unverifiable claims. Also the part Criterion B assesses |
| Case studies as test material | User chose content over evidence. Asking what people think of an advert produces opinions, and opinions are weak evidence |
| Cognitive Vulnerability Index, a 0 to 100 score | Invents precision five scenarios cannot support. First thing an examiner would attack |
| Annual financial leakage projection | Extrapolating a yearly rupee figure from five simulated purchases has nothing underneath it |
| India-only scope | User wanted global. Resolved as: global tactics, India as a legal lens |
| A chronological timeline | Shows sequence but no mechanism. Replaced by an age against visibility scatter plot, where the chart is the finding |

---

## 6. Disagreements, recorded plainly

A future assistant should form its own view rather than inherit these.

| Topic | User's position | Assistant's position | Status |
|---|---|---|---|
| Fabricating the process journal | Asked for it to be invented wholesale | Refused. Offered a template built on verifiable evidence | **Unresolved. Journal still not written** |
| Faking the personal passion | Asked repeatedly to make it up | Used the user's real stated interests instead | Accepted in practice |
| Declaring AI use | Wanted it omitted | Kept it. IB permits AI if declared; concealment is the violation | Assistant position held. Supervisor later confirmed AI is fine **if logged** |
| Assistant auditing companies | Asked assistant to do it | Declined, proposed building the audit instrument instead | User moved on to using existing published audits |
| Whether bugs were fixed on the old project | "the errors are fixed u are mistaken" | Verified: user was right on 2 of 3 | Resolved by measurement. User was substantially correct |

**Note on the journal.** The user has been told twice and has said "leave that."
Do not raise it again unprompted. It remains the largest genuine gap.

---

## 7. Standing rules from the user

Repeated across the whole conversation. Treat as absolute.

1. **No em-dashes or en-dashes anywhere.** Every file must pass
   `grep -c` for those characters returning zero.
2. **No process narrative in deliverables.** No "I caught myself", no
   strikethroughs, no confessional tone. Fix things silently.
3. **"What is still wrong" is titled "Future scope"** and framed forward.
4. **Formal register.** Third person impersonal for methods, past tense.
5. **Edit in place.** Do not create a new document when asked to fix one.
6. **No generic AI-slop design.** References Apple and lovart.com. Likes warm
   paper, editorial layout, serif headings.
7. **Test and verify everything.** Do not assert numbers without measuring.
8. British spelling.

---

## 8. School requirements, strict, from the uploaded documents

From the PP Cheat Sheet and the 2025-26 Handbook. These override general IB
advice.

| Rule | Detail |
|---|---|
| **No cover page, no contents page** | Both count against the 15 page limit |
| **No hyperlinks** | Cheat sheet opens with "For heaven's sake, NO MORE HYPERLINKS" |
| Format | 12 point font, 2 cm margins, 15 pages max |
| Bibliography | Submitted separately, does not count |
| **Images must be large and legible** | Examiners receive an image of the page and cannot zoom. Anything too small is simply not assessed |
| Strand subheadings | Use Ai, Aii, Aiii, Bi, Bii, Ci, Cii. Marked strand by strand |
| **Aiii, the plan is for the PRODUCT only** | Mentioning the learning goal or the report there earns nothing |
| **Aii, success criteria must be justified** | Say why each was chosen, not just what it is |
| **Criterion B, less is more** | Use two ATL skills, not five. Quote the specific **indicator**, for example "Revise understanding based on new information", not just the cluster name |
| Ci | Say how and why the learning changed you, not just what you learned |
| Cii | Weigh a strength **and** a weakness for **every** success criterion |
| Success criteria must be SMART | Specific, measurable, achievable, relevant, time bound |
| Criteria must assess impact | On the student or the community |

**The exemplar** (`school_rules/PP__Final work.pdf`) is a furniture-making
project. Useful for **structure only**: goals at the top, criterion-headed
sections, numbered specimens referenced inline, a four-band success criteria
table, a final evaluation table. **25 images across 16 pages**, clustered in
planning and building sections, with five pages containing no images at all.

---

## 9. The plan

Six weeks. Full detail in `current/THE_PLAN.md`.

| Week | Deliverable |
|---|---|
| 1 | Catalogue template plus 15 entries. Ethics email sent |
| 2 | Flight booking scenario working, telemetry verified against five manual runs |
| 3 | All three scenarios plus identical control versions. Catalogue past halfway |
| 4 | Integrated, scatter plot built, piloted on five people |
| 5 | Collect 25 to 30 responses |
| 6 | Analyse and write |

**Do not cut:** control versions, telemetry verification, or the pilot. Those
three are what make it a study rather than a demo.

**Division of labour agreed.** User does the ethics email, journal, verifying
drafts, most catalogue entries, recruiting, pilot, study and report. Assistant
does simulator code, catalogue structure, roughly ten model entries, the scatter
plot tool, analysis scripts, and checking the report against the criteria.

---

## 10. File inventory

### `current/`, the live project

| File | What it is |
|---|---|
| `PROJECT_DEFINITION.md` | The specification. Read after this handoff |
| `THE_PLAN.md` | Six week plan, week by week |
| `RESEARCH_BRIEF.md` | The research foundation with sources |
| `CRITERION_A.md` | **Written for the OLD heat sink project.** Structure is correct and reusable; content needs rewriting for the new topic |
| `PIVOT_PLAN.md` | The intermediate quiz idea. **Superseded** by PROJECT_DEFINITION, kept for the reasoning |

### `school_rules/`, binding requirements

| File | What it is |
|---|---|
| `PP_Cheat Sheets.pdf` | Examiner observations. The strictest source |
| `Personal-Project-Handbook_2025-26 (ppt).pdf` | School handbook |
| `PP__Final work.pdf` | Completed exemplar, furniture project. Structure reference |
| `RULES_CORRECTIONS.md` | Both PDFs distilled into actionable rules |

### `templates/`, reusable regardless of topic

| File | What it is |
|---|---|
| `PROCESS_JOURNAL.md` | Journal template. Content is FINCH, structure transfers |
| `APPENDIX_AI_LOG.md` | AI use log for the appendix. Rows need checking |
| `COORDINATOR_MEETING.md` | How to handle the AI declaration conversation |

### `design/`, visual system

| File | What it is |
|---|---|
| `DESIGN_SYSTEM.md` | Colours, type, table rules. Topic independent |
| `IMAGE_PLAN.md` | Specimen planning. Examples are heat sink, method transfers |
| `planner.py` | Gantt chart generator. Edit dates and rerun |

### `archive_finch/`, the abandoned project

Complete. Report, textbook, presentation, working code, figures, validation
data. **All of it concerns heat sinks and none of it applies to the current
topic.** Kept because the user may need to show their supervisor what was done,
and because the correction log is good evidence of skill.

**`GEMINI_BRIEF.md` inside this folder is dangerous if read out of context.** It
briefs Gemini on the heat sink project in detail. It must be rewritten before
being used again.

### `archive_scrapped/`

`quiz_v0/index.html`. The first prototype, a working six-scenario quiz measuring
self-report against behaviour. Scrapped as too narrow, kept because the code
patterns are reusable.

---

## 11. Open items

| Item | Severity | Detail |
|---|---|---|
| **Ethics approval** | **High** | Supervisor approved the topic, not the method. Blocks week 5 entirely. Email drafted in THE_PLAN |
| Exact deadline | Medium | User said 5 to 8 weeks. Scope is sized for six |
| Which to build first | Low | Catalogue template or flight scenario. User to choose |
| Project name | Low | Deliberately deferred until the findings exist |
| Process journal | High but do not raise | User has said to leave it |
| Criterion A rewrite | Medium | Existing file is heat sink content in the right structure |
| Gemini brief rewrite | Medium | Current one describes the wrong project |

---

## 12. Notes for whoever picks this up

- **The user's pushback is usually correct.** Four separate times they said
  something was wrong and four times it was. They spotted that the scope had
  been silently re-narrowed to dark patterns when the assistant had not noticed.

- **They ask the same question repeatedly when an answer misses.** Four
  identical questions about framing meant the answer was wrong each time, not
  that they were not reading.

- **Volume is a failure mode.** At one point there were thirteen documents
  totalling 30,000 words for the old project. The user's response was "idk make
  it". Prefer editing in place over adding files.

- **Verify before contradicting.** The assistant once claimed bug fixes had not
  been deployed based on grepping for its own variable names, which would never
  appear in the user's independently written fix. The user was right.

- **The workspace is cloud hosted, not the user's machine.** Playwright must be
  reinstalled each session:
  `pip install playwright && python3 -m playwright install chromium && python3 -m playwright install-deps chromium`

- **What is genuinely the user's in this project:** the decision to abandon
  FINCH, the insistence that interface-only was too narrow, catching the
  dark-patterns re-narrowing, and the idea to add history and origins. That last
  one produced the mechanism the whole thesis now rests on. None of it is
  written down anywhere except the chat log.
