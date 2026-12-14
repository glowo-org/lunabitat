"""Variants of eliminate-by-hand (F-011).

One configuration serves the four checkpoints: three point matches (x_i, y_i) -> (x_i', y_i') of an
affine map x' = a x + b y + c, y' = d x + e y + f. `src` holds the three starting points and `dst`
the three landing points, in the order the pages list them; `M` has the rows (x_i, y_i, 1), `xs`
and `ys` are the two right-hand sides (the x_i' and the y_i').

    checkpoint 1   the multipliers l21, l31 and the matrix M1 after column 1 is cleared
    checkpoint 2   the multiplier l32 and the upper-triangular U
    checkpoint 3   z = xs carried through the same steps, and (a, b, c) by back substitution
    checkpoint 4   L, the solution z of L z = ys, and (d, e, f) from U w = z

Elimination is done in the listed order, without row exchanges and without rescaling a row; the
multiplier l_ij is what row j is multiplied by before it is subtracted from row i.

What varies: every number, the order of the matches with them, and by the variant's index whether
the elimination stays in whole numbers (index % 3 == 0: the three multipliers and U are integers)
or runs through fractions (otherwise: at least one multiplier is not an integer).

A variant is kept only when (`_matrix` for the starting points, `_sides` for the landing points)

- no pivot is zero, so no row exchange is needed, and the three starting points are not on a line
  (the third pivot would be zero); the three landing points are not on a line either, so the map
  is a real warp;
- every number a learner writes is a fraction with a small denominator: at most MAX_DEN in the
  multipliers, M1, U and both z, at most MAX_DEN_MAP in the six numbers of the map; it stays small
  in size (MAX_ENTRY, MAX_RHS, MAX_MAP), and one attempt holds at most MAX_FRACTIONS numbers that
  are not whole, none with a numerator above MAX_NUMERATOR;
- a, b, d and e are not zero: both coordinates of a point count in both coordinates of its image;
- no multiplier is 0, 1 or -1, the three differ from one another, and each right-hand side really changes on its
  way to z (its first entry is not zero);
- every wrong answer of every checkpoint misses the reference in the field it gets wrong, by more
  than `GAP` times the form's tolerance; the rule that rejects each one is written next to its name
  in `_matrix` and `_sides`.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`_fresh`): no two share their three starting points up to the order of the points and
the signs of the axes, their three multipliers, their pivots, a right-hand side, or a row of the
map. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Everything under "show" is for the after pages and for the briefs of later checkpoints,
which restate what an earlier checkpoint found (a page opens only once the checkpoints before it
are accepted); ref.py computes from `M`, `xs` and `ys`.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261214

COORD = (-5, 6)    # coordinates of the starting points
LAND = (-9, 12)    # coordinates of the landing points
MAX_DEN = 6        # largest denominator in the multipliers, M1, U and the two z
MAX_DEN_MAP = 4    # largest denominator among a, b, c, d, e, f
MAX_ENTRY = 12     # largest size of an entry of M1 or U, and of a multiplier
MAX_RHS = 30       # largest size of an entry of a z
MAX_MAP = 9        # largest size of a, b, c, d, e, f
MAX_FRACTIONS = 9   # at most this many of the numbers a learner writes are not whole
MAX_NUMERATOR = 15  # and none of those has a larger numerator
TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 500          # a wrong field misses by more than GAP times that
TRIES = 40         # sets of landing points tried for one set of starting points


# ------------------------------------------------------------------ the arithmetic, in fractions

def _eliminate(src):
    """Multipliers, the matrix after step 1 and U; `_matrix` has made sure that no pivot is zero."""
    (x1, y1), (x2, y2), (x3, y3) = src
    l21, l31 = Fraction(x2, x1), Fraction(x3, x1)
    row1 = [Fraction(x1), Fraction(y1), Fraction(1)]
    row2 = [Fraction(0), y2 - l21 * y1, 1 - l21]
    row3 = [Fraction(0), y3 - l31 * y1, 1 - l31]
    l32 = row3[1] / row2[1]
    last = [Fraction(0), Fraction(0), row3[2] - l32 * row2[2]]
    return {"l21": l21, "l31": l31, "l32": l32, "M1": [row1, row2, row3], "U": [row1, row2, last]}


def _forward(e, b):
    """z with L z = b: the right-hand side carried through the three row operations."""
    z1 = Fraction(b[0])
    z2 = b[1] - e["l21"] * z1
    return [z1, z2, b[2] - e["l31"] * z1 - e["l32"] * z2]


def _back(U, z):
    """w with U w = z, from the bottom row up."""
    c = z[2] / U[2][2]
    b = (z[1] - U[1][2] * c) / U[1][1]
    return [(z[0] - U[0][1] * b - U[0][2] * c) / U[0][0], b, c]


def _flat(v):
    return [x for r in v for x in r] if isinstance(v[0], list) else list(v)


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(w - r) > GAP * TOLERANCE * (1 + abs(r)) for w, r in zip(_flat(wrong), _flat(right)))


def _matrix(src):
    """What elimination makes of the three starting points, or None when they are degenerate, too
    heavy by hand, or let a wrong answer of checkpoints 1 and 2 pass."""
    (x1, y1), (x2, y2), (x3, y3) = src
    # no multiplier of step 1 is 0 or +-1, and y1 != 0, so that the second pivot is not the y2 of M
    if 0 in (x1, x2, x3, y1) or abs(x1) in (abs(x2), abs(x3)):
        return None
    # in whole numbers first, to turn most draws away cheaply: with d2 = x1 y2 - x2 y1 and the
    # determinant d3 of M, the second pivot is d2 / x1, l32 is n3 / d2 and the third pivot d3 / d2
    d2, n3 = x1 * y2 - x2 * y1, x1 * y3 - x3 * y1
    d3 = d2 - (x1 * y3 - x3 * y1) + (x2 * y3 - x3 * y2)
    if 0 in (d2, n3, d3) or any(abs(d2) // math.gcd(d2, n) > MAX_DEN for n in (n3, d3)):
        return None
    if abs(n3) == abs(d2):  # l32 is not +-1 either: no multiplier is a number to guess
        return None
    e = _eliminate(src)
    l21, l31, l32, M1, U = e["l21"], e["l31"], e["l32"], e["M1"], e["U"]
    pivots = [U[0][0], U[1][1], U[2][2]]
    written = [l21, l31, l32, *_flat(M1), *_flat(U)]
    if max(v.denominator for v in written) > MAX_DEN or max(abs(v) for v in written) > MAX_ENTRY:
        return None
    if len({l21, l31, l32}) < 3:  # three different multipliers: each place of L is told apart
        return None

    # ---- checkpoint 1
    # wa_added_multiplier: -l21, -l31 (the row operation read as an addition)
    if not (_apart([-l21], [l21]) and _apart([-l31], [l31])):
        return None
    # wa_upside_down_multiplier: pivot over entry, x1/x2 and x1/x3
    if not (_apart([1 / l21], [l21]) and _apart([1 / l31], [l31])):
        return None
    # wa_only_first_entry: zeros written into column 1, the rest of rows 2 and 3 left as in M
    if not (_apart([0, y2, 1], M1[1]) and _apart([0, y3, 1], M1[2])):
        return None

    # ---- checkpoint 2
    # the after page of checkpoint 2 sets the pivots against the diagonal of M, (x1, y2, 1)
    if not _apart([x1, y2, 1], pivots):
        return None
    # wa_rows_scaled_to_one: every row of U divided by its pivot
    if not (_apart([[v / d for v in r] for r, d in zip(U, pivots)], U) and _apart([1, 1, 1], pivots)):
        return None
    # wa_last_entry_not_updated: step 2 clears the entry of row 3 in column 2 and leaves its last
    # entry, which then stands in U and among the pivots
    if not _apart([M1[2][2]], [U[2][2]]):
        return None

    # ---- checkpoint 4, the field L
    # wa_negative_multipliers: -l below the diagonal
    if not all(_apart([-v], [v]) for v in (l21, l31, l32)):
        return None

    return {**e, "pivots": pivots, "integers": all(v.denominator == 1 for v in written),
            "fractions": [v for v in [l21, l31, l32, *M1[1], *M1[2], U[2][2]] if v.denominator > 1]}


def _sides(src, m, dst):
    """The two right-hand sides and the map, or None when the landing points make the variant
    degenerate, too heavy by hand, or let a wrong answer of checkpoints 3 and 4 pass."""
    l31, l32, U, pivots = m["l31"], m["l32"], m["U"], m["pivots"]
    xs, ys = [q[0] for q in dst], [q[1] for q in dst]
    # forward substitution has work to do on both sides: the first entry is not zero, the third
    # does not come back as it went in (the second cannot, l21 is not zero), at most one zero comes out
    if xs[0] == 0 or ys[0] == 0:
        return None
    zx, zy = _forward(m, xs), _forward(m, ys)
    if any(z[2] == b[2] or z.count(0) > 1 for b, z in ((xs, zx), (ys, zy))):
        return None
    if max(v.denominator for v in zx + zy) > MAX_DEN or max(abs(v) for v in zx + zy) > MAX_RHS:
        return None
    abc, dfe = _back(U, zx), _back(U, zy)
    if max(v.denominator for v in abc + dfe) > MAX_DEN_MAP or max(abs(v) for v in abc + dfe) > MAX_MAP:
        return None
    if abc[0] * dfe[1] == abc[1] * dfe[0]:  # the landing points are on one line: not a warp
        return None
    if 0 in abc[:2] + dfe[:2]:  # both coordinates of a point count in both coordinates of its image
        return None
    # all the fractions one attempt asks for: the three multipliers, the rows below the first of
    # M1, the last pivot, both z and both rows of the map
    fractions = m["fractions"] + [v for v in zx + zy + abc + dfe if v.denominator > 1]
    if len(fractions) > MAX_FRACTIONS or any(abs(v.numerator) > MAX_NUMERATOR for v in fractions):
        return None

    # ---- checkpoint 3
    # the after page says that the map solved from U w = x' is right for the first match only. It is
    # M w = L x', so it is right for the third match too when l31 x1' + l32 x2' = 0
    if l31 * xs[0] + l32 * xs[1] == 0:
        return None
    # wa_rhs_not_updated: z = x', and U w = x' solved
    if not (_apart(xs, zx) and _apart(_back(U, xs), abc)):
        return None
    # wa_substitution_from_top: w_i = z_i / u_ii, the recipe of a system whose first row has one unknown
    # (its first entry alone must be wrong too: the after page of checkpoint 3 shows that entry)
    if not (_apart([z / d for z, d in zip(zx, pivots)], abc) and _apart([zx[0] / pivots[0]], abc[:1])):
        return None
    # wa_original_second_entry: z3 = x3' - l31 x1' - l32 x2', with the x2' of the page for the updated z2
    stale = zx[:2] + [xs[2] - l31 * xs[0] - l32 * xs[1]]
    if not (_apart(stale, zx) and _apart(_back(U, stale), abc)):
        return None

    # ---- checkpoint 4
    # wa_first_right_hand_side: the z and the row of the map of checkpoint 3 again
    if not (_apart(zx, zy) and _apart(abc, dfe)):
        return None
    # wa_upper_first: U z = y' solved first, then L w = z
    upper = _back(U, ys)
    if not (_apart(upper, zy) and _apart(_forward(m, upper), dfe)):
        return None

    return {**m, "xs": xs, "ys": ys, "zx": zx, "zy": zy, "abc": abc, "def": dfe}


# ------------------------------------------------------------------ how the pages show a number

def _tex(v) -> str | int:
    """A fraction as the pages show it: an integer as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    return [_texs(r) for r in v] if isinstance(v, list) else _tex(v)


