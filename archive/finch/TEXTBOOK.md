# FINCH: everything you need to understand your own project

A complete explanation, from nothing to defending it in an oral quiz.

---

## How to use this

Read it in order. Each chapter builds on the previous one. Nothing assumes
knowledge you have not already been given inside this document.

There is exactly **one** formula you must be able to write from memory. It has
one square root in it. Everything else you need to be able to *explain in
words*, not reproduce algebraically.

At the end of each chapter there is a box called **The one thing**. If you
remember only that box, you can still answer a question on the chapter.

Chapters marked **[CORE]** are the six things you must know cold. Chapters
marked **[SUPPORTING]** are for when someone asks a follow-up question.

**Do not memorise this document.** Read a chapter, close the file, and try to
explain it out loud to yourself. If you cannot, read it again. Recognising text
feels like knowing it, and it is not the same thing.

---

# PART ONE: THE PHYSICS

## Chapter 1: What a heat sink is and why it has fins [CORE]

A computer chip turns electricity into heat. A small chip might produce 5 watts,
which is about the same as a small night light, but concentrated into an area
the size of a fingernail. If that heat is not removed, the chip gets hotter and
hotter until it fails.

A **heat sink** is a piece of metal bolted to the chip whose only job is to move
that heat into the air.

Why does it need fins? Because of the two-step journey heat has to make:

**Step 1, through the metal.** This is called **conduction**. Metal is very good
at it. Heat spreads through aluminium roughly the way ink spreads through water,
except much faster.

**Step 2, from the metal into the air.** This is called **convection**. Air is
very bad at accepting heat. This is the bottleneck. Almost all of the difficulty
in cooling anything is in step 2.

Because step 2 is the bottleneck, and because step 2 happens at the *surface*,
the way to improve cooling is to **increase the surface area** touching the air.
That is what fins are. A finned block has several times the surface area of a
plain block of the same mass.

This is why a radiator in a house has fins, why a motorcycle engine has ridges,
and why your laptop has a finned copper block inside it.

> **The one thing.** Heat gets out of metal easily and into air with great
> difficulty. Fins exist to increase the surface area available to the air,
> because that is where the bottleneck is.

---

## Chapter 2: The three ways heat moves [SUPPORTING]

You should be able to name all three and say which ones matter here.

**Conduction.** Heat moving through a solid material, by atoms jostling their
neighbours. Governed by the material's **thermal conductivity**, symbol `k`,
measured in W/(m·K). Aluminium is 205. Steel is 50. Aluminium is therefore about
four times better at spreading heat than steel. This matters enormously later.

**Convection.** Heat carried away by a moving fluid, in this case air. Air
touching the hot metal warms up, becomes less dense, rises, and is replaced by
cooler air. Governed by the **convection coefficient**, symbol `h`, measured in
W/(m²·K). Still air is about 10. A fan pushing air over the surface might give
60. A strong fan, 120.

There are two kinds:
- **Natural convection**, where the air moves only because heat makes it rise.
- **Forced convection**, where a fan pushes it. Much more effective, which is
  why `h` is six times larger.

**Radiation.** Every warm object emits infrared light and loses energy that way.
It requires no air at all; it is how the Sun heats the Earth across empty space.
It is usually ignored in small heat sink problems, and Chapter 8 explains why
this project does *not* ignore it.

All three are in your model. Conduction and convection do most of the work.

> **The one thing.** Conduction is heat through solids, convection is heat into
> moving air, radiation is heat emitted as infrared light. Your model includes
> all three.

---

## Chapter 3: The single most important idea [CORE]

This is the heart of your project. If you understand only one chapter, this is
the one.

**Heat does not travel indefinitely through metal.**

Picture heat leaving the chip and spreading outward through the plate. As it
travels, air is stripping it off the surface the entire way. So the further from
the chip you go, the less heat is still arriving, and the cooler the metal is.

Eventually you reach a distance where essentially nothing arrives. Metal beyond
that point is **dead weight**: it is bolted on, it costs the same money and
weight, and it does almost nothing.

That distance is the **conduction length**. This is the one formula you must
know:

```
              ┌───────┐
              │  k t  │
    L_c  =  ╲╱ ─────
                 2 h
```

Written on one line: `L_c = sqrt( k*t / (2*h) )`

Where:
- `k` = thermal conductivity of the metal, W/(m·K). Aluminium 205, steel 50.
- `t` = thickness of the plate, in metres. 1 mm is 0.001 m.
- `h` = convection coefficient, W/(m²·K). Still air 10, fan 60, strong fan 120.

### Reading the formula without doing any algebra

You can explain what the formula *means* just by looking at where each letter
sits:

- `k` is **on top**. Higher conductivity means heat travels further. Aluminium
  carries heat further than steel. That matches intuition.
- `t` is **on top**. A thicker plate is a wider pipe for heat, so heat travels
  further. Also intuitive.
