# Research brief: the psychology of business persuasion

Everything below is from published research with citations. Read it, then use
the development questions at the end to shape the project yourself. Do not let
me choose for you.

The prototype has been moved to `archive/scrapped/quiz_v0`. Nothing was deleted.

---

## PART 1: THE THEORY YOUR PROJECT RESTS ON

### 1.1 The third person effect

**Origin.** W. Phillips Davison, "The Third-Person Effect in Communication",
*Public Opinion Quarterly*, 1983. He proposed that people exposed to a
persuasive message "will expect the communication to have a greater effect on
others than on themselves."

**It has two separate parts, and this matters for your design:**

| Component | What it claims | How well supported |
|---|---|---|
| **Perceptual** | People believe media affects others more than themselves | Very strongly supported |
| **Behavioural** | That belief then changes what they do, for example supporting censorship | Weakly supported |

**The numbers.** The best meta-analysis is Sun, Pan and Shen (2008), which
pooled **372 effect sizes from 106 studies**. Overall effect size **d = 0.646**,
sitting between a medium and a large effect.

An earlier meta-analysis (Paul, Salwen and Dupagne, 2000) reported r = 0.50,
which the 2008 authors showed was an overestimate caused by a formula error.
**Use the 2008 figure.** If you cite the older one, note that it was corrected.

**The single most important finding for your design:**

| Message type | Effect size (d) | Meaning |
|---|---|---|
| **Undesirable** messages (propaganda, manipulative ads) | **0.862** | Large gap |
| **Ambiguous** messages | **0.645** | Medium gap |
| **Desirable** messages (health campaigns, PSAs) | **−0.168** | **Gap reverses** |

Read that last row carefully. When a message is seen as *good for you*, people
say it affects **them more than others**. That is called the **first person
effect**.

**Why this should shape your project.** If you only test manipulative tactics,
you will find a big gap and prove something already known. If you test
manipulative tactics **and** helpful ones, you can test whether the gap
*reverses*, which is a much more interesting question and is genuinely testable
in a school project.

**A caution you should include.** The same meta-analysis found the effect is
**larger in student samples** than in the general population. One suggested
reason is that students perceive themselves as smarter than average. Since your
sample will be mostly students, this is a real limitation you must state.

### 1.2 The persuasion knowledge model

**Origin.** Friestad and Wright, "The Persuasion Knowledge Model: How People
Cope with Persuasion Attempts", *Journal of Consumer Research*, 1994. Cited over
6,000 times, one of the most influential papers in consumer research.

**The core idea.** People build up knowledge over their lifetime about how
persuasion works, and they use it to cope with persuasion attempts. Three
knowledge types:

- **Persuasion knowledge**: how influence tactics work
- **Agent knowledge**: what you think of the company doing it
- **Topic knowledge**: what you know about the product

**The change of meaning principle.** This is the concept that would make your
project intellectually serious. The moment someone *recognises* an action as a
persuasion tactic, their response to it fundamentally changes. The tactic stops
being information and becomes an attempt on them.

Example from the literature: people originally read influencer posts as genuine
friend recommendations. Once #ad disclosure became widely understood, the
identical post was reinterpreted as advertising, and scepticism rose.

**Crucial nuance most students get wrong.** Friestad and Wright explicitly argue
that people do **not** automatically resist once they recognise a tactic. Higher
persuasion knowledge does not equal immunity. It means more *control* over the
response. Someone can recognise a tactic perfectly well and still choose to go
along with it.

**Why this matters for you.** It gives you a real hypothesis: does *naming* the
tactic change how people rate it? That is a testable before and after question.

### 1.3 Dark patterns, the modern version

**Origin.** Mathur et al., "Dark Patterns at Scale: Findings from a Crawl of 11K
Shopping Websites", ACM CSCW, 2019. Princeton University.

**Method and findings.** Automated crawl of about 53,000 product pages across
11,000 shopping sites. Found **1,818 dark pattern instances on 1,254 sites,
about 11.1 percent**. Identified **15 types in 7 categories**. Found **22 third
party companies selling dark patterns as a ready made service**.

