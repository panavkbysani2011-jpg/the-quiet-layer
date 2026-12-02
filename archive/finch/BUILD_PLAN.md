# Building it for real

This closes the biggest gap in your project. Right now every number is
computational, and two of your own programs agreeing is not the same as
agreeing with reality. A physical test fixes that, and it is the single highest
value thing you can still do.

Everything below is calculated from your own corrected model, not guessed.

---

## The experiment in one sentence

Cut two aluminium plates, one conventional fin shape and one shape produced by
your optimiser, using **the same mass of metal**, heat both with identical
resistors, and measure whether the optimised one runs cooler by the amount your
simulation predicts.

---

## The design, calculated for safety

I ran your model at several power levels to find a version that is warm enough
to measure but cannot burn you.

| Power | Conventional | Optimised | Predicted gain | Safe? |
|---|---|---|---|---|
| 1.0 W | 56.8 °C | 48.0 °C | 15.5% | yes |
| **1.5 W** | **71.3 °C** | **58.4 °C** | **18.0%** | **yes, use this** |
| 2.0 W | 85.0 °C | 67.6 °C | 20.4% | getting hot |
| 2.5 W | 98.0 °C | 79.1 °C | 19.3% | too hot to touch |

**Use 1.5 watts.** A 13 °C difference is comfortably larger than the error of a
cheap thermometer, and 71 °C is hot but will not injure you.

### Specification

| Parameter | Value |
|---|---|
| Plate size | 100 mm × 100 mm |
| Material | Aluminium sheet, 1 mm thick |
| Metal budget | 22 percent of the square, identical for both designs |
| Heat sources | Two resistors, opposite corners |
| Power | 1.5 W total, so 0.75 W per resistor |
| Ambient | Room temperature, no fan, still air |

Two separated heat sources is deliberate. It is where your model predicts the
largest effect, and it is the case that matters for modern processors.

---

## Shopping list

Everything is available on Amazon India or a local electronics market. Total
should be under about 2,000 rupees.

| Item | Spec | Approx cost | Notes |
|---|---|---|---|
| Aluminium sheet | 1 mm thick, 150 × 300 mm | 300 | Enough for both plates plus mistakes |
| Power resistors | 2 × 100 ohm, 5 W, wirewound | 100 | The 5 W rating is headroom, you will run them at 0.75 W |
| DC power supply | 12 V, 1 A adapter | 300 | Or a bench supply if your school has one |
| Digital thermometer | K-type thermocouple, or an IR thermometer | 700 | K-type is more accurate for contact measurement |
| Thermal paste | Any small tube | 150 | To bond resistors to the plate |
| Multimeter | Basic | 400 | To confirm the actual power |
| Tin snips | Hand shears for sheet metal | Borrow | Or use a school workshop |
| Files | Metal file, medium | Borrow | To smooth cut edges |

**If your school has a laser cutter or CNC**, ask. It will cut the evolved shape
far more accurately than snips, and the comparison becomes much cleaner.

---

## Working out the power

You need 0.75 W per resistor. Use `P = V² / R`.

With a 12 V supply and a 100 ohm resistor:
```
P = 12² / 100 = 144 / 100 = 1.44 W per resistor
```
That is too much. Wire the **two resistors in series**:
```
Total resistance = 200 ohm
Total power = 12² / 200 = 0.72 W total, 0.36 W each
```
Too little. Use a **9 V supply with the resistors in parallel**, or simplest:
run each resistor from 8.7 V.

**The practical approach:** buy an adjustable supply or a USB-C trigger board,
set the voltage, and use the multimeter to measure actual current. Then
`P = V × I`. Adjust until the total reads 1.5 W. Record the real number, not the
intended one.

---

## Method

1. **Get the two shapes.** Open your tool, set two chips in opposite corners and
   thin steel or aluminium. Run it. Screenshot both panels. The conventional
   design is the left panel, the optimised is the right.

2. **Scale to 100 mm.** Your grid is 44 cells across. On a 100 mm plate each
   cell is 2.27 mm. Print the two shapes at that scale on paper.