- `h` is **on the bottom**. Better cooling means heat is stripped off *sooner*,
  so it travels a *shorter* distance. This one surprises people, and it is worth
  understanding: turning on a fan makes the sink cooler overall but makes the
  useful reach *shorter*.

### Worked example, do this one by hand

Aluminium, 1 mm thick, with a fan.

```
k = 205,  t = 0.001,  h = 60

k * t       = 205 * 0.001 = 0.205
2 * h       = 2 * 60      = 120
0.205 / 120 = 0.0017083
sqrt(0.0017083) = 0.0413 m = 41.3 mm
```

So heat travels about 41 mm before it is essentially spent.

### The table that is your entire project

Your plate is **44 cells across, each 1.5 mm, so 66 mm wide.**

| Configuration | k | t | h | L_c | vs 66 mm plate |
|---|---|---|---|---|---|
| Aluminium 1 mm, still air | 205 | 1.0 mm | 10 | **101 mm** | reaches everywhere easily |
| Aluminium 1 mm, fan | 205 | 1.0 mm | 60 | **41 mm** | reaches most of it |
| Aluminium 0.3 mm, fan | 205 | 0.3 mm | 60 | **23 mm** | outer regions dying |
| Steel 0.5 mm, fan | 50 | 0.5 mm | 60 | **14 mm** | most metal unreachable |
| Steel 0.3 mm, strong fan | 50 | 0.3 mm | 120 | **8 mm** | most metal dead weight |

**Now read that table and the prediction writes itself:**

> When `L_c` is large compared to the plate, heat reaches all the metal no
> matter how it is arranged. Shape barely matters, so the century-old fin design
> is already near optimal and there is almost nothing to win.
>
> When `L_c` is small compared to the plate, most positions are useless. Where
> you put each piece of metal decides everything. That is where a search should
> beat a fixed template.

This is a genuine scientific prediction, made before running anything, and it is
testable. That is exactly what your project tests.

> **The one thing.** `L_c = sqrt(kt/2h)` is how far heat travels before it is
> spent. Compare it to the 66 mm plate. Much bigger means shape does not matter.
> Much smaller means shape decides everything.

---

## Chapter 4: Where the formula comes from [SUPPORTING]

You do not need to derive this. You need to be able to say it is standard and
roughly why it looks the way it does.

It is the **fin equation**, from Incropera and DeWitt, the standard heat
transfer textbook. For a thin fin, balancing heat conducted along it against
heat lost from its surface gives:

```
    d²θ/dx²  =  (2h / kt) · θ
```

where `θ` is how much hotter the metal is than the surrounding air.

The solution to that equation is an exponential decay:

```
    θ(x) = θ(0) · e^(-x / L_c)
```

The temperature excess dies away exponentially with distance, and `L_c` is the
distance over which it falls to `1/e`, about 37 percent.

Computed for aluminium 1 mm with a fan, where `L_c` is 41.3 mm:

| Distance from chip | Temperature excess remaining |
|---|---|
| 0 mm | 100 percent |
| 10 mm | 78 percent |
| 20 mm | 62 percent |
| 41.3 mm (= L_c) | **36.8 percent** |
| 66 mm (plate edge) | 20 percent |

If asked "why 37 percent?", the honest answer is: that is just what `1/e` is, and
`e` appears because the governing equation produces an exponential. It is the
same reason radioactive decay and capacitor discharge have characteristic times.

> **The one thing.** It is the textbook fin equation. The temperature excess
> decays exponentially with distance, and `L_c` is the distance where it drops
> to 37 percent.

---

## Chapter 5: What the simulation actually does [CORE]

The plate is divided into a grid of **44 by 44 square cells**, each **1.5 mm**
across. That is 1,936 cells covering a 66 mm square.

Each cell is either **metal** or **air**. The chip is a 7 by 7 block of cells at
the centre, which is 10.5 mm square, and it injects 5 watts of heat.

For every metal cell, the simulation writes down one statement of conservation
of energy. In words:

> Heat flowing in from neighbouring metal cells
> + heat generated here, if this is a chip cell
> = heat lost to the air from this cell's surface

That is it. One equation per cell. Nothing arrives from nowhere and nothing
vanishes. If a cell is receiving more heat than it can shed, its temperature
rises until the two balance.

With 425 metal cells that is 425 equations, all linked because each cell's
temperature depends on its neighbours. The computer solves them all
simultaneously.

### How it solves them

By **iteration**, which means guessing and improving. Start by assuming every
cell is at air temperature. Then repeatedly sweep through all cells, and for
each one, set its temperature to whatever balances its own equation given its
neighbours' current temperatures. Repeat. The numbers settle down.

The specific method is called **red-black successive over-relaxation**. You do
not need to explain the name. If asked, say: it is an iterative method that
updates cells in a checkerboard pattern, which makes it stable, and it slightly
overshoots each correction to converge faster.

> **The one thing.** The plate is cut into 1,936 cells of 1.5 mm. Each metal
> cell gets one energy balance equation: heat in from neighbours plus heat
> generated equals heat lost to air. The computer solves them all together by
> repeated improvement.

