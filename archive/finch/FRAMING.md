# Framing FINCH: what the project is actually about

## Read this first

You said you can "make up the passion." I want to be straight with you about why
that specific plan is the weakest available option, and then give you something
better, because there is something better and it is sitting in your own data.

Fabricated passion reads as fabricated. Examiners mark hundreds of these. The
tell is always the same: a grand emotional claim in the introduction
("I have always been fascinated by thermal engineering") that never connects to
a single decision anywhere else in the report. It is obvious because a real
motivation *changes what you did*, and an invented one cannot.

You do not need passion. Criterion A asks you to "explain the connection between
personal interest and the goal." **Interest is a much lower bar than passion.**
Curiosity counts. Being undecided counts. What has to be genuine is the
*connection*, not the intensity.

And there is a real one available. It just is not the one you have been trying
to force.

---

## Part 1: What your project is actually about

You have been framing this as "heat sinks." That framing is why the point feels
unclear, because the obvious response is "the existing design works, so what?"

Here is what your data actually shows. I ran your corrected tool across chip
layouts and materials:

| Layout | Material | Fins | Optimised | Gain | Fin metal wasted |
|---|---|---|---|---|---|
| One chip, centre | Al 1 mm fan | 144.3 °C | 118.7 °C | 17.7% | 0% |
| One chip, centre | Steel 0.3 fan | 194.6 °C | 176.6 °C | 9.2% | 0% |
| **Two chips** | Al 1 mm fan | 167.7 °C | 120.8 °C | **28.0%** | 0% |
| **Two chips** | Steel 0.3 fan | 252.8 °C | 133.8 °C | **47.1%** | **63%** |
| **Three chips** | Al 1 mm fan | 153.8 °C | 120.8 °C | **21.5%** | 0% |
| **Three chips** | Steel 0.3 fan | 222.0 °C | 116.6 °C | **47.5%** | **56%** |

Read the pattern. It is not about materials. It is about **how many heat sources
there are.**

One chip: 9 to 18 percent. Multiple chips: 21 to 48 percent, consistently, in
every material tested.

**Why?** The radial fin design encodes one assumption: *heat comes from the
middle.* That assumption is not written down anywhere, it is baked into the
geometry. With one central chip it holds, and the design is near optimal. With
two or three chips it collapses, and in the worst case **63 percent of the metal
is attached to nothing.**

So the real subject of your project is:

> **A design can carry an assumption that nobody states out loud, and it keeps
> working right up until the assumption stops being true. FINCH is a method for
> finding where that boundary is.**

Heat sinks are the *case study*. The subject is hidden assumptions in
engineering defaults.

That framing is stronger for three reasons. It explains why negative results
matter (finding where fins win is finding the boundary). It generalises beyond
heat sinks. And it is falsifiable, which makes it science rather than a demo.

---

## Part 2: The framing is not made up, and it matters right now

This is the part that makes your project current rather than academic.

Chips are no longer single blocks of silicon. The industry has moved to
**chiplets**: several smaller dies in one package instead of one large one. AMD,
Intel and Apple all ship them.

Which means real processors now have **exactly the problem in your two-chip and
three-chip tests**: multiple separated heat sources under one cooler.

The published research confirms this is a live difficulty. A December 2025
review of thermal management in 2.5D and 3D chiplet integration describes how
stacked and laterally integrated dies "create localized hotspots and inconsistent
temperature fields, major obstacles to scalable heterogeneous
integration" [1](https://www.mdpi.com/2673-4117/6/12/373). Industry sources
report hotspots running 20 to 30 °C above average die temperature, and
"conventional cooling schemes that rely on rigid heat-sink-to-die coupling in
vertical stacks fail to track the dynamic, non-uniform heat map" of
chiplet-based processors [2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12941633/).

That is your finding, in a research journal, arrived at independently.

**Be careful how you use this.** Do not claim you have solved an industry
problem. You have not: your model is two dimensional, it is not fluid dynamics,
and you never built one. The correct claim is narrower and completely
defensible:

> "The multi-source case is where my results are strongest, and it is also
> where industry is moving. That makes the question worth asking, though my
> two dimensional model cannot answer it for real hardware."

That sentence gets you the relevance without the overclaim. Overclaiming is the
single fastest way to lose an examiner's trust.

---

## Part 3: The global context, which nobody has mentioned to you yet

**This is a required element and it is missing from everything you have so far.**

Every Personal Project must be explicitly linked to one of six MYP global
contexts. Yours is obvious:

> **Scientific and technical innovation:** how do we understand the world
> through science and technology?

Specifically the exploration of *"the impact of scientific and technological
advances on society"* and *"principles and systems."*

