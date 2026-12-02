# Brief for Google Gemini

Paste this whole document into Gemini as your first message, then attach the
files listed at the bottom. This gives Gemini everything it needs.

---

## Instructions to Gemini

You are helping me write my IB MYP Personal Project report in Google Docs. I am
in Grade 10, first year IB, in Bengaluru, India.

Read this brief fully before writing anything. Do not begin drafting until I ask.

### My project

**FINCH.** A browser-based simulation that evolves heat sink geometry and
compares it against the conventional radial fin design under an identical
material budget.

A heat sink is the finned metal block that stops a computer chip from
overheating. The standard design has been fins radiating from a central hub for
about a century. That design carries an assumption nobody writes down: **that
heat comes from the centre.** Modern devices use several processors in one
package, so that assumption fails, and my testing shows the conventional design
then wastes up to 63 percent of its metal.

Named after Darwin's finches, because of adaptive radiation: one process, under
different conditions, produces different optimal forms. There is no single best
beak, only the best beak for a given island. Likewise there is no single best
heat sink shape, only the best shape for a particular thermal regime.

- Live tool: https://finch-heatsink-ruddy.vercel.app/
- Code: https://github.com/panavkbysani2011-jpg/finch-heatsink

### My goals

**Learning goal:** to find out whether I could take something I did not fully
understand and make it genuinely mine. Not build it, own it.

This came from wanting to go into business. In business you constantly depend on
work you did not do yourself: suppliers, accountants, software, engineers. You
cannot verify any of it by rebuilding it. The skill that matters is judging
whether something you did not make is sound. I began this project with heavy
assistance, including AI, and for weeks I could not tell the difference between
a simulation that was correct and one that merely produced plausible numbers.

**Product goal:** a validated simulation, published as a website anyone can run
in a browser, that identifies the conditions under which conventional fin
geometry stops being the best use of a fixed amount of metal.

**Global context:** Scientific and technical innovation. Exploration: systems,
models and methods; opportunity, risk, consequences and responsibility.

### Rules you must follow

1. **Never use em-dashes or en-dashes.** No "—" and no "–". Use commas, full
   stops, or colons. This is absolute. Check every paragraph before returning it.
2. **Formal register.** Third person impersonal where describing methods, past
   tense. First person is fine for reflection, since Criteria A and C require it.
3. **Do not invent numbers.** Every figure must come from the documents I give
   you. If you need a number I have not supplied, ask.
4. **Do not invent personal details.** My real interests are chemistry, business
   and entrepreneurship. I have not decided my subject choices or university.
   Do not write that I have been "passionate about heat transfer since
   childhood" or similar, because it is false and an examiner will test it.
5. **Never write "I could not vouch for it"** or similar phrasing that sounds
   like a confession. State the learning goal positively.
6. **Do not add process narrative.** No "I caught myself", no crossed-out
   retractions. If something was corrected, state the correction plainly.
7. **Edit in place.** When I ask for a fix, revise the existing text rather than
   producing a new version alongside it.
8. **British spelling.**

### What I need from you

I will ask for sections one at a time. For each, produce text I can paste
directly into Google Docs. Keep paragraphs short. My written English is not
strong, so favour clear short sentences over long ones.

Do not produce the whole report at once.

---

## Key facts and numbers, use only these

### The physics

Conduction length, from the standard fin equation in Incropera and DeWitt:

```
L_c = sqrt( k * t / (2 * h) )
```

k is thermal conductivity, t is plate thickness, h is the convection
coefficient. It is how far heat travels through metal before it is essentially
spent. Metal beyond that distance is dead weight.

The plate in the simulation is 44 cells across at 1.5 mm each, so **66 mm**.
Material budget is 22 percent, which is **425 cells**.

| Configuration | L_c | Compared to 66 mm plate |
|---|---|---|
| Aluminium 1 mm, still air | 101 mm | reaches everywhere easily |
| Aluminium 1 mm, fan | 41 mm | reaches most of it |
| Aluminium 0.3 mm, fan | 23 mm | outer regions dying |
| Steel 0.5 mm, fan | 14 mm | most metal unreachable |
| Steel 0.3 mm, strong fan | 8 mm | most metal is dead weight |

### Main results

| Layout | Material | Conventional | Optimised | Improvement | Conventional metal never heated |
|---|---|---|---|---|---|
| One chip, centre | Aluminium 1 mm fan | 144.3 C | 118.7 C | 17.7% | 0% |
| One chip, centre | Steel 0.3 mm fan | 194.6 C | 176.6 C | 9.2% | 0% |
| Two chips | Aluminium 1 mm fan | 167.7 C | 120.8 C | 28.0% | 0% |
| Two chips | Steel 0.3 mm fan | 252.8 C | 133.8 C | 47.1% | 63% |
| Three chips | Aluminium 1 mm fan | 153.8 C | 120.8 C | 21.5% | 0% |
| Three chips | Steel 0.3 mm fan | 222.0 C | 116.6 C | 47.5% | 56% |

Single heat source: 9 to 18 percent. Multiple sources: 21 to 48 percent, in
every material tested.

Material sweep, one central chip: still air 1.8%, then 14.8%, 11.2%, 10.5%,
9.5%. The improvement rises then **falls**, which contradicts my original
prediction that a smaller conduction length always means a larger gain. This is
reported honestly, not smoothed over.

### Validation

| Check | Result |
|---|---|
| Against the analytical fin equation | 0.0003 percent error |
| Grid convergence, error should fall 4x per halving | 3.97, 3.98, 3.99 |
| Python vs JavaScript implementations | 0.0000 C |
| Same input always gives same output | 0.000000 |
| Full suite | 14 of 14 assertions pass |

