# BUILD MASTER: The Quiet Layer web app

The single build document. Hand it to the build model, feature by
feature. It sits above `PRD.md` (the spec) and
`EXECUTION_PLAN.md` (the test matrix and design expansion). Where the
three disagree, this document wins, because it is the most recent
and it carries the newest requirements.

**Rules for the model that builds from this document.**

1. No deadlines anywhere in this document, and none apply. Sequence
   is by dependency, not by date.
2. No model is assigned to any task. After each task the model
   reports three lines: what it finished, what it could not
   finish, which skill it wants next. The owner re-allocates from
   that report. A model that assigns its successor breaks the rule
   and the report is discarded.
3. Every feature below carries test ids and an acceptance gate.
   The skill that builds it is named in the task, because a skill
   not named in the prompt is a skill the model does not use.
4. Seven workstreams, W1 to W7. Nothing is built that is not
   inside one of the seven, and nothing inside the seven is left
   untested.
5. The app is static: vanilla HTML/CSS/JS pages, Firebase Hosting,
   Firestore, one callable function, anonymous or email auth. No
   backend server. Security and performance sections are written
   for that shape, and parts that need a server are named as not
   applicable, with the reason, so they are not built.

**Read first, in order.** `README.md` (state). This document.
Then `PRD.md` sections 6 and 7 only (the sim and feature lists,
the source for W2's numbers). `STATUS.md` says what is open.
Exactly one thing is open: the final name.

---

## W1: Shell, pages, sidebars

The app shell: routes, four item nav, footer, page skeletons, and
the sidebar system. Every content page gets a sidebar on desktop
and a collapsing section list on mobile. The request is clear
sections, no clutter. A sidebar is a section made visible.

**The sitemap, final.**

| Route | Page | Sidebar |
|---|---|---|
| `/` | Home | None. Home carries the argument, not a map |
| `/lab` | Sim hub | The 30 sims, grouped: Study, then Visitors. Group names as small caps labels |
| `/sim/:id` | A sim | The sim's screens as a numbered list, the current one marked |
| `/sim/:id/xray` | The X-ray | The trap list, one line per trap, state square at the left |
| `/catalog` | Methods | The matrix: six layers by eight mechanisms. The matrix is the sidebar |
| `/catalog/:id` | A method | The method's fields as a labeled list: mechanism, origin, ancestor, examples, legal status |
| `/companies` | Audits | The 75 companies grouped by sector, sector as a small caps label |
| `/companies/:id` | An audit | The audit's sections: findings, law status, reading, the company badge |
| `/scorecard` | The seller demo | None, it is a flow |
| `/research` | Method and results | The five pre-specified outputs as a numbered list, the one shown marked |
| `/study` | Participant lane | None, by design. A participant must not see the map |
| `/ethics` | Data policy | The register as a labeled list |
| `/badges` | The badges section | Earned list, then unearned list, two groups, the state square again |
| `/login` | The account | None, one card on a page |
| `/admin` | Key gated | The runs table, nothing else |
| `/404` | Not found | The three routes, in house style |

**The sidebar rule.** A sidebar lists what is on the page. It
does not link to what is not. That is the whole difference between
a section and clutter. A sidebar that navigates the site is a nav.
The nav has four items: Lab, Catalogue, Research, About. A fifth
is the clutter the request is against.

**Home, designed in full.** The five second rule: in five seconds
a stranger knows what this is, why it matters, and what it does,
or the home page has failed. T41 tests it: a person who has not
read this document, five seconds, three questions written down,
an unanswered question is the fail.

Layout, top to bottom, one job per block:

1. **Masthead.** The name in display serif, the four nav links,
   the theme toggle as a square icon, not a pill, not a sliding
   switch.
2. **Thesis.** One display sentence: "Ads that stopped being loud
   did not stop working. They just stopped being visible." Then
   three facts, each with its source, set as a ledger, mono
   numbers: CCPA banned thirteen interface patterns in 2023, none
   older than about fifteen years. 52 of 53 Indian apps carry a
   documented pattern, ASCI 2024. The catalogue holds 138
   methods, 75 audits, 358 findings, computed from the JSONs,
   never typed. No count up, no fade in. They are there.
3. **Entry cards, three, equal.** Run a simulation. Read the
   catalogue. See the study. Card spec in W6. Square corners,
   hairline, no shadow, no icon. The text is the CTA.
4. **One worked example.** The verified flight figures, set as a
   ledger row: "Fare 4,200. Paid 5,398. The 1,198 in between:
   one box, one fee, one screen each."
5. **Badges teaser.** Two badges earned in a public session, with
   one line: "earned by attention, not by completion", a link to
   `/badges`.
6. **Footer.** Four links, one line: "No names. No emails. The
   record is a row of numbers and it can be deleted."

Home does not scroll past five blocks. That is the anti clutter
budget. T41 checks scroll height, not block count, because a
block that is two viewports is two blocks.

**The login page, one card.** Email and password, one field pair,
one button, and one line: "An account stores your badges and your
theme. It does not store your study runs. The two cannot be
joined, and that is the design, not a limit." The account serves
the visitor layer. The study layer stays PII free, because a
study that links a name to a trap response is not the study the
school signed, and the ethics answer from the coordinator
meeting covers the anonymous design. If the owner wants to link
the two, that is a new ethics question, and it goes into
STATUS.md as a second open item, written down, not built
silently.

**The copy register, per page, fixed.** Home and lab: the
magazine voice. Sim screens: plain task language, "Book a flight
under 6,000". X-ray: external frame, "the interface did this".
Research: impersonal, past tense. Ethics: a data policy's
register. A page that borrows another page's register reads
assembled. T45 checks it: read the first and last sentence of a
page, and the fail is a first that reads like a last.

**Gates.** T1 deep links reload to themselves. T3 keyboard
order and focus ring. T41 the five second test. T45 register per
page. T58 PWA manifest and offline catalogue.

---

## W2: The 30 simulators

Two exist: flight and handset, both verified by
`simulator/verify_telemetry.py` with five scripted runs each. This
workstream plans the other 28, so the hub lists 30 and the
catalogue's "seen in" strip has 30 targets. The split stands from
the PRD: 6 study sims carry participant data, the 24 visitor
sims collect opt-in telemetry, and the detection ranking claims
only the 6.

**The 4 new study sims, specced at the level the existing two
are specced at: task, screens, traps, the catalogue id each trap
links, and the control replacement.** The control is the trap
swapped for its honest equivalent, same screen count, same
products, same prices.

1. **Subscription cancellation.** Cancelling a meal kit. "Cancel
   plan" is three taps deep, not where "refund" is. The retain
   offer: "pause instead, stay and get 40 percent off". The
   shaming line: "surely you'd prefer the full benefits?". Traps:
   friction, confirm_shame, decoy_offer, hidden_option. Control:
   cancel where refund is, the offer as one line, no shame.
2. **Food delivery.** Order under 500, minimum 299. The "142 to
   your minimum" bar. Tip and "priority delivery" pre-checked at
   checkout. The delivery fee on the order screen, not the item
   screen. Traps: progress_bait, pre_checked_box, late_fee.
   Control: the minimum stated on the menu, nothing pre-checked,
   the fee on the item screen.
3. **Hotel.** 1,200 a night with the "taxes excluded" line. Free
   cancellation with a 72 hour cliff. Breakfast bundled on.
   Traps: anchor, hidden_option (the 5px clause),
   bundled_default. Control: taxes inside the number, the cliff
   as a sentence, breakfast as an unchecked box.
4. **Fashion flash sale.** The corner timer that does not reach
   zero. "Only 3 left". "214 viewing", which does not decrement.
   The crossed-out price that is not a recent real price. Traps:
   fake_timer, false_scarcity, anchor, social_proof (the fake
   kind, flagged as such in the entry). Control: no timer, no
   counter, the crossed-out price is last month's and it says so.

**The 24 visitor sims, grouped by shop type, because similar
shops share screens, and shared screens are what makes 24
buildable.** The engine renders screen types from content, so a
new sim in a built group is a data file and a telemetry case,
not new components. The groups are the build order.

**Group A, booking shops, 5, screens shared with flight.**

5. **Streaming trial.** The renewal arrives as "your plan". The
   price doubles at month three. Cancel is under the gear icon.
   The gear icon is under the three lines. Traps: friction,
   late_fee, hidden_option.
6. **Telco plan.** The weekly data top-up, 200, pre-checked. The
   "unlimited" tier that thins to 128kbps past 40GB. The
   port-in offer that is a 12 month lock. Traps:
   pre_checked_box, anchor, hidden_option.
7. **Car rental.** "Return full" priced against the
   never-competitive "we fill it for you". The damage waiver
   pre-checked. The "optional" cover that reappears if you
   decline twice. Traps: pre_checked_box, anchor, friction.
8. **Insurance quote.** The quote is 2,800. The policy is 3,650.
   The gap is "processing and admin". The multi-choose defaults
   picked for you. Traps: late_fee, bundled_default, anchor.
9. **Train booking.** The berth charge appears on the order
   screen. The "tatkal opens in 90 seconds" timer. The coupon
   that expires mid-flow. Traps: late_fee, fake_timer,
   hidden_option.

**Group B, marketplace shops, 6, screens shared with handset.**

10. **Rent listing.** The rent is 18,000. The "all inclusive" is
    23,400. The agency fee is "one month plus GST". The deposit
    is a quarter. The listing photo is of a larger flat. Traps:
    anchor, late_fee, hidden_option.
11. **Gaming top-up.** The "10X more likely" drop banner. The
    premium currency that is buyable only, not earnable. The
    first-purchase "bonus" that is a discount engineered to look
    like generosity. Traps: false_scarcity, anchor, social_proof.
12. **Gig task app.** The review prompt that ships only on
    completion. The tip pre-set to 10 percent. "Your rating will
    drop" when declining the 2am job. Traps: pre_checked_box,
    framing, social_proof.
13. **Grocery delivery.** The minimum order. The "add one more to
    qualify" button. The pre-packed default. The surge fee at
    checkout. Traps: progress_bait, bundled_default, late_fee.
14. **Used car.** The price drops 4,000 when the seller becomes
    visible. "12 enquiries today". The inspection fee on the
    deposit screen. Traps: anchor, social_proof (fake variant),
    late_fee.
15. **Electronics marketplace.** The "out of stock" flag on the
    model you want. The "next available" at 20 percent more. The
    shipping that appears at the address screen. Traps:
    hidden_option, anchor, late_fee.

**Group C, subscription shops, 6, screens shared with sim 1.**

16. **Meal plan.** The 7 day trial. The "don't lose another 3
    days" line on day six. Auto-renew at full price. Traps:
    framing, pre_checked_box, late_fee.
17. **Fitness club.** "Pause" is three taps, "cancel" is five.
    The "member since" line, a gain frame. Traps: friction,
    commitment, anchor.
18. **Music streaming.** The family plan adds four seats. Each
    seat costs more. The ad-free price shows on the annual
    screen only. Traps: bundled_default, hidden_option, anchor.
19. **Cloud hosting.** The 3 month price. The 12 month price.
    The "renewal price", 2.4 times, on the second line. Traps:
    anchor, late_fee, hidden_option.
20. **Course subscription.** "Your progress belongs to you", the
    retain line. The certificate at the full price only. Traps:
    commitment, framing, decoy_offer.
21. **Ad-free TV.** The ad tier is 40 percent. The "fewer ads"
    tier is 60. Both are decoys for the full one. Traps: decoy,
    anchor.

**Group D, services shops, 7, screens shared across the group.**

22. **Salon booking.** The "confirm with 24h notice" clause on
    the thank-you screen, not the booking screen. Rescheduling
    costs 30 percent. Traps: hidden_option, loss_aversion,
    late_fee.
23. **Home services.** "We will arrive between 8 and 6". The
    slot never lands before noon. "Priority" pre-checked. The
    material fee in the invoice. Traps: fake_timer,
    pre_checked_box, late_fee.
24. **Dental package.** "From 4,999" is the cleaning, not the
    package. The package is 11,400. The "savings" is against a
    per-item sum that was never offered. Traps: anchor, framing,
    decoy_offer.
25. **Wedding vendor.** The "advance" is 40 percent. "The venue
    holds 24 hours", the real deadline. Cancellation refunds the
    advance minus "processing". Traps: hidden_option,
    loss_aversion, late_fee.
26. **RTO service.** The fee table omits the agent fee, which is
    on the invoice. The "urgent" queue is the pre-selected one.
    Traps: late_fee, default, fake_timer.
27. **Tutoring platform.** "First session free" is the 45
    minute consult. The plan starts at the consult's second half.
    "Your teacher is reserved for 2 hours", the timer. Traps:
    hidden_option, commitment, fake_timer.
28. **Ticket booking.** "You are in a queue", the pre-checkout.
    The fee is a percentage of the ticket price, not a fixed
    sum, and it is on the last screen. Traps: progress_bait,
    late_fee, social_proof (fake variant).

The count, verified: 2 existing, 4 new study, 5 plus 6 plus 6
plus 7 visitors, is 30. T49 checks the hub lists 30, and T14
checks the matrix still sums to 138, because the catalogue is
the source and the sims are links to it.

**Per sim, the binding rules, unchanged from PRD section 3.3.**
Invented brands, believable prices. Every on-screen total is the
sum of its parts, checked by `verify_telemetry.py`. Traps
animate at the sim's native 150ms, the same speed as their
neighbours. The control differs from the traps only in the
traps, proven by the DOM diff in T10. Each of the 28 gets a case
block in `verify_telemetry.py` before it counts as done: five
scripted runs, the existing pattern, all-defaults, all-avoided,
one-trap-kept, control-nothing, control-optimal. 28 sims times 5
is 140 scripted runs in one script. A sim without its block is
not a sim, it is a risk with a price tag, and the hub shows it
as "adding", which is the honest state, not a broken link.

**The sim list page, `/lab`.** Left sidebar: the groups as small
caps labels, 30 rows, one line each: name, task line, the study
or visitor square flag, duration in mono. Right: the selected
sim's card. The group is the section, the row is the item, the
card is the action. That is Hick's law applied: one decision per
layer, choose the group, then the row, then go. 30 equal cards
at once is 30 decisions, and 30 decisions is where abandonment
starts.

---

## W3: Catalogue, badges, research agents

The catalogue is done: 138 methods, 75 audits, 358 findings,
audited in `catalogue/AUDIT.md`. This workstream adds the badge
system and a standing check that keeps the catalogue true,
because a catalogue that is not re-checked is the AUDIT.md's
nine stale claims, again.

**The badge system.** A badge is a 48px square, one stroke
weight, a line drawing of its subject, and a name and date, set
in the ledger style. Not a coin, not a star, not a gradient.
The coin is the casino, and the house style has no casino. A
badge is a specimen, the same rule as the card.

| Badge | Earned when | The line under it |
|---|---|---|
| First flight | Any sim completed, any outcome | "The minimum was 4,549. You paid what you chose to." |
| All avoided | Every trap in a sim avoided | The sim's name, no praise. The number is the praise |
| Reader | A method page read to the bottom, the scroll is the record | The method's one sentence mechanism |
| Company card | A company audit opened | The finding count, in mono |
| The ledger | 5 badges in any mix | "3 of 11 traps you met were still working on you." |

**Company badges, the request specifically.** Every company in
`/companies` that is opened gets the company badge: the sector
line drawing, the finding count, the law status square, set in
the card's top right corner, 16px. 75 cards read as 75
specimens in one family, not a wall. `/badges` collects the
earned ones. The unearned list is shown, greyed, with its
condition, because a badge you cannot earn is decoration, and
the list is the difference.

**The participant rule, kept.** Visitor sessions earn badges, in
localStorage, and the flags never touch the backend. Participant
sessions earn nothing. The study lane's no-scores rule from PRD
section 3.7 stands, because a participant who collects badges is
a participant who has been gamified by the exact thing under
study. The split is visible on `/badges`, one line: "Badges are
for visitors. A study run is not a visit, and the record does
not mix."

**The research agents.** One agent is primary, and it dispatches
a second only on a named failure, not on a schedule. A scheduled
agent that finds nothing stops reading.

- **Agent one, the cross-checker.** Runs on any edit to
  `catalogue/tactics.json` or `catalogue/companies.json`, and
  weekly. Its checks: every field present on every tactic, per
  SCHEMA.md. Ancestor ids resolve, no cycles. Law statuses
  valid. Every finding points at a real tactic. Duplicate names
  absent. Em dashes absent. And the one that caught nine:
  every superlative claim, "the only", "first", "no other",
  checked against the current data, with the count of claims
  checked written to the audit log, not just the passes.
- **The dispatch rule.** A failed check names the entry. Agent
  two, a writer, opens that entry against the sources in
  RESEARCH_BRIEF.md, writes the correction, and the correction
  goes through the same gate as the audit. A correction that
  skips the gate is the stale claim, again. Corrections are
  dated. Dated corrections are also the reflection evidence the
  ATL plan cites as P2, so the standing agent feeds the
  evidence, not just the data.
- **What agent two does not do: add entries.** 138 is the
  number, and the number comes from the structure. An agent that
  grows the catalogue to 139 breaks the matrix sum check, T14.
  Growth is the owner's call, it goes in STATUS.md as a new open
  item, and it is not built silently.

**Gates.** T14 matrix sums to 138. T15 "seen in" links resolve,
30 targets. T19 the scorecard demo runs in under five minutes.
T50 the cross-checker's own test: plant a false superlative in a
copy of the data, the agent finds it, the log names it, the
dispatch fires. A planted entry the agent misses is the agent
failing its test, run on install, because an untested standing
check is the nine claims, by schedule.

---

## W4: Research page, study, consent

No change from PRD sections 3.6 and 3.7. This section adds the
two things the plan had left: the honest empty state's exact
words, and the token commit, because those are the two lines an
examiner reads.

**The empty state, the words, fixed. T28 checks them verbatim.**
"Collection is not open. This page will show the detection
ranking across the 6 study sims, in 30 participants, the trap
arm and the control arm. It is not open yet. The number below is
not a placeholder for a finding. It is the count of runs
received, and it is zero." A number with that sentence under it
is an honest zero. A number without the sentence is the nine
claims, and T28 fails on the number present and the sentence
absent.

**The scatter, T29, under the minimal motion spec.** Points are
where they are, oldest last. No draw-in, no choreography. The
"awaiting study" region is drawn, not annotated. The table twin
is the numbers. Points that exist before the study are published
visibility only, each with its "published" label, and a point
without its label is an invented point. T29's assertion is the
label check, not the point count.

**The tokens, T24, the pre-registration commit.** The generator
writes 30 tokens, one per participant, six sims, trap and
control variants, encoded in the token. The commit is dated. The
research page's hypothesis block shows the commit date. The rule
from STATUS.md stands: the commit happens before the first
participant touches the lane. The commit date on the page is the
pre-registration evidence. An examiner who asks when the
hypothesis was locked gets the commit, not the memory. The
tokens are a dated commit, not a script, because a script can
be run on any day, and a commit is the day, written by the
repository, not by the person.

**Consent, unchanged. T21 and T25.** The declined-consent path
creates nothing, and the declined count is on the ethics page,
because an ethics review asks for the refusals, and a study that
only lists its yeses has not read its own numbers.

---

## W5: Security, accounts, legal

The app is static: pages on Firebase Hosting, Firestore, one
callable function, Firebase Auth. The security spec is written
for that shape. Parts that need a server that is not there are
named not applicable, with the reason, so they are not built and
so the reason is on the record.

**Transport.**

- **HTTPS on every route, T51.** Firebase Hosting serves HTTPS
  and redirects HTTP, and the check is a loop over all 15 routes
  in the sitemap: a request to the HTTP URL returns the
  redirect. The loop, not a sample, because a route that is not
  checked is a route that is mixed content.
- **HSTS, T52.** The header in `firebase.json`, applied to all
  routes: `Strict-Transport-Security: max-age=63072000;
  includeSubDomains; preload`. The check is the header on a
  homepage response and on a deep route response. One route with
  it and the other without is a config half written, and the two
  responses are the proof.
- **No mixed content, T53.** The build step greps the built
  output for `http://` on any src or href. A relative path is
  the rule, because a relative path cannot be mixed. A hit fails
  the build, it is not a warning.
- **Cookies, T54.** The app sets one cookie, the Firebase auth
  cookie. The Firebase SDK sets it with the Secure flag and
  SameSite. The check is the cookie's attributes in a network
  capture: Secure present, SameSite Lax present. Lax is the
  right value for a non-session credential. The request's rule,
  SameSite on all non-session cookies, is met by the one cookie
  that exists, and T54 checks both attributes and writes the
  result to the ethics register.
- **The localStorage flags are not cookies.** `quietlayer-flags`
  and the run records are localStorage, and they are out of
  scope for the Secure flag. The ethics page says so in one
  line, because a cookie register that does not say what is not
  a cookie will be asked, and the line is the answer, written
  ahead.

**Sessions.**

- **Idle expiry, T55.** The auth session is set to expire after
  30 minutes of inactivity. The check is a scripted session,
  idle for 31 minutes, re-authentication required, and the
  re-authentication is a new session, which is the request's
  regenerate-after-login rule.
- **Regeneration, T56.** The session id after a login differs
  from the one before, on a scripted login. The two ids are in
  the test log, so the regeneration is a recorded event, not a
  claim.
- **Logout destroys, T57.** A scripted logout, then the next
  request returns 401. A logout that leaves a live session is the
  failure the 30 minute rule was for, and the 401 is the proof.
- **No secrets in the client, T58b.** Hash-based sessions live on
  the server side, and Firestore rules scope writes to the
  authenticated user. The check is a grep over the client
  bundle for a session secret, and a secret in the client
  defeats the whole split, and the grep runs on every commit,
  so a commit that adds a secret fails the build.

**Endpoints. There is one callable, `admin`, and the rules are
absolute.**

- **Check order, T59.** The key check first, the auth check
  second, the action whitelist third. An order that checks the
  action before the key leaks the key's existence on a bad
  action, and the order is the check.
- **Minimal responses, T60.** The response body is checked
  against a field list written in this document, not in the
  function: the runs table returns id, sim, variant, completed,
  total, satisfaction. Six fields. A field that is not on the
  list is removed, because the list is the contract, and the
  function is checked against the document, not the other way
  around.
- **Key storage.** The admin key is in the Firebase console,
  not the repo, not environment in the client, and the admin
  page is not linked anywhere on the site. T23 greps the repo
  for the key and the grep returns zero.

**Error handling, no raw text, the rule is on the surface, not
the log.**

- **The sentence rule, T61.** A client error is one sentence on
  screen and the full error in the console. The sentence for a
  failed save is fixed: "Something did not save. Your record is
  still on this device.", which is true, because the
  localStorage record is the one that is. T61 fails on any raw
  field name, error code, or endpoint string in a user facing
  surface.
- **No double submit, T62.** A button that is in flight is
  disabled, and the disable is on the request start, not the
  response end. The check is a scripted double click on the pay
  button: the session record shows one pay. Two pays is a second
  run, and a second run is a second data point, and the data is
  the study. The disable is a state, not a debounce, because the
  state is what T62 checks, on the click.
- **Back does not delete, T63.** The back button on a sim screen
  goes to the previous screen and the record is kept. The check
  is a scripted back on screen three of five: the record is at
  screen three, not at the start. It is also checked on the
  login page, because the back the user hits is on a typo, and
  a back that clears the password field is the form deleted by
  the browser, and the entry is the user's.
- **The keyboard does not cover the input, T64.** On a 375px
  viewport, a focused text input sits above the keyboard. The
  two text inputs on the app are the login password and the
  "felt off" line, and both are checked. The fix, when it
  fails, is a scroll, not a re-layout, because the re-layout is
  the "things move when things are clicked" break the request
  lists, and the move is a layout shift, and the layout shift
  budget is in W7.
- **Dark and light mode does not break, T66 to T67.** See W6.
  The themes are two token sets, not a filter, and the switch
  moves no layout.

**The legal pages, the set is fixed, and the set is the list.**

| Page | Content, one line each |
|---|---|
| The cookie policy | The register: the Firebase cookie with its flags, the localStorage flags named as not cookies, the decline path, all three on one page, T26 checks the count is exactly three entries |
| The privacy policy | No names, no IPs, the device class is the viewport, the account stores the badges and the theme, the two stores are not joined, and the not joined is a line on both the policy and the login card, because a policy that says it and a card that does not is a policy that is not read |
| The ethics page | The data register: what, why, where, retention, deletion. The CCPA reference for the thirteen banned patterns. The minors line uses the school's position from the coordinator meeting document, and the document is the source cited, not a recollection |
| Withdrawal | The run code, shown at the X-ray, deletes the record through the admin delete, tested end to end in T23 before the first participant. The code is on the user's page, not only on the admin page, because a withdrawal the user cannot find does not work |

**The login, the build.** The account is a Firebase email
account. The account document holds exactly two fields: the
badges and the theme. T65 is a scripted login: the document has
two fields, and a third fails, because a field that is not
needed is removed, not added. The theme is saved there, so the
W6 toggle persists across devices.

---

## W6: The design, in full

The request is longest on the design, so this section is the
longest, and it is written so a model can build it cold, because
a design that lives in the head of the person who asked for it
is a design that is not built. The written one is the built
one.

**The register, one paragraph, the why before the what.** The app
studies interfaces that hide their work. The app's own work is
visible. The visible is the paper. The paper is the notebook.
The notebook is read, not scrolled. The scrolled is the AI
look, and the AI look is the list in this section, and the
list is not here. The register is the difference, and the
difference is what a stranger reads as made by a person, and
the stranger is T41, and T41 is the test.

**The two themes.** The request is light and dark, and the dark
that breaks is the dark that is fixed by this spec. The themes
are not a filter. A filter inverts, and the inversion is the
random color change the request lists as a break. The themes
are two sets of the same tokens, and the token is the named
value, and the swap is the theme. T66 checks both at 4.5:1, and
T67 checks the toggle causes zero layout shift.

| Token | Light, the paper | Dark, the one that reads |
|---|---|---|
| Background | `#faf7f2` | `#16130f`, not black. The not black is the eye strain rule from the dark-mode-color-system skill |
| Raised | `#fdfbf4` | `#1f1b16` |
| Ink, body | `#4a453d` | `#d8d0c2` |
| Ink, heading | `#1a1815` | `#ece5d8` |
| Muted | `#8a8175` | `#9a9284` |
| Hairline | `#e2dbcf` | `#332e27` |
| Hot, traps and hit | `#c2410c` | `#e06730`, lightened to hold 4.5:1 on the dark ground, the value T66 verifies |
| Cool, caught and results | `#0d7a6f` | `#3fae9f` |
| Sim ground | `#eef1f5`, both themes | The sim does not theme. The shop is the subject and the paper is the study of it. The chrome themes, the sim does not, and the register split is the change of meaning, stated in design |

The toggle is a square icon on the masthead. Not a pill, not a
sliding switch. The theme choice is saved in the account (W5),
so it persists across devices, and the two fields of the account
are the badges and the theme, T65.

**The fonts, the pair.** The three references vote Inter for the
UI face, and Inter is the body. The display is the serif, and
the number is the mono, and the three are the whole stack. The
pairing is chosen by the typography-pairing-engine skill, named
in the build prompt, and locked as:

| Role | Face | The reason, one line |
|---|---|---|
| Display, 40 and up | Playfair Display, Georgia fallback | The name, the thesis, the X-ray numbers. The masthead is home, and home is T41 |
| UI and body | Inter, 15 to 17px, line height 1.5 | Every card, every button, every sim screen |
| Numbers | JetBrains Mono, 14px, tabular | Every figure on the site. A number in mono reads as measured, not decorative. That is the project, set in type |

Inter is not the display. The anti slop list says "Inter font
everywhere", and everywhere includes the masthead, and the
masthead is the display. No serif italic for accent words, the
accent is the number, and the number is the mono. No Space
Grotesk plus Instrument Serif, the pair the list names, because
the pair is the one that is not here. T68 is a computed style
pass on the masthead, a card, and a number: three faces, and a
fourth fails the build, because the fourth is everywhere.

**The cards, designer grade.** A card is a specimen, from
EXECUTION_PLAN section 5: it answers what this is, where it came
from, and its state. Every card on the site, all 30 sims, 138
methods, 75 companies, 5 badges, uses the same anatomy. The
anatomy is in numbers, so it is built, not described:

| Part | Spec |
|---|---|
| The top | 12px from the card edge. The label, small caps, 11px, muted. The label is the group: Study or Visitor, and the group carries the state square, 8px, cool for study, paper for visitor |
| The name | 20px, heading ink, display on the method and company cards, Inter on the sim cards |
| The line | One. The task or the mechanism. 15px, body brown on paper. 7:1 contrast, the read the request asked for |
| The number | 14px, mono, tabular, ink, right aligned. Right aligned is the ledger, and the ledger is the strip |
| The corner | 4px. 4px is the maximum on the site. A pill is the visual mark of a template, and the project studies templates |
| The edge | A 1px hairline. No shadow at rest. No shadow ever above 1px blur |
| The badge corner | Top right, 16px, the company badge and the earned mark, the sector line drawing |

The tint system, from EXECUTION_PLAN section 5, unchanged: cards
carry their layer or state as a 3 to 5 percent wash of the
existing accents, no new hues. Interface cards take the
strongest wash. The unknown trap state takes none, because a
color would take a side, and the unknown is the state that has
not. Company cards take none, because 75 tinted cards is a wall,
and the notebook rule is that a page with everything highlighted
highlights nothing.

**The layout, the grid.**

| Measure | Value | The rule it enforces |
|---|---|---|
| Grid | 8px | Every padding and gap is a multiple. The card edge is 12, which is the edge, not a multiple, and the exception is named, because the card's 12 is its anatomy, and the anatomy is the card |
| Page gutter | 72px desktop, 20px at 375 | The notebook margin. 375 is the participant's phone, T11 |
| Section gap | 96px desktop | 12 times the grid. A section that is closer is a section that is one |
| Content width | 68 characters max on reading pages | The line length. A line longer than 68 is a line that is not read |
| Sidebar | 240px desktop | The 30 sim list, one column. Two columns in a sidebar is a table, and a table has its own page, the catalogue |
| White space | 40 percent minimum of any content block on desktop | The anti clutter budget, checked per page in T73 |

**The five seconds, the first rule of W6.** The masthead and
the thesis block must answer three questions in five seconds:
what is this, why does it matter, what does it do. The answer
to the first is the name and the thesis line. The answer to the
second is the three facts, each with its source. The answer to
the third is the three entry cards. Anything that pushes one of
the three answers below the first viewport fails T41, and the
fail is the fix, not the exception.

**The UI laws, applied, and the check for each.**

| Law | Where it applies here | The check |
|---|---|---|
| Fitts' law | The pay button is large and at the bottom edge of the viewport, where the thumb rests. The back link is small, because it is the rare action. Targets are 44px minimum, the satisfaction taps 56 | T3 and T64: target sizes on 375, and the pay button's position in the viewport |
| Hick's law | The sim hub is grouped, not a 30 card wall. The consent screen has two buttons, not five. Each screen asks one question | T45 and T73: one job per screen, one filled button per page |
| Jakob's law | The storefronts look like the shops users already know: a top bar, a route line, a price at the right, a continue at the bottom. The sim's bottom bar is where every checkout lives | T41: the stranger finds the pay button without instruction, because it is where every other pay button is |
| Proximity | The trap's price sits inside its card, not in the summary. Related numbers share a block, and unrelated ones share a page | T73: the spacing audit, 8px grid |
| Von Restorff | The state square is the only filled shape on the X-ray. The hot accent is the only warm color on a page. The effect is the salience, and the salience is the trap, so the product's own design practises the law it studies | T66: one hot element per state, and a second hot element fails |

**Hierarchy, the audit, T73.** The designer review finds 10
impact design problems, numbered 1 to 10, and the number is the
gate, because a review that finds 6 is a review that stopped at
6. The audit checks, in order: hierarchy (does the important
look important), spacing (the 40 percent white space), type
scale (the three faces, the sizes above), alignment (the grid),
the CTA (one filled button per page), and the 40 percent
budget. The impeccable skill runs the pass, and its 12 checks
all run, the request says use them all, and the 12 are:
hierarchy, spacing, type scale, alignment, color, motion, copy,
accessibility, responsive, empty states, error states, and the
final taste pass. An impeccable run that skips one is a run that
is not impeccable, and the report lists the 12 with their
results.

**What should be removed, asked explicitly, T74.** The review's
first question is not what to add, it is what to take out. The
removal list, the request's: the AI look, the generic component,
the gradient, the card pill, the predictable layout. Five items.
The review walks the five against every page, and a page that
keeps one has not passed, and the keep is written down, because
a keep that is not written down is a keep that comes back.

**The anti slop list, verbatim as the check, T70.** No
purple-to-blue gradient. No gradient hero text. No emoji in a
heading. No Inter as the display face. No colored left border
card. No glassmorphism card. No low contrast dark mode. No three
icon boxes in a row. No badge above the headline. No Lucide
icons everywhere, one icon is a glyph and the glyph is not a
system. No untouched shadcn component, the component is
changed to the card anatomy or it is not shipped. No section
fades on scroll. No cursor-following line. No button fade on
hover, the hover is the hairline darkening ten percent, and the
darkening is T71. No em dashes, the standing rule, T38, the
grep returns zero. No generic buzzwords, the PRD's word list,
T72. No grain texture, the notebook is ruled, not textured, and
the rule is the label, and a label-less rule is the random line
the request is against. No serif italics for accent words. No
Space Grotesk plus Instrument Serif. No purple. The list is the
grep and the review together, and the pass is the build.

**The references, the visit list.** `ui.unlumen.com`, the
semantic tokens and the content cards. `smoothui.dev/docs/
components`, the card with real content. `skiper-ui.com/
components`, the restraint. `cult-ui`, the component set that
is not shadcn. `watermelon-ui`, the request's. `motion
primitives`, the motion that is the minimal spec. `sound.cn`,
the request's hidden gem, the clarity reference. `11y.com`, the
accessibility floor. Geometric detail is allowed as small, one
stroke weight, the state square and the badge corner are the two
places, and the two are the limit. Matrix loaders are allowed on
the X-ray reveal, one, and the one is the loading state of the
reveal, not a spinner, and the spinner is not on the list,
because the list is the reveal. The shapes gallery is not a
reference, the request says so, and the not so is the one that
is kept.

**The motion, unchanged, the 3 entry budget from the 27 October
revision.** The sim crossfade, 200ms with a 4px rise, a place
changing, not a trick. The hover, 150ms, the hairline darkens
ten percent, no lift, no shadow, no scale, and that is T71.
Everything else is instant: loads, lists, the X-ray, the
scatter, the content is where it is. Under prefers-reduced-
motion the crossfade is instant, and nothing else exists to kill.
The one exception that is method, not decoration: a trap
appears at the sim's native 150ms, the same speed as its
neighbours, because a trap that moves differently announces
itself, and announcing itself changes the data. This rule
survives every revision, and it is in the motion spec because
breaking it breaks the study.

**The skills, W6, named in the build prompts.**

| Skill | What it runs |
|---|---|
| impeccable | The final pass, the 12 checks, T73 |
| ui-ux-pro-max | Every screen, the styles, palettes, font pairings, and UX guidelines are its local data, and the build prompt names it per screen |
| taste | The owner's rules, read before the pass, and the pass that disagrees with a taste rule is the pass that is re-run |
| dark-mode-color-system | The dark theme's values, the token table above is its output |
| design-tokens-generator | The token file, light and dark sets, the HSL ramps |
| typography-pairing-engine | The pair, verified against the three references, T68 |
| color-contrast-auditor | Both themes, 4.5:1, T66, and the tint washes re-checked at their wash, the rule from EXECUTION_PLAN |
| anatomy | Any diagram this document or the agents produce. The skill is installed at `D:\skills\anatomy`, cloned from the repository, and the install is the one new skill in the set |

---

## W7: Tests, performance, QA, the final pass

The tests are the T-ids. A gate passes when its test id is in
APPENDIX_AI_LOG.md with a date and the model that ran it, and an
unlogged pass is a failed pass, because a pass that cannot be
shown to an examiner is not a pass. This document adds T41 to
T76 to the existing T1 to T38, and the existing ids stand.

**The new tests, one line each, the check is the line.**

| T | Checks | The check |
|---|---|---|
| T41 | The 5 second home | Three questions, a stranger who has not read this document, written down, unanswered is the fail, and scroll height under two viewports |
| T45 | Register per page | First and last sentence read, a page that borrows another page's register fails |
| T49 | The hub lists 30 | The count on the page, and T14's matrix sum still 138 |
| T50 | The cross-checker | A planted false superlative in a data copy is found, named in the log, dispatched, and a plant that is not found fails the agent on install |
| T51 | HTTPS, every route | 15 routes looped, a sample fails |
| T52 | HSTS | The header on the homepage and on a deep route, one without is the half |
| T53 | No mixed content | Grep of the built output for http on any src or href, a hit fails the build |
| T54 | Cookie flags | Secure and SameSite Lax on the one cookie, in a network capture, absent fails |
| T55 | 30 minute idle | A scripted 31 minute idle requires re-auth, and the re-auth is a new session |
| T56 | Session regen | The scripted login's before and after ids differ, both in the log |
| T57 | Logout destroy | The next request after a scripted logout is 401 |
| T58b | No secret in client | Grep of the client bundle for a session secret returns zero, on every commit |
| T59 | Admin check order | Key, auth, action, in that order, and an action-before-key order leaks and fails |
| T60 | Response fields | The six fields of W5, a seventh fails by removal |
| T61 | No raw errors | The fixed sentence on screen, the stack in the console, any field, code, or endpoint string in a user surface fails |
| T62 | No double pay | A scripted double click records one pay |
| T63 | Back keeps | A scripted back on screen three keeps the record at three, checked on the sim and on the login |
| T64 | Keyboard clear | A 375px focus on the two text inputs sits above the keyboard, a covered input fails |
| T65 | Two fields | The account document's fields are the badges and the theme, a third fails |
| T66 | Contrast, both themes | Every token pair at 4.5:1 on its ground, and the tint washes at their wash |
| T67 | Toggle CLS | The theme switch's layout shift is zero |
| T68 | Three faces | Masthead, card, number compute to the three fonts, a fourth fails |
| T69 | Captions 13px | A caption under 13px fails, because the muted color is 3.5:1, large text only |
| T70 | Anti slop | The list of W6 grepped and reviewed, a hit fails |
| T71 | Hover | The hairline darkening, ten percent, 150ms, a fade or a lift fails |
| T72 | Copy | The PRD's forbidden word list grepped, a hit fails |
| T73 | The 10 impact problems | Numbered 1 to 10, impeccable's 12 checks run, an unnumbered or a skipped check fails |
| T74 | What to remove | The 5 items of W6 walked on every page, a keep is written down, and an unwritten keep fails |
| T75 | Lighthouse | LCP under 2.5s, CLS under 0.1, TBT under 300ms, on 3G throttled, and the over fails |
| T76 | Mobile and QA, 20 items | The request's list, one per item, all 20 |

**T76, the 20, the request's list, checked one by one.** No
horizontal scrolling. No broken links, a crawl of the 15 routes
and their internal links. A mobile menu, the four item nav
collapses to one, and the one is the only chrome on 375. A
favicon, the state square, 16px, the one shape on the site. Page
titles, one per route, the route's name. Meta descriptions, one
per route, the route's one line. Footer links, the four, all
live. A custom 404, the house style one, "This page was not
arranged. It is not there.", the one joke allowed. Copy, no
placeholder text, a "lorem" or a "coming soon" fails. Images
compressed, every one under 100kb, and the image is the line
drawing, so the line drawing is the compressed one. No broken
buttons, a button that goes nowhere is a broken one, and the
crawl checks. Success messages, one line, the house sentence, on
the save and on the export. Error messages, the T61 sentence, on
the fail. No unused nav items, the nav is four, and the four are
the four, and a fifth that is not on the list is unused. No
mobile overflow, T11's 375 check. The logo is clickable, to
home. The phone number is not on the site, and the check is the
absence, and the absence is noted, because a clickability check
on a field that is not there is a check that is noted as not
applicable, with the reason. The email is not on the site,
same. Every page mobile-optimized, the responsive audit at 375,
768, 1024, the skill named in the prompt. Twenty items, and the
twenty are the T76, and the T76 passes at zero fails.

**Performance, the request's list, what applies to a static
site, and what does not, named, so the builder does not build
the not.**

Applies: images compressed, the T76 item. Lazy loading, the
catalogue pages below the fold. Code split, the 30 sim files are
lazy loaded routes, and the route load is the split. CDN,
Firebase Hosting is the CDN, and the CDN is the hosting, named
so it is not re-built. Minify JS and CSS, the build step, and
the step is the gate. Cache, the admin response is cached for 60
seconds, and the 60 is the runs table, the one page that is
re-fetched. The Lighthouse audit, T75, the three budgets.
Skeleton loaders, one, the X-ray reveal's matrix loader, W6.
Debounce, one, the "felt off" text input, 300ms, the save is the
record, and the record is the run. Paginate, the admin runs
table, 50 per page.

Does not apply, named with the reason: the load balancer, the
hosting is the CDN, and the CDN is the load. Database indexing,
the Firestore indexes are on the two query fields, sim and
variant, and the two are the admin query, T23. The connection
pooling, the database is not the app's, and the not is named,
so the pooling is not built. The N plus 1, the client makes one
query per page, and the one is not the N plus 1, and the N plus
1 is the server pattern, and the server is not the app. The
server-side caching, the hosting cache is the one, and the one
is named. The unused dependencies, the app has no framework,
from the 26 October decision, and the no framework is the no
dependency, and the no dependency is the reduce.

**The final pass, the order, and the order is the W7.** The
unlazy skill runs on the whole tree, first, because the unlazy
is the unslop, and the unslop on a clean tree is the unslop that
is the pass, and the pass is the last, because a final pass that
finds slop is a final pass that is not final, and the not final
is the re-run. Then the verification-loop skill, its six phases:
build, type check, the tests with coverage, the security grep
which is T58b and T53, and the diff review. Then T70 to T76, the
new list. Then T38, the dash grep, the AUDIT.md rule extended to
the whole tree. Then the deploy, and the deploy is the live, and
the live is T41, and T41 is the stranger, and the stranger is
the test, and the test is the gate, and the gate is the line in
STATUS.md, and the line is dated, and the dated is the commit,
and the commit is the pre-registration, when it is the token
commit, and the token commit is W4.

**The skills, W7, named in the build prompts.**

| Skill | What it runs |
|---|---|
| verification-loop | The 6 phase pass before the deploy, the gate's gate |
| security-review and security-scan | W5's T51 to T65, run on the diff, not the whole tree, because the whole tree is the W5, and the W5 is the named |
| browser-qa | The participant flow, token in, consent, task, X-ray, code, delete, on a real browser, the T25, run on the device, not the emulation, because the device is the participant's |
| responsive-breakpoint-audit | 375, 768, 1024, the T11 and the T76 mobile items |
| click-path-audit | The 5 second, the T41, the path from the masthead to the sim, and the sim's pay, and the pay's X-ray |
| unlazy | The tree, before the final pass, the code unslop, and the unslop is the request's Fallow, which is not installed, and the substitution is the unlazy, named, so the builder does not look for the Fallow, and the not found is the named not found |
| verification-before-completion | Every task report, the three lines of W's rule 2, are the verification's output, and the output is the check, and the check is the gate |
| token-budget-advisor and model-routing-advisor | The request's Advisor, which is not installed as a skill, and the two that are are the local substitutions, named, and the naming is the routing, and the routing is the owner's, because the owner re-allocates from the report, and the report is the three lines, and the three lines are the verification's |
| superpowers skills | The W3 agents are the superpowers pattern, and the pattern is the named: using-superpowers is the dispatch, writing-plans is the agent two's output, test-driven-development is the T50 plant, dispatching-parallel-agents is the 28 sim build, and the 28 are the parallel, because the 28 are the data files, and the data files are the independent, and the independent are the parallel |
| blade-humanizer | The copy pass, T72. It enforces the PRD's forbidden word list |
| benchmark, benchmark-methodology | Substitute for the requested BMAT and matbox, which are not installed. They carry T75, the Lighthouse numbers |
| animation-vocabulary, review-animations | Substitute for the requested Genjutsu, which is not installed. They carry the W6 motion spec |
| blueprint | Substitute for the requested Archify, which is not installed. The build plan itself lives in EXECUTION_PLAN.md |
| anatomy | Installed this pass, at `D:\skills\anatomy`. Every diagram in the project is drawn with it, T74 |
| scratchpad-cleaner, strategic-compact | Substitute for the requested I-have-ADHD skill, which is not installed. They manage context inside a session, which protects the 5M token budget |
| slide-deck-storyboarder | Substitute for the requested PPT master, which is not installed. It carries the presentation, which already exists in `presentation2/` |
| remotion-composition-builder | Substitute for the requested Open Montage and Hyperframes, which are not installed. Video is not part of this app, so it is named and not built |

**The not installed, named so the builder does not look for
them.** The local skills folder holds 532 skills. None of the
following are in it: Advisor, ponytail, GSD, BMAT, matbox,
Genjutsu, Fallow, Archify, diagram design, PPT master, Open
Montage, Hyperframes, I have ADHD. Each has a local substitute
named in the table above, and the substitute is what the prompt
calls. Anatomy was the only install this pass, cloned from
`wheresryan22/anatomy` into `D:\skills\anatomy`, and it is the
dependency of T74. Ponytail exists as a slash command in the
global CLAUDE.md, not as a skill in the folder, so it is a tool
for running the build, not a skill the builder invokes.

---

## The order, by dependency, not by date

1. **W1, the shell.** Pages, routes, sidebars, 404, PWA
   manifest, firebase.json. Gates T1 to T3, T58. The shell
   wraps the two existing sims.
2. **W2, the engine.** `common.js` factored out of the two
   sims, with the `verify_telemetry.py` expectations unchanged,
   byte identical. Gate T4: the script passes, not a review,
   because the script is what checks the arithmetic, and the
   arithmetic is what the X-ray stands on.
3. **W6, the tokens.** The two theme sets, the font pair, the
   card anatomy, the tint system. Gates T66 to T69. Tokens come
   before the pages, because a page built without tokens gets
   rebuilt with them.
4. **W2, study sims 1 to 4.** The four new study sims, each
   with its telemetry case block. Gates T10 to T13 per sim.
   Study sims come before visitor sims, because the study sims
   feed the study, and the study is the deliverable.
5. **W5, the login and security.** The account, its two fields,
   T51 to T65. Security comes before the study lane, because
   the lane's consent card sits on the cookie that T54 checks.
6. **W3, the badges and the agent.** The badge system, the
   company badges, the cross-checker. Its T50 plant test runs
   on install, before the first edit to the catalogue JSONs,
   because a check installed after an edit has seen the edit
   and is not blind to it.
7. **W4, the research page and the consent.** The honest empty
   state with T28's words verbatim. The token generator, dated
   commit, before the first participant. The study lane, T25,
   on a phone, fresh profile, one sitting.
8. **W2, visitor sims 5 to 30.** The 24, in group order A to D,
   because groups share screens and the shared screens are
   already built. T10 to T12 per sim, and the 140 scripted runs
   live in `verify_telemetry.py`, which runs in CI on every
   commit.
9. **W7, the final.** unlazy on the tree, then
   verification-loop, then T70 to T76, then the T38 dash grep,
   then the deploy, then T41 on the live site. When the token
   commit lands in this pass, it is the pre-registration
   commit, and the research page shows its date.

**The report, after each task: three lines.** What finished.
What did not. Which skill the next task needs. The owner
re-allocates the model from that report, and the report becomes
the dated line in STATUS.md when the gate passes.

---

## Open, exactly one

**The name.** It is the only open item, and STATUS.md confirms
it. It blocks three places: the masthead on the home page, the
ethics page, and the slides. Everything else in the plan is
closed: the ethics answer is in, the ATL versions are done and
going to the supervisor before the 13th, and the indicator
wordings are carried by the two ATL versions.

Pick the name before W1, because W1 builds the masthead. The
build model can start W1's routes, sidebars, and the 404 with a
placeholder name, and swap the name in one pass when it is
decided, because the name is one string in one token file, and
the token file is the design system's, so the swap is a one-line
edit, not a rebuild.

**End.** The next artefact is the owner's name. The name goes on
the masthead, and the masthead is W1, and W1 is the build's
start, and the build starts at T1, and T1 is the gate that
writes the first line of STATUS.md.
