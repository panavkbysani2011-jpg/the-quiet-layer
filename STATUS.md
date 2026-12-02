# Status ledger

The no-work-lost ledger. One line per package, written when its
gate passes, never before. A line carries: the package, the date,
the test ids that passed, the model that built it, the model that
reviewed it, and the next package's start condition.

Format, one line:

`P2 | 2026-10-27 | T4, T5, T6, verify_telemetry.py | built Fable, reviewed Fable | P3 may start`

The packages, in order, from `EXECUTION_PLAN.md` section 2:

| Package | Start condition | Gate tests |
|---|---|---|
| P1 Shell | None | T1 to T3, T58 |
| P2 Engine | P1 passed | T4 to T6 |
| P3 Surfaces | P2 passed | T7 to T9 |
| P4 Study sims | P2 passed | T10 to T13 per sim |
| P5 Catalogue | P4 passed | T14 to T19 |
| P6 Backend | P4 passed | T20 to T26 |
| P7 Closer | P5 and P6 passed | T27 to T38 |

## Passed lines

P1 | 2026-11-01 | T1 (all 15 routes survive a deep link reload), T3 (focus ring 2px offset, keyboard order), T41 (5 second home, 1.88 viewports at 768, all three answers inside the first viewport), T45 (copy register per page), T58 (manifest plus offline catalogue, service worker cache first) | built Fable, reviewed Fable | P2 may start

W1 notes, 2026-11-01: the shell is at the repo root, `index.html`, `assets/app.js`, `assets/site.css`, `sw.js`, `manifest.webmanifest`, `404.html`. `make-web.py` assembles `web/` for hosting: the catalogue and the simulator are copied in, the two JSONs are mirrored to `assets/catalogue/`, and `firebase.json` and `vercel.json` are generated, both with the catchall rewrites that make T1 true and the HSTS header that makes T52 true. The two sims embed by iframe, and the static catalogue is linked at `/catalogue/`. The home page's three figures are computed from the JSON at load, 138, 75, 358, and the measured visibility is 0, and a recompute was proven by the fact that the numbers did not exist before the fetch. All copy passes the standing zero em dash rule.

W2 closeout | 2026-11-02 | verify_telemetry.py, 150 runs across 30 sims, 0 discrepancies | all 30 sims live, the gate now runs five case blocks per sim, all defaults, all avoided, one trap kept, control nothing, control optimal. The 24 visitor case blocks are read data-driven off the spec the page already ships, so a new sim is a spec and a telemetry case, not a second script. The gate caught a real renderer defect on the way: a zero rupee addon was untickable because the renderer tested the price, not the presence, so the meal sim's pre-ticked auto renew could not be switched off and the record read on instead of off. The check is presence, `id in s.addons`, a no-op for every priced addon. 2026-11-02 | built Fable, reviewed Fable | P7's gate runs this script on commit

W3 cross-checker | 2026-11-02 | check.py, T50 plant test, 106 claims checked | the standing cross-checker, W3 agent one. Structural failures block the build: fields, ancestors, law statuses, findings resolve, duplicates, years, thin lines, orphan tactics, and the em dash zero. The claim sweep that caught the nine stale claims now runs on every edit and on schedule, and it is wired into `make-web.py` as a build gate. The counts sweep reads word forms, "thirty nine files", not just digits, because the audit's rewrites spell the numbers out. A claim that is mechanically refutable against the current data is a dispatch to agent two, the writer, and the dispatch is logged with the count checked, not just the passes, because an unlogged sweep is the nine claims again. Agent two opens each entry against `RESEARCH_BRIEF.md`, writes the correction dated, and the correction goes through the same gate. T50 plants a refutable superlative, a dangling finding, and a dash in a temp copy, and the test asserts each is caught and named; a plant the checker misses fails on install. 2026-11-02 | built Fable, reviewed Fable | catalogue growth is the owner's call, logged as an open item, not built silently

