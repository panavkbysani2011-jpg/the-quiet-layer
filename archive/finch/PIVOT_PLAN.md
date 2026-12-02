# New project: The Influence Gap

You are switching topic. This document is the whole plan, and there is a working
prototype at `quiz/index.html` you can open right now.

---

## The honest risk assessment first

You said several weeks, supervisor not yet told, FINCH binned. That is workable
but three things must happen this week or it fails.

| Risk | Severity | Fix |
|---|---|---|
| Supervisor has not approved a late topic change | **High** | Email them today. Draft below |
| Research with human participants may need ethics approval | **High** | Ask your supervisor in the same email |
| No process journal for the new topic | Medium | Start it the day you decide |
| You throw away genuinely strong FINCH work | Medium | Keep the files. Do not delete anything |

**Do not delete the FINCH files.** If the supervisor says no, you need to be
able to go back. Everything stays in the workspace.

---

## The project

### The idea in one sentence

> Almost everyone believes advertising works on other people but not on
> themselves. This project measures that gap and shows people their own.

### Why it is a good project

It has something FINCH never had: **real human data you collected yourself.**
That is far easier to defend in a viva than a simulation, and it is genuinely
your own work.

It also has a real research base. The phenomenon is called the **third person
effect**, first described by W. Phillips Davison in 1983, and it is one of the
most replicated findings in media research. People consistently believe
persuasive messages affect others more than themselves.

The irony is the interesting part. Believing you are immune makes you stop
looking, which makes you more vulnerable, not less.

### Learning goal

> To learn how psychological research is actually done: how to design a study
> that measures something real, how to avoid leading people to the answer I
> want, and how to interpret data honestly when it does not say what I expected.

### Product goal

> An interactive online quiz that presents real business persuasion techniques
> as everyday scenarios, measures the gap between how influenced people think
> they are and how influenced they actually were, and shows them the result.

### Global context

**Identities and relationships**, exploring how we perceive ourselves against
how we actually behave.

Alternative if you prefer: **Scientific and technical innovation**, exploring
the impact of technology and media on communities. Pick one, do not mention
both.

### The personal connection

You want to go into business and entrepreneurship. This is the honest version:

> I want to work in business, and marketing is a large part of that. I wanted to
> know whether the techniques businesses use actually work, or whether people
> see through them. What I found is that people believe they see through them
> while still being influenced, and that gap is the most useful thing I learned
> about how marketing really functions.

That is defensible and it is true. Do not embellish it.

---

## The product, already prototyped

Open `quiz/index.html` in a browser. It works now.

**Six scenarios**, each one a documented technique:

| Scenario | Technique | Research behind it |
|---|---|---|
| Magazine subscription | Decoy effect | Ariely, MIT. 84 percent chose the target with a decoy present, 32 percent without |
| $39 against $40 | Left digit effect | Anderson and Simester. Also a 2022 PLOS ONE failure to replicate, which you should mention |
| 90% fat free against 10% fat | Framing | Tversky and Kahneman |
| Crossed out price | Anchoring | Reported 30 percent lift in perceived value |
| Only 2 rooms left | Scarcity, loss aversion | Kahneman and Tversky, prospect theory |
| $1.60 a day against $49 a month | Per day framing | Reported 15 to 40 percent participation lift |

**Then two sliders:** how much did this influence you, and how much would it
influence the average person. The difference between those two numbers is the
influence gap.

**Then the reveal:** it tells them what each question was testing, whether they
took the bait, and shows their gap.

**Data collection:** each participant gets a one line code to send you. Press
`d` on the results page to download every response stored on that device as a
CSV.

### What makes it more than a buzzfeed quiz

It measures two things and compares them. Self report against actual behaviour.
That is a real experimental design, and it is why the result is interesting
rather than just entertaining.

---

## Success criteria

Nine, each with a justification, because your school's cheat sheet says criteria
must be justified.

| # | Criterion | Why this criterion | How measured |
|---|---|---|---|
| 1 | Every scenario is based on a published, cited technique | Without this it is opinion, not research | Five or more academic or industry sources cited |
| 2 | Questions do not lead the participant | A leading question invalidates the whole study | Reviewed by supervisor before launch, no technique named until the reveal |
| 3 | Fully anonymous, with consent | Ethical research with humans is non negotiable | Consent screen, no identifying data collected |
| 4 | At least 30 responses | Below about 30 a mean is too unstable to say anything | Count of completed responses |
| 5 | Measures both perception and behaviour | The whole point is the gap between them | Two sliders plus six recorded choices |
| 6 | Takes under five minutes | Longer and people abandon it partway | Timed on five test users |
| 7 | Works on a phone | Most participants will use one | Tested at 390 px width |
| 8 | Teaches the participant something | The product should give something back, not just extract data | Reveal section explains every technique with its source |
| 9 | Results can be exported for analysis | Data I cannot analyse is useless | CSV export working |

