"""Variants of lines-that-almost-meet (F-011).

Three independent parts, each a set of givens:

1. `pts` (checkpoint 1): four edge points of one lane marking, whole pixels, listed along the
   marking. The learner gives the line with the smallest sum of squared distances at a right angle,
   as (a, b, c) with a^2 + b^2 = 1, and the smallest and the largest sum over all lines through the
   centroid.
2. `A` (checkpoints 2 and 3): four lines (a, b, c) that almost meet, as the rows of a 4x3 matrix of
   whole numbers. The learner gives A^T A, the pixel of the unit vector p with the smallest |A p|,
   and the four numbers of A p for it; then, in checkpoint 3, the pixel of ordinary least squares with the last entry
   fixed to 1.
3. `B` (checkpoint 3): four nearly parallel lines, a 4x3 matrix of whole numbers. The learner gives
   the unit vector p with the smallest |B p|, whose last entry is 0: a point at infinity. The page
   gives B^T B and its smallest eigenvalue, so the entries of B may be larger than those of A (a
   and b up to 12, c up to 24): the lines are within about 6 degrees of their shared direction,
   pass 0.8 apart or more, and no two of them cross inside the picture: three pairs of them cross on
   one side of it and three on the other, so the lines do not run together towards one side.

What varies, besides every number:

- `pts`, by index % 2, the way the marking leans (even: down to the right, odd: up to the right);
  by (index // 2) % 2, whether it runs more across the image than down it (even) or is steep (odd).
  The last two variants run along the diagonals. The whole normal of the best line is, in the order
  of the variants, a mirror or turn of (1, 2), (1, 3), (2, 3), (3, 4), (1, 4), then (1, 2), (1, 3)
  again, and (1, 1): four variants (12 to 15) have a rational unit normal, such as (3, 4) / 5.
- `A`, by index % 4, the quarter of the image where the lines almost meet (x > 0 and y > 0, then
  x < 0 and y > 0, x > 0 and y < 0, x < 0 and y < 0). The smallest eigenvalue of A^T A is 2 (13
  variants), 3 (8), 4 (3), 5 (2), 6 (3) or 7 (1), so |A p| is a whole number in 3 variants and a
  square root in the others. The numbers of A p are whole numbers over the length of w.
- `B`, by index % 2, the way the lines lean (even: down to the right). Their shared direction is a
  mirror or turn of (2, 1) in 14 variants, of (3, 2) in 14 and of (3, 1) in 2. The mean of the four
  lines misses it by a little on every variant (wa_mean_direction): no picture gives the answer.

How the numbers stay exact. D^T D of the centred points has two whole eigenvalues, the smaller of
them at least 2, and whole eigenvectors: the unit normal is a whole vector over one square root
(sqrt 2, 5, 10, 13, 17) or over 5, and the sum of the squared distances is a whole number. A^T A
has a whole smallest eigenvalue, which the page gives, with a whole eigenvector w: A w = g and
A^T g = lambda w hold in whole numbers, so the pixel is a pair of fractions and |A p| the root of a
whole number. The same holds for B, with a w that ends in 0. The pixel of the shortcut is a pair of
fractions with denominators of at most MAX_DEN.

Such sets are rare, so they are not drawn at random each time this file is read: POINTS, LINES and
FAR hold what a search found once (whole rows r_i with small r_i . w = g_i and sum g_i r_i =
lambda w; whole points with sum d_i = 0 on a whole frame t, n with sum (d_i . t)(d_i . n) = 0), and
`_points`, `_lines` and `_far` check every rule on every entry each time. An entry that breaks a
rule raises Rejected with the name of the rule; nothing is replaced silently. The rule that keeps
each wrong answer of a checkpoint from passing is written next to its name. This file reads neither
ref.py nor wrong/: the variants do not move when a wrong answer is added later. It holds givens only;
what the pages show besides them is worked out in figures.py (`show`).

The 30 variants differ in substance (`_draw_all`). No two share the best line of their points, the
centroid, or the offsets of the points from the centroid up to mirror images. No two share the pixel
where their lines almost meet, or their four lines up to mirror images. No two share their nearly
parallel lines up to mirror images.

Numbers that pages show stay out. The typing examples over sqrt(31) are no variant's: 31 is neither a
sum of two whole squares nor of three, so no line and no unit vector here has the length sqrt(31).
`9/7` is no pixel of any variant (TYPED). The line of the distance example in checkpoint 1 has the normal (5, 12) / 13. The
symmetric matrices that the concepts `svd`, `spectral-theorem`, `principal-direction` and
`quadratic-forms` work by hand (TAKEN) are no variant's D^T D. `rng` is not used.
"""

