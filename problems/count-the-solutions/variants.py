"""Variants of count-the-solutions (F-011).

One variant holds three independent pieces, one per setting of the problem.

Lines of an image (checkpoints 1 and 2). `A` has three lines (a, b, c) as its rows, of rank 2:

    mode = "meet"       the three lines pass through one pixel: pivots in columns 1 and 2, and the
                        null space is that pixel as (x, y, 1)
    mode = "parallel"   three different parallel lines: pivots in columns 1 and 3, and the null
                        space is the point at infinity (b, -a, 0)
    swap                (some "meet" variants) the first line has a = 0, so the reduction starts
                        with a row exchange

    checkpoint 1   R, the reduced row echelon form of A
    checkpoint 2   a basis of the null space of A (`point`), and of the null space of the first
                   line alone, a matrix of one row (`line`, always two vectors)

Points of space (checkpoint 2). `pts` are three points (X, Y, Z) and `M` has the rows (X, Y, Z, 1):

    space = "plane"     the points are not on a line: rank 3, one plane (a, b, c, d) through them
    space = "hinge"     the points are on a line: rank 2, a two-dimensional null space

    checkpoint 2   a basis of the null space of M (`planes`): one vector or two, which the pages
                   never say

Disparities of a stereo camera (checkpoints 3 and 4). `pix` are three pixels on one line of the
image, and `S` has the rows (x, y, 1): rank 2. Over a plane of the scene the disparity is
d = u x + v y + h, and the unknown is (u, v, h).

    checkpoint 3   disparities (dis[0], dis[1], k) at the three pixels: the k for which S q = b
                   can be solved, and the solution whose h is `h0`
    checkpoint 4   two frames `da` and `db` at the same pixels, of which exactly one can be solved
                   (`flat`, which the pages never say): the gap of the other one (its third
                   disparity minus the one the first two force there), a basis of the null space
                   of S, and the one plane that also passes through a fourth sample (`Q`,
                   disparity `dq`)

By the index: mode (index % 3), space (index // 3 % 2), which frame is flat (index % 2), the
"meet" variants that start with a row exchange (SWAPS), and whether all three coordinates change
along the line of a hinge or one of them stays put (index // 6 % 2).

A variant is kept only when (the rule that rejects each wrong answer stands next to its name)

- nothing is degenerate: the three lines are three different lines, and none of them is parallel
  to an axis except the first line of a `swap` variant; the three points of space are different, and
  so are the three pixels; the line of the pixels misses the pixel (0, 0), so the free unknown is h;
  the fourth pixel is off that line; the plane of space is not z = constant or the like (three of
  its four numbers at least are not zero); neither M nor S needs a row exchange; every disparity
  that a page gives is a whole number from 2 to MAX_DISPARITY, while k, which the learner finds, is
  positive and may be a fraction; no frame repeats a disparity or the first two of another;
- the work stays light by hand: every number of the textbook reduction (`_reduce`: exchange only
  when a zero stands where a pivot should, clear below, then scale and clear above) is a fraction
  with a denominator of at most MAX_DEN and a size of at most MAX_SIZE, and the answers have
  denominators of at most MAX_DEN_ANSWER;
- every wrong answer of every checkpoint misses the reference in a field it gets wrong: by more
  than GAP times the form's tolerance in a field of numbers (`_apart`), and by a singular value
  of more than SPAN_GAP times the tolerance in a field compared as a span (`_other_span`).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`_fresh`): no two share the pixel where their lines meet or the direction of their
parallel lines, their first line, the plane or the line of their points of space, the line of their
pixels, their k, their gap, or the plane of checkpoint 3 or 4 (its u, v and h). The `rng` of `make` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Everything under "show" is for the after pages and for the briefs of later checkpoints,
which restate what an earlier checkpoint found; ref.py computes from the givens.
"""

import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261215

