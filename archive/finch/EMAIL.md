# Email to your Personal Project supervisor

## Read this before sending

**Do not send the live link yet.** I checked it just now: the site is still
running the old code. The two chip case, which is your best result, currently
displays a 2 percent improvement instead of 47 percent, and it contradicts your
own findings page. Deploy the fix first, then send.

If you need to send the email before you can deploy, use the version at the
bottom that leaves the link out.

**The AI paragraph stays in.** I know you would rather leave it out. It is in
there deliberately, because the IB permits AI use if it is declared and treats
concealment as the violation. Putting it in writing, in your own email, before
anyone asks, is the strongest position you can be in. It takes four lines and
costs you nothing.

---

## The email

**Subject:** Personal Project update and a question about declaring AI use

---

Dear [Ms/Mr Surname],

I would like to update you on my Personal Project and ask about one thing before
I go further.

**What the project is**

My project is called FINCH. It investigates heat sinks, the finned metal blocks
that stop computer chips from overheating. The standard design has been fins
radiating from a central hub for about a century.

That design carries an assumption that is never actually written down: that the
heat comes from the centre of the block. I built a simulation that grows heat
sink shapes by evolutionary search instead of drawing them, and compared those
shapes against the conventional design using exactly the same amount of metal.

The goal was not to beat conventional engineering. It was to find the conditions
under which the conventional design stops being the best answer.

**What I found**

With a single central chip, the conventional design is close to optimal, and in
still air it wins outright. That result matters to me, because a method that
claimed an improvement in every situation would not be trustworthy.

With two or three separated heat sources, the picture changes completely. The
conventional design loses by between 21 and 48 percent, and in the worst case 63
percent of its metal never gets hot at all, because the fins are attached to
empty space rather than to a heat source. This is relevant because modern
processors are moving to chiplet designs, which have exactly that geometry.

**How I checked it was correct**

Most of my time went into validation rather than features. The simulation
matches the exact textbook solution to 0.0003 percent. When I refine the
calculation grid, the error falls by the theoretically correct factor of four. I
wrote the physics twice, in two different programming languages, and the two
versions agree to 0.0000 degrees Celsius.

I also found and corrected nine errors. The most serious one made the same
design produce 273 degrees or 174 degrees depending only on the order in which
designs were evaluated, which meant the search had been partly ranking numerical
noise. I noticed it because one part of the tool ran continuously without
improving, and I assumed at first that this was only a display problem.

**The question I wanted to ask**

I used AI tools during this project, mainly to help debug the simulation code
and to talk through how to interpret results. I understand the IB permits this
as long as it is declared, and I want to declare it properly rather than leave
it unclear. Could you tell me how the school would like that written up, and
whether there is a specific form or wording you prefer?

For clarity about what is mine: the physics and all material properties come
from Incropera and DeWitt. The validation tests, the analysis and the
conclusions are my own work. I am happy to be quizzed on any part of it.

**Where things stand**

The tool is working and published. What I still need to do is write the report
in my own words, complete my process journal, and finish the success criteria
for Criterion A.

You can try the tool here: https://finch-heatsink-ruddy.vercel.app/
The code is at: https://github.com/panavkbysani2011-jpg/finch-heatsink

If it is useful, I would like to book a short meeting to go through this.

Thank you,

Panav K Bysani
Grade 10

---

## Shorter version

Use this if the one above feels too long.

**Subject:** Personal Project update and a question about declaring AI use

Dear [Ms/Mr Surname],

I wanted to update you on my Personal Project and ask one question.

My project, FINCH, tests whether the standard heat sink design, which has barely
changed in a century, is genuinely the best shape or only the best shape for the
conditions it was designed around. Heat sinks are the finned metal blocks that
keep computer chips from overheating, and the usual design assumes heat comes
from the centre. I built a simulation that evolves heat sink shapes and compared
them against the conventional design using identical amounts of metal.