import math
from fractions import Fraction

import numpy as np

COUNT = 30
GAP = 0.05          # a wrong number misses the right one by more than this (the form's tolerance is 1e-4)
FAR_GAP = 0.004     # ... or than this, for the mean direction of lines that are all nearly parallel
NEAR_GAP = 0.02     # ... or than this, for another fit of the same data, which lies close to the right one by nature

PIXEL = (1, 22)     # x and y of an edge point
ROOTS = (2, 5, 10, 13, 17, 25)  # a^2 + b^2 of the whole normal of a line or direction
RATIO = 10          # the eigenvalue of the answer is at least this many times smaller than the next one
MAX_OFF = 1.6       # an edge point is at most this far from the best line, in pixels
MIN_STEP = 1.2      # neighbouring edge points are at least this far apart along the line
ENTRY = 9           # largest size of an entry of a line
MAX_GRAM = 200      # largest size of an entry of A^T A, which the learner computes
FAR_ENTRY = (12, 24)  # largest size of a and b, and of c, of a nearly parallel line
MAX_GRAM_FAR = 1250  # largest size of an entry of B^T B, which the page gives
MAX_DEN = 40        # largest denominator of the pixel that the shortcut returns
MIN_ANGLE = 0.3     # the sine of the angle between two of the four lines that almost meet: at least this
CROSSINGS = 1.6     # the six crossings of the four lines lie within this distance of the answer
MIN_SHIFT = 0.08    # the shortcut's pixel is at least this far from the answer: the two can be told apart in a picture
NEAR_PARALLEL = 0.11  # the sine of the angle between a nearly parallel line and the shared direction: at most this
LANE = (0.8, 3.3)   # nearly parallel lines pass at least 0.8 apart and at most 3.3 from the pixel (0, 0)
PICTURE = 7.5       # no two nearly parallel lines cross where a picture from -7 to 7 would show it
TYPED = Fraction(9, 7)  # the fraction that the pages show as an example of how to type one
TAKEN = ((8, 2, 5), (7, 2, 4), (5, 2, 2), (8, 6, 17))  # symmetric matrices that the concepts work by hand (a, |b|, d)


# four edge points per variant (checkpoint 1)
POINTS = [
    [[4, 4], [10, 8], [17, 12], [21, 12]], [[3, 15], [3, 12], [11, 9], [15, 8]],
    [[7, 1], [12, 9], [15, 13], [14, 17]], [[4, 19], [6, 18], [8, 15], [10, 8]],
    [[3, 6], [6, 5], [19, 9], [20, 12]], [[3, 15], [10, 16], [13, 15], [18, 10]],
    [[4, 3], [7, 8], [7, 15], [10, 18]], [[14, 19], [13, 16], [15, 9], [18, 8]],
    [[3, 4], [12, 8], [13, 12], [16, 12]], [[5, 14], [8, 10], [13, 10], [22, 2]],
    [[6, 6], [9, 8], [15, 20], [18, 22]], [[1, 22], [2, 18], [12, 6], [13, 2]],
    [[2, 4], [2, 8], [16, 18], [20, 18]], [[2, 17], [2, 13], [8, 9], [12, 9]],
    [[5, 1], [10, 10], [12, 10], [13, 11]], [[1, 21], [3, 21], [14, 6], [14, 4]],
    [[3, 3], [4, 6], [12, 8], [17, 7]], [[4, 13], [6, 15], [20, 11], [22, 9]],
    [[13, 2], [15, 4], [17, 10], [15, 12]], [[8, 16], [9, 13], [8, 10], [11, 5]],
    [[3, 9], [7, 10], [19, 15], [19, 18]], [[5, 16], [13, 14], [17, 9], [21, 9]],
    [[7, 2], [7, 6], [9, 9], [13, 15]], [[6, 16], [10, 14], [10, 12], [14, 2]],
    [[5, 10], [9, 8], [18, 11], [20, 15]], [[3, 16], [6, 17], [10, 15], [17, 12]],
    [[11, 1], [16, 10], [17, 15], [16, 18]], [[4, 19], [7, 16], [7, 14], [10, 3]],
    [[5, 11], [9, 11], [13, 15], [13, 19]], [[3, 15], [9, 12], [14, 3], [18, 2]],
]

