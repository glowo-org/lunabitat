"""Variants of derivatives-gate (F-011): one network per attempt, in which every weight is frozen except one, w.

    w0                      where w stands now: the middle measurement of 1, the weight of 2, the start of the step in 5
    s, measured, fall       1: the loss of one batch at w0 - s, w0 and w0 + s, and by how much the loss should fall
    m, x1, x2               2: the frozen weight beside w, and the two features, in z = (x1 w + x2 m) / sqrt(w^2 + m^2)
    answer, now, goal, x    3: the right answer ("yes" or "no"), the probability of "yes" now and the one wanted, both as
                            [numerator, denominator], and the feature in z = x w + b
    N, C, B, A, D           4 and 5: the loss on all the data, L(w) = (N + C w + B w^2 + A w^3) / D
    narrow, wide            4: the two ranges, [lowest w, highest w]
    step, limit             5: the change of w in one training step, and how far the line and the parabola may be apart

Modes, spread evenly by the index: the right answer of 3 (even: yes, odd: no); the sign of A (pairs of indices in turn), so the
hump lies to the left of the valley or to the right, and the low end of the wide range too. w0 lies on the valley's side of the
hump, where the loss bends up: a step down from there leads towards the valley, and the line promises more than the step brings.
It is inside both ranges, and so are w0 - s and w0 + s.

How the numbers stay exact. In 2, (w0, m) is a 3-4-5 pair and the length a short decimal, so both parts are short decimals. In 3
the change of the score is the logarithm of a fraction. In 4 the slope 3A (w - valley)(w - hump) / D has whole coefficients, the
valley is a fourth or a fifth and the hump a half or a third: a table of whole numbers shows neither, and the valley is never the
middle between two whole numbers, which is the first guess. The lowest losses have four decimals at most. In 5
w0 is whole or a half, and so the line and the parabola end in short decimals.

In 4 every variant has both cases: in the narrow range the lowest loss is in the valley, in the wide one at an end. (With one range
an answer that forgets the ends would pass wherever the valley wins, and one that only looks at the ends wherever it does not.)

The batch of 1 is a part of the data of 5, so its loss is near L(w0) there, and its slope has the same sign and a similar size.

A draw is kept only when every wrong answer misses by more than MARGIN in the field it gets wrong; the rules are written out below,
each with the name of the wrong answer it is there for. A field is also never a number that somebody would try without thinking
(`_lazy`): a number given on the page, 0, 1, one half, or an example of how to type an answer, with either sign. The 30 variants are
drawn together, in index order from one seed, so that they share as little as possible: no two have the curve, w0 and the step in
common, not even as mirror images. `rng` is not used.

This file reads neither ref.py nor wrong/, nor the practice problems of the block: their numbers are written out below.
"""
import math
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261226
MARGIN, FLOOR = 0.02, 0.004                                      # a wrong value misses by 2% of the right one, and by this much
TYPED = [7 / 3, math.sqrt(2 / 3), math.log(3) / 2, 0.7]          # the examples of the overview
FORM = [2 / 3, 1 / 3, 1 / 8, math.sqrt(3) / 2, math.pi / 4]      # and the form's own

LEGS = {F(1): F(3, 4), F(3, 2): F(2), F(2): F(3, 2), F(3): F(4), F(4): F(3)}       # w0 and m, up to signs
SCALES = (20, 25, 40, 50, 80, 100, 125, 200, 250)
STEPS = (F(1, 5), F(1, 4), F(3, 10), F(2, 5), F(1, 2), F(3, 5))
LIMITS = (F(1, 100), F(1, 50), F(1, 40), F(3, 100), F(1, 25), F(1, 20))
FEATURES = (F(4, 5), F(6, 5), F(8, 5), F(12, 5), F(16, 5), F(4))  # sizes that *Sure and Wrong* does not use

