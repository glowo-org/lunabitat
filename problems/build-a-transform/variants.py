"""Variants of build-a-transform (F-011).

Four independent parts, one per checkpoint, each under its own key:

1. `turn`: a turn about the origin by `deg` degrees (30, 60, 120 or 150), `sense` (clockwise or
   counter-clockwise) as the eye sees it, in a `frame` that is "paper" (y up) or "image" (y down),
   and a `point`: the learner writes the rotation matrix and the turned point;
2. `mirror`: a mirror line through the origin that `slope` ("rises" or "falls") to the right at
   `deg` degrees (15, 30, 60 or 75) to the x axis, as the eye sees it, in a `frame`, and a `point`:
   the learner writes the reflection matrix and the mirror image of the point;
3. `read`: two matrices `A` and `B` of the shape [[a, -b], [b, a]] with small integers, a `frame`
   and the `sense` that counts as positive: the learner reads the scale and the angle of each;
4. `slant`: a shear along `axis` ("x" or "y"), described by what it has to do to one stroke that
   runs from the origin to `tip`: along x it sets a slanted stroke upright (the tip comes onto the
   y axis), along y it sets a sloping baseline level (its end comes onto the x axis). The learner
   finds the factor, writes the shear matrix and the image of a `point`.

What the index decides, so that each mode gets its share of the 30 variants:

- the turn's (frame, sense) from index % 4 and its angle from (index // 4) % 4: the 16 combinations
  come once in the indices 0..15, and 14 of them again with another point;
- the mirror is in the other frame than the turn (every attempt meets y up and y down), its slope
  and its angle run through their 16 combinations in the same way;
- the reading's (frame, sense) from index % 3; which of A and B has a < 0, and which of them turns
  by a negative angle, from (index // 3) % 4;
- the shear's axis from (index + index // 10) % 2 and its frame from (index // 2) % 2.

The rest is drawn, all 30 variants together in index order from one fixed seed (variants.py is
loaded once per process), so that no two variants share a configuration up to signs and order:
see the keys in `_turn`, `_mirror`, `_read` and `_slant`.

Rejection rules, and why every wrong answer fails on every variant (this file reads neither ref.py
nor wrong/, so the variants do not move when a wrong answer is added later):

turn (R is [[cos t, -sin t], [sin t, cos t]], t = +-deg, counted from the x axis towards the y axis)
- deg is never a multiple of 90: sin t != 0, so the opposite turn (wa_minus_on_other_sine) has two
  entries that differ from R's by at least 1;
- deg is never 45, 135, 225 or 315: cos t != sin t, so wa_cos_sin_swapped differs by at least
  (sqrt(3) - 1) / 2 = 0.37 in every entry;
- the point has two nonzero entries of different sizes (never on an axis or a diagonal), so the
  point turned the other way (wa_point_turned_back) lands at least 2 |sin t| |point| >= 2.2 away.

mirror (M is [[cos 2s, sin 2s], [sin 2s, -cos 2s]], s = +-deg the line's angle towards the y axis)
- 2s is never a multiple of 90: sin 2s != 0, so the line with the opposite slope
  (wa_opposite_slope) differs by at least 1 in two entries, and the turn by 2s
  (wa_turn_by_double_angle) by at least 1 in the second column, whatever the variant;
- s is never 0 or a multiple of 120: cos s != cos 2s, and over the four angles the entries of
  wa_angle_not_doubled differ from M's by at least 0.10;
- the point has two nonzero entries: the turned point (wa_point_turned) differs from the mirror
  image by 2 |point_y| >= 2 along the mirrored arrow of e_2.

read (scale sqrt(a^2 + b^2), angle +-atan2(b, a) in degrees)
- |a| and |b| are coprime and different, between 1 and 7: the angle is never a multiple of 45
  degrees and is at least 8.1 degrees in size, and the scale is at least sqrt(5), never 1;
- exactly one of the two matrices has a < 0: wa_atan_quadrant is 180 degrees off on it;
- exactly one of the two angles asked for is negative: wa_angle_without_sign is at least 16.2
  degrees off on it;
- wa_radians and wa_opposite_sense are off on both angles (by at least 7.9 and 16.2 degrees);
- a^2 + b^2 >= 5 is at least 2.7 more than its root: wa_scale_squared;
- no two of the 60 matrices have the same (a, b) as the page counts the angle, so no (scale, angle)
  answer comes twice, and no two are printed with the same numbers; an ordered (|a|, |b|) is used
  at most twice (in two different quadrants), and A and B of one variant never share {|a|, |b|}.
  Coprime pairs keep (2, 4) out of the family of (1, 2).

slant (S is [[1, k], [0, 1]] along x with k = -tip_x / tip_y, [[1, 0], [k, 1]] along y with
k = -tip_y / tip_x)
- the tip is (+-c, +-h) along x and (h, +-c) along y, with 1 <= c < h <= 10 coprime: k is a proper
  fraction, never 0, 1 or -1, and no {c, h} comes twice in the 30 variants, so no two share |k|;
- k != 0: the transposed matrix (wa_factor_in_other_entry) differs by |k| >= 0.1 in two entries,
  and the opposite sign (wa_slant_doubled) by 2 |k| >= 0.2;
- c != h: the ratio upside down (wa_ratio_upside_down) is over 1 in size where |k| is under 1, and
  differs by at least 10/9 - 9/10 = 0.21;
- the point has two nonzero entries of different sizes and is not on the line of the stroke (its
  image has no zero entry): the point slid by the other coordinate
  (wa_point_slid_by_other_coordinate) differs by at least |k| >= 0.1 in both entries.

The keys under "show" are for the after pages only: they hold answers in exact form (LaTeX). The
briefs never use them, and ref.py computes from the givens.
"""

