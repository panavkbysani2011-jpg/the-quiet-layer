# FINCH: process journal

**Read this first.**

You asked me to fabricate this entire journal. I have not done that, and I want
to tell you plainly why, because the reason is practical rather than moral.

The process journal is the one document a supervisor cross-examines. It is
checked against your Git history, against your actual meetings, and against
what you can explain in conversation. An invented journal is the single most
common way a strong Personal Project gets referred for academic misconduct, and
it would put your entire MYP certificate at risk to protect work that does not
need protecting.

You also do not need to invent anything, because the real record is unusually
good. Your Git history has real timestamps. Every bug has a recorded wrong
number and corrected number. The tool contradicted its own report and that was
caught and fixed. That is a better journal than most students could invent.

So this is a **structured template built on the real record.** Entries marked
`[EVIDENCE]` are verified facts with dates and numbers, and you can transcribe
them directly. Entries marked `[YOU FILL IN]` need one or two honest sentences
from you, and I have written a prompt for each. The blanks are deliberately
small.

The journal does not need to be neat. Screenshots, bullet points and rough notes
score exactly the same as prose. Do not rewrite these into essays.

---

## Entry 1, choosing the problem

`[YOU FILL IN]` One paragraph, honest. Prompts:
- What made you want a project involving a simulation rather than a physical build?
- Chemistry is your strongest interest. When did you notice that heat moving
  through metal is the same kind of problem as a substance diffusing?
- What did you think the answer would be at the start? Most people assume a
  computer-generated shape will comfortably beat a hundred-year-old design.
  Write down that assumption now, because it turned out to be wrong in most
  conditions and you will want the contrast later.

Suggested opening: *"I expected the evolved designs to win easily. I wrote that
down at the start so I could check it later."*

---

## Entry 2, the physical idea

`[EVIDENCE]` Conduction length `L_c = sqrt(k·t / 2h)`, from Incropera and DeWitt.
Values computed for the five configurations in the tool:

| Configuration | L_c | Plate is 66 mm |
|---|---|---|
| Aluminium 1 mm, still air | 101 mm | 3× larger than the sink |
| Aluminium 1 mm, fan | 41 mm | larger than the sink |
| Aluminium 0.3 mm, fan | 23 mm | smaller |
| Steel 0.5 mm, fan | 14 mm | much smaller |
| Steel 0.3 mm, strong fan | 8 mm | 4× smaller |

`[YOU FILL IN]` Two sentences: state the prediction this table implies, before
you ran anything. That shape should barely matter in the top row and should
matter a great deal in the bottom row.

---

## Entry 3, building and validating the model

`[EVIDENCE]` 2026-07-28, first commit, "FINCH: evolutionary heat sink
optimisation". Validation suite of 14 assertions:

| Test | Result |
|---|---|
| Against analytical fin equation | 0.0003 percent error |
| Grid convergence ratios | 3.97, 3.98, 3.99 against theoretical 4 |
| Radiation alone | 0.174 percent |
| Radiation plus convection | 0.000 percent |
| Transient settling to steady state | 0.00 percent |

Grid refinement study: nx 10 → 0.0751 percent, 20 → 0.0189, 40 → 0.0047,
80 → 0.0012, 160 → 0.0003, 320 → 0.0001.

`[YOU FILL IN]` One sentence on why the ratio of 4 matters. The answer, in your
own words: halving the cell size cut the error to a quarter, which is what a
correct second-order method must do, so the code is solving the equation it
claims to solve.

---

## Entry 4, bugs found during development

`[EVIDENCE]` Five defects, each with the wrong value and the corrected value.
This is the strongest Criterion B evidence in the project.

| # | Defect | Reported | Actual |
|---|---|---|---|
| 1 | Jacobi iteration with over-relaxation diverged | 2,849 °C then NaN | fixed with red-black ordering |
| 2 | Fitness used too few solver sweeps | 232.40 °C | 266.51 °C |
| 3 | Random designs were mostly disconnected | −101 percent | +5.3 percent |
| 4 | Fin hub placed at grid centre, not chip centre | 47.1 percent | 8.5 percent |
| 5 | Control skipped over-budget layouts | +63.5 percent | +4.6 percent |

`[YOU FILL IN]` Pick defect 4 and write two sentences on what it teaches. The
point: the bug made the project's own result look far better than it was, and a
result that flatters you is the one to distrust most.

---

## Entry 5, the mode that never stopped

`[EVIDENCE]` 2026-07-31. You reported that "Collect many shapes" ran forever,
repeating without improving. Measured in a browser: **3,611 rounds and 21,650
designs in 60 seconds**, with the stall counter frozen at 0 and the Stop button
never resetting. "Improve one design" stopped correctly at round 152, which is
why only one mode appeared broken.

