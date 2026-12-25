"""Variants of how-much-an-error-grows (F-011).

One variant holds three independent pieces, one per checkpoint.

Two cameras with different zooms, seen from above (checkpoint 1). `A` (2x2, whole entries) has one
camera per row; `X0` is the point, `b` = A X0 its exact readings (whole numbers), and `db` the
error of the readings that came, with one or two decimals.

    checkpoint 1   the change of the point A^-1 db, the relative errors of the readings and of
                   the point, the condition number of A, and that of A^T A

    The readings lie along u_1 and the error along u_2 (only the page after says so): the
    second relative error over the first is exactly kappa. By index % 2 the sign of det A (negative first); the pairs of singular values
    (FAMILIES) in turn, in an order shuffled once; when a family has no matrix left with that
    sign, the next one in that order.

Three cameras of zoom 1 (checkpoint 2). `R` holds their rows as [numerator, numerator, denominator]:
unit vectors from 3-4-5, 5-12-13, 8-15-17 and the axes. Cameras 1 and 2 are the wide pair, cameras
1 and 3 the narrow pair. `eps` is what camera 3 reads too much.

    checkpoint 2   kappa of the wide pair, kappa of the narrow pair, and how far the point of the
                   narrow pair moves: eps / |det|

    By index % 6 (AXIS) camera 2 or camera 3 looks along an axis of the scene, or none does.

Three edge points of an image (checkpoint 3). `xs` counts pixels to the right, `ys` pixels
down. The mean of the x is a whole number, and no point stands on it.

    checkpoint 3   kappa of the matrix with the rows (x_i, 1), kappa after centring, and the three
                   normalised numbers (x_i - mean) / s, with s chosen so that kappa is 1

How the numbers stay exact. Checkpoint 1: whole matrices with whole singular values, so the unit
singular vectors are whole vectors V1, V2, U1, U2 over one root; X0 = m V1 and the change of the
point is s V2 with s a multiple of 1/20, so everything shown and asked is a decimal, and the two
relative errors are fractions without a root. Checkpoint 2: for unit rows A A^T = [[1, c], [c, 1]]
with c a fraction, and (1 + |c|) / (1 - |c|) is the square of a fraction for vectors from
Pythagorean triples; eps is a number of hundredths picked so that the move has at most three
decimals. Checkpoint 3: A^T A = [[sum x^2, sum x], [sum x, 3]] is whole; after centring it is
diag(sum d^2, 3). The raw condition number is no round number: kappa + 1 / kappa is exactly
trace / sqrt(det), and kappa is above 2000, so trace / sqrt(det) is kappa to seven digits, far
inside the form's tolerance (1e-4, relative): no tolerance of its own is needed.

What is rejected, with the wrong answer it keeps out (`_apart` asks for a gap of GAP, relative for
numbers above 1):

checkpoint 1
- wa_ratio_of_eigenvalues: the sizes of the eigenvalues of A do not have the ratio kappa;
- wa_ratio_of_column_lengths, wa_ratio_of_zooms: neither the columns nor the rows have lengths in
  the ratio kappa (the rows never have the same length: the zooms differ);
- wa_one_over_det: 1 / |det A| is below 1, kappa is above 1; wa_eigenvalues_not_rooted,
  wa_kappa_not_squared: kappa is at least MIN_KAPPA;
- wa_absolute_errors, wa_lengths_not_rooted: the relative error of the readings is between MIN_REL
  and MAX_REL, so its square is less by GAP at least, and the error itself is more by GAP at least
  (the readings are longer than 4, since sigma_1 is at least 4);
- wa_error_through_A: A db is not A^-1 db; wa_new_point, wa_old_minus_new: the point is not the
  origin and the change is not zero.

checkpoint 2
- wa_ratio_of_eigenvalues: for neither pair; no pair makes a symmetric matrix;
- wa_one_over_det: 1 / |det| is not kappa (no pair is at a right angle), for both pairs;
- wa_ratio_of_column_lengths: the columns of neither matrix have lengths in the ratio kappa (a pair
  of rows that mirror each other in an axis would: its columns stand at a right angle);
- wa_move_smallest_sigma, wa_move_times_kappa, wa_move_unchanged, wa_move_of_the_wide_pair: eps /
  sigma_2, eps kappa, eps and eps / |det of the wide pair| are not eps / |det of the narrow pair|.

checkpoint 3
- wa_ratio_of_column_lengths: sqrt(sum x^2 / 3) is about the mean of the x, far from kappa;
- wa_centred_on_the_middle: the middle x is not the mean, so centring there leaves another kappa and
  other numbers;
- wa_scaled_not_centred, wa_unit_column, wa_sample_deviation, wa_mean_distance: x / rms(x), d / |d|,
  d / sqrt(sum d^2 / 2) and d / (sum |d| / 3) are not d / sqrt(sum d^2 / 3).

What shapes the data besides:

- 1: at most one entry of A is 0, A is not symmetric, neither its rows nor its columns are at a
  right angle, the two lines of sight cross at MIN_ANGLE at least. No matrix is the example of the
  concept `svd`, [[2, -1], [2, 2]], a mirror or a sign flip of it (entries of the sizes 1, 2, 2, 2),
  none is a multiple of a smaller matrix, and none is a warp of turn-stretch-turn or the transpose
  of one (TAKEN: its A and B of 2026-12-25; the families of whole singular values are small, and
  three of them would be empty if a swap of the rows or a change of their signs were kept out too).
  The point is a whole point within MAX_POINT, no reading is 0, the error is between MIN_REL and
  MAX_REL of the readings, the change at most MAX_MOVE of the point, and both cameras err; an error
  with one decimal is taken before one with two.
- 2: cameras 1 and 3 stand on the same side (their rows have a positive dot product), and their
  lines of sight cross at NARROW; those of cameras 1 and 2 at WIDE, at least WIDER times the narrow
  angle. The move is between MIN_MOVE and MAX_MOVE_2, and one narrow angle comes with one error
  MOVE_TIMES times at most.
- 3: the mean of the x is between 300 and 900 and no multiple of 10; the offsets from it are one of
  OFFSETS in some order (whole, different, without a common factor, none 0: the normalised numbers
  differ from variant to variant). The rows are whole and not on one line; the fitted line, and the
  line fitted after the point furthest from the mean is read one pixel lower, stay inside the image
  (`_image`: about 1.2 times as wide as the mean of the x, and 120 pixels higher than the lowest
  point), and part visibly at x = 0 (the page after draws both).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the cameras of checkpoint 1 (up to the order of the cameras and the
side a camera reads towards) or the sizes of its entries in place (no matrix is another one
mirrored), the lines of sight of the narrow pair with those of the wide pair, or the offsets of
checkpoint 3 together with their order. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. It holds givens only; what the after pages show is worked out in figures.py (`show`).
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225
GAP = 0.02                      # two hundred times the form's tolerance

# ---- checkpoint 1
FAMILIES = ((4, 1), (6, 4), (7, 2), (7, 3), (8, 2), (8, 3), (8, 5), (9, 4), (10, 3), (10, 5), (6, 1))
MIN_KAPPA = 1.5
MIN_ANGLE = 22.0                # degrees, between the two lines of sight
MAX_POINT = 5
MAX_READING = 30
MIN_REL, MAX_REL = Fraction(1, 30), Fraction(7, 100)
MAX_MOVE = Fraction(7, 20)      # of the point
STEPS = [Fraction(k, 20) for k in (1, 2, 3, 4, 5, 6, 8, 10)]
# the warps of turn-stretch-turn (see the docstring)
TAKEN = {((-7, -2), (2, 4)), ((-7, 2), (-2, 4)), ((-7, 4), (-4, 1)), ((-6, -4), (1, -6)), ((-6, -3), (2, -6)),
         ((-6, -3), (3, 6)), ((-6, -2), (2, 3)), ((-6, 1), (-4, -6)), ((-6, 2), (-2, 3)), ((-5, -2), (2, 2)),
         ((-5, 1), (-1, 5)), ((-5, 3), (-3, -3)), ((-5, 4), (-4, -1)), ((-4, -1), (1, 4)), ((-4, 2), (-2, 4)),
         ((-3, -7), (-1, 3)), ((-3, -6), (-2, 3)), ((-3, -6), (6, -2)), ((-3, 6), (-6, -2)), ((-3, 6), (2, 3)),
         ((-2, -7), (-4, -2)), ((-2, -6), (3, 2)), ((-2, -5), (2, 2)), ((-2, -3), (-6, -2)), ((-2, 2), (5, -2)),
         ((-2, 4), (-7, 2)), ((-1, 4), (-4, 1)), ((-1, 4), (-4, 7)), ((1, -2), (2, -1)), ((1, 4), (-4, -7)),
         ((1, 4), (-4, 5)), ((1, 6), (-6, 4)), ((2, -5), (5, -2)), ((2, -4), (-7, 2)), ((2, -3), (3, 6)),
         ((2, -2), (-5, 2)), ((2, -2), (2, -5)), ((2, 3), (-3, 6)), ((2, 5), (-2, -2)), ((2, 6), (3, 2)),
         ((3, -5), (-3, -3)), ((3, -5), (3, 3)), ((3, -5), (5, -3)), ((3, -4), (4, -3)), ((3, -2), (2, -6)),
         ((3, -1), (-7, -3)), ((3, 1), (-7, 3)), ((3, 2), (6, -3)), ((3, 3), (5, -3)), ((4, -7), (-1, 4)),
         ((4, -1), (7, -4)), ((4, 1), (-7, -4)), ((4, 1), (5, -4)), ((4, 5), (-1, 4)), ((5, 2), (-2, -5)),
         ((6, -3), (3, 2)), ((6, 1), (4, -6)), ((6, 2), (3, -6)), ((6, 3), (2, -6)), ((6, 4), (-1, 6))}

# ---- checkpoint 2
TRIPLES = ((3, 4, 5), (5, 12, 13), (8, 15, 17))
WIDE = (35.0, 80.0)             # degrees, between the lines of sight of cameras 1 and 2
NARROW = (8.0, 29.0)            # and of cameras 1 and 3
WIDER = 2.2
AXIS = (0, 2, 0, 2, 3, 0)     # by the index: the camera that looks along an axis of the scene, 0 for none
MIN_MOVE, MAX_MOVE_2 = 0.15, 1.8
MOVE_TIMES = 5

# ---- checkpoint 3
OFFSETS = ((-2, -1, 3), (-3, 1, 2), (-3, -1, 4), (-4, 1, 3), (-3, -2, 5), (-5, 2, 3), (-4, -1, 5), (-5, 1, 4),
           (-5, -1, 6), (-6, 1, 5))
MEAN = (300, 900)
MAX_SLOPE = 0.6
EDGE = 30                       # pixels that the drawn lines keep from the top and the bottom of the image


class _Dice:
    """Whole numbers from one seeded stream."""

    def __init__(self, seed: int):
        self.source = np.random.default_rng(seed)

    def __call__(self, low: int, high: int) -> int:
        return int(self.source.integers(low, high + 1))

    def pick(self, items):
        items = list(items)
        return items[self(0, len(items) - 1)]

    def shuffled(self, items):
        items = list(items)
        order = [int(k) for k in self.source.permutation(len(items))]
        return [items[k] for k in order]


def _whole_root(n: int):
    r = math.isqrt(n) if n >= 0 else 0
    return r if r * r == n else None


def _primitive(v):
    g = math.gcd(*v)
    return [x // g for x in v]


def _apart(u, v) -> bool:
    """Two numbers, or two vectors in one entry at least, differ by more than GAP (relative above 1)."""
    u, v = (list(u), list(v)) if isinstance(u, (list, tuple)) else ([u], [v])
    return any(abs(float(a) - float(b)) > GAP * max(1.0, abs(float(b))) for a, b in zip(u, v))


def _lines_of(M):
    """The rows of a matrix up to their order and their signs: what `seen` keeps."""
    def one(r):
        first = next(x for x in r if x)
        return tuple(x if first > 0 else -x for x in r)
    return tuple(sorted(one(r) for r in M))


# ---------------------------------------------------------------- 1: two cameras with different zooms

def _eigen_ratio(a, b, c, d) -> float:
    """The larger size of an eigenvalue of [[a, b], [c, d]] over the smaller (1 when they are not real)."""
    trace, det = a + d, a * d - b * c
    disc = trace * trace - 4 * det
    if disc < 0:
        return 1.0
    sizes = sorted((abs((trace + math.sqrt(disc)) / 2), abs((trace - math.sqrt(disc)) / 2)))
    return sizes[1] / sizes[0] if sizes[0] else math.inf


def _two_cameras(a, b, c, d):
    """What is needed of A = [[a, b], [c, d]], or None when a rule of the docstring rejects it."""
    if [a, b, c, d].count(0) > 1 or b == c:
        return None
    if a * b + c * d == 0 or a * c + b * d == 0:
        return None
    det = a * d - b * c
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d       # A^T A
    r1, r2 = a * a + b * b, c * c + d * d                            # the squared zooms
    trace = g11 + g22
    root = _whole_root(trace * trace - 4 * det * det)
    if det == 0 or root is None or r1 == r2:
        return None
    s1, s2 = _whole_root((trace + root) // 2), _whole_root((trace - root) // 2)
    if not s1 or not s2 or (s1, s2) not in FAMILIES:
        return None
    kappa = s1 / s2
    sizes = sorted(map(abs, (a, b, c, d)))
    g = math.gcd(*sizes)
    if g > 1 or sizes == [1, 2, 2, 2]:                               # no multiple of a smaller matrix; not the
        return None                                                  # family of the concept `svd`
    if ((a, b), (c, d)) in TAKEN or ((a, c), (b, d)) in TAKEN:       # a warp of turn-stretch-turn
        return None
    if math.degrees(math.asin(abs(det) / math.sqrt(r1 * r2))) < MIN_ANGLE:
        return None
    if not _apart(_eigen_ratio(a, b, c, d), kappa):
        return None
    if not _apart(math.sqrt(max(g11, g22) / min(g11, g22)), kappa) or not _apart(math.sqrt(max(r1, r2) / min(r1, r2)), kappa):
        return None
    v1 = _primitive([g12, s1 * s1 - g11])                            # (A^T A - s1^2 I) v = 0
    v2 = [-v1[1], v1[0]]
    return {"A": [[a, b], [c, d]], "det": det, "sigma": (s1, s2), "v1": v1, "v2": v2}


def _camera_pool() -> dict:
    pool = {}
    for entries in itertools.product(range(-9, 10), repeat=4):
        w = _two_cameras(*entries)
        if w:
            pool.setdefault((w["sigma"], w["det"] > 0), []).append(w)
    return pool


def _error_case(dice, w):
    """A point along v_1 and a change of it along v_2, or None: the readings then lie along u_1 and
    their error along u_2."""
    A, v1, v2 = w["A"], w["v1"], w["v2"]
    fits = []
    for m, sign_m in itertools.product((1, 2, 3), (1, -1)):
        X = [sign_m * m * x for x in v1]
        b = [A[i][0] * X[0] + A[i][1] * X[1] for i in range(2)]
        if max(map(abs, X)) > MAX_POINT or max(map(abs, b)) > MAX_READING or 0 in b:
            continue
        for s, sign_s in itertools.product(STEPS, (1, -1)):
            dX = [sign_s * s * x for x in v2]
            db = [A[i][0] * dX[0] + A[i][1] * dX[1] for i in range(2)]
            bb, dd = sum(x * x for x in b), sum(x * x for x in db)
            rel_b2, rel_x2 = dd / bb, Fraction(s * s) / (m * m)
            if not MIN_REL ** 2 <= rel_b2 <= MAX_REL ** 2 or rel_x2 > MAX_MOVE ** 2:
                continue
            if 0 in db or max(abs(x) for x in db) > 2 or any(Fraction(x * 100).denominator != 1 for x in db):
                continue
            through = [A[i][0] * db[0] + A[i][1] * db[1] for i in range(2)]           # wa_error_through_A
            new = [x + e for x, e in zip(X, dX)]                                      # wa_new_point
            if not (_apart(through, dX) and _apart(new, dX) and _apart([-x for x in dX], dX)):
                continue
            fits.append((X, b, db))
    if not fits:
        return None
    # errors with one decimal before those with two
    plain = [f for f in fits if all(Fraction(x * 10).denominator == 1 for x in f[2])]
    X, b, db = dice.pick(plain or fits)
    return {"A": A, "X0": X, "b": b, "db": [float(x) for x in db]}


def _first(dice, pool, seen, families, positive: bool) -> dict:
    """Two cameras with the first pair of singular values in `families` that still has a matrix with
    this sign of the determinant (the small families run out)."""
    for family in families:
        for w in dice.shuffled(pool.get((family, positive), [])):
            sizes = tuple(abs(x) for r in w["A"] for x in r)
            if ("two", _lines_of(w["A"])) in seen or ("sizes", sizes) in seen:
                continue
            case = _error_case(dice, w)
            if case:
                seen.update({("two", _lines_of(w["A"])), ("sizes", sizes)})
                return case
    raise RuntimeError("no cameras left")


# ---------------------------------------------------------------- 2: three cameras of zoom 1

def _unit_rows():
    """Unit vectors as (numerator, numerator, denominator): the axes, and the triples turned and mirrored."""
    axes = [(1, 0, 1), (0, 1, 1), (-1, 0, 1), (0, -1, 1)]
    slanted = []
    for p, q, r in TRIPLES:
        for x, y in ((p, q), (q, p)):
            slanted += [(x, y, r), (-x, y, r), (x, -y, r), (-x, -y, r)]
    return axes, slanted


def _pair(r, s):
    """Two unit rows: their dot product c, the determinant, kappa (a fraction), and the angle between
    their lines of sight in degrees."""
    c = Fraction(r[0] * s[0] + r[1] * s[1], r[2] * s[2])
    det = Fraction(r[0] * s[1] - r[1] * s[0], r[2] * s[2])
    if abs(c) == 1:
        return None
    square = (1 + abs(c)) / (1 - abs(c))
    top, bottom = _whole_root(square.numerator), _whole_root(square.denominator)
    assert top and bottom, (r, s)                                     # always, for Pythagorean triples
    return {"c": c, "det": det, "kappa": Fraction(top, bottom), "angle": math.degrees(math.acos(abs(float(c))))}


def _pair_ok(r, s, pair) -> bool:
    """The rules that keep the wrong ways to a condition number out, for the matrix with the rows r, s."""
    kappa = float(pair["kappa"])
    M = [[r[0] / r[2], r[1] / r[2]], [s[0] / s[2], s[1] / s[2]]]
    if M[0][1] == M[1][0]:                                            # symmetric: sigma = |lambda|
        return False
    if not _apart(_eigen_ratio(M[0][0], M[0][1], M[1][0], M[1][1]), kappa):
        return False
    if not _apart(1 / abs(float(pair["det"])), kappa):
        return False
    cols = sorted((math.hypot(M[0][0], M[1][0]), math.hypot(M[0][1], M[1][1])))
    return cols[0] > 0 and _apart(cols[1] / cols[0], kappa)


def _three_units(dice, seen, axis: int) -> dict:
    """`axis` is the camera that looks along an axis of the scene, 2 or 3, or 0 for none."""
    axes, slanted = _unit_rows()
    for _ in range(40000):
        r1 = dice.pick(slanted)
        r2 = dice.pick(axes if axis == 2 else slanted)
        r3 = dice.pick(axes if axis == 3 else slanted)
        wide, narrow = _pair(r1, r2), _pair(r1, r3)
        if not wide or not narrow or narrow["c"] <= 0:
            continue
        if not (WIDE[0] <= wide["angle"] <= WIDE[1] and NARROW[0] <= narrow["angle"] <= NARROW[1]):
            continue
        if wide["angle"] < WIDER * narrow["angle"] or not (_pair_ok(r1, r2, wide) and _pair_ok(r1, r3, narrow)):
            continue
        key = ("units", _lines_of([r1, r3]), _lines_of([r2]))
        if key in seen or ("narrow", r1, r3) in seen:
            continue
        sin_n, sin_w = abs(narrow["det"]), abs(wide["det"])
        fits = []
        for hundredths in range(5, 31):
            eps = Fraction(hundredths, 100)
            move = eps / sin_n
            if Fraction(move * 1000).denominator != 1 or not MIN_MOVE <= float(move) <= MAX_MOVE_2:
                continue
            if ("move", narrow["kappa"], eps, MOVE_TIMES) in seen:      # this narrow angle with this error:
                continue                                              # MOVE_TIMES times at most
            s2 = math.sqrt(1 - abs(float(narrow["c"])))
            others = [float(eps) / s2, float(eps * narrow["kappa"]), float(eps), float(eps / sin_w)]
            if all(_apart(o, float(move)) for o in others):
                fits.append(eps)
        if not fits:
            continue
        eps = dice.pick(fits)
        times = 1 + sum(1 for k in seen if k[:3] == ("move", narrow["kappa"], eps))
        seen.update({key, ("narrow", r1, r3), ("move", narrow["kappa"], eps, times)})
        return {"R": [list(r1), list(r2), list(r3)], "eps": float(eps)}
    raise RuntimeError("no three cameras of zoom 1 left")


# ---------------------------------------------------------------- 3: three edge points

def _fit(xs, ys):
    """The least-squares line y = m x + q through three points: m, and q at column 0."""
    n = len(xs)
    mean_x, mean_y = Fraction(sum(xs), n), Fraction(sum(ys), n)
    m = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / sum((x - mean_x) ** 2 for x in xs)
    return m, mean_y - m * mean_x


def _image(xs, ys):
    """The width and the height of the image that figures.py draws around the points (the same rule there)."""
    mean = sum(xs) // 3
    return 20 * math.ceil((1.2 * mean + 40) / 20), max(ys) + 120


def _edge_points(dice, seen) -> dict:
    for _ in range(20000):
        d = dice.pick(OFFSETS)
        d = dice.pick(sorted(set(itertools.permutations(d))))
        if ("edge", d) in seen:
            continue
        mean = dice(*MEAN)
        if mean % 10 == 0:
            continue
        xs = [mean + x for x in d]
        slope = dice.pick((-1, 1)) * dice.pick((Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5)))
        middle = dice(150, int(0.6 * mean))
        ys = [middle + round(float(slope * x)) + dice(-1, 1) for x in d]
        if len(set(ys)) < 2 or (xs[1] - xs[0]) * (ys[2] - ys[0]) == (xs[2] - xs[0]) * (ys[1] - ys[0]):
            continue
        # the fitted line, and the one fitted after the point furthest from the mean is read one pixel lower
        k = max(range(3), key=lambda i: abs(d[i]))
        moved = [y + (1 if i == k else 0) for i, y in enumerate(ys)]
        lines = [_fit(xs, ys), _fit(xs, moved)]
        width, height = _image(xs, ys)
        if any(abs(m) > MAX_SLOPE or not all(EDGE <= q + m * x <= height - EDGE for x in (0, width)) for m, q in lines):
            continue
        if abs(lines[0][1] - lines[1][1]) * 330 / width < 14:          # the two lines part visibly at column 0
            continue
        # the wrong answers of the docstring
        dd = sum(x * x for x in d)
        trace, det = sum(x * x for x in xs) + 3, 3 * dd
        kappa = trace / math.sqrt(det)
        middle_x = sorted(xs)[1]
        e = [x - middle_x for x in xs]
        t2, d2 = sum(x * x for x in e) + 3, 3 * sum(x * x for x in e) - sum(e) ** 2
        l1 = (t2 + math.sqrt(t2 * t2 - 4 * d2)) / 2
        centred = math.sqrt(dd / 3)
        if kappa < 2000 or not _apart(math.sqrt(sum(x * x for x in xs) / 3), kappa) or not _apart(l1 / math.sqrt(d2), centred):
            continue
        right = [x / centred for x in d]
        rms = math.sqrt(sum(x * x for x in xs) / 3)
        slips = [[x / rms for x in xs], [x / math.sqrt(dd) for x in d], [x / math.sqrt(dd / 2) for x in d],
                 [x / (sum(map(abs, d)) / 3) for x in d]]
        if not all(_apart(s, right) for s in slips):
            continue
        seen.add(("edge", d))
        return {"xs": xs, "ys": ys}
    raise RuntimeError("no edge points left")


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        dice, seen, _ALL = _Dice(SEED), set(), []
        pool = _camera_pool()
        order = dice.shuffled(FAMILIES)
        for i in range(COUNT):
            turn = i % len(order)
            _ALL.append({**_first(dice, pool, seen, order[turn:] + order[:turn], i % 2 == 1),
                         **_three_units(dice, seen, AXIS[i % len(AXIS)]), **_edge_points(dice, seen)})
    return _ALL[index]