---

## Chapter 6: The trapped air problem [CORE]

This is the most intellectually interesting part of your physics, and it is
where a naive simulation goes badly wrong.

The obvious way to model convection is to assume every exposed surface loses
heat at the same rate. That is what the "Uniform coefficient" setting in your
tool does.

**That assumption is false, and it is false in a way that flatters compact
designs.**

Think about air trapped in a narrow slot between two pieces of metal. That air
warms up quickly. Once it has reached nearly the same temperature as the metal,
it stops accepting heat, because heat only flows from hot to cold. The air is
*saturated*. It is physically present but thermally useless.

Air in a wide open channel behaves completely differently: fresh cool air keeps
flowing through, so it keeps carrying heat away.

So a solid blob of metal with tiny gaps in it looks fantastic to a naive model
(enormous internal surface area) and performs terribly in reality (all that
surface is touching stagnant, saturated air).

### How your model handles it

It computes a **critical gap**, called `s_c`, which is the channel width at
which the air runs out of capacity:

```
    s_c = 2 h L / (rho · u · cp)
```

where `rho` is air density (1.13 kg/m³), `cp` is air heat capacity
(1006 J/(kg·K)), `u` is air speed, and `L` is the flow path length.

Then the effective cooling in a gap of width `s` is:

```
    h_eff(s) = h_iso · (1 - e^(-s / s_c))
```

Read that in words: **a gap much wider than `s_c` cools normally, a gap much
narrower than `s_c` barely cools at all, and it transitions smoothly between.**

Computed values for your three airflow settings:

| Setting | Air speed | s_c | In cells (1.5 mm each) |
|---|---|---|---|
| Still air | 0.35 m/s | 3.30 mm | 2.2 cells |
| Fan | 2.0 m/s | 3.48 mm | 2.3 cells |
| Strong fan | 3.0 m/s | 4.65 mm | 3.1 cells |

So channels narrower than about 2 to 3 cells are substantially starved.

### Why this matters so much

Measured on one design in your tool:

| Model | Peak temperature |
|---|---|
| Uniform coefficient (naive) | 100.5 °C |
| Channel starvation (honest) | 204.9 °C |

**A 104 °C difference from a modelling assumption alone.** The naive model makes
everything look roughly twice as good as it is.

And here is the result that makes your project credible: under the honest model
the optimiser stops producing compact blobs and starts producing **extended
branches separated by open channels**. It independently rediscovers the basic
principle of fin design. An automated search converging on the shape human
engineers already use is strong evidence that the model is behaving correctly.

> **The one thing.** Air trapped in a narrow gap heats up to metal temperature
> and stops absorbing heat, so it is useless. Modelling this correctly changed
> one result by 104 °C and forced the optimiser to discover fins by itself.

---

## Chapter 7: Radiation [SUPPORTING]

Every warm surface radiates infrared. The law is **Stefan-Boltzmann**:

```
    q = ε · σ · (T⁴ - T∞⁴)
```

- `ε` (epsilon) is **emissivity**, how effectively a surface radiates, from 0 to
  1. Anodised aluminium is about 0.85.
- `σ` (sigma) is the **Stefan-Boltzmann constant**, 5.67 × 10⁻⁸ W/(m²·K⁴).
- Temperatures must be in **kelvin** (°C + 273.15), because the fourth power
  only works from absolute zero.

The `T⁴` is the important feature: radiation grows very steeply with
temperature. Doubling the absolute temperature gives sixteen times the
radiation.

### Why your model includes it

Because at the temperatures in this project it is not negligible:

| Metal temperature | Effective radiation coefficient |
|---|---|
| 50 °C | 6.1 |
| 100 °C | 7.7 |
| 150 °C | 9.7 |
| 200 °C | 12.0 |
| 250 °C | 14.8 |

Compare against still air convection, which is about 10. **In still air at
200 °C, radiation is removing more heat than convection.** Ignoring it would be
a serious error.

Measured in your tool: turning radiation off raised one design from 204.9 °C to
268.2 °C, a difference of 63 °C.

### The trick that makes it solvable

`T⁴` is awkward because it is non-linear. The model rewrites it as an equivalent
convection coefficient:

```
    q = ε σ (T⁴ - T∞⁴) = [ε σ (T² + T∞²)(T + T∞)] × (T - T∞)
                          └──────── h_rad ────────┘
```

This is just the algebraic identity `a⁴ - b⁴ = (a² + b²)(a + b)(a - b)`. The
bracket is treated as a radiation coefficient `h_rad` and simply added to the
convection coefficient.

**But `h_rad` depends on `T`, and `T` depends on `h_rad`.** That circularity is
the source of the most serious bug in the project, and Chapter 12 covers it.

> **The one thing.** Radiation follows T to the fourth power. At 200 °C it
> removes more heat than still air convection does, so it cannot be ignored. It
> is handled by converting it into an equivalent convection coefficient.

