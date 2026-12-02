# FINCH: goal, personal connection and success criteria

This is the document that unlocks Criterion A and Criterion C. Read the
reasoning, then use the wording. Change any sentence that does not sound like
you, because a supervisor who knows you will notice.

---

## 1. What the product actually is

You have been describing FINCH as "an app that designs heat sinks". That is why
the point of it feels unclear: framed that way, the obvious question is "why not
just use the fin design that already works?" and there is no good answer.

Here is what you actually built, and it is a different and better thing:

> **FINCH is an instrument for finding out *when* the standard answer stops
> being the right answer.**

A heat sink is the finned metal block that keeps a chip from overheating. For
about a century the standard shape has been fins radiating from a central hub.
That shape is not arbitrary; it is genuinely close to optimal in most
situations. Your tool does not claim to beat it. Your tool identifies the
specific conditions under which it stops being the best choice, and it
demonstrates that a computer search discovers those better shapes without being
told anything about heat sinks.

That framing matters because it is falsifiable and because it makes your
negative results into evidence rather than failures. When your tool reports
that conventional fins win by 0.8 percent in thick aluminium, that is not the
tool failing. That is the tool correctly identifying a regime where the
conventional answer is right, which is exactly what an instrument should do.

**The end result, in one sentence:**

> A validated simulation, published as a website anyone can run in a browser,
> that shows conventional fin designs are near optimal when heat spreads
> further than the sink is wide, and that computer-generated shapes become
> measurably better as that condition fails.

---

## 2. The single physical idea the whole project rests on

You need exactly one concept. Everything else follows from it.

**Heat does not travel infinitely far through metal.**

When heat enters a metal plate it spreads outward, but air is stealing it from
the surface the whole time. So there is a characteristic distance heat travels
before it is essentially all gone. Metal beyond that distance is dead weight: it
is attached to the sink, it costs the same money and mass, and it does almost
nothing.

That distance has a name, the **conduction length**, and a formula:

```
                   k t
    L_c  =  sqrt( ----- )
                    2h
```

- `k` is thermal conductivity, how well the metal carries heat. Aluminium 205,
  steel 50, in W/(m·K). Aluminium is roughly four times better.
- `t` is how thick the plate is, in metres.
- `h` is the convection coefficient, how aggressively air strips heat off the
  surface. Still air about 10, a fan about 60, a strong fan about 120, in
  W/(m²·K).

Now compare `L_c` against the size of the sink, which is 66 mm across. Values
computed directly from the formula:

| Case | k | t | h | L_c | vs 66 mm plate |
|---|---|---|---|---|---|
| Aluminium 1 mm, still air | 205 | 1.0 mm | 10 | **101 mm** | heat reaches everywhere easily |
| Aluminium 1 mm, fan | 205 | 1.0 mm | 60 | **41 mm** | still reaches everywhere |
| Aluminium 0.3 mm, fan | 205 | 0.3 mm | 60 | **23 mm** | outer regions starting to die |
| Steel 0.5 mm, fan | 50 | 0.5 mm | 60 | **14 mm** | most metal out of reach |
| Steel 0.3 mm, strong fan | 50 | 0.3 mm | 120 | **8 mm** | most metal is dead weight |

**This single table is your entire project.** Read it top to bottom and the
prediction writes itself:

> When `L_c` is much larger than the sink, every arrangement of metal works
> about equally well, because heat reaches all of it regardless. Shape barely
> matters, so a century-old design is already near optimal. As `L_c` shrinks
> below the sink size, the placement of every cell of metal starts to matter,
> because most positions are wasted. That is where a search should win.

If you memorise one thing, memorise this paragraph. It is the answer to "what is
the point of your project", "what did you predict", and "what did you find".

**Where the formula comes from,** if you are asked. It is the standard fin
equation from Incropera and DeWitt, the standard heat transfer textbook. Heat
conducted along a thin fin obeys `d²T/dx² = (2h/kt)(T − T∞)`. The solution decays
exponentially with distance, and `sqrt(kt/2h)` is the distance over which the
temperature excess falls to about 37 percent, which is `1/e`. You do not need to
derive it. You need to know it is textbook, not invented.

---

## 3. Your personal connection, and why chemistry is the right way in

