"""Variants of how-far-a-line-holds (F-011).

One pixel on its way from noise to a picture. While the noise level t falls, its grey value moves along
x(t) = m + c sqrt(t^2 + s^2). The sampler stands at `t0`, and the step ends at `t1` < t0. Three questions,
each with two numbers:

1. where a step along the tangent lands, and the true value minus that;
2. what the parabola adds for this step, and what is still missing then;
3. the longest step for which the parabola's part stays within `limit` grey levels, from t0 and from t1.

(The fourth checkpoint is code and has no variants.)

`mode`, by the index, is the way the pixel goes. Even, "darker": c > 0, so the grey value falls with t, and
the curve lies above its tangents. Odd, "lighter": c < 0, the other way round, so the two misses and what the
parabola adds are negative.

Everything in 1 and 2 is an exact decimal with at most four places: sqrt(t^2 + s^2) is whole at both ends
of the step, and at t0 the numbers s, t0 and the root are 3, 4 and 5 times the same number, or 4, 3 and 5
times (in turn, every two variants). So the slope at t0 is c times 4/5 or 3/5; with other whole triangles
the answers are long fractions. The answers of 3 are roots.

What a variant must keep, besides the wrong answers below: every grey value of its pages lies between 0 and
255; the step misses by so much that it can be seen, and the parabola takes away more than half of the miss;
the step of 1 is longer than the reach at t0, so that the page after 3 can say that it was too long; and a
step of the reach ends above noise level 0, from t0 and from t1.

A variant is drawn again until every wrong answer misses by more than MARGIN in the field it gets wrong
(a grey value: by half a level; in 3: from one end of the step at least); the rules are written out below, each with the name of the wrong answer it
is there for. A field is also never a number that somebody would try without thinking (`_lazy`): a number
given on the page, 0, 1, one half, or an example of how to type an answer (the form's own, and TYPED, those
on the pages), with either sign. The 30 variants are drawn together, in index order from one seed, so that
they share as little as possible. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants stay the same when one is edited or added.
"""

import math
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261226
MARGIN, FLOOR = 0.03, 0.01  # a wrong value misses by 3% of the right one, and by far more than the form's tolerance
TYPED = [7 / 3, math.sqrt(2 / 3), 200.4]                          # the examples of the pages
FORM = [2 / 3, 1 / 3, 1 / 8, math.sqrt(3) / 2, math.pi / 4]       # and the form's own

FACTORS = (F(1, 2), F(1), F(3, 2))
MIDDLES = (110, 115, 120, 125, 130, 135, 140, 145)
LIMITS = (F(1), F(1, 2))
SPREADS = range(10, 101)
LEVELS = range(5, 131)


def _root(n: int) -> int | None:
    r = math.isqrt(n)
    return r if r * r == n else None


def _short(x: F) -> bool:
    """Whether x is a decimal with at most four places."""
    return (10**4 * x).denominator == 1


def _near(x, y, floor=FLOOR) -> bool:
    """Too close to tell a wrong value y from the right one x."""
    return abs(x - y) <= max(MARGIN * abs(x), floor)


def _lazy(x, givens) -> bool:
    """Whether x is a number to try without thinking, up to a little more than the form's tolerance."""
    return any(abs(abs(x) - abs(g)) <= 1e-3 * (1 + abs(g)) for g in [*givens, 0, 1, 0.5, *TYPED, *FORM])


