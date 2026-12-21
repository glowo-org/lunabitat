"""Variants of orthogonality-gate (F-011): one square marker in front of a camera per attempt.

The marker is seen twice: in the image, as a parallelogram (checkpoints 1 and 2), and in space, as a
frame in camera coordinates, x right, y down, z forward (checkpoints 3 and 4).

    checkpoint 1   the marker's corner is at the pixel `o`, and its two edges from there are the
                   vectors `e1`, `e2` of the image (y down). `given` says how the page tells them:
                   "edges" (o, e1, e2 as they are) or "corners" (the three pixels `corners` = o,
                   o + e1, o + e2). Marker coordinates count whole edges from o. Asked: the marker
                   coordinates of the pixel `q`, the solution of E c = q - o, and the pixel of the
                   marker point `at`, o + at[0] e1 + at[1] e2.
    checkpoint 2   `map`: a linear map told in marker coordinates, its matrix there `D` (by `kind`:
                   a quarter turn, a mirror image in an edge, the two edges exchanged, a stretch
                   along the edges). Asked: its matrix on pixel offsets from o, E D E^-1. Then a
                   second marker with the edges `f1`, `f2`, and a vector of the image by its
                   coordinates `w` in the basis e1, e2. Asked: its coordinates in the basis f1, f2,
                   F^-1 E w.
    checkpoint 3   `a1`, `a2`: the directions of the marker's two edges in camera coordinates, as a
                   noisy homography gives them: not of one length, not at a right angle. Asked: the
                   rotation with the columns q1, q2, q1 x q2 that Gram-Schmidt makes of them, and
                   the triangular factor T with [a1 a2] = [q1 q2] T.
    checkpoint 4   `pose`: that rotation R (which the page shows) and a translation `v`. In the mode
                   "into" the pose reads X_cam = R X_marker + t and v is t, the marker's corner in
                   camera coordinates; asked: the camera's place in marker coordinates, -R^T t. In
                   the mode "centre" it reads X_cam = R (X_marker - C) and v is C, the camera's place
                   in marker coordinates; asked: the marker's corner in camera coordinates, -R C. In
                   both, `P` is a point in camera coordinates and its marker coordinates are asked:
                   R^T (P - t), which is R^T P + C.

What the index decides, so that every mode gets its share of the 30 variants:

- index % 2: `given`, edges or corners;
- (index // 2) % 4: the kind of the map, turn, mirror, swap or stretch (8, 8, 8 and 6 variants);
  within a kind, in turn, its two senses, its two edges, or its factors (STRETCHES);
- index % 3: the denominator of the rotation, 3, 7 or 9;
- (index // 8) % 2: the mode of the pose, into (16 variants) or centre (14).

How the numbers stay exact. In the image everything is whole or a fraction over det E or det F,
which have the sizes 2 to 6. In space the pair a1, a2 is A = Q T read backwards: Q holds the first
two columns of a rotation with entries over 3, 7 or 9, and T is upper triangular with whole entries
and a positive diagonal, so every length and every dot product of Gram-Schmidt is whole. The
translation and the point are whole vectors that the rotation sends to whole vectors both ways.

One marker, so the two halves agree as far as a reader can see: the marker faces the camera (the
third column of R points towards it, and the camera is in front of the marker's face, at least
about 27 degrees above the sheet), so its edges turn the same way on every page (det E < 0, with y
down); e1, e2 point within LEAN degrees of the first two entries of a1, a2, the directions in which
those edges are seen (the after page of checkpoint 3 says so); and in the image the marker is not a
sliver (SQUARE). The second marker faces the camera too (det F < 0). The marker's corner is in
front of the camera and in view, and so is the point P, which is above the marker's face.

A part is redrawn until nothing is degenerate, the work stays light by hand, and every wrong answer
of every checkpoint misses the reference, by more than GAP times the form's tolerance, in every
field it gets wrong. The rule that rejects each one stands next to its name below. In particular
E^-1 D E is never E D E^-1 (a mirror image is its own inverse, so that needs a rule) and differs
from it on e1, where the after page tests it; no basis is orthogonal; R is not symmetric; and the
answer of checkpoint 4's first field is never the given vector with its entries moved or their
signs changed.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share a basis of the image (E or F, up to the order and the signs of its
vectors), a rotation, a factor T up to the sign of t12, or the sizes of a translation. `rng` is not
used.

No basis and no rotation is one that a practice problem of the block uses (PRACTICE_BASES: *A Grid
of Your Own*, *Same Map, Other Axes*; PRACTICE_ROTATIONS: *Same Map, Other Axes*, *The Transpose
Leads Back*, *Six Numbers, One Rotation*, and their transposes). They are written out, so that this
file reads no other problem.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. It holds the givens only; what the after pages show is worked out by figures.py's show().
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261221
TOLERANCE = 1e-4   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100          # a wrong field misses by more than GAP times that
IMAGE = (32, 24)   # the image: every pixel a page names lies inside it, 1 from the edge
ENTRY = 5          # largest size of an entry of an edge in the image
DETS = (2, 3, 4, 5, 6)   # sizes of det E and det F
SQUARE = 0.3       # the marker in the image: its area over the square on its longer edge, at least
LEAN = 20          # degrees: how far e1, e2 may point from the first two entries of a1, a2
DENS = [3, 7, 9]
TRIES = 20000      # markers tried for one variant before the generator gives up (it never hangs)
KINDS = ["turn", "mirror", "swap", "stretch"]
TURNS = [[[0, -1], [1, 0]], [[0, 1], [-1, 0]]]       # (1, 0) -> (0, 1), and the other sense
MIRRORS = [[[1, 0], [0, -1]], [[-1, 0], [0, 1]]]     # in the first edge, in the second
SWAP = [[0, 1], [1, 0]]
STRETCHES = [(2, 1), (1, 3), (3, 2), (1, 2), (3, 1), (2, 3)]
HALVES = [Fraction(n, 2) for n in (-4, -3, -2, -1, 1, 3, 4, 5, 6)]   # coordinates of the marker point

# the bases (first vector, second vector) and the rotations (nine numerators, row by row) that the
# practice problems of the block show
PRACTICE_BASES = {
    ((-4, 1), (-2, -1)), ((-3, -2), (0, -1)), ((-3, 0), (1, 2)), ((-3, 1), (-2, 2)), ((-3, 2), (-1, 2)), ((-2,
    -2), (-1, -4)), ((-2, -2), (-1, 2)), ((-2, -2), (0, -1)), ((-2, -2), (4, 1)), ((-2, -1), (-2, -3)), ((-2,
    -1), (2, 3)), ((-2, 0), (-1, 1)), ((-2, 0), (1, -3)), ((-2, 0), (2, 2)), ((-2, 1), (-4, -1)), ((-2, 1), (-1,
    -1)), ((-2, 1), (0, 3)), ((-2, 2), (-1, 0)), ((-1, -2), (1, -4)), ((-1, -2), (2, -2)), ((-1, -2), (4, 2)),
    ((-1, -1), (1, -2)), ((-1, -1), (3, -1)), ((-1, 0), (-3, 3)), ((-1, 0), (-2, -3)), ((-1, 0), (-2, -2)),
    ((-1, 0), (-1, -2)), ((-1, 1), (-1, -2)), ((-1, 2), (-1, -3)), ((-1, 2), (4, -2)), ((-1, 3), (-1, -1)),
    ((-1, 3), (1, 2)), ((-1, 3), (2, -2)), ((0, -1), (-3, 3)), ((0, -1), (1, -2)), ((0, 1), (2, 2)), ((0, 2),
    (-2, 1)), ((0, 2), (1, -1)), ((0, 2), (1, 1)), ((0, 3), (2, 2)), ((1, -4), (-2, 2)), ((1, -2), (-3, 0)),
    ((1, 0), (2, -2)), ((1, 1), (-2, 1)), ((1, 1), (4, 1)), ((1, 2), (1, 0)), ((2, -4), (-1, 0)), ((2, -1), (-2,
    -2)), ((2, -1), (0, -1)), ((2, -1), (1, -3)), ((2, 0), (-2, 1)), ((2, 0), (-1, -2)), ((2, 0), (2, 3)), ((2,
    1), (-2, -4)), ((2, 1), (-2, 2)), ((2, 1), (-1, 1)), ((2, 1), (2, 0)), ((3, 0), (-3, -2)), ((3, 1), (2,
    -1)), ((3, 2), (1, 2)), ((4, -1), (-2, 2)), ((4, -1), (1, -1)),
}
PRACTICE_ROTATIONS = {
    (-7, -4, -4, 4, 1, -8, 4, -8, 1), (-7, 4, 4, -4, 1, -8, -4, -8, 1), (-6, -3, -2, 2, -6, 3, -3, 2, 6), (-6,
    -3, -2, 3, -2, -6, 2, -6, 3), (-6, -3, 2, 3, -2, 6, -2, 6, 3), (-6, -2, -3, 2, 3, -6, 3, -6, -2), (-6, -2,
    3, 2, 3, 6, -3, 6, -2), (-6, 2, -3, 3, 6, -2, 2, -3, -6), (-6, 2, 3, -2, 3, -6, -3, -6, -2), (-4, -8, -1, 4,
    -1, -8, 7, -4, 4), (-4, -8, 1, -4, 1, -8, 7, -4, -4), (-4, -7, -4, -8, 4, 1, 1, 4, -8), (-4, -7, 4, -1, -4,
    -8, 8, -4, 1), (-4, -7, 4, 1, 4, 8, -8, 4, -1), (-4, -4, -7, -8, 1, 4, -1, 8, -4), (-4, -1, -8, 7, 4, -4, 4,
    -8, -1), (-4, -1, 8, 7, 4, 4, -4, 8, -1), (-4, 4, -7, -8, -1, 4, 1, 8, 4), (-4, 8, -1, 7, 4, 4, 4, 1, -8),
    (-4, 8, 1, -4, -1, -8, -7, -4, 4), (-3, -6, -2, -2, 3, -6, 6, -2, -3), (-3, -6, 2, 2, -3, -6, 6, -2, 3),
    (-3, -6, 2, 6, -2, 3, -2, 3, 6), (-3, -2, -6, -6, 3, 2, 2, 6, -3), (-3, -2, -6, 6, -3, -2, -2, -6, 3), (-3,
    2, 6, -2, 6, -3, -6, -3, -2), (-3, 6, -2, -2, -3, -6, -6, -2, 3), (-3, 6, 2, 2, 3, -6, -6, -2, -3), (-2, -6,
    -3, -6, 3, -2, 3, 2, -6), (-2, -6, -3, 6, -3, 2, -3, -2, 6), (-2, -6, 3, -3, -2, -6, 6, -3, -2), (-2, -3,
    -6, 6, 2, -3, 3, -6, 2), (-2, -3, 6, -3, 6, 2, -6, -2, -3), (-2, -3, 6, 3, -6, -2, 6, 2, 3), (-2, -2, -1, 1,
    -2, 2, -2, 1, 2), (-2, -2, -1, 2, -1, -2, 1, -2, 2), (-2, -2, 1, -1, 2, 2, -2, 1, -2), (-2, -2, 1, 1, -2,
    -2, 2, -1, 2), (-2, -1, -2, 1, 2, -2, 2, -2, -1), (-2, -1, -2, 2, -2, -1, -1, -2, 2), (-2, -1, 2, 2, -2, 1,
    1, 2, 2), (-2, 1, -2, 2, 2, -1, 1, -2, -2), (-2, 1, 2, -1, 2, -2, -2, -2, -1), (-2, 1, 2, 2, 2, 1, -1, 2,
    -2), (-2, 2, -1, -1, -2, -2, -2, -1, 2), (-2, 2, 1, -1, -2, 2, 2, 1, 2), (-2, 3, -6, -3, -6, -2, -6, 2, 3),
    (-2, 3, 6, -6, 2, -3, -3, -6, 2), (-2, 3, 6, -3, -6, 2, 6, -2, 3), (-2, 6, -3, 3, -2, -6, -6, -3, -2), (-2,
    6, -3, 6, 3, 2, 3, -2, -6), (-2, 6, 3, -6, -3, 2, 3, -2, 6), (-1, -8, -4, -4, 4, -7, 8, 1, -4), (-1, -8, 4,
    4, -4, -7, 8, 1, 4), (-1, -8, 4, 8, 1, 4, -4, 4, 7), (-1, -4, -8, 8, -4, 1, -4, -7, 4), (-1, -4, 8, -8, 4,
    1, -4, -7, -4), (-1, -2, -2, -2, 2, -1, 2, 1, -2), (-1, -2, 2, 2, -2, -1, 2, 1, 2), (-1, 2, 2, -2, -2, 1, 2,
    -1, 2), (-1, 2, 2, -2, 1, -2, -2, -2, 1), (-1, 4, 8, 8, 4, -1, -4, 7, -4), (-1, 8, -4, 4, 4, 7, 8, -1, -4),
    (1, -8, -4, 4, 4, -7, 8, -1, 4), (1, -8, -4, 8, -1, 4, -4, -4, 7), (1, -8, 4, -4, -4, -7, 8, -1, -4), (1,
    -8, 4, 4, 4, 7, -8, 1, 4), (1, -8, 4, 8, -1, -4, 4, 4, 7), (1, -4, 8, -4, 7, 4, -8, -4, -1), (1, -4, 8, 8,
    4, 1, -4, 7, 4), (1, -2, -2, -2, 1, -2, 2, 2, -1), (1, -2, 2, -2, 1, 2, -2, -2, -1), (1, 2, -2, -2, -1, -2,
    -2, 2, 1), (1, 2, -2, -2, 2, 1, 2, 1, 2), (1, 2, 2, -2, 2, -1, -2, -1, 2), (1, 4, -8, -8, 4, 1, 4, 7, 4),
    (1, 4, -8, 4, 7, 4, 8, -4, -1), (1, 8, -4, 8, 1, 4, 4, -4, -7), (1, 8, 4, -4, 4, -7, -8, -1, 4), (2, -6, -3,
    3, -2, 6, -6, -3, 2), (2, -6, 3, -3, 2, 6, -6, -3, -2), (2, -6, 3, 3, -2, -6, 6, 3, 2), (2, -6, 3, 6, 3, 2,
    -3, 2, 6), (2, -3, -6, -6, 2, -3, 3, 6, -2), (2, -3, -6, 6, -2, 3, -3, -6, 2), (2, -3, 6, 3, 6, 2, -6, 2,
    3), (2, -2, -1, 1, 2, -2, 2, 1, 2), (2, -2, -1, 2, 1, 2, -1, -2, 2), (2, -2, 1, -2, -1, 2, -1, -2, -2), (2,
    -2, 1, -1, -2, -2, 2, 1, -2), (2, -2, 1, 1, 2, 2, -2, -1, 2), (2, -2, 1, 2, 1, -2, 1, 2, 2), (2, -1, -2, -2,
    -2, -1, -1, 2, -2), (2, -1, -2, 2, 2, 1, 1, -2, 2), (2, -1, 2, 1, -2, -2, 2, 2, -1), (2, 1, -2, 1, 2, 2, 2,
    -2, 1), (2, 1, -2, 2, -2, 1, -1, -2, -2), (2, 1, 2, -2, 2, 1, -1, -2, 2), (2, 1, 2, -1, -2, 2, 2, -2, -1),
    (2, 1, 2, 2, -2, -1, 1, 2, -2), (2, 2, -1, -1, 2, 2, 2, -1, 2), (2, 2, -1, 1, -2, -2, -2, 1, -2), (2, 2, 1,
    -2, 1, 2, 1, -2, 2), (2, 2, 1, -1, 2, -2, -2, 1, 2), (2, 2, 1, 1, -2, 2, 2, -1, -2), (2, 3, 6, -6, -2, 3, 3,
    -6, 2), (2, 6, -3, 3, 2, 6, 6, -3, -2), (3, -6, -2, -6, -2, -3, 2, 3, -6), (3, -2, -6, -6, -3, -2, -2, 6,
    -3), (3, -2, 6, 2, -6, -3, 6, 3, -2), (3, 2, -6, -6, 3, -2, 2, 6, 3), (3, 2, 6, 6, -3, -2, 2, 6, -3), (3, 6,
    -2, -6, 2, -3, -2, 3, 6), (3, 6, -2, 2, -3, -6, -6, 2, -3), (3, 6, -2, 6, -2, 3, 2, -3, -6), (3, 6, 2, -2,
    3, -6, -6, 2, 3), (3, 6, 2, 6, -2, -3, -2, 3, -6), (4, -8, -1, 4, 1, 8, -7, -4, 4), (4, -8, 1, 4, 1, -8, 7,
    4, 4), (4, -7, -4, -1, 4, -8, 8, 4, 1), (4, -7, -4, 8, 4, 1, 1, -4, 8), (4, -7, 4, -1, 4, 8, -8, -4, 1), (4,
    -4, -7, 8, 1, 4, -1, -8, 4), (4, -1, -8, -7, 4, -4, 4, 8, 1), (4, -1, 8, -7, 4, 4, -4, -8, 1), (4, 1, 8, -7,
    -4, 4, 4, -8, -1), (4, 4, -7, 8, -1, 4, 1, -8, -4), (4, 4, 7, -8, 1, 4, 1, -8, 4), (4, 7, -4, -1, -4, -8,
    -8, 4, -1), (6, -2, -3, -3, -6, -2, -2, 3, -6), (6, -2, -3, 2, -3, 6, -3, -6, -2), (6, 2, 3, 2, 3, -6, -3,
    6, 2), (6, 3, 2, 3, -2, -6, -2, 6, -3), (7, -4, 4, -4, 1, 8, -4, -8, -1), (7, -4, 4, 4, -1, -8, 4, 8, 1),
    (7, 4, -4, 4, 1, 8, 4, -8, -1), (8, 4, 1, -4, 7, 4, 1, -4, 8),
}


# ------------------------------------------------------------------ helpers

def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(float(w) - float(r)) > GAP * TOLERANCE * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right), strict=True))


def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _T(A):
    return [list(r) for r in zip(*A)]


def _add(u, v):
    return [a + b for a, b in zip(u, v)]


def _sub(u, v):
    return [a - b for a, b in zip(u, v)]


def _neg(u):
    return [-a for a in u]


def _cols(*columns):
    """A matrix (a list of rows) from its columns."""
    return [list(r) for r in zip(*columns)]


def _det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def _adj2(M):
    (a, b), (c, d) = M
    return [[d, -b], [-c, a]]


def _inv2(M):
    det = Fraction(_det2(M))
    return [[v / det for v in row] for row in _adj2(M)]


def _unit(v):
    n = math.sqrt(_dot(v, v))
    return [x / n for x in v]


def _less(v, c, q):
    """v - c q."""
    return [a - c * b for a, b in zip(v, q)]


def _root(n: int):
    r = math.isqrt(n)
    return r if r * r == n else None


def _lead(v):
    """A vector or its opposite: the one whose first entry that is not zero is positive."""
    return tuple(v) if next(x for x in v if x) > 0 else tuple(-x for x in v)


def _basis_key(u, v):
    return tuple(sorted((_lead(u), _lead(v))))


def _practice_basis(u, v) -> bool:
    """Whether the matrix with the columns u, v, or its transpose, is a practice problem's."""
    return (tuple(u), tuple(v)) in PRACTICE_BASES or ((u[0], v[0]), (u[1], v[1])) in PRACTICE_BASES


