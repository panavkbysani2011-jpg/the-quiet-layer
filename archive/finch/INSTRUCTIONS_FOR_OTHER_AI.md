# Instructions for the coding agent that deploys to GitHub

Copy everything between the horizontal rules into your other coding tool.
It is written so that the agent has to make no decisions of its own.

---

## Context

Repository: `panavkbysani2011-jpg/finch-heatsink`
The site folder is named `flinch/` (not `finch/`). Do not rename it. `vercel.json`
builds by copying `flinch/*` into `dist/`, so renaming the folder breaks the deploy.

You are fixing **one file only**: `flinch/tool.html`.
Do not touch `index.html`, `findings.html`, `style.css`, `sim/`, or `vercel.json`.
Do not create new files. Do not reorganise the repository. Edit in place.

## What is wrong

The tool has four defects. All four were reproduced in a real browser, so treat
them as confirmed, not hypothetical.

**Defect 1, the one the user noticed. The search never stops in the second mode.**
`oneStepME()` never updated the stall counter, so `converged` stayed `false`
forever. Measured: 3611 rounds and 21650 designs in 60 seconds with `stall` stuck
at 0 and the Stop button never returning to Evolve. The first mode stopped
correctly at round 152, which is why only the second mode looked broken.

**Defect 2, the reason it looked like it was repeating itself.** The solver
assembled the radiation coefficient once, from whatever temperature field the
previously evaluated design happened to leave behind in the shared `Tf` array.
Radiation is non-linear, so that coefficient must be recomputed from the field it
produces. Because it was frozen at a stale value, the same design scored
differently depending on what was evaluated before it. Measured: one design
returned 273.1 C from a cold start and 173.8 C from a hot start, a spread of
99.3 C that did not shrink at 4000 sweeps. The search was partly ranking noise,
which is exactly why the display kept moving without ever improving.

**Defect 3. Single precision.** In still air, conduction outweighs convection by
a factor of 4556, so the heat loss that determines the answer sits close to the
resolution of `Float32`. Symptom: more sweeps produced a worse answer, 271.8 C at
1200 sweeps drifting to 259.0 C at 150000, while a double precision residual
check confirmed the 1200 sweep value was the correct one.

**Defect 4. Edge cells.** `hField` capped the air gap of a cell touching the edge
of the domain at 3 cells. A face on the boundary opens onto the room, which is an
unbounded channel and is not starved at all. This understated the convection
coefficient on the four fin tips that reach the wall, 55.47 against 60.00.

## What to do

Replace `flinch/tool.html` with the file supplied alongside these instructions.
It is the repository's own `tool.html` with the four fixes applied and nothing
else changed. If you prefer to apply the changes by hand rather than overwrite,
the exact edits are listed in the section "Manual edits" below.

## Verification, run this before committing

The corrected solver must agree with `sim/physics2.py`, which was already
correct. Confirm all of the following in a browser:

1. Open the tool, click **Collect many shapes**, press **Evolve**.
   It must stop on its own, typically between rounds 250 and 450, and the
   button must return to reading "Evolve".
2. Click **Improve one design**, press **Evolve**. It must also stop on its own.
3. Open the console and run the snippet below. Every number must be under
   0.001.

```js
// same design solved from a cold and a hot start must give the same answer
let d = randomDesign(); for (let i = 0; i < 15; i++) d = mutate(d, 0.12);
const peak = () => { const T = solveT(d, 1200, true);
  let p = -1e9; for (let a = 0; a < NN; a++) if (d[a] && T[a] > p) p = T[a]; return p; };
for (let a = 0; a < NN; a++) Tf[a] = P.Tinf;        const cold = peak();
for (let a = 0; a < NN; a++) Tf[a] = P.Tinf + 400;  const hot  = peak();
console.log('order dependence:', Math.abs(cold - hot));   // must be ~0
```

## Commit

```
git add flinch/tool.html
git commit -m "Fix non-convergent solver and non-terminating archive search

Radiation is non-linear, so its coefficient must be recomputed from the
field it produces rather than assembled once from the previous design's
leftover temperatures. Freezing it made a solve order dependent: the same
geometry returned 273.1 C from a cold start and 173.8 C from a hot start,
a spread that persisted at 4000 sweeps. Replaced with damped Picard
iteration, relaxation 0.5, which converges where plain substitution
oscillates in still air.

Moved the solver to double precision. In still air conduction exceeds
convection by 4556 to 1, so the governing heat loss fell near the limit of
single precision and additional sweeps degraded the answer.

Boundary faces now take the isolated plate coefficient. A face on the edge
of the domain opens onto the room and is not a starved channel.

The archive search now advances its stall counter, treating both an
improved champion and a newly discovered shape type as progress, so it
terminates instead of running indefinitely.

The control group now spends its full material allowance. It was using
269 of 425 permitted cells, 63 percent, while the search always spent
everything, so the comparison was never equal-material.

Crossover now removes cells at random from anywhere in the body rather
than only eroding tips, which is what allows channels and branches to
form. On aluminium 1 mm with a fan, tip pruning alone stalled at 145.4 C
against a 144.3 C control; random interior removal reaches 121.0 C, a
16.2 percent improvement matching the 16.6 percent of the Python study.

Worst case disagreement with sim/physics2.py across twenty designs and
five materials falls from 9.52 C to 0.0000 C."
git push
```

Vercel redeploys automatically on push to the default branch.

## Manual edits, if overwriting is not possible

**Edit 1.** Find `const Tf = new Float32Array(NN);` and the two lines after it.
Change all three from `Float32Array` to `Float64Array`.

**Edit 2.** Replace the whole of `function solveT(...)` with the version in the
supplied file. It wraps the existing sweep loop in an outer Picard loop that
recomputes `hRad` from the current field with relaxation 0.5, and it initialises
`Tf` at the start of every call so a solve cannot inherit the previous field.

**Edit 3.** In `hField`, the four `else best=Math.max(best,3);` clauses become
`else best=OPEN_AIR;`, and declare `const OPEN_AIR=1e6;` immediately above the
function.

**Edit 4.** In `fitness`, change `solveT(m, 60, AIRFLOW)` to
`solveT(m, 240, AIRFLOW)`.

**Edit 5.** In `oneStepME()`, before `return champ ? champ.m : randomDesign();`,
insert:

```js
const champ = archChampion();
let moved = false;
if (champ && champ.s > bestFit + 1e-4) { bestFit = champ.s; moved = true; }
if (archive.size > lastArchSize) { lastArchSize = archive.size; moved = true; }
if (moved) stall = 0; else stall++;
converged = stall > 70;
```

Declare `let lastArchSize = 0;` next to the other state variables and reset it to
`0` inside `initPop()`.

## Two things to leave alone

The repository contains `sim/airflow_test (1).csv` and `sim/evolved_mask (1).npy`.
These are duplicate uploads. Delete both; they are not referenced anywhere.

Some HTML files contain a Cloudflare tracking script that a save-from-browser
step baked into the source. It has been stripped from the supplied file. Do not
add it back.

---