# The numbers of the practice problems that an attempt could meet again. The slopes of the tables in *Contrast Is a Slope*:
TABLE_SLOPES = {F(5, 8), F(3, 4), F(4, 5), F(7, 8), F(9, 8), F(6, 5), F(5, 4), F(11, 8), F(7, 5), F(3, 2), F(13, 8)}
# ..., the probabilities that *Sure and Wrong* moves, from and to (the pairs with 1 - p are left out too):
MOVES = {(F(a, b), F(c, d)) for a, b, c, d in (
    (1, 3, 7, 9), (1, 5, 2, 3), (1, 5, 3, 5), (1, 5, 7, 10), (1, 6, 5, 7), (1, 6, 6, 7), (1, 6, 9, 10), (1, 7, 2, 3), (1, 7, 3, 4),
    (1, 7, 3, 5), (1, 8, 5, 6), (1, 8, 6, 7), (1, 9, 3, 4), (1, 9, 4, 5), (1, 9, 7, 9), (1, 10, 3, 5), (1, 10, 7, 8), (1, 10, 7, 9),
    (2, 5, 3, 4), (2, 5, 5, 7), (2, 7, 4, 5), (2, 7, 7, 9), (2, 9, 5, 6), (3, 8, 2, 3), (3, 8, 7, 8), (3, 8, 8, 9), (3, 10, 2, 3),
    (3, 10, 7, 8), (3, 10, 8, 9), (3, 10, 9, 10))}
# (The turning points of *When to Stop* are whole, the triangles of *What One Pixel Costs* have other sides, and the curves of
# *How Far a Line Holds* are roots, so nothing of theirs can come back.)


def _near(x, y) -> bool:
    """Too close to tell a wrong value y from the right one x."""
    x = float(x)
    return abs(x - float(y)) <= max(MARGIN * abs(x), FLOOR)


def _lazy(x, givens) -> bool:
    """Whether x is a number to try without thinking, up to a little more than the form's tolerance."""
    x = abs(float(x))
    return any(abs(x - g) <= 1e-3 * (1 + g) for g in map(abs, [*map(float, givens), 0, 1, 0.5, *TYPED, *FORM]))


def _short(x, places=4) -> bool:
    """Whether a fraction is a decimal with so many places at most."""
    return (F(x) * 10**places).denominator == 1


# ---- checkpoint 4: the loss on all the data

def _curves(sign) -> list[dict]:
    """The curves A w^3 + B w^2 + C w that will do, by their turning points."""
    out = []
    for size, parts in ((8, 4), (5, 5), (10, 5)):
        A = sign * size
        for v in (F(k, parts) for k in range(-14, 15) if math.gcd(k, parts) == 1):
            for h in (F(k, q) for q in (2, 3) for k in range(-3 * q, 3 * q + 1) if math.gcd(k, q) == 1):
                if (v > h) != (sign > 0) or abs(v - h) < 1:
                    continue
                B, C = -F(3 * A, 2) * (v + h), 3 * A * v * h
                if B.denominator > 1 or C.denominator > 1 or abs(B) < 2 or abs(B) > 30 or abs(C) > 40:
                    continue
                if math.gcd(A, int(B), int(C)) > 1:                          # the same curve has a smaller A
                    continue
                root = lambda a: math.sqrt(max(0, float(B * B - a * C)))     # of 3a w^2 + 2B w + C
                pair = lambda a, b, r: tuple(sorted(((-b - r) / a, (-b + r) / a), reverse=sign > 0))
                b, r = float(B), root(3 * A)
                wrong = [
                    (h, v),                                                  # wa_min_and_max_swapped
                    pair(A, b, root(A)),                                     # wa_factor_forgotten: the slope of w^3 taken as w^2
                    (0, -2 * B / (3 * A)), (-2 * B / (3 * A), 0),            # wa_linear_term_dropped
                    pair(1.5 * A, b, r),                                     # wa_not_halved, in the quadratic formula
                    (-v, -h), (-h, -v),                                      # wa_signs_of_the_roots
                    (-B / (3 * A), -B / (3 * A)),                            # wa_slope_of_the_slope
                ]                                                            # (and no v or h is a whole number: wa_best_whole_number)
                if any(_near(v, x) or _near(h, y) for x, y in wrong) or _lazy(v, [A, B, C]) or _lazy(h, [A, B, C]):
                    continue
                out.append({"A": A, "B": int(B), "C": int(C), "valley": v, "hump": h})
    return out


