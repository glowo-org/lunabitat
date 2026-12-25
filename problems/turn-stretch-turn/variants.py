"""Variants of turn-stretch-turn (F-011).

Three independent parts:

1. `A` (checkpoints 1 and 2): the 2x2 matrix of a warp between two views of a patch, with whole
   entries. The learner gives A^T A and the singular values, then the unit input directions that
   are stretched most and least and the two half-axes of the ellipse, A v_1 and A v_2.
2. `steps` (checkpoint 3): a second warp B told as turn, stretch, turn. `v1`, `v2`, `u1`, `u2` are
   whole vectors that give the directions (the pages divide each by its length) and `sigma` the two
   factors: the learner writes B = U Sigma V^T, which has whole entries. `flip` says whether the
   last step also flips the patch (det B < 0).
3. `P` (checkpoint 4): the 2x3 matrix of a drawing of space, with whole entries: the learner gives
   its singular values, the direction of space it sends to zero and the image direction of its
   longest drawing.

What varies, besides every number:

- A, by index % 2, the sign of det A (negative first); by index % 3, its family: two variants of
  three have columns of different lengths (v_1 along (1, 2), (1, 3), (2, 3) and their mirrors),
  the third has columns of one length (v_1 along (1, 1) or (1, -1));
- B, by (index // 2) % 2, whether the warp flips the patch (`flip`); V = [v1 v2] is always a turn
  (v2 is v1 turned a quarter turn to the left), so in a flip it is U that mirrors;
- P, by index % 5, the image direction of its longest drawing: along (1, 1) or (1, -1) for one
  variant of five, off the diagonals for the others.

How the numbers stay exact. A and B are whole matrices with whole singular values s1 > s2 > 0:
their A^T A has the whole eigenvalues s1^2 and s2^2, the unit singular vectors are whole vectors
over one square root (sqrt 2, sqrt 5, sqrt 10, sqrt 13, ...), and the half-axes A v_i are whole
vectors over the same root. P has whole entries of size 1 to 4 and a P P^T with whole eigenvalues,
so its singular values are whole numbers or single square roots, and the two directions asked are
whole vectors up to scale.

A part is taken from the list of all matrices of its kind (`_warps`, `_cameras`), in the order of
one fixed seed, and a matrix is skipped when the rules below reject it. The rule that keeps each
wrong answer of a checkpoint from passing is written next to its name. No matrix is symmetric, none
has a zero entry, and none has two columns or two rows at a right angle. The fixed numbers of the
pages are no variant's: the warp of the overview has decimals, the two columns that the caption of
the widget proposes stand at a right angle, and the typing examples `3/sqrt(17)` and `sqrt(41)` hold
roots that no answer has (the vectors asked have sqrt 2, 5, 10 or 13, and a singular value is at
most sqrt 40).

A P is also kept only if its singular values differ enough to see (sigma_1^2 >= 1.5 sigma_2^2), if none
of its columns, which the brief draws, lies along the image direction asked, if
the direction it loses has no zero entry and whole entries up to 13, and if r1 x r2, the side on
which its camera stands, points to the front and up (x > 0 and z > 0): figures.py draws space from
that side in a textbook view.

Numbers the concepts show stay out: the concept `svd` works [[2, -1], [2, 2]] by hand, so no A or B
has entries of the sizes 1, 2, 2, 2 or a multiple of them (its mirrors, sign flips and scaled copies).
The symmetric matrices of `spectral-theorem` and `quadratic-forms` have the eigenvalues 8, 3 and 20, 5:
an A^T A never has them (its eigenvalues are squares), and no P P^T may.

The 30 variants are drawn together so that they differ in substance (`seen`). No two of the sixty
warps (every A and every B) are the same matrix. No two A share their sizes in place, or family (the
sizes of the entries, with the singular values) and sign of the determinant; no two B share their
sizes in place, or family, sign of the determinant and the line of v_1; the B of a variant never
has the singular values of its A. No two P share their sizes in place, or their singular values together with the image
direction asked and the lost direction up to the signs and the order of its entries, and no pair of
singular values of a P comes more than three times. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. It holds givens only; what the after pages show is worked out in figures.py (`show`).
"""