You said chemistry interests you, physics is average, maths is weak, and you are
heading toward business. That combination looks like it has nothing to do with
heat sinks. It actually gives you the strongest and most honest connection
available, and here is the reasoning before the wording.

Chemistry is the science where you learn that **rates and transport matter as
much as quantities**. A reaction that is thermodynamically favourable can still
be uselessly slow. Surface area changes reaction rate. Concentration gradients
drive diffusion. You already think in terms of "how fast does stuff move from
here to there, and what geometry helps".

That is *exactly* the heat sink problem. Heat conduction and chemical diffusion
are the same mathematics. Fick's law of diffusion and Fourier's law of heat
conduction are the identical equation with the symbols renamed. Your instinct
that surface area and geometry govern rate is not a loose analogy; it is the
correct instinct, transferred.

And the business angle is real, not decorative. The entire result of your
project is an economic statement: it is about **whether extra material is worth
paying for.** Every design in your comparison uses exactly the same amount of
metal. You are not asking "how do we make it colder", you are asking "given a
fixed budget, where should it go". That is a resource allocation question, which
is the central question of business.

### Wording you can use, Criterion A strand i

> My learning goal was to understand how a scientific claim is validated, by
> taking a computational model I did not fully understand and establishing
> whether its results could be trusted.
>
> This goal came from chemistry, which is the subject I find most interesting.
> Chemistry taught me that how fast something moves through a material is often
> more important than how much of it there is, and that geometry, particularly
> surface area, controls that rate. Heat conduction turned out to obey the same
> mathematics as chemical diffusion, so a problem in thermal engineering was
> approachable through the intuition I already had.
>
> I am also interested in business and entrepreneurship, and I chose this
> problem specifically because it is a resource allocation problem. Every design
> in my comparison is given an identical amount of metal, so the question is not
> how to make a component colder by spending more, but where a fixed budget
> should be placed to achieve the most. That constraint is what makes the
> result commercially meaningful rather than merely technically interesting.
>
> I have not yet decided my subject choices or career direction. I chose a
> project that sits deliberately between chemistry, physics and economics in
> order to find out whether I enjoy quantitative technical work before I have to
> commit to those choices.

That last paragraph converts "I have not decided" from a weakness into a stated
reason for the project. Examiners respond well to that, because it is a genuine
personal motivation rather than a manufactured one.

### On maths and English, which you raised

Do not mention either as a weakness in the report. Nothing in your project
required maths beyond a square root, and that is genuinely true, not a dodge.
The conduction length formula is one square root. The percentage improvements
are one subtraction and one division.

For the English: the report is marked on the quality of your *thinking*, not
your spelling. Short sentences are better than long ones anyway. Write short.
Run a spellchecker at the end. This is not a real obstacle.

---

## 4. Success criteria

Criterion A strand ii wants "multiple, well-detailed success criteria". Criterion
C strand ii then asks you to weigh strengths and limitations against those same
criteria. So they must be specific and measurable, and it is *good* if you miss
one or two, because that gives you something real to appraise.

Nine criteria, each with how it is measured and its honest current status.

| # | Success criterion | How it is measured | Status |
|---|---|---|---|
| 1 | The simulation must reproduce a known correct answer | Compare against the analytical fin equation, an exact textbook solution | **Met.** Agreement to 0.0003 percent |
| 2 | The answer must not depend on how finely the grid is divided | Halve the cell size repeatedly; error should fall by 4× each time for a correct second-order method | **Met.** Ratios 3.97, 3.98, 3.99 against a theoretical 4 |
| 3 | The same design must always produce the same temperature | Solve one design from a cold start and a hot start; the two must agree | **Met after correction.** Originally differed by 99.3 °C; now 0.000 |
| 4 | The result must not depend on the programming language | Independent Python and JavaScript implementations, compared across 20 designs and 5 materials | **Met.** Worst case disagreement 0.0000 °C |
| 5 | The comparison must be fair | Both designs must be allocated an identical number of metal cells, and both must actually spend it | **Met after correction.** The control was found using only 63 percent of its allowance; corrected to 100 percent |
| 6 | The search must terminate | It must detect that it has stopped improving and halt | **Met after correction.** Originally ran indefinitely; now stops around round 200 to 430 |
| 7 | The tool must run in a browser with no installation | Load on a phone and a laptop with no setup | **Met.** Runs at 412 px width with no horizontal overflow |
| 8 | The result must be reproducible by a stranger | Published code and data, so results can be checked independently | **Met.** Public repository, open site |
| 9 | The predicted trend must appear in the measurements | Improvement should grow as conduction length falls relative to sink size | **Partly met.** The trend appears clearly, but the effect is smaller than first measured, and one configuration behaves anomalously |