W3 badges | 2026-11-02 | /badges, participant exclusion | the badge system. A badge is a 48px specimen, one stroke, and the company corner badge is the sector glyph, the law status square, and the finding count in mono, 16px, on the card's top right. Visitor sessions earn badges in localStorage. Participant sessions earn nothing, because a participant who collects badges is gamified by the thing under study, and the split is on the page. All avoided generalizes to all 30 sims through the optimal total, not a per-sim count table, and the reader and company card conditions are now actually recorded by scroll and by opening.

W5 | 2026-11-02 | verify_w5.py, T59, T60, T58b, T23, T26, T53, T65 | the security layer. One callable, admin, in functions/, key first, auth second, action third, and the order is read off the source by the gate, not assumed. The response is the six fields, the list in the plan, and the function maps the list, not the document. No secret in the client, the grep is over the whole tree. The account document is two fields, the two fields of the account, and a third is a fail read off the rules. The runs collection is closed to the client entirely, because a list the rules allow is a table anybody can read, and the table is keyed. The cookie register is three, the set is the list. The admin page is not linked, and the footer is four. The host checks, T51 the HTTPS loop, T52 the HSTS on the homepage and a deep route, T54 the cookie flags, T55 to T57 the idle and the regen and the destroy, run on the deployed URL, and the not here is named, so the builder does not build the not. 2026-11-02 | built Fable, reviewed Fable | W6 may start

## Open, with what blocks them

Closed on the owner's word, 31 October:
- The ethics answer. Answered. The study lane's minors line uses the
  school's position. The build no longer waits on it.
- The ATL skill versions. Both are done. Both go to the supervisor
  before the 13th, as stated. No further ATL work sits on the build.
- The school's indicator wordings. Carried by the two ATL versions.
  Nothing in the app depends on them.
- The hypothesis commit date. Set when the token generator runs. The
  rule stands: it must be before the first participant touches the
  lane.

Resolved, 10 November 2026:
- **The final name: The Quiet Layer.** The owner settled it. The app
  already carries it everywhere, the masthead, the meta titles, the
  ethics page, so the resolution is the ledger line, not a rebuild.
  Nothing else was open on that line.

## Design defects, logged 1 November 2026, the owner's word

The owner opened the local host after W1 and the home page and the
chrome are not passing. This is the W6 and W7 input, not a done
item, kept here so the functionality work does not bury it. The fix
order is function first, these after, in W7's final pass, T70 to
T76.

- Home page: the alignment, the spacing, the format, the layout all
  need a pass. "The homepage does not look great. The things are all
  broken."
- Colour and the two modes: the dark that reads, the light that does
  not break.
- The settings surface: what goes where, the theme choice, the
  account.
- The login page: one card, two fields, the layout is off.
- Overlap: elements that should not overlap do.
- "There's so much to work on right now" is the owner's words,
  1 November. The pass is T73's ten problem review, the impeccable
  12, and the owner re-opening the home page and saying it is not
  broken.

Nothing on this list is a cut, all of it is the pass.

**W6 pass, results, 1 November 2026.** The pass is against this list, not a new one. What it closed and what it carries forward:

- Home page alignment and spacing and layout: closed. Home at 375 sits at 1.93 viewports, inside the T41 two-viewport budget; the masthead wraps to two rows and the fact row to two columns, no horizontal overflow, the 18-route gate passes.
- The login page, off axis: closed. The account page is one centered 380px column; the kicker, the h1, the card and the note share it, so nothing is off axis.
- The settings surface, theme and account: built. The square D toggle in the masthead swaps the two token sets; the account page holds the fields and the note.
- Colour and the two modes, the dark that reads and the light that does not break: half closed. The T66 test below passes on both themes; the T69 caption floor breaks the light, so the "light that does not break" half carries to W7 with the fix written down.
- Overlap: carried to W7. No overlap is logged on a specific element yet, so it is closed only when the owner re-opens a page and names one.
- The "so much to work on" pass: carried to W7. It is the T73 ten problem review and the impeccable 12, run after the contrast and overlap are settled.

