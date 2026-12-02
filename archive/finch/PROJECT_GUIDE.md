# FINCH: Project Guide

**Panav K Bysani, Grade 10, MYP Personal Project**

Live tool: https://finch-heatsink-ruddy.vercel.app/
Source code: https://github.com/panavkbysani2011-jpg/finch-heatsink

---

## 1. What the project is

**In one sentence:**

> FINCH tests whether the standard heat sink shape, which has barely changed in
> a century, is actually the best shape, or only the best shape for the
> conditions it was designed around.

**In one paragraph:**

A heat sink is the finned metal block that stops a computer chip from
overheating. The standard design is fins radiating from a central hub. FINCH is
a simulation that grows heat sink shapes by evolution instead of drawing them,
then compares them against the conventional design under identical conditions
with exactly the same amount of metal. The purpose is not to beat conventional
engineering. It is to find the precise conditions under which conventional
engineering stops being the right answer.

**Why it is called FINCH**

Darwin's finches are the standard example of adaptive radiation. One species
reached the Galapagos and diversified into eighteen, differing mainly in beak
shape, because each island offered a different food source. The lesson is not
that finches are interesting. It is that **the same process, under different
conditions, produces different optimal forms.** There is no single best beak,
only the best beak for a given island.

That is exactly the claim this project tests:

> **There is no single best heat sink shape. There is only the best shape for a
> particular thermal regime.**

---

## 2. Why the project was done

### The problem nobody states

Radial fins carry an assumption that is never written down anywhere: **that heat
comes from the centre.** It is not in any specification. It is built into the
geometry.

A design carrying an unstated assumption works perfectly right up until that
assumption stops being true, and then it can fail badly. Nobody notices, because
the assumption was never written down to be checked.

**FINCH measures what that assumption costs when it is wrong.**

### Why it matters beyond the classroom

Processors have moved from single chips to **chiplets**, several smaller dies in
one package. AMD, Intel and Apple all ship them. That means real hardware now
has multiple separated heat sources under one cooler, which is exactly the case
where the centre assumption fails.

Published reviews of chiplet thermal management describe localised hotspots and
non-uniform temperature fields as a significant obstacle to scaling.

**Important honesty note:** do not claim to have solved this. The model is two
dimensional, it is not fluid dynamics, and no physical heat sink was built. The
correct claim is: *"this is where my results are strongest, and it happens to be
where industry is moving, though a 2D model cannot answer it for real hardware."*

### The personal connection

Two subjects led here, and both links are real rather than decorative:

- **Chemistry** taught me that geometry controls rate. Heat conduction obeys the
  same mathematics as chemical diffusion. Fourier's law and Fick's law are the
  same equation with the symbols renamed.
- **Biology** taught me there is no single best form, only the best form for a
  set of conditions. That is adaptive radiation, and it is where the project
  name comes from.

> This project applies the biology idea to a problem governed by the chemistry
> one.

I am also interested in business, and that shaped the central constraint. I did
not want to ask how to make a component cooler, because the answer is usually to
spend more. I wanted to ask **where a fixed amount of material should go.** Every
design in the comparison gets an identical number of metal cells. That makes it
an allocation problem, which is the fundamental question in business.

I have not decided my subject choices or what to study after school. I chose a
project sitting between chemistry, physics and economics specifically to find
out whether I enjoy quantitative technical work before I have to commit.

---

## 3. The global context

**Scientific and technical innovation.**
*How do we understand the world in which we live?*

**Exploration:** systems, models and methods; and opportunity, risk,
consequences and responsibility.

The context is not decorative. It determined three specific decisions:

| Decision | How the context drove it |
|---|---|
| **Fixed material budget** | Both designs get exactly 425 metal cells. The question becomes where a limited resource should go, not how much to spend. That is the responsibility side of technical innovation. |
| **Negative results kept** | Results where the conventional design won were reported, not hidden. A claim about technology is only meaningful if the conditions under which it fails are stated. |
| **Validation as the main work** | Understanding the world through technology depends entirely on whether the technology has been verified. Most of the project was building checks, not building features. |

---

## 4. ATL skills