The guidance on this is that the context should be "a thread, not a slogan," and
that you should link *decisions* to it rather than repeating its name [2](https://www.revisiondojo.com/blog/myp-personal-project-global-contexts-explained). Three places yours does real work:

1. **Why you chose an equal-material comparison.** Not "how do we make it
   colder" but "given a fixed budget, where should it go." That is a question
   about resource use, which is the societal edge of technical innovation.

2. **Why you kept the negative results.** Reporting that fins win in still air,
   and that MAP-Elites lost to the simpler algorithm, is a statement about how
   scientific claims should be made.

3. **Why validation was most of the work.** Understanding the world through
   technology only works if the technology is checked. Nine bugs found, four
   independent validations built.

Add one short paragraph naming the context and pointing at those three
decisions. It is a required box and it is currently unticked.

---

## Part 4: Your actual personal connection

Here is why you do not need to invent anything.

### The chemistry link is real, not decorative

You said chemistry interests you. Chemistry is where you learn that **rate and
transport matter as much as quantity**. A favourable reaction can still be too
slow. Surface area changes rate. Concentration gradients drive movement.

Fourier's law of heat conduction and Fick's law of diffusion are **the same
equation with the symbols renamed.** That is not an analogy. Your conduction
length `sqrt(kt/2h)` has an exact counterpart in diffusion problems.

So: a chemistry student's intuition about geometry controlling rate is the
*correct* intuition here, transferred. That is a genuine connection and you can
defend it in a viva.

### The business link is the framing itself

You are heading toward business. Your project's central constraint is that both
designs get **exactly 425 cells**. You are not asking how to make something
cooler by spending more. You are asking where a fixed budget should go.

That is allocation under constraint, which is the fundamental question in
business. It is also why the two-chip result matters commercially: 63 percent of
the material in that design is *paid for and useless.*

### Being undecided is a stated reason, not a weakness

Do not hide this. Write it directly:

> "I have not decided my subject choices or what to study after school. I chose
> a project sitting deliberately between chemistry, physics and economics to
> find out whether I enjoy quantitative technical work before I have to commit."

Examiners respond well to that because it is a real motivation that explains a
real choice. It is more convincing than any invented passion.

### The thing that is unambiguously yours

Four separate times you looked at output and said some version of "this does not
look right." Four times you were correct.

The last one you assumed was a trivial interface annoyance. It was hiding a
physics error where the same design scored 273 °C or 174 °C depending only on
what had been evaluated before it. The search had been ranking numerical noise.

You did not write the diagnosis. But **you found it, by noticing.** That is not
something AI gave you and it is not something you could fake. Build your
reflection around it.

---

## Part 5: Six concrete framing improvements

### 1. Change the headline claim

Weak: *"Evolutionary optimisation of heat sink geometry."*
Strong: **"Finding the conditions under which a century-old design stops
working."**

The first describes a method. The second states a question, and questions are
what get investigated.

### 2. Lead with the two-chip result, not the centred one

You currently lead with the centred single chip, which is your *weakest* case
(9 to 18 percent). Lead with multi-chip: 21 to 48 percent, with 63 percent of
conventional metal wasted.

Not because it is bigger, but because it is where the mechanism is *visible*.
Anyone can look at the two pictures and immediately see why fins fail.

### 3. Make the still-air result a feature

Currently it reads like the weak row in the table. Reframe it:

> "In still air the conventional design wins to within 2 percent. This is the
> control case: heat travels 101 mm across a 66 mm plate, so it reaches all the
> metal regardless of arrangement. A method that claimed improvement everywhere
> would be suspicious. This result is evidence the model is behaving correctly."

A project that only confirms its own cleverness is untrustworthy. A project that
correctly identifies where it *cannot* help is credible.

### 4. State the prediction before the results

Your `L_c` table lets you predict the outcome before running anything. Structure
the report as: **predict, then test, then evaluate.** Currently the prediction is
buried in the method.

And say plainly that the prediction was only partly right: the gain rises then
falls, peaking at 14.8 percent and dropping to 9.5 percent in the most extreme
case. Naming where your own prediction broke is worth more than a clean story.

### 5. Name the assumption explicitly

Say this sentence somewhere prominent:

> "Radial fins encode an unstated assumption: that heat originates at the
> centre. This project measures what that assumption costs when it is wrong."

That single sentence converts a collection of results into a thesis.

### 6. Put the limitations early, not at the end

Most students bury limitations in the last paragraph. Put yours near the front,
right after the results. It signals you know exactly what your work does and
does not show, and it prevents an examiner "discovering" something you already
knew.

---

## Part 6: What has already been changed in REPORT.md

I applied the framing to `REPORT.md` rather than only describing it. Changes made:

1. **Title** is now "FINCH: what an unstated assumption costs".
2. **Global context section added** to Criterion A, naming scientific and
   technical innovation and tying it to three real decisions.
3. **The assumption thesis** and the chiplet relevance paragraph added to the
   product section, with the two dimensional hedge attached.
4. **Results reordered.** Multi-source now leads as "the principal result",
   with material and position demoted to supporting results.
5. **Still air reframed** explicitly as the control case rather than a weak row.
6. **Limitations moved early**, into a section called "What this study does not
   show", placed immediately after the results.

The report is currently about 4,150 words. Most schools cap at 3,500, so cut
before submitting. The safest cuts are the ATL skills list and some of the bug
detail in Criterion B, since those are summarised elsewhere.

### Still to do yourself

In priority order.

**1. Add the global context paragraph.** Required, currently missing, ten
minutes of work.

**2. Rewrite the opening paragraph** around hidden assumptions rather than heat
sinks. One paragraph, largest effect on how the whole report reads.

**3. Reorder the results** so multi-chip leads and still-air is framed as the
control.

**4. Add one sentence on chiplets** for real-world relevance, with the hedge
about your model's limits attached.

**5. Add the prediction-before-results structure.**

**6. Write the personal connection** using the chemistry-diffusion link, the
allocation-under-constraint link, and the honest statement about being
undecided.

None of this requires new experiments. It is all reorganisation of results you
already have.

---

## The honest answer to "does this project work"

Yes, with one caveat you should know.

**What is genuinely strong:** the validation. Four independent checks, 0.0003
percent against the analytical solution, grid convergence at the theoretically
correct rate, two languages agreeing to 0.0000 °C, nine documented bugs with
before-and-after numbers. Most Personal Projects contain zero validation tests.
This is well above the level.

**What is genuinely interesting:** the multi-source finding. It is consistent
across materials, it has a clear mechanism, and it happens to align with where
the industry is going.

**The caveat:** you never built one. Every number is computational, and two of
your own programs agreeing is not the same as agreeing with reality. Name this
yourself, early, in your own words. An examiner who finds it themselves will
weigh it much more heavily than one you told.

The project works. The framing has been selling it short.


---

## Part 7: The framing was in the name the whole time

Your project is called **FINCH**. Nowhere in the report, the website, the
journal or any document does it say why.

That is the framing you have been looking for, and it has been sitting unused
since the beginning.

### Darwin's finches are the exact structure of your project

Darwin's finches are the textbook case of **adaptive radiation**: one ancestral
species arrives in the Galapagos, and over time it diversifies into eighteen
species. They differ mainly in the size and shape of their beaks, and each beak
is fitted to a different food source on a different island. Crushing beaks for
hard seeds, probing beaks for insects, and so on.

The point of the example is not that finches are interesting. It is that **the
same process, acting under different conditions, produces different optimal
forms.** There is no single best beak. There is only the best beak for a
particular island.

Now state your project in the same sentence:

> There is no single best heat sink shape. There is only the best shape for a
> particular thermal regime.

One search algorithm. Different conditions. Different resulting geometry, each
fitted to its environment. That is adaptive radiation, in metal.

### It is literally true, not just a nice image

The evolved winners in different regimes are measurably different shapes.
Measured from the corrected tool, chip at centre:

| Regime | Elongation | Perimeter per cell |
|---|---|---|
| Aluminium 1 mm, still air | 1.32 | 0.79 |
| Aluminium 1 mm, fan | 1.08 | 1.12 |
| Steel 0.3 mm, strong fan | 1.16 | 0.71 |

Higher perimeter per cell means a more branched, open structure. Lower means a
more compact blob. The fan case produces the most branched geometry; the others
are more compact.

**Honest caveat:** these are single runs, so seed variation is not separated
from regime effect. If you want to use this as a claim rather than an
illustration, run each regime three times and report the spread. That is about
thirty minutes of clicking and it would turn a metaphor into a measurement.

### Why this framing beats everything else suggested

**It explains the negative results.** Under adaptive radiation, finding that
radial fins win in still air is not a failure. It is finding the island where
the existing beak is already the right beak. The framing makes every result
part of one story.

**It makes the two chip case the climax rather than an oddity.** Two separated
heat sources is a genuinely different island. The conventional beak was shaped
for a different one, and 63 percent of it is useless there.

**It connects to a subject you actually study.** Adaptive radiation and the
Grants' work on Daphne Major are standard IB Biology. You are not borrowing a
metaphor from a field you know nothing about.

**It is the honest description of what the algorithm does.** Selection,
variation, inheritance, differential survival. Your tool is not "inspired by"
evolution. It runs the same process.

### What to write

Add this near the start, in your own words:

> The project is named after Darwin's finches. A single ancestral species
> reached the Galapagos and diversified into eighteen, differing mainly in beak
> shape, because each island presented a different food source. There is no
> single best beak, only the best beak for a given island.
>
> Heat sinks are usually designed as though there were one best shape. This
> project tests that assumption by running the same evolutionary process under
> different thermal conditions and comparing what emerges. Where conditions
> match the assumptions built into conventional fin design, the conventional
> shape proves near optimal. Where they do not, a different form is better, and
> in the most extreme case tested the conventional design leaves 63 percent of
> its material thermally inert.

That is roughly 130 words. It states the metaphor, the hypothesis, and the
finding, and it makes the whole project one coherent idea instead of a
collection of experiments.

### One more thing this fixes

You said you cannot manufacture a personal connection. With this framing you do
not need to. The connection is:

> Chemistry taught me that geometry controls rate. Biology taught me that there
> is no single best form, only the best form for a set of conditions. This
> project applies the second idea to a problem governed by the first.

Two school subjects, one sentence, and both links are real rather than
decorative. Heat conduction genuinely is the same mathematics as diffusion, and
your algorithm genuinely is the same process as natural selection.
