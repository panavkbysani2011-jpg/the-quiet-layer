# What this thing is

Forget everything I wrote before. Here it is properly.

---

## 1. The real world thing

Open up an LED bulb or a phone charger. There is a little chip inside that gets hot.
Bolted to it is a lump of metal with fins sticking out.

That lump is a **heat sink**. Its only job is to take heat out of the tiny hot chip
and dump it into the air, fast enough that the chip does not cook itself.

**Everyone makes them the same shape: straight fins sticking out like a star.**

Not because someone proved that is the best shape. Because it is the cheapest to
manufacture. You squeeze hot aluminium through a shaped hole and straight fins come
out the other end. Curvy or branching shapes cost far more to make.

So nobody really checked whether straight fins are actually any good.

---

## 2. What I built

A program that **grows** heat sink shapes instead of drawing them, then puts its shape
head to head against the human one.

Here is the entire method:

```
1. Make 24 random blobs of metal.        (all rubbish)
2. Work out how hot each one gets.       (real physics)
3. Throw away the 20 worst.
4. Make 24 new ones by mixing and
   randomly tweaking the 4 survivors.
5. Go back to step 1.
```

Do that a few hundred times per second and a shape appears that nobody designed.

**Nothing is learning.** It is not getting smarter. Bad shapes just keep getting
deleted, so what is left keeps getting better. It is **breeding, not teaching.** Like
breeding dogs: no individual dog learns anything, you just keep the puppies you like
and repeat for generations.

### So it is not an AI?

Correct. **No neural network. No training. No training data.** This confuses people
because "AI designed this" usually means something like ChatGPT, which learned patterns
from text.

This is different. It is a **search**. It knows nothing about heat sinks and never
learns anything about them. It just tries huge numbers of options and keeps whatever
scores well.

NASA did exactly this in 2006 for a satellite antenna. The evolved design looked like a
bent paperclip, beat the one their professional contractor designed, and flew in space.
The engineer said: *"No human would build an antenna as crazy as this."*

---

## 3. How to use the app

It is **one screen**. Two heat sinks side by side, controls down the right.

Press **Evolve**. The right panel starts as random junk and reorganises itself live.
Watch its number fall and the graph drop below the red line. When it stops improving
it says so and stops itself.

The teal glow and **COOLER** badge show which side is currently winning.

The controls on the right, top to bottom:

- **Air rule.** The most important switch. Explained in section 5.
- **Material.** What the metal is and how much air is blowing. Explained in section 6.
- **Amount of metal.** How much metal each side gets. Both sides always get the same.
- **Breeding.** How wild the random changes are, and how many shapes compete per round.
- **Edit the chip.** Draw extra hot spots or blocked areas on the right panel.

Every card has a **?** that opens the full explanation.

## 4. How to read the screen

There are only four things to read.

**The big number** on each panel is the peak temperature: the hottest point in that
design. Lower is better. That is what actually kills a chip.

**The colours.** Dark blue is cold, red is hot. Both panels always use the same scale
so comparing them by eye is fair.

**"44% wasted"** means 44% of that metal is sitting at nearly room temperature, so heat
never got there. It is doing nothing. **This is the single most useful number in the
app.** Straight fins usually waste around 40%. The evolved shape usually wastes 0%.

**The graph** shows the computer's temperature falling round by round. The dashed red
line is the human design. When the teal curve drops below the red line, the computer
has won.

The curve going flat is **not a bug**. About 95% of the improvement happens in the
first 50 rounds. After that it has basically finished.

---

## 5. The twist, which is the actual project

Step 3 is the whole reason this project is worth anything.

### What I did wrong on purpose

To calculate temperatures I had to assume something about how metal loses heat to air.
I used the standard textbook assumption: **every bit of metal cools equally well.**

That is **false**, and I knew it. A lump of metal buried in the middle of a thick blob
has hardly any moving air around it. The air in there is trapped and still. Trapped air
does not cool anything.

Real fins work precisely **because** air can get to both sides of them.

### What happened

With the false assumption, the computer built a **fat blob** and claimed it beat the
human design by **24.5%**. Packing metal tightly is free if you pretend buried metal
still cools.

So I built a second, more honest model that knows trapped air does not cool. I did this
specifically to attack my own result.

