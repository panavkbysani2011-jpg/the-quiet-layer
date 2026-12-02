# Corrections from your school's official documents

I read both files. They contradict several things we planned. Fix these before
you write another word.

---

## 1. NO COVER PAGE

**Cheat sheet:** *"The Personal Project report does not require a cover page
and/or table of contents. The written report maximum is 15 pages which includes
these unnecessary additions."*

**Handbook:** *"Please do not include a title page; if included it will count
towards the page limit."*

I built you `design/cover.pdf`. **Do not use it in the report.** It would burn a
page of your 15 for nothing.

Keep it for the presentation or the exhibition. Not the report.

## 2. NO HYPERLINKS

**Cheat sheet, first line:** *"For heaven's sake, NO MORE HYPERLINKS"*

Your live site URL and GitHub link must not be clickable links in the report.
Write them as plain text if you mention them at all. Examiners receive an image
of your report, not a file, so links do nothing except annoy them.

## 3. FORMATTING IS STRICT AND MECHANICAL

| Rule | Value | Source |
|---|---|---|
| Font size | 12 pt (cheat sheet), 11 pt minimum (handbook). **Use 12** | Both |
| Margins | 2 cm | Both |
| Max length | 15 pages | Cheat sheet |
| Bibliography | Uploaded separately, does not count | Handbook |

**The reason this matters more than you think:**

> *"the examiners don't get a file when marking reports, they get an image, so
> they can't zoom in. Anything ineligible (size, fuzzy copy, small photo) will
> simply not be used in the assessment."*

This changes the image plan. **Every image must be large and legible at printed
size.** A small screenshot of code will simply be ignored, and you get zero
credit for it.

## 4. THE PLAN IS FOR THE PRODUCT ONLY

**Cheat sheet, Aiii:** *"the plan is FOR THE PRODUCT only, any mention of the
learning goal or writing report is not assessed and is irrelevant."*

My planner Gantt chart has rows for "Writing the report" and "Process journal".
**Delete those two rows.** They are not assessed and they waste space.

Keep only the rows that build the product.

## 5. SUCCESS CRITERIA MUST BE JUSTIFIED

**Cheat sheet, Aii:** *"Ensure success criteria is justified, reasons need to be
given why these were chosen and research can be one of those reasons."*

Your nine criteria are specific and measurable, which is good. But we never
wrote **why each one was chosen.** Every criterion needs a sentence of
justification.

Example of the change:

> Before: "Deterministic. The same design must give the same temperature."
>
> After: "Deterministic. The same design must give the same temperature every
> time. This was chosen because a simulation that produces different answers for
> the same input cannot be used to compare two designs at all, which is the
> entire purpose of the product."

## 6. FEWER ATL SKILLS, NOT MORE

**Cheat sheet, Criterion B:** *"For this criteria, less really is more."* And:
*"Listing multiple skills or even giving examples of multiple skills won't allow
students to reach the highest levels."*

We planned five ATL clusters. **That is too many.** Cut to **two**, one for the
learning goal and one for the product, and go deep on each.

My recommendation:

| Goal | Cluster | Why this one |
|---|---|---|
| Learning goal | **Critical thinking** | Your learning goal is about judging whether work can be trusted. This is that skill exactly |
| Product goal | **Transfer** | You built the same model twice in two languages, which is the clearest evidence you have |

Drop information literacy, organization and reflection from Criterion B. Mention
them elsewhere if you like, but do not dilute Criterion B.

## 7. USE ATL SKILL INDICATORS, NOT JUST CLUSTER NAMES

**Cheat sheet:** *"students should explain and highlight the ATL skill
indicators explicitly used... don't just state 'collaborative skills', state
'Make fair and equitable decisions'"*

So instead of writing "I used critical thinking", write the specific indicator:

| Cluster | Indicator to quote |
|---|---|
| Critical thinking | *"Evaluate evidence and arguments"* |
| Critical thinking | *"Revise understanding based on new information"* |
| Critical thinking | *"Test generalizations and conclusions"* |
| Transfer | *"Apply skills and knowledge in unfamiliar situations"* |
| Transfer | *"Combine knowledge, understanding and skills to create products"* |

"Revise understanding based on new information" is almost written for you. It is
exactly what happened nine times when a result looked too good and you
investigated it.

## 8. CRITERION C NEEDS "SO WHAT", NOT JUST "WHAT"

**Cheat sheet, Ci:** *"describing what was learned or how the student changed is
not enough; the student needs to state how and why these changes impacted
them"* and *"how will this affect future learning, choices"*.

Your current reflection says what you learned. It needs to also say **what that
means for what you do next.** One extra sentence per point.

**Cheat sheet, Cii:** *"use the success criteria explicitly and weigh up
strengths and weaknesses for EACH Criterion used."*

