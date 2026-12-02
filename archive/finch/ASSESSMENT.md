# FINCH assessed against the MYP Personal Project criteria

The Personal Project is marked on three criteria, each out of 8, giving 24
marks total. The 2021 guide removed the old fourth criterion, so anyone telling
you it is out of 32 is quoting the subject-group rubric, not the project one.

Typical boundaries used for the project, out of 24:

| Marks | Grade |
|---|---|
| 22 to 24 | 7 |
| 19 to 21 | 6 |
| 15 to 18 | 5 |
| 12 to 14 | 4 |
| 8 to 11 | 3 |

The single most important thing to understand before reading any further:

**The examiner never sees your website.** Criteria A, B and C are all marked on
the **report** and the **process journal extracts**. The product exists only as
evidence you refer to. A brilliant product with a thin report scores in the low
teens. This is the most common way strong projects lose marks, and it is the
main risk to yours.

---

## Criterion A, Planning, out of 8

**Realistic mark now: 3 to 4. Achievable: 7 to 8.**

The three strands are a learning goal tied to a personal interest, a product
goal with success criteria, and a plan.

What you have: the product exists and is genuinely ambitious. What is missing is
almost everything the criterion actually asks for.

- There is no stated **learning goal** anywhere. A learning goal is not "build a
  heat sink optimiser". It is what you set out to be able to do, for example
  "learn how engineers validate a physical simulation and how to tell a real
  result from an artefact of my own code".
- There is no explanation connecting a **personal interest** to that goal.
- There are no **success criteria** written before the work. This strand asks
  for multiple detailed criteria, defined in advance, that you can later hold
  the product against in Criterion C. Without them, Criterion C is capped too,
  because you cannot appraise a product against criteria that do not exist.

You told me, in your own words, that you got the idea from AI and that it does
not feel like yours any more. That feeling is exactly what Criterion A is
designed to detect, and an examiner will detect it. The honest and much stronger
move is to write the learning goal around what you actually did, which is
substantial: you took a simulation you did not fully understand and made it
correct. That is a real learning goal and it is defensible.

**To reach 7 to 8:** write the goal and the interest connection, write six to
eight success criteria that are specific and measurable (for example "the
browser solver agrees with the Python solver to within 0.01 degrees on twenty
test designs"), and show a dated plan. Your Git history gives you the dated
plan almost for free.

---

## Criterion B, Applying skills, out of 8

**Realistic mark now: 5 to 6. Achievable: 8.**

Both strands are about ATL skills, one for the learning goal and one for the
product, each needing detailed examples and evidence.

This is your strongest criterion and you are underselling it badly. The top band
wants a comprehensive explanation supported by detailed evidence. You have
evidence most candidates could never produce:

- A validation suite of fourteen assertions, with a solver agreeing with the
  analytical fin equation to 0.0003 percent.
- Grid convergence ratios of 3.97, 3.98 and 3.99 against a theoretical 4, which
  is the standard demonstration that a numerical scheme is second order.
- Two independent implementations, Python and JavaScript, cross-checked to
  0.0001 degrees.
- A documented negative result: MAP-Elites lost to the plain genetic algorithm
  on all four seeds, and you kept it rather than hiding it.
- Five bugs found and fixed, each with the wrong number and the corrected number
  recorded.

That last point is the highest-value evidence in the whole project. An examiner
reading "my optimiser reported a 47.1 percent improvement, I traced it to the
fin hub being placed at the grid centre instead of the chip centroid, and the
true value was 8.5 percent" is reading a genuine thinking-skills narrative.

**To reach 8:** name the specific ATL skills and organise the evidence under
them. The relevant ones are critical thinking (the bug hunts), transfer (porting
the physics between two languages), and information literacy (Bar-Cohen and
Rohsenow, Incropera and DeWitt, the NASA ST5 antenna precedent).

---

## Criterion C, Reflecting, out of 8

**Realistic mark now: 3 to 4. Achievable: 7.**

Two strands: the impact on you and your learning, and an appraisal of the
product against the success criteria.

Strand ii is currently **impossible to score above 4** because you have no
success criteria to appraise against. Fix Criterion A and this unlocks
automatically.

Strand i wants reasons and causes, not just description. You have a real story
available: your instinct that something was wrong turned out to be correct three
separate times, including the one that prompted this whole session. You looked
at a mode that ran forever without improving and said it did not look right. It
was in fact broken in four distinct ways, including a physics error serious
enough that the same design could score 273 degrees or 174 degrees depending on
what was evaluated before it. Learning to trust that instinct, and then learning
how to prove it with a residual check instead of a hunch, is exactly what this
strand rewards.

The "Future scope" section already supports the appraisal well: two dimensional
rather than three, a derived channel model rather than true CFD, manufacturability
as a soft penalty rather than a hard constraint.

---

## Realistic totals

| | Now | After the report is written |
|---|---|---|
| A Planning | 3 to 4 | 7 to 8 |
| B Applying skills | 5 to 6 | 8 |
| C Reflecting | 3 to 4 | 7 |
| **Total** | **11 to 14, grade 3 to 4** | **22 to 23, grade 7** |

The product is already at grade 7 standard. The paperwork is at grade 3. All of
the remaining marks are in writing, not in code.

---

## The academic honesty point, read this one carefully

You said the idea came from AI. You must declare AI assistance on the academic
honesty form; this is required and is not by itself a problem. What would be a
problem is presenting work you cannot explain.

The protection is simple: **be able to explain every number on your site from
memory.** If your supervisor asks why the still-air case needed double precision
and you can answer that conduction outweighs convection by roughly 4500 to 1 so
the heat loss falls near the limit of single precision, no one will question
whose project it is. If you cannot explain it, the strongest report in the world
will not save it.

Practical suggestion: spend twenty minutes with the tool, deliberately break it,
and write down what happens. Change the chip to the edge, watch radial fins send
metal into empty space, and note that the improvement jumps. That is your own
observation and it belongs in the journal.

---

## What to do next, in order

1. Write the learning goal and the personal interest connection. One paragraph.
2. Write six to eight success criteria, dated as if at the start. This is the
   single highest-value hour of work available to you.
3. Start the process journal. Git log gives you dates and the correction record
   gives you content.
4. Only then write the report.
