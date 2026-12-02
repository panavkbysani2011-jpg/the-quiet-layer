# Visuals and specimens plan

The exemplar your teacher gave you had roughly twenty numbered specimens. You
currently have almost none labelled. This is the single biggest gap in your
portfolio, and it is fixable in an afternoon.

**Why it matters.** Criterion B asks you to explain how ATL skills were applied
"with specific examples or evidence". A specimen is that evidence. Without them
you are asserting; with them you are demonstrating.

---

## Naming convention

Number specimens by the criterion they support: `A1, A2...` for Planning,
`B1, B2...` for Applying Skills, `C1, C2...` for Reflecting.

Every specimen needs a caption in this format:

> **Specimen B4.** Validation output showing agreement with the analytical fin
> equation to 0.0003 percent.

Reference them inline in the text: `(Specimen B4)`. Never include an image you
do not refer to.

---

## Specimens you can produce from what already exists

### Criterion A, Planning

| ID | What | Where it comes from |
|---|---|---|
| A1 | Project planner Gantt chart | `design/planner.png`, edit dates first |
| A2 | Success criteria table, all nine | `GOAL_AND_CRITERIA.md` |
| A3 | Conduction length table with the prediction | `REPORT.md`, physical idea section |
| A4 | Early sketch of the idea | **You must draw this.** Paper and pen |
| A5 | Screenshot of the research sources | Your browser, the five references |

### Criterion B, Applying Skills

| ID | What | Where it comes from |
|---|---|---|
| B1 | Two designs side by side, two chips | `presentation/img/two_human.png` and `two_grown.png` |
| B2 | Same comparison, one central chip | `presentation/img/one_human.png` and `one_grown.png` |
| B3 | Validation results table, 14 assertions | `REPORT.md` |
| B4 | Grid convergence figure | `figures/fig1_validation.png` |
| B5 | Correction log, nine errors with before and after | `REPORT.md` errors table |
| B6 | Screenshot of the tool running | Open the tool, press Evolve, screenshot mid-run |
| B7 | Screenshot of the code | Your editor, showing the solver |
| B8 | Source evaluation table (see OPVL below) | **You must write this** |
| B9 | Git commit history | `git log`, screenshot it |
| B10 | Photograph of your workspace | **You must take this** |

### Criterion C, Reflecting

| ID | What | Where it comes from |
|---|---|---|
| C1 | Evaluation table, product scored against each criterion | **You must write this**, template below |
| C2 | Results table across layouts | `REPORT.md` |
| C3 | The still air result where the conventional design wins | `REPORT.md` |
| C4 | Journal extract, handwritten | **You must write this** |
| C5 | Supervisor feedback email | Your inbox, screenshot it |

Roughly two thirds already exist. Five need making, and none take long.

---

## OPVL source evaluation, Specimen B8

The exemplar used this and it earns Research marks. Build the same table for
your five references.

| Source | Origin | Purpose | Value | Limitation |
|---|---|---|---|---|
| Incropera and DeWitt, *Fundamentals of Heat and Mass Transfer* | Standard university engineering textbook, widely used | To teach heat transfer fundamentals | Provides the fin equation and all material properties from an authoritative source | Written for undergraduates, so some derivations were beyond me |
| Bar-Cohen and Rohsenow (1984), *Journal of Heat Transfer* | Peer reviewed research paper | To establish optimum plate spacing in natural convection | Basis of my channel starvation model | Assumes flat parallel plates, not the irregular shapes my optimiser produces |
| Mouret and Clune (2015), arXiv | Computer science preprint by researchers in evolutionary computation | To introduce the MAP-Elites algorithm | Gave me the quality diversity method | Not peer reviewed at time of posting |

Fill in the remaining two yourself.

---

## Product evaluation table, Specimen C1

The exemplar scored its product against each criterion with an achievement level
and a comment. This is where Criterion C strand ii marks live. Build this:

| Criterion | Standard achieved | Level | Evidence and comment | What I would change |
|---|---|---|---|---|
| Physically accurate | Matches the analytical solution to 0.0003 percent | 8 | Specimen B3 | Nothing |
| Grid independent | Error falls by 3.97, 3.98, 3.99 against a theoretical 4 | 8 | Specimen B4 | Nothing |
| Deterministic | Same input gives identical output | 7 | Was 99.3 C order dependent until corrected | Should have tested this earlier |
| Language independent | Two implementations agree to 0.0000 C | 8 | Specimen B3 | Nothing |
| Fair comparison | Both designs use 425 cells | 6 | The control initially used only 63 percent of its allowance | Should have checked the control as carefully as the optimiser |
| Terminates | Halts after no improvement | 7 | Ran indefinitely until corrected | Needed a stopping rule from the start |
| No installation | Runs in any browser at 412 px width | 8 | Specimen B6 | Nothing |
| Reproducible | Code and data public | 8 | Repository link | Nothing |
| Predicted trend appears | Direction confirmed, relationship not monotonic | 5 | Gain rises then falls | Prediction was too simple |

Giving yourself 5 and 6 on two criteria is deliberate. A table of straight 8s
reads as uncritical and scores worse.

---

## Images you must make yourself

These five are what will make the portfolio feel like yours rather than
generated. None take more than twenty minutes.

**1. An early sketch (A4).** Draw the problem on paper. A square plate, a chip
in the middle, fins going out, arrows for heat. Add a second sketch with two
chips and a question mark. Photograph it. It does not need to be neat, in fact
neatness makes it less believable as an early sketch.

**2. Your workspace (B10).** A photograph of wherever you actually worked.
Laptop, desk, notes, whatever it genuinely looks like.

**3. The tool running (B6).** Open the tool, set two chips and thin steel, press
Evolve, and screenshot it partway through so the graph is visibly moving.

**4. A handwritten journal page (C4).** One page in your own handwriting, dated,
recording what you observed when you ran the experiments. This is the single
most convincing document in any portfolio because it cannot be generated.

**5. Your Git history (B9).** Run `git log --oneline` and screenshot it. Dated
proof of work over time.

---

## Where each visual goes

| Section | Visuals |
|---|---|
| Cover page | Title, your name, the two designs side by side |
| Criterion A | A1 planner, A2 criteria table, A3 prediction table, A4 sketch |
| Criterion B | B1 and B2 comparisons, B3 validation, B5 corrections, B6 tool, B8 sources |
| Criterion C | C1 evaluation table, C2 results, C4 journal page |
| Appendix | AI use log, full bibliography, remaining specimens |

Aim for one visual roughly every page and a half. More than that and the text
gets lost; fewer and it reads as a wall of words.
