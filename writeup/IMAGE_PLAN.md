# Image plan

Every image across all three criteria, what it proves, and whether it exists.
The school's rule governs all of them: the examiner gets an image, not a file,
and cannot zoom. Anything illegible at print size will simply not be used.

---

## Criterion A, Planning. Three figures. Complete.

| Fig | What it shows | What it proves | Status |
|---|---|---|---|
| 1 | The six layers, hand drawn | That the model exists and is mine | **Done.** `figures/fig1_six_layers.png` |
| 2 | The build schedule, Gantt | A clear, dated plan with criteria marked | **Done.** `figures/fig2_gantt.png` |
| 3 | Five simulator screens, hand drawn | The scenario was designed, not improvised | **Done.** `figures/fig3_wireframes.png` |

Nothing further is needed for Criterion A.

---

## Criterion B, Applying skills. Four to five images.

Criterion B is marked on how two ATL skills were applied to the learning goal
and to the product. Every image here has to be evidence of a skill in use, not
a picture of a finished thing. A screenshot of a working product proves the
product works. It does not prove a skill was applied, which is the trap.

| Fig | What it shows | What it proves | Status |
|---|---|---|---|
| B1 | A catalogue entry with the hatched empty visibility box | The data model forces an honest gap rather than a guess | **Ready.** `figures/figB1_catalogue_entry.png` |
| B2 | The add-ons screen of the simulator, insurance pre ticked at 399 | The planned method from wireframe 4 was actually built | **Ready.** `figures/figB2_simulator_addons.png` |
| B3 | A company audit showing the court, regulator, audit and observed grades | Evidence was graded rather than mixed together | **Ready.** `figures/figB3_evidence_grades.png` |
| B4 | The telemetry verification output, ten runs, zero discrepancies | SC4 met, and the instrument was checked before use | **Needs capture.** Run `python3 simulator/verify_telemetry.py` and photograph or screenshot the terminal |
| B5 | A marked up research source, by hand | Information literacy applied, not just cited | **You make this.** Print one paper, annotate it in pen, photograph it |

B5 matters more than it looks. Three of the four images above are screens, and a
report where every piece of evidence is a screenshot reads as thin. One
annotated page in your own hand changes that.

---

## Criterion C, Reflecting. Three images.

| Fig | What it shows | What it proves | Status |
|---|---|---|---|
| C1 | The scatter plot, year invented against measured visibility | The finding itself, or its absence | **Blocked.** Needs participant data. Due 29 October |
| C2 | The scorecard with a real checkout marked up on it | SC6, that somebody who did not build it could use it | **Blocked.** Needs the ten person test |
| C3 | A before and after of something that was wrong and got fixed | Honest evaluation rather than a success story | **Capture as it happens.** The seat link obstruction found on day one is the obvious candidate |

C3 is worth setting up now. On the first scripted run, the fixed total bar at
the bottom of the simulator was covering the free seat option, so the cheapest
choice was literally unclickable. If that had reached a participant the study
would have measured an obstruction and called it a persuasion effect. A
screenshot of the broken version beside the fixed one is the strongest single
piece of evidence in Criterion C, and it only exists if the broken version is
kept.

---

## Running total

| | Images | Done | Blocked or outstanding |
|---|---|---|---|
| Criterion A | 3 | 3 | 0 |
| Criterion B | 5 | 3 | 2 |
| Criterion C | 3 | 0 | 3 |
| **Total** | **11** | **6** | **5** |

Eleven images across fifteen pages is the right density. The school's exemplar
used twenty five across sixteen, but it was a woodworking project where the
process was physical. This one is mostly screens and argument, so fewer and
larger is the better trade.

---

## The two hand drawn figures, for reference

Both were made from the prompts in `IMAGE_PROMPTS.md`. Two small differences
between the wireframes and the built product are worth knowing about, because
somebody may notice them.

**The arrow on screen three reads grey equals unavailable.** In the built
simulator, grey marks the free skip link rather than an unavailable seat. Leave
it. A wireframe is a record of what was planned, and the plan changed during the
build, which is what wireframes are for.

**Screen four shows three add-ons at 399, 199 and 149.** The built version has
two, at 399 and 99. Same point. A plan that matches the finished product
perfectly looks like it was drawn afterwards.

If anybody asks about either, the honest answer is the strong one: the sketch
came first and the build moved.
