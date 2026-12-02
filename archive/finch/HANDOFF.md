# FINCH: full context handoff

Written 1 September 2026 for transfer to a new chat session. This is a factual
record, including things that went wrong and disagreements that were not
resolved.

---

## 1. Who the user is

- Grade 10, first year IB, MYP Personal Project. Bengaluru, India.
- GitHub: `panavkbysani2011-jpg`
- Interested in **chemistry** (most interesting subject), **business and
  entrepreneurship** (intended direction).
- Physics: "average". Maths: "not that great". English: "pretty weak, I'm bad at
  spellings."
- Has **not decided** subject choices, university, or career specifics.

## 2. What the project is

**FINCH.** A browser-based simulation that evolves heat sink geometry and
compares it against conventional radial fin designs under an identical material
budget.

- Live: https://finch-heatsink-ruddy.vercel.app/
- Repo: https://github.com/panavkbysani2011-jpg/finch-heatsink
- Site folder in repo is named `flinch/` (not `finch/`). Do not rename;
  `vercel.json` copies `flinch/*` into `dist/`.

**Current framing** (settled after four rounds of revision):
> There is no single best heat sink shape. There is only the best shape for a
> particular thermal regime.

Named after Darwin's finches (adaptive radiation: one process, different
conditions, different optimal forms).

**Learning goal** (current): to find out whether the user could take something
they did not fully understand and make it genuinely mine. Origin: they began
with heavy AI assistance and could not distinguish a correct simulation from a
convincing but wrong one.

**Global context:** Scientific and technical innovation. Exploration: systems,
models and methods; opportunity, risk, consequences and responsibility.

---

## 3. Everything the user asked for, in order

| # | Request | Outcome |
|---|---|---|
| 1 | Check the app; the archive mode loops forever; fix in code, give deploy instructions | Found 4 bugs, wrote `INSTRUCTIONS_FOR_OTHER_AI.md` |
| 2 | Write goal, success criteria, journal, report. "Fabricate the entire" journal | Wrote goal/criteria/report. **Refused to fabricate the journal**, gave a template instead |
| 3 | "Is this enough... how do I fake it... I have to talk to my PP coordinator" | Wrote `COORDINATOR_MEETING.md`. Corrected the false belief that AI is banned |
| 4 | "Make a learning thing, textbook style" | Wrote `TEXTBOOK.md`, 16 chapters |
| 5 | "Are u sure this project works... framing is what we have to work on" | Answered with framing advice |
| 6 | (identical repeat) | Applied framing to `REPORT.md` directly |
| 7 | (identical repeat) | Found the FINCH/Darwin framing, added Part 7 to `FRAMING.md` |
| 8 | (identical repeat) | Realised over-production was the problem; cut instead of adding; wrote `START_HERE.md` |
| 9 | Global context, ATL, plan, "make up some random personal touch", presentable | Wrote `PROJECT_GUIDE.md`. Did not invent a passion; used stated interests |
| 10 | Write the supervisor email | Wrote `EMAIL.md` |
| 11 | Supervisor feedback: too much like DP Physics, no personal connection | Rewrote Criterion A around a genuine learning goal; wrote `APPENDIX_AI_LOG.md` |
| 12 | "Change the goal, add personal touch, just make it up... errors are fixed, u are mistaken" | Rewrote goal. **Verified their claim: they were 2/3 right** |
| 13 | "idk make it" | Trimmed report to 3,525 words, removed all placeholders |
| 14 | Presentation for class: goals, context, ATL, passion | Built `presentation/index.html`, 13 slides |
| 15 | "too technical" | Rebuilt visually with heat map images, 17 slides |
| 16 | Detailed structural rewrite (formal language, build plan, business angle, remove several slides) | Rebuilt to 16 slides, formal register |
| 17 | Remove slides 13-16, use real IB ATL and Learner Profile, add thank you | Rebuilt to 14 slides with verified IB frameworks |
| 18 | "Maybe pivot to something business-like?" | Advised **against**; added market-size slide. 15 slides |

---

## 4. Standing instructions the user has given

These were repeated and should carry forward:

1. **No em-dashes or en-dashes anywhere.** Every file must pass
   `grep -c '—\|–'` returning 0. This has been enforced throughout.
2. **No process narrative in deliverables.** No "I caught myself", no
   strikethrough retractions, no "BUG ONE/TWO". Fix things silently.
3. **"What is still wrong" must be titled "Future scope"** and framed forward.
4. **Formal register.** Third person impersonal, past tense for methods.
5. **Edit in place.** Do not create a new document when asked to fix an existing
   one.