def _bracket(v) -> str:
    """A number as a factor in a product: negative ones in brackets."""
    return f"({_tex(v)})" if v < 0 else str(_tex(v))


def _formula(coefficients, names) -> str:
    """`2x - \\tfrac{1}{2}y + 3` from (2, -1/2, 3) and ("x", "y", ""): a row of the map written out."""
    out = ""
    for c, name in zip(coefficients, names):
        if c == 0:
            continue
        size = _tex(abs(c))
        term = name if (size == 1 and name) else f"{size}{name}"
        out += (" - " if c < 0 else " + ") + term if out else ("-" if c < 0 else "") + term
    return out or "0"


def _row(v) -> str:
    return "(" + ",\\ ".join(str(_tex(x)) for x in v) + ")"


def _show(src, f) -> dict:
    """What the after pages, and the briefs of later checkpoints, show of the answers."""
    l21, l31, l32, M1, U = f["l21"], f["l31"], f["l32"], f["M1"], f["U"]
    xs, ys, zx, zy, abc, dfe, pivots = f["xs"], f["ys"], f["zx"], f["zy"], f["abc"], f["def"], f["pivots"]
    M = [[x, y, 1] for x, y in src]
    negative = next(((name, v) for name, v in ((r"\ell_{21}", l21), (r"\ell_{31}", l31)) if v < 0), None)
    stale = _back(U, xs)  # U w = x' with the right-hand side left as it was

    def forward_work(b, z):
        """The second and third entries of z written out, as forward substitution computes them."""
        return [rf"{b[1]} - {_bracket(l21)} \cdot {_bracket(z[0])}",
                rf"{b[2]} - {_bracket(l31)} \cdot {_bracket(z[0])} - {_bracket(l32)} \cdot {_bracket(z[1])}"]

    return {
        "l21": _tex(l21), "l31": _tex(l31), "l32": _tex(l32),
        "M1": _texs(M1), "U": _texs(U), "L": _texs([[1, 0, 0], [l21, 1, 0], [l31, l32, 1]]),
        "pivots": _texs(pivots), "zx": _texs(zx), "zy": _texs(zy), "abc": _texs(abc), "def": _texs(dfe),
        # checkpoint 1
        "block": _texs([M1[1][1:], M1[2][1:]]),
        "row2": _row(M[1]), "row2_work": rf"{_row(M[1])} - {_bracket(l21)} \cdot {_row(M[0])} = {_row(M1[1])}",
        "l21_work": rf"{M[1][0]} / {_bracket(Fraction(M[0][0]))}",
        "negative": None if negative is None else
        {"name": negative[0], "value": _tex(negative[1]), "size": _tex(-negative[1])},
        # checkpoint 2
        "U_rows": [_formula(r, ("a", "b", "c")) for r in U], "y2": src[1][1], "last_before": _tex(M1[2][2]),
        "scaled": _texs([[v / d for v in r] for r, d in zip(U, pivots)]),
        "pivot_product": _tex(pivots[0] * pivots[1] * pivots[2]),
        # checkpoint 3
        "x_formula": _formula(abc, ("x", "y", "")), "zx_work": forward_work(xs, zx),
        "stale_x2": _tex(sum(m * w for m, w in zip(M[1], stale))),
        "top_a": _tex(zx[0] / pivots[0]),
        # checkpoint 4
        "L_negative_row2": _row([U[1][k] - l21 * U[0][k] for k in range(3)]), "zy_work": forward_work(ys, zy),
        "y_formula": _formula(dfe, ("x", "y", "")), "A": _texs([abc, dfe]),
        "origin": [_tex(abc[2]), _tex(dfe[2])], "table": _texs([[abc[k], dfe[k]] for k in range(3)]),
    }


