"""Variants of what-one-pixel-costs (F-011).

One box, drawn on one frame of a video, and an object that moves on. Five questions about the slope of
the two scores such a box is judged by, the IoU and the distance between the centres:

1. the object becomes `s` times as large as the box, about the same centre. IoU = s^2 below 1 and s^-2
   above. The learner gives the slope at `s0` < 1 and at `g` > 1, and the size s1 > 1 at which it is -`k`;
2. a box of `w` by `h` pixels, wider than high, and an object of the same size that slides `u` pixels to one side and `v`
   up or down per frame. After `t` frames they share a rectangle of a = w - u t by b = h - v t. The learner
   gives what the shared area loses per frame through each of its two sides, u b and v a, and its slope;
3. the box was drawn `y` pixels too low or too high, and the object slides sideways, `speed` pixels per
   frame. The learner gives the slope of the distance d = sqrt(x^2 + y^2) after `time` frames, and the
   slide x at which each further pixel adds `share` of a pixel to it;
4. the slide of 2 again: how many points of the IoU (0 to 100) are lost per frame because the shared area
   I shrinks, and because the area U = 2 w h - I, which the two cover together, grows;
5. another box: its width, 200 / c, when the IoU falls by `c` points per pixel at the start of a sideways slide.

What varies, besides the numbers, by the index: the slide goes to the right or to the left, and down or
up (the four directions in turn), and the box of 3 was drawn too low or too high. In 2, the narrowing side
costs more in half of the variants and the other side in the rest.

Everything is exact. In 1, s0 and g are decimals whose squares and cubes are short, and s1 is a fraction
with a small denominator. In 2 all numbers are whole. In 3 the distance is whole at `time` (a triangle
such as 9, 12, 15), and so is the third side for `share`. In 4 the two parts are fractions with a
denominator of at most 33 and 250. In 5 the width is whole.

A part is redrawn until every wrong answer of its checkpoint misses by more than MARGIN in the field it
gets wrong; the rules are written out below, each with the name of the wrong answer it is there for. A
field, or a box of one, is also never a number that somebody would try without thinking (`_lazy`): a
number given on the page or in an example of it, 0, 1, one half, or an example of how to type an answer
(the form's own examples, and TYPED, the one on the overview), with either sign. The 30 variants are drawn together, in
index order from one seed, so that no two share the shape of a box, a pair of sizes, the triangle of 3,
or both s1 and the width of 5. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants stay the same when one is edited or added.
"""

import math
from fractions import Fraction as F

import numpy as np

COUNT = 30
SEED = 20261226
MARGIN = F(1, 50)  # a wrong value misses by 2% of the right one, and by at least 1/50
TYPED = [F(7, 3)]  # the overview's example of a fraction
CHAIN = [4, 5, 20]  # the example of the chain on the brief of checkpoint 3
FORM = [F(2, 3), F(1, 3), F(1, 8), F(math.sqrt(3) / 2), F(math.pi / 4)]  # and the form's


def _near(x, y) -> bool:
    """Too close to tell a wrong value y from the right one x."""
    return abs(x - y) <= max(MARGIN * abs(x), MARGIN)


def _lazy(x, givens) -> bool:
    """Whether x is a number to try without thinking (the test is exact, up to the form's tolerance)."""
    return any(abs(abs(x) - abs(g)) <= F(1, 1000) for g in [*givens, 0, 1, F(1, 2), *TYPED, *FORM])


def _root(q: F) -> F | None:
    """The square root of a fraction, when it is one itself."""
    n, d = math.isqrt(q.numerator), math.isqrt(q.denominator)
    return F(n, d) if n * n == q.numerator and d * d == q.denominator else None


# ---- checkpoint 1: the object changes size

SMALLER = [F(n, 20) for n in range(6, 20) if n != 10]  # at 1/2 the slope is 1
LARGER = [F(6, 5), F(5, 4), F(7, 5), F(3, 2), F(8, 5), F(9, 5), F(2), F(5, 2)]
FOUND = [F(6, 5), F(5, 4), F(4, 3), F(7, 5), F(3, 2), F(8, 5), F(5, 3), F(7, 4), F(9, 5), F(5, 2), F(3)]  # not 2: see `roots`


