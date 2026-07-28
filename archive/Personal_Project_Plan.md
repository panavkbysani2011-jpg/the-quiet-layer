# MYP Personal Project, Idea v3

**Prepared:** Saturday 25 July 2026
**Constraints:** online · free · ~4 weeks · you don't write code · AI does the building · must produce something genuinely new

---

# Part 1, Your real question

> *"idk how to make ai give something new as an output"*

You can't. Not by asking. And this is the single most important thing to understand about the rocket-engine story.

**An LLM interpolates.** Ask ChatGPT for a rocket nozzle and it gives you the average of every nozzle it has read about. That is by construction a *known* answer. You will never get novelty out of a prompt, no matter how clever the prompt is.

**LEAP 71's Noyron is not an LLM.** It's a physics engine with an optimiser wrapped around it. Same for NASA. The thing that produces novelty is not a model that knows things, it's a **loop that searches**:

```
1. GENERATE   →  make a batch of candidate designs (mostly bad)
2. SIMULATE   →  score each one against real physics
3. SELECT     →  keep the best few
4. MUTATE     →  breed variations of the winners
5. REPEAT     →  ×1000 generations
```

Nobody designed the output. The output is what survived. Novelty comes from **search**, not from knowledge, the algorithm explores a space far too large for a human to walk through by hand, guided by one number.

Two proofs this is real, both worth citing in your report:

- **NASA ST5 antenna (2006).** A genetic algorithm evolved a bent-paperclip X-band antenna that outperformed the one built by the mission's professional antenna contractor. It flew on 22 March 2006, **the first computer-evolved hardware in space.** Engineer Jason Lohn: *"No human would build an antenna as crazy as this."*
- **NASA Goddard "evolved structures."** Generative design produces spacecraft parts that look like alien bones, **~2/3 lighter**, with stress concentrations **~10× lower** than parts by an expert human designer, designed in hours instead of months. Research engineer Ryan McClelland: *"They look somewhat alien and weird, but once you see them in function, it really makes sense."*

**So where does AI fit for you?** In two places:

1. **The LLM writes the loop.** You describe the physics and the goal; Claude/ChatGPT writes the Python. That's your no-code path, you direct, it types.
2. **You define the fitness function.** This is the actual creative act, and it's the part nobody outsources. Choosing *what counts as good* is the whole job. Get it wrong and the algorithm will cheat you brilliantly.

That second point is your entire Personal Project.

---

# Part 2, The project

# 🐦 FINCH
### An evolution engine for heat sinks. You set the rules. It invents the shape.