# four lines that almost meet per variant, the rows of A (checkpoints 2 and 3)
LINES = [
    [[3, -2, 1], [8, 3, -3], [1, 2, -3], [4, -1, -1]], [[1, -3, 1], [6, -2, 5], [3, 1, -2], [2, 6, -5]],
    [[7, 4, -5], [6, 1, -5], [1, 3, 6], [5, -2, -8]], [[5, 1, 8], [9, -5, 4], [2, 5, 3], [2, -3, 1]],
    [[1, -3, 2], [2, 4, -9], [7, -1, -2], [3, -4, 2]], [[1, 4, -6], [6, 7, -3], [4, -1, 3], [9, 2, 4]],
    [[5, 9, -4], [7, 3, -4], [1, -9, -6], [3, -5, -3]], [[3, -4, -2], [6, -1, 6], [7, -4, 6], [2, 3, 4]],
    [[6, -4, 3], [7, -2, -1], [4, -6, 3], [1, 2, -3]], [[1, -6, 2], [2, 4, -1], [3, -2, 4], [4, 1, 6]],
    [[2, -1, -1], [1, 6, 1], [3, 2, -3], [2, 3, -3]], [[4, 4, 3], [3, -3, -1], [5, 2, 4], [5, -1, -1]],
    [[1, 2, -3], [3, -4, 8], [4, 3, -5], [6, -3, 2]], [[5, 5, -3], [1, -3, 2], [7, -1, 1], [5, -3, 6]],
    [[3, -2, -2], [2, 4, 3], [4, 1, -1], [4, 3, -1]], [[2, -1, 3], [4, 3, 5], [1, 2, 3], [2, -6, -3]],
    [[5, 1, -1], [1, -5, 5], [7, -5, 1], [1, 3, -1]], [[3, 4, -4], [1, -2, 4], [5, -1, 3], [5, 3, 1]],
    [[9, 3, 1], [1, 3, 3], [1, -3, -6], [3, -1, -6]], [[8, -9, -3], [6, 2, 1], [2, 4, 5], [6, -3, 1]],
    [[3, -4, 4], [1, -6, 4], [6, 2, -7], [2, 3, -2]], [[2, -1, 3], [2, -3, 2], [6, 5, 1], [4, 8, 1]],
    [[3, 3, 4], [6, 2, -1], [1, -3, -4], [1, 4, 3]], [[2, 2, 3], [4, -1, 4], [3, 8, 7], [2, -3, 4]],
    [[5, 4, -7], [4, -1, -7], [4, -5, -1], [1, 4, -5]], [[1, 8, -3], [4, 1, 8], [3, -2, 4], [4, 6, 1]],
    [[2, -7, -5], [4, 3, -7], [3, -1, -3], [1, 5, 2]], [[9, -1, 4], [7, -6, -8], [2, 1, 1], [2, 8, 9]],
    [[3, -9, 7], [5, -5, 4], [4, -1, -3], [1, 2, -5]], [[5, 4, 5], [1, 4, -1], [3, 1, 2], [3, -1, 2]],
]