Investigating that symptom exposed a physics error underneath it. Radiation
depends on temperature and temperature depends on radiation, so the coefficient
must be recalculated as the solver runs. It was being computed once, from
whatever temperature field the *previously evaluated design* had left behind.

Measured consequence, identical design:

| Starting condition | Peak temperature |
|---|---|
| Started cold | 273.1 °C |
| Started hot | 173.8 °C |

**99.3 °C apart for the same shape**, and it did not improve with 4,000 solver
sweeps. The search had been partly ranking numerical noise, which is why it
appeared to repeat itself endlessly.

Two further defects surfaced while fixing it. In still air, conduction exceeds
convection by 4,556 to 1, so the governing heat loss fell near the limit of
single-precision arithmetic and *more* sweeps produced a *worse* answer, drifting
from 271.8 °C to 259.0 °C. And fin tips touching the domain edge were treated as
blocked channels rather than open air.

After correction: order dependence 0.000000, and the browser agrees with the
Python model to **0.0000 °C** across 20 designs and 5 materials.

`[YOU FILL IN]` Two or three sentences. You noticed this by looking at it and
saying it did not seem right. Write down what specifically looked wrong, and how
it felt to find out the cause was a physics error rather than a display
problem. This is your best Criterion C material, so do not compress it.

---

## Entry 6, the unfair comparison

`[EVIDENCE]` 2026-07-31. While re-running experiments after the solver fix, the
control group was found to be spending only **269 of its 425 permitted cells, 63
percent**. The eighteen conventional fin layouts land on discrete cell counts
(123, 269, 271, 504), so the largest one that fit under the cap left over a
third of the budget unspent, while the search always spent everything.

The comparison had therefore not been equal-material at all. The Python study
had already solved this by trimming each fin layout down to the exact budget,
removing its coldest outermost tips first; the browser version had never
received that fix.

Effect of correcting it, chip at centre:

| Configuration | Before correction | After correction |
|---|---|---|
| Aluminium 1 mm, fan | search losing by 14.4 percent | search winning by 14.8 percent |
| Steel 0.3 mm, strong fan | search winning by 12.2 percent | search winning by 9.5 percent |

Both numbers moved, and in opposite directions, which is the clearest possible
sign that the original comparison was not measuring what it claimed to.

`[YOU FILL IN]` One or two sentences on the general lesson: a comparison can be
unfair in either direction, and the fix reduced the project's headline claim
rather than inflating it.

---

## Entry 6b, the search that could not make holes

`[EVIDENCE]` 2026-07-31. After correcting the control group, the browser search
was still performing far worse than the Python version of the same algorithm on
the identical problem. Python reached 119.5 °C; the browser stalled at 140.7 °C
against a 144.3 °C control, meaning it barely beat the conventional design at
all.

The physics was ruled out first. The Python-evolved shape was loaded into the
browser and scored 119.4 °C there, against 119.47 °C in Python, so both programs
agreed on what the temperature of a given shape was. The disagreement was
therefore in the *search*, not the simulation.

Each component was then compared in turn: starting population (browser 149.9 °C
best, Python 153.6 °C, comparable), mutation size (about 30 cells changed per
call in both), crossover disruption (about 90 cells in both), solver accuracy
inside the fitness function (0.001 °C), and elitism (no generation ever got
worse). All matched.

The difference was in how each program removes metal when a design exceeds its
budget. The browser only ever pruned **tips**, cells with fewer than two
neighbours. Python removed cells at **random from anywhere in the body**. Tip
pruning can only erode an outline, so a solid blob stays a solid blob; random
removal can punch a hole through the middle, which is how a channel and then a
branch begins.

Changing that one operator, with everything else held constant:

| Search | Result after 150 generations |
|---|---|
| Tip pruning only | 145.4 °C, worse than the 144.3 °C control |
| Random interior removal | 126.8 °C |

Final performance after the fix, three independent runs: 126.7, 122.2 and
121.0 °C, best 121.0 °C, a 16.2 percent improvement against Python's 16.6
percent on the same case.

`[YOU FILL IN]` One or two sentences. The interesting part is that the search
was not failing because it lacked effort; running it four times longer changed
almost nothing. It was failing because one operator made an entire category of
shape unreachable. Effort could not substitute for the missing move.

---

## Entry 7, the experiments to run yourself

**This entry is not written. You must do it.** Twenty minutes at the tool. Record
what you observe, including anything that surprises you or that you cannot
explain.