def _losses(curve) -> list[tuple[int, int]]:
    """The scales D and constants N with which this curve is a loss that will do, with an end below the valley."""
    A, B, C, v, h = (curve[k] for k in ("A", "B", "C", "valley", "hump"))
    at = lambda w: C * w + B * w * w + A * w**3
    low, top, back, out = at(v), at(h), (3 * h - v) / 2, []
    beyond = [at(w) for w in range(-5, 6) if (w - back) * A < 0]
    for D in SCALES:
        if not D <= 10 * (top - low) or not _short(low / D):     # the hump is a tenth above the valley, so that it can be seen
            continue
        ends = [y for y in beyond if y <= low - F(D, 20)]
        if ends:
            least, most = max(F(3 * D, 10) - low, F(D, 10) - max(ends)), min(F(8 * D, 5) - low, F(7 * D, 2) - top)
            out += [(D, N) for N in range(5, 700, 5) if least <= N <= most]
    return out


def _ranges(curve, N, D, w0) -> list[tuple]:
    """The pairs of ranges that will do, narrow and wide, with w0 inside both."""
    A, B, C, v, h = (curve[k] for k in ("A", "B", "C", "valley", "hump"))
    loss = lambda w: float(N + C * w + B * w * w + A * w**3) / D
    low, top, side = loss(v), loss(h), 1 if A > 0 else -1    # `side`: of the hump, the one on which the valley is
    back = (3 * h - v) / 2                                   # beyond the hump the loss is as low as in the valley again
    values = {w: loss(w) for w in range(-5, 6)}
    high = min(5, low + 8 * (top - low))                     # an end above this would make the rest of the curve look flat
    rises = [w for w, y in values.items() if side * w > side * v and side * w > side * w0 and low + 0.05 <= y <= high]
    nears = [w for w, y in values.items() if side * back < side * w < side * v and side * w < side * w0 and y >= low + 0.05]
    fars = [w for w, y in values.items() if side * w < side * back and 0.0999 < y <= low - max(0.05, (top - low) / 6)]
    out = []
    for rise in rises:                                       # the end behind the valley is the same for both ranges
        for near in nears:
            for far in fars:
                ends = [values[rise], values[near], values[far]]
                wrong = [
                    (low, low),                                      # wa_ignores_the_end
                    (min(ends[:2]), ends[2]),                        # wa_ends_only
                    (ends[0], ends[0]), (ends[0], ends[2]),          # the end behind the valley
                    (top, top),                                      # wa_hump_for_valley
                    (ends[2], ends[2]),                              # wa_beyond_the_range
                    (v, far),                                        # wa_place_typed
                    (low * D, ends[2] * D),                          # wa_not_divided
                    (low - N / D, ends[2] - N / D),                  # wa_constant_forgotten
                    (values[math.floor(v)], ends[2]), (values[math.ceil(v)], ends[2]),  # wa_best_whole_number
                ]
                if any(_near(low, a) and _near(ends[2], b) for a, b in wrong) or _near(low, ends[2]):
                    continue
                givens = [N, D, N / D, A, B, C, rise, near, far]
                if not (_lazy(low, givens) or _lazy(ends[2], givens)):
                    out.append((sorted((near, rise)), sorted((far, rise))))
    return out


# ---- checkpoint 5: one step of training

