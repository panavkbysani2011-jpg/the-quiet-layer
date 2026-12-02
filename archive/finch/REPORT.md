# FINCH: what an unstated assumption costs

Measuring the conditions under which a century old heat sink design stops being
the best use of a fixed amount of metal.

MYP Personal Project report
Panav K Bysani, Grade 10

**Global context:** scientific and technical innovation.
**Exploration:** systems, models and methods; opportunity, risk, consequences
and responsibility.

---

## Criterion A: Planning

### Ai. Learning goal and personal connection

#### The learning goal

**My learning goal was to find out whether I could take something I did not
fully understand and make it genuinely mine.**

Not build it. Own it. Those turned out to be different things, and the distance
between them is what this project is actually about.

### How a personal interest led to that goal

I want to go into business. I have not chosen my subjects or decided where I
want to study, but that direction is the one thing I am reasonably sure about.

When I thought about what running a business actually involves, one thing kept
surfacing. You spend most of your time depending on work other people did.
Suppliers, accountants, software, engineers, contracts written by lawyers whose
training you do not have. You cannot verify any of it by rebuilding it yourself.
The skill that matters is not doing everything personally, which is impossible.
It is being able to tell whether something you did not make is sound before you
stake anything on it.

I wanted to find out whether I could do that, because I suspected I could not.

The suspicion turned out to be right, and it hit me early. I started this
project with a lot of help, including AI tools, and for the first few weeks I
had an uncomfortable feeling about it. There was a working simulation on my
screen producing temperatures to one decimal place, and I could not have told
you whether a single one of them was correct. A correct simulation and a
convincing but wrong one look exactly the same. There is no visible difference.

I remember thinking the project was not really mine. I had it, but I could not
vouch for it, and those are not the same thing. If someone had asked me why a
number was what it was, I would have had nothing to say.

That is where the learning goal came from. I did not want to hand in something
impressive that I could not defend. I wanted to find out whether there was a way
to take work I had not fully done myself and make it mine, by learning to test
it rather than trust it.

I chose this particular problem for two reasons. Chemistry is the subject I find
most interesting, and it is where I first met the idea that geometry controls
how fast something moves through a material. Heat conduction obeys the same
mathematics as chemical diffusion, since Fourier's law and Fick's law are the
same equation with different letters, so the physics was reachable from
something I already liked. My interest in business shaped the central rule:
every design gets exactly the same amount of metal, so the question is never how
much to spend, only where to put it.

I also picked a simulation deliberately. A simulation is the hardest thing there
is to verify, because there is no physical object to hold it against. If I could
learn to check a simulation, I would have learned the skill in its most
difficult form.

### Why the project is called FINCH

Darwin's finches are the standard example of adaptive radiation. One species
reached the Galapagos and diversified into eighteen, differing mainly in beak
shape, because each island offered a different food source. The lesson is not
that finches are interesting. It is that the same process, under different
conditions, produces different optimal forms. There is no single best beak, only
the best beak for a given island.

Heat sinks are generally designed as though there were one best shape. This
project tests that assumption.

### Aii. Intended product and success criteria

#### The product

A heat sink is the finned metal component that stops a computer chip
overheating. For about a century the standard design has been fins radiating
from a central hub, and that shape is genuinely close to optimal in most
circumstances.

It also carries an assumption that is never written down: **that heat originates
at the centre.** It is not in any specification, it is built into the geometry.
A design carrying an unstated assumption works perfectly until the assumption
stops being true.

**The product** is a validated simulation, published as a website anyone can run
in a browser, that answers one question: under what conditions does the
conventional radial fin design stop being the best use of a fixed amount of
metal, and can a computer search find better geometry without being told
anything about heat sinks?

This is not purely academic. Processors have moved from single dies to chiplets,
several smaller dies in one package, so real hardware increasingly presents
multiple separated heat sources under one cooler. Published reviews of chiplet
thermal management describe localised hotspots as a significant obstacle. That
is the geometry of the multiple source cases tested here, though a two
dimensional model cannot answer the question for real hardware.

### The global context

**Scientific and technical innovation** drove three specific decisions.

**Fixed material budget.** Both designs receive exactly 425 metal cells, so the
question becomes where a limited resource should go rather than how much to
spend.

**Negative results kept.** Cases where the conventional design won were reported
rather than hidden. A claim about technology is only meaningful if the
conditions under which it fails are stated.

