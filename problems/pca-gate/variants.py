"""Variants of pca-gate (F-011): one colour cluster per attempt.

A tracker took `n` samples of an object's colour. `P` holds their chroma (a, b), one sample per row,
whole numbers. Their mean is whole, and their covariance matrix C = X^T X / n (X the centred table)
has the eigenvalues s1^2 > s2^2, the squares of two whole numbers, with a whole eigenvector t of the
larger one that lies along no axis and no diagonal. So C^(-1/2) is a matrix of fractions. C itself
is whole, or its entries are fifths. `pix` is a pixel of the object in a later frame, `g` and `h` are
two pixels of a new frame; all three are whole.

    n     = 5 | 6                   how many samples (CLOUDS)
    frame = "2-1" | "3-1" | "4-3"   the sizes of the two entries of t (CLOUDS)
    wide  = "a" | "b"               along which axis of the chroma plane the variance is larger (PLAN)
    lean  = "up" | "down"           the sign of the covariance: positive, and the cluster runs up to
                                    the right in the figures (b is drawn upwards), or negative (PLAN)

    checkpoint 1   covariance-matrix: the mean and C
    checkpoint 2   pca: the unit vector t / |t| (up to sign), its share s1^2 / (s1^2 + s2^2) of the
                   total variance, and `pix` rebuilt from its score, mean + (d . t) t / |t|^2 with
                   d = pix - mean
    checkpoint 3   whitening: W = C^(-1/2) = t t^T / (|t|^2 s1) + u u^T / (|t|^2 s2), u at a right
                   angle to t, and the squared Mahalanobis distances of g and of h,
                   (d . t)^2 / (|t|^2 s1^2) + (d . u)^2 / (|t|^2 s2^2)

Clusters are built, not drawn at random: five or six whole points with a whole mean almost never
have a covariance matrix with square eigenvalues. The sum of the squares of whole numbers that add
up to 0 is even, so both diagonal entries of n C are even, and with whole eigenvectors as short as
these that leaves few matrices. Seven are used, up to mirrors. Left out are the one with the
eigenvalues 64 and 36 (a cluster so round that the squared distances of g and h come out as
3733/720) and the one with 81 and 1 (a cluster so thin that the least-squares line lies along t to a
third of a degree, and gives the right share). CLOUDS holds clusters for the seven as seen from
their mean, in the base form (wider along a, positive covariance), from a search over whole points
(not kept); `_checks` computes every property again from the points alone. The matrix with the
eigenvalues 36 and 4 and the eigenvector (2, 1) is taken at twice its size (144 and 16): at its own
size it has no cluster without a sample along q_1. A variant mirrors its cluster (PLAN), turns it by
half a turn or not, puts the mean somewhere and shuffles the rows. A covariance matrix comes once
for a number of samples: 28 matrices in 30 variants, two of them once from five samples and once
from six. Some matrices have fewer clusters than forms: variants on one cluster differ by the
mirror, the mean and the pixels. No sample lies within 2.5 chroma units of the mean, where its dot
would hide the mean in the figures, and no two samples within 2.2 of each other.

`g` is nearer to the mean than `h` in the plain distance and stands outside the limit d^2 < 5.99 of
the page after checkpoint 3 (LIMIT); `h` stands inside it. The step from the mean to g lies more
across the cluster than along it, and the step to h more along it than across, as that page says.
The step to `pix` goes more along the cluster than across it: its score holds more than it loses.
Every sample and every pixel is a colour that a screen can show at the lightness of the figures
(`_shown`).

What is rejected, with the wrong answer it keeps out. All of it is checked in `_checks`: a wrong
field must miss the reference by more than GAP times the form's tolerance (`_apart`).

Checkpoint 1
- wa_not_centred (P^T P / n = C + mean mean^T): the mean is not (0, 0);
- wa_n_minus_one, wa_not_divided, wa_divided_by_entries (C times n / (n - 1), times n, or half of
  it): C is not 0;
- wa_a_and_b_swapped (the mean and the diagonal of C the other way round): the two entries of the
  mean differ in size, and so do the two variances;
- wa_covariance_forgotten (the two variances alone): the covariance is not 0;
- wa_rows_times_rows (X X^T / n): it has n rows, never two.

Checkpoint 2
- wa_smallest_first (the eigenpair that np.linalg.eigh lists first): s1 > s2, and both scores of
  pix are not 0;
- wa_not_unit (t itself, and the pixel rebuilt with it): |t|^2 >= 5 and the score of pix is not 0;
- wa_entries_swapped (b in the top box): the two entries of t differ in size;
- wa_regression_line, wa_regression_other_way (the direction (C_aa, C_ab) of the least-squares
  line of b over a, and (C_ab, C_bb) of the line of a over b): neither lies along t. The share
  taken along such a line is a harder case. It differs from the right one by the square of a small
  angle only: 0.9408 for 16/17 = 0.9412 on the six variants with the eigenvalues 64 and 4, which
  is twice the form's tolerance. So this one field is asked to miss by SHARE_GAP times the
  tolerance, not by GAP times, and thinner clusters than those are not used;
- wa_farthest_sample (the direction from the mean to the sample farthest from it): no row of X lies
  along t or at a right angle to it, so that no row can be copied for q_1 either. The share taken
  along that sample misses by SAMPLE_GAP times the tolerance;
- wa_larger_axis (the axis with the larger variance for q_1, and the larger diagonal entry of C over
  the total): the covariance is not 0;
- wa_share_of_sigmas (s1 / (s1 + s2)), wa_ratio_for_share (s1^2 / s2^2), and, with no file of their
  own, the share of q_2 and s2^2 / s1^2: s1 > s2;
- wa_mean_direction (the unit vector from the grey at (0, 0) to the mean), wa_raw_table (the first
  eigenvector of P^T P / n, which points almost the same way): neither lies along t, on either
  side, and the share taken along either is not the right one;
- wa_not_centred (the score taken from pix, not from pix - mean) and wa_through_the_origin (pix
  dropped onto the line through (0, 0)): the mean is neither along t nor at a right angle to it;
- wa_mean_not_added_back (the score times q_1): the mean is not (0, 0);
- wa_pixel_kept (pix itself), wa_leftover_for_rebuilt (what the score does not hold, added to the
  mean): pix is off the line, by 0.9 chroma units at least, and its score is larger than that in
  size, and 1.4 at least.

Checkpoint 3
- wa_inverse_not_rooted (C^-1 for W), wa_root_not_inverted (C^(1/2)), wa_eigenvalues_swapped:
  s1 > s2 and s1 > 1;
- wa_variances_only (the diagonal of C alone, for W and for the distances), wa_cross_term_once
  (the entry beside the diagonal of C^-1 counted once), wa_inverse_signs_not_flipped: the
  covariance is not 0, and no pixel has an entry of its offset from the mean equal to 0;
- wa_diagonal_left_in_place (C^-1 with the two diagonal entries of C not swapped): the two variances
  differ, and so do the sizes of the two entries of either offset;
- wa_pca_whitening (Lambda^(-1/2) Q^T, with either sign of q_2) and its transpose: neither is
  symmetric;
- wa_not_normalised (t and u not divided by their length): |t|^2 >= 5;
- wa_root_entry_by_entry (the root of every entry of C^-1): it is not W;
- wa_plain_distance, wa_c_not_inverted, wa_determinant_forgotten, wa_not_centred (the pixel itself
  for its offset), wa_distance_not_squared: none is the answer for g or for h (no squared distance
  is 0 or 1);
- wa_pixels_swapped: the two squared distances differ.

No field can be copied from another, or from the page: pix, g and h are no sample and no sample
mirrored in the mean, g and h are not pix; the rebuilt pixel is not the mean, not pix, and 2 chroma
units or more from every sample.
The typing examples of the pages (PAGE_EXAMPLES) are no entry of any answer, up to sign.

The covariance matrices of the practice problems of the block (the-shape-of-a-cloud,
fewer-numbers-per-point, distance-in-units-of-spread) and of the concepts are no variant's, nor a
mirror or a multiple of one (TAKEN); the whole matrices in C^-1 and in W are none of the concepts'
(EXAMPLES).

The 30 variants are drawn together, in index order from one fixed seed. The pixels g and h are
taken among the forty pairs with the smallest denominators in their squared distances, and among
those the ones whose distances the earlier variants have least often. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. It holds no answers: the pages take the mean, C and the rest from `show` in figures.py.
"""