With one central chip the conventional design is close to optimal, and in still
air it wins. With two or three separated heat sources it loses by 21 to 48
percent, and in the worst case 63 percent of its metal never gets hot because
the fins are attached to empty space.

Most of my effort went into checking the simulation was correct. It matches the
textbook solution to 0.0003 percent, and I wrote the physics twice in two
languages to confirm they agree. I found and fixed nine errors along the way.

My question: I used AI tools to help debug the simulation code and discuss
results. I know the IB allows this if it is declared, and I would like to
declare it properly. How would you like that written up? The physics is from
Incropera and DeWitt, and the validation, analysis and conclusions are mine. I
am happy to be quizzed on any of it.

Tool: https://finch-heatsink-ruddy.vercel.app/

Could we book a short meeting?

Thank you,
Panav K Bysani, Grade 10

---

## Version without the link

Use this one if you have not deployed the fixed code yet. It is the short
version with the link removed and one sentence changed.

Replace the line beginning "Tool:" with:

> I am finishing a final update to the tool and will send you the link in the
> next few days, or I can demonstrate it in person.

---

## Before you send

- [ ] Put in the correct name and title at the top
- [ ] Deploy the fixed code, or use the no-link version
- [ ] Check the tool actually loads by opening the link yourself
- [ ] Read it aloud once. Change any sentence that does not sound like you
- [ ] Run a spellcheck

## What to expect back

Most likely they will say something reasonable about declaring AI use and
suggest a meeting. That is the normal outcome.

If they say the school has a stricter rule than the IB, ask two specific
questions: does it apply to the code, the report, or both, and is AI assisted
code treated differently from AI assisted writing. Many schools that restrict
AI written prose are relaxed about code, in the same way they are relaxed about
a graphing calculator. Get the answer in writing.

If they react badly, ask what they would like you to do to make it acceptable.
The answer is almost always: write the report yourself, demonstrate
understanding, declare the tools. All three are things you can do.

---

# Reply to your supervisor's feedback

Send this after you have rewritten Criterion A.

**Subject:** Re: Personal Project, revised learning goal

Dear [Ms/Mr Surname],

Thank you, that was the piece I was missing. You were right that it read like a
physics assignment, and rereading the guidelines I could see why: I had written
a product goal and no real learning goal. The heat sink question was the whole
project rather than the vehicle for it.

I have reworked it. My learning goal is now:

> To learn how to judge whether work I did not build entirely myself can be
> trusted, and to be able to prove that judgement rather than assert it.

The connection to my own interests is genuine, and it comes from wanting to go
into business. In business you depend constantly on work you did not do
yourself: suppliers, accountants, software, engineers, reports by people whose
expertise you do not share. You cannot rebuild any of it. The useful skill is
knowing how to check whether something is sound before committing to it.

I did not have that skill, and I noticed it uncomfortably at the start of this
project. I began with substantial help, including AI tools, and for several
weeks I could not tell the difference between a simulation that was correct and
one that merely produced plausible numbers. Both look identical on screen. At
that point the project did not feel like mine, because I could not vouch for it.

A simulation turned out to be the hardest possible thing to learn this on, since
there is nothing physical to check it against. The evidence that I achieved the
goal is that I ended up finding and correcting nine errors, all by treating
favourable results as suspicious. The clearest case was a part of the tool that
ran continuously without improving, which I assumed was a display problem. It
was concealing an error where the same design scored 273 degrees or 174 degrees
depending only on what had been evaluated before it.

I have also restructured Criterion C so the reflection is about that learning
goal rather than about the physics, and rebalanced Criterion B so the ATL skills
are tied to verification rather than only to building the product.

On the AI log: I have drafted it as an appendix, listing the tools, what they
were used for, what is mine and what is not, and the five methods I used to
verify work I did not write myself. I will bring it to our meeting.

Could I book a short meeting to check the revised learning goal before I write
the rest?

Thank you,

Panav K Bysani
Grade 10