---

# PART TWO: THE SEARCH

## Chapter 8: What a genetic algorithm is [CORE]

Your project does **not** use machine learning. Nothing is trained. There is no
neural network and no training data. It is important that you can say this
clearly, because people will assume otherwise.

What it uses is a **genetic algorithm**, which is simulated natural selection.
The loop has four steps:

**1. Generate.** Create 24 random candidate shapes. They are grown outward from
the chip so they are guaranteed to be connected (a floating island of metal
would be physically meaningless).

**2. Evaluate.** Solve the temperature field for each one. Score it. Lower peak
temperature is better.

**3. Select.** Keep the best ones. Discard the rest.

**4. Breed.** Combine pairs of survivors (**crossover**) and make small random
changes (**mutation**) to produce the next generation of 24.

Repeat until it stops improving.

Nothing in that loop knows anything about heat sinks. There is no rule saying
"fins are good". The only pressure is that cooler designs survive and hotter
ones do not. Any structure that emerges, emerges from selection alone.

### The precedent that makes this respectable

NASA used exactly this technique to design the X-band antenna for the Space
Technology 5 mission. The evolved antenna looked like a bent paperclip, nothing
a human would draw, and it outperformed the professionally designed
alternative. It flew on 22 March 2006 and was the first computer-evolved
hardware in space.

Cite this if anyone suggests the approach is a toy.

> **The one thing.** Generate random shapes, keep the coolest, breed and mutate
> them, repeat. No training, no machine learning, no built-in knowledge of heat
> sinks. Same method NASA used for a satellite antenna that flew in 2006.

---

## Chapter 9: The fitness function [SUPPORTING]

The **fitness function** is what the search is trying to optimise. Getting it
right is most of the work, because an optimiser will exploit any loophole in it.

Yours is:

```
    score = -( peak_temperature + 0.15 × thin_fraction × (peak - T_air) )
```

Two parts:

**Peak temperature.** The main objective. Note it is the *peak*, not the
average. A design with one dangerously hot spot is a failure even if the rest is
cool, because it is the hot spot that destroys the chip.

**A manufacturability penalty.** `thin_fraction` is the proportion of cells with
fewer than two neighbours, meaning fragile spikes one cell wide. Without this
penalty the search produces beautiful wispy structures that could never be
manufactured and would snap immediately.

The whole thing is negated because the code maximises score, and we want to
minimise temperature.

> **The one thing.** It minimises the hottest point, with a small penalty for
> fragile one-cell-wide spikes so the result could actually be manufactured.

---

## Chapter 10: Making the comparison fair [CORE]

**This is the part an examiner will probe, and it is where your project is
strongest.**

A comparison is only meaningful if the two sides are given the same resources.
Three things had to be controlled:

**Equal material.** Both designs get exactly 425 metal cells, which is 22
percent of the plate. Neither can win by using more metal. This is what makes
the result an *allocation* question rather than a *spending* question, and it
is what makes it commercially interesting.

**A genuinely good control.** The conventional design is not one arbitrary fin
layout. It is the **best of twenty-four** radial fin configurations, varying the
number of fins and their thickness, each evaluated under the identical thermal
model. You are competing against the best conventional design, not a straw man.

**The hub goes where the chip is.** The fins radiate from the centre of the heat
source, not the centre of the grid. When this was wrong, and the chip was at the
edge, the conventional design was building fins around empty space 15 cells from
the heat. That inflated one result to a fake 47.1 percent when the true value
was 8.5 percent.

### The one that was still wrong until recently

The twenty-four fin layouts land on discrete sizes: 123 cells, 269, 271, 504.
With a 425 cell budget, the largest one that *fitted* used only **269 cells, 63
percent of the allowance**, while the search always spent all 425.

The comparison was not equal-material at all. It was handicapping the
conventional design by a third.

The fix is to **trim** each fin layout down to exactly 425 cells by removing its
coldest, most distant tips first, rather than skipping layouts that overflow.

Correcting it moved results **in both directions**:

| Configuration | Before fix | After fix |
|---|---|---|
| Aluminium 1 mm, fan | search losing by 14.4 percent | search winning by 14.8 percent |
| Steel 0.3 mm, strong fan | search winning by 12.2 percent | search winning by 9.5 percent |

One improved, one got worse. That two-directional movement is the strongest
possible evidence that the original comparison was measuring the wrong thing.

> **The one thing.** Both sides get exactly 425 cells. The control is the best
> of 24 fin layouts, not a weak one. Fin hubs sit on the chip. Fixing a bug
> where the control only spent 63 percent of its allowance changed results in
> both directions.

---

## Chapter 11: The archive mode [SUPPORTING]

Your tool has two modes.

**"Improve one design"** is the standard genetic algorithm from Chapter 8. The
whole population converges toward a single best answer. This usually finds the
coolest design.

**"Collect many shapes"** is **quality diversity search**, specifically an
algorithm called **MAP-Elites** (Mouret and Clune, 2015).