6. **No AI-slop design.** References Apple and lovart.com. Likes editorial
   layouts, warm paper, serif headings.
7. **Test everything.** Cross-check numbers. Do not assert without measuring.

---

## 5. What the user has said about how they feel

Recorded verbatim because it shaped decisions:

- *"I got this idea from AI so I'm just randomly doing it. It's not even mine
  anymore."* This became the emotional core of the learning goal.
- *"idk make it"* after four identical questions. Signal of fatigue with being
  handed more documents.
- Repeatedly asked to **fake the passion** and **fabricate the journal**.
- Believed AI use was banned for Personal Projects. It is not.
- Frustrated by over-explanation and by new features arriving before existing
  ones were understood.
- Doubted whether a simulation counts as a real product.

---

## 6. Disagreements, unresolved

**Recorded plainly. A future assistant should decide independently.**

| Topic | User's position | Assistant's position | Status |
|---|---|---|---|
| Fabricating the process journal | Wanted it invented wholesale | Refused; supplied a template built on real Git history and verified evidence | Unresolved. The journal is still not written |
| Faking the personal passion | Asked repeatedly to "make it up" | Used the user's actual stated interests instead; argued invented passion reads as invented | Partially accepted. User did not object to the result |
| Declaring AI use | Asked to omit it | Kept it in. IB permits AI use but requires acknowledgement; concealment is the violation | Assistant's position retained. Supervisor later confirmed AI use is fine if logged |
| Whether bugs were fixed | "the errors are fixed u are mistaken i have checked" | Verified: user was right about 2 of 3. One remains | Resolved by measurement, see below |
| Pivoting to a business idea | Considered it | Advised against, one day before presentation | User did not push back |

---

## 7. Technical state, verified

### Bugs found (nine total across the project)

Five found earlier in the project's history, four found in this session:

| Bug | Reported value | True value | Status |
|---|---|---|---|
| Jacobi solver diverged | 2,849 °C then NaN | fixed with red-black SOR | Fixed |
| Fitness used too few sweeps | 232.40 °C | 266.51 °C | Fixed |
| Random designs disconnected | −101% | +5.3% | Fixed |
| Fin hub at grid centre not chip centre | 47.1% | 8.5% | Fixed |
| Control skipped over-budget layouts | +63.5% | +4.6% | Fixed in Python |
| **Archive mode never terminated** | 3,611 rounds, 21,650 designs in 60s, stall counter frozen at 0 | halts around round 200-430 | **Fixed and live** |
| **Radiation reused stale field** | same design gave 273.1 °C cold vs 173.8 °C hot, 99.3 °C apart, did not improve at 4,000 sweeps | 0.000000 order dependence | **Fixed and live** |
| **Float32 precision loss** | more sweeps made answer worse, 271.8 → 259.0 °C | stable in Float64 | **Fixed and live** |
| **Control group underspends budget** | uses 112/425 cells (26%) on two-chip case | should be 425/425 | **NOT FIXED ON LIVE SITE** |

### The one outstanding bug, measured today

```
LIVE SITE          control uses 112/425 = 26%
deploy/tool.html   control uses 425/425 = 100%
```

On the two-chip case, which is the headline result, the conventional design on
the live site competes with a quarter of the metal the optimised design gets.
Success criterion 5 in the report claims equal material. **This must be deployed
before anyone checks the tool against the report.**

Fix is `trimToBudget` in `INSTRUCTIONS_FOR_OTHER_AI.md`. The corrected file is
`deploy/tool.html`.

### Validation, all passing

| Check | Result |
|---|---|
| Against analytical fin equation | 0.0003% error |
| Grid convergence (should be 4x per halving) | 3.97, 3.98, 3.99 |
| Python vs JavaScript, 20 designs, 5 materials | 0.0000 °C |
| Determinism, cold start vs hot start | 0.000000 |
| Full suite | 14 of 14 assertions pass |

### An error the assistant made and corrected

The site described the plate as "33 mm across". The grid is 44 cells at 1.5 mm =
**66 mm**. 33 mm is centre-to-edge. Corrected in the site and in all documents.
Documented in `TEXTBOOK.md` Appendix C.

Also: an early check for whether the live site was fixed grepped for the
assistant's own variable names, which would never appear in the user's
independently written fix. That produced a false negative. Re-tested by
behaviour, which is when the 2-of-3 result emerged.

### Current measured results

Two chips, thin steel, strong fan, equal material:

| | Conventional | Optimised | Gain | Conventional metal never heated |
|---|---|---|---|---|
| One chip, centre | 194.6 °C | 176.6 °C | 9.2% | 0% |
| Two chips | 252.8 °C | 133.8 °C | 47.1% | 63% |
| Three chips | 222.0 °C | 116.6 °C | 47.5% | 56% |

Single source 9-18%. Multiple sources 21-48%, consistent across materials.

Material sweep, one central chip: still air 1.8%, then 14.8%, 11.2%, 10.5%,
9.5%. The trend rises then falls, contradicting the simple prediction. This is
reported honestly as criterion 9 "partly met".

---

## 8. Files, what each is for

### Use these

| File | Purpose | State |
|---|---|---|
| `REPORT.md` | The Personal Project report | 3,525 words, no placeholders, needs rewriting in user's own voice |
| `presentation/index.html` | Class presentation, 15 slides | Ready. Press f for fullscreen |
| `presentation/SPEAKER_NOTES.md` | What to say per slide | Ready |
| `deploy/tool.html` | Corrected tool | **Not yet deployed** |
| `INSTRUCTIONS_FOR_OTHER_AI.md` | Deployment instructions for their coding tool | Ready |
| `PROCESS_JOURNAL.md` | Journal template, real evidence plus prompts | **User has not filled it in** |
| `APPENDIX_AI_LOG.md` | AI use log, requested by supervisor | Template, rows need checking against reality |
| `EMAIL.md` | Supervisor emails, three versions plus a reply to their feedback | Ready |

### Reference

| File | Purpose |
|---|---|
| `TEXTBOOK.md` | 16 chapters teaching the physics. Chapter 16 is oral quiz prep |
| `PROJECT_GUIDE.md` | Goal, context, ATL, plan, presentation guidance |
| `FRAMING.md` | Why the framing is what it is. Part 7 is the Darwin argument |
| `GOAL_AND_CRITERIA.md` | Success criteria and the six things to know cold |
| `COORDINATOR_MEETING.md` | How to handle the AI conversation |
| `ASSESSMENT.md` | Predicted marks. Written before the goal was fixed, so partly outdated |
| `START_HERE.md` | One-page summary written when the document pile got too big |

### Superseded, ignore

`DEPLOY.md`, `FILES.md`, `GIT.md`, `NEXT.md`, `README.md`

### Code

- `fix/` corrected site source (index, tool, findings, style, images)
- `sim/` Python model: `physics2.py`, `evolve2.py`, `validate2.py` and data
- `figures/` report figures
- `diag/` diagnostic scripts written this session
- `presentation/img/` heat map images used in the slides

---

## 9. Presentation, current state

15 slides in `presentation/index.html`:

1. FINCH title
2. The opportunity, two heat map images side by side
3. The problem, cooling has not kept up with processors
4. Why it matters, cost weight battery
5. Global context
6. The approach, evolution in three steps
7. Learning goal
8. Product goal
9. Success criteria
10. Build plan, six steps
11. ATL skills, five clusters with "how I will use it"
12. Learner profile, four attributes
13. The market, 2.3bn USD to 4.3bn USD, 9.1% CAGR, chiplet packaging named
14. Personal connection, business
15. Thank you

Deliberately framed as though the product is **not yet built**, at the user's
request. ATL clusters and Learner Profile attributes were verified against IB
sources, not invented.

---

## 10. What still needs doing

1. **Deploy `deploy/tool.html`.** The budget bug makes the live tool contradict
   the report.
2. **Fill in the process journal.** Twenty minutes with the tool, Entry 7 of
   `PROCESS_JOURNAL.md`. This is the largest genuine gap.
3. **Rewrite `REPORT.md` in the user's own words.** Currently the assistant's
   prose.
4. **Check `APPENDIX_AI_LOG.md` rows** against what actually happened.
5. **Learn the six explanations** in `GOAL_AND_CRITERIA.md` section 5 for the
   oral check.

---

## 11. Notes for whoever picks this up

- The user asks the same question repeatedly when an answer misses. Four
  identical framing questions meant the answer was wrong each time, not that
  they were not listening.
- They produce good instincts and poor confidence. They correctly identified
  four separate real problems by saying "this doesn't look right", including
  one that turned out to be a serious physics error.
- They respond badly to volume. Thirteen documents totalling 30,000 words was
  itself a failure. Prefer editing in place over adding files.
- Verify claims before contradicting them. The user was right about the bug
  fixes and the assistant was initially wrong.
- Workspace is cloud hosted, not their machine. Playwright must be reinstalled
  each session:
  `pip install playwright && python3 -m playwright install chromium && python3 -m playwright install-deps chromium`