import math
from fractions import Fraction

COUNT = 30
SEED = 20261225
TOLERANCE = 1e-4   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 20           # a wrong field misses by more than GAP times that
SHARE_GAP = 1.5    # but the share along a least-squares line by this many times only (see the docstring)
SAMPLE_GAP = 10    # and the share along the sample farthest from the mean by this many
LIMIT = Fraction(599, 100)                     # a pixel passes when d^2 < 5.99
INSIDE = (Fraction(3, 2), Fraction(27, 5))     # d^2 of the pixel inside the limit
OUTSIDE = (Fraction(13, 2), Fraction(13))      # and of the one outside it
LIGHTNESS = 68.0                               # of the figures (figures.py draws with the same)

# Clusters as seen from their mean, in the base form: wider along a, positive covariance. After
# each matrix: its eigenvalues and the eigenvector t of the larger one.
CLOUDS = (
    ((-17, -11), (-7, -1), (2, 6), (9, 7), (13, -1)),               # 0   5 C = [592 256; 256 208]  144, 16   (2, 1)
    ((-5, -2), (-2, -3), (-2, 3), (4, 2), (5, 0)),                  # 1   5 C = [74 18; 18 26]      16, 4     (3, 1)
    ((-6, -2), (-2, -2), (0, 4), (3, -1), (5, 1)),                  # 2
    ((-6, -1), (-3, -2), (2, 4), (3, -2), (4, 1)),                  # 3
    ((-5, -3), (-4, 0), (1, 3), (4, -2), (4, 2)),                   # 4
    ((-8, -4), (-5, -1), (1, 3), (5, 3), (7, -1)),                  # 5   5 C = [164 48; 48 36]     36, 4     (3, 1)
    ((-9, -3), (-4, 0), (3, -3), (3, 3), (7, 3)),                   # 6
    ((-10, -4), (-8, -1), (3, -2), (6, 5), (9, 2)),                 # 7   C = [58 18; 18 10]        64, 4     (3, 1)
    ((-11, -3), (-4, 0), (-2, -2), (7, -1), (10, 6)),               # 8
    ((-13, -1), (-3, -7), (1, 5), (6, -2), (9, 5)),                 # 9   5 C = [296 72; 72 104]    64, 16    (3, 1)
    ((-11, -7), (-6, 2), (3, -1), (3, 7), (11, -1)),                # 10
    ((-11, -5), (-5, 5), (-1, -3), (7, -3), (10, 6)),               # 11
    ((-12, -2), (-4, 0), (0, -6), (6, 8), (10, 0)),                 # 12
    ((-10, -3), (0, -4), (2, -3), (2, 9), (6, 1)),                  # 13  5 C = [144 48; 48 116]    36, 16    (4, 3)
    ((-6, -7), (-6, 5), (0, -4), (6, 1), (6, 5)),                   # 14
    ((-8, 0), (-2, -9), (-2, 3), (6, 1), (6, 5)),                   # 15
    ((-13, -3), (-7, -3), (2, -3), (3, 2), (6, 5), (9, 2)),         # 16  C = [58 18; 18 10] again, from six samples
    ((-11, -3), (-6, -2), (-3, 1), (1, -3), (9, 1), (10, 6)),       # 17
    ((-12, -9), (-8, -3), (0, 8), (8, 3), (12, 1)),                 # 18  5 C = [416 168; 168 164]  100, 16   (2, 1)
    ((-12, -9), (-8, 0), (0, 5), (8, -3), (12, 7)),                 # 19
    ((-12, -5), (-8, -7), (0, 5), (8, 8), (12, -1)),                # 20
    ((-12, -5), (-8, -7), (0, 8), (8, -1), (12, 5)),                # 21
    ((-19, -7), (-5, -5), (5, 5), (9, -3), (10, 10)),               # 22  5 C = [592 256; 256 208] again
    ((-19, -7), (-3, 1), (1, -7), (10, 10), (11, 3)),               # 23
    ((-19, -7), (-5, -5), (6, -2), (7, 11), (11, 3)),               # 24
    ((-10, -5), (-7, 1), (-5, -3), (5, 4), (7, 0), (10, 3)),        # 25  C = [58 18; 18 10] again, from six samples
)
# (cluster, form) by the index. The form mirrors the base cluster: "ad" keeps it (wider along a,
# positive covariance), "au" negates b (negative covariance), "bd" swaps a and b (wider along b),
# "bu" does both. The clusters that share a covariance matrix (0 and 22 to 24; 1 to 4; 5 and 6; 9 to
# 12; 13 to 15; 18 to 21) take each form once between them. The matrix of 7, 8, 16, 17 and 25 is the
# only one with clusters of five and of six samples: its four forms come once from six samples, and
# "ad" and "bd" once more from five. Not used: 2, 6 and 17 have a sample along q_1, and in 15 the
# sizes of the a and of the b add up to 24 and 18, which is the direction of q_1.
PLAN = ((1, "ad"), (18, "bu"), (5, "au"), (9, "bd"), (0, "au"), (7, "bd"), (13, "ad"), (13, "bd"), (1, "bu"), (19, "ad"),
        (5, "bd"), (10, "au"), (22, "bd"), (16, "au"), (14, "bu"), (25, "ad"), (3, "au"), (20, "bd"), (5, "ad"), (11, "bu"),
        (23, "ad"), (8, "ad"), (14, "au"), (16, "bd"), (4, "bd"), (21, "au"), (5, "bu"), (12, "ad"), (24, "bu"), (25, "bu"))