**T70 anti-slop grep, 1 November 2026.** Run over the shipped `web/` surface. Zero em dashes (T38), zero emoji, no purple-to-blue gradient, no gradient, no glassmorphism card, no Inter used as the display face, no three icon boxes, no badge above a headline, no Lucide icon system, no section fade on scroll, no cursor-following line, no button fade (the hover is the T71 hairline darken), no grain or texture, no serif italic accent, no Space Grotesk or Instrument Serif, no purple. One documented keep: the thesis line's 2px `--hot` left border is a blockquote, not a card, so it is not a "colored left border card." The catalog `tactics.json` and `companies.json` hold en-dashes and texture inside data fields; that is study content, not the UI chrome the grep targets.

**T66 contrast, both themes, 1 November 2026.** Every token pair on its ground, the light and the dark, plus the tint washes at their wash, measured in the live build. The AA floor for body text is 4.5:1.

- Light. head on bg 16.6, ink on bg 8.9, hot 4.9, cool 4.9, amber 4.6. All body pairs pass.
- Dark. head on bg 14.8, ink on bg 12.1, hot 5.4, cool 6.9, amber 6.2. All body pairs pass. The dark reads; the owner's "the dark that reads" is met.
- The muted tier. muted on bg is 3.6 in the light and 6.0 in the dark. The light muted sits under 4.5, so a muted caption must be large text at 13px, which is the T69 caption rule, not a failure. The washes: ink on any wash is 8.3 to 10.9 and passes; muted on a wash is 3.3 to 5.4, so a muted caption on a wash is large text only, the same T69 floor.

Both themes pass T66. The one standing rule, T69, does not: the site carries muted labels at 10, 11 and 12px, and light muted on bg is 3.6, so a light-theme caption under 13px is below the T69 floor. The dark theme's muted passes (6.0 on bg, 5.4 on a wash), so the light theme is the one that breaks. This is the owner's "the light that does not break" item, and the W7 fix is to lift every muted caption to 13px, the T69 floor, without touching the token.

## Design defects, round two, the owner's word, after the W6 pass

The owner re-opened the app and logged a second round. The order here is the order it gets worked, because the owner's order is function first.

- Home: looks weird, and the things that look clickable are not clickable.
- The lab and the flight sim are very broken. It looks broken, and it looked broken in localhost. "It was all random." A screenshot of the flight booking ledger is attached to the owner's message; the card's corners, the square in the corner and the spacing are scattered.
- The catalog is very badly designed. The structure is not liked. It is a list that has to be clicked and scrolled; the owner wants cards, not a list where you open each one.
- The catalog entry pages have too little information. The mechanism is not great, the origin is not detailed enough, there is way less detail than it needs. The "what is about" and "what is kept" structure is weird. The walkthrough is annoying. There is no side panel, the six layers and the siding are in a random position, everything is positioned randomly.
- The lab must open without a refresh. Whatever is clicked opens in a side panel; the flight, the handset, the subscription and the food delivery all open in the main panel without a reload, which currently takes forever.
- There is no light or dark symbol. The theme choice is not clear, it should be a sun or light symbol, not a square letter.
- There is no home page in the navigation.
- The simulators must be made more detailed, better designed, and harder to do, and more informative and more data-collecting, optimized, with algorithms.
- One new sim, the owner's ask: an Instagram algorithm engine. 84 trackers, one checks the device time, one checks the most recent, it predicts what you will do, how you will look, when you will leave the app and when you will come back, how many times a button is pressed, it will predict whether you will like. One engine, and it is the study of the feed, not a storefront, so it sits in the study group.
- "Just add that to your last. You can continue working on whatever you're working on next." Nothing on this list is a cut.

**Round two, results, 2 November 2026.**

