# FINCH, Explained From Zero

Everything: what it is, what the Python does, what the browser does, the physics,
how to use it, and how to read every number on screen.

---

## Contents

- [Part 1. The one paragraph version](#part-1-the-one-paragraph-version)
- [Part 2. The problem being solved](#part-2-the-problem-being-solved)
- [Part 3. The physics](#part-3-the-physics)
- [Part 4. The two physics models](#part-4-the-two-physics-models)
- [Part 5. The search algorithm](#part-5-the-search-algorithm)
- [Part 6. Python vs JavaScript, who does what](#part-6-python-vs-javascript-who-does-what)
- [Part 7. Every Python file](#part-7-every-python-file)
- [Part 8. The browser app, file anatomy](#part-8-the-browser-app-file-anatomy)
- [Part 9. How to use it](#part-9-how-to-use-it)
- [Part 10. How to read every number on screen](#part-10-how-to-read-every-number-on-screen)
- [Part 11. All the results](#part-11-all-the-results)
- [Part 12. How to run everything yourself](#part-12-how-to-run-everything-yourself)
- [Part 13. Answers to hard questions](#part-13-answers-to-hard-questions)
- [Part 14. Glossary](#part-14-glossary)

---

## Part 1. The one paragraph version

FINCH designs heat sinks by evolution instead of by drawing them. It creates a
population of random metal shapes, calculates the temperature of each using real
physics, keeps the coolest few, breeds and mutates them, and repeats hundreds of
times per second. Nobody designs the output. The output is whatever survived. It
then compares that evolved shape against the best conventional finned design, using
exactly the same amount of metal, and reports which is cooler.

**It is not an AI.** Nothing is trained. There is no neural network and no training
data. It is a search algorithm plus a physics simulator.

---

## Part 2. The problem being solved

### What a heat sink is

The finned lump of metal on anything that gets hot: an LED bulb, a laptop chip, a
phone charger, a car inverter. Its job is to take heat out of one small hot spot and
spread it into the air fast enough that the chip does not cook itself.

### Why the shape is interesting

Almost every heat sink you have ever seen has straight fins radiating outward. Not
because anyone proved that is optimal, but because **straight fins are cheap to
extrude**. Push hot aluminium through a shaped die and straight fins fall out. Curved,
branching, or organic shapes cost far more to manufacture.

So there is a genuine open question: if you ignore manufacturing convenience, what
shape actually cools best?

### Why evolution instead of design

A human designer starts from shapes they already know and modifies them. An
evolutionary algorithm has no memory of prior designs, so it explores arrangements no
engineer would draw.

This is not a new idea. NASA's **ST5 antenna** was evolved by a genetic algorithm in
2006. It looks like a bent paperclip, it outperformed the antenna built by the
mission's professional contractor, and it became the first computer-evolved hardware
to fly in space. Engineer Jason Lohn's comment: *"No human would build an antenna as
crazy as this."*

---

## Part 3. The physics

### The model in one sentence

A thin flat plate of metal, viewed from above, divided into a grid of square cells.
Each cell is either metal or air. Heat spreads sideways through the metal by
**conduction**, and leaves the flat faces into the surrounding air by **convection**.

### Conduction: heat moving through metal

Heat flows from hot to cold. Between two touching metal cells, the flow rate depends
on the temperature difference and on the material's **thermal conductivity, k**:

| Material | k (W/m·K) | Meaning |
|---|---|---|
| Copper | 400 | Superb, heat travels far |
| Aluminium | 205 | Very good, the standard choice |
| Steel | 50 | Poor, heat barely spreads |

In the code, the conductance between two neighbouring cells is:

```
G_cond = k * t_z
```

where `t_z` is the plate thickness. There is a small surprise here: `dx` cancels out.
The face area between cells is `dx * t_z` and the distance between centres is `dx`, so
`G_cond = k * (dx * t_z) / dx = k * t_z`, independent of grid resolution.

### Convection: heat leaving into air

Air moving past a surface carries heat away. The rate depends on **h**, the convection
coefficient:

| Situation | h (W/m²·K) |
|---|---|
| Still air | about 10 |
| Gentle airflow | about 25 |
| Decent fan | about 60 |
| Strong fan | 120 or more |

Both flat faces of the plate lose heat, which is where the factor of 2 comes from:

```
G_conv = 2 * h * dx * dx
```

### The balance equation

At **steady state** (nothing changing with time), for every metal cell:

> heat arriving from neighbours + heat injected by the chip = heat lost to the air

Written out, for cell (i, j):

```
sum over metal neighbours: G_cond * (T_neighbour - T_cell)
  - 2 * h * dx^2 * (T_cell - T_inf)      <- convection from both faces
  + Q_cell                                <- watts injected by the chip
  = 0
```

One equation per metal cell, all solved simultaneously. That is the entire simulator.

### The fin parameter, m

This is the single most important quantity in the project:

```
m = sqrt( 2h / (k * t_z) )
```

**1/m is the natural length scale**: roughly how far heat travels along the metal
before it has all leaked away into the air.

- Thick, conductive metal in still air gives a **large 1/m**. Heat travels far.
- Thin, poor metal with a strong fan gives a **small 1/m**. Heat barely moves.

### L·m: the number that predicts everything

Compare the size of your heat sink (L) to that natural length scale:

```
L·m  =  (half-width of the sink)  /  (1/m)
```

| L·m | What it means | Can evolution win? |
|---|---|---|
| Much less than 1 | Heat reaches everywhere. The whole sink is nearly one temperature. | Barely. There is nothing to win. |
| Around 1 to 2 | Heat is starting to struggle at the edges. | Somewhat. |
| Much greater than 1 | Heat cannot reach the extremities at all. Metal out there is dead weight. | Yes. Shape decides everything. |

This is why the same algorithm gives a boring +1.7% on thick aluminium and a dramatic
+24.5% on thin steel. Not because it works better, but because in one case there is
nothing available to win.

---

## Part 4. The two physics models

This is the heart of the whole project, so read this part twice.

### Model A: Constant h (the convenient lie)

Assume every piece of metal sheds heat into the air equally well, no matter where it
sits. This is the standard textbook simplification.

It is **wrong**, and specifically it is wrong in a way that matters. Metal buried in
the middle of a solid lump has hardly any moving air around it. The air there is
trapped and stagnant.

Under this model, packing metal tightly near the chip is free, so the optimiser
produces a **dense compact blob** and reports a big win.

### Model B: Airflow occlusion (the honest one)

Each cell looks at how much open air is nearby. In `physics.py`:

```python
def openness(mask, radius=3):
    air = (~mask).astype(float)
    return uniform_filter(air, size=2*radius+1, mode="constant", cval=1.0)

def h_field(mask, mat, radius=3, h_min_frac=0.15):
    phi = openness(mask, radius=radius)
    return mat.h * (h_min_frac + (1.0 - h_min_frac) * phi)
```

In words: take a box average of the *air* around each cell. A cell with air all
around scores openness near 1 and keeps 100% of its cooling. A cell buried deep inside
metal scores near 0 and keeps only **15%**.

The `cval=1.0` matters: it treats everything outside the grid as open air, which is
correct, because a fin sticking out at the edge really is exposed.

### Why this is the finding

Under Model A, evolution claims **+24.5%**.

I wrote in my notes that constant h was probably wrong. So I built Model B
specifically to attack my own result. Judged by the honest model, that same blob
scores **minus 6.5%**. It suffocates.

Then, when evolution is allowed to run *with* Model B, it stops building blobs and
grows arms out into open air. **It independently reinvents the fin**, then arranges it
better, for a real gain of **+7.7%**.

So straight fins are not unimaginative. Every part of a fin has open air on both
sides, which is exactly the right answer to the real problem. My first model was blind
to that.

**Honest limitation:** Model B is a geometric proxy, not fluid dynamics. It has no
flow direction, no boundary layers, no Reynolds number. The 15% floor and 3-cell
radius are estimates. Its value is that it is falsifiable, and testing it changed the
conclusion.

---

## Part 5. The search algorithm

### The loop

```
1. GENERATE   make a population of random designs   (all terrible)
2. SIMULATE   solve the temperature of each one     (real physics)
3. SELECT     keep the best few
4. BREED      combine and mutate the winners
5. REPEAT     a few hundred times
```

Nothing learns. A shape appears because the bad ones keep getting deleted. It is
closer to **breeding dogs than teaching a student**: no individual dog learns
anything, you just keep the puppies you like and repeat for generations.

### How a design is stored

A grid of on/off cells. Critically, **designs are grown outward from the chip**, so
every cell is connected by construction.

This one decision was worth more than everything else combined. See Part 11 for the
bug it fixed.

### The fitness function: the actual creative act

This is the number the algorithm tries to maximise. Choosing it *is* the engineering,
because the optimiser will exploit any loophole you leave. `evolve.py` keeps all five
versions on purpose:

| Version | Score | What went wrong |
|---|---|---|
| v1 | minimise **mean** temperature | Grew a huge cool fringe far from the chip to drag the average down. The chip itself ran **hottest of all versions**. |
| v2 | minimise **peak** temperature | No budget enforced, so it tried to fill the entire grid. |
| v3 | v2 + hard material budget | One-cell-wide tendrils, right at the resolution limit where the simulation is least trustworthy. |
| v4 | v3 + thin-feature penalty | No exploit found. Used for the constant-h results. |
| v5 | v4 + airflow occlusion | The honest version. Used for all final results. |

Version 5, in full:

```python
score = -( peak_temperature
           + 0.15 * fraction_of_thin_cells * (peak - T_ambient) )
         with airflow-aware h
         and instant disqualification if over the material budget
```

Every clause exists because an earlier version got exploited.

### Selection, crossover, mutation

- **Elitism.** The best few survive untouched into the next generation.
- **Crossover.** Two parents are spliced along a random line, then repaired for
  connectivity and refilled to the budget.
- **Mutation.** Prune some tip cells, grow some perimeter cells, top back up to budget.

**Pruning is biased towards the coldest tips.** Cold metal is doing no work, so
removing it frees budget for somewhere useful.

**Growth is deliberately random.** I tried biasing it towards the hottest neighbouring
metal, and it made things clearly worse: 183.0°C became 195.3°C, and population
diversity collapsed from 0.28 to 0.15. Greedily piling metal against the chip is a
local optimum. What actually helps is building conducting paths outward, and a greedy
rule cannot see that because the payoff arrives several cells later.

### Why the budget is always topped up

Unused metal is wasted metal. If a design may use 472 cells and only uses 300, it is
throwing away a third of its allowance. Forcing every design to spend its full budget
means they compete on **where the metal goes**, which is the actual question.

### Annealing and auto-stop

The mutation rate decays as the run proceeds: explore early, refine late.

```javascript
const rate = base * (1 - 0.55 * Math.min(gen/260, 1));
```

If nothing improves for 70 generations the search stops itself and says so. About 95%
of all progress arrives in the first 50 generations, so a flat line after that is the
correct result, not a broken one.

---

## Part 6. Python vs JavaScript, who does what

A reasonable question: why are there two implementations?

| | Python (`sim/`) | JavaScript (`finch/index.html`) |
|---|---|---|
| **Role** | The laboratory | The exhibit |
| **Who runs it** | Me, offline | Anyone, in a browser |
| **Solver** | Direct sparse matrix solve (exact) | Red-black SOR (iterative) |
| **Purpose** | Validation, experiments, figures, CSV data | Live interactive demonstration |
| **Speed** | 2.5 ms per solve | about 45 generations per second |
| **Output** | Numbers, charts, evidence | A thing you can play with |

### The important part

**I wrote the JavaScript engine as a separate implementation, not a translation.**
That was deliberate. If I had transpiled the Python, agreement between them would
prove nothing, because both would contain the same mistakes.

Because they were written independently, agreement is real evidence:

| Cross-check | Python | JavaScript | Difference |
|---|---|---|---|
| Peak temperature, constant h | 123.9503 °C | 123.9501 °C | **0.0002 °C** |
| Peak temperature, airflow | 192.0825 °C | 192.0824 °C | **0.0001 °C** |
| Openness field | (scipy `uniform_filter`) | (integral image) | **4.9 × 10⁻⁷** |

Two languages, two separately written solvers, same answer to four decimal places.

---

## Part 7. Every Python file

### `sim/physics.py`, the simulator

The foundation. Everything else depends on it being correct.

| Function | What it does |
|---|---|
| `class Material` | Holds k, t_z, h, T_inf. The `.m` property computes the fin parameter. |
| `openness(mask, radius)` | Box average of the air field. 0 = buried, 1 = fully exposed. |
| `h_field(mask, mat)` | Converts openness into a per-cell convection coefficient. |
| `solve(...)` | **The main solver.** Builds one linear equation per metal cell and solves them all at once with a sparse matrix. Exact. |
| `solve_iterative(...)` | Red-black SOR. The reference for the browser version. |
| `analytical_fin(...)` | The textbook fin equation. **The thing we validate against.** |
| `analytical_fin_heat(...)` | Total heat dissipated by that same fin. |

The solver builds a matrix where each row says "the heat flowing into this cell equals
the heat flowing out", then `scipy.sparse.linalg.spsolve` solves the whole system.

### `sim/validate.py`, proving the simulator is honest

**This is the gate for the entire project.** Before claiming anything, the solver has
to reproduce physics settled a century ago:

$$\frac{T(x)-T_\infty}{T_b-T_\infty} = \frac{\cosh(m(L-x))}{\cosh(mL)}$$

Four tests, all currently passing:

| Test | Result |
|---|---|
| Temperature profile vs analytical, nx=320 | **0.0001%** error |
| Grid convergence | error falls **×4** each time cell size halves |
| Total heat dissipated | **0.000%** error |
| Six different materials | all under **0.002%** |
| Browser solver vs Python reference | **0.00001 °C** |

That ×4 convergence is the strongest single piece of evidence. It is not merely
"close": it is failing in exactly the mathematical pattern that second-order
discretisation theory predicts.

Raw data, from `validation_results.csv`:

| Grid cells | Cell size | Max error |
|---|---|---|
| 10 | 5.00 mm | 0.0751% |
| 20 | 2.50 mm | 0.0189% |
| 40 | 1.25 mm | 0.0047% |
| 80 | 0.625 mm | 0.0012% |
| 160 | 0.3125 mm | 0.0003% |
| 320 | 0.156 mm | 0.0001% |

Each row is roughly a quarter of the one above it.

### `sim/evolve.py`, the genetic algorithm

| Piece | What it does |
|---|---|
| `class Problem` | The brief: grid size, chip position, material budget, watts. |
| `largest_connected(...)` | Flood fill from the chip. Discards floating islands. |
| `fitness_v1` … `v5` | The five scoring functions. All kept as evidence. |
| `random_design(...)` | Grows a random connected design outward from the chip. |
| `mutate(...)` | Cold-biased pruning, random growth, refill to budget. |
| `crossover(...)` | Splices two parents, repairs, refills. |
| `evolve(...)` | The main loop. |
| `evaluate(...)` | Final scoring under **both** physics models. |

### `sim/cheat_log.py`, deliberately breaking things

Runs the flawed fitness functions on purpose and records how the optimiser exploits
each one. Output in `cheat_log.csv`:

| Version | Peak °C | Mean °C | Exploit |
|---|---|---|---|
| v1 | 288.87 | **237.02** | Cool fringe drags the mean down, chip runs hottest |
| v2 | 283.88 | 271.41 | Tried to fill the grid |
| v3 | 283.88 | 271.41 | One-cell tendrils |
| v4 | 284.90 | 261.76 | None found |

**v1 has the lowest mean and the highest peak.** It optimised the number it was given,
perfectly, and that number was the wrong one.

### `sim/benchmark.py`, the fair fight

Two design decisions make this honest:

1. **The baseline is tuned, not strawmanned.** `best_baseline()` tries 18 conventional
   configurations (4, 6, 8, 10, 12, 16 fins × 1, 2, 3 cells thick) and keeps the best.
2. **Identical metal.** The evolved design is capped at exactly the baseline's cell count.

Then 10 runs from different random seeds, to prove the result is not luck.

### `sim/regime.py`, the main scientific result

Sweeps L·m across seven material and airflow combinations. This is where the project's
actual finding comes from. See Part 11.

### `sim/airflow_test.py`, the falsification test

**The most important script in the project.** It tests whether the headline result
survives a more honest physics model. It did not. See Part 11.

### `sim/figures.py`, the charts

Generates all eight report figures as PNGs into `figures/`.

---

## Part 8. The browser app, file anatomy

One self-contained file, `finch/index.html`, about 45 KB. No build step, no
dependencies, no install, works offline.

### Structure

```
<style>    all the CSS
<body>     header, two simulation panels, result, chart, side controls, help drawer
<script>   the engine (ported from Python) + the UI layer
```

### The engine section (about 290 lines)

| Function | Python equivalent |
|---|---|
| `solveT(mask, iters, useAirflow)` | `solve_iterative()` |
| `hField(mask)` | `h_field()` |
| `connected(mask, out)` | `largest_connected()` |
| `fitness(mask)` | `fitness_v5()` |
| `randomDesign()` | `random_design()` |
| `mutate(src, rate)` | `mutate()` |
| `crossover(a, b)` | `crossover()` |
| `radialFins(n, w)` / `bestBaseline()` | `radial_fins()` / `best_baseline()` |

Key constants:

```javascript
const N = 44;          // 44 x 44 grid
const T_INF = 35.0;    // ambient, a Bengaluru summer
let AIRFLOW = true;    // honest model on by default
const R_OCC = 3, H_MIN = 0.15;   // occlusion radius and floor
```

One JavaScript-specific trick: `hField` uses an **integral image** (summed-area table)
to compute the box average in one pass, because scipy's `uniform_filter` does not exist
in a browser. It matches scipy to 4.9 × 10⁻⁷.

### The UI section

`paint()` draws a heat map. `drawPlot()` builds the SVG chart. `step()` runs one
generation. `showBest()` updates every number on screen. `recompute()` rebuilds
everything when a setting changes.

---

## Part 9. How to use it

Open `finch/index.html` in any browser.

### The 60-second version

1. Press **Evolve**.
2. Watch the right panel reorganise while its temperature falls.
3. Watch the chart: dashed red line is the human baseline, teal curve is evolution.
4. It stops itself when converged and tells you what it achieved.
5. Flip the **physics model** in the side column and run again. The answer changes
   completely.

### Every control

| Control | What it does | Try this |
|---|---|---|
| **Physics model** | Airflow occlusion (honest) or constant h (convenient lie). | Flip it and re-run. This is the project. |
| **Material** | Sets k, thickness, and airflow. The L·m meter shows how hard the problem is. | Compare `Aluminium 1mm, still air` (L·m 0.3) with `Steel 0.3mm, strong fan` (L·m 4.2). |
| **Metal allowed** | Budget as a % of the grid. Both designs always get the identical count. | Drop to 10% and watch both suffer. |
| **Chip power** | Watts injected. Scales all temperatures, does not change which shape wins. | |
| **Mutation rate** | How much children differ from parents. | 0.5% gets stuck, 12% never settles, 3.5% is right. |
| **Designs per gen** | Population size. | Bigger is better but slower. |
| **Edit the problem** | Draw extra chips or blocked areas on the right panel. | Add a second chip in a corner and watch it bridge. |
| **Save PNG** | Exports both panels labelled, side by side. | Drop straight into a report. |

### Keyboard

| Key | Action |
|---|---|
| `space` | Run or stop |
| `A` | Flip the physics model |
| `R` | Reset |
| `Esc` | Close the help drawer |

### Three experiments worth doing

**1. Prove that L·m predicts the winner.** Run `Aluminium 1mm, still air`, note the
tiny gain. Then `Steel 0.3mm, strong fan`. Same algorithm, same budget, completely
different stakes.

**2. Watch the blob suffocate.** Set `Steel 0.3mm, strong fan`, switch to **constant
h**, evolve to convergence. You get a dense blob. Now flip to **airflow occlusion**.
The baseline and the whole picture change.

**3. Break it on purpose.** Set mutation to 12% and watch it thrash, never settling.
Then 0.5% and watch it polish one mediocre idea forever.

---

## Part 10. How to read every number on screen

### The two simulation panels

```
HUMAN DESIGN                      192.1°C
16 fins, 272 cells
[heat map]
44% wasted
```

| Element | Meaning |
|---|---|
| **HUMAN DESIGN** | The control group. Best of 18 conventional fin layouts. |
| **EVOLVED** | The search result. Starts as random noise. |
| **16 fins, 272 cells** | The winning fin configuration and how much metal it uses. |
| **generation 364, 272 cells** | How many rounds have run. **Cell count is always identical to the baseline.** |
| **192.1°C** | **Peak temperature.** The hottest point. This is what kills a chip, so it is what everything is scored on. |
| **44% wasted** | Fraction of metal sitting in the coldest quarter of the temperature range. Heat never reached it, so it is dead weight. |
| **Teal border + COOLER tag** | This design is currently winning. |

### The colour scale

```
35°  [dark navy -> blue -> teal -> gold -> orange -> red]  192°
```

Both panels always use the **same scale**, so comparing them by eye is fair.

**Dark blue means wasted.** If part of a design is dark blue it is sitting at room
temperature, which means heat never got there.

### The result strip

> Evolved is **17.7°C** cooler, **11.3%** of the temperature rise, on identical metal.

Why "of the temperature rise" and not just a raw percentage? Because ambient is 35°C
and you can never go below it. What matters is the rise above ambient:

```
improvement = (baseline_peak - evolved_peak) / (baseline_peak - 35) * 100
```

If it loses, the strip says so, and explains why fins are hard to beat.

### The chart

| Element | Meaning |
|---|---|
| **Dashed red line** | The human baseline. Cross below it and you are winning. |
| **Teal curve** | The evolved design's peak temperature. Falls steeply, then flattens. |
| **Dot** | Current generation. |
| **Y axis** | Temperature in °C. |
| **X axis** | Generation, on a **square-root scale** so the first 50 generations get the space they deserve. |
| **Progress bar** | How much of the total achievable gain has been captured. |
| **Phase label** | "Finding the rough shape" → "Most of the progress happens here" → "Refining, small gains now" → "Converged". |

**The curve is meant to flatten.** About 95% of the gain arrives in the first 50
generations.

### The L·m meter

A gradient bar with a pin, plus one line of plain English that changes:

- L·m below 1: *"Heat reaches everywhere easily, so shape barely matters."*
- L·m 1 to 2.3: *"Heat is starting to struggle to reach the edges."*
- L·m above 2.3: *"Heat cannot reach the extremities. Where the metal goes decides everything."*

### The header stats

> **364** gens · **45**/sec

Generations completed, and speed. Typically 40 to 45 per second.

---

## Part 11. All the results

### 11.1 The simulator is trustworthy

| Test | Target | Result |
|---|---|---|
| Profile vs analytical | under 5% | **0.0001%** |
| Grid convergence | 2nd order | **exactly ×4 per halving** |
| Total heat | under 5% | **0.000%** |
| Browser vs Python, constant h | n/a | **0.0002 °C** |
| Browser vs Python, airflow | n/a | **0.0001 °C** |

### 11.2 The three bugs that nearly invalidated everything

**Bug 1: the browser solver exploded.**

```
 10 sweeps ->       2,849 °C
 20 sweeps ->  14,204,000 °C
 40 sweeps ->      9.8e14 °C  -> NaN
```

Cause: Jacobi iteration with over-relaxation (ω = 1.8). Over-relaxation is only stable
for Gauss-Seidel, which uses already-updated neighbour values within a sweep. Jacobi
uses only old values, so ω > 1 overshoots and amplifies error every sweep.

It was catastrophic here because conduction dominates convection by a factor of
**10,496**, making the system essentially a Laplace equation, the worst case for
Jacobi.

Fix: red-black (chessboard) ordering. A red cell's four neighbours are all black, so
all red cells can update simultaneously, then all black. That *is* Gauss-Seidel, so
ω > 1 becomes legal, while each half-sweep stays one vectorised operation.

**Lesson: a numerical method can be silently wrong long before it visibly explodes.**

**Bug 2: the fitness function measured the wrong number.**

To save time, fitness evaluated designs with only 400 solver sweeps:

| Sweeps | Reported peak |
|---|---|
| 400 | **232.40 °C** |
| 3000 | 266.51 °C |
| direct solve | **266.51 °C** (exact) |

A 34 °C error. Worse than its size was its **direction**: an unconverged solve always
*under*-estimates the peak, and under-estimates most for designs where heat travels
furthest. **Evolution was partly selecting for designs my solver converged on quickly.**

Fix: at these grid sizes the direct sparse solve is both exact and about 20× faster
(2.5 ms vs 50 ms).

**Lesson: a biased error is far more dangerous than a large one.**

**Bug 3: the representation was wasting half the budget.**

First head-to-head: evolved designs lost by **minus 101%** (240 °C vs baseline 137 °C).

The algorithm was fine. The *representation* was broken. Designs were capped at 472
cells but only ever used about 220. Random noise at 15% density is almost entirely
**disconnected**, and the fitness function discarded every island not touching the
chip, but the budget still counted them.

| | Before | After |
|---|---|---|
| Cells used of 472 allowed | about 220 | **472** |
| Result vs baseline | **minus 101%** | **plus 5.3%** |

A 106-point swing from changing how designs are *encoded*, not how they are optimised.

**Lesson: how you represent the problem matters more than which algorithm you run.**

### 11.3 Head-to-head, aluminium, constant h

| | Peak °C |
|---|---|
| Best straight fins (6 fins, width 2, 472 cells) | 137.20 |
| Evolved, best of 10 seeds | **131.79** |
| Evolved, mean of 10 seeds | 131.84 |
| Standard deviation across seeds | **0.03** |

Ten independent runs landing within 0.03 °C means this is a real optimum, not noise.
But +5.3% missed the 15% target I had set.

### 11.4 Why the target was wrong, not the algorithm

| | °C |
|---|---|
| Baseline | 137.20 |
| Evolved | 131.79 |
| **Isothermal floor** (a *perfect* conductor, same metal) | **129.16** |

The entire physically available prize was **8.03 °C**. Evolution captured **5.41 °C,
which is 67% of everything there was to win.** 15% was never reachable. Aluminium at
this size has L·m = 0.56, so it is already nearly isothermal and shape cannot matter
much.

### 11.5 The main finding: when does shape matter?

From `regime.csv`:

| Case | L·m | Baseline °C | Evolved °C | Gain | % of what was available |
|---|---|---|---|---|---|
| Aluminium 1mm, still air | 0.33 | 537.6 | 529.0 | +1.7% | 78% |
| Aluminium 1mm, 25 W/m²K | 0.52 | 242.4 | 234.3 | +3.9% | 76% |
| Aluminium 1mm, forced | 0.80 | 126.9 | 122.1 | +5.2% | 69% |
| Aluminium 0.3mm, forced | 1.46 | 140.7 | 127.3 | +12.7% | 65% |
| Steel 0.5mm, forced | 2.29 | 162.7 | 136.9 | **+20.2%** | 60% |
| Steel 0.3mm, strong fan | 4.17 | 124.7 | 102.7 | **+24.5%** | 47% |
| Low-k 1mm, forced | 5.11 | 237.1 | 190.6 | +23.0% | 40% |

A clean monotonic trend. **This is a predictive rule**: tell me your material,
thickness, airflow and size, and I can say *before running anything* whether
evolutionary design is worth the trouble.

### 11.6 The falsification test, and the reversal

From `airflow_test.csv`:

| Case | Claimed (constant h) | Same design, judged with airflow | Lost |
|---|---|---|---|
| Aluminium 1mm forced (L·m 0.8) | +5.3% | **−77.3%** | 82.6 pp |
| Aluminium 0.3mm forced (L·m 1.5) | +12.8% | **−58.2%** | 71.0 pp |
| Steel 0.5mm forced (L·m 2.3) | +20.3% | **−37.7%** | 57.9 pp |
| Steel 0.3mm strong fan (L·m 4.2) | **+24.5%** | **−6.6%** | 31.1 pp |

Look at the openness column in the raw CSV: the v4 blob scores **0.21**, the v5
airflow-aware design scores **0.38 to 0.52**. The blob is more than twice as buried.

### 11.7 What happens with honest physics

| Design (all judged with airflow) | Peak °C |
|---|---|
| Straight fins | 195.4 |
| v4 evolved (constant h) | 205.9 |
| **v5 evolved (airflow-aware)** | **183.0** |

**+7.7% over straight fins.** Much smaller than +24.5%, but it survives its own
strongest test. And the shape is no longer a blob: it grows branching arms into open
air. **The algorithm reinvented the fin, then improved on its arrangement.**

### 11.8 The honest headline

> I got an impressive result, suspected it was fake, built a better test, proved it
> was fake, then got a smaller result that survives.

---

## Part 12. How to run everything yourself

### The app

Open `finch/index.html`. That is it.

To publish free: drag the `finch` folder onto
[app.netlify.com/drop](https://app.netlify.com/drop). Live URL in about 30 seconds,
no account needed.

### The Python

Needs numpy, scipy, matplotlib.

```bash
cd sim
python3 validate.py        # prove the solver is honest        ~2 s
python3 cheat_log.py       # the four fitness exploits         ~10 s
python3 benchmark.py       # head-to-head, 10 seeds            ~12 min
python3 regime.py          # the L·m sweep, the main finding   ~2 min
python3 airflow_test.py    # the falsification test            ~4 min
python3 figures.py         # regenerate all 8 figures          ~5 s
```

Every script writes a CSV or JSON beside itself.

### Where the data lives

| File | Contents |
|---|---|
| `validation_results.csv` | Grid convergence proof |
| `cheat_log.csv` | The four fitness exploits |
| `benchmark.csv` | 10 seeds, head-to-head |
| `convergence.csv` | Fitness per generation, all seeds |
| `regime.csv` | **The L·m sweep, the main result** |
| `airflow_test.csv` | **The falsification test** |
| `summary.json` | Headline numbers |

---

## Part 13. Answers to hard questions

**"Is this an AI?"**
No. Nothing is trained. No neural network, no weights, no training data. It is a
search algorithm plus a physics simulator. An LLM helped me write the code, which is a
tool, like a calculator, and is not part of what the app does.

**"Did you write the code?"**
I directed it. I chose the physics, wrote the fitness functions, designed the
experiments, and found and fixed the bugs. An AI assistant typed a lot of the syntax.
I can explain every number the app produces and why.

**"How do you know the simulation is right?"**
It reproduces the analytical fin equation to 0.000%, and the error shrinks by exactly
a factor of 4 each time I halve the cell size, which is precisely what the mathematics
predicts. I also wrote the solver twice, in two languages, independently. They agree
to 0.0001 °C.

**"Why does it sometimes lose?"**
Because sometimes there is nothing to win. At low L·m the metal is nearly isothermal
and shape barely matters. Under the airflow model, straight fins are also genuinely
good, because every part of a fin has open air on both sides.

**"Why does it stop improving?"**
Because it has finished. About 95% of the gain arrives in the first 50 generations.
It auto-stops after 70 generations with no progress.

**"Is this actually useful?"**
Not yet. It is 2D, ignores radiation, and the airflow model is a crude geometric proxy
rather than real fluid dynamics. Nothing has been physically built. What it
demonstrates is a method, plus an honest account of how a modelling assumption can
manufacture a result that is not real.

**"What surprised you?"**
That my best result was wrong, and that the algorithm, given better physics,
reinvented the fin on its own. Human engineers were not being unimaginative. They were
solving the real problem, and my first model was not.

**"What would make it much stronger?"**
Build one. Cut or 3D-print two heat sinks, one straight-finned and one evolved, stick
a resistor and a thermocouple on each, and measure. One afternoon of work, worth more
than any amount of extra simulation.

### The limitations, stated plainly

1. **2D only.** Real heat sinks are 3D.
2. **The airflow model is a geometric proxy, not CFD.** No flow direction, no boundary
   layers, no turbulence.
3. **The 15% floor and 3-cell radius are estimates**, not measured values. The
   *direction* of the correction is right, the magnitude is uncertain.
4. **No radiation.** At 200 °C+ it would matter.
5. **Steady state only.** No transients, no thermal mass.
6. **Manufacturability is a soft penalty**, not a real constraint.
7. **Grid resolution 1.5 mm.** Features finer than 2 cells are not modelled honestly.
8. **Nothing has been physically built or measured.**

> This shows a shape that is better inside my simplification. That is a hypothesis
> about reality, not a measurement of it.

---

## Part 14. Glossary

| Term | Meaning |
|---|---|
| **Conduction** | Heat moving through solid material |
| **Convection** | Heat carried away by air moving past a surface |
| **k** | Thermal conductivity. Aluminium about 205, steel about 50 |
| **h** | Convection coefficient. Still air about 10, fan about 60, strong fan 120+ |
| **t_z** | Plate thickness |
| **T_inf** | Ambient air temperature, 35 °C here |
| **m** | Fin parameter, √(2h / (k·t_z)). **1/m** is how far heat usefully travels |
| **L·m** | Sink size ÷ heat travel distance. **The number that predicts whether shape matters** |
| **Isothermal** | All at the same temperature. What happens when L·m is much less than 1 |
| **Steady state** | Nothing changing with time. Heat in equals heat out |
| **Dirichlet boundary** | A fixed-temperature edge condition, used only in validation |
| **Peak temperature** | The hottest point in a design. What actually kills a chip |
| **Openness** | My measure of how much open air surrounds a cell, 0 buried to 1 exposed |
| **Fitness function** | The score the algorithm maximises. Where all the thinking happens |
| **Genetic algorithm** | Optimisation by simulated evolution: score, select, breed, mutate, repeat |
| **Elitism** | Keeping the best few designs untouched each generation |
| **Crossover** | Combining two parent designs into a child |
| **Annealing** | Reducing the mutation rate over time: explore early, refine late |
| **Convergence** | When the search stops finding improvements |
| **Topology optimisation** | The engineering term for letting a computer decide where material goes |
| **SOR** | Successive Over-Relaxation. An iterative solver that deliberately overshoots to converge faster |
| **Red-black ordering** | Chessboard update pattern that makes SOR both stable and parallelisable |
| **Jacobi / Gauss-Seidel** | Two iterative solving schemes. Gauss-Seidel uses fresh values within a sweep, Jacobi does not |
| **Integral image** | A summed-area table that makes box averages fast. Used in the JS occlusion model |
| **pp** | Percentage points, the difference between two percentages |

---

## Sources

- Lohn, Hornby & Linden, *Computer-Automated Evolution of an X-Band Antenna for NASA's
  Space Technology 5 Mission*, MIT **Evolutionary Computation** 19(1). First
  computer-evolved hardware in space, flown 22 March 2006.
- McClelland, R., *Generative Design and Digital Manufacturing*, NASA Goddard / SPIE
  2022. Evolved structures: over 3× structural performance, over 10× faster
  development, about two-thirds mass saving.
- LEAP 71, Noyron Large Computational Engineering Model. Aerospike hot-fired 18
  December 2024, worked first attempt.
- Incropera & DeWitt, *Fundamentals of Heat and Mass Transfer*. The analytical fin
  equation used for validation.
- Sigmund, O. et al., DTU TopOpt group. The 88-line and 99-line topology optimisation
  codes.