import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261214

TURNS = (30, 60, 120, 150)
MIRRORS = (15, 30, 60, 75)
# (|a|, |b|) of the matrices that are read: coprime, different, 1..7 (34 ordered pairs)
READ_SIZES = [(a, b) for a in range(1, 8) for b in range(1, 8) if a != b and math.gcd(a, b) == 1]
# (c, h) of the stroke that is sheared: coprime, 1 <= c < h <= 10 (31 pairs)
STROKES = [(c, h) for h in range(2, 11) for c in range(1, h) if math.gcd(c, h) == 1]

TURN_MODES = [("paper", "counter-clockwise"), ("image", "clockwise"),
              ("paper", "clockwise"), ("image", "counter-clockwise")]
READ_MODES = [("paper", "counter-clockwise"), ("image", "clockwise"), ("image", "counter-clockwise")]

# cos and sin of the nice angles as pairs (x, y) that stand for (x + y sqrt(3)) / 2
COS = {30: (0, 1), 60: (1, 0), 120: (-1, 0), 150: (0, -1)}
SIN = {30: (1, 0), 60: (0, 1), 120: (0, 1), 150: (1, 0)}


# ---------------------------------------------------------------- exact numbers (x + y sqrt 3) / 2

def _neg(v):
    return (-v[0], -v[1])


def _mix(a, u, b, v):
    """a u + b v for integers a, b and exact numbers u, v."""
    return (a * u[0] + b * v[0], a * u[1] + b * v[1])


def _cos_sin(t: int):
    """cos and sin of t degrees, t being plus or minus one of 30, 60, 120, 150."""
    c, s = COS[abs(t)], SIN[abs(t)]
    return c, (s if t > 0 else _neg(s))


def _terms(a: int, b: int) -> str:
    """LaTeX of a + b sqrt(3), a positive term first."""
    parts = []
    if a:
        parts.append((a, str(abs(a))))
    if b:
        parts.append((b, ("" if abs(b) == 1 else str(abs(b))) + r"\sqrt{3}"))
    if not parts:
        return "0"
    parts.sort(key=lambda part: part[0] < 0)
    out = ("-" if parts[0][0] < 0 else "") + parts[0][1]
    for sign, body in parts[1:]:
        out += (" - " if sign < 0 else " + ") + body
    return out


