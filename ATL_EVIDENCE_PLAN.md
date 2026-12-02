# Evidence plan: ATL skills

From the 27 October supervisor meeting. This is the how-to for
capturing skill evidence so it is clear, dated, and referenceable in
the report. It points at artefacts that already exist in this repo
where they do, and names what must be produced this week where they
do not. Nothing here is back-dated.

---

## 1. What was agreed, and the one open point

| Goal | Skills, as recorded in the meeting |
|---|---|
| Learning goal | Thinking (critical thinking, transfer). Research (information literacy, media literacy) |
| Product goal | Thinking, research, communication, organisation, reflection |

**Open, confirm with the supervisor before Criterion B is written.**
The school cheat sheet says two ATL skills, not five, and the meeting
itself says two specific skills chosen for each goal, but the final
record lists five for the product goal. Write the section with what
was recorded, and ask the question once, before the report is set.
That is logged in `STATUS.md`'s open items.

The indicators are quoted in the report, not just the cluster names.
That is the school rule from the cheat sheet, "Revise understanding
based on new information", not "thinking". The indicator wordings
below must be checked against the school's exact list, and the first
thing to do on 28 October is get that list, because a quoted
indicator the school does not use is an error an examiner will see.

## 2. Evidence, skill by skill

Every row: the artefact, where it lives, when it is captured.

| Skill | Indicator to quote (check the wording) | The artefact | Where it lives | Captured |
|---|---|---|---|---|
| Critical thinking | Analyse and evaluate ideas objectively | Specimen C1, the thought flow diagram, section 6 below. Source data is the rejection table in `MASTER_HANDOFF.md` section 5 and the nine corrected stale claims in `catalogue/AUDIT.md` | Report, numbered specimen | 28 to 29 October |
| Transfer | Apply learning to new scenarios | Specimen C2, the transfer map, section 7. The mechanism is the change of meaning principle from Friestad and Wright, moved into the replay feature and the X-ray wording, and moving again into the pilot debrief | Report, one page | 29 October |
| Information literacy | Determine the information needed, and locate and evaluate it | Specimen C3, the source evaluation sheet, section 8. One row per source in `RESEARCH_BRIEF.md`: the claim, why it is trusted, its limit, what was taken from it | Report specimen, with a screen capture in the appendix | 27 to 28 October |
| Media literacy | Gather information across print and digital media | Specimen C4, one page comparing the ASCI 2024 app audit and the Mathur et al. web crawl as two different media with two different blind spots, section 8 | Report specimen | 28 October |
| Organisation | Plan and monitor progress | Specimen P1, the timetable: `design/planner.png` (the Gantt), this plan, `STATUS.md` as the live ledger, and the plan-versus-actual table, section 9 | Report specimen, updated weekly | From 27 October, continuously |
| Reflection | Revise understanding based on new information | Specimen P2, dated revision notes, section 10. Three exist already: the nine stale claims caught by the audit, the control-version rule, the birthday-to-token randomisation change | Report specimen | From 27 October, continuously |
| Communication | Convey information clearly across media | Specimen P3, the research page and the class presentation in `presentation2/`, plus one decision note on why the X-ray wording is external, "the interface did this", not "you did this" | Report specimen and appendix | 30 October |

The artefacts that already exist do the work. The audit that caught
nine false claims mid-project is the single strongest piece of
critical thinking evidence in the whole repo, because it is a dated,
reproducible correction of the project's own claims, and
`catalogue/AUDIT.md` says exactly that. The plan does not need new
invented evidence, it needs the existing evidence numbered,
captioned, and referenced.

## 3. The clarity rule, one per piece of evidence

Each specimen, in the report or the appendix, carries five things,
or it does not count:

1. **The skill named**, one word, in the specimen's label.
2. **The date** it was produced or captured.
3. **The indicator quoted**, the school's exact wording, to be
   confirmed on 28 October.
4. **One line saying where to look**, "the third branch of the
   diagram", not "the diagram shows my thinking".
5. **The image rule from the school docs**: large, legible,
   minimum 8 cm when printed, because the examiner receives an image
   of the page and cannot zoom. Grayscale for screenshots, and the
   caption format is fixed, `Specimen B3. Short factual description
   of what this shows.`, from `design/DESIGN_SYSTEM.md`.

No hyperlinks in the report, the school rule, the cheat sheet's
opening line. References are specimen numbers, and the spec
correspondence lives in the bibliography's appendix. No em dashes,
the standing rule, `grep -c` returns zero before anything is
submitted.

## 4. Where things live

| Place | Content |
|---|---|
| Report body | Specimen C1 to C4 and P1 to P3, each one page or less, referenced inline from the criterion B text, the way the furniture exemplar references its specimens |
| Appendix, separate | The AI use log, `APPENDIX_AI_LOG.md`, screen captures of searches and sources, the plan-versus-actual table's working versions |
| Process journal | Dated one-line entries from 27 October forward only. Real entries as they happen. Nothing back-filled, because the journal's value is that it is contemporaneous, and the meeting named journal entries as an acceptable evidence form for the thinking skills |

## 5. What gets captured this week, against the build