def _steps(curve, N, D, w0) -> list[tuple]:
    """The steps down from w0, towards the valley, and the limits that will do."""
    A, B, C, v, D = curve["A"], curve["B"], curve["C"], curve["valley"], F(D)
    loss = lambda w: (N + C * w + B * w * w + A * w**3) / D
    slope = lambda w: (C + 2 * B * w + 3 * A * w * w) / D
    bend = lambda w: (2 * B + 6 * A * w) / D
    g, c, here = slope(w0), bend(w0), loss(w0)
    if not F(3, 20) <= abs(g) <= F(5, 2):
        return []
    out = []
    for size in STEPS:
        if size > abs(w0 - v) - F(1, 10):                    # the step ends before the valley, whose loss is known from 4
            continue
        e = -size if g > 0 else size
        line, adds, true = here + g * e, c * e * e / 2, loss(w0 + e)
        par = line + adds
        if not all(_short(x, 5) for x in (line, par, true)) or line < F(1, 20) or true >= here - F(1, 50):
            continue
        # the page after says that the parabola misses far less than the line, and this must be seen
        if abs(adds) < F(1, 80) or 3 * abs(true - par) > abs(true - line) or abs(true - par) < F(1, 500):
            continue
        # (the third part is small by its nature: wa_true_loss misses `par` by 1/500 at least, and `line` by far more)
        wrong_line = [
            here - g * e,                                     # wa_uphill
            here, abs(g * e), abs(g), par, true,              # ..., wa_change_typed, wa_slope_typed, wa_true_loss
            here + e * (C + 2 * B * w0 + A * w0 * w0) / D,    # wa_factor_forgotten
            here + g * e * D, here + slope(w0 + e) * e,       # wa_slope_not_divided, wa_slope_at_the_end
        ]
        wrong_par = [
            here - g * e + adds,                              # wa_uphill
            line + 2 * adds, line - adds, line,               # wa_half_forgotten, wa_sign_of_the_bend
            abs(adds), abs(g * e + adds),                     # wa_change_typed
            line + c * e / 2,                                 # wa_step_not_squared
            line + (2 * B + 3 * A * w0) / D * e * e / 2,      # the 2 of w^2 forgotten in the slope of 3A w^2 (no file)
            line + bend(w0 + e) * e * e / 2,                  # wa_bend_at_the_end
            line + g * e * e / 2, line + abs(g) * e * e / 2,  # wa_slope_for_bend, with the sign and without
        ]
        if any(_near(line, x) for x in wrong_line) or any(_near(par, x) for x in wrong_par):
            continue
        for limit in LIMITS:
            far = math.sqrt(2 * limit / abs(c))
            slipped = abs(2 * B + 3 * A * w0) / D
            wrong = [
                math.sqrt(limit / abs(c)),                    # wa_half_forgotten
                math.sqrt(limit / abs(c) / 2),                # wa_half_on_the_wrong_side
                2 * limit / abs(c),                           # wa_root_forgotten
                limit / abs(g), math.sqrt(2 * limit / abs(g)),  # wa_line_against_the_loss, wa_slope_for_bend
                far / math.sqrt(D),                           # wa_slope_not_divided
                math.sqrt(2 * limit / slipped) if slipped else 0,                 # the same slip
                math.sqrt(2 * limit / abs(bend(w0 + e))) if bend(w0 + e) else 0,  # wa_bend_at_the_end
                float(abs(e) * limit / abs(adds)),            # wa_shrinks_in_proportion
            ]
            # (the page after says that the step is longer than the reach)
            if not 0.12 <= far < abs(e) or any(_near(far, x) for x in wrong) or _near(far, float(abs(e))):
                continue
            givens = [w0, abs(e), w0 + e, limit, 2 * limit]
            if not any(_lazy(x, givens) for x in (line, par, far)):
                out.append((e, limit))
    return out


def _slope_of_the_batch(curve, N, D, w0, e, slope) -> bool:
    """Whether the line and the parabola with the slope of checkpoint 1 end near the right ones: wa_slope_of_checkpoint_1."""
    A, B, C, D = curve["A"], curve["B"], curve["C"], F(D)
    here, g, c = (N + C * w0 + B * w0 * w0 + A * w0**3) / D, (C + 2 * B * w0 + 3 * A * w0 * w0) / D, (2 * B + 6 * A * w0) / D
    line, par = here + g * e, here + g * e + c * e * e / 2
    return _near(line, line + (slope - g) * e) or _near(par, par + (slope - g) * e)


