# Writing a catalogue entry

Add entries to `tactics.json`, then run `python3 catalogue/build.py`. Both HTML
files regenerate. Nothing in the HTML is typed by hand, so a wrong figure on the
page can only have come from a wrong field here.

## The rule that protects the whole project

A field is filled only when there is a source for it. Never estimate a number to
make an entry look complete. The empty visibility column is not a gap in the
work, it is the reason the work exists, and an examiner who sees invented
precision will discount every figure near it.

## Fields

| Field | Rule |
|---|---|
| `id` | lower case, hyphenated, must be unique |
| `name` | two or three words, the name a practitioner would use |
| `layer` | one of brand, language, pricing, structure, interface, story |
| `year` | first commercial use, not first academic description |
| `year_confidence` | documented, approximate, or uncertain |
| `mechanism` | the cognitive effect, one sentence, named if it has a name |
| `how` | two or three sentences on the operation. No adjectives |
| `ancestor` | the `id` of an older entry, or null |
| `ancestor_note` | what changed between the two. A link that says nothing is not a lineage |
| `origin` | who, when, for whom. Name the person if the person is known |
| `example_global` | one concrete case with a figure if a figure exists |
| `example_india` | one concrete case. Prevalence percentages come from ASCI 2024 |
| `potency.status` | published, contested, observational, untested |
| `potency.summary` | the number and its comparison. A figure with no control is observational |
| `potency.source` | author, year, journal. Not a web address |
| `visibility` | null until measured. Only this study fills it |
| `testable` | true only if it can be staged in one session, honestly |
| `india_status` | legal, grey, banned |
| `india_ref` | the specific instrument. Leave null if legal |
| `note` | optional. Use for contradictions and for entries that argue against the thesis |

## What each potency status means

**published** has a controlled comparison and a control group figure. Confirm
shaming at 22.1 per cent against a 17.3 per cent control qualifies.

**contested** has at least two credible studies that disagree. Charm pricing is
the model case and is kept deliberately.

**observational** has a commercial outcome and no control. Listerine going from
115,000 to 8 million dollars is real and proves nothing on its own, because the
advertising budget moved at the same time.

**untested** has no effect size anywhere. Most interface tactics are here, which
is itself worth stating: six are banned in India and the published evidence for
what they achieve is thin.

## Year, and why it is the hardest field

The year is the x axis of the final chart, so a sloppy year is a sloppy finding.

- Use first commercial use, not the academic paper. The decoy option is dated
  1982 only because its commercial history is undated, and that is flagged.
- Where the date is a range, take the midpoint and mark it approximate.
- Where attribution is folklore, mark it uncertain. Charm pricing is dated 1880
  with the till control story noted as poorly evidenced.
- A tactic with an uncertain year still earns its place. It is one noisy point
  on a scatter plot, not a broken entry.

## Counting towards the target

One hundred and thirty eight entries exist across seventy five company audits.
The target in the product goal was sixty, so the number is no longer the
constraint. Six layers have to hold whatever is added, and an entry that fits
none of the six remains the most valuable thing that could happen, because it
would mean the model is wrong and the model is the part being tested.

Three shapes have turned up often enough to be worth watching for:

- A rule that predates the practice. Eight entries are marked covered rather
  than given a lag, because the instrument was already on the books when the
  method appeared and the method ran anyway. Surrogate branding is now the
  clearest: Rule 7 of the Cable Television Networks Rules said directly or
  indirectly in 1994, and the method has run inside those four words for over
  thirty years.
- A rule whose trigger is absent at the only moment the method is used. Free
  entry conversion is the model case. Predatory pricing is prohibited in all
  four jurisdictions and every version requires dominance, which an entrant
  giving the product away does not have. Consideration as discount is the
  second: the European rule needs a search query and the American one needs a
  broadcaster, and the method has neither.
- A rule whose approval becomes a shield. Added in the Bayer file. The agency
  examines the question, decides the label need not carry a warning, and the
  decision then bars anybody harmed from arguing in court that it should have.
  The deeper the examination, the stronger the immunity, which runs against
  everything else in this collection.

## Grades, and the one that is easy to get wrong

An enforcement action a company denies and that has not been adjudicated is
graded alleged, not regulator. Nine findings carry that grade. Four of the five
Ticketmaster findings are alleged, because the only thing a court has decided
there is that the claims may be heard. Getting this wrong would turn the
catalogue into a press cuttings file.

## Future scope

Visibility is null in all one hundred and thirty eight entries. Eighty five are
testable in one session and eleven are live in a scenario, so the measured
subset will be small and has to be reported as a subset rather than as the
catalogue. The entries that operate over years will carry a measured visibility
of none permanently, which belongs in the report rather than hidden. Three
entries, litigation deterrence, liability partition and approval as shield, are
addressed to claimants rather than to buyers and can never carry a visibility
figure at all; that is recorded in their testable notes.

No tactic is now cited by no company. Invented condition, the 1921 Listerine
entry and the direct ancestor of nine others, was the last one standing and
went to Febreze in the Procter and Gamble file. Every entry in the catalogue
is attached to at least one audited company.

One dating question is open and should be settled before submission. Disguised
advertisement is dated 1998, from the online native advertisement. Procter and
Gamble was producing daily radio dramas to sell soap from 1933 and ran one of
them for seventy two years, which is the same method in a different medium
sixty five years earlier. The 1998 date describes when the method went online,
not when it started.

The Financial Conduct Authority published a randomised experiment on 20 June
2024 using an application it had built itself, with more than 9,000
participants. It measured what interface features do and did not ask anybody
afterwards what they had noticed. That is the best comparison available for
this work and the right thing to measure against. One further comparison now
exists and is less comfortable: a survey of 2,596 Indian shoppers published in
June 2026 reported that 81 per cent can identify a dark pattern when shown one
and 85 per cent were misled by one anyway. If that holds, recognition and
resistance are different measurements, and only the simulator can separate
them.
