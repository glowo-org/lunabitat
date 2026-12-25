"""Variants of the-shape-of-a-cloud (F-011).

One variant holds two independent clouds of points, both in image coordinates: x to the right, y down.

Keypoints matched on an object (checkpoints 1 to 3). `P` has one keypoint (x, y) per row, `n` of
them (4, 5 or 6), whole numbers. Their mean `mean` is whole, their covariance matrix
`C` = X^T X / n (X the centred table, `X`; `S` = X^T X) is whole and never diagonal, and C has two
whole eigenvalues `lam1` > `lam2` >= 1 with the whole eigenvectors `v1` and `v2`, which lie along
neither axis and neither diagonal.

    n    = 4 | 5 | 6        how many keypoints, by the index (PLAN)
    lean = "down" | "up"    the sign of the covariance of x and y: positive, and the cloud runs down to
                            the right on the screen, or negative, and it runs up to the right (PLAN)
    wide = "x" | "y"        along which axis the variance is larger (PLAN)

    checkpoint 1   the mean and C
    checkpoint 2   the variance of the cloud along two unit directions, `w1` / |w1| and `w2` / |w2|
                   (whole vectors; the pages and ref.py divide by the length): w^T C w / |w|^2
    checkpoint 3   the largest and the smallest variance along a direction (lam1, lam2), a direction
                   of the largest (v1), and the half-axes sqrt(lam1), sqrt(lam2) of the cloud's ellipse

The pixels of a blob (checkpoint 4). `mask` has rows of 0 and 1; the `bn` pixels that are 1 touch
along their sides. The pixel in column x and row y, both counted from 0, is the point (x, y). The
matrix X^T X of these points has eigenvalues whose ratio is a fraction and whole eigenvectors, off
the axes and off the diagonals: `bdir` lies along the one of the larger eigenvalue.

    shape = "A" … "H"       which of the SHAPES, turned or mirrored (BLOBS); blean, as `lean`

    checkpoint 4   the long axis (bdir) and the ratio of the two eigenvalues

Clouds are built, not drawn at random: a random whole cloud almost never has a whole covariance
matrix with whole eigenvalues. CLOUDS holds one cloud for each such matrix (up to the sign of its
covariance and the order of its diagonal) that four, five or six whole points within 6 pixels of
their whole mean can have, with eigenvectors in the families 1-2, 1-3 and 2-3 and eigenvalues at
least 2 to 1: of the clouds of a matrix, one whose points are not mirrored through the mean, with
none at the mean and no two side by side. A variant mirrors it (PLAN), puts its mean somewhere, and
shuffles its rows. SHAPES holds the blobs: of all the shapes of 6 to 10 pixels joined by their sides
whose centre has whole or half coordinates, those with whole eigenvectors that look like one solid
blob. `_checks` computes all of this again from the points alone.

What is rejected, with the wrong answer it keeps out (all checked in `_checks`):

- wa_not_centred (checkpoints 1 and 2): the mean is not (0, 0), and neither of the two directions
  is at a right angle to it, so the raw table gives another matrix and two other variances;
- wa_x_and_y_swapped (1): the mean has two different entries, and C two different diagonal entries;
- wa_n_minus_one, wa_not_divided (1, 2): n is at least 4, and no entry or variance is 0;
- wa_rows_times_rows (1): X X^T has n rows, not 2;
- wa_diagonal_only, wa_cross_term_once (2): the covariance is not 0 and no entry of w1, w2 is 0;
- wa_length_not_divided, wa_length_divided_once (2): |w|^2 is 2, 5 or 10, never 1 (the directions of
  length 5 in DIRECTIONS fit no cloud);
- wa_standard_deviation (2): neither variance is 1;
- wa_variance_for_half_axis, wa_inverse_half_axes (3): lam1 is not 1;
- wa_long_axis_on_small_eigenvalue, wa_smaller_first (3): lam1 > lam2, and v1 is not v2;
- wa_roots_of_scatter (3): S is n times C, with n at least 4, so its roots are longer;
- wa_diagonal_entries (3, 4): the covariance is not 0, so no eigenvalue stands on the diagonal and
  no eigenvector lies along an axis, and the ratio of the eigenvalues is above that of the diagonal;
- wa_regression_line (3, 4): (a, b), the slope of the least-squares line of y on x, is an eigenvector
  of [a b; b c] only when b is 0 or the determinant is 0, and neither is;
- wa_x_and_y_swapped, wa_y_up (4): bdir lies along no axis and no diagonal, so swapping its
  entries or negating one gives another direction;
- wa_short_axis, wa_ratio_inverted, wa_ratio_of_half_axes (4): the ratio is above 1;
- wa_not_centred (4): the eigenvectors of the raw P^T P do not lie along bdir, and the ratio of
  its eigenvalues is another number.

The two directions of checkpoint 2 are along no eigenvector of C (the answers of checkpoint 3 are
not handed over there, and the brief of checkpoint 3 says so), not at a right angle to each other
and at least 26 degrees apart (`_apart`), and of two different lengths |w|; neither variance is a diagonal entry of C, which happens when a
direction is the mirror image of an axis in an eigenvector. Among the pairs that fit, the variances
with the smallest denominators are taken.

The 30 variants are drawn together, in index order from one fixed seed: PLAN and BLOBS say which
cloud and which blob an index gets, the seed where they stand. No two variants share C, and no two
share a blob. `rng` is not used.

The examples of the concepts beside this problem are no variant's C (EXAMPLES, compared up to
mirrors), and the numbers that the pages use to show how an answer is typed are no entry of any
variant's answers, up to sign (PAGE_EXAMPLES). The worked example of checkpoint 1 has three points,
which no variant has, a mean with two equal entries, which no variant has, and an X^T X that is no
variant's C (the last of EXAMPLES).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Keys named under "for the after pages" hold answers: no brief of their own checkpoint shows
them, and ref.py computes from the givens.
"""