**Validation as the main work.** Understanding the world through technology
depends entirely on whether the technology has been checked.

### Success criteria

| # | Criterion | How it is measured |
|---|---|---|
| 1 | Reproduces a known correct answer | Against the analytical fin equation |
| 2 | Independent of grid resolution | Halving cell size must cut error by 4 |
| 3 | Deterministic | Same design must give the same temperature |
| 4 | Independent of language | Python and JavaScript implementations compared |
| 5 | Fair comparison | Both designs allocated and actually using equal material |
| 6 | Terminates | Search must detect it has stopped improving |
| 7 | No installation | Must run in a browser on a phone and a laptop |
| 8 | Reproducible by a stranger | Code and data published openly |
| 9 | Predicted trend appears | Improvement should grow as conduction length falls |

### Aiii. Plan for achieving the product

#### Plan

1. Learn the physics and identify the governing quantity.
2. Build the simulation and write validation tests before trusting any result.
3. Build the optimiser and a fair conventional control.
4. Run the comparison across materials and heat source positions.
5. Publish as a website.
6. Test, find errors, correct them, and record every correction.

---

## Criterion B: Applying skills

### The physical idea

Heat does not travel indefinitely through metal. As it spreads outward from a
chip, air strips it from the surface the whole way, so there is a distance
beyond which almost nothing arrives. Metal further out than that is dead weight.

That distance is the conduction length, from the standard fin equation in
Incropera and DeWitt:

```
    L_c = sqrt( k * t / (2 * h) )
```

where k is thermal conductivity, t is plate thickness and h is the convection
coefficient. Comparing it against the 66 mm plate gives a prediction before any
simulation is run:

| Configuration | L_c | Compared to 66 mm plate |
|---|---|---|
| Aluminium 1 mm, still air | 101 mm | reaches everywhere easily |
| Aluminium 1 mm, fan | 41 mm | reaches most of it |
| Aluminium 0.3 mm, fan | 23 mm | outer regions dying |
| Steel 0.5 mm, fan | 14 mm | most metal unreachable |
| Steel 0.3 mm, strong fan | 8 mm | most metal is dead weight |

**Prediction:** where L_c is much larger than the plate, heat reaches all the
metal regardless of arrangement, so shape should barely matter. As L_c falls
below the plate width, placement should decide everything.

### Building and validating the model

The plate is divided into 44 by 44 cells of 1.5 mm. Each metal cell gets one
energy balance equation: heat in from neighbours, plus heat generated, equals
heat lost to air. The model includes conduction, convection, radiation, and a
channel starvation term for air trapped in narrow gaps, which would otherwise be
credited with cooling it cannot deliver.

Because the learning goal was about verification, validation was the main body
of work rather than a final check.

| Check | Result |
|---|---|
| Against the exact analytical fin equation | 0.0003 percent error |
| Grid convergence, error should fall 4x per halving | 3.97, 3.98, 3.99 |
| Python vs JavaScript implementations | 0.0000 degrees |
| Same input always gives same output | 0.000000 |

All 14 validation assertions pass. The grid convergence result is the one I
understand best. Halving the cell size cut the error to roughly a quarter each
time, which is what a correct second order method must do. A program solving a
subtly different equation could still converge, but not at the predicted rate.

### Designing a fair comparison

An optimiser exploits any weakness in the problem it is given, so most of the
difficulty was making the comparison honest rather than making the search
clever. The control is the best of twenty four conventional fin configurations,
each evaluated under the identical model, each trimmed to spend exactly the same
425 cells, with the hub placed at the centre of the heat source rather than the
centre of the grid.

### Errors found and corrected

Every error below was found because a number looked better than it should have.

| Error | Reported | Actual |
|---|---|---|
| Solver diverged | 2,849 degrees then failure | fixed by reordering sweeps |
| Too few solver sweeps in fitness | 232.40 degrees | 266.51 degrees |
| Random designs disconnected | minus 101 percent | plus 5.3 percent |
| Fin hub at grid centre, not chip centre | 47.1 percent | 8.5 percent |
| Control skipped over budget layouts | 63.5 percent | 4.6 percent |

The fin hub error is the clearest. With the chip at the plate edge, the
conventional design was being built around the middle of the grid, nearly 15
cells from the heat. No engineer would do that, and comparing against it made my
own result look almost six times better than it was.