Every single one of your nine criteria needs a strength AND a weakness. Not a
score, a weighing. My draft evaluation table already does this, but check every
row has both sides.

## 9. USE SUBHEADINGS

**Cheat sheet:** *"The students do not always adhere to the correct sections of
the report; using subheadings will help with organization."*

Label sections explicitly so the examiner can find each strand:

```
Criterion A: Planning
  Ai   Learning goal and personal connection
  Aii  Product and success criteria
  Aiii Plan for achieving the product

Criterion B: Applying skills
  Bi   ATL skills applied to the learning goal
  Bii  ATL skills applied to the product

Criterion C: Reflecting
  Ci   Impact on me and my learning
  Cii  Evaluation of the product against the success criteria
```

## 10. SUCCESS CRITERIA MUST BE SMART

**Handbook:** *"Success criteria must be specific, measurable, achievable,
relevant and Time bound (SMART)."*

Your criteria are specific and measurable but **not time bound.** Add a deadline
to each, or at least state when it was to be met by.

The handbook also says *"Criteria for success must assess the impact on the
student or the community."* Consider adding one criterion about impact, for
example whether someone else could use the tool and understand the result.

---

## What this changes in our files

| File | Change needed |
|---|---|
| `design/cover.pdf` | **Do not use in report.** Presentation only |
| `design/planner.py` | Delete "Writing the report" and "Process journal" rows |
| `REPORT.md` | Add strand subheadings Ai, Aii, Aiii, Bi, Bii, Ci, Cii |
| `REPORT.md` | Cut Criterion B from five ATL skills to two, go deeper |
| `REPORT.md` | Add justification sentence to each success criterion |
| `REPORT.md` | Add "so what" to each reflection point |
| `REPORT.md` | Remove any clickable links |
| `IMAGE_PLAN.md` | Every image must be large and legible. Drop the code screenshot |
| Bibliography | Separate document, not in the 15 pages |

---

## Page budget, 15 pages maximum

| Section | Pages |
|---|---|
| Ai learning goal and personal connection | 1.5 |
| Aii product and justified success criteria | 2 |
| Aiii plan for the product | 1 |
| Bi ATL for learning goal, critical thinking | 2 |
| Bii ATL for product, transfer | 2 |
| Ci impact | 2 |
| Cii evaluation against all nine criteria | 3 |
| Appendix, AI log | 1 |
| Spare | 0.5 |
| **Total** | **15** |

No cover page. No contents page. Bibliography separate.

---

## The single most useful line in either document

> *"The final level is decided strand by strand, best practice is to award a
> level for each strand and then come to a decision about best fit."*

You are marked **per strand**, not per criterion. There are seven strands. Make
sure each one is clearly and separately answered, with a subheading so the
examiner can find it. A brilliant Criterion A that forgets strand Aiii still
loses marks.


---

## What to tell Gemini, paste this

> IMPORTANT CORRECTIONS from my school's official cheat sheet and handbook.
> These override anything in the brief I sent earlier.
>
> 1. NO cover page and NO table of contents. They count against my 15 page
>    limit and the examiner does not want them.
> 2. NO hyperlinks anywhere. Examiners receive an image of the report, not a
>    file, so links are useless and the cheat sheet specifically complains
>    about them. Write any URL as plain text or leave it out.
> 3. Format is 12 point font, 2 cm margins, 15 pages maximum. The bibliography
>    is submitted separately and does not count.
> 4. Every image must be large and clearly legible at printed size. The
>    examiner sees an image of the page and cannot zoom in. Anything too small
>    is simply ignored and earns nothing.
> 5. Use explicit strand subheadings so the examiner can find each one:
>    Ai, Aii, Aiii, Bi, Bii, Ci, Cii. I am marked strand by strand.
> 6. In Aiii, the plan is for the PRODUCT only. Do not mention the learning
>    goal or writing the report, neither is assessed there.
> 7. In Aii, every success criterion needs a justification. Say why that
>    criterion was chosen, not just what it is.
> 8. In Criterion B, less is more. Use only TWO ATL skills, one for the
>    learning goal and one for the product, and go deep. Quote the specific
>    ATL skill indicator, for example "Revise understanding based on new
>    information", not just the cluster name "critical thinking".
> 9. In Ci, do not only say what I learned. Say how and why it changed me and
>    what it means for my future learning and choices.
> 10. In Cii, go through EVERY success criterion and weigh up a strength AND a
>     weakness for each one.
>
> My two ATL skills are:
> Learning goal: Critical thinking. Indicator: "Revise understanding based on
> new information."
> Product: Transfer. Indicator: "Apply skills and knowledge in unfamiliar
> situations."
