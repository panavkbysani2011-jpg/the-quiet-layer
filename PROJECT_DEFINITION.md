# Dark Pattern Lab: final project definition

Settled after development. This is the specification. Nothing below is still
open except the two items flagged at the end.

---

## The project in one paragraph

**Dark Pattern Lab** is a web application and reference catalogue about how
businesses persuade people to spend money. The catalogue documents over one
hundred persuasion tactics across six layers, from brand building and language
through to pricing, structure and interface design, drawing examples from global
companies and Indian ones, and flagging for each whether the tactic is legal,
grey area, or explicitly banned in India under the 2023 CCPA dark pattern
guidelines. The application puts users inside realistic mock storefronts where
they must complete a purchase under a budget, silently records what they
actually do rather than what they say they would do, then drops the commercial
facade and shows an X-ray of every trap they walked into, naming the
psychological mechanism and linking to the catalogue. The research component
runs this on roughly thirty participants, half using interfaces with traps and
half using identical interfaces without them, to produce something that does not
currently exist: a ranked list of which manipulation tactics are hardest for
people to notice.

---

## The three components

### 1. The catalogue, goes wide

Organised as a grid of **mechanism** (why it works on the brain) against
**layer** (where in the commercial process it appears).

| Layer | What it covers | Example tactics |
|---|---|---|
| Brand and identity | Making a name mean something | De Beers and diamonds, Apple as jewellery, Tanishq and trust |
| Language and framing | Word choice that changes perception | Euphemism, comparatives without a comparison, Fair and Lovely becoming Glow and Lovely |
| Pricing | How numbers are presented | Anchoring, decoy tiers, charm pricing, shrinkflation |
| Structure | How the deal is shaped | Subscription traps, loyalty lock in, Zomato Gold, Prime |
| Interface | What happens on screen | The thirteen CCPA patterns and their global equivalents |
| Story and ritual | Attaching a product to meaning | Amul topicals, Cadbury and existing celebration rituals |

Every entry carries: the mechanism, why it works psychologically, a global
example, an Indian example where one exists, and a **legal status flag** for
India.

**Why the grid matters.** Six layers times the real tactics in each produces
over one hundred entries naturally. The number emerges from the structure rather
than being a target stretched to hit.

**Why India is a lens and not a boundary.** Cialdini documented the global
psychology. Mathur and colleagues catalogued interfaces on US shopping sites.
The CCPA listed thirteen banned patterns without explaining the psychology
behind them. Nobody has connected mechanism to legal status across both. That
connection is the original contribution, and it costs nothing in scope.

### 2. The case studies, explain rather than test

Deep dives on campaigns and business decisions that demonstrate mechanisms the
simulator cannot reproduce. De Beers manufacturing the engagement ring
convention. Amul buying decades of goodwill through topical cartoons. Fair and
Lovely renaming itself and what that admission was worth.

**These are teaching content, not measurement instruments.** Asking participants
what they think of an advertisement produces opinions, and opinions are weak
evidence. The case studies make the project rich and demonstrate research depth.
They are not part of the study.

### 3. The simulator, stays deliberately narrow

Three interactive scenarios, each several screens long, fully clickable rather
than static images.

| Scenario | Primary tactic tested |
|---|---|
| Flight booking | Drip pricing, pre-checked add ons |
| Electronics purchase | Decoy tier, anchoring |
| Subscription cancellation | Friction asymmetry, confirm shaming |

**The narrowness is a stated methodological choice, not a limitation.** The
interface layer is the only layer where behaviour can be observed rather than
reported. It is impossible to measure whether someone was influenced by eighty
years of De Beers advertising. It is entirely possible to measure whether they
unchecked a box.

That sentence belongs in the report. It demonstrates understanding of the
difference between what is interesting and what is measurable.

---

## What is measured

Counts and rupees only.

| Metric | Example output |
|---|---|
| Traps avoided | 3 of 11 |
| Overspend against the optimal path | ₹1,198 |
| Time to first click per screen | 2.4 seconds |
| Satisfaction rating taken before the reveal | 4 of 5 |
| Group difference, traps on against traps off | mean ₹X |

**Deliberately excluded.** A percentage vulnerability index and any projection of
annual money lost. Five scenarios cannot support that precision, and both would
be the first numbers an examiner attacked.

**The satisfaction question matters.** Asked before the reveal. If someone rates
themselves satisfied while having overspent by ₹1,200, that gap is the third
person effect appearing in behaviour rather than in opinion.

---

## The finding it produces

Not "people are vulnerable to manipulation." That is established and re-proving
it is worthless.

**Which specific tactics are most invisible, ranked.** For instance: pre-checked
boxes caught 80 percent of participants while countdown timers caught 20
percent. That ranking does not exist for Indian interfaces, thirty participants
is sufficient to say something meaningful about it, and it is directly useful to
anyone building or regulating these interfaces.

---

## Goals and context

**Learning goal.** To learn how commercial persuasion actually works on people,
and how to test that claim properly rather than assuming it.

**Product goal.** A web application and catalogue that documents persuasion
tactics across brand, language, pricing, structure, interface and story,
demonstrates the interface tactics through interactive simulation, and measures
which are hardest to detect.

**Global context.** Identities and relationships. The gap between how people
believe they make decisions and how they actually make them.

---

## Research foundation

- Cialdini, *Influence*, seven principles of persuasion
- Kahneman and Tversky, prospect theory, loss aversion and framing
- Friestad and Wright, persuasion knowledge model, the change of meaning principle
- Davison, third person effect
- Mathur et al., dark patterns at scale, Princeton
- CCPA Guidelines for Prevention and Regulation of Dark Patterns, 2023

The replay feature, where users repeat a flow with traps visible, is a live
demonstration of the change of meaning principle: recognising a tactic alters
how it works on you.

---

## Build order

Build the **flight booking scenario completely**, including telemetry and the
X-ray reveal, before building anything else. If one scenario works end to end
the architecture is proven and the rest is repetition. If the tracking fails or
the scenario is dull, a day has been lost rather than three weeks.

The catalogue can be written in parallel since it needs no code.

---

## Two items still open

**Ethics approval.** Behavioural data is being collected from people. Ask your
supervisor this week whether consent forms or ethics sign off are required,
particularly for participants under sixteen. Collecting thirty responses that
cannot be used would be the worst available outcome.

**Scenario count against deadline.** Three is realistic. Five is not, unless the
deadline is generous. Confirm the date and the scope gets sized to it.

---

## Next step

Say which you want first:

1. The catalogue structure, all six layers with the entry template and the first
   fifteen or twenty entries written out
2. The flight booking scenario, built and working
3. The Criterion A material, learning goal, product goal and justified success
   criteria, written for the report