import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225

# One cloud per covariance matrix, as seen from its mean, in the base form: wider along x, leaning down.
CLOUDS = (
    # four points
    ((-4, -2), (-2, 0), (2, 2), (4, 0)),                         # 0   C = [10 3; 3 2]     11, 1
    ((-4, -3), (0, 1), (0, 3), (4, -1)),                         # 1   [8 2; 2 5]          9, 4
    ((-5, -3), (-3, -1), (3, 3), (5, 1)),                        # 2   [17 8; 8 5]         21, 1
    ((-5, -4), (-1, 2), (3, 0), (3, 2)),                         # 3   [11 6; 6 6]         15, 2
    ((-5, -4), (-1, 0), (1, 4), (5, 0)),                         # 4   [13 6; 6 8]         17, 4
    # five points
    ((-5, -3), (-3, 0), (1, 1), (3, 4), (4, -2)),                # 5   [12 4; 4 6]         14, 4
    ((-5, -4), (-4, 2), (2, 3), (3, -1), (4, 0)),                # 6   [14 3; 3 6]         15, 5
    ((-5, -4), (-4, 2), (2, -2), (3, 4), (4, 0)),                # 7   [14 4; 4 8]         16, 6
    ((-6, 1), (-3, -5), (1, 2), (3, 3), (5, -1)),                # 8   [16 3; 3 8]         17, 7
    ((-5, -4), (-5, -2), (0, 4), (5, 0), (5, 2)),                # 9   [20 8; 8 8]         24, 4
    ((-6, -3), (-2, 3), (0, -4), (2, 4), (6, 0)),                # 10  [16 4; 4 10]        18, 8
    ((-6, -4), (-4, 2), (2, 5), (3, -2), (5, -1)),               # 11  [18 3; 3 10]        19, 9
    ((-5, -5), (-5, -2), (0, 2), (5, 1), (5, 4)),                # 12  [20 12; 12 10]      28, 2
    ((-6, -3), (-5, 0), (2, -4), (3, 4), (6, 3)),                # 13  [22 8; 8 10]        26, 6
    # six points
    ((-5, -2), (-2, -2), (-2, 1), (2, 0), (2, 3), (5, 0)),       # 14  [11 3; 3 3]         12, 2
    ((-5, -2), (-3, -3), (0, 3), (1, 1), (3, 0), (4, 1)),        # 15  [10 4; 4 4]         12, 2
    ((-5, 0), (-2, -3), (-2, 0), (1, -2), (4, 1), (4, 4)),       # 16  [11 4; 4 5]         13, 3
    ((-5, -1), (-4, -5), (-2, 2), (2, 1), (4, 2), (5, 1)),       # 17  [15 6; 6 6]         18, 3
    ((-5, -5), (-5, -1), (1, 2), (1, 4), (4, -2), (4, 2)),       # 18  [14 6; 6 9]         18, 5
    ((-5, -2), (-4, -3), (-2, 4), (2, -3), (4, 4), (5, 0)),      # 19  [15 4; 4 9]         17, 7
    ((-5, -4), (-5, 2), (-1, 3), (1, -4), (5, 0), (5, 3)),       # 20  [17 3; 3 9]         18, 8
    ((-5, -5), (-5, -2), (-2, 4), (2, 2), (5, -1), (5, 2)),      # 21  [18 6; 6 9]         21, 6
    ((-5, -3), (-4, -5), (-4, 4), (4, 0), (4, 3), (5, 1)),       # 22  [19 6; 6 10]        22, 7
    ((-5, -5), (-5, -2), (-1, 4), (2, 4), (4, -2), (5, 1)),      # 23  [16 6; 6 11]        20, 7
    ((-5, -5), (-5, 1), (-1, 4), (1, -2), (5, -2), (5, 4)),      # 24  [17 4; 4 11]        19, 9
    ((-5, -4), (-4, -2), (-4, 4), (4, -1), (4, 5), (5, -2)),     # 25  [19 3; 3 11]        20, 10
    ((-5, -5), (-5, -2), (-1, 3), (1, 4), (5, -3), (5, 3)),      # 26  [17 6; 6 12]        21, 8
)
# (cloud, form) by the index. The form mirrors the base cloud: "xd" keeps it (wider along x, leaning
# down), "xu" negates y (leaning up), "yd" swaps x and y (wider along y), "yu" does both. Three
# clouds come twice, in two forms, since there are 27 for 30 variants.
PLAN = ((5, "xd"), (14, "yu"), (0, "xu"), (15, "xd"), (6, "yu"), (16, "xu"), (7, "yd"), (17, "yd"), (1, "yd"), (18, "xu"),
        (8, "xu"), (19, "xd"), (2, "xd"), (20, "yu"), (9, "yd"), (21, "xd"), (10, "xu"), (22, "yd"), (3, "yu"), (23, "xu"),
        (11, "xd"), (24, "yd"), (4, "xu"), (25, "yu"), (12, "yu"), (26, "xd"), (13, "yd"), (14, "xd"), (1, "xu"), (22, "xu"))
