# Speaker notes

Open `presentation/index.html`. Press **f** for fullscreen, arrow keys to move.
15 slides, about five to six minutes.

Speak formally. Do not read the slides aloud; they carry the headline, you
supply the explanation.

---

**1. FINCH**
> Good morning. My project is FINCH. It is about making cooling in electronic
> devices more efficient, specifically for devices that now use several
> processors instead of one.

**2. The opportunity**
Let them look before speaking.
> These two designs contain an identical amount of metal. The one on the left is
> the design used in almost every device today. The one on the right was
> produced by my optimiser. It runs one hundred and twenty degrees cooler. Notice
> how much of the left design is dark, which means that metal never becomes hot
> and therefore does no work.

**3. The problem**
> A heat sink is the finned metal block that moves heat away from a processor.
> Its shape has barely changed in a century: fins radiating from a central hub.
> That shape carries an assumption, which is that there is one processor and it
> sits in the middle. Modern phones and laptops now place several processors in
> a single package, so that assumption no longer holds.

**4. Why it matters**
> When cooling is inefficient there are three consequences. Devices run hotter,
> so processors deliberately slow themselves down. Manufacturers pay for metal
> that carries no heat. And in a phone or a laptop, every gram counts. The
> important point is that a better shape costs nothing extra to produce. It is
> the same metal, arranged differently.

**5. Global context**
> My global context is scientific and technical innovation, exploring systems,
> models and methods. The question I am asking is how we make better use of a
> resource we have already decided to spend. The amount of metal is fixed. The
> only variable is where it goes.

**6. The approach**
> Rather than drawing a design, I let it evolve. The program generates
> twenty-four random shapes, simulates heating each one, keeps the coolest,
> then combines and varies them. That repeats several hundred times. This is
> evolutionary optimisation, not machine learning. Nothing is trained, and the
> program is given no prior knowledge of heat sink design.

**7. Learning goal**
> My learning goal is to understand how an engineering design is tested and
> proven, not simply built. That means learning to model a physical system,
> to establish that a simulation can be trusted, and to judge a design against a
> fair control rather than against my own expectations.

**8. Product goal**
> My product is a design tool that produces an optimised cooling layout for a
> given processor arrangement. The user specifies where the processors sit and
> which material is used, and the tool returns a geometry along with a
> like-for-like comparison against the conventional design.

**9. Success criteria**
> These are the five criteria I will judge the product against. It must be
> physically accurate, reliable, comparable on fair terms, accessible in any
> browser without installation, and verifiable by someone else.

**10. Build plan**
Walk the six steps briefly. Emphasise step three.
> Step three matters most. I verify the simulation against known results before
> trusting any output from it, because a simulation that produces plausible
> numbers is not the same as one that produces correct numbers.

**11. ATL skills**
> The MYP defines five ATL categories and ten clusters. Five are directly
> relevant here. Critical thinking, which in this project means testing whether
> a favourable result is real before accepting it. Transfer, applying physics
> from my science lessons to a design problem. Information literacy, sourcing
> every constant from published engineering texts and citing them properly.
> Organization, sequencing the build so that verification comes before any
> conclusion. And reflection, recording each correction and what caused it in my
> process journal.

**12. Learner profile**
> Four learner profile attributes apply. Inquirer, because the project begins by
> questioning a design that has gone unchallenged for a century. Thinker,
> because the design must be judged against a fair control rather than against
> my own expectations. Principled, because I will report the conditions under
> which my method offers no advantage, not only the ones where it succeeds. And
> reflective, because I will review each result and revise the method where it
> proves unsound.

**13. The market**
> This is not a hypothetical business. Thermal simulation software for
> electronics was a two point three billion dollar market in 2025 and is
> projected to reach four point three billion by 2032, growing at nine percent a
> year. The named driver of that growth is chiplet packaging, which is exactly
> the problem this project addresses. Ansys, Cadence and Siemens already
> compete here, which tells us the problem is real and that companies pay to
> solve it.

**14. Personal connection**
> I want to work in business and product development, and this is a commercial
> problem before it is a technical one. The improvement costs nothing to
> manufacture, because it is the same material positioned differently. That
> makes it the kind of efficiency gain a manufacturer could adopt immediately,
> and a tool like this could be developed further and licensed to electronics
> manufacturers designing multi-processor devices.

**15. Thank you**
> Thank you. I am happy to take any questions.

---

## Optional live demonstration

After slide 10. Second browser tab.
Processor layout: **Two chips, opposite corners.** Material: **Thin steel,
strong fan.** Press Evolve.

It takes about eighty seconds, so continue speaking while it runs. Screenshot
the finished result beforehand as a backup.

---

## Anticipated questions

**Is this artificial intelligence?**
> No. Nothing is trained and there is no training data. It generates random
> shapes, keeps the coolest, and repeats. It is evolutionary optimisation.

**Could these shapes actually be manufactured?**
> The optimiser penalises structures that are too thin to produce. Adding
> hard manufacturing constraints is listed in my future scope.

**Why does the conventional design ever win?**
> When heat spreads further than the block is wide, it reaches all the metal
> regardless of arrangement, so shape has little effect.

**How do you know the simulation is right?**
> It is checked against the standard textbook equation, and I built the model
> twice independently to confirm the two agree.

---

## Before class

- [ ] Click through all fifteen slides once
- [ ] Press **f** and confirm fullscreen works
- [ ] Screenshot the two-processor result as a backup
- [ ] Rehearse slides 3, 4, 13 and 14 aloud. Those carry the argument
- [ ] Time it. Target five minutes
