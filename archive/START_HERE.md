# Read this one first

You said the honest thing: *"I got this idea from AI so I'm just randomly doing it. It's
not even mine anymore."*

That is the real problem. Not the buttons. Let me answer it properly, then tell you
exactly what to do.

---

## 1. Should you change the idea?

**No. But you have to take ownership of it, and that is a specific set of actions, not a
feeling.**

Here is the thing nobody told you: **in the MYP Personal Project, the product is not
graded.** Nobody marks your app. Three things are marked, out of 8 each:

| Criterion | Marks | What is actually assessed |
|---|---|---|
| A, Planning | 8 | Your goal, your success criteria, your plan |
| B, Applying skills | 8 | How you used skills, **with evidence** |
| C, Reflecting | 8 | Impact on you, and evaluating the product against your criteria |

Twenty four marks, all of them awarded for **your report and your evidence**. The app is
just the thing that generated the evidence.

This is why you should not start over. You already have the rarest thing a Grade 10
project can have: **a documented moment where you proved your own best result was
wrong.** Nobody can hand you that. You have to have lived it.

---

## 2. "It's not mine, AI did it"

Let us be precise about who did what, because the honest answer is better than you think.

**What the AI did:** typed most of the syntax. Suggested the starting topic.

**What you did, and can prove:**

- **Rejected three ideas** before this one. There is a record of you saying the dark
  patterns audit was boring and the misinformation game was not what you wanted. That is
  a design decision.
- **Caught the app being incomprehensible.** You said repeatedly that you did not
  understand it, and each time the interface was rebuilt. The current version exists
  because you refused to accept the previous four.
- **Found the real limitation.** You said: *"there are so many presets and so many things
  already set, it does not let the algorithm perform to its fullest."* That question was
  tested, and it produced the finding the whole project now rests on: the chip was always
  in the centre, which was quietly handing the human design the one layout it is best at.
  Moving it to the edge changed the result from 7.8% to 47.1%.
- **Killed the em dashes, the generic dashboard, the four-step wizard.** Every version of
  this interface that got thrown away was thrown away because you pushed back.

**That last one is not a small thing.** In a real engineering team, the person who says
"this result looks too good, did you check the assumption" is doing the most valuable
job in the room. You did that, and you were right.

### The honest sentence for your report

> I did not write most of the code. I used an AI assistant as a typist and a tutor. What
> I did was choose the problem, decide what counted as a good design, notice when results
> looked too good, and insist on testing my own assumptions. The most important finding
> in this project came from me questioning a setting I had accepted without thinking.

Say that out loud to your supervisor. It is true, it is defensible, and it is far more
impressive than pretending you hand wrote a physics solver.

---

## 3. What you are actually presenting

Not "I made an app." That is the weak version.

**The strong version:**

> I tested whether a computer, searching by trial and error, could design a better heat
> sink than a human. It could, by 7.8%. Then I realised my result depended on a physics
> assumption I knew was false, so I built a better model specifically to attack my own
> work. My result collapsed to minus 6.6%. I rebuilt it honestly and got a smaller, real
> 7.7%. Then someone challenged me on how much I had fixed in advance, and testing that
> revealed the actual finding: the computer only wins big when the human template does
> not fit the problem. Moving the chip to the edge of the board took the gap from 7.8% to
> 47.1%.

That is a story with a beginning, a reversal, and a conclusion. Read it again and notice
that **every single turn in it came from someone doubting the previous result.**

### Your one sentence conclusion

> A search does not beat human designers at problems humans already have a good template
> for. It wins when the template does not fit.

---

## 4. The three things to do next, in order

### Step 1, today, thirty minutes
Open the tool. Do these five things and write down what you see:

1. Set chip to **Centre**, press Evolve, wait for it to finish. Note the gap.
2. Set chip to **At the edge**, press Evolve. Note the much bigger gap.
3. Switch **Air rule** to "Ignore trapped air" and evolve again. Watch it build a blob.
4. Switch back to "Trapped air counts". Watch it grow arms instead.
5. Set material to **Thick aluminium, no fan** and evolve. Watch it barely win.

If you can explain to a friend *why* each of those five happened, you understand this
project. Everything else is detail.

### Step 2, this week
Tell your supervisor the story from section 3, out loud, in your own words. Not the
technical detail. The story. Then show them the tool.

### Step 3, before you write
Read `EXPLAINED.md` once, slowly. It has the physics, the Python, and the workflow. You
do not need to memorise it. You need to be able to find any answer in it when asked.

---

## 5. What the Python actually does, in one table

Two programs exist. **Python is the laboratory, the website is the exhibit.**

| File | What it does | Why it exists |
|---|---|---|
| `physics.py` | Simulates heat spreading through metal | The engine everything else uses |
| `validate.py` | Checks the simulator against a textbook equation | So results can be trusted |
| `evolve.py` | The breeding algorithm and five scoring functions | The search itself |
| `cheat_log.py` | Deliberately runs the broken scoring functions | Records how the search exploited each one |
| `benchmark.py` | Human design versus grown design, ten times | Proves the result is not luck |
| `regime.py` | Sweeps seven materials | Found when shape matters |
| `airflow_test.py` | Attacks the project's own best result | **The most important script** |
| `figures.py` | Makes the charts | Report images |

The workflow is:

```
1. Write the physics                       physics.py
2. Prove it matches the textbook           validate.py       <- gate
3. Build the search on top                 evolve.py
4. Break the scoring on purpose            cheat_log.py
5. Run a fair fight, ten times             benchmark.py
6. Find where it matters                   regime.py
7. Attack your own conclusion              airflow_test.py   <- the turn
8. Draw the charts                         figures.py
```

Each script writes a CSV next to itself. Those CSV files are your evidence.

---

## 6. The website, three pages

| Page | Purpose | Use it for |
|---|---|---|
| `home.html` | The story, start to finish | Send this link to anyone |
| `index.html` | The interactive tool | Live demo in your presentation |
| `findings.html` | Every number and every bug | Your report appendix |

Open `home.html` first. To put it online free, drag the `finch` folder onto
[app.netlify.com/drop](https://app.netlify.com/drop) and you get a link in thirty
seconds.

### The controls that confused you, renamed

| Was called | Now called | What it does |
|---|---|---|
| Edit the chip | **Draw on the board** | Pick a pen, drag on the right hand picture |
| Add chip | **Add heat** | Paints another hot spot |
| Block | **No go zone** | Marks an area metal cannot use, like a screw hole |
| Clear edits | **Undo my drawing** | Removes everything you drew |

They were never broken. I tested every button and they all work. The names were just
meaningless, which is worse.

---

## 7. If you still want to change the idea

Then change it. But know what you would be giving up:

- A validated physics simulator, matching theory to 0.000%
- Three documented bugs, each with a lesson
- Four recorded cases of the algorithm exploiting your rules
- A falsification test that broke your own headline
- A genuine finding about when automated design is worth doing
- Roughly forty hours of process journal material

A new idea starts at zero, and you are in your first year of IB with limited time.

**My honest recommendation:** keep it, and spend your next session doing Step 1 above.
Twenty minutes of pressing buttons and understanding what happens will do more for your
confidence than another rebuild.

The project is good. You just have not been shown it in a way that made sense yet, and
that was my failure, not yours.