MAX_COORD = 19        # of a keypoint
# the directions of checkpoint 2, before they are divided by their length
DIRECTIONS = ((1, 1), (1, -1), (2, 1), (2, -1), (1, 2), (1, -2), (3, 1), (3, -1), (1, 3), (1, -3),
              (3, 4), (3, -4), (4, 3), (4, -3))

# The blobs, in one position each; a variant turns or mirrors one (BLOBS).
SHAPES = {
    "A": ("#...", "#...", "####"),                    # 6 pixels, long axis 2-1, ratio 19/4
    "B": ("###.", ".###"),                            # 6, 3-1, 6
    "C": ("##..", "####", "..##"),                    # 8, 2-1, 6
    "D": ("##...", "#####", "...##"),                 # 9, 3-1, 11
    "E": ("###.", "####", ".###"),                    # 10, 2-1, 8/3
    "F": (".#...", "####.", ".####", "...#."),        # 10, 2-1, 33/8
    "H": ("...#..", "####..", "..####", "..#..."),    # 10, 5-1, 19/6
}
# the eight ways to turn or mirror a shape: (x, y) -> (sx * u, sy * v), with (u, v) = (y, x) when `swap`
TURNS = tuple((sx, sy, swap) for swap in (False, True) for sx in (1, -1) for sy in (1, -1))
# (shape, turn) by the index: every picture of B to H (four each: half a turn brings them back) and six of A's eight
BLOBS = (("A", 0), ("C", 1), ("E", 4), ("B", 5), ("D", 0), ("F", 1), ("H", 4), ("A", 5), ("C", 0), ("E", 1),
         ("B", 4), ("D", 5), ("F", 0), ("H", 1), ("A", 3), ("C", 4), ("E", 5), ("B", 0), ("D", 1), ("F", 4),
         ("H", 5), ("A", 6), ("C", 5), ("E", 0), ("B", 1), ("D", 4), ("F", 5), ("H", 0), ("A", 1), ("A", 4))