SWAPS = (4, 9, 13, 18, 22, 27)  # "meet" variants whose first line has a = 0
LINE = 6           # entries of the two lines drawn first, in -LINE..LINE
MAX_LINE = 9       # largest size of an entry of A
MAX_DEN = 6        # largest denominator of a number met on the way
MAX_SIZE = 20      # largest size of a number met on the way
MAX_DEN_ANSWER = 4  # largest denominator in an answer
MAX_NUMERATOR = 20  # largest numerator of a number that is not whole
TRIES = 40         # draws of disparities for one set of pixels
MAX_ANSWER = 12    # largest size of an entry of an answer that is not a disparity
XY = (0, 7)        # X and Y of a point of space
DEPTH = (1, 9)     # its Z
PIXEL = (1, 9)     # x and y of a pixel with a disparity
MAX_DISPARITY = 30  # largest disparity of a sample
TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 500          # a wrong number misses by more than GAP times that
SPAN_GAP = 200     # a wrong span leaves a singular value above SPAN_GAP times the tolerance


class _Dice:
    """Whole numbers from one seeded stream. numpy's generator is slow one number at a time, so
    the stream is drawn in blocks of uniform numbers, each turned into one whole number."""

    def __init__(self, seed: int):
        self.source, self.block = np.random.default_rng(seed), []

    def __call__(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        if not self.block:
            self.block = self.source.random(4096).tolist()
        return low + int(self.block.pop() * (high - low + 1))

    def pick(self, items, count: int) -> list:
        """`count` of the items, in a random order."""
        items = list(items)
        return [items.pop(self(0, len(items) - 1)) for _ in range(count)]


# ------------------------------------------------------------------ the arithmetic, in fractions

def _reduce(rows):
    """Row reduction as a textbook does it. Forward: in each column the first nonzero entry at or
    below the current row becomes the pivot (exchanged up if needed) and clears what is below it.
    Backward: each pivot row is scaled to a leading 1 and clears what is above it.

    Returns U (after the forward pass), E (U with every pivot scaled to 1), R (the reduced row
    echelon form), G (the entries above the pivots cleared, the pivots not scaled), the pivot
    columns, the number of exchanges, and every number written on the way."""
    A = [[Fraction(v) for v in r] for r in rows]
    m, n = len(A), len(A[0])
    seen, pivots, exchanges, r = [], [], 0, 0
    for c in range(n):
        if r == m:
            break
        i = next((i for i in range(r, m) if A[i][c] != 0), None)
        if i is None:
            continue
        if i != r:
            A[r], A[i] = A[i], A[r]
            exchanges += 1
        for i in range(r + 1, m):
            l = A[i][c] / A[r][c]
            A[i] = [x - l * y for x, y in zip(A[i], A[r])]
            seen += [l, *A[i]]
        pivots.append(c)
        r += 1
    U = [row[:] for row in A]
    E = [[x / U[k][c] for x in U[k]] for k, c in enumerate(pivots)] + [row[:] for row in U[len(pivots):]]
    R = [row[:] for row in E]
    for k in reversed(range(len(pivots))):
        c = pivots[k]
        for i in range(k):
            f = R[i][c]
            R[i] = [x - f * y for x, y in zip(R[i], R[k])]
            seen += R[i]
    seen += [x for row in E for x in row]
    G = [[x * U[k][pivots[k]] for x in R[k]] if k < len(pivots) else R[k][:] for k in range(m)]
    return {"U": U, "E": E, "R": R, "G": G, "pivots": pivots, "exchanges": exchanges, "seen": seen}


def _null(red, sign=-1):
    """The special solutions read off R: one per free column, that unknown 1, the other free ones 0.
    With sign = +1 the free column is copied without changing its sign (a wrong answer)."""
    R, pivots = red["R"], red["pivots"]
    n = len(R[0])
    out = []
    for f in (c for c in range(n) if c not in pivots):
        x = [Fraction(0)] * n
        x[f] = Fraction(1)
        for k, c in enumerate(pivots):
            x[c] = sign * R[k][f]
        out.append(x)
    return out


def _whole(v):
    """The multiple of a vector with whole entries and no common factor (first nonzero entry positive)."""
    den = math.lcm(*(x.denominator for x in v))
    w = [int(x * den) for x in v]
    g = math.gcd(*w)
    w = [x // g for x in w]
    return [-x for x in w] if next(x for x in w if x) < 0 else w


def _light(values, den=MAX_DEN, size=MAX_SIZE) -> bool:
    """Fractions a learner can carry: small denominators, and numerators of at most MAX_NUMERATOR."""
    return all(v.denominator <= den and abs(v) <= size and (v.denominator == 1 or abs(v.numerator) <= MAX_NUMERATOR)
               for v in map(Fraction, values))


def _flat(v):
    return [x for r in v for x in r] if isinstance(v[0], list) else list(v)


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(w - r) > GAP * TOLERANCE * (1 + abs(r)) for w, r in zip(_flat(wrong), _flat(right)))


def _other_span(wrong, right) -> bool:
    """Whether the rows of `wrong` clearly do not span what the rows of `right` span: another
    number of vectors, or stacked together a singular value more than the right rank allows."""
    w = np.array([[float(x) for x in r] for r in wrong])
    e = np.array([[float(x) for x in r] for r in right])
    if len(w) != len(e):
        return True
    s = np.linalg.svd(np.vstack([e, w]), compute_uv=False)
    return bool(s[len(e)] > SPAN_GAP * float(TOLERANCE) * max(1.0, s[0]))


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


# ------------------------------------------------------------------ lines of an image

def _lines(rng, mode: str, swap: bool):
    """Three lines of rank 2 and what the pages say about them, or None."""
    if mode == "meet":
        l1, l2 = ([rng(-LINE, LINE) for _ in range(3)] for _ in range(2))
        if swap:
            l1[0] = 0
        # the pixel where they meet, before anything else: on neither axis, a small denominator
        X, Y, W = _cross(l1, l2)
        if 0 in (X, Y, W) or abs(W) // math.gcd(X, Y, W) > MAX_DEN_ANSWER:
            return None
    else:
        a0, b0 = rng(-4, 4), rng(-4, 4)
        s1, s2 = rng(-3, 3), rng(-3, 3)
        c1, c2 = rng(-LINE, LINE), rng(-LINE, LINE)
        if 0 in (a0, b0, s1, s2) or math.gcd(a0, b0) != 1:
            return None
        l1, l2 = [s1 * a0, s1 * b0, c1], [s2 * a0, s2 * b0, c2]
    cu, cv = rng(-3, 3), rng(-3, 3)
    if 0 in (cu, cv):
        return None
    l3 = [cu * x + cv * y for x, y in zip(l1, l2)]
    A = [l1, l2, l3] if rng(0, 1) else [l1, l3, l2]
    if not swap:
        A = rng.pick(A, 3)
    # real lines with small numbers; none parallel to an axis and none through (0, 0), except that
    # the first line of a swap variant has a = 0
    zeros = [(i, j) for i in range(3) for j in range(3) if A[i][j] == 0]
    if zeros != ([(0, 0)] if swap else []) or max(abs(v) for row in A for v in row) > MAX_LINE:
        return None
    # three different lines: no two rows are multiples of one another
    if any(_cross(A[i], A[j]) == [0, 0, 0] for i, j in ((0, 1), (0, 2), (1, 2))):
        return None
    red = _reduce(A)
    R, E, G, U = red["R"], red["E"], red["G"], red["U"]
    if red["pivots"] != ([0, 1] if mode == "meet" else [0, 2]) or red["exchanges"] != int(swap):
        return None
    if not _light(red["seen"]) or not _light(_flat(R), MAX_DEN_ANSWER, MAX_ANSWER):
        return None
    point = _null(red)[0]

    # ---- checkpoint 1
    # wa_not_cleared_above: the echelon form with leading ones, the entries above the pivots left
    if not _apart(E, R):
        return None
    # wa_pivots_not_scaled: zeros above and below the pivots, the pivots left as elimination made them
    if not _apart(G, R):
        return None
    # wa_three_pivots: the identity, "three rows, so three pivots". R has a row of zeros: always apart
    if not _apart([[1, 0, 0], [0, 1, 0], [0, 0, 1]], R):
        return None

    # ---- checkpoint 2, the fields `point` and `line`
    first = _reduce([A[0]])
    line = _null(first)
    # row 3 = alpha row 1 + beta row 2 (rows 1 and 2 are different lines, so this has one solution)
    n12 = _cross(A[0], A[1])
    k = next(i for i in range(3) if n12[i] != 0)
    i, j = [t for t in range(3) if t != k]
    det = A[0][i] * A[1][j] - A[0][j] * A[1][i]
    alpha = Fraction(A[2][i] * A[1][j] - A[2][j] * A[1][i], det)
    beta = Fraction(A[0][i] * A[2][j] - A[0][j] * A[2][i], det)
    if not _light([alpha, beta], 3, 6):
        return None
    left = [alpha, beta, Fraction(-1)]
    # wa_left_null_space: the y with y^T A = 0 (which combination of the rows vanishes) for `point`
    if not _other_span([left], [point]):
        return None
    # wa_free_column_copied: the free column of R copied into the pivot entries without its minus sign
    if not (_other_span(_null(red, +1), [point]) and _other_span(_null(first, +1), line)):
        return None
    # wa_one_vector: the first special solution alone for a null space of two dimensions. `line`
    # always has two, so it is caught on every variant
    if not _other_span(line[:1], line):
        return None

    return {"A": A, "R": R, "E": E, "G": G, "U": U, "point": point, "line": line, "left": left,
            "alpha": alpha, "beta": beta, "first_R": first["R"][0], "first_free": [c for c in range(3) if c not in first["pivots"]]}


# ------------------------------------------------------------------ points of space

def _space(rng, kind: str, skew: bool):
    """Three points of space, the reduction of their matrix and its null space, or None. A hinge
    is `skew` when all three coordinates change along its line; otherwise one of them stays put."""
    if kind == "plane":
        pts = [[rng(*XY), rng(*XY), rng(*DEPTH)] for _ in range(3)]
    else:
        base = [rng(*XY), rng(*XY), rng(*DEPTH)]
        step = [rng(-3, 3) for _ in range(3)]
        ts = rng.pick([-2, -1, 0, 1, 2, 3], 3)
        if step.count(0) != (0 if skew else 1) or math.gcd(*step) != 1:
            return None
        pts = [[b + t * s for b, s in zip(base, step)] for t in ts]
        if any(not (XY[0] <= x <= XY[1] and XY[0] <= y <= XY[1] and DEPTH[0] <= z <= DEPTH[1]) for x, y, z in pts):
            return None
    M = [[*q, 1] for q in pts]
    red = _reduce(M)
    # no exchange (the pages of checkpoint 1 have dealt with those), the rank the mode asks for
    if red["exchanges"] or len(red["pivots"]) != (3 if kind == "plane" else 2):
        return None
    if not _light(red["seen"]) or not _light(_flat(red["R"]), MAX_DEN_ANSWER, MAX_ANSWER):
        return None
    basis = _null(red)
    whole = [_whole(v) for v in basis]
    if max(abs(x) for v in whole for x in v) > MAX_ANSWER:
        return None
    if kind == "plane" and whole[0].count(0) > 1:  # not a plane such as z = 3
        return None
    # ---- checkpoint 2, the field `planes`
    # wa_free_column_copied
    if not _other_span(_null(red, +1), basis):
        return None
    # wa_one_vector: caught here too when there are two
    if kind == "hinge" and not _other_span(basis[:1], basis):
        return None
    normal = _cross([b - a for a, b in zip(pts[0], pts[1])], [b - a for a, b in zip(pts[0], pts[2])])
    return {"pts": pts, "M": M, "R": red["R"], "pivots": red["pivots"], "basis": basis, "whole": whole, "normal": normal}


# ------------------------------------------------------------------ disparities of a stereo camera

def _forward(e, b):
    """A right-hand side taken through the row operations on S: (b1, the second entry after step 1,
    what the last row is left with)."""
    f2 = b[1] - e["l21"] * b[0]
    return [Fraction(b[0]), f2, b[2] - e["l31"] * b[0] - e["l32"] * f2]


def _solve(e, f, h):
    """The solution (u, v, h) of the first two rows of the reduced system for a given h."""
    row1, row2 = e["U"][0], e["U"][1]
    v = (f[1] - row2[2] * h) / row2[1]
    return [(f[0] - row1[1] * v - row1[2] * h) / row1[0], v, Fraction(h)]


def _pixels(rng):
    """Three pixels on one line of the image and the elimination of their matrix, or None."""
    x1, y1, ex, ey = rng(*PIXEL), rng(*PIXEL), rng(-3, 3), rng(-3, 3)
    m, n = rng.pick([-3, -2, -1, 1, 2, 3], 2)
    if 0 in (ex, ey) or math.gcd(ex, ey) != 1:
        return None
    pix = [[x1, y1], [x1 + m * ex, y1 + m * ey], [x1 + n * ex, y1 + n * ey]]
    if any(not (PIXEL[0] <= v <= PIXEL[1]) for q in pix for v in q):
        return None
    # the line of the pixels misses (0, 0): pivots in columns 1 and 2, the free unknown is h
    if x1 * pix[1][1] == pix[1][0] * y1:
        return None
    S = [[x, y, 1] for x, y in pix]
    red = _reduce(S)
    if red["pivots"] != [0, 1] or red["exchanges"]:
        return None
    U = red["U"]
    e = {"l21": Fraction(pix[1][0], x1), "l31": Fraction(pix[2][0], x1), "U": U}
    e["l32"] = (pix[2][1] - e["l31"] * y1) / U[1][1]
    if not _light([e["l21"], e["l31"], e["l32"], *_flat(U)]):
        return None
    null = _null(red)[0]          # (.., .., 1)
    line = _whole(null)           # the line through the three pixels
    if max(abs(v) for v in line) > MAX_ANSWER:
        return None
    # wa_direction_along_pixels (checkpoint 4): the step from pixel 1 to pixel 2 with a 0 below it
    if not _other_span([[pix[1][0] - x1, pix[1][1] - y1, 0]], [null]):
        return None
    # pixel 3 = pixel 1 + t (pixel 2 - pixel 1), so (1 - t) row 1 + t row 2 - row 3 = 0
    t = Fraction(n, m)
    # wa_left_null_space (checkpoint 4): those three coefficients, which the transpose of S sends to zero
    if not _other_span([[1 - t, t, -1]], [null]):
        return None
    return {"pix": pix, "S": S, "e": e, "null": null, "line": line, "t": t}


def _third(rng, px):
    """Checkpoint 3 on those pixels: disparities (z1, z2, k) and the solution with h = h0, or None."""
    e, null = px["e"], px["null"]
    z1, z2, h0 = rng(2, 20), rng(2, 20), rng(1, 12)
    if z1 == z2:
        return None
    f = _forward(e, [z1, z2, 0])
    k = -f[2]                     # the last row reads 0 = k - (..)
    if not (0 < k <= MAX_DISPARITY) or not _light([k], 3) or not _light([f[1]]):
        return None
    plane = _solve(e, f, h0)
    if 0 in plane or not _light(plane, 3, MAX_ANSWER):
        return None
    # wa_stale_right_side: k = l31 z1 + l32 z2, with the z2 of the page for the updated one
    if not _apart([e["l31"] * z1 + e["l32"] * z2], [k]):
        return None
    # wa_free_term_sign: the pivot unknowns with + (free column) h where - belongs
    zero = _solve(e, f, 0)
    signed = [zero[0] - null[0] * h0, zero[1] - null[1] * h0, Fraction(h0)]
    if not _light(zero) or not _apart(signed[:2], plane[:2]):
        return None
    # wa_free_unknown_alone: h set to h0 and the other two left as they are for h = 0
    if not _apart(zero[:2], plane[:2]):
        return None
    return {"z": [z1, z2], "h0": h0, "f": f, "k": k, "plane": plane, "zero": zero, "signed": signed}


def _fit(rng, px):
    """Checkpoint 4, the frame that a plane fits: the plane through four samples, or None."""
    e, S, line = px["e"], px["S"], px["line"]
    u2, v2, h4, qx, qy = rng(-6, 6), rng(-6, 6), rng(1, 12), rng(*PIXEL), rng(*PIXEL)
    # in whole numbers first (twice the disparities): every one of the frame is a whole number in range
    twice = [u2 * x + v2 * y + 2 * h4 for x, y in [*px["pix"], (qx, qy)]]
    if 0 in (u2, v2) or any(d % 2 or not 4 <= d <= 2 * MAX_DISPARITY for d in twice) or len(set(twice[:3])) < 3:
        return None
    Q, best = [qx, qy], [Fraction(u2, 2), Fraction(v2, 2), Fraction(h4)]
    if _dot(line, [*Q, 1]) == 0 or Q in px["pix"]:
        return None
    fit, zq = [Fraction(d, 2) for d in twice[:3]], twice[3] // 2
    ff = _forward(e, fit)
    particular = _solve(e, ff, 0)     # the solution with h = 0
    if not _light([ff[1], *particular], MAX_DEN_ANSWER):
        return None
    # wa_one_solution_only: the solution with h = 0, the fourth sample not used
    if not _apart(particular, best):
        return None
    return {"fit": [int(d) for d in fit], "ff": ff, "Q": Q, "zq": int(zq), "best": best, "particular": particular}


def _off(rng, px, g):
    """Checkpoint 4, the frame that no plane fits, or None."""
    e, null, Q, zq = px["e"], px["null"], g["Q"], g["zq"]
    off = [rng(2, 20) for _ in range(3)]
    fo = _forward(e, off)
    gap = fo[2]
    if gap == 0 or len(set(off)) < 3 or not _light([gap], 3, 9) or not _light([fo[1]]):
        return None
    # wa_gap_stale_right_side: the third disparity minus l31 z1 + l32 z2, with z2 as the page gives it
    if not _apart([off[2] - e["l31"] * off[0] - e["l32"] * off[1]], [gap]):
        return None
    # wa_gap_sign: the disparity a plane would need minus the measured one
    if not _apart([-gap], [gap]):
        return None
    # wa_frames_swapped: the gap of the frame that a plane fits (0), and the plane through samples
    # 1, 2 and the fourth pixel with the disparities of the other frame
    by_q = (zq - _dot(_solve(e, fo, 0), [*Q, 1])) / _dot(null, [*Q, 1])
    if not (_apart([0], [gap]) and _apart(_solve(e, fo, by_q), g["best"])):
        return None
    return {"off": off, "fo": fo, "gap": gap}


def _samples(rng, flat: str, seen: set):
    """Three pixels on a line with their disparities for checkpoints 3 and 4, and the keys that keep
    them apart from the variants drawn before, or None."""
    px = _pixels(rng)
    if px is None or ("pixels", tuple(px["line"])) in seen:
        return None

    def first(draw, keys):
        for _ in range(TRIES):
            got = draw()
            if got and _fresh(seen, keys(got)):
                return got
        return None

    c = first(lambda: _third(rng, px), lambda c: [("k", c["k"]), ("disparity plane", tuple(c["plane"]))])
    g = c and first(lambda: _fit(rng, px), lambda g: [("disparity plane", tuple(g["best"])), ("disparity plane", tuple(c["plane"]))])
    o = g and first(lambda: _off(rng, px, g), lambda o: [("gap", o["gap"])])
    if not o or c["z"] in (o["off"][:2], g["fit"][:2]):
        return None
    fit, off = g["fit"], o["off"]
    keys = [("pixels", tuple(px["line"])), ("k", c["k"]), ("gap", o["gap"]),
            ("disparity plane", tuple(c["plane"])), ("disparity plane", tuple(g["best"]))]
    return {**px, **c, **g, **o, "flat": flat, "za": fit if flat == "A" else off, "zb": off if flat == "A" else fit, "keys": keys}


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
    """`2x - \\tfrac{1}{2}y + 3` from (2, -1/2, 3) and ("x", "y", "")."""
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


def _and(names) -> str:
    names = [str(n) for n in names]
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def _show(mode, L, sp, d) -> dict:
    """What the after pages, and the briefs of later checkpoints, show of the answers."""
    A, R = L["A"], L["R"]
    point, whole_point = L["point"], _whole(L["point"])
    names4 = ("a", "b", "c", "d")
    free4 = [c for c in range(4) if c not in sp["pivots"]]
    e, f, S = d["e"], d["f"], d["S"]
    U = e["U"]
    z1, z2 = d["z"]
    off, fo = d["off"], d["fo"]
    needed = off[2] - d["gap"]  # the third disparity a plane would need in the frame that none fits
    return {
        # checkpoint 1
        "R": _texs(R), "E": _texs(L["E"]), "G": _texs(L["G"]),
        "pivot_columns": _and(c + 1 for c in ([0, 1] if mode == "meet" else [0, 2])),
        "dependency": _formula([L["alpha"], L["beta"]], ("l_1", "l_2")),
        # checkpoint 2
        "point": _texs(point), "point_whole": whole_point,
        "point_other": whole_point if whole_point != point else [2 * v for v in whole_point], "point_copied": _texs(_null(_reduce(A), +1)[0]),
        "pixel": _row(point[:2]), "direction": _row(whole_point[:2]),
        "free_R": "w" if mode == "meet" else "y",
        "R_rows": [_formula(r, ("x", "y", "w")) for r in R[:2]],
        "first_R": _texs(L["first_R"]), "line": _texs(L["line"]), "line_whole": [_whole(v) for v in L["line"]],
        "first_free": [("x", "y", "w")[c] for c in L["first_free"]],
        "line_pixel": _row(L["line"][1][:2]), "line_direction": _row(_whole(L["line"][0])[:2]),
        "cross12": _cross(A[0], A[1]), "left": _whole(L["left"]), "left_sum": _formula(_whole(L["left"]), ("l_1", "l_2", "l_3")),
        "RM": _texs(sp["R"]), "M_pivots": _and(c + 1 for c in sp["pivots"]), "M_rank": len(sp["pivots"]),
        "M_free": _and(f"${names4[c]}$" for c in free4), "M_free_count": len(free4),
        "planes": _texs(sp["basis"]), "planes_whole": sp["whole"],
        "plane_eqs": [_formula(v, ("X", "Y", "Z", "")) + " = 0" for v in sp["whole"]],
        "normal": sp["normal"], "normal_zero": sp["normal"] == [0, 0, 0],
        # checkpoint 3
        "l21": _tex(e["l21"]), "l31": _tex(e["l31"]), "l32": _tex(e["l32"]), "U": _texs(U),
        "f2": _tex(f[1]), "k": _tex(d["k"]), "k_work": rf"{_bracket(e['l31'])} \cdot {z1} + {_bracket(e['l32'])} \cdot {_bracket(f[1])}",
        "k_stale": _tex(e["l31"] * z1 + e["l32"] * z2),
        "rows": [_formula(U[0], ("u", "v", "h")), _formula(U[1], ("u", "v", "h"))],
        "plane": _texs(d["plane"]), "zero": _texs(d["zero"]), "signed": _texs(d["signed"]),
        "null": _texs(d["null"]), "pixel_line": d["line"], "pixel_line_eq": _formula(d["line"], ("x", "y", "")) + " = 0",
        "t": _tex(d["t"]), "t_work": rf"{z1} + {_bracket(d['t'])} \cdot ({z2} - {z1})",
        "plane_formula": _formula(d["plane"], ("x", "y", "")),
        "signed_at_1": z1 + 2 * d["h0"], "alone_at_1": z1 + d["h0"],
        # checkpoint 4
        "flat": d["flat"], "other": "B" if d["flat"] == "A" else "A", "fit": d["fit"], "off": off,
        "gap": _tex(d["gap"]), "needed": _tex(needed), "off_f2": _tex(fo[1]), "fit_f2": _tex(d["ff"][1]),
        "gap_stale": _tex(off[2] - e["l31"] * off[0] - e["l32"] * off[1]),
        "particular": _texs(d["particular"]), "best": _texs(d["best"]), "step": _tex(d["best"][2]),
        "best_formula": _formula(d["best"], ("x", "y", "")),
        "particular_formula": _formula(d["particular"], ("x", "y", "")),
        "particular_at_q": _tex(_dot(d["particular"], [*d["Q"], 1])), "null_at_q": _tex(_dot(d["null"], [*d["Q"], 1])),
        "null_at_q_factor": _bracket(_dot(d["null"], [*d["Q"], 1])), "step_n": "n" if d["best"][2] == 1 else rf"{_bracket(d['best'][2])}\,n",
        "line_formula": _formula(d["line"], ("x", "y", "")), "pixel_step": [S[1][0] - S[0][0], S[1][1] - S[0][1], 0],
    }


# ------------------------------------------------------------------ drawing the thirty together

def _fresh(seen: set, keys) -> bool:
    return len(set(keys)) == len(keys) and not any(k in seen for k in keys)


def _draw(rng, index: int, seen: set) -> dict:
    mode = "parallel" if index % 3 == 2 else "meet"
    space = "hinge" if (index // 3) % 2 else "plane"
    flat = "A" if index % 2 == 0 else "B"
    swap = index in SWAPS
    while True:
        L = _lines(rng, mode, swap)
        if L is None or not _fresh(seen, [("point", tuple(L["point"])), ("first", tuple(_whole([Fraction(v) for v in L["A"][0]])))]):
            continue
        break
    while True:
        sp = _space(rng, space, skew=(index // 6) % 2 == 0)
        if sp is None or not _fresh(seen, [("space", tuple(tuple(v) for v in sp["whole"]))]):
            continue
        break
    d = None
    while d is None:
        d = _samples(rng, flat, seen)
    seen.update([("point", tuple(L["point"])), ("first", tuple(_whole([Fraction(v) for v in L["A"][0]]))),
                 ("space", tuple(tuple(v) for v in sp["whole"])), *d["keys"]])
    A = L["A"]
    return {
        "mode": mode, "swap": swap, "A": A, "eqs": [_formula(r, ("x", "y", "")) + " = 0" for r in A],
        "space": space, "pts": sp["pts"], "M": sp["M"],
        "pix": d["pix"], "S": d["S"], "dis": d["z"], "h0": d["h0"],
        "da": d["za"], "db": d["zb"], "Q": d["Q"], "dq": d["zq"],
        "show": _show(mode, L, sp, d),
    }


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = _Dice(SEED), set()
        _ALL = [_draw(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