Instead of chasing one winner, it keeps a **catalogue of different kinds of
shape** and improves each kind separately. A design is filed into one of 100
categories based on two measurements:

- How **stretched** it is (long and thin versus round and compact)
- How far its metal **reaches** from the chip

Each of the 100 squares keeps only the coolest design of that type ever found.
The map fills in as the search discovers new kinds of shape.

**Why bother, if it usually ends warmer?** Because it answers a different
question. The plain GA tells you the best answer it found. MAP-Elites shows you
the whole landscape of what is possible, and lets you click any square to see
that design. It is exploration rather than exploitation.

**Your honest finding:** in a controlled test with 2,400 evaluations each across
4 random seeds, the plain GA won all 4 times. Baseline 229.90 °C, plain GA
213.83 °C, MAP-Elites 222.95 °C.

The reason is simple arithmetic. The GA put all 2,400 evaluations into one
lineage. MAP-Elites spread them across 134 categories, roughly 17 evaluations
each. Depth beat breadth on this problem.

**Reporting a negative result is good science.** Do not hide it. It shows you
tested a hypothesis rather than only reporting what worked.

> **The one thing.** MAP-Elites keeps a catalogue of 100 shape types and
> improves each separately, filed by how stretched they are and how far they
> reach. It explores more but finished warmer than the plain GA on all 4 seeds,
> because it spread the same effort thinner.

---

# PART THREE: VALIDATION

## Chapter 12: How you know the simulation is right [CORE]

**This is the most valuable chapter for your grade.** A simulation that produces
plausible-looking numbers is worthless unless you can show those numbers are
correct. Most student projects skip this entirely.

You have four independent checks.

### Check 1: Against an exact answer

For simple shapes the fin equation can be solved exactly with pen and paper. The
simulation was run on such a shape and compared.

**Result: 0.0003 percent error.**

### Check 2: Grid convergence

This is the subtlest one and the most impressive if you can explain it.

Chopping a smooth plate into 1.5 mm squares is an approximation. Smaller cells
mean a better approximation. The question is whether the error shrinks the way
theory says it should.

The method used is **second order**, which predicts that halving the cell size
should cut the error by a factor of **4** (because 2² = 4).

Measured:

| Refinement | Error ratio |
|---|---|
| 10 to 20 cells | 3.97 |
| 20 to 40 cells | 3.98 |
| 40 to 80 cells | 3.99 |

Three ratios, all within one percent of the theoretical 4.

**Why this is powerful:** if the code were solving a subtly *different* equation
from the intended one, it could still converge, but it would not converge at the
theoretically predicted rate. Hitting 3.97, 3.98, 3.99 is very strong evidence
the code solves the equation it claims to.

Absolute errors: 10 cells 0.0751 percent, 20 cells 0.0189, 40 cells 0.0047, 80
cells 0.0012, 160 cells 0.0003, 320 cells 0.0001.

### Check 3: Two independent implementations

The physics was written twice, once in Python and once in JavaScript, by
different routes.

**Across 20 designs and 5 materials, worst case disagreement: 0.0000 °C.**

Two independent implementations of a wrong idea can agree. But two independent
implementations agreeing to this precision rules out typing errors, and writing
the second one is what proved the physics was understood rather than copied.

### Check 4: Determinism

The same design must give the same answer every time. Sounds trivial. It was not
true, and Chapter 13 is about why.

**Now: identical to 0.000000.**

### The full validation suite

All 14 assertions currently pass:

| Test | Result |
|---|---|
| Fin profile vs analytical | 0.0003 percent |
| Grid convergence | 3.97, 3.98, 3.99 |
| Radiation alone vs Stefan-Boltzmann | 0.174 percent |
| Radiation plus convection | 0.000 percent |
| Buried metal keeps < 25 percent of h | 0.0 of 120 |
| Lone cell matches formula | 87.0 vs 87.0 |
| h(0) = 0 | exact |
| h never exceeds h_iso | max 119.999 of 120 |
| Transient settles to steady state | 0.00 percent |
| Grid independence, 64 vs 88 | 0.90 percent |

> **The one thing.** Four independent checks: 0.0003 percent against the exact
> textbook solution; error falls by the theoretically correct factor of 4 when
> the grid is refined; two languages agree to 0.0000 °C; and the same input
> always gives the same output.

---

## Chapter 13: The bugs, and why they are your best material [CORE]

Counter-intuitive but true: **the errors you found are worth more marks than the
results.** They are direct evidence of critical thinking, which is what
Criterion B rewards.

Every one was found the same way: **a result looked better than it should have,
and that was treated as suspicious rather than pleasing.**

### The five found during development

| # | Bug | Reported | Actual |
|---|---|---|---|
| 1 | Solver diverged | 2,849 °C then failure | fixed by reordering sweeps |
| 2 | Too few solver sweeps in fitness | 232.40 °C | 266.51 °C |
| 3 | Random designs disconnected | −101 percent | +5.3 percent |
| 4 | Fin hub at grid centre not chip | 47.1 percent | 8.5 percent |
| 5 | Control skipped over-budget layouts | +63.5 percent | +4.6 percent |