# the examples of the concepts `spectral-theorem` (7, 2, 4, and 9, 2, 6 before it), `quadratic-forms`
# (8, -6, 17), `principal-direction` (5, 2, 2) and `covariance-and-correlation` (5/2, 9/4, 7/2, never whole): no
# variant's C, nor their mirrors and sign flips: (a, b, c), compared by `_class`. The last is the
# X^T X of the three points that the brief of checkpoint 1 works through
EXAMPLES = ((7, 2, 4), (9, 2, 6), (8, 6, 17), (5, 2, 2), (8, 10, 14))
# numbers that a page uses to show how to type an answer (23/4, 7/3, sqrt(23)): no entry of any
# answer of a variant, up to its sign
PAGE_EXAMPLES = (Fraction(23, 4), Fraction(7, 3), math.sqrt(23))


# ---------------------------------------------------------------- symmetric 2x2 matrices

def _eigen(a, b, c):
    """The whole eigenvalues of [[a, b], [b, c]], larger first, and a whole eigenvector of each
    without a common factor (first entry positive), or None when they are not whole."""
    d = (a - c) ** 2 + 4 * b * b
    s = math.isqrt(d)
    if s * s != d or (a + c + s) % 2:
        return None
    l1, l2 = (a + c + s) // 2, (a + c - s) // 2
    out = []
    for l in (l1, l2):
        x, y = b, l - a                       # the first row of M - l I is (a - l, b)
        g = math.gcd(x, y)
        x, y = x // g, y // g
        out.append([-x, -y] if x < 0 else [x, y])
    return l1, l2, out[0], out[1]


def _class(a, b, c) -> tuple:
    """A matrix up to the sign of its off-diagonal entry and the order of its diagonal."""
    return (min(a, c), max(a, c), abs(b))


def _scatter(points) -> tuple:
    """(n, sum x, sum y, and the entries a, b, c of n times X^T X), all whole: n X^T X is
    n sum(p p^T) - (sum p)(sum p)^T."""
    n = len(points)
    sx, sy = sum(x for x, _ in points), sum(y for _, y in points)
    a = n * sum(x * x for x, _ in points) - sx * sx
    b = n * sum(x * y for x, y in points) - sx * sy
    c = n * sum(y * y for _, y in points) - sy * sy
    return n, sx, sy, a, b, c


def _parallel(u, v) -> bool:
    return u[0] * v[1] == u[1] * v[0]


def _apart(u, w) -> bool:
    """Whether two directions are neither at a right angle nor close: the cosine of the angle between
    their lines is not 0 and at most 0.9 (about 26 degrees), so a figure shows them as two."""
    dot = u[0] * w[0] + u[1] * w[1]
    return dot != 0 and 100 * dot * dot <= 81 * (u[0] ** 2 + u[1] ** 2) * (w[0] ** 2 + w[1] ** 2)


def _along(C, w) -> Fraction:
    """The variance along the whole vector w, divided by its length: w^T C w / |w|^2."""
    (a, b), (_, c) = C
    return Fraction(a * w[0] * w[0] + 2 * b * w[0] * w[1] + c * w[1] * w[1], w[0] * w[0] + w[1] * w[1])


# ---------------------------------------------------------------- the keypoints

def _formed(cloud, form):
    out = [(x, -y) if form[1] == "u" else (x, y) for x, y in cloud]
    return [(y, x) for x, y in out] if form[0] == "y" else out


def _directions(C, mean, v1, v2, rng) -> tuple:
    """Two of the DIRECTIONS for checkpoint 2 (see the docstring)."""
    fit = [w for w in DIRECTIONS
           if not _parallel(w, v1) and not _parallel(w, v2) and w[0] * mean[0] + w[1] * mean[1] != 0
           and _along(C, w) not in (1, C[0][0], C[1][1])]
    pairs = [(u, w) for u in fit for w in fit
             if u[0] ** 2 + u[1] ** 2 < w[0] ** 2 + w[1] ** 2 and _apart(u, w)
             and _along(C, u) != _along(C, w)]
    best = min(_along(C, u).denominator * _along(C, w).denominator for u, w in pairs)
    pairs = [t for t in pairs if _along(C, t[0]).denominator * _along(C, t[1]).denominator == best]
    u, w = pairs[rng.integers(len(pairs))]
    return (list(w), list(u)) if rng.integers(2) else (list(u), list(w))


