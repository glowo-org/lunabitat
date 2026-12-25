"""Variants of fewer-numbers-per-point (F-011).

One variant holds three independent pieces.

`cloud` (checkpoints 1 and 2): the chroma (a, b) of `n` pixels of one object, one pixel per row of
`P`, whole numbers. Their mean `mean` is whole, their covariance matrix `C` = X^T X / n (`X` the
centred table) is whole, and C has two whole eigenvalues `lam1` > `lam2` with a whole eigenvector
`t` of lam1 (first entry positive, squared length `len2`), which lies along no axis and no diagonal.

    n      = 5 | 6                     how many pixels (CLOUDS, PLAN)
    family = 5 | 10 | 13 | 17 | 25     len2: t is (2, 1), (3, 1), (3, 2), (4, 1) or (4, 3), mirrored (PLAN)

    checkpoint 1   the unit vector t / |t| (up to sign), lam1, and its share lam1 / (lam1 + lam2)
    checkpoint 2   the scores X t / |t| (up to one sign for all), pixel `k` (a row of P, counted from 1)
                   rebuilt from its score, mean + (r_k . t) t / |t|^2 (r_k its row of X), and the mean squared error lam2

`colour` (checkpoint 3): the colours (red, green, blue, 0 to 255) of the pixels of a photo, as their
mean `mu` and their covariance matrix `C` = Q diag(lams) Q^T. The unit eigenvectors are the columns
of `M` divided by `den`: M is whole with columns at right angles, each of length den, the first with
three positive entries. `lams` are whole, the largest first, the first a square. `x` is a pixel and
`alpha` = [numerator, denominator] the size of a step along the first axis, in standard deviations.

    den   = 3 | 7             the frame: (1, 2, 2) or (2, 3, 6), permuted and signed; by index % 2
    alpha = 1/2 | -1 | 2      by index % 3

    checkpoint 3   the coordinates M^T (x - mu) / den of x in the axes of the photo (whole numbers),
                   and the pixel x + alpha sqrt(lams[0]) M[:, 0] / den

`plane` (checkpoint 4): six points of a flat board measured by a depth camera, one (x, y, z) per row
of `P`, whole centimetres. `S` = X^T X is six times their covariance matrix. `u` and `w` are whole
eigenvectors of it for its two larger eigenvalues, in the order the page shows them. The variant with
`colour.den` 3 has a board on the frame of sevenths, and the other way round.

    den = 7 | 3               the length of u, w and the normal; by index % 2

    checkpoint 4   a normal of the plane of best fit (u x w, up to scale), d = n . mean for the unit
                   normal n with a positive last entry, and the root mean square distance, the root
                   of the smallest eigenvalue of S / 6

Clouds and boards are built, not drawn at random: whole points almost never have a covariance matrix
with whole eigenvectors. CLOUDS holds one cloud for each of thirty covariance matrices, as seen from
its mean, in the base form (wider along a, positive covariance); BOARDS holds thirty sets of six
points as seen from their mean, with the frame they were found on. Both lists come from a search
over whole points (not kept); `_checks` computes every property again from the points alone. A
variant mirrors its cloud (PLAN), puts the means somewhere and shuffles the rows.

What is rejected, with the wrong answer it keeps out (all checked in `_checks`; a wrong field must
miss the reference by more than GAP times the form's tolerance, `_apart`):

Checkpoint 1
- wa_not_centred (the eigenvector of P^T P / n, which points from the grey at (0, 0) towards the
  mean, with its eigenvalue and share): the mean is not (0, 0) and the first eigenvector of the raw
  matrix is more than 14 degrees off t, on either side;
- wa_smallest_first (the eigenpair that np.linalg.eigh lists first): lam1 >= 3 lam2 and lam2 >= 2;
- wa_share_of_sigmas (sqrt(lam1) / (sqrt(lam1) + sqrt(lam2))), wa_share_of_first_axis (the larger
  diagonal entry of C over the total): lam2 > 0, the covariance is not 0;
- wa_regression_line (the direction (C_00, C_01) of the least-squares line b = m a + c, with the
  variance and the share along it): that direction is not along t;
- wa_n_minus_one, wa_not_divided (lam1 times n / (n - 1), or times n): n >= 5;
- wa_not_unit (t itself): len2 >= 5.

Checkpoint 2
- wa_not_centred (the rows of P dotted with q_1, and the pixel dropped on the line through the
  origin): the mean is not at a right angle to t, and not along it;
- wa_mean_not_added_back (z_k q_1): the mean is not (0, 0);
- wa_scores_not_unit (X t): len2 >= 5; wa_second_direction (the scores along q_2): they differ;
- wa_pixel_kept (the pixel itself for the rebuilt one): pixel k is off the line; its score is not 0
  either, so the rebuilt pixel is not the mean;
- wa_error_rooted, wa_error_summed, wa_error_per_entry, wa_kept_not_lost (sqrt(lam2), n lam2, lam2 / 2,
  lam1): lam2 >= 2.

Checkpoint 3
- wa_not_centred (M^T x / den): mu is not 0;
- wa_axes_as_rows (M (x - mu) / den): M is not symmetric, and the two products differ for x;
- wa_axes_not_unit (M^T (x - mu), and the step along M[:, 0]): den > 1, no coordinate is 0;
- wa_lambda_not_rooted, wa_alpha_only (a step of alpha lams[0], or of alpha): lams[0] >= 324;
- wa_step_from_mean (mu moved in the place of x): x differs from mu in every channel;
- wa_coordinates_for_pixel (the moved pixel left in the axes of the photo), wa_mean_not_added_back:
  they miss the pixel in red, green, blue.

Checkpoint 4
- wa_largest_direction (the eigenvector of the largest eigenvalue as the normal): three different
  eigenvalues, the normal's the smallest by a factor of 6 at least;
- wa_plane_through_origin (d = 0), wa_normal_not_unit (d = n . mean with the whole normal),
  wa_normal_downwards (the other sign of d): d is not 0, and den is 3 or 7;
- wa_first_point (d from the first row of P): the first point is off the plane;
- wa_variance_for_distance, wa_sum_not_mean, wa_n_minus_one (lam3, sqrt(6 lam3), sqrt(6 lam3 / 5)):
  lam3 is not 0 or 1;
- wa_vertical_distances (the distances measured along z): the normal is not (0, 0, 1);
- wa_regression_plane (the least-squares plane z = a x + b y + c): its normal is not along the right one.

The numbers that the pages use to show how an answer is typed (PAGE_EXAMPLES) are no entry of any
variant's answers, up to sign. The covariance matrices of the concepts beside this problem and those
of the-shape-of-a-cloud, which a learner has just worked through, are no variant's (TAKEN, up to
mirrors).

The 30 variants are drawn together, in index order from one fixed seed. No two share the covariance
matrix of the cloud, the board, or the frame and eigenvalues of the photo. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Keys named "for the pages" hold answers of an earlier checkpoint, shown from the next brief
on; ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225
TOLERANCE = 1e-4   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 40           # a wrong field misses by more than GAP times that

# ---------------------------------------------------------------- the chroma clouds

# One cloud per covariance matrix, as seen from its mean: wider along a, positive covariance.
CLOUDS = (
    # five pixels
    ((-5, 1), (-3, -3), (1, -1), (3, 0), (4, 3)),                # 0   C = [12 3; 3 4]     13, 3    (3, 1)
    ((-7, -2), (-3, -2), (0, 3), (4, -2), (6, 3)),               # 1   [22 6; 6 6]         24, 4    (3, 1)
    ((-7, -4), (-3, 2), (-1, 0), (5, 4), (6, -2)),               # 2   [24 6; 6 8]         26, 6    (3, 1)
    ((-7, -3), (-5, -1), (2, 6), (4, -2), (6, 0)),               # 3   [26 6; 6 10]        28, 8    (3, 1)
    ((-7, -4), (-6, 0), (2, 2), (5, -1), (6, 3)),                # 4   [30 9; 9 6]         33, 3    (3, 1)
    ((-7, -6), (-5, 2), (2, 5), (4, -2), (6, 1)),                # 5   [26 8; 8 14]        30, 10   (2, 1)
    ((-7, -5), (-5, -1), (2, 3), (4, 2), (6, 1)),                # 6   [26 12; 12 8]       32, 2    (2, 1)
    ((-7, -6), (-5, 1), (1, 2), (4, 0), (7, 3)),                 # 7   [28 12; 12 10]      34, 4    (2, 1)
    ((-7, -6), (-5, -1), (-1, 4), (6, 4), (7, -1)),              # 8   [32 12; 12 14]      38, 8    (2, 1)
    ((-7, -7), (-6, 2), (0, 1), (6, 5), (7, -1)),                # 9   [34 12; 12 16]      40, 10   (2, 1)
    ((-7, -1), (-5, -3), (2, -5), (4, 3), (6, 6)),               # 10  [26 12; 12 16]      34, 8    (3, 2)
    ((-7, -3), (-5, -5), (1, 4), (4, 6), (7, -2)),               # 11  [28 12; 12 18]      36, 10   (3, 2)
    # six pixels
    ((-6, -2), (-3, -2), (-1, 1), (2, -2), (3, 1), (5, 4)),      # 12  [14 6; 6 5]         17, 2    (2, 1)
    ((-5, -5), (-5, 1), (-1, 0), (2, 0), (4, 4), (5, 0)),        # 13  [16 6; 6 7]         19, 4    (2, 1)
    ((-6, -2), (-5, -6), (-3, 4), (4, 0), (4, 3), (6, 1)),       # 14  [23 8; 8 11]        27, 7    (2, 1)
    ((-7, -4), (-7, -1), (2, -4), (3, 2), (3, 5), (6, 2)),       # 15  [26 10; 10 11]      31, 6    (2, 1)
    ((-5, -4), (-4, 1), (-2, -1), (-1, 1), (5, 1), (7, 2)),      # 16  [20 6; 6 4]         22, 2    (3, 1)
    ((-6, -3), (-6, 0), (0, 3), (1, -2), (4, -2), (7, 4)),       # 17  [23 6; 6 7]         25, 5    (3, 1)
    ((-6, -4), (-6, -1), (-3, 2), (3, 2), (6, -4), (6, 5)),      # 18  [27 6; 6 11]        29, 9    (3, 1)
    ((-6, -5), (-6, -2), (0, 1), (2, 0), (5, 0), (5, 6)),        # 19  [21 12; 12 11]      29, 3    (3, 2)
    ((-6, -4), (-6, 2), (-2, -2), (1, -5), (6, 2), (7, 7)),      # 20  [27 12; 12 17]      35, 9    (3, 2)
    ((-7, -6), (-7, -3), (-1, 0), (3, 3), (6, 0), (6, 6)),       # 21  [30 18; 18 15]      42, 3    (3, 2)
    ((-7, -6), (-5, -1), (-1, 3), (2, -3), (4, 5), (7, 2)),      # 22  [24 12; 12 14]      32, 6    (3, 2)
    ((-5, -3), (-5, 0), (-2, 0), (2, 2), (5, -1), (5, 2)),       # 23  [18 4; 4 3]         19, 2    (4, 1)
    ((-7, -2), (-4, -1), (-1, 2), (2, -1), (5, -2), (5, 4)),     # 24  [20 4; 4 5]         21, 4    (4, 1)
    ((-7, -3), (-4, 0), (-2, 2), (2, -3), (4, 5), (7, -1)),      # 25  [23 4; 4 8]         24, 7    (4, 1)
    ((-6, -2), (-5, -5), (1, -2), (1, 1), (3, 4), (6, 4)),       # 26  [18 12; 12 11]      27, 2    (4, 3)
    ((-7, -4), (-4, -4), (-1, -1), (2, 6), (5, 0), (5, 3)),      # 27  [20 12; 12 13]      29, 4    (4, 3)
    ((-6, -4), (-5, 1), (-2, -5), (3, -1), (4, 4), (6, 5)),      # 28  [21 12; 12 14]      30, 5    (4, 3)
    ((-6, 2), (-5, -6), (-3, -4), (3, -1), (4, 6), (7, 3)),      # 29  [24 12; 12 17]      33, 8    (4, 3)
)
# (cloud, form) by the index. The form mirrors the base cloud: "xd" keeps it (wider along a, the
# covariance positive), "xu" negates b (negative covariance), "yd" swaps a and b (wider along b),
# "yu" does both. Every cloud comes once; the families and the two sizes are spread over the indices.
PLAN = ((5, "xd"), (16, "yu"), (10, "xu"), (23, "yd"), (0, "yd"), (26, "xu"), (12, "yu"), (1, "xd"), (19, "yd"), (6, "xu"),
        (24, "xd"), (27, "yu"), (2, "yu"), (13, "xd"), (20, "xu"), (7, "yd"), (17, "xu"), (28, "yd"), (3, "xd"), (14, "yu"),
        (21, "xd"), (25, "yu"), (8, "xu"), (29, "xd"), (4, "yd"), (15, "xu"), (11, "yu"), (18, "yd"), (22, "yu"), (9, "yd"))
MAX_CHROMA = 20       # of a pixel, in size

# covariance matrices that the learner has beside the page or has just worked on, as (smaller
# diagonal entry, larger one, size of the other): the concepts `spectral-theorem` (7 2 4), `svd`
# (8 2 5), `principal-direction` (5 2 2), `quadratic-forms` (8 6 17), and the 27 clouds of
# the-shape-of-a-cloud
TAKEN = {(4, 7, 2), (5, 8, 2), (2, 5, 2), (8, 17, 6), (6, 9, 2), (8, 14, 10),
         (2, 10, 3), (5, 17, 8), (6, 11, 6), (8, 13, 6), (6, 12, 4), (6, 14, 3), (8, 14, 4), (8, 16, 3),
         (8, 20, 8), (10, 16, 4), (10, 18, 3), (10, 20, 12), (10, 22, 8), (3, 11, 3), (4, 10, 4), (5, 11, 4),
         (6, 15, 6), (9, 14, 6), (9, 15, 4), (9, 17, 3), (9, 18, 6), (10, 19, 6), (11, 16, 6), (11, 17, 4),
         (11, 19, 3), (12, 17, 6)}
# numbers that a page uses to show how an answer is typed (3/sqrt(34), -7/sqrt(34), 5/8, 23/4,
# sqrt(5/7)): no entry of any answer of a variant, up to its sign
PAGE_EXAMPLES = (3 / math.sqrt(34), 7 / math.sqrt(34), 5 / 8, 23 / 4, math.sqrt(5 / 7))


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(float(w) - float(r)) > GAP * TOLERANCE * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _apart_up_to_sign(wrong, right) -> bool:
    return _apart(wrong, right) and _apart([-float(v) for v in _flat(wrong)], right)


def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _eigen(a, b, c):
    """The whole eigenvalues of [[a, b], [b, c]], larger first, and a whole eigenvector of the larger
    one without a common factor (first entry positive), or None when they are not whole."""
    d = (a - c) ** 2 + 4 * b * b
    s = math.isqrt(d)
    if s * s != d or (a + c + s) % 2:
        return None
    l1, l2 = (a + c + s) // 2, (a + c - s) // 2
    x, y = b, l1 - a                          # the first row of M - l1 I is (a - l1, b)
    g = math.gcd(x, y)
    x, y = x // g, y // g
    return l1, l2, ([-x, -y] if x < 0 else [x, y])


def _raw_first(R):
    """The unit eigenvector of the larger eigenvalue of a symmetric 2x2 matrix, and that eigenvalue."""
    (a, b), (_, c) = R
    lam = (a + c + math.sqrt((a - c) ** 2 + 4 * b * b)) / 2
    x, y = (b, lam - a) if abs(b) > 1e-12 else ((1.0, 0.0) if a >= c else (0.0, 1.0))
    size = math.hypot(x, y)
    return (x / size, y / size), lam


def _formed(cloud, form):
    out = [(x, -y) if form[1] == "u" else (x, y) for x, y in cloud]
    return [(y, x) for x, y in out] if form[0] == "y" else out


def _cloud(rng, index) -> dict:
    which, form = PLAN[index]
    devs = _formed(CLOUDS[which], form)
    if rng.integers(2):                                     # the same cloud, turned by half a turn
        devs = [(-x, -y) for x, y in devs]
    n = len(devs)
    S = [[sum(r[i] * r[j] for r in devs) for j in (0, 1)] for i in (0, 1)]
    C = [[v // n for v in row] for row in S]
    l1, l2, t = _eigen(C[0][0], C[0][1], C[1][1])
    while True:
        devs = [devs[i] for i in rng.permutation(n)]
        mean = [int(rng.integers(-13, 14)) for _ in (0, 1)]
        P = [[mean[0] + x, mean[1] + y] for x, y in devs]
        if max(abs(v) for r in P for v in r) > MAX_CHROMA or not 40 <= mean[0] ** 2 + mean[1] ** 2:
            continue
        if abs(mean[0]) == abs(mean[1]) or 0 in mean:
            continue
        # the raw table P^T P / n = C + mean mean^T: its first eigenvector is well off t (wa_not_centred)
        R = [[C[i][j] + mean[i] * mean[j] for j in (0, 1)] for i in (0, 1)]
        raw, _ = _raw_first(R)
        sine = abs(raw[0] * t[1] - raw[1] * t[0]) / math.hypot(*t)
        if not 0.34 < sine or mean[0] * t[0] + mean[1] * t[1] == 0:
            continue
        # the pixel that checkpoint 2 rebuilds: the one furthest from the line among those whose score is not small
        len2 = t[0] ** 2 + t[1] ** 2
        along = [x * t[0] + y * t[1] for x, y in devs]          # the scores, times |t|
        off = [-x * t[1] + y * t[0] for x, y in devs]           # the scores along the other direction, times |t|
        far = [i for i in range(n) if 2 * abs(along[i]) >= max(abs(v) for v in along)]
        k = max(far, key=lambda i: (abs(off[i]), -i))
        cloud = {"n": n, "family": len2, "P": P, "k": k + 1,
                 # for the pages after checkpoint 1, and the briefs that follow
                 "mean": mean, "X": [list(d) for d in devs], "C": C, "lam1": l1, "lam2": l2, "t": t, "len2": len2}
        if _passes(_check_cloud, cloud):                    # every rule of the docstring
            return cloud


# ---------------------------------------------------------------- the colours of a photo

BASES = {3: (1, 2, 2), 7: (2, 3, 6)}
ALPHAS = ([1, 2], [-1, 1], [2, 1])
# lams as multiples of den^2, the first a square: (the root of the first, the others it may go with).
# The first is at least 324: with less, the strips of colour along the axes hardly differ
SPREADS = {3: ((6, (3, 4, 5, 6, 8), (1, 2, 3, 4)), (8, (4, 5, 6, 8, 10), (1, 2, 3, 4))),
           7: ((4, (2, 3, 4), (1, 2, 3)),)}


def _frames(den) -> list:
    """Every whole frame of the family: three columns at right angles, each a signed permutation of
    the base and so of length den, the first with three positive entries."""
    base = BASES[den]
    signed = sorted({tuple(s * v for s, v in zip(signs, perm)) for perm in itertools.permutations(base)
                     for signs in itertools.product((1, -1), repeat=3)})
    out = []
    for m1 in sorted(set(itertools.permutations(base))):
        side = [v for v in signed if sum(a * b for a, b in zip(m1, v)) == 0]
        for m2 in side:
            for m3 in side:
                if sum(a * b for a, b in zip(m2, m3)) == 0:
                    out.append((m1, m2, m3))
    return out


def _colour(rng, index, seen) -> dict:
    den = (3, 7)[index % 2]
    alpha = ALPHAS[index % 3]
    frames = _frames(den)
    while True:
        m = frames[int(rng.integers(len(frames)))]
        M = [[m[j][i] for j in range(3)] for i in range(3)]        # the vectors are its columns
        if all(M[i][j] == M[j][i] for i in range(3) for j in range(3)):
            continue                                               # a symmetric M: rows and columns agree
        root, seconds, thirds = SPREADS[den][int(rng.integers(len(SPREADS[den])))]
        k2, k3 = int(rng.choice(seconds)), int(rng.choice(thirds))
        if not (k3 < k2 and 4 * k2 <= root * root):
            continue
        ks = [root * root, k2, k3]
        lams = [den * den * k for k in ks]
        C = [[sum(ks[j] * M[r][j] * M[c][j] for j in range(3)) for c in range(3)] for r in range(3)]
        if min(v for row in C for v in row) <= 0:
            continue                                               # the page says that every entry is positive
        mu = [int(v) for v in rng.integers(70, 186, size=3)]
        if max(mu) - min(mu) < 25 or len(set(mu)) < 3:
            continue                                               # a colour, not a grey
        # the pixel: whole coordinates in the axes, within about two standard deviations along each
        sd = [math.sqrt(v) for v in lams]
        c = [int(rng.integers(-int(1.6 * sd[0]), int(1.6 * sd[0]) + 1)),
             int(rng.integers(-int(2 * sd[1]), int(2 * sd[1]) + 1)),
             int(rng.integers(-int(2 * sd[2]), int(2 * sd[2]) + 1))]
        if 0 in c or len({abs(v) for v in c}) < 3 or abs(c[0]) < 0.4 * sd[0] or abs(c[1]) < 2 or abs(c[2]) < 2:
            continue
        v = [sum(M[i][j] * c[j] for j in range(3)) for i in range(3)]
        if any(t % den for t in v):
            continue                                               # the pixel is whole
        v = [t // den for t in v]
        x = [mu[i] + v[i] for i in range(3)]
        step = Fraction(alpha[0] * root, alpha[1])                 # alpha sqrt(lam1) / den
        moved = [x[i] + step * M[i][0] for i in range(3)]
        if 0 in v or not all(8 <= t <= 247 for t in x + moved):
            continue
        key = ("colour", tuple(map(tuple, M)), tuple(lams))
        colour = {"den": den, "M": M, "lams": lams, "mu": mu, "C": C, "x": x, "alpha": alpha}
        if key in seen or ("colour mu", tuple(mu)) in seen or not _passes(_check_colour, colour):
            continue
        seen.update([key, ("colour mu", tuple(mu))])
        return colour


# ---------------------------------------------------------------- the board

# (den, u, w, normal, the six points as seen from their mean)   # the eigenvalues of S / 6, for u, w and the normal
BOARDS = (
    (3, (1, -2, -2), (2, 2, -1), (2, -1, 2), ((-3, -4, 0), (-3, 3, 5), (-1, 0, 2), (1, -3, -3), (2, 6, 0), (4, -2, -4))),   # 52/3, 31/3, 1/3
    (3, (-2, -1, -2), (2, -2, -1), (-1, -2, 2), ((-4, 3, 0), (-3, -2, -3), (-1, 2, 3), (0, -3, -4), (3, -2, 1), (5, 2, 3))),   # 41/3, 26/3, 2/3
    (3, (-2, 2, 1), (-1, -2, 2), (2, 1, 2), ((-3, -5, 3), (-3, 5, -1), (-2, 0, 5), (2, -5, 1), (2, 3, -3), (4, 2, -5))),   # 31/3, 67/3, 4/3
    (3, (-2, -2, -1), (1, -2, 2), (-2, 1, 2), ((-4, -1, -1), (-2, -6, 1), (-2, 0, -5), (1, 6, -1), (2, 1, 3), (5, 0, 3))),   # 47/3, 35/3, 5/3
    (3, (-1, -2, -2), (2, -2, 1), (-2, -1, 2), ((-3, -5, -4), (-3, 0, 0), (-2, 4, -3), (0, 4, 1), (3, 2, 6), (5, -5, 0))),   # 52/3, 43/3, 7/3
    (3, (-2, 1, 2), (1, -2, 2), (2, 2, 1), ((-3, 2, 0), (-2, 0, 3), (-2, 4, -2), (2, -4, 5), (2, 0, -2), (3, -2, -4))),   # 28/3, 37/3, 1/3
    (3, (2, -1, 2), (2, 2, -1), (-1, 2, 2), ((-5, -1, 0), (-2, -5, 2), (-2, 1, -2), (1, 4, -4), (3, -1, 4), (5, 2, 0))),   # 32/3, 44/3, 2/3
    (3, (-1, -2, 2), (2, 1, 2), (-2, 2, 1), ((-4, -4, 3), (-2, -2, -3), (-1, 2, -4), (2, -2, 5), (2, 4, 1), (3, 2, -2))),   # 43/3, 28/3, 4/3
    (3, (-2, -2, -1), (2, -1, -2), (1, -2, 2), ((-6, -1, -1), (-2, -6, -2), (-2, 1, 3), (2, 4, 4), (3, -1, -4), (5, 3, 0))),   # 59/3, 32/3, 5/3
    (3, (1, -2, -2), (2, -1, 2), (-2, -2, 1), ((-4, 4, 1), (-1, 2, 2), (0, 0, -3), (1, -4, -5), (1, -2, 2), (3, 0, 3))),   # 38/3, 20/3, 2/3
    (3, (-1, -2, -2), (2, 1, -2), (2, -2, 1), ((-6, -3, 1), (-3, -2, 6), (0, -4, -5), (1, 4, 4), (4, 2, -1), (4, 3, -5))),   # 43/3, 73/3, 4/3
    (3, (-2, -1, 2), (2, -2, 1), (1, 2, 2), ((-4, -4, 3), (-4, 4, -1), (-1, 3, -3), (0, -2, 5), (4, 0, -1), (5, -1, -3))),   # 47/3, 35/3, 5/3
    (3, (-2, -2, 1), (2, -1, 2), (-1, 2, 2), ((-6, -1, -3), (-1, -2, 3), (-1, 4, -3), (2, -3, 3), (3, 0, 2), (3, 2, -2))),   # 26/3, 41/3, 2/3
    (3, (1, -2, -2), (2, 2, -1), (2, -1, 2), ((-5, -2, 2), (-2, -3, 1), (0, 1, 3), (2, 3, -3), (2, 5, 1), (3, -4, -4))),   # 31/3, 40/3, 4/3
    (3, (-1, -2, 2), (2, -2, -1), (2, 1, 2), ((-4, 2, 0), (-2, -2, 6), (-1, -5, 2), (0, 6, -2), (3, -3, -2), (4, 2, -4))),   # 59/3, 32/3, 5/3
    (7, (3, -6, -2), (6, 2, 3), (-2, -3, 6), ((-6, 3, 0), (-3, -4, -3), (0, -2, -2), (2, 4, 2), (3, -2, 1), (4, 1, 2))),   # 29/3, 43/3, 1/3
    (7, (-6, -3, 2), (3, -2, 6), (-2, 6, 3), ((-5, -1, -3), (-4, 0, 1), (-2, -4, 5), (2, 1, -2), (3, 1, 1), (6, 3, -2))),   # 58/3, 23/3, 2/3
    (7, (-2, -6, -3), (3, 2, -6), (6, -3, 2), ((-3, -3, 4), (-2, -5, -2), (0, -3, -6), (0, 6, 2), (1, 1, 4), (4, 4, -2))),   # 20, 13, 4/3
    (7, (2, -3, -6), (6, -2, 3), (-3, -6, 2), ((-3, -1, -6), (-2, 2, 5), (-2, 4, 2), (-1, -1, -2), (2, -2, 3), (6, -2, -2))),   # 47/3, 11, 5/3
    (7, (2, -3, 6), (3, 6, 2), (-6, 2, 3), ((-1, -2, 1), (-1, -1, -2), (-1, 2, -5), (-1, 3, -2), (1, -4, 4), (3, 2, 4))),   # 43/3, 5, 1/3
    (7, (-6, -2, 3), (3, -6, 2), (2, 3, 6), ((-5, 1, 2), (-3, -4, 3), (-1, 4, -3), (1, -3, 0), (2, 3, -1), (6, -1, -1))),   # 44/3, 10, 2/3
    (7, (2, -3, -6), (3, 6, -2), (6, -2, 3), ((-3, -6, -1), (-2, 4, 3), (-1, -2, 5), (1, -2, -2), (2, 4, -1), (3, 2, -4))),   # 32/3, 46/3, 4/3
    (7, (-6, -2, 3), (-2, -3, -6), (3, -6, 2), ((-6, -1, 3), (-2, -4, -4), (1, 0, -6), (2, 2, 4), (2, 3, 1), (3, 0, 2))),   # 11, 47/3, 5/3
    (7, (-3, -2, -6), (-2, -6, 3), (-6, 3, 2), ((-2, -5, 4), (-1, -2, -2), (0, -2, 1), (0, 1, -2), (0, 4, -3), (3, 4, 2))),   # 5, 43/3, 1/3
    (7, (-3, -6, 2), (6, -2, 3), (-2, 3, 6), ((-5, -3, 1), (-3, -1, -2), (-1, 5, -3), (1, 3, 0), (2, -2, 1), (6, -2, 3))),   # 10, 44/3, 2/3
    (7, (-6, 3, 2), (-3, -2, -6), (-2, -6, 3), ((-6, 2, -1), (-2, -4, -5), (1, 0, -4), (1, 2, 6), (2, -1, -1), (4, 1, 5))),   # 25/3, 67/3, 4/3
    (7, (2, -6, 3), (3, -2, -6), (6, 3, 2), ((-3, 2, 1), (-2, 5, 0), (0, -5, 2), (0, 0, 6), (1, 0, -5), (4, -2, -4))),   # 11, 47/3, 5/3
    (7, (-6, -2, -3), (-2, -3, 6), (-3, 6, 2), ((-4, -3, 3), (-2, -2, 0), (-2, 1, -3), (1, 2, -4), (3, 0, 6), (4, 2, -2))),   # 29/3, 43/3, 1/3
    (7, (-6, 2, 3), (2, -3, 6), (3, 6, 2), ((-6, 3, -2), (-1, 1, 3), (1, -2, 5), (1, 0, -3), (2, -3, 2), (3, 1, -5))),   # 10, 44/3, 2/3
    (7, (-6, 2, 3), (-3, -6, -2), (2, -3, 6), ((-6, 0, 1), (-2, -3, -1), (-2, 1, 3), (2, 6, 1), (4, -3, -4), (4, -1, 0))),   # 46/3, 32/3, 4/3
)
MAX_CM = 16


def _board(rng, index, used) -> dict:
    den = (7, 3)[index % 2]                                  # the other frame than the photo's
    which = [i for i, b in enumerate(BOARDS) if b[0] == den and i not in used][0]
    used.add(which)
    _, u, w, normal, devs = BOARDS[which]
    low = [1 - min(d[k] for d in devs) for k in range(3)]
    while True:
        devs = [devs[i] for i in rng.permutation(6)]
        mean = [int(rng.integers(low[k], MAX_CM - max(d[k] for d in devs) + 1)) for k in range(3)]
        P = [[mean[k] + d[k] for k in range(3)] for d in devs]
        S = [[sum(d[i] * d[j] for d in devs) for j in range(3)] for i in range(3)]
        su, sw = (int(rng.choice([1, -1])) for _ in range(2))
        a, b = [su * v for v in u], [sw * v for v in w]
        if rng.integers(2):
            a, b = b, a
        board = {"den": den, "P": P, "S": S, "u": a, "w": b,
                 # for the page after
                 "mean": mean, "normal": list(normal)}
        if _passes(_check_plane, board, 10 - den):          # every rule of the docstring
            return board


# ---------------------------------------------------------------- the rules, checked

def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _check_cloud(c) -> list:
    """The cloud, from the table alone; returns its answers."""
    P, n = [tuple(r) for r in c["P"]], c["n"]
    assert n == len(P) == len(set(P)) and n in (5, 6)
    sums = [sum(r[k] for r in P) for k in (0, 1)]
    assert all(s % n == 0 for s in sums) and [s // n for s in sums] == c["mean"]
    mean = c["mean"]
    X = [[x - mean[0], y - mean[1]] for x, y in P]
    assert X == c["X"] and tuple(mean) not in P and max(abs(v) for r in P for v in r) <= MAX_CHROMA
    assert not any((-x, -y) in [tuple(r) for r in X] for x, y in X)        # no pixel mirrored through the mean
    S = [[sum(r[i] * r[j] for r in X) for j in (0, 1)] for i in (0, 1)]
    assert all(v % n == 0 for row in S for v in row)
    C = [[v // n for v in row] for row in S]
    a, b, d = C[0][0], C[0][1], C[1][1]
    assert C == c["C"] and b != 0 and a != d
    assert (min(a, d), max(a, d), abs(b)) not in TAKEN
    l1, l2, t = _eigen(a, b, d)
    assert (l1, l2, t) == (c["lam1"], c["lam2"], c["t"]) and l2 >= 2 and 3 * l2 <= l1 <= 16 * l2
    len2 = t[0] ** 2 + t[1] ** 2
    assert len2 == c["len2"] == c["family"] and len2 in (5, 10, 13, 17, 25) and all(t) and abs(t[0]) != abs(t[1])
    size = math.sqrt(len2)
    q1, q2 = [v / size for v in t], [-t[1] / size, t[0] / size]
    total = l1 + l2
    assert a + d == total
    share = Fraction(l1, total)
    # checkpoint 1's wrong answers
    R = [[C[i][j] + mean[i] * mean[j] for j in (0, 1)] for i in (0, 1)]    # P^T P / n
    raw, raw_lam = _raw_first(R)
    assert R[0][1] != 0                                                 # its eigenvectors lie along no axis either
    assert _apart_up_to_sign(raw, q1) and abs(raw[0] * q1[1] - raw[1] * q1[0]) > 0.34
    assert _apart([raw_lam], [l1])
    assert _apart_up_to_sign(q2, q1) and _apart([l2], [l1]) and _apart([Fraction(l2, total)], [share])
    assert _apart([math.sqrt(l1) / (math.sqrt(l1) + math.sqrt(l2))], [share])
    assert _apart([Fraction(max(a, d), total)], [share])
    assert _apart([l1 * n / (n - 1)], [l1]) and _apart([l1 * n], [l1]) and _apart_up_to_sign(t, q1)
    assert _apart_up_to_sign([v / math.hypot(a, b) for v in (a, b)], q1)                          # wa_regression_line
    # checkpoint 2
    k = c["k"] - 1
    scores = [_dot(x, q1) for x in X]
    other = [_dot(x, q2) for x in X]
    assert abs(sum(z * z for z in scores) / n - l1) < 1e-9 and abs(sum(z * z for z in other) / n - l2) < 1e-9
    back = [mean[i] + scores[k] * q1[i] for i in (0, 1)]
    raw_scores = [_dot(r, q1) for r in P]
    assert _apart_up_to_sign(raw_scores, scores)
    raw_back = [raw_scores[k] * q1[i] for i in (0, 1)]
    raw_mse = sum((r[0] - _dot(r, q1) * q1[0]) ** 2 + (r[1] - _dot(r, q1) * q1[1]) ** 2 for r in P) / n
    assert _apart(raw_back, back) and _apart([raw_mse], [l2])
    assert _apart([scores[k] * v for v in q1], back) and _apart(P[k], back) and _apart(mean, back)
    assert _apart_up_to_sign([_dot(x, t) for x in X], scores) and _apart_up_to_sign(other, scores)
    assert _apart([math.sqrt(l2)], [l2]) and _apart([n * l2], [l2]) and _apart([l2 / 2], [l2]) and _apart([l1], [l2])
    assert len({round(z, 6) for z in scores}) == n                       # no two pixels land on one place of the line
    return [*q1, l1, share, *scores, *back, l2]


def _check_colour(f) -> list:
    """The photo; returns its answers."""
    den, M, lams, mu, x = f["den"], f["M"], f["lams"], f["mu"], f["x"]
    cols = [[M[i][j] for i in range(3)] for j in range(3)]
    assert den in (3, 7) and all(_dot(cols[i], cols[j]) == (den * den if i == j else 0) for i in range(3) for j in range(3))
    assert min(cols[0]) > 0 and M != [list(r) for r in zip(*M)]
    assert lams[0] > lams[1] > lams[2] > 0 and all(v % (den * den) == 0 for v in lams) and lams[0] >= 4 * lams[1]
    root = math.isqrt(lams[0])
    assert root * root == lams[0] and root % den == 0 and lams[0] >= 324
    C3 = [[Fraction(sum(lams[j] * M[r][j] * M[s][j] for j in range(3)), den * den) for s in range(3)] for r in range(3)]
    assert C3 == f["C"] and min(v for row in C3 for v in row) > 0
    assert all(sum(C3[i][j] * cols[k][j] for j in range(3)) == lams[k] * cols[k][i] for k in range(3) for i in range(3))
    v = [x[i] - mu[i] for i in range(3)]
    coords = [Fraction(_dot(cols[j], v), den) for j in range(3)]
    assert all(t.denominator == 1 and t != 0 for t in coords) and 0 not in v
    alpha = Fraction(*f["alpha"])
    assert f["alpha"] in ALPHAS
    moved = [x[i] + alpha * root * Fraction(M[i][0], den) for i in range(3)]
    assert all(0 <= t <= 255 for t in x + moved + mu)
    assert _apart([Fraction(_dot(cols[j], x), den) for j in range(3)], coords)                     # wa_not_centred
    assert _apart([Fraction(_dot(M[i], v), den) for i in range(3)], coords)                        # wa_axes_as_rows
    assert _apart([_dot(cols[j], v) for j in range(3)], coords)                                    # wa_axes_not_unit
    assert _apart([x[i] + alpha * root * M[i][0] for i in range(3)], moved)
    assert _apart([x[i] + alpha * lams[0] * Fraction(M[i][0], den) for i in range(3)], moved)       # wa_lambda_not_rooted
    assert _apart([x[i] + alpha * Fraction(M[i][0], den) for i in range(3)], moved)                 # wa_alpha_only
    assert _apart([mu[i] + alpha * root * Fraction(M[i][0], den) for i in range(3)], moved)         # wa_step_from_mean
    assert _apart([coords[0] + alpha * root, coords[1], coords[2]], moved)                         # wa_coordinates_for_pixel
    assert _apart([moved[i] - mu[i] for i in range(3)], moved)                                     # wa_mean_not_added_back
    return [*coords, *moved]


def _check_plane(g, den) -> list:
    """The board, from the table alone (`den` is the photo's); returns its answers."""
    B = [tuple(r) for r in g["P"]]
    assert len(B) == len(set(B)) == 6 and all(1 <= t <= MAX_CM for r in B for t in r)
    sums = [sum(r[k] for r in B) for k in range(3)]
    assert all(s % 6 == 0 for s in sums) and [s // 6 for s in sums] == g["mean"]
    bm = g["mean"]
    D = [[r[k] - bm[k] for k in range(3)] for r in B]
    assert not any(tuple(-t for t in d) in [tuple(e) for e in D] for d in D) and [0, 0, 0] not in D
    S3 = [[sum(d[i] * d[j] for d in D) for j in range(3)] for i in range(3)]
    assert S3 == g["S"]
    u, w, bden = g["u"], g["w"], g["den"]
    cross = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
    assert _dot(u, w) == 0 and _dot(u, u) == _dot(w, w) == bden * bden and all(t % bden == 0 for t in cross)
    normal = [t // bden for t in cross]
    normal = normal if normal[2] > 0 else [-t for t in normal]
    assert normal == g["normal"] and normal[2] > 0 and _dot(normal, normal) == bden * bden and bden == 10 - den
    lam = []
    for vec in (u, w, normal):
        Sv = [_dot(row, vec) for row in S3]
        ratio = Fraction(_dot(Sv, vec), 6 * bden * bden)
        assert all(Sv[i] == 6 * ratio * vec[i] for i in range(3))                                  # an eigenvector of S / 6
        lam.append(ratio)
    lu, lw, l3 = lam
    assert lu != lw and 0 < 6 * l3 <= min(lu, lw) and max(lu, lw) <= 3 * min(lu, lw) and l3 != 1
    unit = [Fraction(t, bden) for t in normal]
    dist = [_dot(unit, d) for d in D]
    assert sum(t * t for t in dist) / 6 == l3 and dist[0] != 0 and sum(1 for t in dist if t) >= 5
    dd, rms = _dot(unit, bm), math.sqrt(l3)
    assert dd != 0 and len(set(bm)) == 3
    first = u if lu > lw else w
    assert _apart([0], [dd]) and _apart([-dd], [dd]) and _apart([_dot(normal, bm)], [dd]) and _apart([_dot(unit, B[0])], [dd])
    assert _apart([math.sqrt(max(lu, lw))], [rms]) and _apart([_dot(first, bm) / bden], [dd]) and _apart([-_dot(first, bm) / bden], [dd])
    assert _apart([l3], [rms]) and _apart([math.sqrt(6 * l3)], [rms]) and _apart([math.sqrt(6 * l3 / 5)], [rms])
    assert _apart([rms * bden / normal[2]], [rms])
    (xx, xy, xz), (_, yy, yz), _ = S3                                                             # wa_regression_plane
    steep = [xy * yz - xz * yy, xy * xz - yz * xx, xx * yy - xy * xy]                             # its normal, (-a, -b, 1) times det
    length = math.sqrt(_dot(steep, steep))
    assert steep[2] > 0 and _apart([t / length for t in steep], unit)
    return [*normal, dd, rms]


def _no_example(answers):
    """The pages' examples are no entry of an answer, whatever its sign."""
    assert all(abs(abs(float(e)) - abs(float(t))) > 1e-3 for e in PAGE_EXAMPLES for t in answers)


def _passes(check, *args) -> bool:
    try:
        _no_example(check(*args))
        return True
    except AssertionError:
        return False


def _checks(p):
    _no_example(_check_cloud(p["cloud"]) + _check_colour(p["colour"]) + _check_plane(p["plane"], p["colour"]["den"]))


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, seen, used, _ALL = np.random.default_rng(SEED), set(), set(), []
        for i in range(COUNT):
            p = {"cloud": _cloud(draw, i), "colour": _colour(draw, i, seen), "plane": _board(draw, i, used)}
            _checks(p)
            _ALL.append(p)
        assert len({tuple(map(tuple, p["cloud"]["C"])) for p in _ALL}) == COUNT
        assert len(used) == COUNT and sorted(c for c, _ in PLAN) == list(range(COUNT))
    return _ALL[index]