The MYP has five ATL categories and ten clusters. Four clusters did real work in
this project. For Criterion B you need to show **how** the skill was applied with
**specific evidence**, so each row below names the evidence.

### Thinking: Critical thinking
*Analysing and evaluating issues and ideas*

**How it was applied:** by treating every favourable result as suspicious rather
than pleasing. Nine errors were found this way.

**Evidence:**

| Error found | Result before | Result after |
|---|---|---|
| Fin hub at grid centre, not chip centre | 47.1 percent gain | 8.5 percent gain |
| Control skipped over-budget layouts | 63.5 percent gain | 4.6 percent gain |
| Radiation reused stale temperature field | same design gave 273.1 °C or 173.8 °C | 0.000 °C difference |

The strongest single instance: a search mode that ran forever without improving
looked like a minor interface bug. Investigating it revealed the radiation
coefficient was being reused from the previously evaluated design, so **the same
shape scored 99.3 °C differently depending only on evaluation order.** The search
had been partly ranking numerical noise.

### Thinking: Transfer
*Using skills and knowledge in multiple contexts*

**How it was applied:** the physics model was implemented twice, independently,
in Python and in JavaScript.

**Evidence:** across twenty designs and five materials the two implementations
agree to **0.0000 °C**. Writing the second version was also the proof that the
physics was understood rather than copied, because a second implementation
cannot be produced by copying.

### Research: Information literacy
*Finding, interpreting, judging and creating information*

**How it was applied:** all physical constants and governing equations were
taken from published sources rather than invented.

**Evidence:**
- Fin equation, conduction length, material properties: Incropera and DeWitt
- Channel starvation model: Bar-Cohen and Rohsenow (1984)
- Quality diversity algorithm: Mouret and Clune (2015)
- Precedent for evolved hardware: NASA ST5 antenna, flown 22 March 2006

### Self-management: Reflection
*Reconsidering the process of learning*

**How it was applied:** every correction was logged with the wrong number and
the corrected number, rather than quietly fixed.

**Evidence:** the correction log showing nine errors with before and after
values, and the decision to report that MAP-Elites **lost** to the simpler
algorithm on all four random seeds rather than omitting that test.

---

## 5. The plan and progression

### Stage 1: Learn the physics

Identify the governing quantity. This turned out to be the **conduction length**:

```
    L_c = sqrt( k * t / (2 * h) )
```

where `k` is thermal conductivity, `t` is plate thickness, `h` is the convection
coefficient. It is how far heat travels through metal before it is essentially
spent. Metal further away than that is dead weight.

Computed for each configuration, against a plate 66 mm across:

| Configuration | L_c | Verdict |
|---|---|---|
| Thick aluminium, no fan | 101 mm | reaches everywhere easily |
| Thick aluminium, fan | 41 mm | reaches most of it |
| Thin aluminium, fan | 23 mm | outer regions dying |
| Thick steel, fan | 14 mm | most metal unreachable |
| Thin steel, strong fan | 8 mm | most metal is dead weight |

**This table produced the prediction before anything was run:** where `L_c` is
large, shape should barely matter. Where it is small, shape should decide
everything.

### Stage 2: Build the simulation

Divide the plate into 44 × 44 cells of 1.5 mm. Write one energy balance equation
per metal cell: heat in from neighbours, plus heat generated, equals heat lost to
air. Solve all of them simultaneously.

Includes conduction, convection, radiation, and a channel starvation model for
air trapped in narrow gaps.

### Stage 3: Validate before trusting anything

This was the largest stage, and deliberately so.

| Check | Result |
|---|---|
| Against exact analytical fin equation | 0.0003 percent error |
| Grid convergence (error should fall 4× per halving) | 3.97, 3.98, 3.99 |
| Python vs JavaScript implementations | 0.0000 °C |
| Same input always gives same output | 0.000000 |

All 14 validation assertions pass.

### Stage 4: Build a fair control

Not one arbitrary fin layout. The **best of twenty-four** radial configurations,
each evaluated under the identical model, each trimmed to spend exactly the same
425 cells, with the hub placed at the chip centre rather than the grid centre.