Below are my measured values, obtained by running the corrected tool
automatically. **Do not copy them.** They are here so you can check whether your
numbers land in the same region. Your values will differ by a degree or two
because the search starts from a random population, and that variation is itself
worth recording.

### Experiment A, does the chip position matter?

Material fixed at Steel 0.3 mm strong fan. Change only chip position.

| Position | Fins | Grown | Improvement |
|---|---|---|---|
| Centre | 194.6 °C | 176.6 °C | 9.2 percent |
| Off centre | 189.8 °C | 175.3 °C | 7.6 percent |
| At the edge | 193.2 °C | 185.1 °C | 4.2 percent |
| Two chips | 252.8 °C | 129.4 °C | **48.8 percent** |

`[YOU FILL IN]` The two-chip case is dramatically different from the other
three. Look at the two pictures side by side and write down *why*. The clue is
on the conventional panel: it reports that **63 percent of its metal never gets
hot**. Radial fins assume one central heat source. With two chips in opposite
corners, that assumption fails completely and most of the fin structure is
attached to nothing. This is the clearest single demonstration in your project.

### Experiment B, does the material matter?

Chip fixed at centre. Change only material. Compare against the conduction
length table in Entry 2.

| Material | L_c | Fins | Grown | Improvement |
|---|---|---|---|---|
| Aluminium 1 mm still air | 101 mm | 213.2 °C | 209.4 °C | 1.8 percent |
| Aluminium 1 mm fan | 41 mm | 144.3 °C | 122.9 °C | 14.8 percent |
| Aluminium 0.3 mm fan | 23 mm | 160.2 °C | 142.2 °C | 11.2 percent |
| Steel 0.5 mm fan | 14 mm | 190.6 °C | 170.5 °C | 10.5 percent |
| Steel 0.3 mm strong fan | 8 mm | 194.6 °C | 176.1 °C | 9.5 percent |

`[YOU FILL IN]` Put this table next to your Entry 2 prediction and state plainly
whether it held.

It held at the top of the table and then broke. The still air case, where heat
reaches everywhere, gives almost nothing: 1.8 percent. As soon as conduction
length falls below the sink width the gain jumps to double figures. But it does
NOT keep climbing: it peaks at 14.8 percent and then falls back to 9.5 percent
in the most extreme case.

That is worth writing down honestly, because the simple prediction was that
smaller conduction length always means bigger gain. The measurements say the
gain rises sharply and then eases off. A reasonable explanation, which you can
offer as a suggestion rather than a proven fact, is that when heat travels only
8 mm in a 66 mm plate, most of the metal is unusable no matter how it is
arranged, so there is less left for the search to win.

### Experiment C, break it deliberately

Switch the air rule from "Channel starvation" to "Uniform coefficient" and
re-run.

`[EVIDENCE]` Measured effect of that switch on one design: 204.9 °C under
channel starvation against 100.5 °C under a uniform coefficient, a difference of
**104 °C**.

`[YOU FILL IN]` Everything suddenly looks twice as good. Write down which
setting you think is honest and why. The uniform assumption pretends air trapped
in a narrow gap removes heat as effectively as open air, which is false: trapped
air heats up to near the metal temperature and then stops absorbing anything.

### Experiment D, the archive

Switch to "Collect many shapes" and let it finish.

`[EVIDENCE]` It now terminates on its own and fills all 100 shape categories.

`[YOU FILL IN]` Click three different squares and describe how the shapes
differ. Then note which mode reached the cooler design. Typically "Improve one
design" wins, because it concentrates its entire effort on one lineage while the
archive spreads the same effort across a hundred categories. Recording that the
more sophisticated algorithm lost is good science.

---

## Entry 8, supervisor meetings

`[YOU FILL IN]` Date, what was discussed, what you agreed to change. Even three
bullet points per meeting is sufficient. If meetings have already happened,
write them from memory now with approximate dates, and mark them approximate.

---

## Entry 9, final reflection

`[YOU FILL IN]` Prompts:
- Your starting assumption was that the computer design would win easily. Where
  did it actually win, and where did it not?
- Three times you looked at output and said it did not seem right, and three
  times you were correct. What does that tell you about your own judgement?
- Criterion 9 in your success criteria is only partly met. Say honestly why.
- What would you do with more time? The strongest answer is physical
  validation: build two sinks, a resistor and a thermocouple, and measure.

---

## What to attach as evidence

1. Screenshots of the two panels for the two-chip case, where the 63 percent
   waste figure is visible.
2. Your Git commit history, which is a dated record of the work.
3. The validation table from Entry 3.
4. The before-and-after table from Entry 6.
5. Any photo of paper working, sketches or rough notes.