def _will_do(s, t0, t1, r0, r1, c, m, limit) -> bool:
    step = t0 - t1                                  # the noise falls, so the step in t is -step
    x = lambda r: m + c * r
    slope, bend = c * F(t0, r0), c * F(s * s, r0**3)
    line = x(r0) - slope * step
    miss = x(r1) - line
    adds = bend / 2 * step**2
    miss2 = miss - adds
    if not all(_short(v) for v in (line, miss, adds, miss2)):
        return False
    ahead = x(F(28, 25) * r0)                       # past the start, where the figures end (never past this)
    if not all(0 <= v <= 255 for v in (ahead, x(r0), x(r1), line, line + adds)):
        return False
    if not 1 <= abs(miss) <= 12 or abs(adds) < F(3, 5) or not F(1, 10) <= abs(miss2) <= F(9, 20) * abs(miss):
        return False

    # ---- 1
    level = lambda y: abs(line - y) <= F(1, 2)
    wrong = [
        x(r0) + slope * step,                       # wa_uphill
        x(r0) - c * F(step, 2 * r0),                # wa_no_inner_slope
        x(r0) - 2 * slope * step,                   # wa_half_of_the_root_forgotten
        x(r0) - slope * step / 2,                   # wa_slope_of_the_square
        x(r0) - c * F(t1, r1) * step,               # wa_slope_at_the_end
        x(r0) - c * step,                           # wa_root_of_each_part: sqrt(t^2 + s^2) = t + s
        x(r0) + slope * t1, x(r0) - slope * t1,     # wa_end_for_step, up and down
        x(r1), x(r0),                               # wa_curve_for_line, and no move at all
        -slope * step, line - m,                    # wa_change_typed, and the middle grey left out
    ]
    givens = [s, t0, t1, step, m, float(c), r0, r1]
    if any(level(y) for y in wrong) or _lazy(line, givens) or _lazy(miss, givens):
        return False
    # the misses that go with them, where the line is wrong; the sign; what the pixel moves in all
    if any(_near(miss, x(r1) - y) for y in wrong) or _near(miss, x(r1) - x(r0)):
        return False

    # ---- 2
    wrong = [
        bend * step**2,                             # wa_half_forgotten
        bend / 2 * step, bend / 2,                  # wa_step_not_squared
        c * F(s * s, 2 * r0**2) * step**2,          # wa_square_for_the_cube
        -adds,                                      # wa_step_sign_kept
        c * F(step**2, 2 * r0),                     # wa_only_the_top_changes: x'' = c / r
        -c * F(t0**2 * step**2, 2 * r0**3),         # wa_only_the_bottom_changes: x'' = -c t^2 / r^3
        c * (F(1, r0) + F(t0**2, r0**3)) * step**2 / 2,       # wa_sign_of_the_bottom
        c * (F(1, r0) - F(t0, 2 * r0**3)) * step**2 / 2,      # wa_no_inner_slope
        c * F(s * s, 2 * r1**3) * step**2,          # wa_bend_at_the_end
        c * (F(t0, r0) - F(t1, r1)) * step / 2,     # wa_bend_of_the_whole_step
        bend / 2 * t1**2,                           # wa_end_for_step
        miss, slope * step,                         # wa_whole_miss, the part of the line
        bend * step**2 / 6,                         # a third too much
    ]
    if any(_near(adds, y) for y in wrong) or any(_near(miss2, miss - y) for y in wrong) or _near(adds, miss2) \
            or _near(miss2, miss + adds):           # ..., wa_added_to_the_miss
        return False
    if any(_lazy(v, [*givens, miss, line, x(r0)]) for v in (adds, miss2)):
        return False

    # ---- 3
    size = abs(c)
    reach = lambda r: math.sqrt(2 * limit * r**3 / (size * s * s))
    early, late = reach(r0), reach(r1)
    if early >= F(9, 10) * step or early >= F(9, 10) * t0 or late >= F(9, 10) * t1:
        return False
    if early < F(6, 5) * late:
        return False                                # steps must shrink so that it can be seen
    if any(_lazy(v, [*givens, float(limit), float(adds), float(miss)]) for v in (early, late)):
        return False
    wrong = [
        (early / math.sqrt(2), late / math.sqrt(2)),            # wa_half_forgotten
        (early / 2, late / 2),                                  # wa_half_on_the_wrong_side
        (early**2, late**2), (1 / early, 1 / late),             # wa_root_forgotten, wa_upside_down
        (step * float(limit / abs(adds)),) * 2,                 # wa_shrinks_in_proportion
        (float(limit) * r0 / float(size * t0), float(limit) * r1 / float(size * t1)),   # wa_slope_for_bend
        (_exact(s, t0, float(size), float(limit)), _exact(s, t1, float(size), float(limit))),   # wa_true_miss
        (math.sqrt(2 * limit * r0 / size), math.sqrt(2 * limit * r1 / size)),   # wa_only_the_top_changes
        (t0 - early, t1 - late),                                # wa_where_the_reach_ends
    ]
    # each misses clearly from one end of the step at least, and is never as good as right from the other
    return not any(_near(early, a) and _near(late, b) or min(abs(a / early - 1), abs(b / late - 1)) < 0.006 for a, b in wrong)


def _exact(s, t, size, limit) -> float:
    """The step down from t for which the tangent really misses by `limit` (found by halving)."""
    r = math.hypot(t, s)
    lo, hi = 0.0, float(t)
    for _ in range(60):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if size * (math.hypot(t - h, s) - r + t / r * h) < limit else (lo, h)
    return lo


def _steps() -> list[tuple]:
    """Every (s, t0, t1, r0, r1) with whole roots at both ends."""
    out = []
    for s in SPREADS:
        ends = [(t, r) for t in LEVELS if (r := _root(t * t + s * s))]
        out += [(s, t0, t1, r0, r1) for t0, r0 in ends for t1, r1 in ends if t1 < t0]
    return out


def _all() -> list[dict]:
    rng = np.random.default_rng(SEED)
    pick = lambda things: things[int(rng.integers(len(things)))]
    used: dict = {}

    def fresh(kind, things, key=lambda t: t):
        """One of the things whose key has come up least so far."""
        count = lambda t: used.get((kind, key(t)), 0)
        least = min(map(count, things))
        chosen = pick([t for t in things if count(t) == least])
        used[(kind, key(chosen))] = least + 1
        return chosen

    out = []
    good = {}
    for step in _steps():
        for size in FACTORS:
            for limit in LIMITS:
                for sign in (1, -1):
                    for m in MIDDLES:
                        if _will_do(*step, sign * size, m, limit):
                            good.setdefault((sign, step), []).append((size, limit, m))
    for index in range(COUNT):
        sign = 1 if index % 2 == 0 else -1
        steep = F(4, 5) if index // 2 % 2 == 0 else F(3, 5)
        step = fresh("step", [t for g, t in good if g == sign and F(t[1], t[3]) == steep])
        rest = good[sign, step]
        size = fresh("size", sorted({a for a, _, _ in rest}))
        limit = fresh("limit", sorted({b for a, b, _ in rest if a == size}))
        m = fresh("m", [d for a, b, d in rest if (a, b) == (size, limit)])
        s, t0, t1, _, _ = step
        out.append({"mode": "darker" if sign > 0 else "lighter", "s": s, "t0": t0, "t1": t1,
                    "c": [sign * size.numerator, size.denominator], "m": m,
                    "limit": [limit.numerator, limit.denominator]})
    return out


_DRAWN: list[dict] = []


def make(rng, index) -> dict:
    if not _DRAWN:
        _DRAWN.extend(_all())
    return _DRAWN[index]
