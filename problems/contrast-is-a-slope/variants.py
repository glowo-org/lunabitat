"""Variants of contrast-is-a-slope (F-011).

One tone curve per variant, f(x) = x + a x (1 - x) on greys from 0 (black) to 1 (white), and four
questions about its slope 1 + a (1 - 2x):

1. a piece of the curve's lookup table, on greys 0 to 255: the greys `v`, `s` apart, and what the
   curve makes of them, `T`, rounded to whole numbers. The learner gives the slope between the two
   neighbours of the middle entry, what becomes of a difference `d` in the photo, and which
   difference in the photo becomes `D` on the screen;
2. a grey `x0`: the slopes from x0 to x0 + h for h = 1/10 and 1/100, and where they settle;
3. a grey `x1`: the slope and the intercept of the tangent there;
4. a factor `k`: the grey at which the slope is k.

What varies, besides the numbers. By the index: the sign of a (even: "lighter", the curve bends up
and the slope falls from black to white; odd: "darker", the other way round), its size (five sizes,
three times each with each sign), whether x0 is a dark or a light grey (x1 is on the other side of
1/2), and whether the grey of slope k is dark or light. So slopes above and below 1 both come up,
within an attempt too. The size 2/5 of the first plan is left out: such a weak curve bends less than
the rounding of its table hides.

Everything is exact. All numbers of 2 to 4 are decimals with one digit (a: two), so their answers
are short decimals; the grey of slope k is a fraction with a denominator up to 32. In 1 the slope is
a fraction with the denominator 2, 4, 5 or 8, and `d` and `D` are chosen so that both answers about
them are whole greys.

A part is redrawn until every wrong answer of its checkpoint misses by more than MARGIN in the
field it gets wrong; the rules are written out below, each with the name of the wrong answer it is
there for. A field is also never a number that somebody would try without thinking (`_lazy`): a
number given on the page, 0, 1, one half, or an example of how to type an answer (the form's own
examples, and TYPED, the one on the overview), with either sign. The 30 variants are drawn together,
in index order from one seed, so that no two share a table, or a curve with the same x0, x1 or k.
`rng` is not used.

This file reads neither ref.py nor wrong/: the variants stay the same when one is edited or added.
"""

import math
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261226
MARGIN = F(1, 50)  # a wrong value misses by 2% of the right one, and by at least 1/100
SIZES = (F(1, 2), F(3, 5), F(3, 4), F(4, 5), F(1))
TENTHS = [F(n, 10) for n in range(1, 10)]
TYPED = [F(7, 3)]  # the overview's example of a fraction
FORM = [F(2, 3), F(1, 3), F(1, 8), F(math.sqrt(3) / 2), F(math.pi / 4)]  # and the form's


def _near(x, y) -> bool:
    """Too close to tell a wrong value y from the right one x."""
    return abs(x - y) <= max(MARGIN * abs(x), F(1, 100))


def _lazy(x, givens) -> bool:
    """Whether x is a number to try without thinking (the test is exact, up to the form's tolerance)."""
    return any(abs(abs(x) - abs(g)) <= F(1, 1000) for g in [*givens, 0, 1, F(1, 2), *TYPED, *FORM])


def _f(a, x):
    return x + a * x * (1 - x)


def _slope(a, x, h=0):
    """The slope from x to x + h; with h = 0, where it settles."""
    return 1 + a * (1 - 2 * x - h)


# ---- checkpoint 1: the table

def _tables(a) -> list[dict]:
    """Every piece of the table of this curve that will do: five entries, `s` apart."""
    out = []
    for s in (16, 20, 25):
        for mid in range(3 * s if s != 20 else 50, 256 - 2 * s, s if s != 20 else 10):
            v = [mid + k * s for k in (-2, -1, 0, 1, 2)]
            T = [math.floor(255 * _f(a, F(x, 255)) + F(1, 2)) for x in v]
            steps = [y - x for x, y in zip(T, T[1:])]
            # the page after says that the steps shrink (or grow) all the way, in spite of the rounding
            if any((y - x) * a >= 0 for x, y in zip(steps, steps[1:])):
                continue
            slope = F(T[3] - T[1], 2 * s)
            if slope.denominator not in (2, 4, 5, 8) or abs(slope - 1) < F(1, 8):
                continue
            wrong = [
                F(T[2], v[2]),                             # wa_output_over_input
                F(steps[1], s), F(steps[2], s),            # wa_one_side_only (either side)
                1 / slope,                                 # wa_run_over_rise
                F(T[3] - T[1], s),                         # wa_divides_by_one_step
            ]
            if any(_near(slope, w) for w in wrong) or _lazy(slope, [*v, *T, s]):
                continue
            pairs = _pairs(slope, v, T, steps, s, wrong)
            if pairs:
                out.append({"s": s, "v": v, "T": T, "slope": slope, "pairs": pairs})
    return out


def _pairs(slope, v, T, steps, s, wrong) -> list[tuple[int, int]]:
    """The differences in the photo to ask about: `d`, given, and `din`, to find from D = slope din. Both
    small enough for two greys between the neighbours of the middle entry, both answers whole."""
    q, shift, found = slope.denominator, T[2] - v[2], []
    for d in range(max(q, 4), 17, 1):
        for din in range(max(q, 4), 25, 1):
            if d % q or din % q or d == din:
                continue
            out, D = slope * d, slope * din
            shown = [*v, *T, s, 2 * s, *steps, T[3] - T[1]]
            if D > 40 or d == s or _lazy(out, [*shown, d, D]) or _lazy(din, [*shown, d, D]):
                continue
            if any(_near(out, w * d) or _near(din, D / w) for w in wrong):
                continue
            # wa_difference_unchanged; wa_multiplies_both_ways; the greys' own shift added or taken off
            if any(_near(out, w) for w in (d, d + shift, d - shift)):
                continue
            if any(_near(din, w) for w in (D, D * slope, D + shift, D - shift)):
                continue
            found.append((d, din))
    return found