### Stage 5: Run the comparison

Vary chip layout and material. Record everything, including results where the
conventional design won.

### Stage 6: Publish

Three page website running entirely in the browser, so anyone can reproduce the
results without installing anything.

### Stage 7: Test, find errors, correct, repeat

Nine errors found and documented. Three of them were found in final testing,
after the site was already live.

---

## 6. The main goal, stated plainly

**Goal:** Determine the conditions under which conventional radial fin heat sink
geometry stops being the best use of a fixed quantity of metal, and test whether
an evolutionary search can find better geometry without being given any prior
knowledge of heat sink design.

**Success criteria:**

| # | Criterion | Status |
|---|---|---|
| 1 | Simulation reproduces a known correct answer | Met, 0.0003 percent |
| 2 | Answer independent of grid resolution | Met, ratios 3.97 to 3.99 |
| 3 | Same design always gives same temperature | Met after correction |
| 4 | Result independent of programming language | Met, 0.0000 °C |
| 5 | Comparison is fair, equal material actually spent | Met after correction |
| 6 | Search terminates when it stops improving | Met after correction |
| 7 | Runs in a browser with no installation | Met |
| 8 | Reproducible by a stranger | Met, public code |
| 9 | Predicted trend appears in measurements | **Partly met** |

Criterion 9 is deliberately left as partly met. The trend appeared in direction
but not in detail, and that is reported rather than smoothed over.

---

## 7. Results

### Principal result: the number of heat sources

| Layout | Material | Conventional | Optimised | Improvement | Conventional metal never heated |
|---|---|---|---|---|---|
| One chip, centre | Thick aluminium, fan | 144.3 °C | 118.7 °C | 17.7% | 0% |
| One chip, centre | Thin steel, strong fan | 194.6 °C | 176.6 °C | 9.2% | 0% |
| **Two chips** | Thick aluminium, fan | 167.7 °C | 120.8 °C | **28.0%** | 0% |
| **Two chips** | Thin steel, strong fan | 252.8 °C | 133.8 °C | **47.1%** | **63%** |
| **Three chips** | Thick aluminium, fan | 153.8 °C | 120.8 °C | **21.5%** | 0% |
| **Three chips** | Thin steel, strong fan | 222.0 °C | 116.6 °C | **47.5%** | **56%** |

Single source: 9 to 18 percent. Multiple sources: 21 to 48 percent, in every
material tested. **The effect is systematic, not a one-off.**

### Supporting result: material regime, one central chip

| Material | L_c | Conventional | Optimised | Improvement |
|---|---|---|---|---|
| Thick aluminium, no fan | 101 mm | 213.2 °C | 209.4 °C | 1.8% |
| Thick aluminium, fan | 41 mm | 144.3 °C | 122.9 °C | 14.8% |
| Thin aluminium, fan | 23 mm | 160.2 °C | 142.2 °C | 11.2% |
| Thick steel, fan | 14 mm | 190.6 °C | 170.5 °C | 10.5% |
| Thin steel, strong fan | 8 mm | 194.6 °C | 176.1 °C | 9.5% |

### What it means

**The still air row is the control, not a weak result.** Heat travels 101 mm
across a 66 mm plate, so it reaches all the metal regardless of arrangement.
Gain: 1.8 percent, essentially nothing. A method that claimed improvement in
every condition would be suspicious. **Correctly identifying where optimisation
cannot help is evidence the model works.**

**The two chip case is the clearest demonstration.** Radial fins assume one
central source. With two chips in opposite corners the assumption collapses and
**63 percent of the conventional design's metal never gets hot.** That metal is
paid for, carried, and thermally inert.

**Where the prediction broke, honestly.** The gain rises as `L_c` falls, then
*peaks at 14.8 percent and declines to 9.5 percent* in the most extreme case. The
simple prediction was that smaller `L_c` always means bigger gain. That is not
what the data shows. A plausible explanation, offered as a suggestion rather than
a proven claim: when heat travels only 8 mm across a 66 mm plate, most metal is
unusable however it is arranged, leaving less for the search to win back.

---

