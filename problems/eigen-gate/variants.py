"""Variants of eigen-gate (F-011): one patch of a tracker per attempt.

Three matrices belong to the patch. The warp `W` takes the picture inside it from one frame to the
next. Later the camera moves in another way, and another warp U does it: U has the eigenvectors of W,
and its own eigenvalues `mu` (larger first). The pages never write U itself, so its power is out of
reach without the eigenvectors. `x0` is a corner of the patch in frame 0 of that second part and `n` a
number of frames. The patch has three pixels with the gradients `G` (one per row), and `M` = G^T G is
its structure tensor. Many frames later that tensor is another matrix, N, and the tracker measures the
matching error E(d) = d^T N d at three shifts: `E10`, `E01`, `E11` are E(1, 0), E(0, 1), E(1, 1), and
`k` is a level of that error. N itself is an answer and is not here.

    checkpoint 1   eigenpairs: the two eigenvalues of W and an eigenvector of each
    checkpoint 2   diagonalization: the coordinates of x0 in the basis of those eigenvectors (as the
                   page writes them: whole, no common factor, the first entry positive), and U^n x0
    checkpoint 3   symmetric-eigen: the eigenvalues of M, a unit eigenvector of each, and the layer
                   lam1 q1 q1^T
    checkpoint 4   quadratic-forms: N from the three errors, the smallest error over unit shifts,
                   and the two half-axes of the ellipse E(d) = k
    checkpoint 5   power-iteration: M^2 (1, 0) up to scale, and its Rayleigh quotient

How the numbers stay exact. W is a whole matrix with two whole eigenvalues of different sizes and
whole eigenvectors. The eigenvalues of U are whole and of different sizes too, none larger than 3 in
size, so that the powers of checkpoint 2 stay under 250. x0 is a whole mix of the eigenvectors, so its
coordinates are whole, and so is U^n x0 (U itself need not be whole). M is whole with whole
eigenvalues and whole eigenvectors, whose length is a root that the form takes (`2/sqrt(5)`); the
layer is then a matrix of fractions. N is whole with whole eigenvalues, and k is a common multiple
of the two, so that each half-axis is the root of a whole number; one of them at least is whole.

What the index decides, so that every mode gets its share of the 30 variants:

- PAIRS[index % 10]: the two eigenvalues of W. (3, 1), (2, 1) and (3, 2) are two stretches
  (`signs` = "stretch", twelve variants), (2, -1), (3, -1) and (3, -2) have a direction that is
  flipped ("flip", eighteen). A whole matrix whose eigenvalues differ by 1 has eigenvectors with a
  determinant of 1 or -1, which leaves one matrix for (2, 1) and one for (3, 2), each with its mirror
  images, and two for (3, 1): those three alone could not fill thirty variants.
- The eigenvalues of U are another of these pairs, with neither number equal to its counterpart in the
  pair of W. Where several pairs are possible, the one that has come least often is taken.
- FAMILIES[index]: the sizes of the two entries of the eigenvectors of M: "1-2" on twelve
  variants, "1-1" on seven, "1-4" on four, "1-3" on four and "2-3" on three (as many as the tensors
  that are left for each allow).
- index % EQUAL_DIAGONALS == 2: the matching error of checkpoint 4 is the same at (1, 0) and at
  (0, 1), on five variants. Then its eigenvalues are a + b and a - b, an easier case that should
  not come often, and not never.

No number of the practice problems of the block comes back here. Their matrices are written out
below (TAKEN), with the examples of their pages and of the concepts that stand open beside later
problems; a matrix of the gate is none of them, nor a mirror image of one (the transpose, the
negative, the two axes swapped, one axis turned round). *Directions That Stay* has no eigenvalue 1
or -1 and no zero in its matrices, so most warps here are of a kind it cannot have at all.

A variant is kept only when nothing is degenerate and every wrong answer of every checkpoint
misses the reference by more than GAP times the form's tolerance in a field it gets wrong; the
rule for each stands next to its name below. The rules that shape the data:

- W: neither of the two entries off its diagonal is 0 (a triangular matrix shows its eigenvalues),
  and they differ (a symmetric matrix belongs to checkpoint 3); the eigenvectors have entries up to
  4 and are at least 18 degrees apart (with a difference of 1 between the eigenvalues they cannot
  be further apart).
- x0: both its entries and both its coordinates are not 0, the two coordinates differ in size, and
  no entry of U^n x0 is larger than MAX_AHEAD.
- M: the tensor of three whole gradients with entries up to 4, none of them (0, 0), no two of them
  on one line, not all three along the axes, and the longest on neither eigenvector (it would give the
  directions away); not diagonal; entries up to MAX_TENSOR; both
  eigenvalues at least 2; M^2 (1, 0) without its common factor has entries up to MAX_STEP; its
  Rayleigh quotient is nearer to the larger eigenvalue than to the smaller (two steps go most of
  the way), and still QUOTIENT_GAP tolerances away from it (they do not land). The second rule
  keeps out the tensors whose larger eigenvector lies near (1, 0), the start; the first those
  where it lies far from it and the eigenvalues are close.
- N: positive definite, not diagonal, entries up to MAX_FORM, both eigenvalues at least 2 and the
  larger 1.5 to 9 times the smaller (an ellipse that a picture can show); k is at most MAX_LEVEL
  and not lam1 lam2 (at that level the roots of the eigenvalues are the two half-axes themselves,
  and a learner who takes them for the half-axes would pass), and the long half-axis is at most 6.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share W, and a W comes back as a mirror image only as often as its pair
of eigenvalues needs; no two share the coordinates of the corner with the same eigenvalues; no two
share M or a multiple of it, or M up to a mirror image while its family has others; no two share N, even up to a mirror
image, and no N is the M of a variant. `rng` is not used.

Fixed examples of the pages, which no variant has: the warp of the overview (its entries are not
whole), and what the pages show as examples of typing, which is nobody's answer in any field, whatever
its sign (EXAMPLES, `_checks`).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later (verify then says whether a rule is missing). It holds givens only; what the pages show of
the answers is worked out in figures.py (`show`), and each ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261226
TOLERANCE = Fraction(1, 10000)   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100                        # a wrong field misses by more than GAP times that
QUOTIENT_GAP = 40                # and the largest eigenvalue misses the Rayleigh quotient by this many,
ESTIMATE_GAP = 20                # another estimate of it (the lengths of M x and x) by this many

FRAMES = 5                       # the n of checkpoint 2
PAIRS = ((3, 1), (2, -1), (3, -1), (3, -2), (3, 1), (2, 1), (2, -1), (3, -1), (3, 2), (3, -2))
WARP_ENTRY = 6                   # largest size of an entry of W
ARROW = 4                        # largest size of an entry of an eigenvector of W
MIN_SIN2 = 0.095                 # the square of the sine of 18 degrees
COORDINATE = 3                   # largest size of a coordinate of x0 in the eigenbasis
CORNER = 5                       # largest size of an entry of x0
MAX_AHEAD = 999                  # largest size of an entry of U^n x0
MAX_NEXT = 40                    # largest size of an entry of U x0 (it is drawn)

FAMILIES = ("1-2", "1-3", "1-1", "1-2", "1-1", "1-2", "2-3", "1-1", "1-2", "1-4",
            "1-2", "1-3", "1-1", "1-2", "1-4", "1-2", "2-3", "1-1", "1-2", "1-3",
            "1-2", "1-4", "1-1", "1-2", "1-4", "1-2", "2-3", "1-3", "1-2", "1-1")
GRADIENT = 4                     # largest size of an entry of a gradient
MAX_TENSOR = 34                  # largest entry of M
MAX_STEP = 200                   # largest entry of M^2 (1, 0) without its common factor

MAX_FORM = 36                    # largest entry of N
MIN_RATIO, MAX_RATIO = Fraction(3, 2), Fraction(9)   # the larger eigenvalue of N over the smaller
MAX_LONG = 6                     # the long half-axis is at most this
MAX_LEVEL = 200                  # the level k is at most this
EQUAL_DIAGONALS = 6              # every variant with this index % EQUAL_DIAGONALS == 2 has E(1, 0) = E(0, 1), no other

# what the pages show as examples of typing: `7/3`, `5/sqrt(41)`, `sqrt(11)`, `(5*7 + 2*3)/(5^2 + 2^2)`
EXAMPLES = (7 / 3, 5 / math.sqrt(41), math.sqrt(11), (5 * 7 + 2 * 3) / (5 ** 2 + 2 ** 2))

# ------------------------------------------------------------------ what is taken

# the warps of *Directions That Stay*, each as (a, b, c, d) for [[a, b], [c, d]]
PRACTICE_WARPS = (
    (-6, 3, -6, 5), (-5, 6, -3, 6), (-4, 3, -2, 3), (-3, -4, -3, 1), (-3, -3, -2, 2), (-3, 2, -3, 4),
    (-3, 4, -2, 6), (-2, 3, 2, 3), (-2, 4, 1, 1), (-1, -4, -3, -2), (-1, 1, 4, 2), (-1, 2, 6, -2),
    (1, -4, -3, 2), (1, -1, 3, 5), (1, 4, -1, 6), (2, -6, -2, 1), (2, 4, 1, -1), (3, -4, -3, -1),
    (3, -3, -1, 5), (4, -1, -2, 5), (4, 1, 2, 5), (4, 2, 1, 5), (4, 4, -2, -5), (4, 4, 1, 4),
    (5, -4, 6, -6), (5, -3, 1, 1), (5, -2, -4, -2), (5, 2, -4, -4), (5, 3, -1, 1), (6, -1, 4, 1),
)
# the examples of the concepts `eigenvalues-and-eigenvectors` and `svd`, which stand open beside other problems
CONCEPT_WARPS = ((3, -2, 2, -2), (2, -1, 2, 2))

# symmetric matrices, each as (a, b, c) for [[a, b], [b, c]].
# *Again and Again*, the filter of its last checkpoint:
T_AGAIN = (
    (1, 3, 2), (1, 5, 2), (2, -1, 4), (2, 4, 1), (2, 6, 3), (3, -5, 1), (3, -5, 2), (3, -4, 1),
    (3, -1, 2), (3, 1, 5), (3, 1, 6), (3, 1, 7), (3, 4, 1), (3, 6, 1), (4, -5, 1), (4, -2, 5),
    (4, 1, 3), (4, 2, 7), (4, 6, 1), (5, -2, 7), (5, 2, 6), (6, -1, 3), (6, 2, 7), (6, 3, 7),
    (7, -3, 6), (7, 2, 6),
)
# *Two Stretches at Right Angles*, the tensors of its three windows:
T_TWO = (
    (3, -9, 27), (3, -6, 12), (3, 2, 6), (6, 2, 3), (6, 2, 9), (6, 3, 14), (6, 4, 12), (6, 6, 6),
    (6, 6, 11), (9, -3, 17), (9, -2, 12), (9, -1, 9), (9, 1, 9), (9, 2, 6), (9, 2, 12), (9, 3, 17),
    (9, 4, 9), (9, 6, 14), (9, 7, 9), (9, 9, 9), (11, -11, 11), (11, -6, 6), (11, 2, 14), (11, 3, 3),
    (11, 3, 19), (11, 5, 11), (11, 11, 11), (12, -18, 27), (12, -12, 12), (12, -6, 3), (12, -6, 17), (12, -4, 12),
    (12, -2, 9), (12, 2, 9), (12, 4, 6), (12, 6, 3), (12, 6, 17), (12, 18, 27), (14, -14, 14), (14, -13, 14),
    (14, -10, 14), (14, -6, 14), (14, -6, 19), (14, -4, 14), (14, -3, 6), (14, -2, 17), (14, 2, 11), (14, 2, 17),
    (14, 3, 6), (14, 3, 22), (14, 6, 19), (14, 13, 14), (17, -16, 17), (17, -6, 22), (17, -2, 14), (17, -1, 17),
    (17, 3, 9), (17, 6, 12), (17, 16, 17), (17, 17, 17), (19, -19, 19), (19, -6, 14), (19, 2, 22), (19, 3, 11),
    (19, 6, 14), (22, -22, 22), (22, -21, 22), (22, -6, 17), (22, -3, 14), (22, 2, 19), (22, 21, 22), (22, 22, 22),
    (27, -18, 12), (27, -9, 3),
)
# *Bowl, Trough or Saddle*, its form and its two Hessians:
T_BOWL = (
    (-20, 4, -5), (-20, 8, -8), (-18, -8, -6), (-16, 6, -7), (-14, 6, -5), (-13, -11, -13), (-13, 10, -13), (-12, 10, -12),
    (-11, 4, -5), (-10, -6, -10), (-7, 8, -19), (-6, -6, -11), (-5, -4, -11), (-4, -3, -12), (-3, 4, -9), (1, -12, 8),
    (1, -6, 6), (1, 4, 7), (2, -10, 2), (2, -3, 10), (2, 6, 7), (2, 6, 11), (3, -12, 10), (3, 2, 3),
    (3, 12, 13), (4, 4, 10), (4, 6, 4), (4, 10, 4), (5, -12, 12), (5, -12, 15), (5, -3, 5), (5, 2, 2),
    (5, 2, 8), (6, -11, 6), (6, -5, 6), (6, 5, 6), (7, -6, 12), (7, 12, 14), (8, -12, 15), (8, -12, 26),
    (8, -2, 5), (8, 6, 3), (9, -12, 2), (9, -12, 9), (9, -12, 41), (9, 3, 17), (10, -6, 1), (10, -3, 2),
    (10, 4, 16), (11, -15, 11), (11, -12, 11), (11, -3, 3), (11, 12, 1), (11, 12, 4), (12, -14, 12), (12, -12, 2),
    (12, -6, 7), (13, -8, 1), (13, 6, 8), (14, 8, 2), (15, -12, 8), (15, -8, 3), (15, 6, 6), (15, 9, 15),
    (15, 12, 8), (15, 12, 15), (16, 4, 10), (17, -3, 9), (18, -6, 34), (18, -4, 3), (18, 6, 34), (19, 4, 4),
    (20, -16, 20), (24, -6, 15), (25, -18, 40), (26, -12, 8), (26, 12, 8), (30, -24, 30), (30, 18, 30), (32, 8, 20),
    (34, -6, 18), (34, 6, 18), (34, 12, 16), (36, -12, 29), (36, 12, 29), (37, -16, 13), (40, -18, 25), (40, -10, 25),
    (40, 18, 25), (41, -12, 9),
)
# the examples of the concepts `spectral-theorem` and `quadratic-forms` (the second with k = 20), the
# worked quotient of *Again and Again* and the edge and the corner of the opening of *Two Stretches
# at Right Angles*:
T_EXAMPLES = ((7, 2, 4), (8, -6, 17), (4, 1, 1), (36, 18, 9), (21, 10, 21))


def _mirrors(a, b, c, d) -> set:
    """[[a, b], [c, d]] with its transpose, its negative, and its mirror images (the two axes
    swapped, one axis turned round), in every combination: sixteen matrices at the most."""
    seen, todo = {(a, b, c, d)}, [(a, b, c, d)]
    while todo:
        a, b, c, d = todo.pop()
        for m in ((a, c, b, d), (-a, -b, -c, -d), (d, c, b, a), (a, -b, -c, d)):
            if m not in seen:
                seen.add(m)
                todo.append(m)
    return seen


TAKEN = set()
for _m in PRACTICE_WARPS + CONCEPT_WARPS:
    TAKEN |= _mirrors(*_m)
for _a, _b, _c in T_AGAIN + T_TWO + T_BOWL + T_EXAMPLES:
    TAKEN |= _mirrors(_a, _b, _b, _c)


def _kind(a, b, c, d) -> tuple:
    """One name for a matrix and its mirror images that have the same eigenvalues (no negative)."""
    return min(m for m in _mirrors(a, b, c, d) if m[0] + m[3] == a + d)


# ------------------------------------------------------------------ helpers, exact

def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right, gap: int = GAP) -> bool:
    """Whether some entry of `wrong` misses `right` by more than `gap` times the form's tolerance."""
    return any(abs(float(w) - float(r)) > float(gap * TOLERANCE) * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right), strict=True))