*(Darwin's finches + cooling fins. The name does the explaining.)*

A free browser tool where you define a cooling problem, chip position, how much metal you're allowed, ambient temperature, press **Evolve**, and watch a few hundred generations of natural selection converge on a heat sink shape no human drew.

Then you point it at a real object and see if it beats the original.

## Why a heat sink

Because it's the rare problem that is **visually spectacular, physically real, and simple enough to simulate honestly.**

- **The physics is a double for-loop.** 2D heat conduction on a grid, the most reliable simulation you can possibly write. It runs at 60fps in a browser on a phone. No sparse solvers, no libraries, nothing to go wrong. (Structural topology optimisation, the usual generative-design demo, needs a finite-element solver, far more to break.)
- **The output is gorgeous.** Optimised thermal structures grow branching, coral-like, lung-like forms. That's the "alien bone" aesthetic that makes people stop scrolling.
- **The baseline is on your ceiling.** Nearly every LED bulb, inverter and set-top box in India uses straight radial fins, a shape chosen because it's cheap to extrude, not because it's optimal. You have a real incumbent to beat.
- **It matters here.** Bengaluru summers, un-airconditioned rooms, electronics that die of heat.

## What you actually ship

**1. The tool**, one HTML file, hosted free on GitHub Pages or Netlify Drop. Opens on any phone. No install for you or your audience.
- Paint the heat source and the fixed metal
- Sliders: material budget, mutation rate, generations
- **Watch it evolve live**, the shape writhing toward a solution is the whole appeal
- Temperature readout updating in real time
- Export the winning shape as PNG/SVG

**2. The case study**, *Straight fins vs. evolved fins.* You take one real product's heat sink geometry, give FINCH the identical brief (same metal budget, same heat load, same footprint), and report the temperature difference honestly. Including if you lose.

**3. The method page**, how it works, and where it's wrong. See Part 4; this is worth more marks than the tool.

---

## Why this isn't generic

| The usual version | Yours |
|---|---|
| "I used an AI tool" | You built the search loop; the AI was your typist |
| Prompt in, picture out | Physics in, *verified* geometry out |
| Nice-looking result | A number that is higher or lower than the incumbent |
| No baseline | A real mass-produced object as the control |
| Trust the output | **You validate the simulator against textbook physics first** |

That last row is the one that separates this from a science-fair poster, and it's covered in Part 4.

**Global context: Scientific and Technical Innovation**, exploration: *the impact of scientific and technological advances on the way we think and design.*

> "Human design starts from what already exists and modifies it. An evolutionary algorithm has no memory of prior designs, so it explores shapes no engineer would draw. My project tests whether that difference produces something measurably better, and whether I can tell the difference between a genuine discovery and my simulator being wrong."

---

## Why this scores

Your **product isn't graded**. Only the report, Planning /8, Applying Skills /8, Reflecting /8. This project generates evidence relentlessly:

| Criterion | What it hands you |
|---|---|
| **A, Planning** | Success criteria are literally numbers (°C, % improvement, runtime). Effortless top-band specificity. |
| **B, Applying skills** | Every generation is logged. Every fitness-function revision is dated. **Every time the algorithm cheats you, that's a critical-thinking artifact.** You'll have more evidence than you can fit. |
| **C, Reflecting** | A single honest number: evolved design vs. incumbent. Plus a real reflection on what it means that you can't fully explain *why* the winning shape works. |

---

## Success criteria

| # | Criterion | Target | Verified by |
|---|---|---|---|
| SC1 | **Simulator is trustworthy** | Reproduces the analytical 1D fin equation within **5%** | Side-by-side vs. textbook formula ⭐ |
| SC2 | **The loop works** | Fitness improves monotonically over ≥200 generations, 10 runs from different random seeds | Convergence plots |
| SC3 | **It beats the incumbent** | Evolved design ≥**15% lower** peak temperature than straight fins at identical material budget | Head-to-head, same solver |
| SC4 | **It's not a fluke** | 10 independent runs converge to similar performance (spread <10%) | Results table |
| SC5 | **Anyone can use it** | 5 first-time users get a converged result in <3 min with no help | Timed observation |
| SC6 | **It runs anywhere** | ≥30fps on a mid-range Android phone; works offline once loaded | Screen recording |

**SC1 is the most important line in this document.** Before you claim anything, you prove your simulator reproduces physics that was known before you were born. If it can't match the textbook, every result after it is decoration.

---

## Four weeks (Sat 25 Jul → Mon 24 Aug)

### Week 1 · 25-31 Jul, Build the simulator and prove it's honest
| Day | Task | Artifact |
|---|---|---|
| Sat 25 | Read the ST5 antenna + NASA evolved-structures stories. Write the GENERATE→SIMULATE→SELECT loop in your own words. | Loop diagram ⭐ |
| Sun 26 | Direct the AI to build a 2D heat-conduction grid in one HTML file. Just the physics, no evolution yet. | First heatmap |
| Mon 27 | **Validate it (SC1).** Simulate a plain rectangular fin; compare to the analytical fin equation. | Comparison chart ⭐⭐ |
| Tue 28 | It won't match first time. Debug: grid spacing, boundary conditions, units. Log every fix. | Debug log, pure Criterion B |
| Wed 29 | Get within 5%. Write down *why* it was off. | Validation writeup |
| Thu 30 | Choose your target object. Photograph it, measure it, recreate its fin geometry in the sim. | Baseline temperature |
| Fri 31 | Supervisor check-in #1. Lead with the validation chart. | Notes |

### Week 2 · 1-7 Aug, Add evolution
| Day | Task | Artifact |
|---|---|---|
| Sat 1 | Add mutation + selection. Population of 20, keep top 4. | First evolved shape |
| Sun 2 | **It will cheat.** Watch how. Log it. | Cheat log ⭐⭐⭐ |
| Mon 3 | Fix the fitness function (v2). Add the material-budget constraint properly. | Fitness v1 vs v2 |
| Tue 4 | It'll find a new exploit. Fix again (v3). | Fitness v3 + reasoning |
| Wed 5 | Tune mutation rate. Run the 200-generation test (SC2). | Convergence plots |
| Thu 6 | 10 seeded runs overnight (SC4). | Results table |
| Fri 7 | **Head-to-head vs. the real object (SC3).** Identical budget. | The headline number ⭐⭐ |

### Week 3 · 8-14 Aug, Make it a tool other people can use
| Day | Task | Artifact |
|---|---|---|
| Sat 8 | UI: paint heat source, sliders, Evolve button | Screenshots |
| Sun 9 | Live animation of the evolving shape, this is the magic | Screen recording |
| Mon 10 | Phone optimisation (SC6). Touch input. | Phone recording |
| Tue 11 | Deploy to GitHub Pages / Netlify Drop. Live URL. | The link |
| Wed 12 | **Watch 5 people use it. Say nothing.** (SC5) | Observation notes ⭐ |
| Thu 13 | Fix the top 3 confusions | Change log |
| Fri 14 | Method & Limitations page. Supervisor check-in #2. | The page |

### Week 4 · 15-21 Aug, Test the result properly
| Day | Task | Artifact |
|---|---|---|
| Sat 15 | **Cross-check** the winning design in a second free simulator | Independent result ⭐⭐ |
| Sun 16 | Sensitivity: does the winner survive ±20% on ambient temp and heat load? | Robustness table |
| Mon 17 | Gallery, 12 evolved shapes under different briefs. Visually striking. | Gallery page |
| Tue 18 | Charts: convergence, head-to-head, seed spread | Figures |
| Wed 19 | Score yourself against SC1-SC6. Mark the misses. | Self-evaluation |
| Thu 20 | Send the tool to a real engineer or physics teacher. Ask what's wrong with it. | Expert critique ⭐⭐ |
| Fri 21 | Curate ~12 artifacts. Supervisor check-in #3. | Curated list |

**22-24 Aug, Report.** Sat: Criteria A+B · Sun: Criterion C + MLA 9 bibliography · Mon: proofread, honesty form, submit.

---

# Part 4, The part that makes this real

Everything above is worthless if you skip this section. An optimiser will find the easiest way to make your number go up, and that is very rarely the way you intended.

## The algorithm will cheat you. Write it down when it does.

Genuine, predictable failure modes for this exact project:

- **It exploits the boundary.** Grows metal straight to the edge of the grid where you accidentally pinned a cool temperature, a heat sink that works by touching an infinite cold wall. Physically meaningless.
- **It exploits the resolution.** Makes fins one pixel thick. Wonderful surface-area-to-mass ratio; impossible to manufacture; and your grid is too coarse to model it correctly anyway.
- **It games the metric.** You measure *average* temperature, so it cools the empty corners and lets the chip cook.
- **It disconnects.** Floating islands of metal that touch nothing. Great score. Not an object.

Every one of these is a **gift**. Each is a dated, screenshotted, explainable moment of critical thinking, and Criterion B's top band asks for exactly that: *explains, supported with detailed evidence*. Keep a running **cheat log**. It may be the most valuable page in your journal.

## Three rules of honesty

**1. Validate before you claim.** SC1. Your simulator reproduces the analytical fin equation within 5%, or you have no results. Non-negotiable, and it goes in the report first.

**2. State the gap between sim and reality, plainly.** Your model is 2D. Real heat sinks live in 3D with convection and radiation and air that moves. Write this sentence in your report and mean it:

> *"This is a 2D conduction model. It ignores convection, radiation and manufacturability. My results show a shape that is better inside my simplification, which is a hypothesis about reality, not a measurement of it."*

That sentence costs you nothing and demonstrates more scientific maturity than any result you could produce.

**3. Report the losses.** If evolved loses to straight fins, say so and investigate why. *"The evolved design underperformed by 8%, which I traced to my fitness function rewarding total surface area rather than surface area in contact with moving air"* is a **stronger** Criterion C sentence than any success. The band descriptor literally says *weighing up strengths and limitations*.

## And the honest limit of the AI

You are not going to fully understand every line the AI writes. That's fine, but **you must be able to explain the loop, the fitness function, and every number you report.** If your supervisor asks "why did it choose that shape?" and the answer is "the AI did it," you've lost the marks. If the answer is "because my fitness function rewarded X, and here's the generation where that started dominating", you've earned them.

Rule of thumb: **you may not know how the code works, but you must know why the answer is what it is.**

---

## Risks, honestly

- **The simulator won't validate on day one.** Expect two days of debugging. This is budgeted (Days 27-29) and it's *good*, it's your best Criterion B evidence. Don't panic and don't skip it.
- **You'll want to make it 3D.** Don't. 2D is the entire reason this is finishable and trustworthy. Mention 3D as future work in your conclusion.
- **AI-written code breaks in ways you can't read.** Mitigation: make it build one thing at a time and test each piece before adding the next. Never accept a 300-line file in one go. If something breaks, revert to the last working version, keep dated copies.
- **Scope creep is the real killer.** One physics mode. One target object. Ship the tool by Day 11 or Week 4 disappears.

## If your supervisor wants something different

Same engine, same loop, swap the physics, the architecture doesn't change:
- **Evolved truss/bracket** (structural, the NASA Goddard parallel, heavier to code, more iconic visuals)
- **Evolved shade structure** for maximum shadow with minimum material, pure geometry, no physics solver at all, and very Bengaluru
- **Evolved antenna** in 2D, the closest to the ST5 story, but EM simulation is genuinely hard; only if you're feeling brave

---

## Do these three things today

1. **Write the five-step loop out by hand**, generate, simulate, select, mutate, repeat. One page, your words, today's date. First journal entry, and it's the intellectual core of the whole project.
2. **Pick your target object.** Walk around the house. LED bulb, router, inverter, set-top box, phone charger. Photograph the heat sink. That's your control group.
3. **Message your supervisor:** *"I'm building a browser tool that uses an evolutionary algorithm to design heat sinks, then testing whether it beats a real mass-produced one. I'll validate my simulator against the analytical fin equation before making any claims."*

That last sentence is the one that gets you taken seriously.

---

### Sources
- Lohn, Hornby & Linden, *Computer-Automated Evolution of an X-Band Antenna for NASA's Space Technology 5 Mission*, MIT *Evolutionary Computation* 19(1). Evolved antenna outperformed the contractor's hand-designed unit; flown 22 Mar 2006; first computer-evolved hardware in space
- McClelland, R., *Generative Design and Digital Manufacturing*, NASA Goddard / SPIE 2022. Evolved structures: >3× structural performance, >10× reduction in development time/cost, ~2/3 mass saving, stress concentrations ~10× lower than expert human designs
- LEAP 71, Noyron Large Computational Engineering Model. Aerospike hot-fired 18 Dec 2024 (5 kN, LOX/kerosene, worked first attempt); 20 kN methalox bell + aerospike, spec to ignition in under three weeks, Dec 2025. Physics-driven computational engineering, explicitly **not** a language model
- Sigmund, O. et al., DTU TopOpt group; the 88-line and 99-line topology optimisation codes and free 2D/3D apps (reference for the structural variant)