# covariance matrices that the learner has beside a page or has worked on, as (a, b, c) of
# [[a, b], [b, c]], compared up to the sign of b, the order of the diagonal and a common factor:
# the concepts `spectral-theorem` (7 2 4, and 9 2 6 before it), `quadratic-forms` (8 -6 17),
# `principal-direction` (5 2 2), `covariance-and-correlation` (2.5 2.25 3.5), `svd` (8 2 5) and `matrix-inverse`
# (3 1 4 2, not symmetric: its diagonal and one entry beside it)
EXAMPLES = ((7, 2, 4), (9, 2, 6), (8, 6, 17), (5, 2, 2), (10, 9, 14), (8, 2, 5), (3, 1, 2), (3, 4, 2))
# the clouds of the-shape-of-a-cloud, of fewer-numbers-per-point and the tracks of
# distance-in-units-of-spread, read from their variants on 2026-12-25
PRACTICE = (
    (3, 3, 11), (5, 2, 8), (6, 6, 11), (6, 3, 14), (6, 6, 15), (8, 2, 5), (8, 4, 14), (8, 8, 20), (9, 3, 17),
    (10, 12, 20), (10, 3, 2), (10, 4, 4), (10, 6, 19), (10, 8, 22), (11, 4, 5), (11, 3, 19), (11, 3, 3),
    (11, 4, 17), (12, 4, 6), (13, 6, 8), (14, 6, 9), (15, 4, 9), (16, 6, 11), (16, 4, 10), (16, 3, 8),
    (17, 6, 12), (17, 8, 5), (18, 3, 10), (18, 6, 9), (19, 6, 10),
    (3, 4, 18), (4, 6, 20), (4, 3, 12), (5, 6, 14), (6, 9, 30), (8, 6, 24), (8, 4, 23), (10, 12, 28),
    (11, 8, 23), (11, 6, 27), (11, 12, 21), (13, 12, 20), (14, 12, 24), (14, 12, 21), (16, 6, 7),
    (16, 12, 34), (18, 12, 11), (18, 12, 28), (20, 4, 5), (22, 6, 6), (23, 6, 7), (24, 12, 17), (26, 12, 8),
    (26, 12, 16), (26, 10, 11), (26, 6, 10), (26, 8, 14), (27, 12, 17), (30, 18, 15), (32, 12, 14),
    (5, 4, 5), (8, 14, 29), (10, 6, 10), (13, 18, 40), (13, 12, 45), (13, 12, 13), (17, 16, 41), (17, 8, 17),
    (18, 6, 34), (20, 8, 32), (20, 16, 20), (25, 24, 25), (26, 10, 26), (29, 20, 29), (32, 8, 20),
)
# what the pages show as examples of typing (47/5, 3/sqrt(34)): no entry of any answer, up to sign
PAGE_EXAMPLES = (Fraction(47, 5), 3 / math.sqrt(34))


