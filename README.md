# The Quiet Layer

MYP Personal Project. Panav K Bysani, Grade 10.
Measuring which parts of a shop people can actually see.

Deadline 31 October 2026.

## What is here

| Path | What it is |
|---|---|
| `catalogue/` | The catalogue. 138 persuasion methods, 75 company audits, 358 findings. `build.py` renders all three pages from the two JSON files and computes every number in the prose |
| `catalogue/index.html` | The methods, one entry each |
| `catalogue/companies.html` | The company audits |
| `catalogue/scorecard.html` | The one page a seller runs their own checkout through |
| `simulator/` | Two mock shops, each built twice. `verify_telemetry.py` is the instrument check |
| `index.html`, `assets/`, `sw.js`, `404.html` | The W1 shell: the router, the two themes, the sidebar system, the 15 routes. `make-web.py` assembles `web/` and writes the `vercel.json` and `firebase.json` |
| `writeup/` | `WRITE_UP.docx` is the report. `verify.py` runs before every delivery |
| `presentation2/` | The class presentation. Open `index.html`, press f |
| `design/DESIGN_SYSTEM.md` | Colours, type and layout rules for everything above |
| `uploads/` | The school's own documents. The binding ones |
| `archive/finch/` | The abandoned heat sink project. Not current |

## The documents that still matter

`BUILD_MASTER.md` (the document the build model executes, seven workstreams, read first),
`PRD.md` (the spec, reference),
`EXECUTION_PLAN.md` (the test matrix and design expansion, reference),
`STATUS.md` (what is done and what is next, read before starting anything),
`ATL_EVIDENCE_PLAN.md` (the supervisor meeting's evidence plan, specimen by specimen),
`THE_PLAN.md`, `PROJECT_DEFINITION.md`, `RESEARCH_BRIEF.md`,
`RULES_CORRECTIONS.md`, `CRITERION_A.md`, `MASTER_HANDOFF.md`.

## To rebuild anything

```
python3 catalogue/build.py                  # the three catalogue pages
python3 simulator/verify_telemetry.py       # the instrument check, SC4
python3 writeup/build_writeup.py            # the report
python3 writeup/verify.py                   # run this before handing anything in
python3 presentation2/build.py              # the slides
py make-web.py                              # assemble web/ for Vercel or Firebase
```

The shell is static: open `index.html` and it needs a server for the
History API routes, so `make-web.py` then a static host is the test
loop. `web/` is committed, the Vercel build has no dependencies, and
the Firebase deploy is `firebase deploy` on the `web/` folder.

## State, 6 October 2026

Criterion A is written. Success criteria 1, 2 and 3 are met. Criterion 4 has
passed once and will be rerun. Criteria 5 and 6 depend on participants and
have not started. The visibility column is empty in all 138 entries, which is
the whole point of the project and the only thing the remaining three weeks
are for.