3. **Verify equal mass.** This is the most important step. Cut both plates, then
   **weigh them on a kitchen scale.** They must match within about 2 percent. If
   they do not, file the heavier one down. Photograph the scale readings, this
   is a specimen.

4. **Mount the resistors.** Thermal paste, one in each corner position matching
   your simulation. Let them sit flat against the metal.

5. **Wire both plates identically.** Same supply, same voltage, same resistors.
   If you can only test one at a time, test in the same room within the same
   hour so ambient does not drift.

6. **Wait for steady state.** Aluminium at this size takes roughly 15 to 20
   minutes to stop rising. Record temperature every 2 minutes until three
   consecutive readings agree. That curve is itself a good specimen.

7. **Measure the peak.** Take the reading at the hottest point, which will be on
   or next to a resistor. Take three readings and average them.

8. **Repeat.** At least three runs per plate, letting them cool fully between.
   Report the mean and the spread.

---

## Safety, read this before you start

- **Do not use mains voltage.** A 12 V adapter or power bank only.
- **71 °C will hurt if you hold it.** Use pliers or let it cool.
- Do the wiring with the supply **unplugged**.
- Cut sheet metal with **gloves and eye protection**. The edges are sharp enough
  to cut you badly.
- Have an adult present for the cutting, and ideally do it in the school
  workshop.
- Do not leave it powered unattended.

---

## What to record

Build a results table like this:

| Run | Plate | Ambient °C | Voltage V | Current A | Power W | Peak °C |
|---|---|---|---|---|---|---|
| 1 | Conventional | | | | | |
| 2 | Conventional | | | | | |
| 3 | Conventional | | | | | |
| 4 | Optimised | | | | | |
| 5 | Optimised | | | | | |
| 6 | Optimised | | | | | |

Then compare:

| | Predicted | Measured |
|---|---|---|
| Conventional peak | 71.3 °C | |
| Optimised peak | 58.4 °C | |
| Improvement | 18.0% | |

---

## What if the measurement disagrees with the model?

**This is the most important paragraph in this document.**

Your model is two dimensional, it uses a simplified airflow model, and it does
not include the thermal mass of the resistors or heat lost down the wires. It
would be surprising if the numbers matched exactly.

**A disagreement is a result, not a failure.** Report it honestly and explain
what could cause it:

- The model treats the plate as flat with air on both faces. A real plate
  sitting on a desk has one face partly blocked.
- Real resistors are lumps that spread heat before it reaches the plate. The
  model injects heat into flat cells.
- Room air moves even when it feels still.
- Cut edges are rough, which slightly increases surface area.

If the measured improvement is in the same direction and roughly the same size,
that is a strong validation. If it is the same direction but smaller, that is
still useful and honest. If it goes the other way entirely, that is genuinely
interesting and worth investigating, and it would be the best material in your
whole report.

Do not adjust your model to match your measurement after the fact. Record what
you predicted first, then what you measured.

---

## New specimens this produces

| ID | What |
|---|---|
| B11 | Photograph of the two cut plates side by side |
| B12 | Kitchen scale readings proving equal mass |
| B13 | Photograph of the test rig wired up |
| B14 | Warm-up curve, temperature against time |
| B15 | Results table, three runs per plate |
| C6 | Predicted against measured comparison |

That is six more specimens and it turns your project from a simulation study
into an experimental one.

---

## Honest note on the simulation

While calculating the safe power levels for this build, I found and fixed a bug
in `sim/physics2.py`. The Python solver had the same radiation oscillation
problem that was corrected in the browser version earlier: at 5 W the peak
temperature sequence read 975, 105, 801, 139, 726, 160 and was still swinging
after fourteen passes, so the answer depended on where the loop stopped.

That produced physically impossible output, where increasing the power made the
plate cooler. Damping the radiation update by half per pass fixed it, and the
sequence now settles. All 14 validation assertions still pass.

The corrected file is `sim/physics2.py`. This is worth writing into your process
journal, because you found it by asking a practical question about whether the
thing was safe to build.