# ---- checkpoint 2: the formula

def _start(a, x0) -> bool:
    """Whether x0 will do for checkpoint 2."""
    if x0 > F(4, 5):
        return False  # x0 + 1/10 would touch white, and the enlarged square of the figures would pass it
    q1, q2, m = _slope(a, x0, F(1, 10)), _slope(a, x0, F(1, 100)), _slope(a, x0)
    gain = _f(a, x0) / x0
    # wa_output_over_input, wa_run_over_rise, no change of any difference, the first slope, wa_bracket_slip
    if any(_near(m, w) for w in (gain, 1 / m, 1, q1, 1 + a)):
        return False
    if any(_near(q, w) for q in (q1, q2) for w in (gain, 1 / q, q / 10, q / 100)):  # ..., wa_never_divided
        return False
    if _near(q1, _slope(a, x0, F(-1, 10))):  # wa_step_to_the_left
        return False
    if abs(m - q2) < 10 * F(1, 10000) * (1 + abs(m)):  # wa_stops_at_the_last_step: far over the form's tolerance
        return False
    return not any(_lazy(q, [a, x0, x0 + F(1, 10), x0 + F(1, 100), F(1, 10), F(1, 100)]) for q in (q1, q2, m))


# ---- checkpoint 3: the best line

def _line(a, x0, x1) -> bool:
    """Whether the tangent at x1 will do, after checkpoint 2 at x0."""
    f, m = _f(a, x1), _slope(a, x1)
    b = f - m * x1
    if x1 in (x0, 1 - x0) or abs(b) < F(1, 50):
        return False
    old, long = _slope(a, x0), _slope(a, x1, F(1, 10))
    # wa_slope_of_the_old_grey, wa_long_step, wa_line_from_black (slope f/x, b = 0), the slope upside down
    if any(_near(m, w) for w in (old, long, f / x1, 1 / m)):
        return False
    # wa_height_as_intercept, wa_intercept_sign; and the lines above with their own intercepts
    if any(abs(b - w) < F(1, 100) for w in (f, m * x1 - f, f - old * x1, f - long * x1, 0)):
        return False
    givens = [a, x0, x1]
    return not (_lazy(m, givens) or _lazy(b, givens))


# ---- checkpoint 4: the grey of a given slope

def _asked(a, x0, x1, k):
    """The grey at which the slope is k, or None when this k will not do."""
    x = (1 - (k - 1) / a) / 2
    if abs(k - 1) < F(1, 10) or not F(2, 25) <= x <= F(23, 25) or x.denominator > 32 or x.denominator in (1, 2, 5, 10):
        return None  # a plain tenth would be one of the greys of these pages, and easy to guess
    if any(abs(x - w) < F(1, 50) for w in (x0, x1, F(1, 2))):
        return None
    wrong = [2 * x, 1 - x, x - F(1, 20)]  # wa_gain_equals_k: f(x)/x = k; wa_other_end; wa_long_step
    c = 1 + a
    if c * c >= 4 * a * k:  # wa_value_equals_k: f(x) = k, where the curve gets that far
        root = math.sqrt(c * c - 4 * a * k)
        wrong += [F((float(c) + sign * root) / float(2 * a)) for sign in (1, -1)]
    if any(_near(x, w) for w in wrong) or _lazy(x, [a, abs(k - 1), x0, x1, k]):
        return None
    return x


# ---- the 30 variants

def _all() -> list[dict]:
    rng = np.random.default_rng(SEED)
    pick = lambda things: things[int(rng.integers(len(things)))]
    out, seen = [], set()
    for index in range(COUNT):
        t = index // 2
        size, turn = t % len(SIZES), t // len(SIZES)
        a = SIZES[size] * (1 if index % 2 == 0 else -1)
        side = lambda x, light: (x > F(1, 2)) == bool(light)
        table = pick([c for c in _tables(a) if (a, "slope", c["slope"]) not in seen and (a, "v", c["v"][2]) not in seen])
        light = (size + turn) % 2
        x0 = pick([x for x in TENTHS if side(x, light) and _start(a, x) and (a, "x0", x) not in seen])
        x1 = pick([x for x in TENTHS if side(x, not light) and _line(a, x0, x) and (a, "x1", x) not in seen])
        ks = [(k, _asked(a, x0, x1, k)) for k in (F(n, 20) for n in range(2, 39))]
        ks = [(k, x) for k, x in ks if x is not None and side(x, (t // 2 + index) % 2) and (a, "k", k) not in seen]
        k, _ = pick([c for c in ks if c[1].denominator != 4] or ks)  # a quarter is a guess too, where there is a choice
        seen |= {(a, "slope", table["slope"]), (a, "v", table["v"][2]), (a, "x0", x0), (a, "x1", x1), (a, "k", k)}
        d, din = pick(table["pairs"])
        out.append({"mode": "lighter" if a > 0 else "darker", "a": float(a),
                    "s": table["s"], "v": table["v"], "T": table["T"], "d": d, "D": int(table["slope"] * din),
                    "x0": float(x0), "x1": float(x1), "k": float(k)})
    return out


_DRAWN: list[dict] = []


def make(rng, index) -> dict:
    if not _DRAWN:
        _DRAWN.extend(_all())
    return _DRAWN[index]