## 8. Limitations

State these yourself. Never let someone else find one you have not named.

1. **Two dimensional.** Real heat sinks are three dimensional.
2. **Not fluid dynamics.** Airflow uses a derived channel starvation model, not
   simulated air movement.
3. **Grid resolution 1.5 mm.** Finer features are invisible.
4. **Manufacturability is a soft penalty**, not a hard constraint.
5. **No physical heat sink was built.** Every number is computational. Two of my
   own programs agreeing to 0.0000 °C rules out coding error; it does not
   demonstrate agreement with reality.

Limitation 5 is the most important, and naming it first is much stronger than
having it pointed out.

---

## 9. Presenting to your class

### Five minute structure

**0:00 Hook.** Put both pictures on screen, two chips case. Same metal, one is
120 °C cooler. Ask: which one would you have drawn?

**0:30 The problem.** Heat sinks look like a star of fins. That shape assumes
heat comes from the middle. Nobody writes that assumption down.

**1:30 The method.** Not machine learning. Generate random shapes, keep the
coolest, breed and mutate, repeat. Same technique NASA used for an antenna that
flew in 2006.

**2:30 Live demo.** Set **Chip position: Two chips, opposite corners** and
**Material: Thin steel, strong fan.** Press Evolve. Talk while it runs, about 80
seconds. Point at "63% of its metal never gets hot" on the conventional panel.

**4:00 The honest bit.** Show the still air case where conventional fins win.
Explain why that result is what makes the rest trustworthy.

**4:30 Limitations and close.** Two dimensional, never built one. Then the line
that ties it together: *there is no single best shape, only the best shape for a
particular set of conditions, which is why it is named after Darwin's finches.*

### Demo settings that always work

| Want to show | Chip position | Material |
|---|---|---|
| The dramatic win | Two chips, opposite corners | Thin steel, strong fan |
| Fins winning, the control | One chip, centre | Thick aluminium, no fan |
| A close, fair fight | One chip, centre | Thin steel, strong fan |

**Practical warnings.** The two chip run takes about 80 seconds to finish, so
start it and keep talking. Have a screenshot ready in case the internet fails.
Do not press Evolve twice; it toggles to Stop.

### Questions you will be asked

**"Is this AI?"**
> No. Nothing is trained and there is no training data. It is a genetic
> algorithm: random shapes, keep the coolest, breed, repeat.

**"Could you actually build these?"**
> Not directly. There is a penalty for fragile one-cell-wide spikes so the
> shapes are roughly manufacturable, but it is a soft penalty, not a real
> constraint. And I never built one, which is the biggest limitation.

**"Why does the conventional design ever win?"**
> When heat spreads further than the plate is wide, it reaches all the metal no
> matter how you arrange it. Then shape barely matters, and the conventional
> design is already near optimal.

**"What was the hardest part?"**
> A mode that ran forever without improving. I assumed it was an interface
> annoyance. It was hiding a physics error where the same design scored 273 °C
> or 174 °C depending only on what had been evaluated before it.

**"Did you use AI?"**
> Yes, for debugging the simulation code, and it is declared in the
> acknowledgements. The physics is from Incropera and DeWitt. The validation
> tests and conclusions are mine.

---

## 10. Acknowledgements

Generative AI tools were used to assist with debugging the simulation code and
to discuss the interpretation of results. All physical parameters and governing
equations were taken from the sources below. The validation tests, the analysis
of results and the conclusions are my own.

## References

- Incropera, F. and DeWitt, D. *Fundamentals of Heat and Mass Transfer.*
- Bar-Cohen, A. and Rohsenow, W. (1984). Thermally optimum spacing of vertical,
  natural convection cooled, parallel plates. *Journal of Heat Transfer.*
- Elenbaas, W. (1942). Heat dissipation of parallel plates by free convection.
  *Physica.*
- Mouret, J.-B. and Clune, J. (2015). *Illuminating search spaces by mapping
  elites.* arXiv:1504.04909.
- Lohn, J., Hornby, G. and Linden, D. Evolved antenna for NASA Space Technology
  5. *Evolutionary Computation* 19(1).