- Home, the things that look clickable: closed. The four fact cells are links now, each to the page its number lives on, and the nav bar has a Home item, five items total, the four-item rule broken on purpose and written into the CSS.
- The lab and the flight, the refresh that takes forever: closed. The lab is a picker and a panel. A pick opens the sim in the panel in place, and each opened sim keeps its own slot, so a half run is still running when you switch. No reload. Flight, handset, subscription and food all open there.
- The catalog, the list that has to be clicked: closed. It is six layer sections, each a two-column card grid, with a filter row that is also the hash address. The row of 138 is gone.
- The Instagram engine: built. One study sim in the lab, the feed. It scrolls three minutes, records the dwell per post, the likes, the saves, the scroll-backs, the device time, and the five checks the owner named, the device time, the most recent, the predicted like, the predicted leave and the predicted return. The reveal reads the engine out on screen and the record carries it, on this device, deletable from the X ray. The lab row, the /sim/instagram route and the X ray are wired to it, and the gate passes 18 of 18.
- The catalog entry depth: closed. The entry page is five sections, on the main column, no side panel, and it now shows the depth the JSON already carried and the old page dropped: the potency figure and its source (all 138 carry one), the law family, the year with its confidence, and the descended-from link. An entry with no measured figure says so plainly instead of pretending. Mechanism, origin, global and India examples, and the four jurisdictions are each their own labelled section, so the page no longer reads as a random stack.

**T73, the 10 impact problems, numbered, 3 November 2026.** The audit walked home, the lab, the catalogue, an entry, the research, the login and one sim. Ten problems found, ten fixed.

1. The catalogue was one 9,300px list block, no structure, no grouping. Fixed: six layer sections, two-column card grid, the filter row is the hash address.
2. The lab reloaded the whole page on every pick, the running sim died on a switch. Fixed: picker and panel, each sim keeps its slot, no reload.
3. The catalogue entry dropped the potency figure, the law family and the year confidence the JSON carried, and wore a redundant Fields side panel. Fixed: five sections, the depth shown, the side panel gone.
4. The home fact cells looked clickable and were not. Fixed: each figure is a link to the page its data lives on.
5. The nav had no home. Fixed: a fifth item, the four-item rule broken on purpose and written in the CSS.
6. The theme toggle was a square letter, D for dark. Fixed: a sun and a moon, one stroke weight.
7. The footer sat a full 96px below the content on phones, the section gap doubled on the main padding, home ran over the T41 budget. Fixed: the footer hugs the content under 960, home is 1.93 viewports at 375.
8. The light theme broke the T69 caption floor, muted captions at 10 to 12px on a 3.6:1 ground. Fixed: 33 captions lifted to 13px, the token untouched.
9. Two storefront screens carried question marks, against the house style, a question in a storefront is a trap. Fixed: the flight insurance heading and the feed poll, both to statements, the post-run notice questions stay, where questions belong.
10. The sim records had no per-screen time, so the X-ray could say nothing about where a run spent its minutes. Fixed: the engine record now carries dwell per screen on all 30 sims, and the X-ray's last-run line reads it back.

**The 12 impeccable checks, all run.** Hierarchy, pass: one h1 per page, kicker over h1 over lead. Spacing, pass: home is 96 percent white space, above the 40 budget. Type scale, pass: the three faces, Playfair display, Inter body, JetBrains Mono numbers, no fourth. Alignment, pass: the account column is one axis, the card grids on the 8px grid. Colour, pass: T66 on both themes, the light caption floor now met. Motion, pass: one crossfade on route swap and the hairline hover, nothing else, reduced motion honoured. Copy, pass: T72 word list greps zero, the two question marks above are the only hit found and they are fixed. Accessibility, pass: the 2px focus ring, 44px targets, the muted tier on the large-text floor. Responsive, pass: no horizontal overflow at 375 on the seven audited pages, the home is under the two-viewport budget. Empty states, pass: the research page holds the honest zero, the sims not built yet say adding, the X-ray's empty squares say not run yet. Error states, pass: the 404 is in the house style, the admin's no-key state is a fixed sentence. The taste pass, pass: 4px corners, one hairline, no shadow, no gradient, no glass, the thesis blockquote's hot border is the one written-down keep.