### Errors found in final testing

Late in the project one search mode never stopped running. I assumed this was a
minor interface problem. Investigating it uncovered three further defects, only
the first of which was the one I had noticed.

**The search never terminated.** Measured: 3,611 rounds and 21,650 designs in 60
seconds, with the counter detecting lack of progress stuck at zero.

**The solver did not converge.** Radiation depends on temperature and
temperature depends on radiation, so the radiation term must be recalculated as
the solver runs. It was computed once instead, from the temperature field left
behind by the previously evaluated design. The same design returned 273.1
degrees from a cold start and 173.8 degrees from a hot start, 99.3 degrees apart
on evaluation order alone, and this did not improve with 4,000 solver sweeps.
The search had been partly ranking numerical noise.

**The comparison was still unfair.** The conventional control used only 269 of
its 425 permitted cells because fin layouts land on discrete sizes and the
largest that fitted left a third of the budget unspent. Correcting this moved
results in both directions: aluminium 1 mm with a fan went from the search
losing by 14.4 percent to winning by 14.8 percent, while steel 0.3 mm fell from
12.2 to 9.5 percent. One improved and one worsened, which is the strongest
evidence that the original comparison measured the wrong thing.

### Bi and Bii. ATL skills applied

#### ATL skills applied

**Critical thinking, applied to the learning goal.** The goal was about judging
trustworthiness, so this is what the project rested on. Nine errors were found
by treating every favourable result as suspicious, each logged with its wrong
value and its corrected value.

**Transfer, applied to the product.** The physics was implemented twice,
independently, in Python and JavaScript. Across twenty designs and five
materials the two agree to 0.0000 degrees. This served the learning goal
directly, because an independent second implementation is a verification method
that cannot be produced by copying.

**Information literacy.** Every constant and governing equation came from a
published source: the fin equation and material properties from Incropera and
DeWitt, the channel model from Bar-Cohen and Rohsenow, the diversity algorithm
from Mouret and Clune.

**Reflection.** Every correction was logged with before and after values rather
than quietly fixed, and a test where the more sophisticated algorithm lost to
the simpler one was reported rather than omitted.

---

## Criterion C: Reflecting

### Results

**Principal result: the number of heat sources.**

| Layout | Material | Conventional | Optimised | Improvement | Conventional metal never heated |
|---|---|---|---|---|---|
| One chip, centre | Aluminium 1 mm fan | 144.3 °C | 118.7 °C | 17.7% | 0% |
| One chip, centre | Steel 0.3 mm fan | 194.6 °C | 176.6 °C | 9.2% | 0% |
| **Two chips** | Aluminium 1 mm fan | 167.7 °C | 120.8 °C | **28.0%** | 0% |
| **Two chips** | Steel 0.3 mm fan | 252.8 °C | 133.8 °C | **47.1%** | **63%** |
| **Three chips** | Aluminium 1 mm fan | 153.8 °C | 120.8 °C | **21.5%** | 0% |
| **Three chips** | Steel 0.3 mm fan | 222.0 °C | 116.6 °C | **47.5%** | **56%** |

Single source: 9 to 18 percent. Multiple sources: 21 to 48 percent, in every
material tested. The effect is systematic, not a single anomalous case.

**Supporting result: material regime, one central chip.**

| Material | L_c | Conventional | Optimised | Improvement |
|---|---|---|---|---|
| Aluminium 1 mm still air | 101 mm | 213.2 °C | 209.4 °C | 1.8% |
| Aluminium 1 mm fan | 41 mm | 144.3 °C | 122.9 °C | 14.8% |
| Aluminium 0.3 mm fan | 23 mm | 160.2 °C | 142.2 °C | 11.2% |
| Steel 0.5 mm fan | 14 mm | 190.6 °C | 170.5 °C | 10.5% |
| Steel 0.3 mm strong fan | 8 mm | 194.6 °C | 176.1 °C | 9.5% |

Source position was also varied at fixed material: centre 9.2 percent, off
centre 7.6 percent, at the edge 4.2 percent.

### What the results mean

**The central finding.** Radial fins encode an assumption that is never written
down: that heat originates at the centre. With one central chip the assumption
holds and the conventional design is close to optimal. With two or three
separated sources it fails, and in the worst case 63 percent of the conventional
design's metal never rises meaningfully above ambient. That metal is paid for,
carried, and thermally inert. The optimised design, given no information about
heat sinks at all, does not share the assumption and so does not suffer when it
breaks.