Bug 4 is the clearest to explain: with the chip at the plate edge, the
conventional design was being built around the middle of the grid, nearly 15
cells from the heat. No engineer would do that. Comparing against it made the
project's own result look almost six times better than reality.

### The three found in final testing

These started from you noticing that one mode ran forever without improving.

**Bug 6, the search never stopped.** Measured: 3,611 rounds, 21,650 designs in
60 seconds, with the counter that detects lack of progress stuck at zero. The
other mode stopped correctly at round 152, which is why only one looked broken.

**Bug 7, the solver did not converge.** This is the serious one.

Remember from Chapter 7 that `h_rad` depends on temperature and temperature
depends on `h_rad`. The correct approach is to solve, recompute `h_rad` from the
answer, and repeat until it settles (this is called **Picard iteration**).

Instead, `h_rad` was computed **once**, using the temperature field left over
from the **previous design evaluated**.

| Same design, started from | Peak temperature |
|---|---|
| Cold | 273.1 °C |
| Hot | 173.8 °C |

**99.3 °C apart for the identical shape**, depending only on what had been
evaluated before it. And it did not improve with 4,000 solver sweeps.

The search had been partly ranking **numerical noise**. That is why it appeared
to repeat itself endlessly: it genuinely could not distinguish good designs from
bad ones.

There was a further subtlety. Simple Picard iteration *oscillated* in still air,
where radiation dominates: 569, 140, 442, 187, 386, 217, still swinging after
twenty passes. The fix is **damping**, updating `h_rad` only halfway toward its
new value each pass: 738, 160, 224, 270, 285, 286.5, 286.571, settled.

**Bug 8, single precision.** In still air, conduction exceeds convection by
**4,556 to 1**. The heat loss that determines the answer sat close to the
resolution limit of 32-bit arithmetic. Symptom: *more* sweeps gave a *worse*
answer, drifting 271.8 °C to 259.0 °C over 150,000 sweeps, while a
double-precision residual check confirmed the early value was correct. Fixed by
moving to 64-bit.

### Bug 9, the search that could not make holes

After everything above, the browser search still underperformed the Python
version badly: 140.7 °C against 119.5 °C on the same problem.

The physics was eliminated first: loading Python's shape into the browser scored
119.4 °C against Python's 119.47 °C. Both agreed on the temperature of a given
shape, so the fault was in the **search**, not the simulation.

Then each component was compared: starting populations, mutation size, crossover
disruption, solver accuracy, elitism. All matched.

The difference was in how metal is removed when a design exceeds budget. The
browser removed only **tips** (cells with fewer than two neighbours). Python
removed cells **at random from anywhere in the body**.

Tip removal can only erode an outline, so a solid blob stays a solid blob.
Random removal can punch a **hole** through the middle, and a hole is how a
channel, and then a branch, begins.

| Search | Result after 150 generations |
|---|---|
| Tip pruning only | 145.4 °C, **worse than the 144.3 °C control** |
| Random interior removal | 126.8 °C |

The most interesting part: this was **not** a lack of computing effort. Running
the old version four times longer improved it by barely a degree. It was stuck
because one missing operation made an entire category of shape unreachable, and
no amount of extra searching substitutes for a move you cannot make.

> **The one thing.** Nine bugs, all found by distrusting good news. The most
> serious made the same design score 273 °C or 174 °C depending only on
> evaluation order, so the search was ranking noise. The most interesting made
> branched shapes unreachable because the code could only erode edges, never
> punch holes.

---

# PART FOUR: RESULTS

## Chapter 14: What the numbers say [CORE]

### Varying material, chip at centre, equal material budget throughout

| Material | L_c | Conventional | Optimised | Gain |
|---|---|---|---|---|
| Aluminium 1 mm still air | 101 mm | 213.2 °C | 209.4 °C | 1.8 percent |
| Aluminium 1 mm fan | 41 mm | 144.3 °C | 122.9 °C | 14.8 percent |
| Aluminium 0.3 mm fan | 23 mm | 160.2 °C | 142.2 °C | 11.2 percent |
| Steel 0.5 mm fan | 14 mm | 190.6 °C | 170.5 °C | 10.5 percent |
| Steel 0.3 mm strong fan | 8 mm | 194.6 °C | 176.1 °C | 9.5 percent |

### Varying chip position, material fixed

| Position | Conventional | Optimised | Gain |
|---|---|---|---|
| Centre | 194.6 °C | 176.6 °C | 9.2 percent |
| Off centre | 189.8 °C | 175.3 °C | 7.6 percent |
| At the edge | 193.2 °C | 185.1 °C | 4.2 percent |
| **Two chips, opposite corners** | 252.8 °C | 129.4 °C | **48.8 percent** |

### How to interpret this honestly

