# The plan

Six weeks. Adjust if your deadline is tighter, and see the cut list at the end.

---

## What blocks what

Three things can start immediately. Two are blocked.

| Task | Blocked by | Can start |
|---|---|---|
| Catalogue | nothing | now |
| Simulator build | nothing | now |
| Scatter plot | catalogue entries existing | week 3 |
| Pilot testing | simulator working | week 4 |
| **Data collection** | **ethics answer + simulator** | week 5 |
| Report | everything above | week 5 |

The ethics answer is the only thing that can stop the project dead, and it is the
one thing you cannot speed up once you need it. Send that email before anything
else.

---

## Week 1: foundations

**Goal by end of week:** catalogue structure locked, 15 entries written, ethics
question sent.

| Day | Task | Who |
|---|---|---|
| 1 | Send the ethics email | You |
| 1 | Lock the catalogue entry template | Me |
| 1 | Start the journal, one page, dated | You |
| 2 to 3 | I write 10 model entries across all six layers | Me |
| 3 | You verify those 10 against the sources, correct anything wrong | You |
| 4 to 7 | You write 5 more using the template | You |

**Ethics email, send this:**

> I want to collect anonymous behavioural data from about 30 people, mostly
> students, using an online simulation. No names or identifying information are
> collected. Does this require ethics approval or consent forms at our school,
> and is the position different for participants under sixteen?

**Deliverable at end of week 1:** template plus 15 entries, ethics question in
someone's inbox.

---

## Week 2: the first scenario

**Goal by end of week:** flight booking simulation working end to end, telemetry
verified.

This is the riskiest component. Build it completely before touching anything
else, so that if the tracking does not work you find out in week two and not
week five.

**What gets built:**

| Screen | Content | Trap embedded |
|---|---|---|
| 1 | Search results, fare shown as ₹4,200 | Anchor set low |
| 2 | Flight selection | None, builds commitment |
| 3 | Seat selection | Free option hidden behind "skip for now" |
| 4 | Add-ons | Travel insurance pre-checked at ₹399 |
| 5 | Payment | Convenience fee ₹350 appears only here |

**Telemetry recorded per participant:** every click, time on each screen, final
total, whether each trap was avoided, satisfaction rating taken before the
reveal.

**Verification step, do not skip.** Run the scenario manually five times, write
down by hand what you clicked, then compare against what the system recorded. If
they do not match, the data is worthless and everything after this is wasted.

**Deliverable:** one working scenario plus five verification runs showing the
recorded data matches reality.

---

## Week 3: scale up

**Goal:** all three scenarios, control versions, catalogue past halfway.

| Task | Who |
|---|---|
| Electronics scenario, decoy pricing | Me |
| Subscription cancellation scenario, friction | Me |
| Control versions of all three, traps removed | Me |
| Catalogue entries 16 to 55 | You |

**Critical detail on the control versions.** They must be identical to the trap
versions in every way except the traps themselves. Same products, same prices,
same wording, same number of screens. If anything else differs, any difference
you measure could be caused by that instead, and the comparison proves nothing.

**Deliverable:** six versions total, three with traps and three without.

---

## Week 4: integrate and pilot

**Goal:** everything joined up, tested on real people, problems fixed.

| Task | Who |
|---|---|
| Link every trap in the simulator to its catalogue entry | Me |
| Build the age against visibility scatter plot | Me |
| Catalogue entries 56 to 100 | You |
| Pilot on five people, watch them use it | You |
| Fix whatever confused them | Both |

**How to run the pilot properly.** Sit with each person. Say nothing. Watch
where they hesitate, where they misread something, where they ask a question.
Write it down. Do not explain, because during the real study you will not be
there to explain.

Five pilot users will find almost every problem that thirty would.

**Deliverable:** integrated product, pilot notes, revised version.

---

## Week 5: collect

**Goal:** 25 to 30 usable responses.

| Task | Detail |
|---|---|
| Assign participants randomly | Odd birthdays get traps, even get control. Simple and unbiased |
| Recruit | Class, year group, family, school groups |
| Monitor | Check responses are arriving complete, not abandoned halfway |

**Target 35 to get 30.** Some will abandon partway, some will click through
without reading. Budget for losses.

**Deliverable:** a spreadsheet of results.

---

## Week 6: analyse and write

| Task | Who |
|---|---|
| Analysis: detection rate per tactic, group comparison | Me, with you |
| The visibility ranking | Both |
| Report drafting, section by section | You with Gemini |
| Report checking against criteria | Me |

**The three numbers you are looking for:**

1. **Per tactic:** what percentage of people fell for it, and what percentage
   noticed it. Those two numbers give you the ranking.
2. **Group difference:** mean spend with traps against mean spend without. That
   is what the traps cost people.
3. **The satisfaction gap:** how many rated themselves satisfied while having
   overspent. That is the third person effect appearing in behaviour.

---

## The split, so it is clear

**You do:** ethics email, journal, verifying my catalogue drafts, writing most
of the catalogue entries, recruiting, running the pilot, running the study,
writing the report.

**I do:** simulator code, catalogue structure and templates, model entries,
scatter plot tool, analysis scripts, checking your report against the criteria.

That split is declarable, it is honest, and the parts that carry your marks stay
yours.

---

## The catalogue entry template

Every entry gets these twelve fields. Short is fine, 80 to 120 words total.

```
TACTIC NAME
Layer:         brand / language / pricing / structure / interface / story
Mechanism:     which cognitive bias it exploits
How it works:  two or three sentences
Origin:        who invented it, when, for whom
Ancestor:      what older tactic it descends from
Global example
Indian example
Potency:       from published research, or "untested"
Visibility:    from your study, or "not measured"
Legal in India: legal / grey / banned, with CCPA reference if banned
Source
```

---

## If you run short on time

Cut in this order. Each cut costs something, listed honestly.

| Cut | Saves | Costs |
|---|---|---|
| Three scenarios down to two | 4 days | Less data, still a valid study |
| 100 entries down to 60 | 5 days | Thinner catalogue, same argument |
| Scatter plot uses published data only | 2 days | Weaker, since your own visibility data is the original bit |
| Study down to 20 participants | 3 days | Findings become indicative rather than conclusive. Say so |

**Do not cut:** the control versions, the telemetry verification, or the pilot.
Those three are what make it a study rather than a demo.

---

## Today, three things

1. Send the ethics email. Two minutes.
2. Tell me to start on either the catalogue template or the flight scenario.
3. One page in the journal, dated.

Then we go.
