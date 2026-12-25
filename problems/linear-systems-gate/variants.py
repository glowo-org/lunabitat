"""Variants of linear-systems-gate (F-011): one affine warp per attempt, found from three point
matches and then checked, and a second estimate that went wrong.

The warp is G = [A | t], two rows and three columns of whole numbers: it sends the source point z
to A z + t. `src` holds three source points and `dst` the places where G puts them.

    checkpoint 1   K has the rows (x_i, y_i, 1) of the source points. The learner writes the L of
                   K = L U (no row exchanged, no row rescaled) and one row of G: `which` says
                   whether the page asks for the first row (the x' of the matches on the right-hand
                   side) or the second (the y'). `rhs` is that right-hand side.
    checkpoint 2   G is shown whole. `box` lists the four corners of a box of the source in the
                   order that counts, and `zoom` = [n, d] is the factor n/d by which the output is
                   then scaled, up or down: the signed area of the box's image, and the factor by
                   which warp and scaling together multiply signed areas.
    checkpoint 3   the 2x3 matrix of the map that undoes G, and the source point of the output
                   pixel `pixel`.
    checkpoint 4   a second estimate, `second`, of one of two kinds (`case`):
                   "landings"  the three landing points of its matches were on one line, so the
                               estimate F = [H | h] has a block H of rank 1. Asked: a basis of the
                               null space of M = [H | h - P], the matrix that sends (x, y, 1) to
                               zero when F sends (x, y) to the output point `P`: two vectors when
                               P is on the line of the outputs, one when it is not, which the
                               pages never say; the one point that F reaches on a column (`line` =
                               "column") or a row ("row") of the output, `at` being that column or
                               row; and, of the source points sent there, the one whose `pin`
                               coordinate ("x" or "y") is `pin_value`.
                   "sources"   the three source points of its matches are on one line, so its K has
                               rank 2. Asked: a basis of the null space of K; the x' that every
                               solution of K r = x' gives the point `Q` (which lies on that line);
                               and the solution whose `pin` entry ("a" or "b") is 0.
    checkpoint 5   one frame later, `third`: the kind of failure that checkpoint 4 did not show, so
                   that nothing can be copied from its after page. `matrix` has three rows and three
                   columns and rank 2, its second column a multiple of its first; `rhs` is a
                   right-hand side with one entry open, the string "k". Asked: a basis of the
                   column space, and the one k for which `matrix` reaches `rhs`.
                   after "landings"  three matches whose source points `src` are on one line through
                               the centre of the image: `matrix` is their K, with the rows
                               (x_i, y_i, 1), and `rhs` holds the x' of the first two and k for
                               the third, which the matcher lost.
                   after "sources"   a flat estimate with the row (0, 0, 1) under it: `matrix` sends
                               (x, y, 1) to (x', y', 1), and `rhs` is (`at`, k, 1), a point of the
                               output column x = `at`.

What the index decides, so that every mode gets its share of the 30 variants:

- index % 2: the warp mirrors (det A < 0, even indices) or not; (index // 2) % 5 gives the size of
  det A, one of 2, 3, 4, 5, 6: each of the ten determinants comes three times;
- (index // 2) % 2: the row of checkpoint 1, first or second;
- index % 3 == 0: the elimination stays in whole numbers; otherwise a multiplier is a fraction;
- the order of the box's corners: a warp that does not mirror always gets a box whose corners
  turn the other way from (0, 0), (1, 0), (0, 1), a mirroring warp either kind in turn. So one of
  the two signed numbers of checkpoint 2 is negative on every variant;
- index % 15: the scaling of the output, each of ZOOMS twice;
- (index // 4) % 2: the case of checkpoint 4; within a case, in turn, column or row, the pinned
  coordinate and whether P is reached ("landings": a basis of two vectors on 8 variants, of one
  on the other 8), the pinned entry ("sources": always one vector).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the four numbers of A up to order and signs, the three source
points up to order and the signs of the coordinates, or the three multipliers; a size of box
comes twice at most; no two flat estimates share their pair of directions, and a null space of
theirs comes twice at most; no two sets of collinear points share their line or its direction.
No A is a block that the practice problems of the block use (PRACTICE). `rng` is not used.

A variant is kept only when nothing is degenerate, the work stays light by hand (the bounds are the
constants below), and every wrong answer of every checkpoint misses the reference in the field it
gets wrong: by more than GAP times the form's tolerance in a field of numbers (`_apart`,
`_differs`), and by an angle whose sine is over MIN_SINE in a field compared as a span
(`_other_line`). The rule that rejects each wrong answer stands next to its name below. In
particular det A is never 0, 1 or -1, A is not symmetric, its two diagonal entries differ, no
entry of A or t is zero, A leaves neither the shift nor the point of checkpoint 3 where it is, and
the three multipliers of checkpoint 1 differ. No answer of checkpoint 4 that is a single number
is 0, or a number that the page gives.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Everything under "show" is for the after pages, which open only once the checkpoint is
accepted; `G` is the answer of checkpoint 1 in part, and the pages show it from checkpoint 2 on.
Each ref.py computes from the givens.

Checkpoint 5 came later (2026-12-26), when attempts were under way on the 30 variants. So `third`
is drawn in a second pass, from a generator of its own (SEED_THIRD), once every older value is
there: no number of checkpoints 1 to 4 moved, only the key `third` was added. What its after page
shows is worked out in figures.py (`show`), not here, so the lock holds the givens alone.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261217
SEED_THIRD = 20261226      # checkpoint 5, drawn after everything else (see the docstring)

TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 500                       # a wrong number misses by more than GAP times that
MIN_SINE = Fraction(1, 20)      # a wrong basis vector is at least this far from the right line

ENTRIES = [v for v in range(-5, 6) if v]   # the entries of A
DETS = (2, 3, 4, 5, 6)                     # the sizes of det A
SHIFT = 6          # largest size of an entry of t
COORD = (-3, 6)    # coordinates of the source points, from and up to
MAX_DEN_L = 3      # largest denominator of a multiplier
MAX_L = 4          # largest size of a multiplier
MAX_DEN_U = 4      # largest denominator in U
MAX_U = 10         # largest size of an entry of U
MAX_DEN_Z = 6      # largest denominator in the right-hand side as the elimination leaves it
MAX_Z = 40         # and its largest size
MAX_LAND = 30      # largest size of a coordinate of a landing point
TRIES = 200000     # draws of one warp before the generator gives up (it never hangs)
ZOOMS = [Fraction(2), Fraction(1, 2), Fraction(3), Fraction(3, 2), Fraction(1, 3), Fraction(5, 2), Fraction(2, 3),
         Fraction(4), Fraction(3, 4), Fraction(4, 3), Fraction(1, 4), Fraction(5), Fraction(5, 3), Fraction(3, 5),
         Fraction(2, 5)]


# ------------------------------------------------------------------ small tools, in fractions

def _apart(wrong, right) -> bool:
    """Whether a wrong number is far from the right one, for the form."""
    return abs(Fraction(wrong) - Fraction(right)) > GAP * TOLERANCE * (1 + abs(Fraction(right)))


def _flat(v):
    return [x for row in v for x in _flat(row)] if isinstance(v, (list, tuple)) else [v]


def _differs(wrong, right) -> bool:
    """Whether a wrong vector or matrix is far from the right one in some entry."""
    return any(_apart(x, y) for x, y in zip(_flat(wrong), _flat(right), strict=True))


def _other_line(wrong, right) -> bool:
    """Whether two vectors are far from parallel: the sine of their angle is over MIN_SINE."""
    w, r = [Fraction(x) for x in wrong], [Fraction(x) for x in right]
    ww, rr, wr = sum(x * x for x in w), sum(x * x for x in r), sum(x * y for x, y in zip(w, r))
    return ww * rr - wr * wr > MIN_SINE ** 2 * ww * rr


def _tex(v) -> str:
    """LaTeX of a fraction: 3, -\\tfrac{2}{5}."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    """A vector or a matrix of fractions as LaTeX strings, which the `tex` filter keeps as they are."""
    return [_texs(x) for x in v] if isinstance(v, (list, tuple)) else _tex(v)


def _br(v) -> str:
    """A number as a factor: negative ones in brackets."""
    return f"({_tex(v)})" if Fraction(v) < 0 else _tex(v)


def _linear(coefficients, names, constant=0) -> str:
    """LaTeX of c1 n1 + c2 n2 + constant, as in `3x - y + 4`: a coefficient 1 is left out, a zero term too."""
    out = ""
    for c, n in zip(coefficients, names):
        c = Fraction(c)
        if c == 0:
            continue
        out += (" - " if c < 0 else " + ") if out else ("-" if c < 0 else "")
        out += ("" if abs(c) == 1 else _tex(abs(c)) + r"\,") + n
    c = Fraction(constant)
    if c != 0 or not out:
        out += ((" - " if c < 0 else " + ") + _tex(abs(c))) if out else _tex(c)
    return out


def _primitive(v):
    """A vector of fractions scaled to whole entries without a common factor."""
    den = math.lcm(*(Fraction(x).denominator for x in v))
    w = [int(Fraction(x) * den) for x in v]
    g = math.gcd(*w)
    return [x // g for x in w]


def _small(values, den: int, size: int) -> bool:
    return all(Fraction(v).denominator <= den and abs(Fraction(v)) <= size for v in _flat(values))


def _eliminate(K):
    """K = L U without row exchanges: L, row 3 as the first step leaves it, and U; None when a
    pivot is zero."""
    K = [[Fraction(v) for v in row] for row in K]
    if K[0][0] == 0:
        return None
    l21, l31 = K[1][0] / K[0][0], K[2][0] / K[0][0]
    row2 = [v - l21 * t for v, t in zip(K[1], K[0])]
    row3 = [v - l31 * t for v, t in zip(K[2], K[0])]
    if row2[1] == 0:
        return None
    l32 = row3[1] / row2[1]
    last = [v - l32 * t for v, t in zip(row3, row2)]
    L = [[Fraction(1), Fraction(0), Fraction(0)], [l21, Fraction(1), Fraction(0)], [l31, l32, Fraction(1)]]
    return L, row3, [K[0], row2, last]


def _forward(L, h):
    """A right-hand side through the three row operations: the solution of L z = h."""
    z2 = h[1] - L[1][0] * h[0]
    return [Fraction(h[0]), z2, h[2] - L[2][0] * h[0] - L[2][1] * z2]


def _back(U, z):
    """U w = z from the last row up."""
    w = [Fraction(0)] * 3
    for i in (2, 1, 0):
        w[i] = (z[i] - sum(U[i][k] * w[k] for k in range(i + 1, 3))) / U[i][i]
    return w


def _det3(M) -> int:
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


# ------------------------------------------------------------------ the warp and its three matches

def _blocks() -> dict:
    """Every A the gate may use, by its determinant: no entry is zero; a != d, so the swap of the
    diagonal shows in the inverse (wa_diagonal_not_swapped); b != c, so A is not symmetric and the
    inverse with its off-diagonal entries exchanged is another matrix (wa_off_diagonals_exchanged)."""
    out: dict = {}
    for a, b, c, d in itertools.product(ENTRIES, repeat=4):
        det = a * d - b * c
        if a != d and b != c and abs(det) in DETS and (a, b, c, d) not in PRACTICE and (a, c, b, d) not in PRACTICE:
            out.setdefault(det, []).append([[a, b], [c, d]])
    return out


# the blocks (a, b, c, d) that a learner has met in the practice problems of this block (*Undoing a
# Warp*: its warps, its chains and its affine maps; *Three Matches, One Affine Map*: its maps with
# whole entries). The gate uses none of them, nor their transposes. Written out, so that this
# file reads no other problem.
PRACTICE = {
    (-5, 3, 4, -2), (-4, -5, -2, -2), (-4, 2, -3, 2), (-4, 4, 3, -2), (-4, 5, -3, 5), (-4, 5, 2, -1), (-3, 1, -4, 2),
    (-3, 5, -3, 4), (-3, 5, -1, 1), (-2, -1, 3, 3), (-2, 1, -4, 4), (-2, 2, -4, 5), (-2, 2, -2, 4), (-2, 4, -3, 4),
    (-2, 5, -3, 5), (-1, -4, -1, -1), (-1, -2, -3, -1), (-1, -2, 1, -1), (-1, 1, 5, -3), (-1, 2, -2, 2),
    (-1, 2, 1, 3), (-1, 3, -3, 3), (-1, 3, -3, 5), (-1, 3, -1, 5), (-1, 3, 1, 3), (-1, 5, 1, -2), (-1, 5, 1, 1),
    (1, 1, -2, 2), (1, 1, -1, 3), (1, 4, 2, 2), (2, -5, 1, -4), (2, -2, -1, 3), (2, 1, 3, -1), (3, -2, -4, 2),
    (3, -2, 5, -4), (3, 2, -5, -4), (3, 3, 1, 2), (3, 3, 2, 4), (3, 4, 3, 3), (3, 5, 3, 4), (4, -3, 2, -3),
    (4, -3, 3, -1), (4, -1, 2, 1), (4, 1, -1, -1), (5, -4, 2, -2), (5, -3, -2, 2), (5, -2, -4, 2), (5, -2, 2, -2),
    (5, -1, 1, 1), (5, -1, 5, -2), (5, 2, -4, -2), (5, 4, 1, 2),
}


BLOCKS = _blocks()


def _warp(rng, index: int, seen: set) -> dict:
    det = DETS[(index // 2) % 5] * (-1 if index % 2 == 0 else 1)
    which = "xy"[(index // 2) % 2]
    whole = index % 3 == 0
    for _ in range(TRIES):
        A = BLOCKS[det][int(rng.integers(len(BLOCKS[det])))]
        (a, b), (c, d) = A
        t = [int(v) for v in rng.integers(-SHIFT, SHIFT + 1, size=2)]
        if 0 in t:
            continue
        G = [[a, b, t[0]], [c, d, t[1]]]

        # checkpoint 3, the matrix: [A^-1 | -A^-1 t]
        inv = [[Fraction(d, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(a, det)]]
        back = [-(inv[r][0] * t[0] + inv[r][1] * t[1]) for r in range(2)]
        N = [inv[0] + [back[0]], inv[1] + [back[1]]]
        # wa_shift_only_negated ([A^-1 | -t]): A does not leave the shift where it is
        if not (_apart(-t[0], back[0]) and _apart(-t[1], back[1])):
            continue
        # wa_no_division_by_determinant: det A is not 1
        if not _differs([[d, -b], [-c, a]], inv):
            continue
        # wa_diagonal_not_swapped: a != d, and wa_off_diagonals_exchanged: b != c
        unswapped = [[Fraction(a, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(d, det)]]
        exchanged = [[Fraction(d, det), Fraction(-c, det)], [Fraction(-b, det), Fraction(a, det)]]
        if not (_differs(unswapped, inv) and _differs(exchanged, inv)):
            continue
        if not _small(N, 6, 12):
            continue

        # checkpoint 1: three source points, none at the origin (its landing point would be t)
        pts = [[int(v) for v in rng.integers(COORD[0], COORD[1] + 1, size=2)] for _ in range(3)]
        if [0, 0] in pts or len({tuple(q) for q in pts}) < 3:
            continue
        K = [[x, y, 1] for x, y in pts]
        done = _eliminate(K)
        # no pivot is zero: no row exchange is needed, and the three points are not on a line
        if done is None or done[2][2][2] == 0:
            continue
        L, row3, U = done
        mult = [L[1][0], L[2][0], L[2][1]]
        if 0 in mult or not _small(mult, MAX_DEN_L, MAX_L) or not _small(U, MAX_DEN_U, MAX_U):
            continue
        # three different multipliers: none can be copied into the place of another
        if whole != all(m.denominator == 1 for m in mult) or len(set(mult)) < 3:
            continue
        # wa_negative_multipliers: -l below the diagonal of L
        if not all(_apart(-m, m) for m in mult):
            continue
        # wa_last_entry_not_updated: the last entry of row 3 as the first step left it, taken for
        # the third pivot (it is not zero; that the row goes wrong with it is checked further down)
        if row3[2] == 0 or not _apart(row3[2], U[2][2]):
            continue
        # wa_multiplier_from_k: l32 read off K as it was given, y3 / y2
        if K[1][1] == 0 or not _apart(Fraction(K[2][1], K[1][1]), L[2][1]):
            continue

        dst = [[a * x + b * y + t[0], c * x + d * y + t[1]] for x, y in pts]
        if max(abs(v) for q in dst for v in q) > MAX_LAND:
            continue
        col = "xy".index(which)
        rhs = [q[col] for q in dst]
        row, other = G[col], G[1 - col]
        z = _forward(L, rhs)
        if not _small(z, MAX_DEN_Z, MAX_Z) or _back(U, z) != row:
            continue
        # wa_rhs_not_updated: U solved with the right-hand side as the matches gave it
        if not _differs(_back(U, rhs), row):
            continue
        # wa_last_entry_not_updated: back substitution with that entry in the place of the third pivot
        if not _differs(_back([U[0], U[1], [Fraction(0), Fraction(0), row3[2]]], z), row):
            continue
        # wa_substitution_from_top: each unknown read off its own row, z_i / u_ii
        if not _differs([z[i] / U[i][i] for i in range(3)], row):
            continue
        # wa_other_right_hand_side: the other row of the warp
        if not _differs(other, row):
            continue

        keys = [("A", tuple(sorted(map(abs, (a, b, c, d))))),
                ("points", frozenset((abs(x), abs(y)) for x, y in pts)),
                ("multipliers", tuple(mult))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)

        names = ["a", "b", "t_x"] if which == "x" else ["c", "d", "t_y"]
        return {
            "src": pts, "dst": dst, "K": K, "which": which, "rhs": rhs, "G": G,
            "_exact": {"A": A, "t": t, "det": det, "inv": inv, "back": back, "N": N},
            "show": {
                "L": _texs(L), "U": _texs(U), "z": _texs(z), "row": row,
                "l21": _tex(mult[0]), "l31": _tex(mult[1]), "l32": _tex(mult[2]),
                "pivots": [_tex(U[i][i]) for i in range(3)],
                "names": names, "formula": _linear(row[:2], ["x", "y"], row[2]),
                "last": _linear([U[2][2]], [names[2]]) + " = " + _tex(z[2]),
                "detK": _det3(K), "detK_br": _br(_det3(K)), "detD": _det3([[x, y, 1] for x, y in dst]),
            },
        }
    raise RuntimeError(f"no warp found for variant {index}: the rules leave too little room")


# ------------------------------------------------------------------ checkpoint 2: a box and a zoom

def _box(rng, index: int, A, seen: dict) -> dict:
    (a, b), (c, d) = A
    det = a * d - b * c
    positive = det < 0 and (index // 6) % 2 == 0     # a warp that does not mirror gets a negative box
    zoom = ZOOMS[index % len(ZOOMS)]
    while True:
        x0, y0 = (int(v) for v in rng.integers(1, 10, size=2))
        w, h = (int(v) for v in rng.integers(2, 8, size=2))
        size = frozenset((w, h))
        if w == h or seen.get(size, 0) >= 2:
            continue
        x1, y1 = x0 + w, y0 + h
        corners = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]   # turns as (0, 0), (1, 0), (0, 1) do
        if not positive:
            corners.reverse()
        r = int(rng.integers(4))
        corners = corners[r:] + corners[:r]
        twice = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(corners, corners[1:] + corners[:1]))
        signed = Fraction(twice, 2)
        assert signed == (w * h if positive else -w * h)
        area, factor = det * signed, zoom * zoom * det
        # wa_signs_dropped: |area| and |factor|; one of the two is negative on every variant
        if not (_apart(abs(area), area) or _apart(abs(factor), factor)):
            continue
        # wa_scale_counted_once: the scaling counted as c, not c^2
        if not _apart(zoom * det, factor):
            continue
        # wa_products_added (ad + bc) and wa_diagonal_only (ad): both miss det A, and the area and
        # the factor with it (b c is not zero)
        if not all(_apart(v * signed, area) and _apart(zoom * zoom * v, factor) for v in (a * d + b * c, a * d)):
            continue
        seen[size] = seen.get(size, 0) + 1
        return {"box": corners, "zoom": [zoom.numerator, zoom.denominator], "zoom_tex": _tex(zoom),
                "show": {"w": w, "h": h, "box_area": int(signed), "positive": positive, "area": int(area),
                         "zoom2": _tex(zoom * zoom),
                         "zoom_sq": (f"{_tex(zoom)}^2" if zoom.denominator == 1 else rf"\left({_tex(zoom)}\right)^2"),
                         "factor": _tex(factor), "once": _tex(zoom * det)}}


# ------------------------------------------------------------------ checkpoint 3: an output pixel

def _pixel(rng, warp: dict) -> dict:
    exact = warp["_exact"]
    A, t, inv = exact["A"], exact["t"], exact["inv"]
    while True:
        w = [int(v) for v in rng.integers(0, 13, size=2)]
        if w in warp["dst"]:                 # not a landing point of the matches: its source is on the page
            continue
        moved = [w[0] - t[0], w[1] - t[1]]
        source = [inv[r][0] * moved[0] + inv[r][1] * moved[1] for r in range(2)]
        if max(abs(v) for v in source) > 15:
            continue
        # wa_block_not_undone: w - t given as it stands; A does not leave that point where it is
        if not (_apart(moved[0], source[0]) and _apart(moved[1], source[1])):
            continue
        # wa_forward_map_applied: the pixel sent through G itself, A w + t
        forward = [A[r][0] * w[0] + A[r][1] * w[1] + t[r] for r in range(2)]
        if not (_apart(forward[0], source[0]) and _apart(forward[1], source[1])):
            continue
        # wa_shift_taken_off_last: A^-1 w - t, the two steps undone in the order in which they were made
        late = [inv[r][0] * w[0] + inv[r][1] * w[1] - t[r] for r in range(2)]
        if not _differs(late, source):
            continue
        return {"pixel": w, "show": {"moved": moved, "source": _texs(source)}}


# ------------------------------------------------------------------ checkpoint 4: a second estimate

DIRECTIONS = [(x, y) for x in range(-3, 4) for y in range(-3, 4) if x and y and math.gcd(x, y) == 1]
SLANTED = [q for q in DIRECTIONS if abs(q[0]) != abs(q[1])]   # not a diagonal: its entries differ in size


def _off_plane(wrong, normal) -> bool:
    """Whether a vector is far from the plane with that normal: the sine of its angle to the plane
    is over MIN_SINE."""
    w, m = [Fraction(x) for x in wrong], [Fraction(x) for x in normal]
    wm = sum(x * y for x, y in zip(w, m))
    return wm * wm > MIN_SINE ** 2 * sum(x * x for x in w) * sum(x * x for x in m)


def _landings(rng, number: int, seen: set) -> dict:
    """A flat estimate F = [H | h], called B and s in here, with B = g u v^T: every output is s plus
    a multiple of u, and B z depends on v . z alone. M = [B | s - P] sends (x, y, 1) to zero when
    F sends (x, y) to the output point P: it has rank 1 when P is on the line of the outputs
    (`reached`: a basis of its null space has two vectors) and rank 2 when it is not (one vector)."""
    line = ("column", "row")[number % 2]
    pin = ("y", "x")[(number // 2) % 2]
    on_line = (number // 4) % 2 == 0
    while True:
        # neither the rows of B nor its columns are equal or opposite: u and v are off the diagonals
        u = SLANTED[int(rng.integers(len(SLANTED)))]
        v = SLANTED[int(rng.integers(len(SLANTED)))]
        g = int(rng.choice([1, 1, 2, -1]))
        if v[0] < 0:                          # g u v^T is told once: v leads with a positive entry
            continue
        B = [[g * u[0] * v[0], g * u[0] * v[1]], [g * u[1] * v[0], g * u[1] * v[1]]]
        if max(abs(x) for x in _flat(B)) > 9:
            continue
        s = [int(x) for x in rng.integers(-7, 8, size=2)]
        # the shift is off the line of the columns, so the outputs are not the multiples of u
        if 0 in s or s[0] * u[1] == s[1] * u[0]:
            continue
        null = [v[1], -v[0]] if v[1] > 0 else [-v[1], v[0]]
        # u is not along v: H is not symmetric, and the dependence of its rows, (u2, -u1), is not
        # the direction it loses (wa_left_null_space types those two numbers and nothing else)
        if not _other_line([u[1], -u[0]], null):
            continue

        # the output point P of the first question
        if on_line:
            sigma_p = int(rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]))    # v . z of the sources of P
            P = [s[0] + g * sigma_p * u[0], s[1] + g * sigma_p * u[1]]
        else:
            sigma_p = None
            P = [int(x) for x in rng.integers(-12, 13, size=2)]
            if (P[0] - s[0]) * u[1] == (P[1] - s[1]) * u[0]:
                continue
        last = [s[0] - P[0], s[1] - P[1]]
        if max(abs(x) for x in P) > 15 or 0 in last:
            continue
        M = [B[0] + [last[0]], B[1] + [last[1]]]
        if on_line:
            # the null space of M is the plane v1 x + v2 y - sigma_p w = 0
            normal = [v[0], v[1], -sigma_p]
            # wa_line_of_the_data: (u1, u2, 0) in the place of the direction that is lost
            if not _off_plane([u[0], u[1], 0], normal):
                continue
            # wa_free_column_copied: (v2, v1, 0) and (-sigma_p, 0, v1), the free columns as they stand
            if not (_off_plane([v[1], v[0], 0], normal) and _off_plane([-sigma_p, 0, v[0]], normal)):
                continue
            kernel = [null + [0], [Fraction(sigma_p, v[0]), 0, 1]]
        else:
            # the null space of M is the line of (v2, -v1, 0)
            # wa_line_of_the_data: (u1, u2, 0); u is not across v
            if not _other_line(u, null):
                continue
            # wa_free_column_copied: (v2, v1, 0), the entry of the free column without its change of sign
            if not _other_line([v[1], v[0]], null):
                continue
            kernel = [null + [0]]
        # wa_wrong_dimension gives one vector for two, or two independent ones for one: the form
        # counts them, whatever they are

        sigma = int(rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]))       # v . z of the sources that are asked for
        if sigma == sigma_p:
            continue
        reached = [s[0] + g * sigma * u[0], s[1] + g * sigma * u[1]]
        if not all(-20 <= x <= 20 for x in reached):
            continue
        at, k = (reached[0], reached[1]) if line == "column" else (reached[1], reached[0])
        if k == 0 or abs(k) == abs(at):       # the asked coordinate is not 0, and not the given one or its opposite
            continue
        pin_value = int(rng.integers(1, 7))
        if pin == "y":
            member = [Fraction(sigma - v[1] * pin_value, v[0]), Fraction(pin_value)]
        else:
            member = [Fraction(pin_value), Fraction(sigma - v[0] * pin_value, v[1])]
        free = "xy".index(pin) ^ 1            # the entry of `member` that the learner has to find
        # that entry is not 0, and not the coordinate the page gives, or its opposite
        if not _small(member, 3, 12) or member[free] == 0 or abs(member[free]) == pin_value:
            continue
        # wa_shift_left_out: the reached points taken for the multiples of u, at * u2 / u1 (or u1 / u2)
        i = 0 if line == "column" else 1
        if not _apart(Fraction(at * u[1 - i], u[i]), k):
            continue
        # wa_right_side_unchanged: B z = w solved, the shift not taken off: the equation of the
        # given coordinate, g u_i (v . z) = at
        stale = Fraction(at, g * u[i])
        wrong = (stale - v[1 - free] * pin_value) / v[free]
        if not _apart(wrong, member[free]):
            continue
        # sigma is not zero: the source points asked for are not the null space of H itself
        # no pair of directions twice, and no direction of the rows three times
        key = ("flat", frozenset((u, (-u[0], -u[1]))), v)
        if key in seen or ("rows", v, 2) in seen:
            continue
        seen.update([key, ("rows", v, 2 if ("rows", v, 1) in seen else 1)])
        F = [B[0] + [s[0]], B[1] + [s[1]]]
        return {
            "F": F, "H": B, "P": P, "M": M, "line": line, "at": at, "pin": pin, "pin_value": pin_value,
            "show": {
                "ratio": _tex(Fraction(u[1], u[0])), "u": list(u) if u[0] > 0 else [-u[0], -u[1]], "null": null,
                "form": _linear(B[0], ["x", "y"]),
                "rank": 1 if on_line else 2, "kernel": _texs(kernel), "last": last,
                "reached": reached, "k": k, "moved": [reached[0] - s[0], reached[1] - s[1]],
                "equation": _linear(v, ["x", "y"]) + " = " + str(sigma),
                "member": _texs(member), "kept": "xy"[free],
            },
        }


def _sources(rng, number: int, seen: set) -> dict:
    """Three matches whose source points are on one line: K has rank 2, and the line is its null space."""
    pin = ("b", "a")[number % 2]
    while True:
        first = [int(x) for x in rng.integers(-3, 6, size=2)]
        d = DIRECTIONS[int(rng.integers(len(DIRECTIONS)))]
        steps = [int(x) for x in rng.choice([-2, -1, 1, 2, 3], size=3, replace=False)]
        pts = [first] + [[first[0] + m * d[0], first[1] + m * d[1]] for m in steps[:2]]
        Q = [first[0] + steps[2] * d[0], first[1] + steps[2] * d[1]]
        everything = pts + [Q]
        # no point at the origin, no coordinate out of range; no x is zero (the first is a pivot)
        if any(q == [0, 0] or not all(-6 <= x <= 9 for x in q) for q in everything) or 0 in [q[0] for q in pts]:
            continue
        n = [d[1], -d[0], d[0] * first[1] - d[1] * first[0]]       # the line through the points
        # the line misses the origin: its third entry is not zero, and the second pivot is not zero
        if n[2] == 0:
            continue
        n = _primitive(n)
        K = [[x, y, 1] for x, y in pts]
        done = _eliminate(K)
        if done is None or any(done[2][2]) or not _small(done[0], MAX_DEN_L, MAX_L) or not _small(done[2], MAX_DEN_U, MAX_U):
            continue
        L, _, U = done

        # the warp these matches come from; only its first row is asked about
        hidden = [[int(x) for x in rng.choice(ENTRIES, size=2)] + [int(rng.integers(-SHIFT, SHIFT + 1))] for _ in range(2)]
        if 0 in (hidden[0][2], hidden[1][2]):
            continue
        dst = [[h[0] * x + h[1] * y + h[2] for h in hidden] for x, y in pts]
        if max(abs(x) for q in dst for x in q) > MAX_LAND:
            continue
        # the landing points move in both coordinates from one match to the next
        if any(h[0] * d[0] + h[1] * d[1] == 0 for h in hidden):
            continue
        xs = [q[0] for q in dst]
        row0 = [Fraction(x) for x in hidden[0]]
        i = "ab".index(pin)
        member = [x - row0[i] / n[i] * y for x, y in zip(row0, n)]     # the solution whose pinned entry is 0
        if not _small(member, 3, 12) or 0 in (member[1 - i], member[2]):
            continue
        k = sum(x * y for x, y in zip(member, Q + [1]))
        assert k == sum(x * y for x, y in zip(row0, Q + [1]))
        if k == 0 or abs(k) > MAX_LAND:
            continue

        # wa_left_null_space: how the rows of K depend on each other, (m2 - m3, m3, -m2) for the
        # steps m2, m3 from the first point to the other two
        left = [steps[0] - steps[1], steps[1], -steps[0]]
        assert all(sum(left[r] * K[r][c] for r in range(3)) == 0 for c in range(3))
        if not _other_line(left, n):
            continue
        # wa_line_of_the_data: (dx, dy, 0), the direction in which the points follow each other
        if not _other_line([d[0], d[1], 0], n):
            continue
        # wa_free_column_copied: the free column of the reduced matrix without its change of sign,
        # (-n1 / n3, -n2 / n3, 1)
        if not _other_line([-n[0], -n[1], n[2]], n):
            continue
        # wa_wrong_dimension: the pinned solution listed as a second basis vector; it is far from
        # the line of the null space, so the form counts two independent vectors
        if not _other_line(member, n):
            continue
        # wa_shift_left_out: Q put into the row without its 1, the constant entry never added
        if not _apart(k - member[2], k):
            continue
        # wa_right_side_unchanged: the first two rows of U solved with x' as the matches gave it
        z = _forward(L, xs)
        assert z[2] == 0
        stale = _solve_pinned(U, [Fraction(xs[0]), Fraction(xs[1])], i)
        assert _solve_pinned(U, z[:2], i) == member
        if not _differs(stale, member):
            continue

        key = ("line", tuple(n) if n[0] > 0 else tuple(-x for x in n))
        if key in seen or ("direction", frozenset((d, (-d[0], -d[1])))) in seen:
            continue
        seen.update([key, ("direction", frozenset((d, (-d[0], -d[1]))))])
        lead = n if n[0] > 0 else [-x for x in n]
        return {
            "src": pts, "dst": dst, "K": K, "xs": xs, "Q": Q, "pin": pin,
            "show": {
                "null": lead, "line": _linear(lead[:2], ["x", "y"], lead[2]) + " = 0",
                "member": _texs(member), "formula": _linear(member[:2], ["x", "y"], member[2]),
                "k": int(k), "z": _texs(z), "pinned": "ab"[i],
            },
        }


def _solve_pinned(U, z, i: int):
    """The first two rows of U as two equations, with the unknown number i (0 for a, 1 for b) set to 0."""
    (u11, u12, u13), (_, u22, u23) = U[0], U[1]
    if i == 1:                                # b = 0: row 2 gives t_x, row 1 gives a
        c = z[1] / u23
        return [(z[0] - u13 * c) / u11, Fraction(0), c]
    det = u12 * u23 - u13 * u22               # a = 0: two equations for b and t_x
    return [Fraction(0), (z[0] * u23 - u13 * z[1]) / det, (u12 * z[1] - u22 * z[0]) / det]


# ------------------------------------------------------------------ checkpoint 5: a third frame

STEPS = [-3, -2, -1, 1, 2, 3]        # where the three points stand on their line, in steps of its direction
EXAMPLE = Fraction(7, 3)             # the overview types `7/3` as an example: no k is that number


def _third_line(rng, number: int, seen: dict) -> dict:
    """Three matches whose source points m_i d are on one line through the centre of the image.
    K has the rows (m_i d1, m_i d2, 1): its second column is d2 / d1 times its first, so the
    pivots stand in columns 1 and 3 and the last row of the eliminated matrix is zero. The right-hand
    side (b1, b2, k) is reached for the one k that goes on evenly from b1 and b2 along the line."""
    fraction = number % 3 == 2            # k is a fraction on a third of these variants
    while True:
        d = SLANTED[int(rng.integers(len(SLANTED)))]
        if d[0] < 0:                      # a line is told once: its direction leads with a positive entry
            continue
        m = [int(x) for x in rng.choice(STEPS, size=3, replace=False)]
        pts = [[k * d[0], k * d[1]] for k in m]
        if max(abs(x) for x in _flat(pts)) > 9:
            continue
        K = [[x, y, 1] for x, y in pts]
        l21, l31 = Fraction(m[1], m[0]), Fraction(m[2], m[0])
        t = Fraction(m[2] - m[0], m[1] - m[0])       # point 3 = point 1 + t (point 2 - point 1); also l32
        if not _small([l21, l31, t], MAX_DEN_L, MAX_L):
            continue
        # the three points are not evenly spaced in any order: no guess of an even step, or of a
        # mean, gives k
        if t in (2, -1, Fraction(1, 2)):
            continue
        b1, b2 = (int(x) for x in rng.integers(-12, 13, size=2))
        if 0 in (b1, b2) or abs(b1) == abs(b2):
            continue
        k = b1 + t * (b2 - b1)
        z2 = b2 - l21 * b1                           # the second entry as the first step leaves it
        if fraction != (k.denominator > 1) or not _small([k], 3, 30) or not _small([z2], MAX_DEN_Z, MAX_Z):
            continue
        # k is not 0, 1 or -1, which a guess tries first, not a number of the page or its opposite,
        # and not the overview's example
        if abs(k) <= 1 or k == EXAMPLE or abs(k) in (abs(b1), abs(b2)) or k in _flat(K):
            continue
        wrong = [
            l31 * b1 + t * b2,             # wa_right_side_left_behind: the multiplier l32 on b2 as it was given
            l31 * b1,                      # wa_shift_left_out: row 3 taken for m3 / m1 times row 1, its 1 not looked at
            Fraction(m[2], m[1]) * b2,     #   the same from row 2
            b1 + (b2 - b1) / t,            # wa_ratio_upside_down: the step from 1 to 2 over the step from 1 to 3
            2 * b2 - b1, 2 * b1 - b2, Fraction(b1 + b2, 2),   # an even step on, an even step back, the mean
            -k,                            # 0 = k - c read as k = -c
            b1 + b2, b1 - b2, b2 - b1, b1 * b2,               # the two numbers of the page, put together somehow
        ]
        if not all(_apart(w, k) for w in wrong):
            continue
        # the column space is the plane with this normal (it is at a right angle to (m1, m2, m3)
        # and to (1, 1, 1))
        normal = [m[1] - m[2], m[2] - m[0], m[0] - m[1]]
        # wa_row_space: rows 1 and 2 of K; wa_columns_of_reduced_matrix: columns 1 and 3 of what
        # elimination leaves, which span the plane of the vectors that end in 0. Each of the two
        # pairs has a vector far from the column space
        if not (_off_plane(K[0], normal) or _off_plane(K[1], normal)):
            continue
        if not (_off_plane([1, 0, 0], normal) or _off_plane([0, 1, 0], normal)):
            continue
        # wa_first_two_columns and wa_all_three_columns give dependent vectors, wa_one_vector one
        # for two: the form counts, whatever they are
        steps = frozenset(m)
        if (d, steps) in seen["pairs"] or seen["lines"].get(d, 0) >= 2 or seen["steps"].get(steps, 0) >= 2:
            continue
        seen["pairs"].add((d, steps))
        seen["lines"][d] = seen["lines"].get(d, 0) + 1
        seen["steps"][steps] = seen["steps"].get(steps, 0) + 1
        return {"src": pts, "matrix": K, "rhs": [b1, b2, "k"]}


def _third_flat(rng, number: int, seen: dict) -> dict:
    """A flat estimate [B | s], B = g u v^T, with the row (0, 0, 1) under it: T sends (x, y, 1) to
    (x', y', 1). Its first two columns are multiples of (u1, u2, 0), so the pivots stand in columns
    1 and 3. It reaches (at, k, 1) for the one k with (at, k) = s + lam u."""
    while True:
        u = SLANTED[int(rng.integers(len(SLANTED)))]
        v = SLANTED[int(rng.integers(len(SLANTED)))]
        g = int(rng.choice([1, 1, 2, -1]))
        if v[0] < 0:                          # g u v^T is told once: v leads with a positive entry
            continue
        B = [[g * u[0] * v[0], g * u[0] * v[1]], [g * u[1] * v[0], g * u[1] * v[1]]]
        if max(abs(x) for x in _flat(B)) > 9:
            continue
        s = [int(x) for x in rng.integers(-7, 8, size=2)]
        # the shift is off the line of the columns, so the outputs are not the multiples of u
        if 0 in s or s[0] * u[1] == s[1] * u[0]:
            continue
        # u is not along v: the block is not symmetric, and its rows do not span what its columns span
        if not _other_line([u[1], -u[0]], [v[1], -v[0]]):
            continue
        lam = int(rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]))
        at, k = s[0] + lam * u[0], s[1] + lam * u[1]
        T = [B[0] + [s[0]], B[1] + [s[1]], [0, 0, 1]]
        # the column stands clear of the y axis and of its name, and both numbers fit the figure
        if abs(at) < 3 or abs(at) > 12 or abs(k) > 15:
            continue
        # k is not 0, 1 or -1, which a guess tries first, not a number of the page and not the
        # opposite of the given coordinate
        if abs(k) <= 1 or abs(k) == abs(at) or k in _flat(T):
            continue
        rho = Fraction(u[1], u[0])            # row 2 of the block is rho times row 1
        wrong = [
            at * rho,                              # wa_shift_left_out: the outputs taken for the multiples of u
            s[1] + (at - s[0]) / rho,              # wa_ratio_upside_down: u1 / u2 for u2 / u1
            s[1] - rho * s[0],                     # wa_right_side_left_behind: row 2 minus rho times row 1, k left as it was
            s[1] + at * rho,                       # the shift not taken off the given coordinate
            -s[1] + (at + s[0]) * rho,             # the shift taken with the wrong sign
            at * Fraction(v[1], v[0]),             # (at, k, 1) set at a right angle to the null space, (v2, -v1, 0)
            -at * Fraction(v[1], v[0]), at * Fraction(v[0], v[1]), -at * Fraction(v[0], v[1]),   # or to (v1, v2, 0), ...
            -k,
            at + 1, at - 1, 1 - at, 2 - at,        # the numbers of the page, put together somehow
            s[0] + s[1], s[0] - s[1], s[1] - s[0], at + s[0], at - s[0], s[0] - at, at + s[1], at - s[1], s[1] - at,
        ]
        if not all(_apart(w, k) for w in wrong):
            continue
        # the column space is the plane with this normal (at a right angle to (u1, u2, 0) and to (s1, s2, 1))
        normal = [u[1], -u[0], u[0] * s[1] - u[1] * s[0]]
        # wa_row_space: rows 1 and 3 of T; wa_columns_of_reduced_matrix: vectors that end in 0
        if not (_off_plane(T[0], normal) or _off_plane(T[2], normal)):
            continue
        if not (_off_plane([1, 0, 0], normal) or _off_plane([0, 1, 0], normal)):
            continue
        # no pair of directions that a flat estimate of this gate has already, in checkpoint 4 or here
        key = ("flat", frozenset((u, (-u[0], -u[1]))), v)
        if key in seen["flat"] or seen["rows"].get(v, 0) >= 2:
            continue
        seen["flat"].add(key)
        seen["rows"][v] = seen["rows"].get(v, 0) + 1
        return {"matrix": T, "at": at, "rhs": [at, "k", 1]}


def _thirds(variants: list, second: set) -> None:
    """The second pass: `third` for every variant, from a generator of its own. It reads the
    case of each variant and the directions of the flat estimates of checkpoint 4 (`second`), and
    writes nothing but the key `third`."""
    rng = np.random.default_rng(SEED_THIRD)
    seen = {"pairs": set(), "lines": {}, "steps": {}, "rows": {},
            "flat": {key for key in second if key[0] == "flat"}}
    count = {"landings": 0, "sources": 0}
    for variant in variants:
        case = variant["case"]
        make_third = _third_line if case == "landings" else _third_flat
        variant["third"] = make_third(rng, count[case], seen)
        count[case] += 1


# ------------------------------------------------------------------ one variant, all variants

def _draw(rng, index: int, seen: dict) -> dict:
    case = ("landings", "sources")[(index // 4) % 2]
    number = sum((i // 4) % 2 == (index // 4) % 2 for i in range(index))   # how many of this case came before
    warp = _warp(rng, index, seen["warp"])
    exact = warp["_exact"]
    box = _box(rng, index, exact["A"], seen["box"])
    pixel = _pixel(rng, warp)
    second = (_landings if case == "landings" else _sources)(rng, number, seen["second"])

    (a, b), (c, d) = exact["A"]
    t, det = exact["t"], exact["det"]
    show = {
        **warp["show"], **box["show"], **pixel["show"],
        "det": det, "det_work": rf"{_br(a)} \cdot {_br(d)} - {_br(b)} \cdot {_br(c)}",
        "A": exact["A"], "t": t, "minus_t": [-t[0], -t[1]],
        "inv_det": _tex(Fraction(1, det)), "adj": [[d, -b], [-c, a]],
        "back": _texs(exact["back"]), "N": _texs(exact["N"]),
        "second": second.pop("show"),
    }
    return {
        "src": warp["src"], "dst": warp["dst"], "K": warp["K"], "which": warp["which"], "rhs": warp["rhs"],
        "G": warp["G"],
        "box": box["box"], "zoom": box["zoom"], "zoom_tex": box["zoom_tex"],
        "pixel": pixel["pixel"],
        "case": case, "second": second,
        "show": show,
    }


_ALL = None


def make(rng, index):
    """All the variants are drawn together (see the docstring), so `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw = np.random.default_rng(SEED)
        seen = {"warp": set(), "box": {}, "second": set()}
        drawn = [_draw(draw, i, seen) for i in range(COUNT)]
        _thirds(drawn, seen["second"])
        _ALL = drawn
    return _ALL[index]
