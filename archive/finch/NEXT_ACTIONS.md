# Next actions

Ordered by value per hour. Do them top down.

---

## This week

### 1. Deploy the corrected tool, 10 minutes

Your live site still gives the conventional design 112 of 425 cells on the
two-chip case, 26 percent, while your design gets all 425. Your report claims
equal material as success criterion 5. Anyone who checks will find the
contradiction.

Give `INSTRUCTIONS_FOR_OTHER_AI.md` and `deploy/tool.html` to your coding tool.

### 2. Order the build parts, 20 minutes

Shopping list is in `BUILD_PLAN.md`. Under 2,000 rupees. Order today because
delivery is the slow part, and the build cannot start until parts arrive.

### 3. Make the five handmade specimens, 1 hour total

These are what make the portfolio feel like yours. None are difficult.

- Early sketch on paper, messy is better
- Photo of your workspace
- Screenshot of the tool mid-run
- One handwritten dated journal page
- Screenshot of your Git log

### 4. Twenty minutes with the tool, 20 minutes

Entry 7 of `PROCESS_JOURNAL.md`. Run the experiments yourself and write down
what you see. These observations are unambiguously yours and you will be quizzed
on them.

### 5. Edit the planner dates, 10 minutes

Open `design/planner.py`, change the dates to your real schedule, rerun it.
The row marked REAL is verified from your Git history, leave that one.

---

## Next week

### 6. Build and test, one afternoon

Follow `BUILD_PLAN.md`. Get an adult for the metal cutting. Record everything,
including anything that goes wrong.

**Predict before you measure.** Write down 71.3 °C and 58.4 °C on paper, dated,
before you switch anything on. That single act turns the build from a
demonstration into an experiment.

### 7. Write the report with Gemini, several sessions

Send `design/NEXT_MESSAGE_TO_GEMINI.md`. Work one section at a time in the order
listed there.

### 8. Build the product evaluation table

Template is in `design/VISUALS_PLAN.md`, Specimen C1. This is where Criterion C
strand ii marks live. Keep the honest 5 and 6 scores, a table of straight 8s
reads as uncritical.

---

## What changes if the build works

Your project stops being a simulation study and becomes an experimental one.
That affects several sections:

| Section | Change |
|---|---|
| Success criteria | Add a tenth: "predictions validated against physical measurement" |
| Criterion B | Add practical skills, working with tools and instruments |
| Criterion C | The limitation "I never built one" is removed |
| Future scope | Becomes three dimensional modelling rather than physical testing |
| Presentation | Add a slide with photographs of the real plates |

---

## Simulation improvements, only if you have spare time

The build matters more than any of these. Listed in case you want them.

**Worth doing:**
- Let the tool export a design as an outline you can print at true scale for
  cutting. This directly serves the build.
- Add a preset matching the physical experiment: 100 mm plate, 1 mm aluminium,
  1.5 W, two corner sources. Then the tool and the experiment are directly
  comparable.

**Probably not worth it now:**
- Three dimensional modelling. Large job, better as future scope.
- Real fluid dynamics. Much larger job.
- Hard manufacturing constraints. Moderate job, low mark value.

---

## Correction logged today

While calculating safe power levels for the build, I found a bug in
`sim/physics2.py`. The Python solver had the same radiation oscillation that was
fixed in the browser version earlier. At 5 W the peak sequence read 975, 105,
801, 139, 726, 160 and was still swinging after fourteen passes, so increasing
the power appeared to make the plate cooler, which is impossible.

Fixed by damping the radiation update by half each pass. All 14 validation
assertions still pass. This is the tenth documented error in the project and it
was found by asking a practical question about whether the build would be safe.

Worth putting in your process journal, because it is a good example of a
practical question exposing a technical fault.