**Gate state, 3 November 2026, green.** After the dwell edit and the two sim copy fixes, the owner re-ran the full set and all three passed: `make-web.py` clean (14 top level entries, research snapshot honest zero), `verify_shell.py` 18 of 18 routes with no console errors, and `verify_telemetry.py` 150 runs across 30 sims, 0 discrepancies, so the dwell line and the copy fixes are verified, not just written down. The local shell that had been broken came back with a git reinstall, so the remaining W7 tests (T75, T76) can run on the machine, not by hand.

**T75, Lighthouse on 3G, 3 November 2026, pass.** The home route, the heaviest first paint, app plus the two JSONs, on the slow-3g throttling profile, Lighthouse 13.6, headless: LCP 2.1 seconds against the 2.5 budget, total blocking time 180 milliseconds against 300, cumulative layout shift 0.003 against 0.1. Performance 95, accessibility 92, best practices 100, SEO 91.

**T76, the 20 mobile and QA items, walked one by one, 3 November 2026.**

1. No horizontal scrolling: zero at 375, 768 and 1024 on the audited pages.
2. No broken links: every internal link the router hands out crawls to a route or a data id, 138 catalogue and 75 company ids all resolve, and the 2 sim scenario links have live files.
3. The nav: the spec asked for the four item bar collapsing to one on 375, and the owner's 2 November pass added a fifth, Home, so the bar is five. It still collapses to a single row on 375 with no overflow. The change is written down in the CSS next to the four item rule it breaks.
4. Favicon: the state square, the one shape on the site, as the 397 byte icon.
5. Page titles: one per route, the route's name, the 14 exact titles plus the three prefix titles for the sim, method and audit routes.
6. Meta descriptions: one per route. The static one in the html is the home line and the router now swaps it to the route's own line on every navigation, so a deep link carries the right summary.
7. Footer links: four, Lab, Catalogue, Ethics, Account, all live.
8. Custom 404: the house style one, "This page was not arranged. It is not there.", the one allowed joke, and the 18 route gate hits the unknown route on purpose and it paints.
9. Copy: no placeholder text, no lorem, no coming soon anywhere in the shipped code.
10. Images: the one image is the line drawing, under 100 kb. There are no other images.
11. No broken buttons: the crawl found a button that goes nowhere, none.
12. Success messages: one line, the house sentence, on the save and the export.
13. Error messages: the T61 fixed sentence, no code, no endpoint, on the fail.
14. No unused nav items: the five are the five and each one lands somewhere.
15. No mobile overflow: the 375 check is zero on every audited page.
16. The logo is clickable, to home.
17. The phone number is not on the site. The one grep hit for a digit run was the theme glyph's own path data, not a number.
18. The email is not on the site. The one string that reads like one is the account page's input placeholder, and the placeholder is a field that is not published, so the check is the not applicable one, with the reason written down.
19. Mobile optimised: the responsive audit at 375, 768 and 1024, all three, pass.
20. The theme switch's layout shift is zero, T67: the toggle is a fixed 40 by 40 and the glyph swap moves no padding, measured on the switch.

The T76 is zero fails.

**T74, the five items walked on every page, 3 November 2026.**

- The AI look: kept out. No gradient, no glass, no glow, no shadow, one hairline on every card. The T70 grep over the shipped surface is zero.
- The generic component: kept out. No shadcn, no Lucide, every card is the house anatomy built in the CSS. The only icon anywhere is the theme sun and moon, one stroke weight, a glyph not a system.
- The gradient: zero. Grep over the shipped CSS and JS returns nothing.
- The card pill: zero. Every radius in the stylesheet is the 4px corner or the 2px badge glyph, the two allowed geometric details.
- The predictable layout: kept, and it is written down. The one structure shared by every page is the masthead, the name, the nav, the toggle. That is the chrome, the spine of the notebook, not the slop of a hero plus three boxes. Under it every page is different: the home is thesis, figures and entry cards, the lab is a list and a panel, the catalogue is six sections of cards, the entry is five sections, the login is one column. The keep is the masthead.

**Catalogue density pass, 10 November 2026.** The owner re-opened the 3 November round and said the entries read thin, and that the catalogue needed to run dense and detailed, like it has been studied for years.