def _off_line(wrong, right, gap: int = GAP) -> bool:
    """The same for a field compared up to scale: `wrong` is first scaled to fit `right` as well as
    it can (the form does that), and must still miss it."""
    ww = sum(float(x) ** 2 for x in wrong)
    if ww == 0:
        return True  # the form refuses the zero vector
    c = sum(float(x) * float(y) for x, y in zip(wrong, right)) / ww
    return _apart([c * float(x) for x in wrong], right, gap)


def _off_sign(wrong, right) -> bool:
    """The same for a field compared up to sign."""
    return _apart(wrong, right) and _apart([-x for x in wrong], right)


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _power(A, v, n):
    for _ in range(n):
        v = _apply(A, v)
    return v


def _primitive(v):
    """A whole vector without a common factor, its first nonzero entry positive."""
    g = math.gcd(*(int(x) for x in v))
    w = [int(x) // g for x in v]
    lead = next(x for x in w if x)
    return [-x for x in w] if lead < 0 else w


def _whole_roots(trace, det):
    """The two whole roots of x^2 - trace x + det, larger first, or None."""
    disc = trace * trace - 4 * det
    root = math.isqrt(disc) if disc > 0 else 0
    if disc <= 0 or root * root != disc or (trace + root) % 2:
        return None
    return (trace + root) // 2, (trace - root) // 2


def _square(q):
    """Whether a fraction is the square of a fraction."""
    q = Fraction(q)
    return math.isqrt(q.numerator) ** 2 == q.numerator and math.isqrt(q.denominator) ** 2 == q.denominator


# ------------------------------------------------------------------ checkpoints 1 and 2: the warp and a corner

_WARPS: dict = {}


def _warps(pair) -> list:
    """Every (W, v1, v2) a variant with this pair of eigenvalues (larger first) may have, in a fixed
    order: v1 and v2 are the eigenvectors as _primitive writes them."""
    if pair in _WARPS:
        return _WARPS[pair]
    out = _WARPS[pair] = []
    l1, l2 = pair
    box = range(-WARP_ENTRY, WARP_ENTRY + 1)
    for a, b, c, d in itertools.product(box, repeat=4):
        # not triangular (wa_diagonal_entries would pass there), not symmetric, and no matrix of a practice problem
        if b == 0 or c == 0 or b == c or (a, b, c, d) in TAKEN:
            continue
        if _whole_roots(a + d, a * d - b * c) != (l1, l2):
            continue
        v1, v2 = _primitive([b, l1 - a]), _primitive([b, l2 - a])
        if max(map(abs, v1 + v2)) > ARROW:
            continue
        cross = v1[0] * v2[1] - v1[1] * v2[0]
        if cross * cross < MIN_SIN2 * (v1[0] ** 2 + v1[1] ** 2) * (v2[0] ** 2 + v2[1] ** 2):
            continue
        # checkpoint 1. The eigenvalues are compared as a set:
        # wa_diagonal_entries (a and d) and wa_roots_negated (the signs of p and of the roots mixed up)
        right = sorted((l1, l2))
        if not (_apart(sorted((a, d)), right) and _apart(sorted((-l1, -l2)), right)):
            continue
        # wa_products_added: the determinant as ad + bc, which gives other roots, or none (then the
        # place where that polynomial is nearest to 0, twice)
        added = math.sqrt(max((a + d) ** 2 - 4 * (a * d + b * c), 0))
        if not _apart(sorted(((a + d - added) / 2, (a + d + added) / 2)), right):
            continue
        ok = True
        for lam, v, w in ((l1, v1, v2), (l2, v2, v1)):
            # each eigenvector up to scale.
            # wa_row_for_eigenvector: the first row of W - lambda I, at a right angle to the eigenvector
            ok &= _off_line([a - lam, b], v)
            # wa_sign_not_flipped: (b, a - lambda), the term taken across the equals sign as it is
            ok &= _off_line([b, a - lam], v)
            # wa_left_eigenvector: the null space of (W - lambda I)^T
            ok &= _off_line([c, lam - a], v)
            # wa_eigenvectors_swapped: the eigenvector of the other eigenvalue
            ok &= _off_line(w, v)
        # wa_entries_swapped: (lambda - a, b) for (b, lambda - a); one of the two fields must miss
        ok &= _off_line([l1 - a, b], v1) or _off_line([l2 - a, b], v2)
        if ok:
            out.append(([[a, b], [c, d]], v1, v2))
    return out


def _ahead(c, pair, v1, v2, n) -> list:
    """c1 l1^n v1 + c2 l2^n v2."""
    return [c[0] * pair[0] ** n * v1[k] + c[1] * pair[1] ** n * v2[k] for k in (0, 1)]


def _second_pairs(pair) -> list:
    """The eigenvalues that U may have beside a W with the eigenvalues `pair`: both of them others."""
    return [q for q in dict.fromkeys(PAIRS) if q[0] != pair[0] and q[1] != pair[1]]


def _corners(pair, v1, v2) -> list:
    """Every (x0, c, mu) for a warp with these eigenvalues and eigenvectors: x0 = c1 v1 + c2 v2, and
    mu the eigenvalues of U."""
    n = FRAMES
    det = v1[0] * v2[1] - v2[0] * v1[1]
    out = []
    sizes = [s for s in range(-COORDINATE, COORDINATE + 1) if s]
    for c1, c2 in itertools.product(sizes, repeat=2):
        if abs(c1) == abs(c2):           # wa_order_swapped needs two different numbers; wa_weights_forgotten not (1, 1)
            continue
        c = [c1, c2]
        x0 = [c1 * v1[k] + c2 * v2[k] for k in (0, 1)]
        if 0 in x0 or max(map(abs, x0)) > CORNER:
            continue
        # checkpoint 2, the coordinates.
        # wa_coordinates_by_dot: (v1 . x0, v2 . x0), right only for an orthonormal basis
        by_dot = [v1[0] * x0[0] + v1[1] * x0[1], v2[0] * x0[0] + v2[1] * x0[1]]
        # wa_v_instead_of_inverse: V x0 for V^-1 x0
        by_v = [v1[0] * x0[0] + v2[0] * x0[1], v1[1] * x0[0] + v2[1] * x0[1]]
        # wa_order_swapped: (c2, c1)
        if not (_apart(by_dot, c) and _apart(by_v, c) and _apart([c2, c1], c)):
            continue
        for mu in _second_pairs(pair):
            m1, m2 = mu
            ahead = _ahead(c, mu, v1, v2, n)
            if max(map(abs, ahead)) > MAX_AHEAD or min(map(abs, ahead)) == 0:
                continue
            x1 = _ahead(c, mu, v1, v2, 1)
            if max(map(abs, x1)) > MAX_NEXT:
                continue
            # U = V diag(mu) V^-1, which the pages do not show, but which a learner may work out
            U = [[Fraction(m1 * v1[0] * v2[1] - m2 * v2[0] * v1[1], det), Fraction((m2 - m1) * v1[0] * v2[0], det)],
                 [Fraction((m1 - m2) * v1[1] * v2[1], det), Fraction(m2 * v1[0] * v2[1] - m1 * v2[0] * v1[1], det)]]
            # checkpoint 2, the corner n frames ahead.
            wrongs = [
                _ahead(c, pair, v1, v2, n),                                       # wa_old_eigenvalues: W^n x0
                [n * y for y in x1],                                              # wa_lambda_times_n: n U x0
                _ahead(c, mu, v1, v2, n - 1),                                     # wa_one_step_off
                _apply([[e ** n for e in row] for row in U], x0),                 # wa_powers_of_entries
                [c1 * m1 ** n, c2 * m2 ** n],                                     # wa_not_brought_back
                _ahead([1, 1], mu, v1, v2, n),                                    # wa_weights_forgotten
                _ahead(c, (m2, m1), v1, v2, n),                                   # wa_powers_swapped
                [m1 ** n * x0[0], m2 ** n * x0[1]],                               # wa_no_change_of_basis
                [c1 * m1 ** n * v1[k] for k in (0, 1)],                           # wa_first_piece_only
            ]
            if m2 < 0:
                # the sign of an odd power dropped. It has no file under wrong/: where both eigenvalues
                # are positive it is the right answer. On a variant with a negative one it must not pass
                wrongs.append(_ahead(c, (m1, -m2), v1, v2, n))
            if all(_apart(w, ahead) for w in wrongs):
                out.append((x0, c, mu))
    return out


def _warp(draw, index: int, seen: set) -> dict:
    pair = PAIRS[index % len(PAIRS)]
    candidates = _warps(pair)
    order = [int(k) for k in draw.permutation(len(candidates))]
    # a warp whose mirror images have come least often first
    order.sort(key=lambda k: _count(seen, ("kind", _kind(*_flat(candidates[k][0])))))
    for pick in order:
        W, v1, v2 = candidates[pick]
        if ("W", tuple(_flat(W))) in seen:
            continue
        corners = _corners(pair, v1, v2)
        spots = [int(k) for k in draw.permutation(len(corners))]
        # the eigenvalues of U that have come least often first
        spots.sort(key=lambda k: _count(seen, ("mu", corners[k][2])))
        for spot in spots:
            x0, c, mu = corners[spot]
            if ("c", pair, tuple(c)) in seen or ("c", pair, (-c[0], -c[1])) in seen:
                continue
            seen.update({("W", tuple(_flat(W))), ("c", pair, tuple(c))})
            _add(seen, ("kind", _kind(*_flat(W))))
            _add(seen, ("mu", mu))
            return {"W": W, "mu": list(mu), "x0": x0, "n": FRAMES, "signs": "stretch" if pair[1] > 0 else "flip"}
    raise ValueError(f"no warp left for variant {index}")


def _count(seen: set, key: tuple) -> int:
    """How many variants so far have this key (kept as key + (0,), key + (1,), ...)."""
    n = 0
    while key + (n,) in seen:
        n += 1
    return n


def _add(seen: set, key: tuple) -> None:
    seen.add(key + (_count(seen, key),))


# ------------------------------------------------------------------ checkpoints 3 and 5: the structure tensor

def _steps(a, b, c):
    """M^2 (1, 0) without its common factor, M times that, and the Rayleigh quotient of the two."""
    z2 = _primitive([a * a + b * b, b * (a + c)])
    y = [a * z2[0] + b * z2[1], b * z2[0] + c * z2[1]]
    return z2, y, Fraction(z2[0] * y[0] + z2[1] * y[1], z2[0] ** 2 + z2[1] ** 2)


_TENSORS = None
REJECTED: dict = {}     # how many tensors each rule kept out, for whoever tunes the rules


def _tensors() -> dict:
    """{family: [((a, b, c), [windows])]}: every structure tensor a variant may have, with the
    windows of three gradients that give it, in a fixed order."""
    global _TENSORS
    if _TENSORS is not None:
        return _TENSORS
    box = range(-GRADIENT, GRADIENT + 1)
    rows = [(x, y) for x in box for y in box if (x, y) != (0, 0)]
    found: dict = {}
    for g in itertools.combinations(rows, 3):
        # no two gradients on one line: three different arrows in the picture
        if any(p[0] * q[1] == p[1] * q[0] for p, q in itertools.combinations(g, 2)):
            continue
        # the three do not all lie along the axes
        if sum(0 in r for r in g) > 2:
            continue
        a, b, c = sum(x * x for x, _ in g), sum(x * y for x, y in g), sum(y * y for _, y in g)
        if b == 0 or max(a, c) > MAX_TENSOR or (a, b, b, c) in TAKEN:
            continue
        found.setdefault((a, b, c), []).append(g)
    out: dict = {}
    for (a, b, c), windows in sorted(found.items()):
        roots = _whole_roots(a + c, a * c - b * b)
        if roots is None or roots[1] < 2:      # wa_no_eigenvalue needs lam1 not 1; a patch with a second direction
            continue
        l1, l2 = roots
        v1, v2 = _primitive([b, l1 - a]), _primitive([b, l2 - a])
        family = "-".join(str(s) for s in sorted(map(abs, v1)))
        if family not in FAMILIES:
            continue
        n = v1[0] ** 2 + v1[1] ** 2
        q1, q2 = [x / math.sqrt(n) for x in v1], [x / math.sqrt(n) for x in v2]
        L1 = [[Fraction(l1 * v1[i] * v1[j], n) for j in (0, 1)] for i in (0, 1)]
        L2 = [[Fraction(l2 * v2[i] * v2[j], n) for j in (0, 1)] for i in (0, 1)]
        M = [[a, b], [b, c]]
        z1 = [a, b]
        full = [a * a + b * b, b * (a + c)]                                # M^2 (1, 0) as it comes
        z2, y, rq = _steps(a, b, c)
        # hand work, and a quotient that two steps have brought most of the way: nearer to lam1 than to lam2
        if max(map(abs, z2)) > MAX_STEP or 2 * rq <= l1 + l2:
            continue
        z3 = _apply(M, z2)
        rules = {
            # checkpoint 3.
            "wa_diagonal_entries": _apart(sorted((a, c)), sorted((l1, l2))),
            "wa_not_normalised": _off_sign(v1, q1) and _off_sign(v2, q2),
            "wa_divided_by_sum": _off_sign([x / (abs(v1[0]) + abs(v1[1])) for x in v1], q1),
            "wa_smaller_first": _off_sign(q2, q1),
            "wa_swapped_without_sign": _off_sign([q1[1], q1[0]], q2),
            "wa_outer_not_divided": _apart([[l1 * v1[i] * v1[j] for j in (0, 1)] for i in (0, 1)], L1),
            "wa_divided_once": _apart([[l1 * v1[i] * v1[j] / math.sqrt(n) for j in (0, 1)] for i in (0, 1)], L1),
            "wa_no_eigenvalue": _apart([[Fraction(v1[i] * v1[j], n) for j in (0, 1)] for i in (0, 1)], L1),
            "wa_layer_of_smaller": _apart(L2, L1),
            "wa_layer_from_column": _apart([[a, 0], [b, 0]], L1),
            # checkpoint 5. The vector is compared up to scale, the quotient as a number.
            "wa_exact_eigenvalue": _apart([l1], [rq], gap=QUOTIENT_GAP),
            "wa_rayleigh_not_divided": _apart([_dot(full, _apply(M, full))], [rq]) and _apart([_dot(z2, y)], [rq]),
            "wa_divided_by_length": (_apart([_dot(full, _apply(M, full)) / math.hypot(*full)], [rq])
                                     and _apart([_dot(z2, y) / math.hypot(*z2)], [rq])),
            # M (1, 0) and M^3 (1, 0): the direction is off
            "wa_one_step_off": _off_line(z1, z2),
            "wa_one_step_more": _off_line(z3, z2, gap=QUOTIENT_GAP),
            "wa_powers_of_entries": _off_line([a * a, b * b], z2),
            # the eigenvector of checkpoint 3 itself, typed as z_2: two steps have not reached its line
            "wa_exact_eigenvector": _off_line(v1, z2),
            "wa_ratio_of_entries": _apart([Fraction(y[0], z2[0])], [rq], gap=QUOTIENT_GAP),
            "wa_ratio_of_lengths": _apart([math.hypot(*y) / math.hypot(*z2)], [rq], gap=ESTIMATE_GAP),
        }
        for name, passed in rules.items():
            if not passed:
                REJECTED[name] = REJECTED.get(name, 0) + 1
        # wa_strongest_gradient: the direction of the longest gradient taken for q_1. It depends on the
        # window, not on M alone
        windows = [g for g in windows if not _strongest_on(g, q1, q2)]
        if all(rules.values()) and windows:
            out.setdefault(family, []).append(((a, b, c), windows))
    _TENSORS = out
    return out


def _strongest_on(g, q1, q2) -> bool:
    """Whether a longest gradient of the window lies along one of the two unit eigenvectors."""
    most = max(_dot(r, r) for r in g)
    longest = [[x / math.sqrt(most) for x in r] for r in g if _dot(r, r) == most]
    return any(not _off_sign(r, q) for r in longest for q in (q1, q2))


def _dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def _tensor(draw, index: int, seen: set) -> dict:
    family = FAMILIES[index % len(FAMILIES)]
    candidates = _tensors()[family]
    order = [int(k) for k in draw.permutation(len(candidates))]
    order.sort(key=lambda k: _count(seen, ("M kind", _kind(candidates[k][0][0], candidates[k][0][1],
                                                              candidates[k][0][1], candidates[k][0][2]))))
    for pick in order:
        (a, b, c), windows = candidates[pick]
        g = math.gcd(a, b, c)
        ray = ("M", a // g, b // g, c // g)       # a multiple of M has the same directions and the same z_2
        if ray in seen:
            continue
        g = windows[int(draw.integers(len(windows)))]
        g = [list(g[int(k)]) for k in draw.permutation(3)]
        seen.add(ray)
        _add(seen, ("M kind", _kind(a, b, b, c)))
        seen.add(("tensor kind", _kind(a, b, b, c)))
        return {"G": g, "M": [[a, b], [b, c]], "family": family}
    raise ValueError(f"no tensor left for variant {index}")


# ------------------------------------------------------------------ checkpoint 4: the form of a later frame

_FORMS = None


def _forms() -> list:
    """Every ((a, b, c), [k, ...]) a variant may have for the matching error, in a fixed order."""
    global _FORMS
    if _FORMS is not None:
        return _FORMS
    out = _FORMS = []
    for a, c in itertools.product(range(2, MAX_FORM + 1), repeat=2):
        for b in range(-MAX_FORM, MAX_FORM + 1):
            if b == 0 or a * c - b * b <= 0 or (a, b, b, c) in TAKEN:
                continue
            roots = _whole_roots(a + c, a * c - b * b)
            if roots is None or roots[1] < 2:
                continue
            l1, l2 = roots
            if not MIN_RATIO <= Fraction(l1, l2) <= MAX_RATIO:
                continue
            # checkpoint 4, the matrix and the smallest error.
            # wa_cross_term_not_halved (2b in each corner) and wa_third_value_for_entry (E(1, 1) there)
            ok = _apart([2 * b], [b]) and _apart([a + 2 * b + c], [b])
            # wa_diagonal_for_smallest (the smaller of a and c) and wa_largest_for_smallest
            ok &= _apart([min(a, c)], [l2]) and _apart([l1], [l2])
            # wa_cross_term_not_halved again: the smaller eigenvalue of the matrix with 2b in its
            # corners, which need not be whole; it must miss too
            t, dt = a + c, a * c - 4 * b * b
            ok &= _apart([(t - math.sqrt(t * t - 4 * dt)) / 2], [l2])
            if not ok:
                continue
            levels = []
            step = l1 * l2 // math.gcd(l1, l2)
            for k in range(step, min(MAX_LEVEL, MAX_LONG * MAX_LONG * l2) + 1, step):
                # k / lam2 and k / lam1 are whole, and one of the two roots at least is whole
                if not (_square(Fraction(k, l1)) or _square(Fraction(k, l2))):
                    continue
                # wa_half_axes_are_roots: sqrt(lam1) and sqrt(lam2) are the half-axes at the level lam1 lam2
                if k == l1 * l2:
                    continue
                long, short = math.sqrt(k / l2), math.sqrt(k / l1)
                half = [long, short]
                wrongs = [
                    [short, long],                               # wa_short_first
                    [l1, l2], [l2, l1],                          # wa_half_axes_are_eigenvalues, either way
                    [math.sqrt(l1), math.sqrt(l2)],              # wa_half_axes_are_roots
                    [1 / math.sqrt(l2), 1 / math.sqrt(l1)],      # wa_k_forgotten
                    [k / l2, k / l1],                            # wa_root_forgotten
                    [2 * long, 2 * short],                       # wa_whole_axes
                    [math.sqrt(k * l1), math.sqrt(k * l2)],      # wa_multiplied_by_eigenvalue: sqrt(k lam)
                    [math.sqrt(k / a), math.sqrt(k / c)],        # wa_half_axes_from_diagonal, either order
                    [math.sqrt(k / c), math.sqrt(k / a)],
                ]
                if all(_apart(w, half) for w in wrongs):
                    levels.append(k)
            if levels:
                out.append(((a, b, c), levels))
    return out


def _form(draw, index: int, seen: set) -> dict:
    candidates = _forms()
    for pick in draw.permutation(len(candidates)):
        (a, b, c), levels = candidates[int(pick)]
        kind = _kind(a, b, b, c)
        if ("N kind", kind) in seen or ("tensor kind", kind) in seen:
            continue
        if (a == c) != (index % EQUAL_DIAGONALS == 2):
            continue
        k = levels[int(draw.integers(min(2, len(levels))))]     # one of the two lowest levels
        seen.add(("N kind", kind))
        return {"E10": a, "E01": c, "E11": a + 2 * b + c, "k": k}
    raise ValueError(f"no form left for variant {index}")


# ------------------------------------------------------------------ drawing the thirty together

def _answers(v) -> list:
    """Every number that a right answer of this variant holds, in all five checkpoints."""
    (a, b), (c, d) = v["W"]
    l1, l2 = _whole_roots(a + d, a * d - b * c)
    v1, v2 = _primitive([b, l1 - a]), _primitive([b, l2 - a])
    x0, det = v["x0"], v1[0] * v2[1] - v2[0] * v1[1]
    coordinates = [Fraction(v2[1] * x0[0] - v2[0] * x0[1], det), Fraction(v1[0] * x0[1] - v1[1] * x0[0], det)]
    (ma, mb), (_, mc) = v["M"]
    m1, m2 = _whole_roots(ma + mc, ma * mc - mb * mb)
    u1 = _primitive([mb, m1 - ma])
    size = _dot(u1, u1)
    z2, _, rq = _steps(ma, mb, mc)
    na, nc = v["E10"], v["E01"]
    nb = (v["E11"] - na - nc) // 2
    n1, n2 = _whole_roots(na + nc, na * nc - nb * nb)
    return [l1, l2, *v1, *v2,
            *coordinates, *_ahead(coordinates, v["mu"], v1, v2, v["n"]),
            m1, m2, *(x / math.sqrt(size) for x in u1), *(Fraction(m1 * x * y, size) for x in u1 for y in u1),
            na, nb, nc, n2, math.sqrt(v["k"] / n2), math.sqrt(v["k"] / n1),
            *z2, rq]


def _checks(variants) -> None:
    """What the pages promise of every variant."""
    for i, v in enumerate(variants):
        (a, b), (c, d) = v["W"]
        assert (a, b, c, d) not in TAKEN and b != c and b * c != 0, i
        assert not set(_whole_roots(a + d, a * d - b * c)) >= set(v["mu"]), i
        (ma, mb), (_, mc) = v["M"]
        assert (ma, mb, mb, mc) not in TAKEN, i
        nb = (v["E11"] - v["E10"] - v["E01"]) // 2
        assert (v["E10"], nb, nb, v["E01"]) not in TAKEN, i
        assert _kind(v["E10"], nb, nb, v["E01"]) != _kind(ma, mb, mb, mc), i
        # no example of typing is an answer, up to sign (an eigenvector or z_2 up to scale: 5/sqrt(41)
        # and the like are single numbers there, and the learner types whole ones)
        assert all(_apart([abs(x)], [example], gap=1) for x in _answers(v) for example in EXAMPLES), i
        assert sorted(map(abs, _steps(ma, mb, mc)[0])) != [2, 5], i      # the vector in the worked quotient


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        first = [{**_warp(draw, i, seen), **_tensor(draw, i, seen)} for i in range(COUNT)]
        # the forms last: none of them is the tensor of a variant, mirror images included
        _ALL = [{**v, **_form(draw, i, seen)} for i, v in enumerate(first)]
        _checks(_ALL)
    return _ALL[index]