# ---- checkpoint 1: three measurements

def _batches(curve, N, D, w0) -> list[dict]:
    """The loss of a batch at three values of w: near the loss on all the data, with a slope like its slope, and
    bent up too. The middle value is left open."""
    A, B, C = curve["A"], curve["B"], curve["C"]
    g = (C + 2 * B * w0 + 3 * A * w0 * w0) / F(D)
    out = []
    for k in range(4, 61):
        slope = F(k, 20) * (1 if g > 0 else -1)
        if not F(7, 10) <= slope / g <= F(7, 5) or _near(slope, g) or abs(slope) in TABLE_SLOPES:
            continue
        turns = [(abs(slope) * F(j, 100), F(-j if g > 0 else j, 100)) for j in range(5, 46)]
        turns = [(fall, turn) for fall, turn in turns if _short(fall, 3) and fall <= F(3, 10)]
        for s in (F(1, 5), F(1, 4), F(2, 5), F(1, 2)):
            for bent in (F(3, 20), F(1, 5), F(3, 10), F(2, 5)):          # by how much the slopes on the two sides differ from it
                off = abs(slope) * bent
                left, right = s * (slope - off), s * (slope + off)       # the change of the loss on either side
                if not _short(left, 3) or not _short(right, 3):
                    continue
                wrong_slope = [
                    slope - off, slope + off,               # wa_left_side_only, wa_right_side_only
                    1 / slope, 2 * slope, 2 * s * slope,    # wa_run_over_rise, wa_divides_by_one_step, wa_never_divided
                ]
                if any(_near(slope, x) for x in wrong_slope):
                    continue
                for fall, turn in turns:
                    if not s / 4 <= abs(turn) <= 9 * s / 10:                 # between the measurements, and long enough to be drawn
                        continue
                    wrong_turn = [
                        slope * fall, -slope * fall,        # wa_multiplies
                        w0 + turn, 2 * s * turn, turn / 2,  # wa_new_weight_typed, wa_never_divided, wa_divides_by_one_step
                        -fall / (slope - off), -fall / (slope + off),
                    ]
                    if not any(_near(turn, x) for x in wrong_turn) and not _lazy(turn, [w0, s, w0 - s, w0 + s, fall, 2 * s]):
                        out.append({"slope": slope, "s": s, "left": left, "right": right, "fall": fall, "turn": turn})
    return out


def _measured(rng, curve, N, D, w0, batch) -> list | None:
    """The three losses of this batch, the middle one within a tenth of the loss on all the data."""
    here, slope = (N + curve["C"] * w0 + curve["B"] * w0 * w0 + curve["A"] * w0**3) / F(D), batch["slope"]
    middles = [F(j, 100) for j in range(math.ceil(90 * here), math.floor(110 * here) + 1)]
    for k in rng.permutation(len(middles)):
        middle = middles[int(k)]
        three = [middle - batch["left"], middle, middle + batch["right"]]
        if min(three) < F(1, 10) or _near(middle, here) or _near(slope, middle / w0):       # ..., ..., wa_loss_over_weight
            continue
        givens = [w0, w0 - batch["s"], w0 + batch["s"], batch["s"], batch["fall"], *three]
        if not _lazy(slope, givens) and not _lazy(batch["turn"], givens):
            return three
    return None


# ---- checkpoint 2: a score divided by a length