The seven categories: sneaking, urgency, misdirection, social proof,
scarcity, obstruction, forced action.

**An important distinction from that paper.** Social proof and urgency are only
dark patterns **if the information is false or misleading**. A genuine review is
not a dark pattern. A fake countdown timer is. This distinction is worth using,
because it stops your project from being "all marketing is evil", which is not a
defensible position.

**Experimental evidence they collected on what actually works:**

| Technique | Acceptance rate |
|---|---|
| Control, no manipulation | 17.3% |
| Scarcity | 16.8% |
| Confirmshaming | 22.1% |
| Social proof | 23.8% |
| **Hidden information** | **32.6%** |

Note that **scarcity did not work at all** in that experiment. Slightly below
control. This is useful for you, because it contradicts the popular belief that
scarcity messages are powerful.

They also found an education effect: participants with a high school diploma or
less were affected roughly twice as much (9.2% to 18.9%) as those with a
bachelor's degree or higher (21.6% to 25.7%).

---

## PART 2: THE TACTICS, AND HOW SOLID EACH ONE IS

Do not treat these as equally proven. That is the mistake most people make.

| Tactic | What it is | Evidence | Confidence |
|---|---|---|---|
| **Decoy effect** | A third option exists to make another look better | Ariely: 84% chose the target with a decoy present, 32% without | **Strong** |
| **Framing** | 90% fat free against 10% fat | Tversky and Kahneman, replicated for decades | **Strong** |
| **Loss aversion** | Losses hurt about twice as much as equivalent gains feel good | Kahneman and Tversky, prospect theory, 1979. Nobel Prize | **Strong** |
| **Anchoring** | A crossed out price sets a reference point | Widely replicated. Reported 30% lift in perceived value, though that figure comes from industry not academia | **Moderate** |
| **Charm pricing (.99)** | Left digit effect | Anderson and Simester found $39 outsold $34. **But a 2022 PLOS ONE study of 266 people across 4,788 decisions failed to reproduce it at all** | **Contested** |
| **Scarcity** | "Only 2 left" | Mathur et al. found it performed slightly *worse* than control | **Weak in that context** |

**The charm pricing row is the most valuable thing in this table.** A tactic
everyone believes in, which recent research could not replicate, is exactly the
kind of thing that demonstrates critical thinking. Most projects would quietly
drop it. Including it and explaining the disagreement is worth more.

---

## PART 3: THE PROBLEM WITH THE IDEA AS IT STANDS

I need to be straight about this before you build anything.

**"Do people think ads affect others more than themselves?"** is already
answered. 106 studies, 372 effect sizes, d = 0.646. If your project just
measures that again with 40 classmates, you have replicated a known finding on a
small unrepresentative sample. That is not worthless, but it is thin.

**There is a second problem.** In the prototype I built, the quiz asks people to
choose, then asks how influenced they were. But they answer the self-report
*after* seeing all six scenarios. By then they have probably guessed what the
quiz is about. That is a **demand characteristic**, and it means the self-report
is contaminated.

Research methods literature is clear that **between-subjects designs reduce
demand characteristics**, because participants cannot see the contrast between
conditions and so cannot infer the hypothesis.

**So the idea needs a sharper question.** Below are four options. Pick one.

---

## PART 4: FOUR WAYS TO MAKE THIS A REAL STUDY

### Option A: Does naming the tactic change anything?

**Question:** If you tell someone the name of a persuasion technique before they
see it, do they resist it?

**Design.** Split participants randomly into two groups.
- Group 1 sees six scenarios cold
- Group 2 is first shown a short explanation of each technique, then sees the
  same six scenarios

Compare the choices between groups.

**Why it is good.** This is a true experiment with a control group and a
manipulation, not a survey. It tests the change of meaning principle from
Friestad and Wright directly. And their theory predicts something
counter-intuitive: knowing the tactic does **not** automatically produce
resistance. If your data shows no difference, that **supports** the theory rather
than failing.

**Difficulty:** moderate. Needs roughly 40 people, 20 per group.

### Option B: Does the gap reverse for helpful messages?

**Question:** Do people think manipulative ads affect others more, but helpful
messages affect themselves more?