**The still air row confirms the prediction.** Heat travels 101 mm across a
66 mm plate, so it reaches everywhere regardless of arrangement. Gain: 1.8
percent, essentially nothing. This is where the century-old design should win,
and it does. **This is the result you should be most confident about**, because
a project that only ever confirms its own cleverness is suspicious.

**The middle rows confirm the mechanism.** As soon as `L_c` drops below the
plate width, gains jump into double figures.

**But the trend is not monotonic, and you must say so.** The gain peaks at 14.8
percent and then *falls* to 9.5 percent in the most extreme case. The simple
prediction was that smaller `L_c` always means bigger gain. That is not what the
data shows.

A plausible explanation, offered as a suggestion rather than a proven claim:
when heat travels only 8 mm across a 66 mm plate, most metal is unusable no
matter how you arrange it, so there is less left for the search to win back.

**Stating this openly is worth more marks than hiding it.** It is the difference
between describing results and evaluating them, which is exactly the jump from
the 5-6 band to the 7-8 band in Criterion C.

### The two-chip result, your single best finding

With heat sources in opposite corners, the conventional design reports that
**63 percent of its metal never gets hot.**

Radial fins embody one assumption: that heat comes from the middle. With two
chips in opposite corners that assumption fails completely, and most of the fin
structure is attached to nothing.

The search, which assumes nothing, ran **120.3 °C cooler on identical material.**

This is the cleanest demonstration of your entire thesis. The conventional
design is not bad. It is **conditional**, and where its condition fails, it
fails badly.

> **The one thing.** Gains run from 1.8 percent where heat reaches everywhere,
> to 48.8 percent with two chips where radial fins waste 63 percent of their
> metal. The conventional design is not weak, it is conditional.

---

## Chapter 15: Limitations [CORE]

Being able to list these unprompted is a marker of a strong candidate. Never let
an examiner find a limitation you have not already named.

**1. Two dimensional.** Real heat sinks are three dimensional. A third dimension
would change the convection behaviour substantially.

**2. Not real fluid dynamics.** The channel starvation model is derived from an
energy balance, which is far better than a guess, but it is not computational
fluid dynamics. No actual airflow is simulated.

**3. Grid resolution 1.5 mm.** Anything finer is invisible to the model.

**4. Manufacturability is a soft penalty.** A small score reduction for fragile
spikes, not a hard constraint. A real manufacturing process has absolute limits
this does not enforce.

**5. Steady state focus.** The model can run transients but the results reported
are steady state, so thermal mass and warm-up behaviour are not explored.

**6. No physical validation.** Every number is computational. Agreement between
two of your own programs is *not* the same as agreement with reality.

Limitation 6 is the most important, and naming it yourself is much stronger than
having it pointed out.

> **The one thing.** Two dimensional, not real CFD, 1.5 mm resolution, soft
> manufacturability constraint, and above all no physical experiment. Two
> programs agreeing with each other is not the same as agreeing with reality.

---

## Chapter 16: The oral quiz [CORE]

The IB's guidance on suspected AI use is that the student is quizzed, and if
they demonstrate understanding, the work stands without penalty. **The test is
not who typed it. The test is whether you understand it.**

Here are the questions you will actually be asked, with the shape of a good
answer. Practise saying these out loud. Do not memorise the wording.

**"Explain your project in one minute."**
> A heat sink is finned metal that stops a chip overheating. The fin shape has
> barely changed in a century. I built a simulation to find out under what
> conditions that shape stops being the best use of a fixed amount of metal, and
> whether a computer search could find something better without being told
> anything about heat sinks. It can, but only in specific conditions, and I can
> predict which ones.

**"Why do heat sinks have fins?"**
> Getting heat out of metal is easy; getting it into air is hard. Air is the
> bottleneck, and that exchange happens at the surface, so you maximise surface
> area.

**"What decides whether shape matters?"**
> The conduction length, `sqrt(kt/2h)`. It is how far heat travels before it is
> spent. If it is much bigger than the plate, heat reaches all the metal anyway
> and shape barely matters. If it is much smaller, most positions are useless and
> placement decides everything.

**"How do you know your simulation is correct?"**
> Four independent checks. It matches the exact textbook solution to 0.0003
> percent. When I refine the grid the error falls by the theoretically correct
> factor of 4. I wrote it twice in two languages and they agree to 0.0000 °C.
> And the same input always gives the same output, which was not true at first.

**"What went wrong during the project?"**
> Nine bugs. The worst was that radiation depends on temperature and temperature
> depends on radiation, and I was computing the radiation term once using the
> leftover field from the previous design. The same shape gave 273 °C or 174 °C
> depending purely on evaluation order, so the search was partly ranking noise.

**"Is this machine learning?"**
> No. Nothing is trained and there is no training data. It is a genetic
> algorithm: generate random shapes, keep the coolest, breed and mutate,
> repeat. The same technique NASA used for a satellite antenna that flew in 2006.

