"""Variants of a-few-layers-are-enough (F-011).

One variant holds four independent pieces, one per checkpoint.

`stripes` (checkpoint 1): a patch `A` of three rows and three columns that is one layer, the column
`c` (the light on each row of pixels) times the row `r` (the stripes), with whole pixels up to
MAX_STRIPE. The page gives `A` and the top entry of the column, `top` = c[0]; ref.py finds c and r.

    light = "fades" | "grows" | "mixed"   whether the light gets weaker from the top row down,
                                          stronger, or neither, by index % 3

`photo` (checkpoint 2): a patch `A` of two rows and three columns, whole pixels from 1 to 9, that is
not one layer. A A^T has two whole eigenvalues lam1 > lam2 >= 2 and a whole eigenvector (x, y) for
lam1, so the first layer u1 u1^T A has entries with the denominator x^2 + y^2.

    den = 5 | 10 | 13    that denominator: (1, 2), (1, 3) or (2, 3) in either order, by index % 3

`stack` (checkpoint 3): a patch of four rows and four columns stored as four layers: the singular
values `sigma` (even, the largest first) and the patterns `U` and `V`, whose columns are u_i and v_i
with every entry written without its factor 1/2 (so 1 or -1). u_1 and v_1 are all +1; the other
columns are the three other Walsh patterns in some order and with some signs. `at` = [row, column]
(from 1) is the pixel of the picture of two layers that the page asks for.

`kernel` (checkpoint 4): a symmetric kernel `K` of three rows and three columns,
[[d, e, d], [e, f, e], [d, e, d]], of rank 2, with whole eigenvectors `a` and `b` of the form
(x, y, x), listed in the order the page shows them, and whole eigenvalues of opposite signs. The
eigenvalue of larger size is the negative one on every variant: that is the lesson of the checkpoint
(the positive case is on its page after, in the plus-shaped blur with 6 and -3).

    first = which of a and b has that eigenvalue, by index % 2

What is rejected, and the wrong answer each rule keeps out. A wrong field must miss the reference by
more than GAP times the form's tolerance (`_apart`).

Checkpoint 1
- wa_first_row_and_column (c = the first column, r = the first row), wa_top_entry_one (c with the
  top entry 1, r = the first row), wa_row_not_divided (the right c, r = the first row): c[0] >= 2
  and r[0] >= 2, so each of them is wrong in every field it changes;
- wa_column_and_row_exchanged (the stripes typed as the column): c and r are not multiples of one
  another, so the patch is not symmetric.

Checkpoint 2
- wa_first_row_and_column and wa_strongest_row_and_column (a layer built from a row and a column
  of the patch, as in checkpoint 1): that layer is not the first layer of the SVD (`_apart`), and
  the strongest row and the strongest column are not tied;
- wa_errors_not_squared (sigma_2, and sigma_1 / (sigma_1 + sigma_2)): lam2 >= 2 and lam1 > lam2;
- wa_share_not_squared (sigma_1 / sqrt(sigma_1^2 + sigma_2^2) for the share, the root of the right
  one): the share is at most 24/25, so its root is larger by more than 50 times the tolerance;
- wa_eigenvector_not_normalised (u u^T A with the whole eigenvector): x^2 + y^2 >= 5;
- wa_weaker_layer (the layer of sigma_2): lam1 > lam2;
- wa_layer_without_sigma (u_1 v_1^T): lam1 > 1.

Checkpoint 3
- wa_errors_not_squared (sigma_2 + sigma_3 + sigma_4, ...), wa_next_sigma_only (sigma_2, sigma_3,
  sigma_4), wa_squares_not_rooted, wa_kept_not_lost, wa_distances_off_by_one (the length of the
  patch, then the first two distances): sigma_1 > sigma_2 > sigma_3 > sigma_4 >= 2;
- wa_pixel_of_whole_patch (the pixel read off the drawn patch): sigma_3 != sigma_4;
- wa_pattern_factor_dropped (the patterns taken as +-1): the pixel is not 0;
- wa_first_layer_only: sigma_2 > 0;
- wa_row_and_column_exchanged: `at` is a place where the picture of two layers differs from its
  transpose;
- wa_v_read_as_rows (v_i taken as row i of V, as np.linalg.svd returns it, u_i right) and
  wa_u_and_v_read_as_rows (u_i as row i of U too): `at` is a place where both give another pixel.

Checkpoint 4
- wa_positive_eigenvalue_first (the layer of the largest eigenvalue by sign, which is the weaker one,
  and its distance): the eigenvalue of larger size is negative and the other one positive;
- wa_sign_lost (|lambda| q q^T, the distance right): the same, so every entry that is not 0 has the
  wrong sign;
- both layers are worth telling apart: the larger size is at least 1.5 times the smaller one (else
  the weaker layer is almost as good) and at most 6 times (else it hardly shows);
- wa_eigenvector_not_normalised, wa_layer_without_eigenvalue: a . a >= 3 and the eigenvalue of
  larger size is not 1;
- wa_error_squared: the eigenvalue of smaller size is not 1 or -1.

Fixed examples of the pages, which no variant has: the plus-shaped blur [[0, 3, 0], [3, 3, 3],
[0, 3, 0]] and its multiples (d = 0 and e = f is rejected); the matrices of the concepts `svd` and
`spectral-theorem` ([[8, 2], [2, 5]], [[7, 2], [2, 4]] and their mirrors are never A A^T of `photo`).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the column or the row of `stripes`; the pixels of `photo` up to
their order, or its pair of eigenvalues; the three smaller singular values of `stack`; the kernel
up to a common factor and the signs of its entries, or the sizes of its two eigenvalues. The `rng` of `make` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. What the after pages show beside these givens is worked out in figures.py (`show`).
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225
TOLERANCE = 1e-4   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 500          # a wrong field misses by more than GAP times that

MAX_STRIPE = 30    # the brightest pixel of checkpoint 1
MAX_LAM = 200      # the larger eigenvalue of A A^T in checkpoint 2
MAX_PIXEL = 20     # the brightest pixel of checkpoint 3
MAX_KERNEL = 14    # the largest size of an entry of the kernel

WALSH = [[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, -1, 1], [1, -1, 1, -1]]  # times 1/2: four patterns of length 1
TAKEN = ([[8, 2], [2, 5]], [[7, 2], [2, 4]])  # the examples of the concepts svd and symmetric-eigen


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(float(w) - float(r)) > GAP * TOLERANCE * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _outer(c, r, scale=1):
    return [[Fraction(x * y) * scale for y in r] for x in c]


def _square_sum(M):
    return sum(Fraction(v) ** 2 for v in _flat(M))


def _minus(A, B):
    return [[Fraction(x) - Fraction(y) for x, y in zip(ra, rb)] for ra, rb in zip(A, B)]


# ------------------------------------------------------------------ checkpoint 1: one layer

LIGHTS = ["fades", "grows", "mixed"]


def _stripes(rng, index: int, seen: set) -> dict:
    light = LIGHTS[index % 3]
    while True:
        c = rng.permutation(6)[:3] + 1          # three different strengths of light, 1..6
        r = rng.integers(1, 7, size=3)          # the stripes, 1..6
        c, r = [int(v) for v in c], [int(v) for v in r]
        order = "fades" if c[0] > c[1] > c[2] else "grows" if c[0] < c[1] < c[2] else "mixed"
        if order != light:
            continue
        # the top entry of c and the left entry of r are not 1: the first row is not r, and the first
        # column is not c (wa_first_row_and_column, wa_top_entry_one, wa_row_not_divided)
        if c[0] < 2 or r[0] < 2:
            continue
        # real stripes: three different brightnesses, without a common factor
        if len(set(r)) < 3 or math.gcd(*r) > 1:
            continue
        A = [[x * y for y in r] for x in c]
        if max(_flat(A)) > MAX_STRIPE:
            continue
        # c and r are not multiples of one another (wa_column_and_row_exchanged)
        if c[0] * r[1] == c[1] * r[0] and c[0] * r[2] == c[2] * r[0]:
            continue
        exchanged_c = [Fraction(c[0] * v, r[0]) for v in r]
        if not _apart(exchanged_c, c):
            continue
        keys = [("stripes c", tuple(c)), ("stripes r", tuple(r))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)
        return {"A": A, "top": c[0], "light": light}


# ------------------------------------------------------------------ checkpoint 2: the best single layer

DENS = [5, 10, 13]


def _photo_pool():
    """Every patch of two rows of three pixels from 1 to 9 whose A A^T has two whole eigenvalues and
    a whole eigenvector (x, y) for the larger one with x^2 + y^2 in DENS, in a fixed order."""
    rows = np.array(list(itertools.product(range(1, 10), repeat=3)), dtype=np.int64)
    sq = (rows * rows).sum(axis=1)
    g11, g22, g12 = sq[:, None], sq[None, :], rows @ rows.T
    disc = (g11 - g22) ** 2 + 4 * g12 * g12
    root = np.rint(np.sqrt(disc)).astype(np.int64)
    whole = (root * root == disc) & ((g11 + g22 + root) % 2 == 0)
    pool = {n: [] for n in DENS}
    for i, j in zip(*np.nonzero(whole)):
        a, b, q, s = int(sq[i]), int(sq[j]), int(g12[i, j]), int(root[i, j])
        lam1, lam2 = (a + b + s) // 2, (a + b - s) // 2
        if lam2 < 2 or lam1 > MAX_LAM:
            continue
        x, y = q, lam1 - a
        g = math.gcd(x, y)
        x, y = x // g, y // g
        if x * x + y * y in pool:
            pool[x * x + y * y].append(([rows[i].tolist(), rows[j].tolist()], lam1, lam2, (x, y)))
    return pool


def _photo(rng, index: int, seen: set, pool: dict) -> dict:
    n = DENS[index % 3]
    for k in rng.permutation(len(pool[n])):
        A, lam1, lam2, (x, y) = pool[n][int(k)]
        G = [[sum(a * b for a, b in zip(A[i], A[j])) for j in range(2)] for i in range(2)]
        # not a matrix that a concept works out beside the page
        if any(sorted(_flat(G)) == sorted(_flat(T)) for T in TAKEN):
            continue
        # the layer keeps most of the patch, but not nearly all of it
        kept = Fraction(lam1, lam1 + lam2)
        if not Fraction(3, 5) <= kept <= Fraction(24, 25):
            continue
        # six pixels of at least four different brightnesses, no two columns the same
        cols = [tuple(col) for col in zip(*A)]
        if len(set(_flat(A))) < 4 or len(set(cols)) < 3:
            continue
        P = [[Fraction(x * x, n), Fraction(x * y, n)], [Fraction(x * y, n), Fraction(y * y, n)]]
        A1 = [[sum(P[i][k] * A[k][j] for k in range(2)) for j in range(3)] for i in range(2)]
        # the division by n shows: some entry of the layer is not whole
        if all(v.denominator == 1 for v in _flat(A1)):
            continue
        total = lam1 + lam2

        def fields(B):
            return B, _square_sum(_minus(A, B)), _square_sum(B) / total

        right = (A1, Fraction(lam2), kept)
        assert fields(A1) == right
        # wa_first_row_and_column: the first column times the first row, over the corner pixel
        first = _outer([A[0][0], A[1][0]], A[0], Fraction(1, A[0][0]))
        # wa_strongest_row_and_column: the row and the column with the largest sums of squares
        rows = [sum(v * v for v in r) for r in A]
        colsq = [sum(v * v for v in col) for col in cols]
        if rows[0] == rows[1] or sorted(colsq)[-1] == sorted(colsq)[-2]:
            continue
        i, j = rows.index(max(rows)), colsq.index(max(colsq))
        strongest = _outer([A[0][j], A[1][j]], A[i], Fraction(1, A[i][j]))
        # each misses in the layer and in the squared distance (its share may come close to the right one)
        if not all(all(_apart(w, r) for w, r in list(zip(fields(B), right))[:2]) for B in (first, strongest)):
            continue
        # wa_errors_not_squared: sigma_2 for the squared distance, sigma_1 / (sigma_1 + sigma_2) for the share
        s1, s2 = math.sqrt(lam1), math.sqrt(lam2)
        if not (_apart([s2], [lam2]) and _apart([s1 / (s1 + s2)], [kept])):
            continue
        # wa_share_not_squared: the root of the share; kept <= 24/25 holds them apart
        assert math.sqrt(kept) - kept > 50 * TOLERANCE * (1 + kept)
        # wa_eigenvector_not_normalised (n times the layer), wa_layer_without_sigma (the layer over sigma_1)
        if not (_apart([[n * v for v in r] for r in A1], A1) and _apart([[float(v) / s1 for v in r] for r in A1], A1)):
            continue
        # wa_weaker_layer: the other layer, with the other eigenvalue as the loss
        if not (_apart(_minus(A, A1), A1) and _apart([lam1], [lam2])):
            continue
        keys = [("photo pixels", tuple(sorted(_flat(A)))), ("photo lams", (lam1, lam2))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)
        return {"A": A, "den": n}
    raise RuntimeError(f"no patch is left for variant {index}")


# ------------------------------------------------------------------ checkpoint 3: how many layers

def _stack(rng, index: int, seen: set) -> dict:
    while True:
        a4 = int(rng.integers(1, 4))
        a3 = int(rng.integers(a4 + 1, 6))
        a2 = int(rng.integers(a3 + 1, 10))
        a1 = int(rng.integers(a2 + a3 + a4 + 2, a2 + a3 + a4 + 9))
        # every pixel (a1 +- a2 +- a3 +- a4) / 2 is a whole number, at least 1 and at most MAX_PIXEL
        if (a1 + a2 + a3 + a4) % 2 or (a1 + a2 + a3 + a4) // 2 > MAX_PIXEL:
            continue
        sigma = [2 * a1, 2 * a2, 2 * a3, 2 * a4]
        # the patterns: u_1 = v_1 = all ones; the rest are the other Walsh patterns, shuffled and signed
        U, V = [], []
        for cols in (U, V):
            order = [0] + [int(k) + 1 for k in rng.permutation(3)]
            signs = [1] + [int(s) for s in rng.choice([1, -1], size=3)]
            vectors = [[signs[i] * v for v in WALSH[order[i]]] for i in range(4)]
            cols.extend([[vectors[i][k] for i in range(4)] for k in range(4)])  # rows of the matrix whose columns are the vectors
        if U == V or [list(r) for r in zip(*U)] == V:
            continue
        col = lambda M, i: [M[k][i] for k in range(4)]
        layers = [_outer(col(U, i), col(V, i), Fraction(sigma[i], 4)) for i in range(4)]
        A = [[sum(L[r][c] for L in layers) for c in range(4)] for r in range(4)]
        A2 = [[layers[0][r][c] + layers[1][r][c] for c in range(4)] for r in range(4)]
        assert all(v.denominator == 1 and 1 <= v <= MAX_PIXEL for v in _flat(A))
        if all(A[r][c] == A[c][r] for r in range(4) for c in range(4)):
            continue
        # the pixel asked for: off the diagonal, where the picture of two layers differs from its
        # transpose (wa_row_and_column_exchanged) and from the patch itself (wa_pixel_of_whole_patch),
        # and where the vectors read as rows give another pixel: v alone (wa_v_read_as_rows), or u
        # and v (wa_u_and_v_read_as_rows)
        v_rows = lambda r, c: sum(Fraction(sigma[i] * U[r][i] * V[i][c], 4) for i in range(2))
        uv_rows = lambda r, c: sum(Fraction(sigma[i] * U[i][r] * V[i][c], 4) for i in range(2))
        places = [(r, c) for r in range(4) for c in range(4) if r != c and A2[r][c] != A2[c][r]
                  and _apart([v_rows(r, c)], [A2[r][c]]) and _apart([uv_rows(r, c)], [A2[r][c]])]
        if not places:
            continue
        r, c = places[int(rng.integers(len(places)))]
        pixel = A2[r][c]
        if not (_apart([A[r][c]], [pixel]) and _apart([4 * pixel], [pixel]) and _apart([layers[0][r][c]], [pixel])):
            continue
        # the three distances, and the wrong ways to get them
        sq = [s * s for s in sigma]
        errs = [math.sqrt(sum(sq[k:])) for k in (1, 2, 3)]
        wrongs = [[sum(sigma[k:]) for k in (1, 2, 3)],                 # wa_errors_not_squared
                  [sigma[1], sigma[2], sigma[3]],                      # wa_next_sigma_only
                  [sum(sq[k:]) for k in (1, 2, 3)],                    # wa_squares_not_rooted
                  [math.sqrt(sum(sq[:k])) for k in (1, 2, 3)],         # wa_kept_not_lost
                  [math.sqrt(sum(sq[k:])) for k in (0, 1, 2)]]         # wa_distances_off_by_one
        if not all(_apart(w, errs) for w in wrongs):
            continue
        keys = [("stack tail", (a2, a3, a4))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)
        return {"sigma": sigma, "U": U, "V": V, "at": [r + 1, c + 1]}


# ------------------------------------------------------------------ checkpoint 4: the best separable filter

def _kernel_pool():
    """Every kernel [[d, e, d], [e, f, e], [d, e, d]] with whole entries up to MAX_KERNEL in size whose
    two eigenvalues that are not 0 are whole and of opposite signs, the negative one of larger size, and
    whose eigenvectors (x, y, x) are whole with entries up to 4. On such vectors K acts as [[2d, e], [2e, f]]."""
    pool = []
    R = range(-MAX_KERNEL, MAX_KERNEL + 1)
    for d, e, f in itertools.product(R, R, R):
        if e == 0 or (d == 0 and e == f):  # two blocks that do not mix, or a multiple of the plus-shaped blur of the pages
            continue
        tr, det = 2 * d + f, 2 * (d * f - e * e)
        disc = tr * tr - 4 * det
        root = math.isqrt(disc) if disc >= 0 else -1
        if root < 0 or root * root != disc or (tr + root) % 2:
            continue
        lams = [(tr + root) // 2, (tr - root) // 2]
        # wa_positive_eigenvalue_first, wa_sign_lost: one positive, and a negative one of larger size
        if not lams[1] < 0 < lams[0] < -lams[1]:
            continue
        vecs = []
        for lam in lams:
            x, y = e, lam - 2 * d
            g = math.gcd(x, y)
            x, y = x // g, y // g
            if x < 0:
                x, y = -x, -y
            vecs.append([x, y, x])
        if max(abs(v) for q in vecs for v in q) > 4:
            continue
        K = [[d, e, d], [e, f, e], [d, e, d]]
        pool.append((K, lams[1], lams[0], vecs[1], vecs[0]))
    return pool


def _kernel(rng, index: int, seen: set, pool: list) -> dict:
    strong_first = index % 2 == 0
    for k in rng.permutation(len(pool)):
        K, lam1, lam2, v1, v2 = pool[int(k)]
        n1 = sum(v * v for v in v1)
        K1 = _outer(v1, v1, Fraction(lam1, n1))
        # the layer has whole entries or thirds, and the kernel no more than one zero among d, e, f
        if max(v.denominator for v in _flat(K1)) > 3 or [K[0][0], K[0][1], K[1][1]].count(0) > 1:
            continue
        # not a blur with every sign turned: some weight of the kernel is positive
        if max(_flat(K)) <= 0:
            continue
        # wa_error_squared: the eigenvalue of smaller size is not 1; and the two sizes are neither so
        # near that the weaker layer is almost as good, nor so far apart that it hardly shows
        if lam2 < 2 or not 1.5 * lam2 <= abs(lam1) <= 6 * lam2:
            continue
        K2 = _minus(K, K1)
        err = abs(lam2)
        # wa_positive_eigenvalue_first (K2, at the distance |lam1|), wa_sign_lost (-K1),
        # wa_eigenvector_not_normalised, wa_layer_without_eigenvalue, wa_error_squared
        assert lam1 < 0 < lam2 < abs(lam1)
        wrong_layers = [K2, [[-v for v in r] for r in K1], _outer(v1, v1, lam1), _outer(v1, v1, Fraction(1, n1))]
        if not (all(_apart(W, K1) for W in wrong_layers) and _apart([abs(lam1)], [err]) and _apart([lam2 * lam2], [err])):
            continue
        # one kernel per variant even up to a common factor and the signs of its entries
        g = math.gcd(K[0][0], K[0][1], K[1][1])
        keys = [("kernel", tuple(abs(v) // g for v in (K[0][0], K[0][1], K[1][1]))), ("kernel lams", (abs(lam1), abs(lam2)))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)
        a, b = (v1, v2) if strong_first else (v2, v1)
        return {"K": K, "a": a, "b": b}
    raise RuntimeError(f"no kernel is left for variant {index}")


# ------------------------------------------------------------------ drawing the thirty together

_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        photos, kernels = _photo_pool(), _kernel_pool()
        _ALL = [{"stripes": _stripes(draw, i, seen), "photo": _photo(draw, i, seen, photos),
                 "stack": _stack(draw, i, seen), "kernel": _kernel(draw, i, seen, kernels)} for i in range(COUNT)]
    return _ALL[index]