def _keypoints(rng, index) -> dict:
    which, form = PLAN[index]
    devs = _formed(CLOUDS[which], form)
    if rng.integers(2):                                     # the same cloud, turned by half a turn
        devs = [(-x, -y) for x, y in devs]
    devs = [devs[i] for i in rng.permutation(len(devs))]
    n = len(devs)
    low = [1 - min(d[k] for d in devs) for k in (0, 1)]     # the mean that puts the lowest coordinate at 1
    high = [MAX_COORD - max(d[k] for d in devs) for k in (0, 1)]
    while True:
        mean = [int(rng.integers(low[k] + 1, high[k] + 1)) for k in (0, 1)]
        if mean[0] != mean[1]:
            break
    P = [[mean[0] + x, mean[1] + y] for x, y in devs]
    X = [list(d) for d in devs]
    S = [[sum(r[i] * r[j] for r in X) for j in (0, 1)] for i in (0, 1)]
    C = [[v // n for v in row] for row in S]
    l1, l2, v1, v2 = _eigen(C[0][0], C[0][1], C[1][1])
    w1, w2 = _directions(C, mean, v1, v2, rng)
    return {"n": n, "lean": "down" if C[0][1] > 0 else "up", "wide": "x" if C[0][0] > C[1][1] else "y",
            "P": P, "w1": w1, "w2": w2,
            # for the after pages, and for the briefs of the checkpoints that come later
            "mean": mean, "X": X, "S": S, "C": C, "lam1": l1, "lam2": l2, "v1": v1, "v2": v2}


# ---------------------------------------------------------------- the blob

def _cells(shape, turn) -> list:
    """The pixels (x, y) of a shape after a turn, its top left corner at (0, 0)."""
    sx, sy, swap = TURNS[turn]
    cells = [(x, y) for y, line in enumerate(SHAPES[shape]) for x, ch in enumerate(line) if ch == "#"]
    cells = [(sx * (y if swap else x), sy * (x if swap else y)) for x, y in cells]
    x0, y0 = min(x for x, _ in cells), min(y for _, y in cells)
    return sorted((x - x0, y - y0) for x, y in cells)


def _raw_apart(cells, direction, ratio) -> bool:
    """Whether the raw table of the pixels, P^T P without centring, has its eigenvectors well off
    `direction` (by more than 5 degrees) and another ratio of eigenvalues (wa_not_centred)."""
    a, b, c = (sum(q[i] * q[j] for q in cells) for i, j in ((0, 0), (0, 1), (1, 1)))
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    raw = (b, (a + c + root) / 2 - a)
    sine = abs(raw[0] * direction[1] - raw[1] * direction[0]) / (math.hypot(*raw) * math.hypot(*direction))
    return 0.09 < sine < 0.996 and abs((a + c + root) / (a + c - root) - ratio) > 0.05


def _blob(rng, index) -> dict:
    shape, turn = BLOBS[index]
    cells = _cells(shape, turn)
    n, _, _, a, b, c = _scatter(cells)
    l1, l2, v1, _ = _eigen(a, b, c)
    ratio = Fraction(l1, l2)
    while True:                                             # where the blob stands in its image
        left, top = (int(rng.integers(1, 4)) for _ in range(2))
        right, bottom = (int(rng.integers(1, 3)) for _ in range(2))
        if _raw_apart([(left + x, top + y) for x, y in cells], v1, ratio):
            break
    wide = left + max(x for x, _ in cells) + 1 + right
    high = top + max(y for _, y in cells) + 1 + bottom
    mask = [[0] * wide for _ in range(high)]
    for x, y in cells:
        mask[top + y][left + x] = 1
    return {"shape": shape, "blean": "down" if b > 0 else "up", "mask": mask, "bn": n,
            # for the after page
            "bdir": v1, "bratio": [ratio.numerator, ratio.denominator]}


# ---------------------------------------------------------------- the rules, checked

def _joined(cells) -> bool:
    """Whether the pixels hang together along their sides."""
    cells, seen = set(cells), set()
    todo = [next(iter(cells))]
    while todo:
        x, y = todo.pop()
        if (x, y) in seen or (x, y) not in cells:
            continue
        seen.add((x, y))
        todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return seen == cells


def _checks(p):
    # the keypoints, from the table alone
    P, n = [tuple(r) for r in p["P"]], p["n"]
    count, sx, sy, a, b, c = _scatter(P)
    assert count == n == len(set(P)) and n in (4, 5, 6)
    assert sx % n == 0 and sy % n == 0 and [sx // n, sy // n] == p["mean"] and sx != sy
    assert all(1 <= v <= MAX_COORD for r in P for v in r) and tuple(p["mean"]) not in P
    assert all((2 * p["mean"][0] - x, 2 * p["mean"][1] - y) in P for x, y in P) is False
    assert all(abs(q[0] - r[0]) + abs(q[1] - r[1]) > 1 for i, q in enumerate(P) for r in P[:i])
    assert all(v % (n * n) == 0 for v in (a, b, c))
    a, b, c = (v // (n * n) for v in (a, b, c))
    assert p["C"] == [[a, b], [b, c]] and p["S"] == [[n * a, n * b], [n * b, n * c]]
    assert p["X"] == [[x - p["mean"][0], y - p["mean"][1]] for x, y in P]
    assert b != 0 and a != c and (p["lean"] == "down") == (b > 0) and (p["wide"] == "x") == (a > c)
    assert all(_class(a, b, c) != _class(*e) for e in EXAMPLES)
    l1, l2, v1, v2 = _eigen(a, b, c)
    assert (l1, l2, v1, v2) == (p["lam1"], p["lam2"], p["v1"], p["v2"]) and l1 >= 2 * l2 and l2 >= 1
    assert all(v1) and all(v2) and abs(v1[0]) != abs(v1[1]) and l1 not in (a, c) and l2 not in (a, c)
    # the two directions
    w1, w2 = p["w1"], p["w2"]
    for w in (w1, w2):
        assert all(w) and not _parallel(w, v1) and not _parallel(w, v2)
        assert w[0] * p["mean"][0] + w[1] * p["mean"][1] != 0
        assert _along(p["C"], w) not in (0, 1, l1, l2, a, c) and w[0] ** 2 + w[1] ** 2 in (2, 5, 10, 25)
    assert _apart(w1, w2) and _along(p["C"], w1) != _along(p["C"], w2)
    assert w1[0] ** 2 + w1[1] ** 2 != w2[0] ** 2 + w2[1] ** 2
    # the blob, from the mask alone
    cells = [(x, y) for y, row in enumerate(p["mask"]) for x, v in enumerate(row) if v]
    m, bx, by, ta, tb, tc = _scatter(cells)
    assert m == p["bn"] and 6 <= m <= 10 and _joined(cells)
    assert (2 * bx) % m == 0 and (2 * by) % m == 0
    assert not any(p["mask"][0]) and not any(p["mask"][-1]) and not any(r[0] or r[-1] for r in p["mask"])
    e1, e2, d1, _ = _eigen(ta, tb, tc)
    ratio = Fraction(e1, e2)
    assert d1 == p["bdir"] and [ratio.numerator, ratio.denominator] == p["bratio"] and ratio > 1
    assert all(d1) and abs(d1[0]) != abs(d1[1]) and (p["blean"] == "down") == (tb > 0)
    assert _raw_apart(cells, d1, ratio)       # the raw table of the blob: another direction, another ratio
    # the pages' examples: no entry of an answer, whatever its sign
    answers = [*p["mean"], a, b, c, _along(p["C"], w1), _along(p["C"], w2), l1, l2, *v1, math.sqrt(l1), math.sqrt(l2),
               *d1, ratio]
    assert all(abs(abs(float(e)) - abs(float(v))) > 1e-3 for e in PAGE_EXAMPLES for v in answers)


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, _ALL = np.random.default_rng(SEED), []
        for i in range(COUNT):
            p = {**_keypoints(draw, i), **_blob(draw, i)}
            _checks(p)
            _ALL.append(p)
        assert len({(p["C"][0][0], p["C"][0][1], p["C"][1][1]) for p in _ALL}) == COUNT
        assert len({(BLOBS[i][0], tuple(_cells(*BLOBS[i]))) for i in range(COUNT)}) == COUNT
    return _ALL[index]