**Design.** Everyone rates self and others on two message types: three
commercial tactics and three public health or safety messages.

**Why it is good.** It tests the most interesting finding in the meta-analysis,
the sign flip from d = 0.862 to d = −0.168. You have a specific numerical
prediction from published research and you are checking whether it holds in your
sample.

**Difficulty:** easier. Needs roughly 30 people.

### Option C: Predicted susceptibility against actual behaviour

**Question:** Do the people who claim to be most immune actually resist more?

**Design.** Ask susceptibility **first**, before any scenarios. Then run the
scenarios. Then correlate the two.

**Why it is good.** The order fixes the demand characteristic problem. And the
prediction is genuinely uncertain: research on misinformation suggests
overconfidence in spotting fake news correlates with *worse* performance. If you
find the same inverse relationship for advertising, that is a real finding.

**Difficulty:** moderate. Correlation needs 40 or more to be meaningful.

### Option D: Audit real Indian brands

**Question:** How common are dark patterns on Indian shopping sites, and do
people recognise them?

**Design.** Manually audit 20 to 30 popular Indian websites and apps using the
Mathur taxonomy. Count what you find. Then show real screenshots to participants
and ask them to identify which are manipulative.

**Why it is good.** Original data nobody else has. Mathur audited US sites.
Local relevance is genuinely valuable, and India introduced dark pattern
guidelines recently, which gives it currency.

**Difficulty:** more time consuming, but the least risky methodologically, and
it produces something genuinely new.

---

## PART 5: QUESTIONS ONLY YOU CAN ANSWER

Work through these before we build anything.

**1. Which question actually interests you?**
Not which sounds most impressive. If you are bored by week three the project
dies.

**2. Who can you realistically recruit?**
Be honest. 20 classmates? 50 people through family? This determines what designs
are possible. A between-subjects design needs roughly double the participants.

**3. Do you want to study manipulation, or perception of manipulation?**
These are different projects. Option D studies what companies actually do.
Options A, B and C study what people think and do.

**4. Are you comfortable finding nothing?**
A null result is a legitimate result and can score very well if handled
honestly. But you must decide now that you will report it, because deciding
later is when people start fudging data.

**5. What is your prediction?**
Write it down, dated, before collecting anything. This single act is what
separates a study from a survey, and it is strong Criterion B evidence.

---

## PART 6: SOURCES

**Core theory**
- Davison, W.P. (1983). The third-person effect in communication. *Public
  Opinion Quarterly*, 47(1), 1 to 15.
- Sun, Y., Pan, Z., and Shen, L. (2008). Understanding the third-person
  perception: evidence from a meta-analysis. *Journal of Communication*, 58(2).
- Paul, B., Salwen, M., and Dupagne, M. (2000). The third-person effect: a
  meta-analysis of the perceptual hypothesis. *Mass Communication and Society*,
  3(1). Note: later shown to overestimate.
- Friestad, M. and Wright, P. (1994). The persuasion knowledge model. *Journal
  of Consumer Research*, 21(1), 1 to 31.

**Modern application**
- Mathur, A. et al. (2019). Dark patterns at scale. *Proceedings of the ACM on
  Human-Computer Interaction*, 3(CSCW), Article 81.
- Luguri, J. and Strahilevitz, L. (2021). Shining a light on dark patterns.
  *Journal of Legal Analysis*, 13(1).

**Behavioural economics**
- Kahneman, D. and Tversky, A. (1979). Prospect theory. *Econometrica*, 47(2).
- Ariely, D. *Predictably Irrational*. The decoy experiment.
- Anderson, E. and Simester, D. (2003). Effects of $9 price endings. *Quantitative
  Marketing and Economics*.

**The contradiction worth citing**
- The 2022 *PLOS ONE* study that failed to replicate the left digit effect.
  Find the full citation yourself, it is good practice and your librarian can
  help.

---

## WHAT HAPPENS NEXT

Answer the five questions in Part 5. Then we design the study properly: the
exact wording, the order of questions, how randomisation works, and what you
will do with the numbers.

Only after that do we build anything.
