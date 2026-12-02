"""
FINCH - the evolution engine
============================

The loop, exactly as described in the plan:

    GENERATE  -> a population of random-ish designs
    SIMULATE  -> score each against the thermal solver
    SELECT    -> keep the best few
    MUTATE    -> breed variations of the winners
    REPEAT

Nobody designs the output. The output is whatever survived.

THE FITNESS FUNCTION IS THE WHOLE CREATIVE ACT. Everything the algorithm
does is a consequence of how we choose to score it - and it will exploit
any loophole we leave. Every version below is kept on purpose, so the
report can show how the rules had to be tightened.
"""

import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from physics import Material, solve, solve_iterative, h_field


# ----------------------------------------------------------------------
# The design problem
# ----------------------------------------------------------------------

class Problem:
    """A cooling brief: where the chip is, how much metal is allowed."""

    def __init__(self, ny=48, nx=48, dx=0.001, mat=None,
                 source_rect=None, budget=0.25, Q_total=5.0,
                 h_radius=3, h_min_frac=0.15):
        self.ny, self.nx = ny, nx
        self.dx = dx
        self.mat = mat or Material()
        self.budget = budget            # max metal as a fraction of the grid
        self.h_radius = h_radius        # airflow occlusion neighbourhood
        self.h_min_frac = h_min_frac    # h retained by fully buried metal
        self.Q_total = Q_total          # watts injected by the chip

        # the heat source: a small rectangle, always solid metal
        if source_rect is None:
            cy, cx = ny // 2, nx // 2
            r = max(2, ny // 12)
            source_rect = (cy - r, cy + r + 1, cx - r, cx + r + 1)
        self.source_rect = source_rect

        self.source = np.zeros((ny, nx), dtype=bool)
        i0, i1, j0, j1 = source_rect
        self.source[i0:i1, j0:j1] = True

        # heat is injected evenly over the source cells
        self.Q = np.zeros((ny, nx))
        self.Q[self.source] = Q_total / self.source.sum()

        self.max_cells = int(budget * ny * nx)

    def __repr__(self):
        return (f"Problem({self.ny}x{self.nx}, dx={self.dx*1000:.1f}mm, "
                f"budget={self.budget:.0%} = {self.max_cells} cells, "
                f"Q={self.Q_total}W)")


# ----------------------------------------------------------------------
# Connectivity - a design is only real if the metal is one piece
# ----------------------------------------------------------------------

def largest_connected(mask, seed):
    """Flood fill from the seed; return only metal reachable from it.

    Floating islands of metal that touch nothing are not a heat sink.
    Without this the algorithm scatters disconnected blobs across the grid
    because they lower the average temperature for free.
    """
    ny, nx = mask.shape
    out = np.zeros_like(mask)
    stack = [tuple(p) for p in np.argwhere(seed & mask)]
    for p in stack:
        out[p] = True
    while stack:
        i, j = stack.pop()
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ii, jj = i + di, j + dj
            if 0 <= ii < ny and 0 <= jj < nx and mask[ii, jj] and not out[ii, jj]:
                out[ii, jj] = True
                stack.append((ii, jj))
    return out


# ----------------------------------------------------------------------
# FITNESS - four versions, kept as evidence
# ----------------------------------------------------------------------

def fitness_v1(mask, prob):
    """v1: minimise MEAN temperature. Naive first attempt.

    EXPLOIT FOUND: the mean is taken over metal cells, so the
    algorithm grows a huge cool fringe far from the chip. Those cells sit
    near ambient and drag the average down, while the chip itself gets
    HOTTER. Optimising the wrong number, beautifully.
    """
    mask = mask | prob.source
    mask = largest_connected(mask, prob.source)
    T = solve(mask, prob.mat, prob.dx, Q=prob.Q)
    return -np.nanmean(T)


def fitness_v2(mask, prob):
    """v2: minimise PEAK temperature. Better - it is what actually matters.

    EXPLOIT FOUND (Day 2): no budget enforcement, so the algorithm simply
    fills the entire grid with metal. Technically optimal, physically absurd
    - infinite material.
    """
    mask = mask | prob.source
    mask = largest_connected(mask, prob.source)
    T = solve(mask, prob.mat, prob.dx, Q=prob.Q)
    return -np.nanmax(T)


def fitness_v3(mask, prob):
    """v3: peak temperature, with a hard material budget.

    EXPLOIT FOUND (Day 3): one-pixel-wide tendrils everywhere. Wonderful
    surface-area-to-mass ratio, impossible to manufacture, and the grid is
    too coarse to model them honestly anyway - a 1-cell fin is exactly at
    the resolution limit, so the simulation is least trustworthy precisely
    where the algorithm wants to live.
    """
    mask = mask | prob.source
    mask = largest_connected(mask, prob.source)
    if mask.sum() > prob.max_cells:
        return -1e9                      # over budget, disqualified
    T = solve(mask, prob.mat, prob.dx, Q=prob.Q)
    return -np.nanmax(T)


def fitness_v4(mask, prob, min_width=2, width_penalty=0.15):
    """v4: peak temperature, hard budget, and a manufacturability penalty.

    A cell is "thin" if it has fewer than 2 orthogonal metal neighbours.
    We do not ban thin features outright - that would over-constrain the
    search - we make them cost something, so they only survive if they
    genuinely earn their place.

    This is the version used for all reported results.
    """
    mask = mask | prob.source
    mask = largest_connected(mask, prob.source)

    n = mask.sum()
    if n == 0:
        return -1e9
    if n > prob.max_cells:
        return -1e9

    T = solve(mask, prob.mat, prob.dx, Q=prob.Q)
    peak = np.nanmax(T)

    # count poorly-supported cells
    nbr = np.zeros(mask.shape, dtype=int)
    for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        sh = np.zeros(mask.shape, dtype=bool)
        ny, nx = mask.shape
        i0, i1 = max(0, -di), min(ny, ny - di)
        j0, j1 = max(0, -dj), min(nx, nx - dj)
        sh[i0:i1, j0:j1] = mask[i0 + di:i1 + di, j0 + dj:j1 + dj]
        nbr += (sh & mask)
    thin = ((nbr < min_width) & mask & ~prob.source).sum()
    thin_frac = thin / max(n, 1)

    return -(peak + width_penalty * thin_frac * (peak - prob.mat.T_inf))


def fitness_v5(mask, prob, min_width=2, width_penalty=0.15):
    """v5: everything in v4, PLUS airflow occlusion.

    v4's blind spot: it assumes h is the same everywhere, so metal buried
    inside a solid lump is credited with shedding heat as well as metal on
    an exposed fin. That is what produced the compact-blob result, and it
    was the biggest single weakness in the whole project.

    v5 makes h depend on local geometry (see physics.h_field). Burying metal
    now costs you the convection you were previously getting for free.

    This is the version used for all airflow-aware results.
    """
    mask = mask | prob.source
    mask = largest_connected(mask, prob.source)

    n = mask.sum()
    if n == 0 or n > prob.max_cells:
        return -1e9

    hm = h_field(mask, prob.mat, radius=prob.h_radius,
                 h_min_frac=prob.h_min_frac)
    T = solve(mask, prob.mat, prob.dx, Q=prob.Q, h_map=hm)
    peak = np.nanmax(T)

    nbr = np.zeros(mask.shape, dtype=int)
    ny, nx = mask.shape
    for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        sh = np.zeros(mask.shape, dtype=bool)
        i0, i1 = max(0, -di), min(ny, ny - di)
        j0, j1 = max(0, -dj), min(nx, nx - dj)
        sh[i0:i1, j0:j1] = mask[i0 + di:i1 + di, j0 + dj:j1 + dj]
        nbr += (sh & mask)
    thin = ((nbr < min_width) & mask & ~prob.source).sum()
    thin_frac = thin / max(n, 1)

    return -(peak + width_penalty * thin_frac * (peak - prob.mat.T_inf))


FITNESS_VERSIONS = {1: fitness_v1, 2: fitness_v2, 3: fitness_v3,
                    4: fitness_v4, 5: fitness_v5}


# ----------------------------------------------------------------------
# The evolutionary loop
# ----------------------------------------------------------------------

def _perimeter(mask):
    """Empty cells orthogonally adjacent to metal - where growth can happen."""
    ny, nx = mask.shape
    per = np.zeros((ny, nx), dtype=bool)
    for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        sh = np.zeros((ny, nx), dtype=bool)
        i0, i1 = max(0, -di), min(ny, ny - di)
        j0, j1 = max(0, -dj), min(nx, nx - dj)
        sh[i0:i1, j0:j1] = mask[i0 + di:i1 + di, j0 + dj:j1 + dj]
        per |= sh
    return per & ~mask


def random_design(prob, rng, fill=None):
    """Grow a random CONNECTED design outward from the heat source.

    ------------------------------------------------------------------
    DESIGN NOTE - Day 3, the most important fix in the project.

    v1 of this function returned uniform random noise:
        m = rng.random(shape) < fill
    That failed badly and it took a while to see why. At ~15% density,
    random noise is almost entirely DISCONNECTED. The fitness function
    calls largest_connected(), which discards every island not touching
    the chip - but mutate() was still counting those discarded cells
    against the material budget.

    Net effect: designs were capped at 472 cells but only ever managed
    ~220 useful ones. The evolved designs lost to straight fins by 100%
    not because evolution failed, but because HALF THE MATERIAL BUDGET
    WAS BEING SPENT ON METAL THAT WAS THROWN AWAY.

    The representation, not the algorithm, was the problem. Growing
    outward from the source makes every cell connected by construction,
    so the budget is spent entirely on metal that actually conducts.
    ------------------------------------------------------------------
    """
    target = int(prob.max_cells * rng.uniform(0.85, 1.0))
    m = prob.source.copy()
    while m.sum() < target:
        per = _perimeter(m)
        cand = np.argwhere(per)
        if len(cand) == 0:
            break
        n_add = max(1, min(len(cand), int(rng.integers(1, 6))))
        pick = rng.choice(len(cand), size=n_add, replace=False)
        for p in np.atleast_1d(pick):
            i, j = cand[p]
            m[i, j] = True
    return m


def _temp_of(mask, prob):
    """Temperature field of a design, used to guide mutation."""
    hm = h_field(mask, prob.mat, radius=prob.h_radius, h_min_frac=prob.h_min_frac)
    return solve(mask, prob.mat, prob.dx, Q=prob.Q, h_map=hm)


def mutate(mask, prob, rng, rate=0.03, blob=True, guided=True):
    """Prune the coldest tips, grow next to the hottest metal.

    ------------------------------------------------------------------
    WHY THIS CHANGED (Day 4). The first version picked cells to add and
    remove completely at random, and randomised about 15% of the design
    every single generation. Measured behaviour:

        gen   0 -> 197.6 C
        gen  25 -> 188.5 C     (62% of all progress, in 8% of the run)
        gen 300 -> 183.0 C     (275 more generations for 5.5 C)

    Two separate faults:

    1. TOO DESTRUCTIVE. rate 0.035 on a 44x44 grid works out at 33
       add/remove operations against a 218 cell budget. A child differed
       from its parent by 15% every generation, which is fine for finding
       the rough shape and hopeless for refining it. Good arrangements
       were being smashed as fast as they appeared.

    2. BLIND. The solver computes a full temperature field to score each
       design, then the mutation operator threw that information away and
       picked cells uniformly at random. The single most useful fact
       available (which metal is cold and useless, which is hot and needs
       help) was being ignored.

    The fix is to spend the information we already paid for:
      - prune preferentially from the COLDEST tips (metal doing no work)
      - grow preferentially beside the HOTTEST metal (where heat is stuck)
      - anneal the rate downward so late generations refine instead of thrash

    Random choices are kept at a low probability so the search can still
    escape local optima.
    ------------------------------------------------------------------
    """
    m = largest_connected(mask | prob.source, prob.source)

    n_ops = max(1, int(rate * prob.ny * prob.nx * 0.5))

    T = _temp_of(m, prob) if guided else None

    # ---- prune: bias towards cold, poorly connected cells ----
    n_prune = int(rng.integers(0, n_ops + 1))
    if n_prune > 0:
        nbr = np.zeros(m.shape, dtype=int)
        ny, nx = m.shape
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            sh = np.zeros(m.shape, dtype=bool)
            i0, i1 = max(0, -di), min(ny, ny - di)
            j0, j1 = max(0, -dj), min(nx, nx - dj)
            sh[i0:i1, j0:j1] = m[i0 + di:i1 + di, j0 + dj:j1 + dj]
            nbr += (sh & m)
        tips = np.argwhere(m & ~prob.source & (nbr <= 2))
        if len(tips) > 0:
            if guided and rng.random() < 0.5:
                t = np.array([T[i, j] for i, j in tips])
                t = np.nan_to_num(t, nan=prob.mat.T_inf)
                # weighted towards the coldest, not strictly coldest first,
                # so the search keeps some freedom
                w = (t.max() - t) + 1e-6
                w = w / w.sum()
                k = min(n_prune, len(tips))
                pick = rng.choice(len(tips), size=k, replace=False, p=w)
            else:
                pick = rng.choice(len(tips), size=min(n_prune, len(tips)),
                                  replace=False)
            for p_ in np.atleast_1d(pick):
                i, j = tips[p_]
                m[i, j] = False
        m = largest_connected(m | prob.source, prob.source)

    # ---- grow: bias towards cells touching hot metal ----
    def _grow_one():
        per = _perimeter(m)
        cand = np.argwhere(per)
        if len(cand) == 0:
            return False
        # NOTE: growth is deliberately RANDOM. Biasing growth towards the
        # hottest neighbouring metal was tried and made things clearly worse
        # (183.0 C -> 195.3 C, diversity 0.28 -> 0.15). Greedily piling metal
        # against the chip is a local optimum: what actually helps is building
        # conducting PATHS outward, which a greedy rule cannot see because the
        # payoff only arrives several cells later.
        i, j = cand[rng.integers(0, len(cand))]
        m[i, j] = True
        return True

    room = prob.max_cells - m.sum()
    n_grow = int(min(room, rng.integers(0, n_ops + 1)))
    for _ in range(max(0, n_grow)):
        if not _grow_one():
            break

    while m.sum() < prob.max_cells * 0.97:
        if not _grow_one():
            break

    return largest_connected(m | prob.source, prob.source)


def crossover(a, b, prob, rng):
    """Splice two parents, then repair connectivity and refill the budget."""
    m = a.copy()
    if rng.random() < 0.5:
        cut = rng.integers(1, prob.nx)
        m[:, cut:] = b[:, cut:]
    else:
        cut = rng.integers(1, prob.ny)
        m[cut:, :] = b[cut:, :]
    m = largest_connected(m | prob.source, prob.source)

    # splicing usually breaks pieces off; spend the freed budget again
    while m.sum() < prob.max_cells * 0.97:
        per = _perimeter(m)
        cand = np.argwhere(per)
        if len(cand) == 0:
            break
        i, j = cand[rng.integers(0, len(cand))]
        m[i, j] = True

    over = m.sum() - prob.max_cells
    if over > 0:
        rem = np.argwhere(m & ~prob.source)
        pick = rng.choice(len(rem), size=min(over, len(rem)), replace=False)
        for p in np.atleast_1d(pick):
            i, j = rem[p]
            m[i, j] = False
        m = largest_connected(m | prob.source, prob.source)
    return m


def evolve(prob, generations=150, pop_size=24, elite=4, seed=0,
           fitness_version=4, mutation_rate=0.03, log_every=10,
           verbose=True):
    """Run the loop. Returns the best design and the fitness history."""
    rng = np.random.default_rng(seed)
    fit_fn = FITNESS_VERSIONS[fitness_version]

    pop = [random_design(prob, rng) for _ in range(pop_size)]
    history = []
    best_mask, best_fit = None, -np.inf

    for gen in range(generations):
        scores = np.array([fit_fn(m, prob) for m in pop])
        order = np.argsort(scores)[::-1]
        pop = [pop[i] for i in order]
        scores = scores[order]

        if scores[0] > best_fit:
            best_fit = scores[0]
            best_mask = pop[0].copy()

        history.append(dict(gen=gen, best=scores[0], mean=scores.mean(),
                            worst=scores[-1]))

        if verbose and (gen % log_every == 0 or gen == generations - 1):
            # report the actual peak temperature, not the raw fitness
            m = largest_connected(pop[0] | prob.source, prob.source)
            T = solve(m, prob.mat, prob.dx, Q=prob.Q)
            print(f"    gen {gen:4d}   peak={np.nanmax(T):7.2f}C   "
                  f"cells={m.sum():5d}/{prob.max_cells}   fit={scores[0]:9.3f}")

        # next generation: elites, then children
        # anneal: explore early, refine late
        frac = gen / max(generations - 1, 1)
        rate_now = mutation_rate * (1.0 - 0.55 * frac)

        newpop = [p.copy() for p in pop[:elite]]
        while len(newpop) < pop_size:
            i, j = rng.integers(0, pop_size // 2, size=2)
            child = crossover(pop[i], pop[j], prob, rng)
            child = mutate(child, prob, rng, rate=rate_now)
            newpop.append(child)
        pop = newpop

    best_mask = largest_connected(best_mask | prob.source, prob.source)
    return best_mask, history


def evaluate(mask, prob, iters=None, airflow=False):
    """Final high-accuracy evaluation.

    Reports the design under BOTH models so we can always see how much of a
    result depends on the constant-h assumption.
    """
    m = largest_connected(mask | prob.source, prob.source)
    T = solve(m, prob.mat, prob.dx, Q=prob.Q)
    hm = h_field(m, prob.mat, radius=prob.h_radius, h_min_frac=prob.h_min_frac)
    T_air = solve(m, prob.mat, prob.dx, Q=prob.Q, h_map=hm)
    T_use = T_air if airflow else T
    return dict(peak=np.nanmax(T_use), mean=np.nanmean(T_use),
                peak_flat=np.nanmax(T), peak_airflow=np.nanmax(T_air),
                cells=int(m.sum()), T=T_use, T_flat=T, T_airflow=T_air, mask=m)


# ----------------------------------------------------------------------
# NOTE ON SOLVER ACCURACY  (found Day 3 - keep for the journal)
# ----------------------------------------------------------------------
# The fitness functions originally called solve_iterative(..., iters=400)
# to keep each evaluation fast. That was wrong in a way that quietly
# corrupted the whole search:
#
#     design cheat_v4, 201 cells
#         400 iterations  -> peak = 232.40 C
#        3000 iterations  -> peak = 266.51 C   (converged)
#        direct solve     -> peak = 266.51 C   (exact)
#
# A 34 C error. Worse than the size of the error is its DIRECTION: an
# unconverged solve always UNDER-estimates the peak, and it under-estimates
# most for designs where heat has to travel furthest. So evolution was
# partly selecting for "designs my solver converges on quickly" rather than
# "designs that run cool" - optimising an artifact of the numerical method.
#
# Fix: at these grid sizes (40x40 to 64x64) the direct sparse solve is not
# only exact, it is ~20x FASTER than 400 SOR sweeps (2.5 ms vs 50 ms),
# because the system is small and scipy's factorisation is very good.
# solve_iterative is retained only as the reference for the browser
# implementation, where a sparse LU is not available.
# ----------------------------------------------------------------------
