# FINCH, What It Is, How I Built It, How To Use It

**A complete guide to the project.**
Last updated 25 July 2026

---

## Contents

1. [What FINCH is, in one page](#1-what-finch-is-in-one-page)
2. [The idea behind it: why AI can't just "invent" things](#2-the-idea-behind-it)
3. [How to use the tool](#3-how-to-use-the-tool)
4. [How I built it, step by step](#4-how-i-built-it-step-by-step)
5. [The physics, explained simply](#5-the-physics-explained-simply)
6. [The evolution loop, explained simply](#6-the-evolution-loop-explained-simply)
7. [Every bug I hit and what it taught me](#7-every-bug-i-hit-and-what-it-taught-me)
8. [The results](#8-the-results)
9. [What's wrong with it](#9-whats-wrong-with-it-limitations)
10. [How to run and deploy it yourself](#10-how-to-run-and-deploy-it-yourself)
11. [Glossary](#11-glossary)

---

## 1. What FINCH is, in one page

FINCH is a free browser tool that **designs heat sinks by evolution instead of by drawing them.**

A heat sink is the finned lump of metal stuck to anything that gets hot, an LED bulb, a laptop
chip, a phone charger. Its job is to pull heat out of a small hot thing and dump it into the air.
Nearly every one you have ever seen has straight fins radiating outward, because straight fins are
cheap to extrude, not because anyone proved they were the best possible shape.

FINCH asks: **what if nobody drew the shape at all?**

You give it a brief, where the chip is, how much metal it is allowed, what the material is. Then
it creates a population of random metal shapes, simulates the temperature of every one, keeps the
coolest few, breeds and mutates them, and repeats a few hundred times. Nobody designs the output.
The output is whatever survived.

**The name:** Darwin's finches evolved different beak shapes for different food sources on
different islands. FINCH evolves different metal shapes for different cooling problems. It turns
out the "island", the physical regime, matters enormously, which became the main finding.

### The three things that make it more than a toy

1. **The simulator is validated.** Before claiming anything, the solver had to reproduce the
   textbook fin equation. It does, to **0.000%**. Then I wrote a second, completely separate
   solver in JavaScript and checked the two against each other: they agree to **0.0002 °C**.

2. **It has a real, falsifiable finding.** Evolved shapes beat conventional fins, but only in a
   specific physical regime, and I found the parameter (L·m) that predicts exactly when.

3. **I tried to break my own result, and partly succeeded.** My headline claim of +24.5% depended
   on an assumption I knew was shaky. So I built a better model to test it, and the claim
   collapsed to −6.5%. That reversal is in section 8, and it is the most valuable thing in the
   project.

---

## 2. The idea behind it

### Why you can't just ask an AI for a new design

The project started from a question: *scientists used AI to design a rocket engine, how do you
make an AI output something genuinely new?*

The answer is that **you can't, not by asking.** A language model like ChatGPT works by
interpolating between things it has read. Ask it for a rocket nozzle and you get, roughly, the
average of every nozzle in its training data. That is by construction a *known* answer. Prompt
engineering does not change this.

The systems that genuinely produce novel hardware are not language models at all:

- **LEAP 71's Noyron**, the "AI" behind those 3D-printed rocket engines, is a physics engine
  with an optimiser wrapped around it. It hot-fired an aerospike engine in December 2024 that
  worked on the first attempt.
- **NASA's ST5 antenna (2006)**, a genetic algorithm evolved a bent-paperclip shape that
  outperformed the antenna built by the mission's professional contractor. It flew on 22 March
  2006, the first computer-evolved hardware in space. Engineer Jason Lohn: *"No human would build
  an antenna as crazy as this."*
- **NASA Goddard's "evolved structures"**, generative design produces spacecraft parts about
  two-thirds lighter with stress concentrations roughly 10× lower than expert human designs.

What all three have in common is not knowledge. It is **search**:

```
GENERATE  →  make a batch of candidate designs (mostly bad)
SIMULATE  →  score each one against real physics
SELECT    →  keep the best few
MUTATE    →  breed variations of the winners
REPEAT    →  a few hundred to a few thousand times
```

Novelty comes from exploring a space too large for a human to walk through by hand, guided by a
single number. The algorithm has no memory of prior designs, so it is not anchored to what already
exists.

### So where does AI actually fit in this project?

Two places, and it is worth being precise:

| Role | Who does it |
|---|---|
| Writing the code | AI, I described the physics and the goal, it typed |
| Choosing the fitness function | **Me. This is the entire creative act.** |

That second row is the project. Deciding *what counts as good* is the job, and it cannot be
outsourced, because the optimiser will exploit any loophole you leave. Section 7 documents four
separate times it did exactly that.

> **The rule I held myself to:** I may not know how every line of code works, but I must be able
> to explain the loop, the fitness function, and every number I report.

---

## 3. How to use the tool

Open `finch/index.html` in any browser. Phone, laptop, anything. Nothing to install.

### The screen

Two panels side by side. That is the whole idea: a direct comparison.

- **Left, HUMAN DESIGN.** Straight radial fins, the best of 18 conventional layouts.
- **Right, EVOLVED.** Starts as random noise and reorganises itself live.

Each panel shows only four things: its name, how much metal it uses, its peak
temperature, and how much of that metal is wasted. No explanatory text sits inside
the simulation panels. Everything else lives in the side column or behind the
**How this works** button in the header.

The cooler design gets a teal border and a COOLER tag. The result strip under the
panels states the gap in plain language.

### The two numbers that matter

**Peak temperature**, top right of each panel. The hottest point in the design, which
is what actually kills a chip.

**Wasted percentage**, under each canvas. How much metal is sitting near room
temperature, meaning heat never reached it. On the steel presets you typically see
straight fins wasting about **44%** while the evolved design wastes **0%**.

### Quick start

1. Press **Evolve**.
2. Watch the right panel reorganise and the peak temperature fall.
3. Watch the chart: the dashed red line is the human baseline, the teal curve is
   evolution closing on it.
4. It stops itself once it has converged and tells you what it achieved.
5. Flip the **physics model** in the side column and run it again.

### Keyboard

| Key | Action |
|---|---|
| `space` | Run or stop |
| `A` | Flip the physics model |
| `R` | Reset |
| `Esc` | Close the help drawer |

### The controls, all in the right hand column

| Control | What it does |
|---|---|
| **Physics model** | The most important switch. See below. |
| **Material** | Sets the regime. The L·m meter shows how hard the problem is. |
| **Metal allowed** | Budget as a percentage of the grid. Both designs always get the identical cell count. |
| **Chip power** | Watts injected. |
| **Mutation rate** | How much children differ from parents. |
| **Designs per gen** | Population size. |
| **Edit the problem** | Draw extra chips or blocked areas on the right panel. |

### The physics model switch

**Airflow occlusion** is the default and the honest one. Metal with no open air nearby
sits in trapped air and keeps only 15% of its cooling.

**Constant h** pretends all metal cools equally however buried it is. Convenient,
standard, and false. Under it the optimiser builds a dense blob.

Switch between them on the same preset. The designs, the temperatures and often the
winner all change.

### What L·m means, and why it decides everything

Every preset shows a number like `L·m 4.2`. It is the most useful number in the tool.

**L** is the size of the heat sink. **1/m** is the distance heat can usefully travel through the
metal before it has all leaked away into the air. So L·m is:

> **how big the sink is, divided by how far heat can actually get**

- **L·m much less than 1**, heat easily reaches everywhere. The whole sink is nearly one uniform
  temperature. **Shape barely matters**; you could arrange the metal almost any way and get the
  same answer.
- **L·m much greater than 1**, heat cannot reach the outer regions at all. Metal out there is
  dead weight. **Shape decides everything.**

This is why the same algorithm gives a boring +1.7% on thick aluminium and a dramatic +24.5% on
thin steel. Not because it works better, because in one case there is nothing to win.

The regime selector shows L·m on a gradient meter with a plain-English reading beneath it,
so you can see where a given material sits before you run anything.

**Try this to see it in one minute:** select `Aluminium 1mm still air` (L·m 0.3), evolve, and
note the tiny improvement. Then select `Steel 0.3mm strong fan` (L·m 4.2) and evolve again.
Same algorithm, same budget, completely different stakes.

**Honest note:** on the default preset under the airflow model, evolution often *loses* to
straight fins. That is not a bug, at low L·m with airflow modelled, fins are genuinely hard
to beat, because they have open air on both sides by construction. The tool shows you that
rather than hiding it.

---

## 4. How I built it, step by step

The order matters. I built the *measuring instrument* before I built the thing that uses it,
because a fast optimiser attached to a wrong simulator just produces confident nonsense.

### Step 1, The solver (`sim/physics.py`)

A 2D grid. Each cell is either metal or air. Heat spreads between neighbouring metal cells by
conduction, and leaks from the flat faces into the air by convection. At steady state, everything
balances, which gives one linear equation per cell, solved all at once.

### Step 2, Prove the solver is honest (`sim/validate.py`)

**This was the gate for the entire project.** I simulated a plain rectangular fin and compared it
against the analytical fin equation, which has been in textbooks for a century:

$$\frac{T(x)-T_\infty}{T_b-T_\infty} = \frac{\cosh\left(m(L-x)\right)}{\cosh(mL)}$$

| Test | Result |
|---|---|
| Temperature profile (nx=320) | 0.000% error |
| Grid convergence | error falls ×4 per halving of dx, exactly second-order, as theory predicts |
| Total heat dissipated | 0.001% error |
| 6 different materials | all under 0.002% |

That ×4 convergence is the strongest evidence. It is not just "close", it is failing in the exact
mathematical pattern the discretisation theory says it should.

### Step 3, The evolution loop (`sim/evolve.py`)

Population of designs → score → keep the best → breed and mutate → repeat. Standard genetic
algorithm. The interesting parts are the two decisions underneath it: how a design is *represented*
(section 7) and how it is *scored* (section 7 again).

### Step 4, Deliberately break the fitness function (`sim/cheat_log.py`)

I ran four flawed versions on purpose and recorded how the optimiser exploited each one. Full
results in section 7.

### Step 5, Fair head-to-head (`sim/benchmark.py`)

Critical detail: **I tuned the baseline before competing against it.** 18 conventional
configurations (4-16 fins, 1-3 cells wide) were tested and the best kept. Then the evolved design
was capped at *exactly* the baseline's cell count. Beating a strawman would prove nothing.

Then 10 runs from different random seeds, to check the result was not luck.

### Step 6, Find out when shape matters (`sim/regime.py`)

The head-to-head gave +5.3%, below my 15% target. Rather than tune the algorithm to chase the
number, I checked whether 15% was even *available*. It wasn't (section 8). So I swept the physical
regime instead, and that produced the project's main result.

### Step 7, Try to destroy my own result (`sim/airflow_test.py`)

I had written down that constant-h was the biggest weakness and that the blob "would probably do
worse in reality." So I built the airflow model and tested it. Section 8 has the damage.

### Step 8, The browser tool (`finch/index.html`)

One self-contained HTML file, no build step, no dependencies, no install. I deliberately wrote
the JavaScript engine as a **separate implementation** rather than a transpile, so that agreement
between the two is real evidence rather than a copy of the same mistake.

### Step 9, Rebuilding the interface around the comparison

The first version was a generic dashboard: one canvas, a sidebar of sliders, stats in boxes.
It worked, but it buried the point. You had to already understand the project to know what
you were looking at.

The rebuild made the **comparison itself the interface**:

- **Two panels, always side by side**, on a shared colour scale, including on phones, where
  stacking them would have destroyed the whole idea.
- **The winner glows**, with a COOLER badge, so the result is legible in half a second.
- **A "wasted metal" readout** under each design, turning the project's core insight
  (dark blue = heat never got there) into a number that updates live.
- **A live sparkline** with the baseline drawn as a dashed line, so convergence is visible.
- **The physics switch promoted** from a settings row to a labelled panel with both options
  explained, because that toggle *is* the finding.
- **A first-run card** that explains the duel in three steps, then starts it.
- Keyboard shortcuts, and a PNG export that saves both panels labelled and side by side.

Verified at five viewport widths from 1440px down to 320px: no horizontal overflow,
52-54 generations/second everywhere, zero JavaScript console errors.

| Cross-check | Python | JavaScript | Difference |
|---|---|---|---|
| Peak temperature, constant h | 123.9503 °C | 123.9501 °C | 0.0002 °C |
| Peak temperature, airflow | 192.0825 °C | 192.0824 °C | 0.0001 °C |
| Openness field |, |, | 4.9 × 10⁻⁷ |

Two languages, two authors' worth of separate code, same answer.

---

## 5. The physics, explained simply

### Conduction, heat moving through metal

Heat flows from hot to cold. Between two touching metal cells the flow is proportional to their
temperature difference and to the material's conductivity **k**. Aluminium (k≈205) moves heat about
four times better than steel (k≈50).

### Convection, heat leaving into the air

Air flowing past the surface carries heat away. The rate depends on **h**, the convection
coefficient: still air is around 10, a decent fan gives 60, a strong fan 120+.

Both flat faces of the plate lose heat, hence the factor of 2 in the equations.

### The balance

At steady state, for every metal cell:

> heat arriving from neighbours + heat injected by the chip = heat lost to the air

One equation per cell, solved simultaneously. That's the whole simulator.

### The fin parameter, m

$$m = \sqrt{\frac{2h}{k \cdot t_z}}$$

**1/m is the natural length scale of the problem**, roughly how far heat travels along the metal
before leaking away. Thick, conductive material gives a large 1/m (heat travels far). Thin,
poorly-conducting material with a strong fan gives a small 1/m (heat barely moves).

Compare 1/m to the size of your heat sink and you get L·m, which predicts everything (section 3).

### Airflow occlusion, the honest correction

Constant h is a lie: metal packed tightly among other metal sits in nearly still air. FINCH's
correction measures the **openness** of each cell, how much air is nearby, and scales h by it:

```
h_local = h × (0.15 + 0.85 × openness)
```

So fully buried metal keeps 15% of its cooling; fully exposed metal keeps all of it.

**This is a crude geometric proxy, not fluid dynamics.** No flow direction, no boundary layers, no
Reynolds number. Its value is not accuracy, it is that it makes a *falsifiable* prediction, and
testing it changed the project's conclusion.

---

## 6. The evolution loop, explained simply

### Representation, how a design is stored

A grid of on/off cells: metal or air. **Crucially, designs are grown outward from the chip**, so
every cell is connected by construction. Section 7 explains why this one decision was worth more
than everything else combined.

### Fitness, the score

The number the algorithm is trying to make better. Final version (v5):

```
score = −(peak temperature + penalty for unsupported thin features)
        with airflow-aware h
        and disqualification if over the material budget
```

Every clause exists because an earlier version got exploited.

### Selection, crossover, mutation

- **Selection**, the best few (elites) survive untouched.
- **Crossover**, two parents are spliced along a random line, then repaired for connectivity and
  refilled to budget.
- **Mutation**, prune some tip cells, grow some perimeter cells, top back up to budget. Always
  connected, always at full budget.

### Why "top back up to budget"?

Unused metal is wasted metal. If a design is allowed 472 cells and only uses 300, it is throwing
away a third of its allowance. Forcing every design to spend its full budget means they compete on
*where the metal goes*, which is the actual question.

---

## 7. Every bug I hit and what it taught me

These are the most valuable part of the project. Each one is a dated, explainable moment where I
found out something I believed was wrong.

### Bug 1, the browser solver exploded

```
 10 sweeps →       2,849 °C
 20 sweeps →  14,204,000 °C
 40 sweeps →      9.8e14 °C  →  NaN
```

**Cause:** I used Jacobi iteration with over-relaxation (ω = 1.8). Over-relaxation is only stable
for *Gauss-Seidel*, which uses already-updated neighbour values within a sweep. Jacobi uses only
old values, so ω > 1 overshoots and the error is amplified every sweep instead of damped.

It was catastrophic here specifically because conduction dominates convection by a factor of
**10,496**, making the system essentially a Laplace equation, the worst case for Jacobi.

**Fix:** red-black (chessboard) ordering. A red cell's four neighbours are all black, so all red
cells can update simultaneously using black values, then all black using the fresh red values.
That *is* Gauss-Seidel, so ω > 1 becomes legal, while each half-sweep stays a single vectorised
operation.

**Lesson:** a numerical method can be *silently* wrong long before it visibly explodes.

### Bug 2, the fitness function measured the wrong number

To save time, fitness evaluated designs with only 400 solver sweeps:

| Sweeps | Reported peak |
|---|---|
| 400 | **232.40 °C** |
| 3000 | 266.51 °C |
| direct solve | **266.51 °C** (exact) |

A 34 °C error. And worse than its size was its **direction**: an unconverged solve always
*under*-estimates the peak, and under-estimates most for designs where heat travels furthest.

**Evolution was partly selecting for "designs my solver converges on quickly."** It was optimising
an artifact of my numerical method.

**Fix:** at these grid sizes the direct sparse solve is both exact *and* ~20× faster (2.5 ms vs
50 ms).

**Lesson:** a biased error is far more dangerous than a large one.

### Bug 3, the representation was wasting half the budget

First head-to-head: evolved designs lost by **−101%** (240 °C vs baseline 137 °C). A total defeat.

The algorithm was fine. The *representation* was broken. Designs were capped at 472 cells but only
ever used ~220. Random noise at 15% density is almost entirely **disconnected**, and the fitness
function discarded every island not touching the chip, but the budget still counted them.

**Half the material allowance was being spent on metal that got thrown away.**

| | Before | After |
|---|---|---|
| Cells used of 472 allowed | ~220 | **472** |
| Result vs. baseline | **−101%** | **+5.3%** |

A 106-point swing from changing how designs are *encoded*, not how they are optimised.

**Lesson:** how you represent the problem matters more than which algorithm you run.

### Bug 4 (×4), the fitness function got exploited, repeatedly

| Version | Peak °C | Mean °C | What it exploited |
|---|---|---|---|
| v1, minimise **mean** T | 288.87 | **237.02** | Grew a cool fringe far from the chip to drag the average down. **Chip ran hottest of all four versions.** |
| v2, minimise **peak** T | 283.88 | 271.41 | No budget enforced → tried to fill the entire grid |
| v3, + hard budget | 283.88 | 271.41 | One-cell-wide tendrils, right at the resolution limit where the simulation is least trustworthy |
| v4, + width penalty | 284.90 | 261.76 | *(none found, but see Bug 5)* |

**v1 achieved the lowest mean temperature and the highest peak.** It optimised the number it was
given, perfectly, and that number was the wrong one.

**Lesson:** the optimiser is not trying to solve your problem. It is trying to maximise your
number. Those are only the same thing if you were careful.

### Bug 5, my own headline result was an artifact

I had written in my limitations: *"h is a fixed constant… this is the biggest single weakness, and
it likely means the compact blob would do worse in reality than predicted."*

So I built the airflow model and tested it. I was right, and it cost me the headline (section 8).

**Lesson:** the limitations section is not a disclaimer to write at the end. It is a list of
experiments you have not run yet.

---

## 8. The results

### 8.1 The simulator is trustworthy

| Test | Target | Result |
|---|---|---|
| Profile vs. analytical fin equation | < 5% | **0.000%** |
| Grid convergence | 2nd order | **exactly ×4 per halving** |
| Total heat dissipated | < 5% | **0.001%** |
| Browser vs. Python, constant h |, | **0.0002 °C** |
| Browser vs. Python, airflow |, | **0.0001 °C** |

### 8.2 Head-to-head, aluminium (constant h)

| | Peak °C |
|---|---|
| Best straight fins (6 fins, w2, 472 cells) | 137.20 |
| Evolved, best of 10 seeds | **131.79** |
| Std deviation across 10 seeds | **0.03** |

Ten independent runs landing within 0.03 °C means the algorithm is finding a genuine optimum, not
wandering. But +5.3% missed my 15% target.

### 8.3 Why the target was wrong, not the algorithm

| | °C |
|---|---|
| Baseline | 137.20 |
| Evolved | 131.79 |
| **Isothermal floor** (a *perfect* conductor with the same metal) | **129.16** |

The entire physically available prize was **8.03 °C**. Evolution captured **5.41 °C, 67% of
everything there was to win.** 15% was never reachable. Aluminium at this size has L·m = 0.56: it
is already nearly isothermal, so shape cannot matter much.

### 8.4 The main finding, when does shape matter?

| Case | L·m | Baseline °C | Evolved °C | Gain |
|---|---|---|---|---|
| Aluminium 1 mm, still air | 0.33 | 537.6 | 529.0 | +1.7% |
| Aluminium 1 mm, 25 W/m²K | 0.52 | 242.4 | 234.2 | +3.9% |
| Aluminium 1 mm, forced | 0.80 | 126.9 | 122.1 | +5.3% |
| Aluminium 0.3 mm, forced | 1.46 | 140.7 | 127.3 | +12.7% |
| Steel 0.5 mm, forced | 2.29 | 162.7 | 136.9 | **+20.2%** |
| Steel 0.3 mm, strong fan | 4.17 | 124.7 | 102.7 | **+24.5%** |
| Low-k 1 mm, forced | 5.11 | 237.1 | 190.6 | +23.0% |

A clean monotonic trend. **The 15% target is met at L·m ≥ 2.3.** This is a predictive rule: tell me
your material, thickness, airflow and size, and I can tell you *before running anything* whether
evolutionary design is worth the trouble.

### 8.5 The falsification test, and the reversal

Then I tested the assumption underneath all of it.

| Case | Originally claimed | Same design, judged with airflow | Lost |
|---|---|---|---|
| Aluminium 1 mm forced (L·m 0.8) | +5.3% | **−77.3%** | 82.6 pp |
| Aluminium 0.3 mm forced (L·m 1.5) | +12.8% | **−58.2%** | 71.0 pp |
| Steel 0.5 mm forced (L·m 2.3) | +20.3% | **−37.7%** | 57.9 pp |
| Steel 0.3 mm strong fan (L·m 4.2) | **+24.5%** | **−6.5%** | 31.1 pp |

**The compact blob was largely an artifact of assuming constant h.** Judged by a model that
penalises burying metal, it loses to straight fins almost everywhere.

Why? Because **straight fins are airflow-aware by construction.** Every part of a fin has open air
on both sides. That is precisely why engineers use them, a fact my original model was blind to,
and which the corrected model rediscovered.

### 8.6 What happens when the optimiser knows about airflow

Giving the algorithm the better physics (fitness v5):

| Design (all judged with airflow) | Peak °C |
|---|---|
| Straight fins | 195.4 |
| v4 evolved (constant h) | 205.9 |
| **v5 evolved (airflow-aware)** | **183.0** |

**+7.7% over straight fins** at L·m 4.2, a much smaller claim than +24.5%, but one that survives
its own strongest test.

And the shape it produces is no longer a blob. It grows branching arms into open air
**independently reinventing the fin**, then improving on it. An algorithm that knew nothing about
heat sinks converged on the same basic strategy human engineers use, and then found a better
arrangement of it.

That is a far better story than the original one.

---

## 9. What's wrong with it (limitations)

Written plainly, because pretending otherwise would undermine everything above.

1. **2D only.** Real heat sinks are 3D. No out-of-plane spreading.
2. **The airflow model is a geometric proxy, not CFD.** No flow direction, no boundary layers, no
   Reynolds number, no turbulence. It captures "buried metal cools worse" and nothing more.
3. **The 15% floor and 3-cell radius in the occlusion model are estimates**, not measured values.
   The *direction* of the correction is right; the magnitude is uncertain.
4. **No radiation.** At the temperatures in some presets (200 °C+) radiation would matter.
5. **Steady state only.** No transients, no thermal mass, no duty cycling.
6. **Manufacturability is a soft penalty**, not a real constraint. Some designs would be awkward to
   make.
7. **Grid resolution 1.5 mm.** Features finer than ~2 cells are not modelled honestly.
8. **Nothing has been physically built or measured.** Everything here is simulation.

> **The honest summary:** this shows a shape that is better inside my simplification. That is a
> hypothesis about reality, not a measurement of it.

### What would make it much stronger

Build one. 3D-print or cut two heat sinks, one straight-finned, one evolved, stick a resistor
and a thermocouple on each, and measure. That single experiment would be worth more than any
amount of extra simulation.

---

## 10. How to run and deploy it yourself

### Just use the tool

Open `finch/index.html` in any browser. That's it. It works offline, on a phone, with no install.

### Publish it free

**Easiest, Netlify Drop:**
1. Go to [app.netlify.com/drop](https://app.netlify.com/drop)
2. Drag the whole `finch` folder onto the page
3. You get a live URL in about 30 seconds. No account needed.

**Alternative, GitHub Pages:** push the repo, Settings → Pages → deploy from main branch.

### Reproduce all the results

Needs Python with numpy, scipy, matplotlib.

```bash
cd sim
python3 validate.py        # SC1: prove the solver is honest      (~5 s)
python3 cheat_log.py       # the four fitness exploits            (~15 s)
python3 benchmark.py       # head-to-head, 10 seeds               (~12 min)
python3 regime.py          # the L·m sweep, the main finding      (~2 min)
python3 airflow_test.py    # the falsification test               (~4 min)
python3 figures.py         # regenerate all 8 figures             (~5 s)
```

Every script writes a CSV or JSON next to itself, so numbers can be pulled straight into a report.

### File map

```
finch/index.html          the tool, self-contained, deployable, no dependencies
finch/index_v1_backup.html   the first interface, kept for the report's before/after

sim/physics.py            solver (direct sparse + red-black SOR), airflow model,
                          analytical fin equation for validation
sim/validate.py           SC1 test suite
sim/evolve.py             genetic algorithm, fitness v1-v5, connected-growth representation
sim/cheat_log.py          deliberately runs the flawed fitness functions
sim/benchmark.py          tuned baseline + 10-seed head-to-head
sim/regime.py             the L·m sweep
sim/airflow_test.py       the falsification test
sim/figures.py            generates all figures

figures/                  8 figures + 4 tool screenshots
sim/*.csv, *.json         raw numbers
RESULTS.md                condensed evidence pack
FINCH_GUIDE.md            this document
```

---

## 11. Glossary

| Term | Meaning |
|---|---|
| **Conduction** | Heat moving through solid material |
| **Convection** | Heat carried away by air moving past a surface |
| **k** | Thermal conductivity. Aluminium ≈ 205, steel ≈ 50. Higher = heat spreads further |
| **h** | Convection coefficient. Still air ≈ 10, fan ≈ 60, strong fan ≈ 120+ |
| **t_z** | Plate thickness |
| **m** | Fin parameter, √(2h/(k·t_z)). **1/m** = how far heat usefully travels |
| **L·m** | Sink size ÷ heat travel distance. **The number that predicts whether shape matters** |
| **Isothermal** | All at the same temperature. What happens when L·m ≪ 1 |
| **Fitness function** | The score the algorithm maximises. Where all the thinking happens |
| **Genetic algorithm** | Optimisation by simulated evolution: score, select, breed, mutate, repeat |
| **Topology optimisation** | The engineering name for "let the computer decide where material goes" |
| **SOR** | Successive Over-Relaxation, an iterative solver that overshoots deliberately to converge faster |
| **Red-black ordering** | Chessboard update pattern that makes SOR both stable and parallel |
| **Dirichlet boundary** | A fixed-temperature edge condition |
| **Steady state** | Nothing changing with time; heat in = heat out |
| **Openness** | My measure of how much open air surrounds a cell, 0 (buried) to 1 (exposed) |
| **pp** | Percentage points, the difference between two percentages |

---

## Sources

- Lohn, Hornby & Linden, *Computer-Automated Evolution of an X-Band Antenna for NASA's Space
  Technology 5 Mission*, MIT **Evolutionary Computation** 19(1). First computer-evolved hardware in
  space, flown 22 March 2006.
- McClelland, R., *Generative Design and Digital Manufacturing*, NASA Goddard / SPIE 2022. Evolved
  structures: >3× structural performance, >10× faster development, ~2/3 mass saving.
- LEAP 71, Noyron Large Computational Engineering Model. Aerospike hot-fired 18 Dec 2024, worked
  first attempt; 20 kN methalox engines spec-to-ignition in under three weeks, Dec 2025.
- Incropera & DeWitt, *Fundamentals of Heat and Mass Transfer*, the analytical fin equation used
  for validation.
- Sigmund, O. et al., DTU TopOpt group, the 88-line and 99-line topology optimisation codes.