def _to_segment(p, a, b) -> float:
    """The distance from the point p to the segment from a to b, in the plane."""
    p, a, b = ([float(x) for x in v] for v in (p, a, b))
    d = [b[0] - a[0], b[1] - a[1]]
    k = max(0.0, min(1.0, ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1]) / ((d[0] ** 2 + d[1] ** 2) or 1.0)))
    return math.hypot(p[0] - a[0] - k * d[0], p[1] - a[1] - k * d[1])


def _small(values, den: int, size) -> bool:
    return all(Fraction(v).denominator <= den and abs(Fraction(v)) <= size for v in _flat(values))


# ------------------------------------------------------------------ the marker in space

AXIS_COS2 = math.cos(math.radians(18)) ** 2


def _off_axes(v) -> bool:
    """Whether v stands at least 18 degrees from every coordinate axis, so that no drawing puts it
    over an axis, or its name beside the axis's."""
    return max(x * x for x in v) <= AXIS_COS2 * _dot(v, v)


def _rotations() -> dict:
    """{den: [N, ...]}: the rotations N / den of space with whole N, from whole quaternions, that a
    marker may have: no zero entry; not symmetric (a half turn is its own inverse, and
    wa_not_transposed would pass); the third column, the normal of the marker's face, points
    towards the camera (its z entry is negative); and neither N nor its transpose is a practice
    problem's."""
    found = {d: set() for d in DENS}
    for a, b, c, d in itertools.product(range(-3, 4), repeat=4):
        n = a * a + b * b + c * c + d * d
        if n == 0:
            continue
        N = [[a * a + b * b - c * c - d * d, 2 * (b * c - a * d), 2 * (b * d + a * c)],
             [2 * (b * c + a * d), a * a - b * b + c * c - d * d, 2 * (c * d - a * b)],
             [2 * (b * d - a * c), 2 * (c * d + a * b), a * a - b * b - c * c + d * d]]
        g = math.gcd(n, *(abs(v) for v in _flat(N)))
        den = n // g
        if den not in found:
            continue
        N = [[v // g for v in row] for row in N]
        flat, turned = tuple(_flat(N)), tuple(_flat(_T(N)))
        if 0 in flat or flat == turned or N[2][2] >= 0:
            continue
        if flat in PRACTICE_ROTATIONS or turned in PRACTICE_ROTATIONS:
            continue
        found[den].add(flat)
    return {den: [[list(f[0:3]), list(f[3:6]), list(f[6:9])] for f in sorted(s)] for den, s in found.items()}


ROTATIONS = _rotations()


def _pairs(N, den) -> list:
    """Every whole pair a1 = t11 q1, a2 = t12 q1 + t22 q2 with entries up to 9, for the frame N / den:
    [(a1, a2, t11, t12, t22)]."""
    n1, n2 = [row[0] for row in N], [row[1] for row in N]
    out = []
    for t11 in range(den, 13, den):
        a1 = [t11 * x // den for x in n1]
        if max(map(abs, a1)) > 9 or not _off_axes(a1):
            continue
        for t12 in range(-9, 10):
            for t22 in range(2, 9):
                # t12 = 0: a2 is at a right angle to a1 already, nothing to take away. t22 = 1: what is
                # left of a2 is q2 already (wa_not_normalised would pass in that column). Three numbers
                # of three sizes: no entry of T can be taken for another.
                if t12 == 0 or len({t11, abs(t12), t22}) < 3:
                    continue
                a2 = [Fraction(t12 * x + t22 * y, den) for x, y in zip(n1, n2)]
                if any(v.denominator != 1 for v in a2):
                    continue
                a2 = [int(v) for v in a2]
                if max(map(abs, a2)) > 9 or sum(1 for v in a2 if v == 0) > 1 or not _off_axes(a2):
                    continue
                if t22 * t22 < 0.18 * _dot(a2, a2):  # the two edges stand at least about 25 degrees apart
                    continue
                # each edge is seen at a third of its length at least: its direction in the image means something
                if any(v[0] ** 2 + v[1] ** 2 < _dot(v, v) / 9 for v in (a1, a2)):
                    continue
                out.append((a1, a2, t11, t12, t22))
    return out


def _frame_wrongs(a1, a2, t11, t12, t22, N, den) -> bool:
    """Whether every wrong answer of checkpoint 3 misses, in the fields named."""
    q1, q2, q3 = ([row[j] / den for row in N] for j in range(3))
    R = _cols(q1, q2, q3)
    T = [[t11, t12], [0, t22]]
    u2 = _less(a2, t12, q1)
    d, n2 = _dot(a1, a2), math.sqrt(_dot(a2, a2))

    def frame(first, second):
        return _cols(first, second, _cross(first, second))

    def rest(v):
        return math.sqrt(_dot(v, v))

    checks = []
    # wa_projection_not_divided: (a1 . a2) a1 taken away from a2; misses R, and T (a1 . a2 above the diagonal)
    w = _less(a2, d, a1)
    checks += [(frame(q1, _unit(w)), R), ([[t11, d], [0, rest(w)]], T)]
    # wa_divided_once: (a1 . a2 / ||a1||) a1 taken away, ||a1|| times too much; misses R, and T in its corner
    w = _less(a2, d / t11, a1)
    checks += [(frame(q1, _unit(w)), R), ([[t11, t12], [0, rest(w)]], T)]
    # wa_onto_a2: a1 loses its part along a2 (the two change roles); misses R, and T
    w = _less(a1, d / _dot(a2, a2), a2)
    checks += [(frame(q1, _unit(w)), R), ([[t11, d / _dot(a2, a2)], [0, rest(w)]], T)]
    # wa_starts_from_a2: Gram-Schmidt in the other order; misses R, and T (the lengths change places)
    f1 = _unit(a2)
    w = _less(a1, _dot(f1, a1), f1)
    checks += [(frame(f1, _unit(w)), R), ([[n2, _dot(f1, a1)], [0, rest(w)]], T)]
    # wa_second_not_bent: a2 only cut to length 1; misses R, and T (||a2|| in the corner)
    checks += [(frame(q1, _unit(a2)), R), ([[t11, t12], [0, n2]], T)]
    # wa_not_normalised: the columns a1, u2, a1 x u2; misses R (T is right)
    checks.append((frame(a1, u2), R))
    # wa_left_handed: q2 x q1 for the third column; wa_third_not_normalised: a1 x a2 as it is;
    # wa_rows_not_columns: the q's as rows; wa_cross_middle_sign: the middle entry of the cross product
    # with the wrong sign; wa_subtracted_backwards: u2 = (q1 . a2) q1 - a2, so -q2 and -q3. All miss R.
    checks += [(_cols(q1, q2, _cross(q2, q1)), R), (_cols(q1, q2, _cross(a1, a2)), R), (_T(R), R),
               (_cols(q1, q2, [q3[0], -q3[1], q3[2]]), R), (_cols(q1, _neg(q2), _neg(q3)), R)]
    # with the right R: wa_factor_transposed, wa_r12_from_a1 (a1 . a2 for q1 . a2), wa_coefficient
    # (a1 . a2 / a1 . a1, the number that multiplies a1), wa_lengths_squared (a1 . a1, a1 . a2, u2 . u2),
    # wa_other_direction (the matrix with Q = A T: the inverse). All miss T.
    for W in ([[t11, 0], [t12, t22]], [[t11, d], [0, t22]], [[t11, d / (t11 * t11)], [0, t22]],
              [[t11 * t11, d], [0, t22 * t22]], [[1 / t11, -t12 / (t11 * t22)], [0, 1 / t22]]):
        checks.append((W, T))
    return all(_apart(w, r) for w, r in checks)


def _lattice(N, den, box) -> list:
    """The whole vectors v of the box that N / den sends to a whole vector."""
    return [list(v) for v in box if all(x % den == 0 for x in _apply(N, v))]


TRANSLATIONS = [v for v in itertools.product(range(-7, 8), range(-7, 8), range(5, 13))
                if 0 not in v and max(abs(v[0]), abs(v[1])) <= 0.6 * v[2]]   # the marker's corner: in front, in view
POINTS = [v for v in itertools.product(range(-6, 7), range(-6, 7), range(1, 6)) if v[0] or v[1]]   # above the marker's face


def _pose(rng, index: int, N, den, seen: set):
    """Checkpoint 4 for the rotation R = N / den: (mode, v, P), or None when this rotation has no scene."""
    mode = ("into", "centre")[(index // 8) % 2]
    R = [[Fraction(x, den) for x in row] for row in N]
    Rt = _T(R)
    ts = _lattice(_T(N), den, TRANSLATIONS)       # R^T t is whole
    ms = _lattice(N, den, POINTS)                  # R Pm is whole
    for pick in rng.permutation(len(ts)):
        t = ts[int(pick)]
        C = _neg(_apply(Rt, t))
        # the camera stands in front of the marker's face, well off its plane; whole answers without a
        # zero, and three sizes that can be told apart on the side that the page gives
        if C[2] < 2 or 0 in C or max(map(abs, C)) > 12:
            continue
        # ... and it sees that face from at least about 27 degrees above the sheet, or it could not read it
        if C[2] * C[2] < 0.2 * _dot(C, C):
            continue
        v, origin = (t, C) if mode == "into" else (C, t)
        if len(set(map(abs, v))) < 3 or len(set(map(abs, origin))) < 2:
            continue
        # ... and the answer is not the given vector with its entries moved or their signs changed
        if sorted(map(abs, C)) == sorted(map(abs, t)):
            continue
        if ("translation", tuple(sorted(map(abs, t)))) in seen:
            continue
        for pick2 in rng.permutation(len(ms)):
            Pm = ms[int(pick2)]
            P = _add(_apply(R, Pm), t)
            # the point is in front of the camera and in view, no entry of it or of the answer is zero,
            # and it is not the camera's own place seen from the marker
            if P[2] < 3 or max(abs(P[0]), abs(P[1])) > 0.7 * P[2] or 0 in P or 0 in Pm or max(map(abs, P)) > 12:
                continue
            if len(set(map(abs, Pm))) < 2 or sorted(map(abs, P)) == sorted(map(abs, t)):
                continue
            # the point stands clear of the line from the camera to the marker's corner (the pictures draw both)
            if _dot(P, t) ** 2 > 0.93 * _dot(P, P) * _dot(t, t):
                continue
            if mode == "into":
                # origin is -R^T t, point is R^T (P - t)
                wrong = [
                    (_neg(_apply(R, t)), _apply(R, _sub(P, t))),            # wa_not_transposed: R for R^T
                    (_neg(t), _sub(_apply(Rt, P), t)),                      # wa_translation_negated: C = -t
                    (_apply(Rt, t), _apply(Rt, _add(P, t))),                # wa_sign_forgotten
                    (None, _sub(_apply(Rt, P), t)),                         # wa_shift_after_turn: R^T P - t
                    (None, _apply(Rt, P)),                                  # wa_shift_forgotten: only turned
                    (None, _add(_apply(R, P), t)),                          # wa_forward_map: P through the pose as given
                    (_neg(_apply(R, t)), _add(_apply(Rt, P), t)),           # wa_other_convention: t read as C
                ]
            else:
                # origin is -R C, point is R^T P + C
                wrong = [
                    (_neg(_apply(Rt, C)), _add(_apply(R, P), C)),           # wa_not_transposed: R and R^T exchanged
                    (_neg(C), _apply(Rt, _add(P, C))),                      # wa_translation_negated: t = -C
                    (_apply(R, C), _sub(_apply(Rt, P), C)),                 # wa_sign_forgotten
                    (None, _apply(Rt, _add(P, C))),                         # wa_shift_after_turn: C added before the turn
                    (None, _apply(Rt, P)),                                  # wa_shift_forgotten: only turned
                    (None, _apply(R, _sub(P, C))),                          # wa_forward_map: P through the pose as given
                    (_neg(_apply(Rt, C)), _apply(Rt, _sub(P, C))),          # wa_other_convention: C read as t
                ]
            if all((w0 is None or _apart(w0, origin)) and _apart(w1, Pm) for w0, w1 in wrong):
                return mode, v, P
    return None


def _space(rng, index: int, seen: set) -> dict:
    den = DENS[index % 3]
    pool = ROTATIONS[den]
    for _ in range(TRIES):
        N = pool[int(rng.integers(len(pool)))]
        if ("rotation", tuple(_flat(N))) in seen:
            continue
        pairs = _pairs(N, den)
        rng.shuffle(pairs)
        pair = None
        for a1, a2, t11, t12, t22 in pairs:
            if ("T", t11, abs(t12), t22) in seen or not _frame_wrongs(a1, a2, t11, t12, t22, N, den):
                continue
            pair = (a1, a2, t11, t12, t22)
            break
        if pair is None:
            continue
        pose = _pose(rng, index, N, den, seen)
        if pose is None:
            continue
        a1, a2, t11, t12, t22 = pair
        mode, v, P = pose
        t = v if mode == "into" else [-x / den for x in _apply(N, v)]     # the marker's corner, either way
        return {"a1": a1, "a2": a2, "pose": {"mode": mode, "v": [int(x) for x in v], "P": [int(x) for x in P]},
                "_keys": [("rotation", tuple(_flat(N))), ("T", t11, abs(t12), t22),
                          ("translation", tuple(sorted(abs(int(x)) for x in t)))]}
    raise RuntimeError(f"no frame found for variant {index}: the rules leave too little room")


# ------------------------------------------------------------------ the marker in the image

def _bases() -> list:
    """Every pair of edges a marker may have in the image: whole entries up to ENTRY, none of them
    zero; det of size 2 to 6 and negative (the marker faces the camera: with y down, e2 is then a
    left turn from e1 on the screen); not at a right angle (dot products would give coordinates); not
    a sliver: its area is at least SQUARE times the square on its longer edge, as for a square seen
    from 17 degrees above its plane or more (so the edges stand at least 17 degrees apart, and the
    longer is at most 3.3 times the shorter); no practice basis."""
    span = [v for v in range(-ENTRY, ENTRY + 1) if v]
    out = []
    for e1 in itertools.product(span, repeat=2):
        for e2 in itertools.product(span, repeat=2):
            det = e1[0] * e2[1] - e1[1] * e2[0]
            n1, n2, d = _dot(e1, e1), _dot(e2, e2), _dot(e1, e2)
            if -det not in DETS or d == 0 or -det < SQUARE * max(n1, n2):
                continue
            if _practice_basis(e1, e2):
                continue
            out.append((list(e1), list(e2)))
    return out


BASES = _bases()
LEAN_COS = math.cos(math.radians(LEAN))


def _leans(e, a) -> bool:
    """Whether the edge e of the image points within LEAN degrees of the first two entries of a."""
    return _dot(e, a[:2]) >= LEAN_COS * math.sqrt(_dot(e, e) * _dot(a[:2], a[:2]))


def _map(index: int):
    """The map of checkpoint 2 in marker coordinates: (kind, D), by the index."""
    k = (index // 2) % 4
    number = sum(1 for i in range(0, index, 2) if (i // 2) % 4 == k)   # how many of this kind came before
    kind = KINDS[k]
    if kind == "turn":
        return kind, TURNS[number % 2]
    if kind == "mirror":
        return kind, MIRRORS[number % 2]
    if kind == "swap":
        return kind, SWAP
    s = STRETCHES[number % len(STRETCHES)]
    return kind, [[s[0], 0], [0, s[1]]]


def _image(rng, index: int, a1, a2, seen: set):
    """Checkpoints 1 and 2 for a marker whose edges are seen along a1 and a2, or None."""
    given = ("edges", "corners")[index % 2]
    kind, D = _map(index)
    fits = [b for b in BASES if _leans(b[0], a1) and _leans(b[1], a2)]
    if not fits:
        return None
    for pick in rng.permutation(len(fits))[:40]:
        e1, e2 = fits[int(pick)]
        if ("basis", _basis_key(e1, e2)) in seen:
            continue
        E = _cols(e1, e2)
        Einv, Et = _inv2(E), _T(E)

        # checkpoint 2, the map: M = E D E^-1
        M = _mul(_mul(E, D), Einv)
        if not _small(M, 6, 9):
            continue
        wrong = [
            _mul(_mul(Einv, D), E),               # wa_inverse_on_the_wrong_side: E^-1 D E
            D,                                    # wa_not_converted: the map as the marker tells it
            _mul(E, D),                           # wa_one_sided: E D, nothing leads into the marker first
            _mul(D, Einv),                        # wa_not_converted_back: D E^-1
            _mul(_mul(E, D), Et),                 # wa_transpose_for_inverse: E D E^T (E is not orthogonal)
            _mul(_mul(Et, D), _inv2(Et)),         # wa_basis_as_rows: the edges as the rows of E
            _mul(_mul(E, D), _adj2(E)),           # wa_inverse_not_divided: no division by det E
        ]
        if not all(_apart(W, M) for W in wrong):
            continue
        # the after page tests E^-1 D E on the first edge: it must fail there
        if not _apart(_apply(wrong[0], e1), _apply(M, e1)):
            continue

        # checkpoint 1: the corner, the pixel q and the marker point
        found = None
        for _ in range(400):
            o = [int(rng.integers(6, IMAGE[0] - 5)), int(rng.integers(5, IMAGE[1] - 4))]
            d = [int(v) for v in rng.integers(-9, 10, size=2)]
            at = [HALVES[int(rng.integers(len(HALVES)))], HALVES[int(rng.integers(len(HALVES)))]]
            q = _add(o, d)
            c = _apply(Einv, d)
            pixel = _add(o, _apply(E, at))
            corners = [o, _add(o, e1), _add(o, e2), _add(_add(o, e1), e2)]
            inside = lambda z: 1 <= z[0] <= IMAGE[0] - 1 and 1 <= z[1] <= IMAGE[1] - 1
            if not all(inside(z) for z in corners + [q, pixel]):
                continue
            # the pixel is off the marker's corners and at least one of its coordinates is a fraction;
            # both are small, neither is zero, and they differ in size
            if all(v.denominator == 1 for v in c) or 0 in c or abs(c[0]) == abs(c[1]) or not _small(c, 6, 3):
                continue
            # the marker point is not a corner of the marker, not on an edge line twice over, and not q
            if at[0] == at[1] or at[0] + at[1] == 0 or all(v.denominator == 1 for v in at) or at == c:
                continue
            # the two named points and the corners stand apart in the picture
            spots = corners + [q, pixel]
            if any(_dot(_sub(s, u), _sub(s, u)) < 2 for i, s in enumerate(spots) for u in spots[i + 1:]):
                continue
            # ... and the cross is off the walk from the corner to q that the after page draws
            turn = _add(o, [c[0] * e1[0], c[0] * e1[1]])
            if min(_to_segment(pixel, o, turn), _to_segment(pixel, turn, q)) < 1.5:
                continue
            p1, p2 = corners[1], corners[2]
            if given == "corners":
                S = _cols(p1, p2)              # wa_corner_for_edge: the corner pixels used as the edges
            else:
                S = _cols(_sub(e1, o), _sub(e2, o))   # ... or the edges read as corner pixels: e - o
            if _det2(S) == 0:
                continue
            rows_inv = _inv2(Et)
            wrong_c = [
                _apply(Et, d),                                               # wa_dot_products
                [Fraction(_dot(e1, d), _dot(e1, e1)), Fraction(_dot(e2, d), _dot(e2, e2))],   # wa_dot_over_length
                _apply(Einv, q),                                             # wa_origin_forgotten
                [c[1], c[0]],                                                # wa_steps_swapped
                _apply(rows_inv, d),                                         # wa_basis_as_rows
                _neg(c),                                                     # wa_difference_reversed
                _apply([[Fraction(e1[0], _det2(E)), Fraction(-e2[0], _det2(E))],
                        [Fraction(-e1[1], _det2(E)), Fraction(e2[1], _det2(E))]], d),   # wa_inverse_not_swapped
                _apply(_inv2(S), d),                                         # wa_corner_for_edge
            ]
            wrong_pixel = [
                _apply(E, at),                                               # wa_origin_forgotten
                _add(o, _apply(E, [at[1], at[0]])),                          # wa_steps_swapped
                _add(o, _apply(Et, at)),                                     # wa_basis_as_rows
                _add(o, _apply(S, at)),                                      # wa_corner_for_edge
            ]
            if all(_apart(w, c) for w in wrong_c) and all(_apart(w, pixel) for w in wrong_pixel):
                found = (o, q, at)
                break
        if not found:
            continue
        o, q, at = found

        # checkpoint 2, the second marker: w = E w_e = F c2
        second = None
        for pick2 in rng.permutation(len(BASES))[:200]:
            f1, f2 = BASES[int(pick2)]
            if ("basis", _basis_key(f1, f2)) in seen or _basis_key(f1, f2) == _basis_key(e1, e2):
                continue
            if len({_lead(e1), _lead(e2), _lead(f1), _lead(f2)}) < 4:      # four different directions
                continue
            F = _cols(f1, f2)
            Finv, Ft = _inv2(F), _T(F)
            for _ in range(60):
                w = [int(v) for v in rng.integers(-4, 5, size=2)]
                if 0 in w or abs(w[0]) == abs(w[1]):
                    continue
                pix = _apply(E, w)
                c2 = _apply(Finv, pix)
                # small numbers on the way and in the answer; no zero, two sizes, and not the given numbers again
                if max(map(abs, pix)) > 14 or 0 in pix or 0 in c2 or abs(c2[0]) == abs(c2[1]) or not _small(c2, 4, 5):
                    continue
                if sorted(map(abs, c2)) == sorted(map(abs, w)):
                    continue
                wrong2 = [
                    _apply(Einv, _apply(F, w)),            # wa_inverse_on_the_wrong_side: E^-1 F w
                    w,                                     # wa_not_converted
                    pix,                                   # wa_one_sided: E w, the vector in pixels
                    _apply(Finv, w),                       # wa_not_converted_back: w read as pixels
                    _apply(Ft, pix),                       # wa_transpose_for_inverse: F^T E w
                    _apply(_inv2(Ft), _apply(Et, w)),      # wa_basis_as_rows
                    _apply(_adj2(F), pix),                 # wa_inverse_not_divided
                ]
                if all(_apart(x, c2) for x in wrong2):
                    second = (f1, f2, w)
                    break
            if second:
                break
        if not second:
            continue
        f1, f2, w = second
        return {"given": given, "o": o, "e1": e1, "e2": e2, "corners": [o, _add(o, e1), _add(o, e2)],
                "q": q, "at": [float(v) for v in at],
                "map": {"kind": kind, "D": D}, "f1": f1, "f2": f2, "w": w,
                "_keys": [("basis", _basis_key(e1, e2)), ("basis", _basis_key(f1, f2))]}
    return None


# ------------------------------------------------------------------ one variant, all variants

def _draw(rng, index: int, seen: set) -> dict:
    for _ in range(TRIES):
        space = _space(rng, index, seen)
        image = _image(rng, index, space["a1"], space["a2"], seen)
        if image is None:
            continue
        seen.update(space.pop("_keys") + image.pop("_keys"))
        return {**image, **space}
    raise RuntimeError(f"no marker found for variant {index}: the rules leave too little room")


_ALL = None


def make(rng, index):
    """All the variants are drawn together (see the docstring), so `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [_draw(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
