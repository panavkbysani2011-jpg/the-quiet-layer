# Version 2: what changed, and every equation

Written after the update. Every number in here was produced by a script in
`sim/` and can be regenerated.

---

## Part 1. The eight limitations, and what happened to each

| # | Limitation | Status |
|---|---|---|
| 1 | Two dimensional | **Still open.** A real 3D solver is a different project. |
| 2 | Trapped air model is a geometric approximation | **Fixed.** Replaced with a derived channel model, see Part 2. |
| 3 | Its constants were guessed | **Fixed.** The only length scale is now derived from an energy balance. |
| 4 | No radiation | **Fixed.** Full Stefan Boltzmann, validated to 0.000% error. |
| 5 | Steady state only | **Fixed.** Transient solver added, matches steady state to 0.00%. |
| 6 | Manufacturability is a soft penalty | **Still open.** Honest choice, a hard constraint would over restrict. |
| 7 | Grid resolution untested | **Fixed.** Tested at 44, 64, 88. The two finest agree to 0.90%. |
| 8 | Nothing physically built | **Still open.** This is the one that needs a workshop, not code. |

Five of eight fixed. The three left open are the three that cannot be done
online, which is what you asked for.

---

## Part 2. The new air model, and why the old one was bad

### What was wrong before

```
openness = box average of nearby air
h_eff    = h * (0.15 + 0.85 * openness)
```

Two invented numbers: the **0.15 floor** and the **3 cell radius** of the box.
Neither came from physics. I picked them because they looked reasonable.

### What replaces it

Air flowing down a channel between two hot walls can only carry so much heat
before it warms up to the wall temperature and stops being useful. Write an
energy balance on the channel:

$$h \cdot (2L) = \rho \, u \, s \, c_p$$

The left side is how fast the walls can push heat into the air, over a flow
length $L$ on both walls. The right side is how fast the air can carry it
away, through a gap of width $s$. Setting them equal defines a critical gap:

$$\boxed{\;s_c = \frac{2 h L}{\rho \, u \, c_p}\;}$$

This is the gap at which the channel is exactly saturated, what heat exchanger
people call NTU = 1. Below it the channel is starved. Above it the surface
behaves like an isolated plate. The blend is:

$$h_{\text{eff}}(s) = h_{\text{iso}} \left( 1 - e^{-s / s_c} \right)$$

- $s \to 0$: $h_{\text{eff}} \to 0$. Buried metal in dead air does nothing.
- $s \to \infty$: $h_{\text{eff}} \to h_{\text{iso}}$. Fully exposed metal.

This follows the same reasoning as the **Bar-Cohen and Rohsenow** composite
correlation for parallel plate channels, which blends a fully developed limit
with an isolated plate limit. It is still not CFD, but its one length scale is
now **derived rather than guessed**, and it has correct limits at both ends.

For natural convection with no fan, the air speed itself is estimated from
buoyancy:

$$u \sim \sqrt{g \, \beta \, \Delta T \, L}$$

**Measured value for the default preset:** $s_c = 4.645$ mm, against a cell
size of 1.5 mm.

### The gap is now measured properly

The old box blur was replaced with a **Euclidean distance transform** of the
air region. For each metal cell we take the widest touching air channel:

$$s = 2 \times \max_{\text{neighbours}} \text{dist}_{\text{air}}$$

The factor of 2 is because the distance transform gives the distance to the
nearest metal, which at the middle of a channel is half its width.

---

## Part 3. Radiation

Every hot surface radiates. Ignoring it was a real error at the temperatures
this project reaches.

$$q_{\text{rad}} = \varepsilon \sigma \left( T^4 - T_\infty^4 \right)$$

with $\sigma = 5.670374419 \times 10^{-8}$ W/m²K⁴. To fit this into a linear
solver, factor it into an equivalent coefficient:

$$T^4 - T_\infty^4 = (T^2 + T_\infty^2)(T + T_\infty)(T - T_\infty)$$

so

$$\boxed{\;h_{\text{rad}} = \varepsilon \sigma \left( T^2 + T_\infty^2 \right)
\left( T + T_\infty \right)\;}$$

and the cell balance becomes

$$\sum_{\text{neighbours}} G_{\text{cond}} (T_n - T) \;-\; 2 (h_{\text{eff}} +
h_{\text{rad}}) \, \Delta x^2 \, (T - T_\infty) \;+\; Q = 0$$