def _divided(w0) -> list[dict]:
    out = []
    for m in (LEGS[abs(w0)], -LEGS[abs(w0)]):
        square = w0 * w0 + m * m
        r = F(math.isqrt(square.numerator), math.isqrt(square.denominator))
        assert r * r == square
        for x1 in (k for k in range(-5, 6) if k):
            for x2 in (k for k in range(-5, 6) if k and abs(k) != abs(x1)):
                top = x1 * w0 + x2 * m
                one, two = x1 / r, -top * w0 / r**3
                if abs(two) < F(1, 20) or one > 0 and two > 0:            # wa_signs_dropped: one of the two is negative
                    continue
                if _near(one, two) or abs(one + two) < F(1, 20):
                    continue
                wrong_two = [
                    0,                                                   # wa_length_kept_fixed
                    -top / (2 * r**3), -2 * top * w0 / r**3,             # wa_no_inner_slope, wa_half_forgotten
                    -top / r**3,                                         # wa_inner_slope_two
                    -two, -top * w0 / r**2, -top * w0 / r,               # wa_sign_of_the_length, wa_one_power_too_few, ...
                    -top * m / r**3, -x1 * w0 * w0 / r**3, w0 / r,       # wa_other_weight, wa_term_forgotten, wa_slope_of_the_length
                    -top / r**2, -w0 / r**3,                             # wa_length_like_a_weight, wa_top_forgotten
                    one, one + two,                                      # wa_parts_swapped, and the slope of the whole
                ]
                wrong_one = [
                    x1, F(x1 + x2) / r, top / r,                         # wa_top_not_divided, wa_both_features, the score itself
                    F(x1) / (w0 + m), x1 / r**2, x1 * r / w0,            # wa_length_as_a_sum, wa_root_forgotten, the slopes divided
                ]
                if any(_near(two, x) for x in wrong_two) or any(_near(one, x) for x in wrong_one):
                    continue
                givens = [w0, m, x1, x2, r, top]
                if _lazy(one, givens) or _lazy(two, givens):
                    continue
                out.append({"m": m, "x1": x1, "x2": x2, "one": one, "two": two})
    return out


# ---- checkpoint 3: one example

def _examples(yes) -> list[dict]:
    fractions = sorted({F(a, b) for b in (3, 4, 5, 6, 7, 8, 9, 10, 20) for a in range(1, b)})
    odds = lambda f: f / (1 - f)
    out = []
    for p in fractions:
        for q in fractions:
            # the network is wrong now, and shall be right; both far enough from one half
            low, high = (p, q) if yes else (q, p)
            if not F(1, 10) <= low <= F(2, 5) or not F(3, 5) <= high <= F(19, 20) or low + high == 1:
                continue
            if (p, q) in MOVES or (1 - p, 1 - q) in MOVES or low.denominator == 20 or (yes and p.denominator == 20):
                continue
            for x in (sign * f for f in FEATURES for sign in (1, -1)):
                target = 1 if yes else 0
                pull = (p - target) * x
                grow = math.log(odds(q) / odds(p))
                turn = grow / float(x)
                wrong_pull = [
                    p - target, p * (1 - p) * x, (p - (1 - target)) * x,  # wa_feature_forgotten, wa_logarithm_ignored, wa_other_label
                    -pull, -x / p if yes else x / (1 - p),                # wa_sign_of_the_error, wa_one_over_p
                    (p - target) / x,                                     # wa_divided_by_the_feature
                ]
                wrong_turn = [
                    grow, float((q - p) / x), -turn,                      # wa_feature_forgotten, wa_change_in_p, wa_turned_round
                    grow * float(x),                                      # wa_multiplied_by_the_feature
                    math.log(q / p) / float(x), math.log10(odds(q) / odds(p)) / float(x),          # wa_ln_p, wa_log_base_ten
                    float((q - p) / (p * (1 - p) * x)),                   # wa_along_the_slope
                    math.log(odds(q) * odds(p)) / float(x), math.log(odds(q)) / float(x),          # wa_scores_added, wa_start_forgotten
                    float(odds(q) / odds(p) / x),                         # wa_no_logarithm
                ]
                if any(_near(pull, y) for y in wrong_pull) or any(_near(turn, y) for y in wrong_turn) or not 0.3 <= abs(turn) <= 3:
                    continue
                givens = [p, q, 1 - p, 1 - q, x, q - p]
                if _lazy(pull, givens) or _lazy(turn, givens):
                    continue
                out.append({"p": p, "q": q, "x": x})
    return out