### Errors found and corrected, nine total

| Error | Reported | Actual |
|---|---|---|
| Solver diverged | 2,849 C then failure | fixed by reordering sweeps |
| Too few solver sweeps in fitness | 232.40 C | 266.51 C |
| Random designs disconnected | minus 101% | plus 5.3% |
| Fin hub at grid centre, not chip centre | 47.1% | 8.5% |
| Control skipped over-budget layouts | 63.5% | 4.6% |
| Search never terminated | 3,611 rounds, 21,650 designs in 60 seconds | halts around round 200 to 430 |
| Radiation reused a stale temperature field | same design gave 273.1 C from cold start, 173.8 C from hot start | 0.000000 difference |
| Single precision loss | more sweeps gave a worse answer, 271.8 C drifting to 259.0 C | stable in double precision |
| Control underspent its budget | used 269 of 425 cells | 425 of 425 |

The radiation error is the most significant. Radiation depends on temperature
and temperature depends on radiation, so the coefficient must be recalculated as
the solver runs. It was computed once, using the field left by the previously
evaluated design. The same shape therefore scored 99.3 C differently depending
only on evaluation order, which meant the search was partly ranking numerical
noise. I noticed it because one mode ran continuously without improving and I
assumed it was a display problem.

### ATL skills, use these exact IB cluster names

| Category | Cluster | How applied |
|---|---|---|
| Thinking | Critical thinking | Testing whether a favourable result is real before accepting it |
| Thinking | Transfer | Applying physics from science lessons to a design problem |
| Research | Information literacy | Sourcing every constant from published engineering texts |
| Self-management | Organization | Sequencing the build so verification precedes any conclusion |
| Self-management | Reflection | Recording each correction and what caused it |

### Learner profile attributes

Inquirers, Thinkers, Principled, Reflective. Principled specifically because I
report the conditions under which my method offers no advantage.

### Limitations, state these openly

1. Two dimensional. Real heat sinks are three dimensional.
2. Airflow uses a derived channel model, not computational fluid dynamics.
3. Grid resolution is 1.5 mm.
4. Manufacturability is a soft scoring penalty, not a hard constraint.
5. **No physical heat sink was built.** Every number is computational. Two of my
   own programs agreeing to 0.0000 C rules out coding error, but does not
   demonstrate agreement with reality.

### AI declaration, must appear in the report

Generative AI tools were used to assist with debugging the simulation code and
to discuss the interpretation of results. A full log is included as an appendix.
All physical parameters and governing equations were taken from published
sources. The validation tests, the analysis of results and the conclusions are
my own.

### References

- Incropera, F. and DeWitt, D. *Fundamentals of Heat and Mass Transfer.*
- Bar-Cohen, A. and Rohsenow, W. (1984). Thermally optimum spacing of vertical,
  natural convection cooled, parallel plates. *Journal of Heat Transfer.*
- Elenbaas, W. (1942). Heat dissipation of parallel plates by free convection.
  *Physica.*
- Mouret, J.-B. and Clune, J. (2015). *Illuminating search spaces by mapping
  elites.* arXiv:1504.04909.
- Lohn, J., Hornby, G. and Linden, D. Evolved antenna for NASA Space Technology
  5. *Evolutionary Computation* 19(1).

---

## About the exemplar my teacher gave me

My teacher supplied a completed portfolio about **sustainable furniture making**
as a format guide. Use it for **structure only**. My project is entirely
different in subject, and my writing must not resemble it in content or phrasing.

**What to copy from it:** the organisation. Learning goal and product goal
stated at the very top. Sections headed by criterion. Numbered evidence items
labelled as specimens and referenced inline. A success criteria table with four
achievement bands. A final evaluation table scoring the product against each
criterion. A bibliography.

**What must be different:**

| Exemplar | Mine |
|---|---|
| Furniture making, woodworking | Thermal engineering, computational optimisation |
| Globalization and sustainability | Scientific and technical innovation |
| Family legacy, grandfathers in the timber trade | Business interest, judging work you did not do yourself |
| Physical product, two pieces of furniture | Software product, a validated simulation |
| Evaluated by comfort, aesthetics, pricing | Evaluated by accuracy, determinism, fairness of comparison |
| SMART-C goal template | My own nine success criteria |

Do not reuse its sentence patterns. It opens with "From a young age I have been
extremely passionate about..." Do not write anything resembling that, because my
connection is different and more recent. Write it in my voice, as described in
this brief.

---

## Files to attach alongside this brief

Upload these to Gemini together with this document:

| File | What it is |
|---|---|
| `REPORT.md` | Current full draft, 3,525 words. Your starting point |
| `PROCESS_JOURNAL.md` | Journal template with verified evidence and gaps I must fill |
| `APPENDIX_AI_LOG.md` | AI use log for the appendix |
| `GOAL_AND_CRITERIA.md` | The nine success criteria in full |
| `TEXTBOOK.md` | Physics explained in detail, if you need to check something |

`HANDOFF.md` contains the wider history and is optional.

---

## Suggested first message to Gemini

> I have attached a brief and my working documents. Read the brief fully. Do not
> write anything yet. Confirm you understand the rules, especially no em-dashes
> and no invented personal details, then tell me which section you think we
> should work on first and why.

## Then work section by section

Good order:

1. Criterion A, learning goal and personal connection
2. Criterion A, product goal and success criteria
3. Criterion B, the ATL skills with evidence
4. Criterion C, evaluation against the success criteria
5. Criterion C, reflection on impact
6. Appendices and bibliography

After each section, ask Gemini: *"Check this for em-dashes, for anything I
cannot prove, and for anything that sounds like it was not written by a Grade 10
student."*