def _sizes() -> list[dict]:
    """Every (s0, g, s1) that will do for checkpoint 1."""
    out = []
    for s0 in SMALLER:
        for g in LARGER:
            for s1 in FOUND:
                k = 2 / s1**3
                shrunk, grown, givens = 2 * s0, -2 / g**3, [s0, g, k]
                if s1 == g or abs(k + grown) < F(1, 20) or any(_lazy(x, givens) for x in (shrunk, grown, s1)):
                    continue
                wrong = [
                    (shrunk, s0**2), (grown, 1 / g**2),       # the IoU itself in place of its slope
                    (shrunk, 1), (grown, -1 / g**2),          # wa_side_for_area: IoU = s and 1/s
                    (shrunk, 2 * s0**2), (grown, -2 / g**2),  # wa_power_kept
                    (grown, -2 / g),                          # wa_one_more_for_one_less: -2 + 1 = -1
                    (grown, 1 / (2 * g)),                     # wa_slope_of_the_bottom
                    (grown, 2 * g),                           # wa_square_on_both_sides
                    (grown, -grown),                          # wa_sign_dropped
                    (shrunk, s0), (grown, 1 / g**3),          # wa_factor_forgotten
                    (s1, 2 / k), (s1, k / 2),                 # the powers -1 and 1, solved
                ]
                if any(_near(x, y) for x, y in wrong):
                    continue
                # wa_square_root_back, wa_side_for_area, wa_slope_of_the_bottom (right at s1 = 2), a third for a cube root,
                # wa_factor_forgotten
                roots = [math.sqrt(2 / k), math.sqrt(1 / k), 1 / (2 * k), 2 / k / 3, float(1 / k) ** (1 / 3)]
                if any(_near(float(s1), float(y)) for y in roots):
                    continue
                out.append({"s0": s0, "g": g, "s1": s1, "k": k})
    return out


# ---- checkpoints 2 and 4: the slide

SIDES = (30, 32, 36, 40, 45, 48, 50, 54, 60, 64, 70, 72, 75, 80, 84, 90, 96, 100)


def _slides() -> list[dict]:
    """Every slide (w, h, u, v, t) that will do for checkpoints 2 and 4."""
    out = []
    for w in SIDES:
        for h in SIDES:
            if not h < w <= 2 * h:  # a car seen from the side
                continue
            for u in range(1, 8):
                for v in range(1, 8):
                    for t in range(3, 9):
                        a, b = w - u * t, h - v * t
                        if u != v and a > 0 and b > 0 and a != b and _slide(w, h, u, v, t, a, b):
                            out.append({"w": w, "h": h, "u": u, "v": v, "t": t, "narrow": u * b > v * a})
    return out


def _slide(w, h, u, v, t, a, b) -> bool:
    shared, both = a * b, 2 * w * h - a * b
    if not 6 * both <= 20 * shared <= 13 * both:  # an IoU from 0.3 to 0.65
        return False
    side, end = u * b, v * a               # what the shared area loses per frame through each side
    loss = side + end
    if both > 33 * math.gcd(100 * loss, both) or both**2 > 250 * math.gcd(100 * loss * shared, both**2):
        return False                       # the parts of checkpoint 4, as fractions: not short enough
    givens = [w, h, u, v, t]
    if abs(side - end) < 10 or any(_lazy(x, givens) for x in (side, end, loss)):
        return False
    wrong = [
        (side, u * a), (end, v * b),       # wa_speed_times_its_own_side
        (side, u * h), (end, v * w),       # wa_sides_at_the_start
        (end, v * (a - u)),                # wa_a_whole_frame
        (loss, loss - u * v),              # the same, in the slope
        (loss, u * v), (loss, -u * v),     # wa_product_of_slopes
        (loss, u + v),                     # wa_slopes_of_the_sides
        (loss, u * h + v * w + 2 * u * v * t), (loss, u * h + v * w - u * v * t),  # wa_bracket_slip, and t^2 without its 2
        (loss, abs(side - end)),           # one of the two losses with the wrong sign
    ]
    if any(_near(x, y) for x, y in wrong):
        return False
    top, bottom = F(100 * loss, both), F(100 * loss * shared, both**2)
    if any(_lazy(x, [*givens, 100]) for x in (top, bottom)):
        return False
    wrong = [
        (bottom, 0), (bottom, -bottom),               # wa_union_kept_fixed, wa_sign_of_the_union
        (bottom, F(100 * shared, both**2)),           # wa_no_inner_slope
        (bottom, top),                                # wa_bottom_without_the_top
        (top, F(100 * loss, 2 * w * h)),              # wa_union_counts_the_shared_part_twice
        (top, F(loss, both)),                         # wa_a_share_not_points
        (top, F(100 * (u * h + v * w), w * h)),       # the start of the slide instead of the moment t
    ]
    return not any(_near(x, y) for x, y in wrong)


# ---- checkpoint 3: the distance between the centres

SHARES = [F(3, 5), F(4, 5), F(5, 13), F(12, 13), F(8, 17), F(15, 17), F(7, 25)]