**Why the still air result matters.** In still air the conventional design wins
to within 2 percent. This is the control case: heat travels 101 mm across a
66 mm plate, so it reaches all the metal regardless of arrangement. A method
that claimed an improvement in every condition would be suspicious. Correctly
identifying where optimisation cannot help is evidence the model and the
comparison behave properly, and it is the result I am most confident in.

**Where the prediction broke.** The gain rises as conduction length falls, then
peaks at 14.8 percent and declines to 9.5 percent in the most extreme case. My
prediction was that smaller conduction length always means a bigger gain, and
that is not what the measurements show. A possible explanation, offered as a
suggestion rather than a demonstrated claim, is that when heat travels only 8 mm
across a 66 mm plate most metal is unusable however it is arranged, leaving less
for the search to win back.

### What this study does not show

The model is **two dimensional**, and real heat sinks are not. Airflow uses a
derived channel starvation relationship, **not computational fluid dynamics**.
Grid resolution is 1.5 mm. Manufacturability is a soft scoring penalty rather
than a hard constraint.

Most importantly, **no physical heat sink was built or measured.** Every number
here is computational. Two independently written programs agreeing to 0.0000
degrees rules out coding error; it does not demonstrate agreement with reality.

### Ci. Impact of the project on me and my learning

#### Impact on me and my learning

My learning goal was to find out whether I could take something I did not fully
understand and make it genuinely mine. Three things changed.

**I learned that a result which flatters you is the one to check first.** All
nine errors were found that way. The biggest cut a claimed 47.1 percent
improvement to 8.5 percent, and it was caught only because the number looked too
good. Before this project I would have reported the 47.1 percent and been
pleased with it.

**I learned the difference between noticing and proving.** Four times I sensed
something was wrong before I could explain why, and four times I was right. But
the instinct alone was worth nothing. What mattered was learning to turn "this
looks wrong" into a specific test, such as solving the same design from a cold
start and a hot start and finding a 99.3 degree gap that should not exist.
Converting a hunch into a measurement is the actual skill, and I did not have it
at the start.

**I learned what verification really costs.** I assumed checking would be a
final step. It was most of the work, and it took far longer than building the
features did.

The change I care about most is harder to put a number on. I started this unable
to vouch for something I had built with a lot of help, and that bothered me more
than I expected. I finished it able to explain every figure in it, having
personally found nine things that were wrong with it. The project became mine
through the checking, not through the building.

That is not what I expected to learn, and it is the part that transfers. Relying
on work you did not do yourself is not a problem unique to simulations. It is
most of what any job involves.

### Cii. Evaluation of the product against the success criteria

#### Evaluation against the success criteria

| # | Criterion | Outcome |
|---|---|---|
| 1 | Reproduces known answer | **Met.** 0.0003 percent |
| 2 | Grid independent | **Met.** Ratios 3.97, 3.98, 3.99 |
| 3 | Deterministic | **Met after correction.** Was 99.3 degrees order dependent; now 0.000 |
| 4 | Language independent | **Met.** 0.0000 degrees |
| 5 | Fair comparison | **Met after correction.** Control used 63 percent of its allowance; now 100 |
| 6 | Terminates | **Met after correction.** Ran indefinitely; now stops |
| 7 | No installation | **Met.** Runs in a browser at 412 px width |
| 8 | Reproducible | **Met.** Code and data public |
| 9 | Predicted trend appears | **Partly met.** Direction confirmed, but the relationship is not monotonic |

Seven met outright, one partly. I have left criterion 9 as partly met rather
than adjusting the prediction after the fact, because the prediction was
recorded before the measurements and it was not entirely right.

### If I continued

The most valuable next step is physical validation: build two heat sinks, one
conventional and one generated by the search, apply a known heat load with a
power resistor, and measure both with a thermocouple. Every number in this
report is computational, and agreement between two of my own programs is not the
same as agreement with reality.

---

## Acknowledgements

Generative AI tools were used to assist with debugging the simulation code and
to discuss the interpretation of results. A full log of that use is included as
an appendix. All physical parameters and governing equations were taken from the
sources below. The validation tests, the analysis of results and the conclusions
are my own.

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