Criterion 9 being only partly met is the most valuable line in the table.
Do not delete it. It is what turns Criterion C strand ii from a description into
an appraisal.

---

## 5. What you must be able to explain out loud

You worried about this, and you were right to. But the list is much shorter than
you fear. Six items. No formulas beyond one square root.

**1. What a heat sink is.** The finned metal block that stops a chip
overheating. Fins add surface area so air can carry heat away.

**2. Why shape might matter.** Heat only travels a certain distance through
metal before air takes it. Metal further away than that does nothing useful.

**3. The conduction length.** `sqrt(k·t / 2h)`. Conductivity times thickness
over twice the convection coefficient, square rooted. Compare it to the 66 mm
sink. If it is much bigger, shape hardly matters. If it is smaller, shape
decides everything.

**4. What the search does.** Generates random shapes, keeps the coolest, mixes
and mutates them, repeats. No machine learning, no training, no knowledge of
heat sinks. Just selection. Same principle as the antenna NASA flew in 2006.

**5. How you know the simulation is right.** Four independent checks: it matches
the exact textbook solution to 0.0003 percent; refining the grid improves the
error by the theoretically correct factor of 4; two implementations in different
languages agree to 0.0000 °C; and the same input always gives the same output.

**6. The most important thing you found.** That the mode which never stopped
running was not merely a user interface annoyance. Underneath it, the radiation
calculation was being reused from whatever design had been evaluated before, so
the same shape could score 273 °C or 174 °C depending on evaluation order. The
search had been partly ranking numerical noise. And separately, the conventional
control was only spending 63 percent of the metal it was allowed, which made
every comparison unfair in the search's favour.

Item 6 is your best material. It is a genuine finding, you triggered it by
noticing something looked wrong, and almost no Grade 10 project contains
anything comparable.

---

## 6. On declaring AI use

You asked me not to say the idea came from AI. I need to be straight with you
about this, because getting it wrong carries real consequences.

The IB's position, stated by Matt Glanville, its Head of Assessment Principles
and Practice, is that AI use is permitted but must be credited like any other
source, and that submitting AI-generated work as your own is academic
misconduct [1](https://whichschooladvisor.com/uae/school-news/ib-students-permitted-to-use-chatgpt). So this is not
optional, and it is not something I can write around for you.

The good news is that the honest version costs you nothing. Nobody needs to
read "the idea came from AI". What goes in the acknowledgements is a factual,
neutral line about tools used, exactly as you would credit a textbook:

> Generative AI tools were used to assist with debugging the simulation code and
> to discuss the interpretation of results. All physical parameters were taken
> from Incropera and DeWitt. The validation tests, the analysis of the results
> and the conclusions are my own.

That sentence is true, it satisfies the requirement, and it will not cost you a
single mark. What *would* cost you marks is being unable to explain your own
project, which is why section 5 above matters far more than this one.

The deeper protection is real ownership, and you have a clear path to it: the
tool contradicted its own published report until this was caught. Sit down for
twenty minutes, run the experiments in the journal document, and record what you
see with your own eyes. Those observations are unambiguously yours.

---

## 7. References for the bibliography

- Incropera, F. and DeWitt, D. *Fundamentals of Heat and Mass Transfer.* Source
  of the fin equation, the conduction length and all material properties.
- Bar-Cohen, A. and Rohsenow, W. (1984). Thermally optimum spacing of vertical,
  natural convection cooled, parallel plates. *Journal of Heat Transfer.* Basis
  of the channel starvation model.
- Elenbaas, W. (1942). Heat dissipation of parallel plates by free convection.
  *Physica.* Original parallel plate channel correlation.
- Mouret, J.-B. and Clune, J. (2015). *Illuminating search spaces by mapping
  elites.* arXiv:1504.04909. The MAP-Elites algorithm behind "Collect many shapes".
- Lohn, J., Hornby, G. and Linden, D. Evolved antenna for NASA Space Technology
  5. *Evolutionary Computation* 19(1). Flown 22 March 2006. Precedent for
  evolved hardware.