import itertools
import math
import random

COUNT = 30
SEED = 20261225
GAP = 0.05  # a wrong number misses the right one by at least this much (the form's tolerance is 1e-4)


def _whole_root(n: int):
    r = math.isqrt(n) if n >= 0 else 0
    return r if r * r == n else None


def _primitive(v):
    g = math.gcd(*v)
    return [x // g for x in v]


def _parallel(u, v) -> bool:
    if len(u) == 2:
        return u[0] * v[1] == u[1] * v[0]
    return not any((u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]))


# ------------------------------------------------------------------ 2x2 warps with whole singular values

def _warp(a, b, c, d):
    """What the pages need to know of A = [[a, b], [c, d]], or None when a rule rejects it."""
    if 0 in (a, b, c, d) or b == c:                 # no zero entry; not symmetric
        return None
    if a * b + c * d == 0 or a * c + b * d == 0:    # columns not at a right angle, nor rows
        return None
    det = a * d - b * c
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d   # A^T A
    trace = g11 + g22
    root = _whole_root(trace * trace - 4 * det * det)
    if det == 0 or root is None:
        return None
    s1, s2 = _whole_root((trace + root) // 2), _whole_root((trace - root) // 2)
    if not s1 or not s2 or s1 == s2 or s1 > 9 or trace > 90:      # whole, different, small enough by hand
        return None
    sizes = sorted(map(abs, (a, b, c, d)))
    g = math.gcd(*sizes)
    if [x // g for x in sizes] == [1, 2, 2, 2]:     # the family of the concept `svd`
        return None

    # checkpoint 1
    # wa_eigenvalues_of_A: the sizes of the eigenvalues of A (both sqrt|det| when they are not real)
    disc = (a + d) ** 2 - 4 * det
    if disc >= 0:
        eig = sorted((abs((a + d + math.sqrt(disc)) / 2), abs((a + d - math.sqrt(disc)) / 2)), reverse=True)
    else:
        eig = [math.sqrt(abs(det))] * 2
    if abs(eig[0] - s1) < GAP and abs(eig[1] - s2) < GAP:
        return None
    # wa_sigma_squared needs s1 > 1 (it is: s1 > s2 >= 1); wa_smaller_first needs s1 != s2
    # wa_column_lengths: the lengths of the two columns, the longer first
    cols = sorted((math.sqrt(g11), math.sqrt(g22)), reverse=True)
    if abs(cols[0] - s1) < GAP and abs(cols[1] - s2) < GAP:
        return None
    # wa_aat_for_g: A A^T in the place of A^T A
    if (a * a + b * b, a * c + b * d, c * c + d * d) == (g11, g12, g22):
        return None
    # wa_a_squared: A A in the place of A^T A
    if (a * a + b * c, a * b + b * d, c * a + d * c, c * b + d * d) == (g11, g12, g12, g22):
        return None

    # checkpoint 2
    v1 = _primitive([g12, s1 * s1 - g11])           # (A^T A - s1^2 I) v = 0
    if v1[0] < 0:
        v1 = [-v1[0], -v1[1]]
    v2 = [-v1[1], v1[0]]
    t1 = [a * v1[0] + b * v1[1], c * v1[0] + d * v1[1]]            # A v1 times |v1|
    t2 = [a * v2[0] + b * v2[1], c * v2[0] + d * v2[1]]
    n = v1[0] ** 2 + v1[1] ** 2
    if t1[0] ** 2 + t1[1] ** 2 != s1 * s1 * n or t2[0] ** 2 + t2[1] ** 2 != s2 * s2 * n:
        return None                                  # never: a check of the arithmetic above
    # wa_aat_for_v and wa_axes_along_v: the half-axes do not lie along v1 and v2 (u_i is not +-v_i)
    if _parallel(t1, v1) or _parallel(t2, v2):
        return None
    # wa_not_normalised needs |v1| != 1, wa_unit_half_axes needs s1 != 1, wa_least_first s1 != s2: all hold.
    # wa_columns_as_axes: the columns are not the half-axes (they are not at a right angle, above)
    if max(map(abs, t1 + t2)) > 60:                  # the products A v stay small
        return None

    # checkpoint 3, where the matrix is told as three steps (B)
    # wa_factors_reversed: V S U^T is the transpose, and no matrix here is symmetric (above)
    # wa_v_not_transposed: U S V differs from U S V^T, because V is a turn by an angle other than 0 or a
    #   half turn (v1 has no zero entry: the columns are not at a right angle)
    # wa_stretch_swapped needs s1 != s2; wa_lengths_left_in needs |v1| |u1| != 1: both hold
    return {"A": [[a, b], [c, d]], "det": det, "sigma": [s1, s2], "v1": v1, "v2": v2,
            "u1": _primitive(t1), "u2": _primitive(t2),
            "family": (tuple(sizes), s1, s2), "sizes": (abs(a), abs(b), abs(c), abs(d)),
            "even": g11 == g22}


def _warps() -> list:
    out = []
    for entries in itertools.product(range(-7, 8), repeat=4):
        w = _warp(*entries)
        if w:
            out.append(w)
    return out


# ------------------------------------------------------------------ 2x3 drawings

def _camera(r1, r2):
    """What is needed of P with the rows r1 and r2, or None when a rule rejects it."""
    a, b, d = sum(x * x for x in r1), sum(x * y for x, y in zip(r1, r2)), sum(x * x for x in r2)   # P P^T
    if b == 0:                                       # rows not at a right angle
        return None
    trace, det = a + d, a * d - b * b
    root = _whole_root(trace * trace - 4 * det)
    if det == 0 or not root:
        return None
    l1, l2 = (trace + root) // 2, (trace - root) // 2             # sigma_1^2 > sigma_2^2 > 0
    if l1 > 40 or 2 * l1 < 3 * l2:                   # small enough by hand; an ellipse that is not nearly round
        return None
    if (l1, l2) in ((8, 3), (20, 5)):                # the eigenvalues that the concepts `spectral-theorem` and
        return None                                  # `quadratic-forms` work by hand, open beside the pages
    look = [r1[1] * r2[2] - r1[2] * r2[1], r1[2] * r2[0] - r1[0] * r2[2], r1[0] * r2[1] - r1[1] * r2[0]]
    # The camera stands on the side of r1 x r2 (image: y up). Here that is in front of the scene (x > 0) and
    # above its floor (z > 0), where a textbook picture of space, x towards the reader and z up, can stand
    # too: figures.py draws space from the camera's side.
    if look[0] < 0 or look[2] < 0:
        return None
    # no entry of `look` is 0: no two columns of P lie on one line, the camera looks along no axis and
    # no plane of two axes, and wa_cross_middle_sign (the middle entry with the wrong sign) misses
    if 0 in look or max(map(abs, _primitive(look))) > 13:
        return None
    # wa_look_along_z: (0, 0, 1) is not the lost direction (the third column of P is not zero)
    u1 = _primitive([b, l1 - a])
    if u1[0] < 0:
        u1 = [-u1[0], -u1[1]]
    cols = [[r1[k], r2[k]] for k in range(3)]
    sizes2 = [c[0] ** 2 + c[1] ** 2 for c in cols]
    if len({(abs(c[0]), abs(c[1])) for c in cols}) < 3:       # three arrows that look different
        return None
    # The brief draws the three columns, and `u1` is marked on its own: no column lies along u1, or a few
    # tries would find it (so wa_longest_column misses `u1`)
    if any(_parallel(c, u1) for c in cols):
        return None
    # wa_longest_column: the two longest columns do not have the lengths sigma_1 and sigma_2
    if sorted(sizes2, reverse=True)[:2] == [l1, l2]:
        return None
    # wa_row_lengths: the lengths of the rows are not the singular values (b != 0)
    # wa_sigma_squared: l1 > 1, since l1 > l2 >= 1; wa_least_is_zero: l2 >= 1
    # wa_shortest_for_u1: the other eigenvector of P P^T is at a right angle to u1
    return {"P": [list(r1), list(r2)], "l": (l1, l2), "u1": u1, "look": _primitive(look),
            "sizes": tuple(map(abs, r1 + r2)), "diagonal": abs(u1[0]) == abs(u1[1])}


def _cameras() -> list:
    out = []
    values = [v for v in range(-4, 5) if v]
    for r1 in itertools.product(values, repeat=3):
        for r2 in itertools.product(values, repeat=3):
            c = _camera(r1, r2)
            if c:
                out.append(c)
    return out


# ------------------------------------------------------------------ drawing the thirty together

def _draw_all() -> list:
    order = random.Random(SEED)
    warps = _warps()
    order.shuffle(warps)
    cameras = _cameras()
    order.shuffle(cameras)
    seen, pairs = set(), []

    # A: the sign of its determinant and its family by the index
    As = []
    for index in range(COUNT):
        negative, even = index % 2 == 0, index % 3 == 2
        for w in warps:
            keys = [("A sizes", w["sizes"]), ("A kind", w["family"], w["det"] < 0), ("warp", str(w["A"]))]
            if (w["det"] < 0) == negative and w["even"] == even and not any(k in seen for k in keys):
                break
        else:
            raise RuntimeError(f"no A left for variant {index}")
        seen.update(keys)
        As.append(w)

    out = []
    for index, w in enumerate(As):
        # B: flips or not by the index; columns of different lengths; other singular values than the A of
        # its variant; the matrix of no variant's A
        flip = (index // 2) % 2 == 0
        for b in warps:
            keys = [("B sizes", b["sizes"]), ("B kind", b["family"], b["det"] < 0, tuple(b["v1"])),
                    ("warp", str(b["A"]))]
            if ((b["det"] < 0) == flip and not b["even"] and b["family"][1:] != w["family"][1:]
                    and not any(k in seen for k in keys)):
                break
        else:
            raise RuntimeError(f"no B left for variant {index}")
        seen.update(keys)
        # P: its longest drawing along a diagonal of the image for one variant of five
        diagonal = index % 5 == 4
        for c in cameras:
            keys = [("P sizes", c["sizes"]), ("P kind", c["l"], tuple(c["u1"]), tuple(sorted(map(abs, c["look"]))))]
            if c["diagonal"] == diagonal and pairs.count(c["l"]) < 3 and not any(k in seen for k in keys):
                break
        else:
            raise RuntimeError(f"no P left for variant {index}")
        seen.update(keys)
        pairs.append(c["l"])
        # u1 = B v1 / s1 and u2 = B v2 / s2 as whole vectors: their signs are those of B v1 and B v2
        B = b["A"]
        u = []
        for vec, t in ((b["v1"], b["u1"]), (b["v2"], b["u2"])):
            Bv = [B[0][0] * vec[0] + B[0][1] * vec[1], B[1][0] * vec[0] + B[1][1] * vec[1]]
            u.append(t if Bv[0] * t[0] + Bv[1] * t[1] > 0 else [-t[0], -t[1]])
        out.append({"A": w["A"],
                    "steps": {"v1": b["v1"], "v2": b["v2"], "sigma": b["sigma"], "u1": u[0], "u2": u[1], "flip": flip},
                    "P": c["P"]})
    return out


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        _ALL = _draw_all()
    return _ALL[index]