# ---- the 30 variants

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

    def least_used(kind, things, key=lambda t: t) -> list:
        """The things in random order, those first whose key has come up least."""
        mixed = [things[int(k)] for k in rng.permutation(len(things))]
        return sorted(mixed, key=lambda t: used.get((kind, key(t)), 0))

    def network(curve):
        """A loss of this shape, a place for w, the ranges and the step; None when there is none."""
        A, B, h = curve["A"], curve["B"], curve["hump"]
        for w0 in least_used("w0", [sign * w for w in LEGS for sign in (1, -1)], abs):
            # w0 is on the valley's side of the hump, where the loss bends up; at w0 = 1 all powers of w are equal, so that a wrong
            # power would pass
            if (w0 - h) * A <= 0 or B + 3 * A * w0 <= 0 or abs(w0) == abs(h) or w0 == 1:
                continue
            for D, N in least_used("D", _losses(curve), lambda t: t[0]):
                ranges = _ranges(curve, N, D, w0)
                steps = ranges and [t for t in _steps(curve, N, D, w0) if same(curve, w0, t[0]) not in taken]
                batches = steps and _batches(curve, N, D, w0)
                if not batches:
                    continue
                batch = least_used("slope", batches, lambda b: abs(b["slope"]))
                batch = least_used("s", [b for b in batch if b["slope"] == batch[0]["slope"]], lambda b: b["s"])[0]
                steps = [t for t in steps if not _slope_of_the_batch(curve, N, D, w0, t[0], batch["slope"])]
                three = steps and _measured(rng, curve, N, D, w0, batch)
                if three:
                    used.update({k: used.get(k, 0) + 1 for k in (("w0", abs(w0)), ("D", D), ("slope", abs(batch["slope"])), ("s", batch["s"]))})
                    return w0, D, N, pick(ranges), steps, batch, three
        return None

    # no two variants share the curve, w0 and the step, nor are they mirror images of each other in all three (w for -w)
    taken: set = set()
    same = lambda curve, w0, e: (abs(curve["A"]), curve["B"], abs(curve["C"]), abs(w0), abs(e))
    curves = {sign: _curves(sign) for sign in (1, -1)}
    examples = {yes: _examples(yes) for yes in (True, False)}
    units = {w: _divided(w) for w in [sign * w for w in LEGS for sign in (1, -1)]}
    num = lambda x: int(x) if F(x).denominator == 1 else float(x)
    out = []
    for index in range(COUNT):
        yes, sign = index % 2 == 0, 1 if index // 2 % 2 == 0 else -1
        found = None
        while not found:
            curve = fresh("curve", curves[sign], lambda c: (c["valley"], c["hump"]))
            found = network(curve)
        w0, D, N, (narrow, wide), steps, batch, three = found
        size = fresh("step", sorted({abs(e) for e, _ in steps}))
        e, limit = fresh("limit", [t for t in steps if abs(t[0]) == size], lambda t: t[1])
        taken.add(same(curve, w0, e))
        unit = fresh("unit", units[w0], lambda u: (abs(u["x1"]), abs(u["x2"])))
        size = fresh("feature", FEATURES)
        one = fresh("move", [t for t in examples[yes] if abs(t["x"]) == size], lambda t: frozenset((min(t["p"], 1 - t["p"]), max(t["q"], 1 - t["q"]))))
        out.append({"answer": "yes" if yes else "no", "w0": num(w0),
                    "s": num(batch["s"]), "measured": [num(x) for x in three], "fall": num(batch["fall"]),
                    "m": num(unit["m"]), "x1": unit["x1"], "x2": unit["x2"],
                    "now": [one["p"].numerator, one["p"].denominator], "goal": [one["q"].numerator, one["q"].denominator], "x": num(one["x"]),
                    "N": N, "C": curve["C"], "B": curve["B"], "A": curve["A"], "D": D, "narrow": narrow, "wide": wide,
                    "step": num(e), "limit": num(limit)})
    return out


_DRAWN: list[dict] = []


def make(rng, index) -> dict:
    if not _DRAWN:
        _DRAWN.extend(_all())
    return _DRAWN[index]