# four nearly parallel lines per variant, the rows of B (checkpoint 3)
FAR = [
    [[7, -11, 3], [4, -9, -21], [5, -11, -16], [3, -8, 23]], [[3, 8, -24], [5, 11, 13], [4, 9, 20], [7, 11, -5]],
    [[8, -3, -23], [11, -5, 14], [11, -7, -4], [9, -4, 20]], [[11, 7, 1], [11, 5, -17], [8, 3, 21], [9, 4, -22]],
    [[8, -11, 3], [6, -10, -23], [7, -10, -8], [4, -7, 22]], [[6, 10, 23], [4, 7, -23], [8, 11, -4], [7, 10, 8]],
    [[10, -6, -23], [7, -4, 21], [11, -8, 2], [10, -7, -8]], [[11, 8, -5], [10, 7, 8], [7, 4, -24], [10, 6, 23]],
    [[7, -11, -1], [4, -9, 18], [4, -10, -21], [3, -7, 21]], [[4, 10, 21], [4, 9, -16], [3, 7, -23], [7, 11, 1]],
    [[6, -8, -15], [6, -10, 3], [5, -8, -6], [4, -5, 15]], [[4, 5, -17], [6, 10, -7], [6, 8, 11], [5, 8, 2]],
    [[8, -6, 19], [8, -5, 10], [10, -6, 3], [5, -4, -11]], [[8, 5, -8], [5, 4, 14], [10, 6, 1], [8, 6, -17]],
    [[9, -4, -17], [10, -4, 21], [7, -3, -22], [11, -7, 1]], [[11, 7, -4], [11, 5, 12], [9, 4, 18], [8, 3, -21]],
    [[5, -12, -13], [2, -7, 17], [2, -9, -23], [1, -4, 13]], [[7, 2, 17], [12, 5, -14], [9, 2, -24], [4, 1, 13]],
    [[7, -11, 1], [4, -9, 16], [3, -7, 21], [4, -10, -17]], [[3, 8, -24], [5, 11, 7], [7, 11, -9], [4, 9, 14]],
    [[11, -7, 1], [10, -4, -17], [9, -4, 14], [7, -3, 23]], [[10, 4, -21], [11, 7, -1], [7, 3, 24], [9, 4, 15]],
    [[5, -8, -6], [6, -8, -21], [4, -5, 21], [6, -10, 3]], [[6, 10, -1], [5, 8, 8], [4, 5, -20], [6, 8, 23]],
    [[10, -6, -3], [8, -6, 23], [5, -4, -21], [8, -5, 10]], [[8, 6, -19], [5, 4, 19], [10, 6, 3], [8, 5, -6]],
    [[3, -8, -22], [5, -11, 16], [4, -9, 22], [7, -11, -2]], [[3, 8, -19], [4, 9, 23], [7, 11, 1], [5, 11, 18]],
    [[7, -4, -15], [10, -6, 17], [11, -8, -2], [10, -7, 8]], [[6, 10, -17], [8, 11, 4], [4, 7, 17], [7, 10, -8]],
]


class Rejected(ValueError):
    """A set of numbers breaks a rule: the message names it."""


def _need(ok: bool, rule: str):
    if not ok:
        raise Rejected(rule)