| Day | Build step | Evidence produced from it |
|---|---|---|
| 27 | P1 shell, `common.js` | The plan-versus-actual table's first row (the timetable, P1). The source evaluation sheet starts (C3) |
| 28 | P2 engine, study sims begin | Get the school's indicator list. C1 thought flow diagram, drawn from the rejection table. C4 media comparison page |
| 29 | P4 study sims | C2 transfer map. The audit's nine-claims page formatted as a specimen |
| 30 | P5 to P7, research page, a11y | P3: the research page and presentation screenshots, the X-ray wording decision note. P2's third entry, the pilot notes, when the pilot runs |
| 31 | Pilot on five, deploy | Pilot hesitation log. The final plan-versus-actual row. The one hour of stranger reading, recorded as a reflection entry |

The pilot is evidence-producing on two skills at once,
communication (the debrief the participants go through) and
reflection (wherever a participant hesitates, the product changes,
and the change is dated), which is why the pilot is not on the cut
list.

## 6. Specimen C1, the thought flow diagram, the spec

One page, two diagrams, both drawn from the rejection table in
`MASTER_HANDOFF.md` section 5, not invented.

**Diagram one, the scope path.** Boxes: the quiz idea, interface
only, dark patterns only, the six layer catalogue. Arrows carry the
rejection reason in one phrase, "too narrow", "the interface is the
last ten seconds", "silently re-narrowed". The surviving path is in
ink. Rejected branches get the hot accent with a single strike
through, not a red cross, because the strike says "considered and
dismissed", and the cross says "wrong". Seven boxes maximum, or the
page stops being readable at 8 cm.

**Diagram two, the measurement decision.** Boxes: self-report
quiz, the demand characteristic that contaminated it, the behaviour
plus control design, the verification gate. This is the diagram an
examiner reads as method, and it is the critical thinking one,
because every arrow is an evaluation, "this contaminates, therefore
between subjects".

Both diagrams: 12 pt labels, one idea per box, the mono font for
the dates, and the caption under each, `Specimen C1. The rejection
path across four scope decisions, with the reason each was closed.`
No other text on the page. The reasoning lives in the diagram, not
in a paragraph next to it.

## 7. Specimen C2, the transfer map, the spec

A three column table, one row: what was learned (the change of
meaning principle, one line, with the citation), where it was used
(already, the replay feature and the X-ray's external framing, with
the file names), where it moves next (the pilot debrief wording,
the study's closing screen). One row is the evidence, because
transfer is a movement, and a movement needs a from, a through, and
a to, in that order.

## 8. Specimens C3 and C4, the research evidence, the spec

**C3, the source sheet.** Columns: source, the claim it carries,
why it is trusted (a peer reviewed meta analysis, a regulator's
guideline, an industry crawl), the limit (a US crawl, a self-report
study), what was taken (the number, the taxonomy, the distinction).
Nine rows, the nine sources in `RESEARCH_BRIEF.md`'s foundation
table. One screen capture in the appendix, the search that found
the 2022 replication failure, grayscale, 8 cm, captioned, because
the screen capture is the information literacy evidence, and the
sheet is the evaluation evidence, and the meeting distinguished
them.

**C4, the media comparison.** One paragraph per medium: the ASCI
2024 audit read apps, 53 of them, and found 52 with a documented
pattern. The Mathur crawl read shopping sites, 11,000 of them, and
found 11.1 per cent with a dark pattern instance. The two numbers
measure different objects, apps and sites, and neither is the other's
control. That paragraph is the media literacy specimen, because it
is a judgement about the media, not about the findings.

## 9. Specimen P1, the timetable, the spec

One page, three parts. **The plan:** the Gantt in
`design/planner.png`, re-drawn at 12 pt if the original does not
print legible, which is the test, hold it at arm's length. **The
live ledger:** `STATUS.md`, printed, with its passed lines, because
a ledger with entries is evidence of monitoring, and an empty one
is not. **The plan-versus-actual table:** columns are task,
planned day, actual day, one word for why they differ. Five rows
by the 31st, one per build day, and the one-word column is the
reflection that makes it organisation rather than just a list.

## 10. Specimen P2, the revision notes, the spec

Three dated notes, each three lines: what was believed, what the
evidence said, what changed. The three that exist already:

1. **The nine stale claims.** Belief: the comparative statements in
   the early readings were still true. Evidence: the final data
   contradicted nine of them, recorded in `catalogue/AUDIT.md`.
   Change: the claims were rewritten or narrowed, and the audit
   became a standing check, not a one-off.
2. **The control version.** Belief: removing the traps makes the
   control. Evidence: removal changes the screen content and the
   comparison. Change: the control replaces each trap with its
   honest equivalent, same screen count, same products, which is
   the rule in `PRD.md` section 3.3.
3. **The randomisation.** Belief: odd even birthdays split the
   arms. Evidence: a birthday is not auditable mid study, and a
   token is revocable. Change: the token generator, `PRD.md`
   section 4, commit dated.

Each note is dated against a file, not a memory, and the date is
the file's, so the examiner can open it and see the correction
landed.

---

*End. The 28 October action, before any specimen is drawn, is the
indicator list from the school, because every specimen's third line
quotes it.*