Judged honestly, that same fat blob is **6.6% worse** than plain straight fins. It
suffocates in its own trapped air. **My impressive result was fake.**

Then I let the computer evolve again, this time knowing about trapped air. It stopped
making blobs. It grew **arms reaching out into open space.**

It reinvented the fin. On its own. From random noise.

Then it arranged those arms slightly better than the standard star pattern, for a real,
honest **7.7%** improvement.

### Why that is the good ending

Straight fins were never a stupid design. Human engineers were solving the real
problem. **My first model was the thing that was wrong.**

The honest summary of this whole project is one sentence:

> I got an impressive result, suspected it was fake, built a better test, proved it was
> fake, and then got a smaller result that survives.

That is what actual science looks like, and it is far more interesting than "computer
beats human."

---

## 6. What the materials actually are

The dropdown changes three real things at once: **what the metal is**, **how thick it
is**, and **how hard the fan is blowing**.

Those three combine into one thing that matters: **how far heat can travel through the
metal before it leaks away into the air.** The app shows this in millimetres.

The heat sink is about **33 mm across**. Compare that to the travel distance:

| Setting | Heat travels | What that means | Computer wins by |
|---|---|---|---|
| Thick aluminium, no fan | **101 mm** | Three times wider than the sink. Heat reaches everywhere easily, so the whole thing is nearly one temperature. | 1.7% |
| Thick aluminium, fan | **41 mm** | Still further than the sink is wide. | 5.2% |
| Thin aluminium, fan | **23 mm** | Less than the sink is wide. Outer parts start going cold. | 12.7% |
| Thick steel, fan | **14 mm** | Much of the metal is now out of reach. | 20.2% |
| Thin steel, strong fan | **8 mm** | Only a quarter of the way across. Most metal is unreachable. | 24.5% |

Why each thing matters:

- **Aluminium vs steel.** Aluminium carries heat about **four times better** than steel.
- **Thick vs thin.** Thicker metal is a wider pipe for heat, so it carries more.
- **Fan strength.** A stronger fan strips heat off the surface faster. That sounds
  purely good, but it also means heat gets pulled away **before it can travel far**,
  which shortens the reach.

**The pattern:** when heat reaches everywhere easily there is almost nothing to win by
rearranging metal, because it is all at the same temperature anyway. When heat barely
travels, most of the metal is dead weight unless you place it carefully, so shape
decides everything.

That is what the little coloured meter under the dropdown shows. Left means an easy
problem. Right means shape matters enormously.

Try it: pick **Thick aluminium, no fan** and evolve. Barely any improvement. Then pick
**Thin steel, strong fan** and evolve again. Big improvement. Same program.

## 6b. The constraint that was actually holding it back

Fair criticism: after a while the results stop feeling random, because so much is
fixed in advance. I went through every hard-coded choice and tested the suspicious ones.

**Thirteen things are pinned down.** Some are real physics (the metal has to be one
connected piece touching the chip). Most are my choices: grid size, population size,
how much the shapes mutate, the manufacturability penalty, and so on.

I tested two of them properly.

**Forcing it to use all the metal.** I suspected this was limiting, since under the
honest air rule burying metal actively hurts. So I let it use as little as 40% of the
budget. It chose to use **100% anyway**, and got slightly worse results when free
(185.8 vs 182.9 degrees). That constraint was not the problem.

**Always putting the chip dead centre.** This one was the real cage.

| Chip layout | Human fins | Grown | Computer wins by |
|---|---|---|---|
| One chip, centre | 195.4 C | 182.8 C | 7.8% |
| One chip, off centre | 311.7 C | 287.3 C | 8.8% |
| Two chips, corners | 214.8 C | 211.3 C | 2.0% |
| **One chip, at the edge** | **310.7 C** | **179.3 C** | **47.1%** |

Measured across five runs at the edge, varying by only 1.4 points, so it is solid.

**Why.** Radial fins quietly assume the heat is in the middle. That assumption is baked
into the shape. Put the chip against a wall and half the fins point into empty space
away from the heat, wasting 77% of their metal. The computer has no template to break,
so it just restructures.

**What this means, and it is the honest headline of the whole project:**

> A search does not beat human designers at problems humans already have a good template
> for. It wins when the template does not fit.