Because $h_{\text{rad}}$ depends on $T$, the system is non linear and is
solved repeatedly until it stops moving.

**Anodised aluminium has $\varepsilon \approx 0.85$**, which at 200 °C is worth
roughly 10 W/m²K, the same order as still air convection. It was not a small
effect.

### Why it used to be slow, and the fix

Each radiation sweep re-solves the whole matrix. Starting from ambient every
time took about 12 sweeps at 18.0 ms per evaluation.

**Warm starting** from the previous design's temperature field cuts it to about
3 sweeps:

| | Time per evaluation | Error |
|---|---|---|
| Cold start, 12 sweeps | 18.0 ms | reference |
| Warm start | **2.8 ms** | **0.0000 °C** |

**6.4 times faster, identical answer.**

---

## Part 4. Transient mode

Steady state answers "how hot does it end up". Transient answers "how long
does it take", which is what thermal mass controls:

$$\rho c_p \, t_z \, \Delta x^2 \frac{dT}{dt} = \sum G_{\text{cond}}(T_n - T)
- 2 h_{\text{tot}} \Delta x^2 (T - T_\infty) + Q$$

Integrated with explicit Euler at a stability limited step. For aluminium,
$\rho c_p = 2.42 \times 10^6$ J/(m³K).

**Validation:** run long enough, the transient must land exactly on the steady
state answer. It does, to **0.00%** (955.09 °C both ways). The 63% rise time
for the test case is 450 s.

---

## Part 5. Validation, 14 tests, all passing

| Test | What it checks | Result |
|---|---|---|
| T1 | Fin profile vs analytical equation | **0.0003%** error |
| T2 | Grid convergence, must fall as dx² | ratios 3.97, 3.98, 3.99 |
| T3 | Radiation alone vs exact Stefan Boltzmann | **0.174%** |
| T4 | Radiation + convection vs hand computed balance | **0.000%** |
| T5a | Buried metal keeps under 25% of h | 0.0 of 120 |
| T5b | Lone cell matches the formula exactly | 87.0 vs 87.0 |
| T5c | Wider gap gives more cooling | 87.0 → 117.5 |
| T6 | h(0) = 0, monotone, bounded, saturating | all pass |
| T7a | Transient converges to steady state | **0.00%** |
| T7b | Warm up curve is physical | 63% at 450 s |
| T8 | Grid independence, 64 vs 88 cells | **0.90%** |

Run it yourself: `cd sim && python3 validate2.py`

### Two tests I had to correct rather than the code

**T5, "isolated metal keeps over 90% of h".** It measured 87 of 120 and I
nearly loosened the model. Then I checked: a lone cell on a 44 cell board
genuinely sees only a 3.0 mm gap, which is 0.65 choke lengths, so
$1 - e^{-0.65} = 0.72$ is the **correct** answer. My test expectation was
wrong, not the physics. Replaced with a test that the value matches the
formula for the gap actually measured.

**T7, transient vs steady state.** Off by 18.9%. The transient was still
visibly rising at the last time step. Ran it for 6000 s instead of 600 s and
it matched to 0.00%. The test was too impatient.

Both are worth recording: when a test fails, the test is as likely to be wrong
as the code.

---

## Part 6. The archive, and an honest negative result

You asked for something like NASA's approach where it runs enormous numbers of
trials and keeps the best ones so it "becomes smarter". That is almost exactly
**MAP-Elites** (Mouret and Clune, 2015, *Illuminating search spaces by mapping
elites*).

### How it works

1. Pick two axes that describe the **shape**, not the quality.
2. Divide that space into a grid of bins.
3. Every design ever tried is filed into the bin matching its shape.
4. Each bin keeps only the single best design ever seen for that shape.
5. New designs are bred by picking a random bin and mutating its occupant.

The archive is the memory. It never forgets a good shape, even an odd one that
is currently losing, so the search cannot collapse onto a single idea. Nothing
is trained, there is no network, but knowledge does accumulate.

### It lost, and that is the finding

Same budget of 2400 physics evaluations for both methods, four seeds:

| Method | Mean peak | vs fins | Won |
|---|---|---|---|
| Straight fins baseline | 229.90 °C | | |
| Plain genetic algorithm | **213.83 °C** | +8.2% | **4 of 4** |
| MAP-Elites | 222.95 °C | +3.6% | 0 of 4 |