def _primitive(v):
    """The whole vector along v with no common factor, its last entry that is not zero positive."""
    g = math.gcd(*v)
    w = [x // g for x in v]
    return [-x for x in w] if next(x for x in reversed(w) if x) < 0 else w


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _gram(rows):
    n = len(rows[0])
    return [[sum(r[i] * r[j] for r in rows) for j in range(n)] for i in range(n)]


def _apart(wrong, right, gap=GAP) -> bool:
    """Some entry of `wrong` misses `right` by more than the gap."""
    return any(abs(w - r) > gap for w, r in zip(wrong, right))


def _apart_sign(wrong, right, gap=GAP) -> bool:
    """The same for a field that passes with either sign."""
    return _apart(wrong, right, gap) and _apart([-w for w in wrong], right, gap)


def _unit(v):
    size = math.sqrt(sum(x * x for x in v))
    return [x / size for x in v]


def _small_eigen(M):
    """The smallest eigenvalue of a symmetric matrix with its unit eigenvector, and the largest with its own."""
    values, vectors = np.linalg.eigh(np.array(M, dtype=float))
    return float(values[0]), vectors[:, 0].tolist(), float(values[-1]), vectors[:, -1].tolist()


# ------------------------------------------------------------------ four edge points (checkpoint 1)

def _points(pts) -> dict:
    """What four edge points give, after every rule; raises Rejected with the rule that is broken."""
    _need(len(set(map(tuple, pts))) == 4 and all(PIXEL[0] <= v <= PIXEL[1] for q in pts for v in q), "four different pixels of the image")
    sx, sy = sum(x for x, _ in pts), sum(y for _, y in pts)
    _need(sx % 4 == 0 and sy % 4 == 0, "the centroid is a whole pixel")
    C = (sx // 4, sy // 4)
    d = [(x - C[0], y - C[1]) for x, y in pts]
    sxx, sxy, syy = sum(x * x for x, _ in d), sum(x * y for x, y in d), sum(y * y for _, y in d)
    root = math.isqrt((sxx - syy) ** 2 + 4 * sxy * sxy)
    _need(root * root == (sxx - syy) ** 2 + 4 * sxy * sxy and (sxx + syy + root) % 2 == 0, "D^T D has whole eigenvalues")
    big, small = (sxx + syy + root) // 2, (sxx + syy - root) // 2
    _need(sxy != 0, "the best line is parallel to no axis")
    n = _primitive([sxy, small - sxx])       # (D^T D - small I) n = 0
    t = [-n[1], n[0]]                        # the direction of the line
    q = n[0] * n[0] + n[1] * n[1]
    _need(q in ROOTS, "the unit normal has a small root")
    _need(small >= 2 and big >= RATIO * small, "the points almost lie on a line, and not exactly")
    _need((sxx, abs(sxy), syy) not in TAKEN and (syy, abs(sxy), sxx) not in TAKEN, "no matrix that a concept works by hand")
    off = [x * n[0] + y * n[1] for x, y in d]
    along = sorted(x * t[0] + y * t[1] for x, y in d)
    _need(all(off) and max(map(abs, off)) <= MAX_OFF * math.sqrt(q), "every point is off the line, by a pixel or so at most")
    _need(min(b - a for a, b in zip(along, along[1:])) >= MIN_STEP * math.sqrt(q), "the points are spread along the line")
    _need(pts == sorted(pts, key=lambda p: (p[0] - C[0]) * t[0] + (p[1] - C[1]) * t[1]) or pts == sorted(
        pts, key=lambda p: -((p[0] - C[0]) * t[0] + (p[1] - C[1]) * t[1])), "the points are listed in the order of the marking")
    r = math.sqrt(q)
    line = [n[0] / r, n[1] / r, -(n[0] * C[0] + n[1] * C[1]) / r]
    # wa_direction_for_normal, wa_largest_singular_vector: the unit direction of the line as (a, b)
    turned = [t[0] / r, t[1] / r, -(t[0] * C[0] + t[1] * C[1]) / r]
    _need(_apart_sign(turned, line) and _apart([big], [small]), "wa_direction_for_normal, wa_largest_singular_vector")
    # wa_not_centred: P^T P of the pixels as they are, in the place of D^T D
    raw = _gram([list(p) for p in pts])
    low, v, _, _ = _small_eigen(raw)
    _need(_apart_sign([v[0], v[1], -(v[0] * C[0] + v[1] * C[1])], line) and _apart([low], [small]), "wa_not_centred")
    # wa_vertical_leftovers: y = m x + k by the normal equations of The Line Nobody Is On, then scaled to a^2 + b^2 = 1
    m = sxy / sxx
    k, scale = C[1] - m * C[0], math.hypot(m, 1)
    _need(_apart_sign([m / scale, -1 / scale, k / scale], line, NEAR_GAP) and _apart([syy - sxy * sxy / sxx], [small]), "wa_vertical_leftovers")
    # wa_not_squared: the singular values, not their squares
    _need(_apart([math.sqrt(small)], [small]), "wa_not_squared")
    # wa_whole_normal: the whole numbers of the line, not scaled to a^2 + b^2 = 1
    _need(_apart_sign([n[0], n[1], -(n[0] * C[0] + n[1] * C[1])], line), "wa_whole_normal")
    # wa_offset_sign: c = +n . centroid
    _need(_apart_sign([line[0], line[1], -line[2]], line), "wa_offset_sign")
    # wa_offset_forgotten: c = 0, the line left in the coordinates measured from the centroid
    _need(_apart_sign([line[0], line[1], 0], line), "wa_offset_forgotten")
    return {"C": C, "n": n, "q": q, "big": big, "small": small, "S": (sxx, sxy, syy)}


# ------------------------------------------------------------------ four lines that almost meet (checkpoints 2 and 3)

def _pixel(v):
    return [v[0] / v[2], v[1] / v[2]]


def _fixed(G):
    """The pixel of ordinary least squares with the last entry fixed to 1, in fractions."""
    det = G[0][0] * G[1][1] - G[0][1] * G[0][1]
    return [Fraction(-(G[0][2] * G[1][1] - G[1][2] * G[0][1]), det), Fraction(-(G[0][0] * G[1][2] - G[0][1] * G[0][2]), det)]


def _line_rules(rows, entry=(ENTRY, ENTRY)):
    _need(len(rows) == 4 and len(set(map(tuple, rows))) == 4, "four different lines")
    _need(all(0 < abs(v) <= entry[k // 2] for r in rows for k, v in enumerate(r)), "no zero entry, small entries")
    _need(all(math.gcd(*r) == 1 and r[0] > 0 for r in rows), "each line in lowest terms, with a > 0")


def _lines(A) -> dict:
    """What four lines that almost meet give, after every rule."""
    _line_rules(A)
    G = _gram(A)
    _need(max(abs(v) for r in G for v in r) <= MAX_GRAM, "A^T A has entries a learner can compute")
    low, _, top, vtop = _small_eigen(G)
    lam = round(low)
    shifted = [[G[i][j] - (lam if i == j else 0) for j in range(3)] for i in range(3)]
    w = next((c for c in (_cross(shifted[0], shifted[1]), _cross(shifted[0], shifted[2])) if any(c)), None)
    _need(abs(low - lam) < 1e-6 and w is not None, "the smallest eigenvalue of A^T A is a whole number")
    w = _primitive(w)
    _need(all(sum(G[i][j] * w[j] for j in range(3)) == lam * w[i] for i in range(3)), "its eigenvector is a whole vector")
    middle = sum(G[i][i] for i in range(3)) - low - top
    _need(lam >= 2 and middle >= RATIO * lam, "the lines almost meet, and not exactly")
    _need(all(sum(a * b for a, b in zip(r, w)) != 0 for r in A), "no line passes through the answer")
    _need(w[2] >= 2 and w[0] != 0 and w[1] != 0 and abs(w[0]) != abs(w[1]), "the answer is a pixel off the axes and the diagonals")
    vp = [Fraction(w[0], w[2]), Fraction(w[1], w[2])]
    _need(max(v.denominator for v in vp) >= 3 and max(abs(v) for v in vp) <= 4, "a pixel that no picture shows exactly")
    at = [float(v) for v in vp]
    crossings = []
    for i in range(4):
        for j in range(i):
            sine = abs(A[i][0] * A[j][1] - A[i][1] * A[j][0]) / math.hypot(*A[i][:2]) / math.hypot(*A[j][:2])
            _need(sine >= MIN_ANGLE, "no two lines are close to parallel")
            crossings.append(_pixel(_cross(A[i], A[j])))
    _need(all(math.dist(c, at) <= CROSSINGS for c in crossings), "the six crossings are close together")
    _need(TYPED not in map(abs, vp) and TYPED not in map(abs, _fixed(G)), "no pixel holds the fraction that the pages type")
    size = math.sqrt(sum(x * x for x in w))
    # wa_last_entry_fixed (and checkpoint 3: wa_unit_answer_again): the pixel of the shortcut
    fixed = _fixed(G)
    _need(max(v.denominator for v in fixed) <= MAX_DEN, "the shortcut's pixel has small denominators")
    shortcut = [float(v) for v in fixed]
    _need(_apart(shortcut, at) and math.dist(shortcut, at) >= MIN_SHIFT, "wa_last_entry_fixed")
    # wa_largest_singular_vector: the eigenvector of the largest eigenvalue
    _need(abs(vtop[2]) < 1e-9 or _apart(_pixel(vtop), at), "wa_largest_singular_vector")
    # wa_mean_of_crossings: the mean of the six points where two of the lines cross
    mean = [sum(c[k] for c in crossings) / 6 for k in range(2)]
    _need(_apart(mean, at, NEAR_GAP), "wa_mean_of_crossings")
    # wa_two_lines_only: the crossing of the first two lines
    _need(_apart(_pixel(_cross(A[0], A[1])), at), "wa_two_lines_only")
    # wa_unit_vector_as_pixel: the first two entries of the unit vector, not divided by the last
    _need(_apart([w[0] / size, w[1] / size], at), "wa_unit_vector_as_pixel")
    # wa_rows_gram: A A^T for G. It has four rows, and the form asks for three: never the same
    # wa_unit_normals_first: every row scaled to a^2 + b^2 = 1 before A^T A
    scaled = _small_eigen(_gram([[x / math.hypot(r[0], r[1]) for x in r] for r in A]))[1]
    _need(_apart(_pixel(scaled), at, NEAR_GAP), "wa_unit_normals_first")
    # the numbers of A p for the unit p: wa_misses_at_the_pixel (p = (x, y, 1)), wa_misses_whole (p = w, not scaled)
    g = [sum(x * y for x, y in zip(r, w)) for r in A]
    _need(_apart_sign([x / w[2] for x in g], [x / size for x in g]), "wa_misses_at_the_pixel")
    _need(_apart_sign(g, [x / size for x in g]), "wa_misses_whole")
    # checkpoint 3, wa_right_side_sign: the normal equations with +c on the right
    _need(_apart([-v for v in shortcut], shortcut), "wa_right_side_sign")
    return {"G": G, "lam": lam, "w": w, "vp": vp, "fixed": fixed}


# ------------------------------------------------------------------ four nearly parallel lines (checkpoint 3)

def _far(B) -> dict:
    """What four nearly parallel lines give, after every rule."""
    _line_rules(B, FAR_ENTRY)
    H = _gram(B)
    _need(max(abs(v) for r in H for v in r) <= MAX_GRAM_FAR, "B^T B, which the page gives, has no entry above MAX_GRAM_FAR")
    sides = []  # of the pixel (0, 0), for every pair of lines that cross: +1 or -1 along the first row's direction
    for i in range(4):
        for j in range(i):
            X, Y, W = _cross(B[i], B[j])
            _need(W == 0 or max(abs(X / W), abs(Y / W)) > PICTURE, "no two lines cross inside the picture")
            if W:
                sides.append(1 if (X * B[0][1] - Y * B[0][0]) / W > 0 else -1)
    _need(sides.count(1) == 3 and sides.count(-1) == 3, "three pairs of lines cross on one side of the picture, three on the other")
    low, _, top, vtop = _small_eigen(H)
    lam = round(low)
    _need(abs(low - lam) < 1e-6 and lam >= 1, "the smallest eigenvalue of B^T B is a whole number, not 0")
    shifted = [[H[i][j] - (lam if i == j else 0) for j in range(3)] for i in range(3)]
    w = next((c for c in (_cross(shifted[0], shifted[1]), _cross(shifted[0], shifted[2])) if any(c)), None)
    _need(w is not None, "one eigenvector")
    w = _primitive(w)
    _need(all(sum(H[i][j] * w[j] for j in range(3)) == lam * w[i] for i in range(3)), "its eigenvector is a whole vector")
    _need(w[2] == 0 and w[0] != 0 and w[1] != 0, "the answer is a point at infinity, along no axis")
    q = w[0] * w[0] + w[1] * w[1]
    _need(q in ROOTS, "the unit vector has a small root")
    _need(sum(H[i][i] for i in range(3)) - low - top >= 8 * lam, "one direction is clearly the best")
    for r in B:
        sine = abs(r[0] * w[0] + r[1] * w[1]) / math.hypot(r[0], r[1]) / math.sqrt(q)
        _need(0 < sine <= NEAR_PARALLEL, "every line runs nearly along the shared direction, none exactly")
    offsets = sorted(-r[2] / math.hypot(r[0], r[1]) * (1 if r[0] * -w[1] + r[1] * w[0] > 0 else -1) for r in B)
    _need(min(b - a for a, b in zip(offsets, offsets[1:])) >= LANE[0] and max(map(abs, offsets)) <= LANE[1], "four separate lines near the pixel (0, 0)")
    far = [w[0] / math.sqrt(q), w[1] / math.sqrt(q), 0.0]
    # wa_normal_for_direction: the unit normal that the lines nearly share
    _need(_apart_sign([-far[1], far[0], 0.0], far), "wa_normal_for_direction")
    # wa_mean_direction: the four rows added up, and the direction at a right angle to that normal
    mx, my = sum(r[0] for r in B), sum(r[1] for r in B)
    _need(_apart_sign(_unit([-my, mx, 0.0]), far, FAR_GAP), "wa_mean_direction")
    # wa_last_entry_fixed: the shortcut's pixel (x, y, 1), scaled to length 1
    fixed = [float(v) for v in _fixed(H)]
    _need(_apart_sign(_unit([*fixed, 1.0]), far), "wa_last_entry_fixed")
    _need(math.hypot(*fixed) >= 0.15, "the shortcut's pixel is not the pixel (0, 0), which would look like no answer")
    # wa_largest_singular_vector
    _need(_apart_sign(vtop, far), "wa_largest_singular_vector")
    # wa_not_unit: the whole vector
    _need(_apart_sign([float(v) for v in w], far), "wa_not_unit")
    return {"H": H, "lam": lam, "w": w, "q": q, "fixed": fixed}


# ------------------------------------------------------------------ the thirty together

def _mirrors(rows, signed=()):
    """A key that mirror images share: the sizes of the entries, rows in order of size, x and y
    exchanged if that sorts lower. `signed` columns keep their sign."""
    keys = []
    for swap in (False, True):
        out = []
        for r in rows:
            v = [r[1], r[0], *r[2:]] if swap else list(r)
            out.append(tuple(x if k in signed else abs(x) for k, x in enumerate(v)))
        keys.append(tuple(sorted(out)))
    return min(keys)


def _draw_all() -> list:
    out, seen = [], set()

    def fresh(*keys):
        if len(set(keys)) != len(keys) or any(k in seen for k in keys):
            raise Rejected(f"two variants share {keys}")
        seen.update(keys)

    for index in range(COUNT):
        pts, A, B = POINTS[index], LINES[index], FAR[index]
        e, a, b = _points(pts), _lines(A), _far(B)
        C, n = e["C"], e["n"]
        t = (-n[1], n[0])
        # the modes of the docstring
        _need((t[0] * t[1] > 0) == (index % 2 == 0), "pts: the marking leans as its index says")
        _need(index >= 28 or (abs(t[1]) > abs(t[0])) == ((index // 2) % 2 == 1), "pts: flat or steep as its index says")
        _need((a["w"][0] > 0) == (index % 2 == 0) and (a["w"][1] > 0) == (index % 4 < 2), "A: the lines almost meet in the quarter its index says")
        _need((b["w"][0] > 0) == (index % 2 == 0), "B: the lines lean as its index says")
        fresh(("line", tuple(n), n[0] * C[0] + n[1] * C[1]), ("centroid", C),
              ("offsets", _mirrors([(x - C[0], y - C[1]) for x, y in pts])),
              ("pixel", tuple(a["vp"])), ("lines", _mirrors(A)), ("far", _mirrors(B)))
        out.append({"pts": pts, "A": A, "B": B})
    return out


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        _ALL = _draw_all()
    return _ALL[index]
