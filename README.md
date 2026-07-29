# FINCH

Evolutionary optimisation of heat sink geometry against a validated
two-dimensional thermal model.

MYP Personal Project.

**Live site:** https://finch-heatsink-ruddy.vercel.app/

---

## Summary

Conventional heat sinks use straight radial fins, a geometry selected for
extrusion economy rather than demonstrated thermal optimality. This project
applies population-based stochastic search to generate heat sink geometry
directly from physics, and evaluates it against a controlled conventional
reference under identical material allocation.

Optimised geometry reduces peak temperature by 3 to 20 percent depending on
the thermal regime, with the greatest benefit in the intermediate conduction
regime where heat reaches a useful but incomplete fraction of the structure.

## Contents

| Path | Contents |
|---|---|
| `finch/` | Interactive tool and written report. Open `finch/home.html` |
| `sim/` | Analysis scripts and recorded results |
| `figures/` | Generated figures |
| `archive/` | Earlier drafts, retained for reference |

## The model

Two-dimensional steady-state conduction with channel-limited convection and
linearised surface radiation.

Convection is reduced where the local air channel falls below a critical gap
derived from an energy balance:

```
s_c      = 2 h L / (rho u c_p)
h_eff(s) = h_iso (1 - exp(-s / s_c))
```

Radiation enters as a linearised coefficient, iterated to convergence because
it depends on temperature:

```
h_rad = eps sigma (T^2 + T_inf^2)(T + T_inf)
```

## Validation

| Test | Reference | Result |
|---|---|---|
| Temperature profile along a fin | Analytical fin equation | 0.0003% |
| Spatial convergence order | Second-order theory | 3.97, 3.98, 3.99 |
| Radiation in isolation | Stefan-Boltzmann balance | 0.174% |
| Radiation with convection | Closed-form lumped balance | 0.000% |
| Transient at long time | Steady-state solution | 0.00% |
| Grid independence, 64 against 88 cells | Self-consistency | 0.90% |

Fourteen assertions in total, all satisfied.

The solver was implemented twice, in Python and JavaScript, as separate
developments rather than a translation. The two agree to 0.0002 degrees C.

## Reproducing the results

Requires Python 3 with numpy, scipy and matplotlib.

```bash
cd sim
python3 validate2.py        # validation suite            ~2 min
python3 cheat_log.py        # objective development       ~1 min
python3 regime2.py          # main result table          ~10 min
python3 mapelites_test.py   # search method comparison    ~8 min
python3 airflow_test.py     # model sensitivity           ~6 min
python3 figures.py          # regenerate all figures     ~10 sec
python3 test_site.py        # verify published values     ~1 min
```

`test_site.py` additionally uses Playwright for browser checks. Without it the
data consistency checks still run.

## References

- Mouret, J.-B. and Clune, J. (2015). Illuminating search spaces by mapping
  elites. arXiv:1504.04909
- Bar-Cohen, A. and Rohsenow, W. (1984). Thermally optimum spacing of vertical,
  natural convection cooled, parallel plates
- Incropera, F. and DeWitt, D. Fundamentals of Heat and Mass Transfer
