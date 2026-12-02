# Start here

You asked the same question four times. Each time I answered with another
document. There are now thirteen of them, about 30,000 words. That is roughly a
short novel, and it is not help, it is a pile.

So this page is the whole thing in one place. Nothing new. Just the answer,
short.

---

## Your question: does the framing work?

**Yes. It is finished.** It is written into `REPORT.md`, which is 3,830 words and
ready to edit into your own voice. You do not need more framing advice.

The framing, in one sentence:

> **There is no single best heat sink shape. There is only the best shape for a
> particular thermal regime.**

That is why the project is called FINCH. Darwin's finches diversified into
eighteen species with different beaks because each island offered different
food. There is no best beak, only the best beak for an island. Your project runs
one evolutionary process under different thermal conditions and measures what
emerges.

Three sentences that carry the whole report:

1. **The claim.** Radial fins encode an assumption nobody writes down, that heat
   comes from the centre. This project measures what that assumption costs when
   it is wrong.
2. **The evidence.** With one chip the conventional design is near optimal, 9 to
   18 percent behind. With two or three chips it loses by 21 to 48 percent and
   leaves up to 63 percent of its metal thermally inert.
3. **The control.** In still air the conventional design wins to within 2
   percent, because heat reaches everywhere regardless of shape. A method that
   improved everything would be suspicious.

Done. That is the framing.

---

## Your question: can you fake the passion?

You do not need to, and you should not, because it reads as fake and it is the
only part of this you could actually be caught on.

Use this instead. Both halves are literally true:

> Chemistry taught me that geometry controls rate. Biology taught me that there
> is no single best form, only the best form for a set of conditions. This
> project applies the second idea to a problem governed by the first.

Fourier's law of heat conduction and Fick's law of diffusion are the same
equation with renamed symbols. Adaptive radiation is IB Biology. Neither link is
decorative.

And add the honest line, which is stronger than any invented passion:

> I have not decided my subject choices. I chose a project between chemistry,
> physics and economics to find out whether I enjoy quantitative technical work
> before I have to commit.

---

## What actually remains

Four things. Nothing else matters.

**1. Deploy the fixed code.**
Give `INSTRUCTIONS_FOR_OTHER_AI.md` and `deploy/tool.html` to your other coding
tool. Your live site still shows the two chip case as a 2 percent improvement
instead of 47 percent, and it currently contradicts your own findings page.

**2. Book the coordinator meeting.**
The IB permits AI use if declared; hiding it is the violation. Opening line:
*"I used AI tools for debugging the simulation code. I know the IB allows this
if declared, and I want to declare it properly. I am happy to be quizzed on any
of it."* Details in `COORDINATOR_MEETING.md`.

**3. Twenty minutes with the tool.**
Set it to two chips, steel 0.3 mm, press Evolve, watch. Write down what you see,
by hand, with the date. That observation is unambiguously yours and it is the
seed of your process journal. Prompts are in `PROCESS_JOURNAL.md`, Entry 7.

**4. Rewrite `REPORT.md` in your own words.**
Read a section, close the file, write that section yourself. It will be worse
prose and worth far more marks, because Criterion C is marked on reflection and
nobody can reflect for you. Short sentences score the same as long ones.

---

## The thirteen files, ranked

**Use these four:**

| File | What it is for |
|---|---|
| `REPORT.md` | The report. Rewrite in your voice. 3,830 words, cap is usually 3,500. |
| `PROCESS_JOURNAL.md` | Journal template. Verified entries plus prompts you fill in. |
| `COORDINATOR_MEETING.md` | What to say in the meeting. |
| `INSTRUCTIONS_FOR_OTHER_AI.md` | Deployment. Hand to your coding tool. |

**Reference when needed:**

| File | What it is for |
|---|---|
| `TEXTBOOK.md` | Learn the physics. Chapter 16 is the oral quiz practice. |
| `FRAMING.md` | Why the framing is what it is. Already applied to the report. |
| `GOAL_AND_CRITERIA.md` | Success criteria, and the six things to know cold. |
| `ASSESSMENT.md` | Predicted marks and where they come from. |

**Ignore unless you need them:** `DEPLOY.md`, `FILES.md`, `GIT.md`, `NEXT.md`,
`README.md`. These are older setup notes, superseded.

---

## The honest answer to "does this project work"

**The technical side is well above the level.** Four independent validations,
0.0003 percent against the analytical solution, grid convergence at the
theoretically correct rate, two languages agreeing to 0.0000 °C, nine documented
bugs with before and after numbers. Most Personal Projects contain no validation
at all.

**The finding is real.** Multi source geometry, consistent across materials,
with a clear mechanism and a plausible link to where processors are going.

**The gap is not framing any more.** It is that the report is still in my words
rather than yours, and that you have not yet sat with the tool yourself.

Both are fixed by you, this week, and neither takes long.

Stop reading documents. Do item 3.