The centre case, where I got a modest 7.8%, was me unknowingly handing the human design
the one layout it is best at. The app now lets you move the chip, so you can see both.

## 7. What the Python is for

Two separate programs exist:

| | Python (`sim/` folder) | The web app (`finch/index.html`) |
|---|---|---|
| Who runs it | Me, on my machine | Anyone, in a browser |
| What it is for | Experiments, checking, producing charts | Showing people, live |
| Output | Numbers in CSV files, graph images | The interactive thing |

**Python is the laboratory. The web app is the exhibit.**

The Python did the careful work: proving the physics is right, running experiments
across seven materials, running each one ten times to prove it was not luck, and doing
the falsification test that broke my own result.

Here is the part worth knowing: **I wrote the physics twice, in two different
languages, on purpose.** If I had just translated the Python into JavaScript, both
copies would contain the same mistakes and agreement would prove nothing.

Because they were written independently, the fact that they agree to **0.0001 °C** is
real evidence that both are correct.

---

## 8. How do I know the physics is not made up

There is a formula in heat transfer textbooks called the **fin equation**, worked out
long before I was born. It tells you exactly how temperature falls along a simple
straight fin.

Before claiming anything, I made my simulator solve that exact problem and compared it
to the textbook answer.

**It matches to 0.000%.**

Better than that: when I halve the size of the grid squares, the error drops by exactly
a factor of four every time. That is precisely what the mathematics says should happen.
It is not just "close", it is wrong in exactly the pattern theory predicts.

| Grid squares | Error |
|---|---|
| 10 | 0.0751% |
| 20 | 0.0189% |
| 40 | 0.0047% |
| 80 | 0.0012% |
| 160 | 0.0003% |
| 320 | 0.0001% |

Each row is a quarter of the one above it.

---

## 9. If someone asks you a hard question

**"Is this an AI?"**
No. Nothing is trained, there is no neural network and no training data. It is a search
algorithm plus a physics simulator. It tries millions of options and keeps what scores
well.

**"Did you write the code?"**
I directed it. I chose the physics, decided how designs get scored, designed the
experiments, and found and fixed the bugs. An AI assistant typed a lot of the syntax. I
can explain every number it produces and why.

**"How do you know it works?"**
It reproduces a century old textbook equation to 0.000%, and I wrote the solver twice
in two languages independently. They agree to 0.0001 °C.

**"What is the point?"**
Two things. First, a rule for predicting when this kind of automated design is worth
doing and when it is a waste of time. Second, a demonstration of how a convenient
modelling assumption can manufacture a result that is not real.

**"Is it actually useful?"**
Not yet. It is 2D, it ignores heat radiation, and the trapped-air model is a rough
geometric estimate rather than proper airflow simulation. Nothing has been physically
built and measured. It demonstrates a method, honestly.

**"What surprised you?"**
That my best result was wrong. And that once the physics was honest, the computer
reinvented the fin by itself.

---

## 10. The numbers, if you need them

| Thing | Number |
|---|---|
| Simulator vs textbook equation | **0.000% error** |
| Python vs JavaScript agreement | **0.0001 °C** |
| Human design (thin steel, fan) | 192.1 °C, **44% of metal wasted** |
| Evolved design, same metal | about 173 °C, **0% wasted** |
| Best gain, dishonest model | +24.5% |
| Same design, judged honestly | **minus 6.6%** |
| Gain with honest model from the start | **+7.7%** |
| Gain on thick aluminium | +1.7% (nothing to win) |
| Gain on thin steel | +24.5% (everything to win) |

---

## 11. Every file

| File | What it is |
|---|---|
| `finch/index.html` | **The app.** Open it in any browser. Nothing to install. |
| `READ_ME_FIRST.md` | This document. |
| `sim/physics.py` | The heat simulator. |
| `sim/validate.py` | Proves the simulator matches the textbook. |
| `sim/evolve.py` | The breeding algorithm. |
| `sim/airflow_test.py` | The test that broke my own result. |
| `sim/regime.py` | The experiment across seven materials. |
| `sim/*.csv` | All the raw numbers. |
| `figures/` | Charts for a report. |

To put the app online free: drag the `finch` folder onto
[app.netlify.com/drop](https://app.netlify.com/drop). You get a link in about 30
seconds, no account needed.