---

## Action plan for the product

Four weeks. Adjust dates to your real deadline.

| Week | What |
|---|---|
| 1 | Get supervisor approval. Research the six techniques properly and read the original sources. Finalise scenario wording |
| 2 | Build and test the quiz. Pilot on five people, watch them use it, fix what confuses them |
| 3 | Collect responses. Target 30 to 50. Share with class, family, school groups |
| 4 | Analyse the data, make the charts, write the report |

Note this plan is **for the product only**. Your cheat sheet is explicit that
mentioning the report or the learning goal in the plan section earns nothing.

---

## ATL skills, only two, go deep

Your cheat sheet says *"less really is more"* and to quote specific indicators,
not cluster names.

**For the learning goal: Critical thinking.**
Indicator: *"Evaluate evidence and arguments."*
How: you will find that one of your six techniques, charm pricing, failed to
replicate in a 2022 PLOS ONE study. Including that rather than hiding it is the
evidence for this skill.

**For the product: Information literacy.**
Indicator: *"Evaluate and select information sources based on their
appropriateness to specific tasks."*
How: distinguishing peer reviewed psychology research from marketing blogs that
repeat the same claims without evidence. Several sources you will find are the
latter.

---

## Ethics, do not skip this

You are collecting data from humans. Your school may require approval.

Already built into the prototype:
- Consent checkbox before anything else
- No name, email or identifying information
- Clear statement they can stop at any time
- A note asking under 16s to check with a parent

**Ask your supervisor explicitly** whether your school needs anything more.
Some require a parent consent form for minors or a signed ethics declaration.
Better to ask now than to collect 40 responses you cannot use.

---

## Email to your supervisor, send today

**Subject:** Request to change my Personal Project topic

Dear [Name],

I would like to ask about changing my Personal Project topic, and I understand
this is a significant request at this stage.

My current project is a heat sink simulation. It is technically complete, but I
have realised the topic sits a long way from where my actual interests are. I
want to work in business, and I have found I am much more engaged by the
question of how businesses influence what people buy.

The project I would like to do instead is this. There is a well documented
psychological finding called the third person effect, first described by Davison
in 1983, which is that people believe advertising influences other people far
more than it influences them. I want to test whether that is true by building an
interactive quiz. It presents six real persuasion techniques as ordinary
shopping scenarios, records which option people actually choose, then asks them
how influenced they think they were and how influenced they think the average
person would be. The gap between those two numbers is what I would be measuring.

I have already built a working prototype, so this is not starting from nothing.

Two things I need your guidance on:

1. Whether a topic change is permitted at this point in the timeline.
2. Whether collecting anonymous responses from people requires any ethics
   approval or parental consent forms at our school. The quiz collects no names
   or identifying information and has a consent screen, but I want to check
   before I share it with anyone.

I am happy to meet and show you the prototype.

Thank you,
Panav K Bysani, Grade 10

---

## What to tell Gemini

> I am changing my Personal Project topic. Ignore the previous brief about heat
> sinks entirely.
>
> New project: an interactive quiz measuring the "influence gap", the difference
> between how much people think marketing influences them and how much it
> actually does. Based on the third person effect, Davison 1983.
>
> Learning goal: to learn how psychological research is actually done, including
> how to design a study that does not lead people to the answer I want.
>
> Product goal: an anonymous online quiz with six scenarios based on real
> persuasion techniques, which measures the gap and then teaches the participant
> what each scenario was testing.
>
> Global context: identities and relationships.
>
> Same rules as before: no em-dashes, no invented numbers, no invented personal
> details, formal register, British spelling. Strand subheadings Ai, Aii, Aiii,
> Bi, Bii, Ci, Cii. Only two ATL skills, quoted as specific indicators.
>
> Do not write anything yet. Confirm you understand, then help me with Criterion
> A only.

---

## Immediate next actions

1. **Email the supervisor today.** Nothing else matters until they say yes.
2. **Open `quiz/index.html`** and go through it yourself.
3. **Start a new process journal.** Date today, write down why you changed topic
   and what you expect to find. Writing your prediction before collecting data
   is exactly what makes this a study rather than a survey.
4. **Do not delete the FINCH files.**