# ---------------------------------------------------------------- small tools

def _class(a, b, c) -> tuple:
    """A symmetric matrix up to a common factor, the sign of b and the order of the diagonal."""
    a, b, c = Fraction(a), Fraction(b), Fraction(c)
    k = math.lcm(a.denominator, b.denominator, c.denominator)
    a, b, c = int(a * k), int(b * k), int(c * k)
    g = math.gcd(a, b, c)
    a, b, c = abs(a) // g, abs(b) // g, abs(c) // g
    return (min(a, c), max(a, c), b)


TAKEN = {_class(*m) for m in EXAMPLES + PRACTICE}
CONCEPTS = {_class(*m) for m in EXAMPLES}


def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(float(w) - float(r)) > GAP * TOLERANCE * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _apart_up_to_sign(wrong, right) -> bool:
    return _apart(wrong, right) and _apart([-float(v) for v in _flat(wrong)], right)


def _dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def _unit(v) -> list:
    size = math.sqrt(_dot(v, v))
    return [float(x) / size for x in v]


def _times(M, v) -> list:
    return [_dot(row, v) for row in M]


def _form(M, d):
    return _dot(d, _times(M, d))


def _inverse(M) -> list:
    (a, b), (c, d) = M
    det = a * d - b * c
    return [[d / det, -b / det], [-c / det, a / det]]


def _first(M) -> list:
    """The unit eigenvector of the larger eigenvalue of a symmetric 2x2 matrix (floats)."""
    a, b, c = float(M[0][0]), float(M[0][1]), float(M[1][1])
    lam = (a + c + math.sqrt((a - c) ** 2 + 4 * b * b)) / 2
    return _unit((b, lam - a)) if abs(b) > 1e-12 else ([1.0, 0.0] if a >= c else [0.0, 1.0])


def _shown(q, L: float = LIGHTNESS) -> bool:
    """Whether a screen can show the chroma q at the lightness of the figures (CIE Lab to linear
    sRGB, D65): all three channels between 0 and 1."""
    fy = (L + 16) / 116
    fx, fz = fy + q[0] / 500, fy - q[1] / 200

    def inv(t):
        return t * t * t if t > 6 / 29 else 3 * (6 / 29) * (6 / 29) * (t - 4 / 29)

    X, Y, Z = 0.95047 * inv(fx), inv(fy), 1.08883 * inv(fz)
    lin = (3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z,
           0.0557 * X - 0.2040 * Y + 1.0570 * Z)
    return all(0.0 <= v <= 1.0 for v in lin)


# ---------------------------------------------------------------- the cluster, from its points alone