**"What is your best result?"**
> Two chips in opposite corners. The conventional design reports 63 percent of
> its metal never gets hot, because radial fins assume a single central heat
> source. The search ran 120 °C cooler on the same material.

**"What is wrong with your project?"**
> It is two dimensional, it is not real fluid dynamics, and most importantly I
> never built one. Every number is computational.

**"Did you use AI?"**
> Yes, for debugging the simulation code and discussing interpretation. It is
> declared in the acknowledgements. The physics is from Incropera and DeWitt.
> The validation tests and the conclusions are mine, and I am happy to go
> through any part of it.

**The hardest question, and the best one:**

**"If I changed the plate from steel to copper, what would happen?"**
> Copper conducts better than aluminium, around 400. Higher `k` means longer
> conduction length, so heat reaches more of the plate, so shape matters *less*
> and the conventional design gets *closer* to optimal. The gain from
> optimisation would shrink.

If you can answer that one, you understand the project. It requires no
memorised fact, only the idea from Chapter 3 applied to a case you have never
seen.

> **The one thing.** You are not being tested on who typed it. You are being
> tested on whether you can reason with it. Chapter 3 answers most questions.

---

## Appendix A: Every number in one place

**Geometry**
- Grid: 44 × 44 cells, 1.5 mm each, plate 66 mm across
- Total cells 1,936; material budget 22 percent = 425 cells
- Chip: 7 × 7 cells = 10.5 mm square, 5 watts
- Ambient air: 35 °C

**Materials**
| | k W/(m·K) | typical t |
|---|---|---|
| Aluminium | 205 | 0.3 to 1.0 mm |
| Steel | 50 | 0.3 to 0.5 mm |

**Convection coefficients h, W/(m²·K)**
- Still air 10, fan 60, strong fan 120

**Air properties**
- Density 1.13 kg/m³, heat capacity 1006 J/(kg·K)
- Emissivity 0.85, Stefan-Boltzmann 5.670374419 × 10⁻⁸ W/(m²·K⁴)

**Conduction lengths**
- 101, 41, 23, 14, 8 mm across the five configurations

**Critical gaps s_c**
- Still 3.30 mm, fan 3.48 mm, strong fan 4.65 mm (about 2 to 3 cells)

**Validation**
- Analytical 0.0003 percent; grid ratios 3.97, 3.98, 3.99
- Cross-language 0.0000 °C; determinism 0.000000
- 14 of 14 assertions pass

**Headline results**
- Material sweep: 1.8 to 14.8 percent
- Two chips: 48.8 percent, control wastes 63 percent of its metal
- Modelling effects: channel starvation 104 °C, radiation 63 °C

---

## Appendix B: Words you should be able to define

**Conduction** heat through a solid.
**Convection** heat carried away by moving fluid.
**Radiation** heat emitted as infrared light, needs no medium.
**Thermal conductivity (k)** how well a material conducts heat.
**Convection coefficient (h)** how fast a surface sheds heat to air.
**Emissivity (ε)** how effectively a surface radiates, 0 to 1.
**Conduction length (L_c)** distance heat travels before it is spent.
**Steady state** the settled condition where temperatures stop changing.
**Transient** the warm-up period before steady state.
**Peak temperature** the hottest point; what the search minimises.
**Genetic algorithm** optimisation by selection, crossover and mutation.
**Crossover** combining two parent designs.
**Mutation** small random change to a design.
**Fitness function** the score being optimised.
**Elitism** carrying the best designs unchanged into the next generation.
**Convergence** the point where further searching stops helping.
**MAP-Elites** quality diversity search keeping a catalogue of shape types.
**Iteration** repeated improvement of a guess until it settles.
**Picard iteration** solving a circular dependency by repeated substitution.
**Grid convergence** checking that refining the mesh improves the answer at the
theoretically predicted rate.
**Determinism** same input always gives same output.

---

## Appendix C: A correction worth knowing about

Earlier versions of the website described the plate as "33 mm across". That was
wrong. The grid is 44 cells at 1.5 mm, which is **66 mm**. The 33 mm figure is
the distance from the centre to the edge, not the full width. This has been
corrected in the site text.

If you spot other inconsistencies, say so rather than hiding them. Catching an
error in your own work is a strength, and it is precisely the behaviour that
produced the best material in your report.

---

## References

- Incropera, F. and DeWitt, D. *Fundamentals of Heat and Mass Transfer.* Fin
  equation, conduction length, all material properties.
- Bar-Cohen, A. and Rohsenow, W. (1984). Thermally optimum spacing of vertical,
  natural convection cooled, parallel plates. *Journal of Heat Transfer.*
- Elenbaas, W. (1942). Heat dissipation of parallel plates by free convection.
  *Physica.*
- Mouret, J.-B. and Clune, J. (2015). *Illuminating search spaces by mapping
  elites.* arXiv:1504.04909.
- Lohn, J., Hornby, G. and Linden, D. Evolved antenna for NASA Space Technology
  5. *Evolutionary Computation* 19(1). Flown 22 March 2006.
