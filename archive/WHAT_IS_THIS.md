# Plain answers to what you asked

You asked four things. Here they are, straight.

---

## 1. "Are you building an AI? Is this an AI being trained?"

**No. Nothing here is trained. There is no neural network, no model, no weights, no training data.**

This matters, because it is the single most misunderstood thing about the project, and it is also
the interesting part.

When people say "AI designed this rocket engine", they usually picture something like ChatGPT.
That is wrong. ChatGPT is a *language model*: it learned patterns from text and produces the most
likely continuation. It can only give you variations on things it has already seen. Ask it for a
heat sink and you get a description of a normal heat sink.

FINCH is a completely different kind of thing, called a **search algorithm** (specifically a
genetic algorithm). It knows nothing. It has learned nothing. It cannot be trained.

What it does is closer to **guess and check, half a million times, keeping whatever works**:

```
1. Make 24 random blobs of metal.        <- pure noise, all terrible
2. Calculate the temperature of each.    <- real physics, no guessing
3. Throw away the 20 worst.
4. Breed and randomly tweak the 4 best.
5. Go back to step 1 with the children.
```

Run that a few hundred times and a shape appears that nobody drew. Not because anything got
smarter, but because the bad ones kept getting deleted.

Think of it as **breeding dogs, not teaching a student.** No individual dog learns anything. You
just keep the puppies you like and repeat for generations.

> This is exactly how NASA built the ST5 antenna that flew in space in 2006. Not a neural network.
> A search loop with a physics simulator attached, running for thousands of generations.

**Where a real AI did get used:** I used one to help write the code. That is a tool, like a
calculator. It is not part of what the app does.

---

## 2. "Is the human design a baseline comparison?"

**Yes. You have this exactly right.**

The left panel is the control group. It is straight radial fins, the shape used in basically every
LED bulb and phone charger, because it is cheap to extrude.

One detail worth knowing: I do not use a *random* fin design. The app tests **18 different fin
layouts** (4, 6, 8, 10, 12, 16 fins, each at 1, 2, or 3 cells thick) and keeps whichever performs
best. So evolution is competing against the *best* conventional design, not a weak one.

Both sides also get **exactly the same amount of metal.** Otherwise winning would be meaningless.

---

## 3. "The evolved version gets better until it beats the human design. Is that what I show?"

**Half right, and the half you have wrong is the actual finding.**

Yes: the right panel starts as random noise and improves every generation. The curve drops fast at
first, then flattens as it runs out of improvements.

But **it does not always win.** And that is not a bug. That is the result.

Two things decide whether it wins:

**(a) The physical regime, measured by L·m.**

If heat can easily reach every part of the sink, then the whole thing is nearly one temperature and
the shape barely matters. There is almost nothing to win, so evolution gains 1 to 2 percent and
stops. If heat *cannot* reach the edges, shape decides everything, and evolution can gain over 20
percent.

**(b) Whether the physics model is honest.**

This is the big one, and it is section 4.

So what you should show is not "the computer beat the human." It is:

> **"An evolutionary search can beat human intuition, but only under specific physical conditions,
> and only if your simulation is honest. I found the parameter that predicts when, and I caught my
> own result being wrong."**

That is a much stronger thing to present, and it is true.

---

## 4. "The physics models: one has air nearby and one has no air?"

Close, but let me sharpen it, because both models are about the *same* question.

Every bit of metal sheds heat into the air touching it. The question is: **does that work equally
well everywhere?**

**Model A: Constant h.** Assumes yes. Every cell of metal dumps heat at the same rate no matter
where it sits. This is the standard textbook simplification.

It is convenient, and it is **wrong.** Metal buried in the middle of a solid lump has hardly any
moving air around it. The air there is trapped and stagnant.

**Model B: Airflow occlusion.** Assumes no. Each cell looks at how much open air is nearby. Metal
out on an exposed arm keeps 100 percent of its cooling. Metal buried deep inside keeps only 15
percent.

### Why this is the whole project

Under **Model A**, evolution produces a **dense compact blob** and reports a **24.5 percent win**.
Packing metal tightly is free under that model, so it packs.

I wrote in my notes that this was probably wrong. So I built Model B to attack my own result.

Under **Model B**, that same blob scores **minus 6.5 percent.** It suffocates. The win was an
artifact of the bad assumption.

And when I let evolution run *with* Model B, it stopped making blobs and started growing arms out
into open air. **It independently reinvented the fin**, then arranged it better, for a real gain of
about 7.7 percent.

So the honest headline is not the big number. It is:

> **I got an impressive result, suspected it was fake, built a better test, proved it was fake, and
> then got a smaller result that survives.**

That is what science actually looks like, and almost no school project shows it.

---

## The one-paragraph version

> FINCH is not an AI. It is a search algorithm: it generates random heat sink shapes, scores them
> with a real physics simulator, keeps the best, breeds them, and repeats hundreds of times a
> second until a good shape emerges that nobody designed. I compare it against the best
> conventional finned design using identical metal. It wins in some physical regimes and loses in
> others, and I can predict which. Most importantly, I showed that its biggest apparent win
> vanished when I replaced a convenient but false assumption about airflow with a more honest one.

---

## If someone asks you a hard question

**"Did you write the code?"**
I directed it. I chose the physics, wrote the fitness function, designed the experiments, and found
and fixed the bugs. An AI assistant typed a lot of the syntax. I can explain every number the app
produces and why.

**"How do you know the simulation is right?"**
I validated it against the analytical fin equation, which has been in textbooks for a century. It
matches to 0.000 percent, and the error shrinks by exactly a factor of 4 each time I halve the cell
size, which is precisely what the mathematics predicts. I also wrote the solver twice, in Python
and in JavaScript, independently. They agree to 0.0001 degrees.

**"Is this actually useful?"**
Not yet. It is 2D, it ignores radiation, and the airflow model is a crude geometric proxy rather
than real fluid dynamics. Nothing has been physically built. What it demonstrates is a method, and
an honest account of how a modelling assumption can manufacture a result that is not real.

**"What surprised you?"**
That my best result was wrong, and that the algorithm, when given better physics, reinvented the
fin on its own. Human engineers were not being unimaginative. They were solving the real problem,
and my first model was not.
