# Criterion A: Planning

Dark Pattern Lab. Panav K Bysani, Grade 10.

Formatted to school requirements: 12 point font, 2 cm margins, no cover page,
no table of contents, bibliography submitted separately.

**Status: provisional.** Subject to supervisor approval of the topic change and
confirmation of ethics requirements for participant research.

---

**Learning goal:** To learn how commercial persuasion actually works on people,
and how to test that claim properly rather than assuming it.

**Product goal:** To create a web application and reference catalogue that
documents persuasion tactics used by businesses, demonstrates the interface
based tactics through interactive simulations, and measures which are hardest
for people to notice.

---

## Ai. Learning goal and personal connection

I want to work in business, and I chose this project because of a question I
could not answer about that ambition.

Marketing is a large part of business. I had assumed, without examining it, that
marketing works because products are good and people recognise that. What
unsettled me was a simpler possibility: that a great deal of commercial success
comes from techniques designed to work on people whether the product is good or
not, and that those techniques work on people who are certain they can see
through them.

I could not tell which of those was true. More importantly, I did not know how a
person would find out. That is the gap the learning goal addresses. I did not
want to learn a list of marketing tricks, which anyone can read in an afternoon.
I wanted to learn how a claim about human behaviour is actually tested, because
that skill transfers to every claim a business will ever make to me.

Two subjects led me here. Chemistry is the subject I find most interesting, and
it is where I first met the idea that a mechanism has to be demonstrated rather
than asserted. Economics interests me because it treats human choice as
something that can be measured rather than guessed at.

I have not decided my subject choices or where I want to study. I chose a
project that sits between psychology, economics and design specifically to find
out whether I enjoy quantitative work about human behaviour before I have to
commit to those choices.

---

## Aii. Intended product and success criteria

### The product

A web application with three connected parts.

**The catalogue.** A reference library of over one hundred persuasion tactics,
organised as a grid of mechanism against layer. Six layers are covered: brand
and identity, language and framing, pricing, structure, interface, and story.
Examples are drawn from global companies and Indian ones. Every entry states the
psychological mechanism, gives a real example, and flags whether the tactic is
legal, grey area, or banned in India under the 2023 CCPA dark pattern
guidelines.

**The simulator.** Three interactive mock storefronts where the user is given a
budget and a goal and must complete a purchase. The interfaces contain real
persuasion tactics. The application records what the user does. At the end, the
commercial appearance drops away and an X-ray view shows every trap they walked
into, names the mechanism, and links to the catalogue entry.

**The study.** The simulator is run on approximately thirty participants, half
using interfaces containing traps and half using identical interfaces with the
traps removed, to measure which tactics are hardest to notice.

### The SMART goal

| | |
|---|---|
| **Specific** | Build a web application containing a catalogue of over one hundred documented persuasion tactics and three interactive simulations, then use it to measure which interface tactics are least noticed by users |
| **Measurable** | Counted against nine success criteria below. Principal measures are the number of catalogue entries with verified sources, whether telemetry records choices accurately, and whether the study produces a ranked list of tactics by detection rate |
| **Achievable** | The application runs entirely in a browser with no server, so it needs no hosting infrastructure. The catalogue requires research and writing rather than code, so it can be built in parallel |
| **Relevant** | Connects directly to my interest in business, and to consumer protection law that came into force in India in 2023 |
| **Time bound** | Product complete and tested before data collection begins, with the full sequence set out in the action plan |
| **Challenging** | I have not built an application that records user behaviour before, nor designed a study with a control group. The catalogue requires reading academic sources rather than summarising websites |

### Success criteria

Nine criteria. Each states why it was chosen, because a criterion without a
justification cannot be argued about later.

| # | Criterion | Why this criterion was chosen |
|---|---|---|
| 1 | Every catalogue entry cites a named source, and at least six sources are academic rather than commercial | Without sourcing, a catalogue is opinion. Marketing blogs repeat claims that were never tested, so the distinction between a peer reviewed finding and a repeated assertion is the difference between research and hearsay |
| 2 | The catalogue contains at least one hundred entries spanning all six layers, with no layer below eight entries | The number must come from the structure rather than from padding one easy category. A minimum per layer forces coverage of the harder layers, such as brand and story |
| 3 | Each entry states the legal status of the tactic in India | This is the original contribution. Existing sources give either the psychology or the law, and connecting the two is what makes the catalogue worth building |
| 4 | The simulator records user choices accurately, verified by five manual test runs where the recorded data is compared against what was actually clicked | Behavioural data that is silently wrong is worse than no data, because it produces confident conclusions from nothing |
| 5 | Both versions of each simulation are identical except for the traps themselves | The study compares two groups. If the versions differ in any other way, any difference found could be caused by that instead, and the comparison proves nothing |
| 6 | Participants complete a simulation in under five minutes, tested on five pilot users | People abandon long tasks. An abandoned run produces incomplete data, which cannot be used |
| 7 | The application works on a phone at 390 pixels width with no horizontal scrolling | Most participants will use a phone. A product that only works on a laptop excludes most of the people it is for |
| 8 | A user who completes the simulator can name at least three tactics they had not previously recognised, measured by a short question at the end | The product should return something to the participant rather than only extracting data from them. This is the criterion that assesses impact on the user |
| 9 | The study produces a ranked list of tactics by detection rate, with at least twenty five usable responses | This is the finding. Below roughly twenty five responses the differences between tactics cannot be distinguished from chance |