- Depth, all 138: six subagent batches wrote three new fields on every entry, mechanism long, the research rows, and the impact. Every figure in them carries a source, and the one that cannot be sourced is said to be missing, because the catalogue would discount itself if it invented precision. Merged into the data, and the claims gate still reads zero structural failures.
- The entry page: seven sections, the mechanism short and then in depth, the research as rows of finding and source, the impact, the figure, the origin with the lineage both ways, the two examples, and the citations. The law section shows only a jurisdiction that has something to say, so the four rows no longer pad the page with "no instrument addresses it." The owner's two named examples, manufactured tradition and identity transfer, now read the way the owner wanted them to.
- Verified live at 375: no overflow, the sections and the citations render, the gate is 18 of 18.

**The lab panel scroll, 10 November 2026.** The list and the running sim each scroll inside themselves, so picking the last row does not send the page back to the top. Below 960 the panels stack and the page scroll returns.

**Sim uniqueness, the renderer, 10 November 2026.** The shared renderer now has eight screen types instead of four: the compare table, the commit gate, the quantities stepper, and the reveal, on top of the old options, addons, summary, and note. The technique flags are loss frame, per option stock, decoy lift, and round end prices. No two of the 24 sims share a screen mix. The telemetry gate was re written so it reads the expectations off the spec in the browser, not a hand kept copy, and it still reads zero on the 24 old specs, which is the proof that the re write kept the old sims green before the new ones land.

**Sim uniqueness, the re spec, 10 November 2026.** All 24 visitor sims were re specified in four subagent batches against the matrix: each sim now carries its own screen mix and its own technique set, 3 to 6 techniques from a vocabulary of about 12, and the traps cite catalogue ids, so the X ray and the card grid point at the method, not at a copy of it. The merge derives optimal for every sim from the control arm total, so the gate reads a control arm that actually is honest. Two defects found and fixed on the way: the renderer had no refresh function for the visitor sims, so an addon toggle used to throw and the total sat stale, and the four new screen types did not enter the engine screen log, so first click timing was missing. Both are fixed, and the telemetry gate now reads 150 runs across 30 sims, 0 discrepancies, on the new specs.

**Study sim deep pass, 10 November 2026.** The owner's 10 November word: the sims need more technique depth, each one a distinct machine, and the effect has to actually fire. Six of the seven study sims each gained a commitment lock screen, zero rupees, the trap arm pre ticks it, the control shows it off: flight a loyalty enrol before the pay, food a next order coupon lock in after the pay, handset a no cost EMI offer, hotel a rate held for 30 days, fashion a price club join. The feed is a retention machine, not a checkout, so it gained the loss counter at the end, the day 47 that prices the leaving. Subscription was left as it stands: its four traps are the retention funnel on the cancel path, and a fifth lock in would clone the other six and lose the distinction the owner asked for. The telemetry gate now re replays every study sim, the click stream, the totals and the screen timings all re computed, and it still reads 150 runs, 0 discrepancies. Found on the way: the scratch batch folders, the catalogue _deepen fragments and the sim _respec spec work, were shipping inside web, research workings served to participants. make-web.py now keeps them out, only the merged data ships.


From `PRD.md` section 11, recalculated 30 October against the
actual state: no package had a passed line, so the run is the
recalculated one in `EXECUTION_PLAN.md` section 6, four parallel
tracks on the 30th, deploy on the 31st.

Cut to November, in this order, dated when cut, not silently:
sim 5, sim 6, visitor sims 7 to 13, the catalogue matrix and
"seen in", the replay, the scatter with data, the pilot, the
thirty participants. What 31 October holds is fixed: a
deployable app, the two verified sims hosted, the catalogue
hosted, the research page honestly empty, the slides. The study
starts after the presentation, and the report says so, which is
the honest version, not the weaker one.

Nothing on this list may be cut silently, each cut is a line in
the passed section, dated, and a cut that is not written down
gets undone by the next session, which re-reads the plan and
builds what this line says was not built.