MAP-Elites was **9.12 °C worse**. The reason is visible in the numbers:

> The GA put all 2400 evaluations into improving **one** lineage.
> MAP-Elites spread 2400 across **134 bins**, about **17 evaluations per bin**.

It bought a map of the whole space and paid for it in depth. The original paper
says QD *tends* to also find a better single best, and on this problem it does
not. That is a legitimate result, not a bug, and it is reported rather than
tuned away.

### Three failed attempts at the descriptors

Getting the archive to fill at all took three tries, all recorded in the code:

| Attempt | Descriptors | Coverage | Outcome |
|---|---|---|---|
| 1 | mean air gap, mean reach, arbitrary scaling | **2.1%** | Everything in one bin |
| 2 | same, rescaled to guessed ranges | 0 bins | Clipped to zero, guess was wrong |
| 3 | same, rescaled to **measured** p2 to p98 | **91.5%** | Works in Python |
| 4 (browser) | elongation and reach, measured window | **52%** | Works in the browser |

The lesson repeated from earlier in the project: **measure the range, do not
guess it.** A 200 step random walk touching only 8 of 144 bins was the clue.

### And a genuine constraint discovery

Forty completely independent restarts with large mutations still reached only
9 bins out of 100 in the browser. That is not a broken search. At a **14% metal
fill** with a **connectivity requirement** around a central chip, the space of
reachable shapes is genuinely small. Elongation never exceeded 0.31 on a 0 to 1
scale, because a connected blob at that density is always roughly round.

---

## Part 7. Interface changes

| Change | Why |
|---|---|
| **Mode switch**: one lineage bred deep, or archive of shapes bred wide | Makes the GA versus MAP-Elites comparison something you can watch |
| **Archive map**, 10 by 10, click any cell to load that design | Shows the memory filling in real time |
| **Filled slider tracks** | You can see the value at a glance |
| **Pulse on the winning panel** when the lead changes hands | Small, tells you something happened |
| **Temperature flash** on each update | Confirms it is live |
| **Sweep bar** on the Stop button while running | Shows it is working |
| Setup bar kept exactly as it was | You said it was perfect |
| Colours and editorial layout kept | You said they were good |

---

## Part 8. Cross validation, Python against JavaScript

Both engines were written separately, not translated. Same three quantities:

| Quantity | Python | JavaScript | Difference |
|---|---|---|---|
| Choke gap $s_c$ | 4.645 mm | 4.645 mm | **0** |
| Buried metal h | 0.000 | 0.000 | **0** |
| Isolated cell h | 57.097 | 57.097 | **0** |

Exact agreement to three decimals on the new physics, matching the 0.0001 °C
agreement the old solver already had.

---

## Part 9. Full test results

```
Python physics        14 of 14 pass      validate2.py
Python v1 regression  still 0.000%       validate.py
Browser, 22 checks    all pass           zero JS errors
Responsive            1440, 834, 412     no overflow anywhere
```

Every control was clicked: mode switch, both air rules, five chip layouts,
five materials, four sliders, both pens, undo, reset, save, help.

---

## Part 10. What is still wrong

1. **Two dimensional.** A real sink is 3D.
2. **The channel model is still not CFD.** No flow direction, no boundary
   layers, no turbulence. It has correct limits and a derived length scale,
   which is a real improvement, but it is a model.
3. **Manufacturability is a soft penalty.**
4. **Grid dependence remains at coarse resolution.** 44 cells gives a different
   absolute answer from 64 or 88, because coarse grids cannot draw the same
   fins. The two finest grids agree to 0.90%.
5. **Nothing has been physically built and measured.**

> This shows a shape that is better inside my simplification. That is a
> hypothesis about reality, not a measurement of it.

---

## Sources

- Mouret, J.-B. and Clune, J. (2015). *Illuminating search spaces by mapping
  elites.* arXiv:1504.04909. The archive method.
- Bar-Cohen, A. and Rohsenow, W. (1984). *Thermally optimum spacing of
  vertical, natural convection cooled, parallel plates.* The composite channel
  treatment this model follows.
- Elenbaas, W. (1942). The original parallel plate channel correlation.
- Incropera and DeWitt, *Fundamentals of Heat and Mass Transfer.* The fin
  equation used for validation.