Criterion 8 addresses impact on the participant. Criterion 9 defines the minimum
at which the study says anything at all.

---

## Aiii. Plan for achieving the product

This plan covers creation of the product only.

| Stage | Task | Output |
|---|---|---|
| 1 | Read the core sources: Cialdini, Kahneman and Tversky, Friestad and Wright, Mathur et al., and the CCPA 2023 guidelines | Notes and source evaluations |
| 2 | Design the catalogue grid and write the entry template | Fixed structure for all entries |
| 3 | Write catalogue entries, layer by layer, starting with interface because it is best documented | Over one hundred entries |
| 4 | Build the flight booking simulation completely, including telemetry and the X-ray reveal | One working scenario |
| 5 | Verify telemetry accuracy against five manual test runs | Confirmation that recorded data matches actual clicks |
| 6 | Build the remaining two simulations using the proven structure | Three scenarios |
| 7 | Build the control versions with traps removed | Two versions of each scenario |
| 8 | Pilot on five users, observe where they hesitate or misunderstand, revise | Revised product |
| 9 | Link every trap in the simulator to its catalogue entry | Integrated product |
| 10 | Test on a phone at 390 pixels and fix any layout faults | Product meeting criterion 7 |

**Sequencing decision.** Stage 4 builds one scenario completely before any
others are started. If the telemetry does not work or the scenario is
uninteresting, one stage has been lost rather than three. Stages 1 to 3 need no
code and can run alongside the build.

**Dependency.** Data collection cannot begin until the supervisor confirms
whether ethics approval or consent forms are required for participants,
particularly those under sixteen. This is being confirmed before any participant
is approached.

---

## Bi. ATL skills and evidence

The supervisor confirmed on 27 October that evidence of skill application is
assessed, and that the skills serving the learning goal must be kept distinct
from those serving the product goal. Two specific indicators are quoted for
each skill, and each is tied to a numbered specimen, not to a general
statement. The capture plan for the specimens is in the project's evidence
plan, and the specimens themselves are held for the report body and its
appendix.

**Learning goal.** The question is whether a claim about behaviour was tested
rather than assumed, and the skills that show it are thinking and research.

| Skill | Indicator, quoted | Specimen |
|---|---|---|
| Thinking, critical | Analyse and evaluate ideas objectively | C1. The thought flow diagram: four scope decisions, each closed with the reason it was rejected, and the nine stale claims the audit caught and corrected, dated |
| Thinking, transfer | Apply learned ideas to a new scenario | C2. The transfer map: the change of meaning principle, moved from the source into the replay feature, then into the pilot debrief |
| Research, information | Determine what information is needed, and locate and evaluate it | C3. The source sheet: nine sources, each with its trust basis and its limit, and the screen capture of the search that found the replication failure |
| Research, media | Gather information across print and digital media | C4. The comparison of two audits of different media: app audits against web crawls, and why the two numbers do not measure the same object |

**Product goal.** The question is whether the product was planned, built and
revised under a deadline, and the recorded selection is thinking, research,
communication, organisation and reflection. One open point, logged in the
plan ledger and to be confirmed with the supervisor: the school's guidance is
two skills, and the meeting recorded five. The section keeps the recorded
five until the answer lands, and a note will say so.

| Skill | Indicator, quoted | Specimen |
|---|---|---|
| Organisation | Plan and monitor progress | P1. The timetable: the Gantt, the live ledger with its passed lines, and the plan-versus-actual table with the one word for each slip |
| Reflection | Revise understanding based on new information | P2. Three dated revision notes: the nine stale claims, the control version rule, the birthday-to-token change, each dated against the file that carries the correction |
| Communication | Convey information clearly across media | P3. The research page and the presentation, with the decision note on why the X-ray wording is external rather than personal |

The image rule applies to every specimen: large, legible, at least 8 cm
when printed, the examiner cannot zoom. Captions follow the house format,
"Specimen P1. The plan versus actual, with the reason for each slip." No
hyperlinks in the report, the school rule, and the specimen numbers are the
only cross references.

---

## Global context

**Identities and relationships.** The exploration is the gap between how people
believe they make decisions and how they actually make them.

The context shaped three decisions in the product. The simulator measures
behaviour rather than asking for opinions, because the entire question is
whether what people do matches what they believe about themselves. A
satisfaction question is asked before the reveal rather than after, so that the
belief is captured before it can be corrected. And the catalogue reports where
tactics are legal as well as where they are banned, because the aim is to
describe how persuasion works rather than to argue that all of it is wrong.

---

## Note on scope

The catalogue covers six layers of commercial persuasion. The simulator covers
only the interface layer.

This is deliberate. The interface layer is the only one where behaviour can be
observed directly. It is not possible to measure whether a person was influenced
by decades of brand building. It is possible to measure whether they unchecked a
box. The other five layers are documented and explained in the catalogue, but
they are not part of the measurement, because asking people what they think of
an advertisement produces opinions, and opinions are weak evidence.