# ------------------------------------------------------------------ drawing the thirty together

def _shape(src) -> tuple:
    """The three starting points up to their order and the signs of the two axes."""
    return min(tuple(sorted((sx * x, sy * y) for x, y in src)) for sx, sy in itertools.product((1, -1), repeat=2))


def _fresh(seen: set, keys) -> bool:
    return len(set(keys)) == len(keys) and not any(k in seen for k in keys)


def _draw(rng, index: int, seen: set) -> dict:
    whole = index % 3 == 0  # the elimination stays in integers
    while True:
        src = rng.integers(COORD[0], COORD[1] + 1, size=(3, 2)).tolist()
        (x1, y1), (x2, y2), (x3, y3) = src
        # the mode first, in whole numbers: the three multipliers are x2 / x1, x3 / x1 and n3 / d2
        d2, n3 = x1 * y2 - x2 * y1, x1 * y3 - x3 * y1
        if x1 == 0 or d2 == 0 or (x2 % x1 == 0 and x3 % x1 == 0 and n3 % d2 == 0) != whole:
            continue
        m = _matrix(src)
        if m is None or m["integers"] != whole:
            continue
        # some landing points for these starting points
        for dst in rng.integers(LAND[0], LAND[1] + 1, size=(TRIES, 3, 2)).tolist():
            f = _sides(src, m, dst)
            if f is None:
                continue
            keys = [("shape", _shape(src)), ("multipliers", (f["l21"], f["l31"], f["l32"])),
                    ("pivots", tuple(f["pivots"])), ("rhs", tuple(f["xs"])), ("rhs", tuple(f["ys"])),
                    ("row", tuple(f["abc"])), ("row", tuple(f["def"]))]
            if not _fresh(seen, keys):
                continue
            seen.update(keys)
            M = [[x, y, 1] for x, y in src]
            return {"src": src, "dst": dst, "M": M, "xs": f["xs"], "ys": f["ys"],
                    # the left sides of the three equations, in the unknowns of each row of the map
                    "left_x": [_formula(r, ("a", "b", "c")) for r in M],
                    "left_y": [_formula(r, ("d", "e", "f")) for r in M],
                    "show": _show(src, f)}


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [_draw(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
