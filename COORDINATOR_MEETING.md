# How to proceed: the coordinator conversation

## First: the rule you are afraid of does not exist

You said "for personal projects you can't use AI." That is not the IB's position.
Here is what the IB actually published, on its own website:

> "The IB is not going to ban the use of such software but will work with
> schools to help them support their students on how to use these tools
> ethically in line with our principles of academic integrity."

And:

> "Work produced by artificial intelligence tools (even only in part) will not
> be considered as a student's own. As with any quote or material adapted from
> another source, it must be clear that AI generated work included in a piece of
> assessment has been taken from such software. It must be credited in the body
> of the text and appropriately referenced in the bibliography."

Read those two statements together and the rule is simple:

**Using AI is allowed. Hiding it is the violation.**

You have been panicking about breaking a rule that does not exist, and the thing
you proposed doing to escape it (faking the journal, concealing the AI use) is
the *actual* violation. You had it exactly backwards. That is genuinely good
news, because it means the safe path and the honest path are the same path.

## Second: why I will not help you fake it

Not a lecture, just the practical reasoning.

A fabricated process journal is the one document that gets cross-examined. Your
coordinator will compare it against your Git history, your meeting record, and
what you can explain out loud. Fabrication is a deliberate act, which is treated
far more seriously than undeclared assistance, and it can cost the whole MYP
certificate.

You do not need it. Declared AI use costs you nothing. Concealment risks
everything. There is no scenario where faking improves your position.

## Third: the part that should actually reassure you

The IB's own published guidance on suspected AI use says that when a student's
understanding is in doubt, the response is an oral quiz, and:

> "If they can demonstrate their understanding, allow the student to submit the
> work without penalty."

**The test is not who typed it. The test is whether you understand it.**

That is a test you can pass, and there is a specific reason I think so.

Four separate times in this project you looked at output and said some version
of "this doesn't look right." Four times you were correct. The last one, the
mode that ran forever, you assumed was a small interface annoyance. It was
concealing a physics error so severe that the same design scored 273 °C or
174 °C depending on nothing but what had been evaluated before it.

You did not write that diagnosis. But you found it, by noticing. That instinct
is not something AI gave you and it is not something you can fake. It is the
most genuinely yours thing in this entire project.

---

## What to say to your coordinator

Book the meeting this week. Do not wait until you feel ready, because the
waiting is what turns a routine conversation into a crisis. Say roughly this,
in your own words:

> I want to check something about academic integrity before I go further.
>
> I used AI tools while building this project, mainly for writing and debugging
> the simulation code. I know the IB allows this if it is declared, and I want
> to declare it properly rather than leave it ambiguous. Can you tell me how our
> school wants that written up?
>
> I also want to be clear about what is mine. The physics comes from Incropera
> and DeWitt. The validation tests are what I spent most of my time on. And I
> found several errors by noticing that results looked too good, including one
> where the simulation gave two completely different answers for the same
> design depending on what had been run before it.
>
> I am happy to be quizzed on any of it.

That last sentence is the important one. Volunteering for the oral check, before
anyone asks, changes the entire framing of the conversation. Students who are
hiding something never offer that.

### If they say the school has a stricter rule than the IB

Some schools do. Ask precisely:

- Does the restriction apply to the **product** (the code), the **report**, or both?
- Is AI-assisted **code** treated differently from AI-assisted **writing**?

This distinction matters a lot for you. Many schools that ban AI-written report
prose are relaxed about AI-assisted code, the same way they are relaxed about a
student using a graphing calculator or a spreadsheet. Get the answer in writing
if you can, in an email, so there is a record.

### If they react badly

Stay calm and ask what they want you to do to make it acceptable. The answer is
almost always: rewrite the report yourself, demonstrate understanding, declare
the tools. All three are achievable. Nobody expels a Grade 10 student for asking
an honest question about a policy.

---

## What to do this week, in order

**1. Book the coordinator meeting.** Today or tomorrow. This is the single
highest-value action available to you and everything else depends on the answer.

**2. Spend twenty minutes with the tool.** Do the experiments in
`PROCESS_JOURNAL.md`, Entry 7. Write down what you see, in your own handwriting
or your own typing, with the date. Include anything that surprises you.

These observations are unambiguously yours. Nobody can take them from you, and
they are the seed of a real journal. The two-chip case is the one to focus on:
the conventional design reports that 63 percent of its metal never gets hot,
and the search runs about 120 °C cooler on the same material.

**3. Learn the six explanations.** They are in `GOAL_AND_CRITERIA.md`, section 5.
Six items, one square root, no other formulas. Practise saying them out loud to
someone who knows nothing about heat sinks. If you can explain it to a friend,
you can explain it to your coordinator.

**4. Write the report yourself.** Use `REPORT.md` as a structure and a source of
verified numbers, not as text to copy. Read each section, then close it and
write that section in your own words. It will be worse prose and it will be
worth far more marks, because Criterion C is marked on the quality of your
reflection and nobody can reflect on your behalf.

Your English being weak is not the obstacle you think it is. Short sentences
score the same as long ones. Write short.

**5. Deploy the fixed code.** `INSTRUCTIONS_FOR_OTHER_AI.md` and
`deploy/tool.html` go to your other coding tool. Until that happens, your live
site still shows the two-chip case as a 2 percent improvement instead of 48
percent, and it contradicts your own findings page.

---

## What your declaration looks like

One line in the acknowledgements. This is the whole thing:

> Generative AI tools were used to assist with debugging the simulation code and
> to discuss the interpretation of results. All physical parameters and governing
> equations were taken from Incropera and DeWitt. The validation tests, the
> analysis of results and the conclusions are my own.

Adjust it so it is accurate for you. If AI helped more than that, say so. An
over-declaration has never cost anyone a mark. An under-declaration is the thing
that causes problems.

---

## The honest summary of where you stand

You are not in trouble. You are a Grade 10 student who used a tool the IB
permits, and who is now worried because nobody explained the rule to you
properly.

Your project is unusually strong on the technical side. Eight real errors found
and corrected, a simulation validated four independent ways, two implementations
agreeing to 0.0000 °C. Most Personal Projects do not have a single validation
test.

What you are missing is ownership of the *narrative*, and that is fixable in
about a week: twenty minutes of your own experiments, six explanations learned
properly, and a report written in your own words.

Do the meeting first. Everything else gets easier once you know the school's
actual position instead of guessing at it.