def _surd(v) -> str:
    """LaTeX of (x + y sqrt(3)) / 2."""
    x, y = v
    if x % 2 == 0 and y % 2 == 0:
        return _terms(x // 2, y // 2)
    if x == 0 or y == 0:  # one term: the sign goes in front of the fraction
        return ("-" if x + y < 0 else "") + r"\tfrac{" + _terms(abs(x), abs(y)) + "}{2}"
    return r"\tfrac{" + _terms(x, y) + "}{2}"


def _column(entries) -> str:
    return r"\begin{bmatrix} " + r" \\ ".join(entries) + r" \end{bmatrix}"


def _combination(coefficients, terms) -> str:
    """LaTeX of c1 t1 + c2 t2, as in `3\\,a - 2\\,b`; a coefficient 1 is left out."""
    out = ""
    for c, t in zip(coefficients, terms):
        if out:
            out += " - " if c < 0 else " + "
        elif c < 0:
            out += "-"
        out += (_n(abs(c)) + r"\," if abs(c) != 1 else "") + t
    return out


def _n(x) -> str:
    """A number as the pages show it: 2, -3, 0.5, -2.5."""
    return str(int(x)) if float(x).is_integer() else str(float(x))


def _frac(v) -> str:
    """LaTeX of a fraction: 3, -\\tfrac{2}{5}."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _wrap(t: int) -> int:
    """An angle in degrees brought into (-180, 180]."""
    t = t % 360
    return t - 360 if t > 180 else t


def _root(n: int) -> str:
    """sqrt(n) in LaTeX with the square factor taken out: 5, \\sqrt{13}, 2\\sqrt{13}."""
    k = max(d for d in range(1, math.isqrt(n) + 1) if n % (d * d) == 0)
    rest = n // (k * k)
    if rest == 1:
        return str(k)
    return ("" if k == 1 else str(k)) + rf"\sqrt{{{rest}}}"


def _towards_y(frame: str) -> str:
    """The sense, as the eye sees it, in which an arrow turns from the x axis to the y axis."""
    return "counter-clockwise" if frame == "paper" else "clockwise"


def _frame(frame: str) -> dict:
    return {"frame": frame, "medium": "paper" if frame == "paper" else "screen",
            "y": "up" if frame == "paper" else "down"}


def _point(rng, low: int, high: int) -> list[int]:
    """Two nonzero integers of different sizes: a point off the axes and off the diagonals."""
    while True:
        q = [int(v) for v in rng.integers(low, high + 1, size=2)]
        if 0 in q or abs(q[0]) == abs(q[1]):
            continue
        return q


# ---------------------------------------------------------------- the four parts

def _turn(rng, index, seen) -> dict:
    frame, sense = TURN_MODES[index % 4]
    deg = TURNS[(index // 4) % 4]
    t = deg if sense == _towards_y(frame) else -deg
    while True:
        k = _point(rng, -7, 7)
        key = (min(deg, 180 - deg), tuple(sorted(map(abs, k))))  # the same up to signs and order
        if key in seen:
            continue
        seen.add(key)
        break
    c, s = _cos_sin(t)
    e1, e2 = (c, s), (_neg(s), c)
    image = (_mix(k[0], e1[0], k[1], e2[0]), _mix(k[0], e1[1], k[1], e2[1]))
    e1_tex, e2_tex = [_surd(v) for v in e1], [_surd(v) for v in e2]
    return {**_frame(frame), "sense": sense, "deg": deg, "point": k,
            "show": {"t": t, "t_e2": 90 + t,
                     "e1": e1_tex, "e2": e2_tex,
                     "R": [[e1_tex[0], e2_tex[0]], [e1_tex[1], e2_tex[1]]],
                     # the opposite turn: the minus sign on the other sine
                     "back": [[_surd(c), _surd(s)], [_surd(_neg(s)), _surd(c)]],
                     "back_e1": [_surd(c), _surd(_neg(s))],
                     "on_basis": _combination(k, ["e_1", "e_2"]),
                     "on_columns": _combination(k, [_column(e1_tex), _column(e2_tex)]),
                     "image": [_surd(v) for v in image]}}


def _mirror(rng, index, seen, turn) -> dict:
    frame = "image" if turn["frame"] == "paper" else "paper"
    slope = ("rises", "falls")[(index // 2) % 2]
    deg = MIRRORS[(index // 4 + index % 4 + 2) % 4]
    # rising to the right is towards +y on paper (y up) and towards -y on a screen (y down)
    s = deg if (slope == "rises") == (frame == "paper") else -deg
    while True:
        q = _point(rng, -7, 7)
        key = (min(deg, 90 - deg), tuple(sorted(map(abs, q))))
        if key in seen or sorted(map(abs, q)) == sorted(map(abs, turn["point"])):
            continue
        seen.add(key)
        break
    c2, s2 = _cos_sin(2 * s)
    e1, e2 = (c2, s2), (s2, _neg(c2))
    image = (_mix(q[0], e1[0], q[1], e2[0]), _mix(q[0], e1[1], q[1], e2[1]))
    e1_tex, e2_tex = [_surd(v) for v in e1], [_surd(v) for v in e2]
    turned_e2 = [_surd(_neg(s2)), _surd(c2)]
    return {**_frame(frame), "slope": slope, "deg": deg, "point": q,
            "show": {"s": s, "double": 2 * s, "e2_raw": 2 * s - 90, "e2_at": _wrap(2 * s - 90),
                     "e1": e1_tex, "e2": e2_tex,
                     "M": [[e1_tex[0], e2_tex[0]], [e1_tex[1], e2_tex[1]]],
                     # the turn by 2s: the same first column, the opposite second one
                     "turn": [[e1_tex[0], turned_e2[0]], [e1_tex[1], turned_e2[1]]],
                     "turn_e2": turned_e2, "turn_e2_at": _wrap(2 * s + 90),
                     "on_basis": _combination(q, ["e_1", "e_2"]),
                     "on_columns": _combination(q, [_column(e1_tex), _column(e2_tex)]),
                     "image": [_surd(v) for v in image]}}


def _read(rng, index, seen, used) -> dict:
    frame, sense = READ_MODES[index % 3]
    sign = 1 if sense == _towards_y(frame) else -1
    mode = (index // 3) % 4
    negative_a = mode % 2          # which of the two matrices has a < 0
    negative_angle = mode // 2     # which of them turns by a negative angle, as the page counts it
    while True:
        sizes = [READ_SIZES[int(rng.integers(len(READ_SIZES)))] for _ in range(2)]  # (|a|, |b|) of A, of B
        if sorted(sizes[0]) == sorted(sizes[1]):
            continue
        # one key per matrix: (a, b) with the signs the answer has, which fixes (scale, angle)
        keys = [(sizes[n], n == negative_a, n == negative_angle) for n in range(2)]
        # and one per matrix as the page prints it: the same numbers never come twice either
        keys += [("printed", sizes[n], n == negative_a, (n == negative_angle) == (sign > 0)) for n in range(2)]
        if any(key in seen for key in keys) or any(used.get(size, 0) >= 2 for size in sizes):
            continue
        seen.update(keys)
        for size in sizes:
            used[size] = used.get(size, 0) + 1
        break
    out, shown = {}, {}
    square = lambda v: f"({v})^2" if v < 0 else f"{v}^2"  # noqa: E731
    for n, name in enumerate("AB"):
        a = -sizes[n][0] if n == negative_a else sizes[n][0]
        b = sign * (-sizes[n][1] if n == negative_angle else sizes[n][1])
        towards_y = math.degrees(math.atan2(b, a))
        out[name] = [[a, -b], [b, a]]
        shown[name] = {"a": a, "b": b, "e1": [a, b], "e2": [-b, a], "norm2": a * a + b * b,
                       "squares": f"{square(a)} + {square(b)}", "scale": _root(a * a + b * b),
                       # four decimals: the form's tolerance is 1e-4, two decimals would not pass
                       "towards_y": f"{towards_y:.4f}", "angle": f"{sign * towards_y:.4f}",
                       "atan": f"{math.degrees(math.atan(b / a)):.4f}"}
    return {**_frame(frame), "sense": sense,
            "other_sense": "clockwise" if sense == "counter-clockwise" else "counter-clockwise", **out,
            "show": {**shown, "sign": sign, "towards_y": _towards_y(frame),
                     "back": "AB"[negative_a], "front": "AB"[1 - negative_a],
                     "negative": "AB"[negative_angle]}}


def _slant(rng, index, seen) -> dict:
    axis = "xy"[(index + index // 10) % 2]
    frame = ("paper", "image")[(index // 2) % 2]
    while True:
        c, h = STROKES[int(rng.integers(len(STROKES)))]
        if (c, h) in seen:
            continue
        lean = c if rng.integers(2) else -c
        if axis == "x":   # a stroke that goes up as the eye sees it: +y on paper, -y on a screen
            tip = [lean, h if frame == "paper" else -h]
        else:             # a baseline that runs to the right and climbs or sinks
            tip = [h, lean]
        q = _point(rng, -6, 6)
        if q[0] * tip[1] == q[1] * tip[0]:  # on the line of the stroke: it would land on the axis
            continue
        seen.add((c, h))
        break
    along, across = (0, 1) if axis == "x" else (1, 0)   # the coordinate that slides, the one that sets how far
    k = Fraction(-tip[along], tip[across])
    moved = [k, 1] if axis == "x" else [1, k]            # where the basis vector off the axis lands
    e1, e2 = ([1, 0], moved) if axis == "x" else (moved, [0, 1])
    image = [q[0] * e1[r] + q[1] * e2[r] for r in range(2)]
    S = [[_frac(e1[0]), _frac(e2[0])], [_frac(e1[1]), _frac(e2[1])]]
    pair = lambda v: "(" + ", ".join(_frac(t) for t in v) + ")"  # noqa: E731
    landed = [0, tip[1]] if axis == "x" else [tip[0], 0]
    doubled = [2 * tip[0], tip[1]] if axis == "x" else [tip[0], 2 * tip[1]]   # the tip under the factor -k
    slid = [q[0], q[1] + k * q[0]] if axis == "x" else [q[0] + k * q[1], q[1]]  # the point under S transposed
    upside = Fraction(-tip[across], tip[along])
    flipped = [tip[0] + upside * tip[1], tip[1]] if axis == "x" else [tip[0], tip[1] + upside * tip[0]]
    return {**_frame(frame), "axis": axis, "other_axis": "y" if axis == "x" else "x", "tip": tip, "point": q,
            "show": {"k": _frac(k), "minus_k": _frac(-k), "positive": k > 0, "S": S,
                     "transposed": [[S[0][0], S[1][0]], [S[0][1], S[1][1]]],
                     "moved": pair(moved), "landed": pair(landed), "doubled": pair(doubled),
                     "upside": _frac(upside), "flipped": pair(flipped),
                     "need": _frac(-tip[along]), "across": _frac(tip[across]) if tip[across] > 0 else f"({tip[across]})",
                     "lean": _frac(Fraction(abs(tip[along]), abs(tip[across]))),
                     "length2": tip[0] ** 2 + tip[1] ** 2, "length": _root(tip[0] ** 2 + tip[1] ** 2),
                     "kept": abs(tip[across]),
                     "image": [_frac(v) for v in image], "slid": pair(slid),
                     "on_basis": _combination(q, ["e_1", "e_2"]),
                     "on_columns": _combination(q, [_column([S[0][c], S[1][c]]) for c in range(2)])}}


# ---------------------------------------------------------------- all the variants, drawn together

_ALL = None


def make(rng, index):
    """`rng` is not used: the variants come from one pass over the indices with a fixed seed, which
    is what lets each part refuse a configuration an earlier variant already has."""
    global _ALL
    if _ALL is None:
        draw = np.random.default_rng(SEED)
        seen = {name: set() for name in ("turn", "mirror", "read", "slant")}
        used, _ALL = {}, []
        for i in range(COUNT):
            turn = _turn(draw, i, seen["turn"])
            _ALL.append({"turn": turn, "mirror": _mirror(draw, i, seen["mirror"], turn),
                         "read": _read(draw, i, seen["read"], used), "slant": _slant(draw, i, seen["slant"])})
    return _ALL[index]