def _offsets() -> list[dict]:
    """Every (y, speed, time, share) that will do for checkpoint 3."""
    out = []
    for y in range(5, 37):
        for speed in range(2, 7):
            for time in range(2, 10):
                x = speed * time
                d = math.isqrt(x * x + y * y)
                if d * d != x * x + y * y or d > 60:
                    continue
                rate, givens = F(speed * x, d), [y, speed, time, x, d, *CHAIN]
                if _lazy(rate, givens):
                    continue
                wrong = [
                    F(speed, 2 * d), F(1, 2 * d),             # wa_no_inner_slope
                    2 * x * speed, 2 * x,                     # wa_no_outer_slope
                    F(x, d),                                  # wa_speed_forgotten
                    F(speed * x + y, d),                      # wa_fixed_part_changes
                    speed,                                    # wa_root_of_each_part: d = x + y
                    2 * rate,                                 # wa_half_forgotten
                    F(d - y, time), F(d, time),               # wa_average_so_far
                    F(speed * y, d),                          # the wrong leg on top
                ]
                if any(_near(rate, z) for z in wrong):
                    continue
                for share in SHARES:
                    leg = _root(1 - share**2)
                    x1 = y * share / leg                      # x / d = share
                    if x1.denominator > 8 or x1 > 60 or share == F(x, d) or _lazy(x1, [*givens, share]):
                        continue
                    wrong = [
                        y * share, y / share,                 # wa_share_of_the_height
                        y * leg / share,                      # the wrong leg on top
                        share / 2,                            # wa_no_outer_slope: 2x = share
                        float(y * share) / math.sqrt(4 - share**2),  # wa_half_forgotten: 2x/d = share
                        float(y * share) / math.sqrt(speed**2 - share**2),  # wa_share_per_frame: speed x/d = share
                        x,
                    ]
                    if any(_near(float(x1), float(z)) for z in wrong):
                        continue
                    out.append({"y": y, "speed": speed, "time": time, "share": share, "x1": x1})
    return out


# ---- checkpoint 5: the width

WIDTHS = [16, 24, 25, 30, 32, 36, 40, 45, 48, 50, 60, 64, 70, 72, 75, 80, 90, 125, 160]  # the page after speaks of 20 and 200


def _width(w1, slide) -> bool:
    """Whether a box of width w1 will do beside this slide (c = 200 / w1 points per pixel)."""
    c, top = F(200, w1), F(100, w1)
    givens = [slide["w"], slide["h"], slide["u"], slide["v"], slide["t"], c, 100]
    # wa_union_kept_fixed: 100 / c; wa_a_share_not_points: 2 / c; wa_union_counts_the_shared_part_twice: 50 / c;
    # the points per pixel turned over, both ways. wa_a_whole_pixel, 200 / c - 1, is one whole pixel off: for these
    # widths that is closer than MARGIN, but never within the form's tolerance
    wrong = [100 / c, 2 / c, 50 / c, 1 / c, 100 * c]
    return not _lazy(F(w1), givens) and not any(_near(w1, z) for z in wrong) and c != top


# ---- the 30 variants

def _all() -> list[dict]:
    rng = np.random.default_rng(SEED)
    pick = lambda things: things[int(rng.integers(len(things)))]
    sizes, slides, offsets = _sizes(), _slides(), _offsets()
    out, seen, used = [], set(), dict.fromkeys(WIDTHS, 0)
    for index in range(COUNT):
        s1 = FOUND[(5 * index) % len(FOUND)]  # every size in its turn
        a = pick([c for c in sizes if c["s1"] == s1 and ("size", c["s0"], c["g"]) not in seen])
        narrow = index // 4 % 2 == 0
        b = pick([c for c in slides if c["narrow"] == narrow and ("box", c["w"], c["h"]) not in seen])
        o = pick([c for c in offsets if ("offset", c["y"], c["speed"] * c["time"]) not in seen
                  and ("reach", c["y"], c["share"]) not in seen])
        widths = [n for n in WIDTHS if _width(n, b) and ("found", s1, n) not in seen]
        w1 = pick([n for n in widths if used[n] == min(used[m] for m in widths)])  # each width at most twice
        used[w1] += 1
        seen |= {("size", a["s0"], a["g"]), ("box", b["w"], b["h"]), ("offset", o["y"], o["speed"] * o["time"]),
                 ("reach", o["y"], o["share"]), ("found", s1, w1)}
        c = F(200, w1)
        out.append({
            "side": ("right", "left")[index % 2], "fall": ("down", "up")[index // 2 % 2],
            "drawn": ("low", "high")[(index // 2 + index // 4) % 2],
            "s0": float(a["s0"]), "g": float(a["g"]), "k": [a["k"].numerator, a["k"].denominator],
            "w": b["w"], "h": b["h"], "u": b["u"], "v": b["v"], "t": b["t"],
            "y": o["y"], "speed": o["speed"], "time": o["time"], "share": [o["share"].numerator, o["share"].denominator],
            "c": [c.numerator, c.denominator]})
    return out


_DRAWN: list[dict] = []


def make(rng, index) -> dict:
    if not _DRAWN:
        _DRAWN.extend(_all())
    return _DRAWN[index]