def _cluster(P) -> dict:
    """The mean, C and its eigen-pairs from the table alone; None when the mean, the eigenvalues'
    roots or the eigenvector are not whole."""
    n = len(P)
    sums = [sum(r[k] for r in P) for k in (0, 1)]
    if any(s % n for s in sums):
        return None
    mean = [s // n for s in sums]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    S = [[sum(r[i] * r[j] for r in X) for j in (0, 1)] for i in (0, 1)]
    C = [[Fraction(v, n) for v in row] for row in S]
    tr, det = C[0][0] + C[1][1], C[0][0] * C[1][1] - C[0][1] ** 2
    disc = tr * tr - 4 * det
    root = Fraction(math.isqrt(disc.numerator), math.isqrt(disc.denominator))
    if root * root != disc or root == 0 or C[0][1] == 0:
        return None
    l1, l2 = (tr + root) / 2, (tr - root) / 2
    s = [Fraction(math.isqrt(v.numerator), math.isqrt(v.denominator)) for v in (l1, l2)]
    if s[0] ** 2 != l1 or s[1] ** 2 != l2 or s[0].denominator > 1 or s[1].denominator > 1 or s[1] < 1:
        return None
    x, y = C[0][1], l1 - C[0][0]                     # the first row of C - l1 I is (C_aa - l1, C_ab)
    k = math.lcm(x.denominator, y.denominator)
    x, y = int(x * k), int(y * k)
    g = math.gcd(x, y)
    t = [x // g, y // g]
    t = [-v for v in t] if t[0] < 0 else t
    u = [-t[1], t[0]]                                # t turned by a right angle
    return {"n": n, "mean": mean, "X": X, "S": S, "C": C, "s1": int(s[0]), "s2": int(s[1]), "t": t, "u": u,
            "len2": _dot(t, t)}


def _root_inverse(c) -> list:
    """W = C^(-1/2) = t t^T / (|t|^2 s1) + u u^T / (|t|^2 s2), in fractions."""
    t, u, L = c["t"], c["u"], c["len2"]
    return [[Fraction(t[i] * t[j], L * c["s1"]) + Fraction(u[i] * u[j], L * c["s2"]) for j in (0, 1)] for i in (0, 1)]


def _dist2(c, d) -> Fraction:
    """The squared Mahalanobis distance of the offset d from the mean."""
    return (Fraction(_dot(d, c["t"]) ** 2, c["len2"] * c["s1"] ** 2)
            + Fraction(_dot(d, c["u"]) ** 2, c["len2"] * c["s2"] ** 2))


def _whole(M) -> list:
    """A matrix of fractions as whole numbers: times its common denominator."""
    k = math.lcm(*(Fraction(v).denominator for row in M for v in row))
    return [[int(v * k) for v in row] for row in M]


# ---------------------------------------------------------------- what the wrong methods give

def _slips_one(c) -> dict:
    """Checkpoint 1: wrong covariance matrices, by name."""
    n, C, mean = c["n"], c["C"], c["mean"]
    return {
        "not_centred": [[C[i][j] + mean[i] * mean[j] for j in (0, 1)] for i in (0, 1)],
        "n_minus_one": [[v * n / (n - 1) for v in row] for row in C],
        "not_divided": c["S"],
        "divided_by_entries": [[v / 2 for v in row] for row in C],
        "a_and_b_swapped": [[C[1][1], C[0][1]], [C[0][1], C[0][0]]],
        "covariance_forgotten": [[C[0][0], 0], [0, C[1][1]]],
    }


def _slips_direction(c, P) -> dict:
    """Checkpoint 2: wrong first principal directions (unit vectors, or t itself), by name."""
    C, t, mean, n = c["C"], c["t"], c["mean"], c["n"]
    raw = [[C[i][j] + mean[i] * mean[j] for j in (0, 1)] for i in (0, 1)]
    return {
        "smallest_first": _unit(c["u"]),
        "not_unit": [float(v) for v in t],
        "entries_swapped": _unit([t[1], t[0]]),
        "regression_b_over_a": _unit([C[0][0], C[0][1]]),
        "regression_a_over_b": _unit([C[0][1], C[1][1]]),
        "larger_axis": [1.0, 0.0] if C[0][0] > C[1][1] else [0.0, 1.0],
        "mean_direction": _unit(mean),
        "raw_table": _first(raw),
        "farthest_sample": _unit(max(c["X"], key=lambda r: _dot(r, r))),
    }


def _slips_share(c) -> dict:
    C, s1, s2 = c["C"], c["s1"], c["s2"]
    return {
        "sigmas": Fraction(s1, s1 + s2),
        "inverted": Fraction(s2 * s2, s1 * s1 + s2 * s2),
        "ratio": Fraction(s2 * s2, s1 * s1),
        "ratio_inverted": Fraction(s1 * s1, s2 * s2),
        "first_axis": max(C[0][0], C[1][1]) / (C[0][0] + C[1][1]),
    }


def _slips_back(c, pix) -> dict:
    """Checkpoint 2: wrong rebuilt pixels, by name."""
    t, u, L, mean = c["t"], c["u"], c["len2"], c["mean"]
    d = [pix[i] - mean[i] for i in (0, 1)]
    out = {
        "second_direction": [mean[i] + Fraction(_dot(d, u) * u[i], L) for i in (0, 1)],
        "not_unit": [mean[i] + _dot(d, t) * t[i] for i in (0, 1)],
        "half_unit": [mean[i] + _dot(d, t) * t[i] / math.sqrt(L) for i in (0, 1)],      # the score with q_1, the step with t
        "not_centred": [mean[i] + Fraction(_dot(pix, t) * t[i], L) for i in (0, 1)],
        "through_the_origin": [Fraction(_dot(pix, t) * t[i], L) for i in (0, 1)],
        "mean_not_added_back": [Fraction(_dot(d, t) * t[i], L) for i in (0, 1)],
        "pixel_kept": list(pix),
        "the_mean": list(mean),
        "offset_only": d,
    }
    for name, q in _slips_direction(c, None).items():        # the pixel rebuilt along a wrong direction
        if name not in ("smallest_first", "not_unit"):
            out["along_" + name] = [mean[i] + _dot(d, q) * q[i] for i in (0, 1)]
    return out


def _slips_w(c) -> dict:
    """Checkpoint 3: wrong whitening matrices, by name (floats)."""
    C, t, u, L, s1, s2 = c["C"], c["t"], c["u"], c["len2"], c["s1"], c["s2"]
    inv = _inverse(C)
    q1, q2 = _unit(t), _unit(u)
    out = {
        "inverse_not_rooted": inv,
        "root_not_inverted": [[(s1 * t[i] * t[j] + s2 * u[i] * u[j]) / L for j in (0, 1)] for i in (0, 1)],
        "eigenvalues_swapped": [[t[i] * t[j] / (L * s2) + u[i] * u[j] / (L * s1) for j in (0, 1)] for i in (0, 1)],
        "variances_only": [[1 / math.sqrt(C[0][0]), 0], [0, 1 / math.sqrt(C[1][1])]],
        "not_normalised": [[t[i] * t[j] / s1 + u[i] * u[j] / s2 for j in (0, 1)] for i in (0, 1)],
        "root_entry_by_entry": [[math.copysign(math.sqrt(abs(v)), v) for v in row] for row in inv],
        "root_of_c_entry_by_entry": [[1 / math.sqrt(abs(v)) for v in row] for row in C],
    }
    for name, sign in (("", 1), ("_other_sign", -1)):
        rows = [[v / s1 for v in q1], [sign * v / s2 for v in q2]]
        out["pca_whitening" + name] = rows
        out["pca_whitening_transposed" + name] = [[rows[j][i] for j in (0, 1)] for i in (0, 1)]
    return out


def _slips_dist(c, x) -> dict:
    """Checkpoint 3: wrong squared distances of the pixel x, by name (floats)."""
    C, mean = c["C"], c["mean"]
    d = [x[i] - mean[i] for i in (0, 1)]
    inv = _inverse(C)
    det = C[0][0] * C[1][1] - C[0][1] ** 2
    right = _dist2(c, d)
    out = {
        "plain_distance": _dot(d, d),
        "c_not_inverted": _form(C, d),
        "determinant_forgotten": C[1][1] * d[0] ** 2 - 2 * C[0][1] * d[0] * d[1] + C[0][0] * d[1] ** 2,
        "variances_only": d[0] ** 2 / C[0][0] + d[1] ** 2 / C[1][1],
        "cross_term_once": inv[0][0] * d[0] ** 2 + inv[0][1] * d[0] * d[1] + inv[1][1] * d[1] ** 2,
        "inverse_signs_not_flipped": (C[1][1] * d[0] ** 2 + 2 * C[0][1] * d[0] * d[1] + C[0][0] * d[1] ** 2) / det,
        "diagonal_left_in_place": (C[0][0] * d[0] ** 2 - 2 * C[0][1] * d[0] * d[1] + C[1][1] * d[1] ** 2) / det,
        "not_centred": _dist2(c, x),
        "distance_not_squared": math.sqrt(right),
        "distance_squared_twice": right * right,
    }
    for name, W in _slips_w(c).items():                      # the length after a wrong whitening
        if name not in ("pca_whitening", "pca_whitening_other_sign"):   # these two turn, and keep the length
            z = _times(W, d)
            out["after_" + name] = _dot(z, z)
    return out


# ---------------------------------------------------------------- the rules, checked

def _checks(p):
    c = _check_samples(p)
    _check_pixels(p, c)


def _check_samples(p) -> dict:
    """The rules that the samples alone must keep; returns the cluster."""
    P = p["P"]
    c = _cluster(P)
    assert c is not None and c["n"] == p["n"] == len(P) and len({tuple(r) for r in P}) == c["n"]
    C, mean, t, u, s1, s2, L = c["C"], c["mean"], c["t"], c["u"], c["s1"], c["s2"], c["len2"]
    X = c["X"]

    # the modes
    assert p["frame"] == "-".join(str(v) for v in sorted((abs(t[0]), abs(t[1])), reverse=True))
    assert (p["wide"] == "a") == (C[0][0] > C[1][1]) and C[0][0] != C[1][1]
    assert (p["lean"] == "up") == (C[0][1] > 0)
    assert s1 > s2 >= 1 and L >= 5 and abs(t[0]) != abs(t[1]) and 0 not in t
    assert _times(C, t) == [s1 * s1 * v for v in t] and _times(C, u) == [s2 * s2 * v for v in u]
    assert max(v.denominator for row in C for v in row) in (1, 5)

    # nobody's matrix
    assert _class(C[0][0], C[0][1], C[1][1]) not in TAKEN
    W, inv = _root_inverse(c), _inverse(C)
    assert [[sum(W[i][m] * W[m][j] for m in (0, 1)) for j in (0, 1)] for i in (0, 1)] == inv
    for M in (_whole(W), _whole(inv)):
        assert _class(M[0][0], M[0][1], M[1][1]) not in CONCEPTS

    # the samples: a cluster that is not symmetric about its mean, away from the grey, on the screen
    devs = {tuple(r) for r in X}
    assert (0, 0) not in devs and devs != {(-x, -y) for x, y in devs}
    assert min(math.dist(q, r) for i, q in enumerate(X) for r in X[:i]) >= 2.2
    assert min(math.hypot(*r) for r in X) >= 2.5
    assert all(_shown(q) for q in [*P, mean])
    assert all(math.hypot(*q) >= 8 for q in P) and math.hypot(*mean) >= 18
    assert 0 not in mean and abs(mean[0]) != abs(mean[1])
    assert _dot(mean, t) != 0 and _dot(mean, u) != 0
    assert all(_dot(r, t) and _dot(r, u) for r in X)         # no row of X lies along a principal direction

    # checkpoint 1
    for name, wrong in _slips_one(c).items():
        assert _apart(wrong, C), name
    assert _apart([mean[1], mean[0]], mean)

    # checkpoints 2 and 3, as far as the samples decide
    q1 = _unit(t)
    for name, wrong in _slips_direction(c, P).items():
        assert _apart_up_to_sign(wrong, q1), name
    share = Fraction(s1 * s1, s1 * s1 + s2 * s2)
    for name, wrong in _slips_share(c).items():
        assert _apart(wrong, share), name
    for name, wrong in _slips_direction(c, P).items():       # the share taken along a wrong direction
        if name != "not_unit":
            gap = SHARE_GAP if name.startswith("regression") else SAMPLE_GAP if name == "farthest_sample" else GAP
            along_wrong = float(_form(C, wrong)) / float(C[0][0] + C[1][1])
            assert abs(along_wrong - float(share)) > gap * TOLERANCE * (1 + float(share)), name
    for name, wrong in _slips_w(c).items():
        assert _apart(wrong, W), name
    assert max(v.denominator for row in W for v in row) <= 300
    return c


def _check_pixels(p, c):
    """The rules of the three pixels, for a cluster that has passed `_check_samples`."""
    P, pix, g, h = p["P"], p["pix"], p["g"], p["h"]
    C, mean, t, u, s1, s2, L, X = c["C"], c["mean"], c["t"], c["u"], c["s1"], c["s2"], c["len2"], c["X"]
    devs = {tuple(r) for r in X}
    q1, share, W = _unit(t), Fraction(s1 * s1, s1 * s1 + s2 * s2), _root_inverse(c)
    assert all(_shown(q) for q in (pix, g, h))

    # checkpoint 2
    d = [pix[i] - mean[i] for i in (0, 1)]
    along, off = _dot(d, t), _dot(d, u)
    assert d[0] and d[1] and along * along >= 2 * L and off * off * 5 >= 4 * L      # a score of 1.4, 0.9 off the line
    assert abs(along) > abs(off)                                                     # the score holds more than it loses
    assert Fraction(3, 5) <= _dist2(c, d) <= Fraction(7, 2)                          # a pixel of the object
    back = [mean[i] + Fraction(along * t[i], L) for i in (0, 1)]
    for name, wrong in _slips_back(c, pix).items():
        assert _apart(wrong, back), name
    assert all(math.dist(r, back) >= 2 for r in P)                                   # nor drawn on one
    samples = devs | {(-x, -y) for x, y in devs}
    assert tuple(d) not in samples

    # checkpoint 3
    dg, dh = ([x[i] - mean[i] for i in (0, 1)] for x in (g, h))
    mg, mh = _dist2(c, dg), _dist2(c, dh)
    assert OUTSIDE[0] <= mg <= OUTSIDE[1] and INSIDE[0] <= mh <= INSIDE[1] and mh < LIMIT < mg
    assert 64 * _dot(dh, dh) >= 81 * _dot(dg, dg)                                    # h an eighth further, or more
    assert abs(_dot(dg, u)) > abs(_dot(dg, t)) and abs(_dot(dh, t)) > abs(_dot(dh, u))   # g more across, h more along
    for x, e, m in ((g, dg, mg), (h, dh, mh)):
        assert e[0] and e[1] and abs(e[0]) != abs(e[1]) and _dot(e, t) and _dot(e, u) and m not in (0, 1)
        assert tuple(e) not in samples and tuple(e) not in (tuple(d), (-d[0], -d[1]))
        for name, wrong in _slips_dist(c, x).items():
            assert _apart(wrong, m), name
    assert _apart(mg, mh) and tuple(dg) not in (tuple(dh), (-dh[0], -dh[1]))
    # drawn clear of each other and of the samples, before the whitening and after it
    assert math.dist(dg, dh) >= max(math.hypot(*dg), math.hypot(*dh)) / 3
    assert math.dist(_times(W, dg), _times(W, dh)) >= 1
    assert all(math.dist(e, r) >= 2.2 for e in (d, dg, dh) for r in X)

    # the typing examples are nobody's entry
    entries = [*mean, *_flat(C), *q1, share, *back, *_flat(W), mg, mh]
    assert all(abs(abs(float(v)) - float(e)) > 1e-3 for v in entries for e in PAGE_EXAMPLES)


# ---------------------------------------------------------------- the thirty variants

def _formed(cloud, form) -> list:
    out = [(x, -y) if form[1] == "u" else (x, y) for x, y in cloud]
    return [(y, x) for x, y in out] if form[0] == "b" else out


def _offsets(c, reach) -> list:
    """Every whole offset from the mean within `reach` chroma units that lies on no axis of the plane
    and on no axis of the cluster, with its squared Mahalanobis distance."""
    out = []
    for dx in range(-reach, reach + 1):
        for dy in range(-reach, reach + 1):
            if dx and dy and _dot((dx, dy), c["t"]) and _dot((dx, dy), c["u"]):
                out.append(((dx, dy), _dist2(c, (dx, dy))))
    return out


def _simplest(candidates, cost) -> list:
    """The forty candidates with the smallest denominators in their answers: a learner works these
    by hand."""
    return sorted(candidates, key=lambda e: (cost(e), e))[:40]


def _one(rng, index, seen) -> dict:
    which, form = PLAN[index]
    devs = _formed(CLOUDS[which], form)
    if rng.integers(2):                                      # the same cluster, turned by half a turn
        devs = [(-x, -y) for x, y in devs]
    n = len(devs)
    c0 = _cluster([list(r) for r in devs])
    C, t, u, L, s1 = c0["C"], c0["t"], c0["u"], c0["len2"], c0["s1"]
    samples = set(devs) | {(-x, -y) for x, y in devs}
    offsets = [(e, m) for e, m in _offsets(c0, math.ceil(3.7 * s1))
               if e not in samples and all(math.dist(e, r) >= 2.2 for r in devs)]
    dist2 = dict(offsets)
    # the pixel of checkpoint 2: one of the object, off the line, with a score worth the name
    pixels = [e for e, m in offsets if Fraction(3, 5) <= m <= Fraction(7, 2)
              and _dot(e, t) ** 2 >= 2 * L and _dot(e, u) ** 2 * 5 >= 4 * L and abs(_dot(e, t)) > abs(_dot(e, u))]
    # the two pixels of checkpoint 3: g nearer and outside the limit, h further and inside it
    near = [e for e, m in offsets if OUTSIDE[0] <= m <= OUTSIDE[1]]
    far = [e for e, m in offsets if INSIDE[0] <= m <= INSIDE[1]]
    W0 = _root_inverse(c0)
    pairs = [(eg, eh) for eg in near for eh in far
             if 64 * _dot(eh, eh) >= 81 * _dot(eg, eg)
             and abs(_dot(eg, u)) > abs(_dot(eg, t)) and abs(_dot(eh, t)) > abs(_dot(eh, u))
             and abs(eg[0]) != abs(eg[1]) and abs(eh[0]) != abs(eh[1])
             and math.dist(eg, eh) >= max(math.hypot(*eg), math.hypot(*eh)) / 3
             and math.dist(_times(W0, eg), _times(W0, eh)) >= 1]
    modes = {"n": n, "frame": "-".join(str(v) for v in sorted((abs(t[0]), abs(t[1])), reverse=True)),
             "wide": "a" if C[0][0] > C[1][1] else "b", "lean": "up" if C[0][1] > 0 else "down"}
    for _ in range(4000):
        devs = [devs[i] for i in rng.permutation(n)]
        mean = [int(rng.integers(-34, 35)) for _ in (0, 1)]
        P = [[mean[0] + x, mean[1] + y] for x, y in devs]
        p = {**modes, "P": P}
        try:
            c = _check_samples(p)
        except AssertionError:
            continue
        on_screen = {e for e, _ in offsets if _shown((mean[0] + e[0], mean[1] + e[1]))}
        here = [e for e in pixels if e in on_screen]
        if not here:
            continue
        d = here[int(rng.integers(len(here)))]
        there = [e for e in pairs if e[0] in on_screen and e[1] in on_screen and d not in e]
        there = _simplest(there, lambda e: dist2[e[0]].denominator * dist2[e[1]].denominator)
        often = lambda e: seen.get(dist2[e[0]], 0) + seen.get(dist2[e[1]], 0)
        there = [e for e in there if often(e) == min(map(often, there))]
        if not there:
            continue
        dg, dh = there[int(rng.integers(len(there)))]
        p.update({"pix": [mean[0] + d[0], mean[1] + d[1]],
                  "g": [mean[0] + dg[0], mean[1] + dg[1]], "h": [mean[0] + dh[0], mean[1] + dh[1]]})
        try:
            _check_pixels(p, c)
        except AssertionError:
            continue
        key = ("C", n, tuple(tuple(row) for row in C))
        assert key not in seen, "a covariance matrix comes once for a number of samples (PLAN)"
        for used in (key, dist2[dg], dist2[dh]):
            seen[used] = seen.get(used, 0) + 1
        return p
    raise RuntimeError(f"no variant for index {index}")


_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together, in index order from one fixed seed, so that a later one can
    keep clear of the distances of the earlier ones; `rng` is not used."""
    global _ALL
    if _ALL is None:
        import numpy as np
        draw, seen = np.random.default_rng(SEED), {}
        _ALL = [_one(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
