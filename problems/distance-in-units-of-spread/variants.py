"""Variants of distance-in-units-of-spread (F-011).

One variant is one track of a tracker, in pixels counted from the centre of the image (x to the
right, y down), with three detections.

The track. `mu` is the predicted position, whole. `C` = [[a, b], [b, c]] is the covariance matrix
of the cloud of places where the target may be: whole, never diagonal, with the eigenvalues
`s1`^2 > `s2`^2, the squares of the whole spreads `s1` > `s2` >= 1 along the axes of the cloud. So
C^(-1/2) is a matrix of fractions. `v1` and `v2` are whole eigenvectors of the larger and of the
smaller eigenvalue, without a common factor: v1 has a positive first entry, and v2 is v1 turned by a
right angle, (-y, x) for v1 = (x, y). The pages and ref.py divide by their length. So Q, with the unit
vectors q1 and q2 in its columns, is a rotation and never symmetric (wa_q_not_transposed).

    family = "1-2" | "1-3" | "1-1"   the sizes of the two entries of v1 (PLAN)
    wide   = "x" | "y" | "equal"     along which axis of the image the variance is larger; "equal"
                                     in the family 1-1, whose ellipse lies along a diagonal (PLAN)
    lean   = "down" | "up"           the sign of the covariance: positive, and the cloud runs down
                                     to the right on the screen, or negative (PLAN)

The detections of checkpoints 1 and 2. `a` and `b`, whole. `a` is nearer to mu in pixels, and
further in the Mahalanobis distance: it stands outside the gate d^2 < 5.99 of the pages (GATE),
and `b` inside.

    checkpoint 1   the squared plain distances of a and b from mu, and their squared Mahalanobis
                   distances (p - mu)^T C^-1 (p - mu)
    checkpoint 2   W = C^(-1/2), and the two detections whitened, W (a - mu) and W (b - mu)

Checkpoint 3 has two parts.

    which = "a" | "b"                the detection that is whitened the other way, by the index
    zoom  = [2, 1] | [3, 1] | [1, 2] the factor k of the camera's zoom as a fraction: in by 2 or
                                     3, or out to a half, by the index (ZOOMS)
    gate  = "inside" | "outside"     on which side of the gate the third detection stands, by the
                                     index

    checkpoint 3   u = Lambda^(-1/2) Q^T (p - mu) for the detection `which` (the field y), with the
                   unit eigenvectors along v1 and v2 in the columns of Q; and, after every point of the
                   image has moved from p to k p, the squared Mahalanobis distance of a third
                   detection `g`, given in the zoomed image (whole), from the zoomed track

What is rejected, with the wrong answer it keeps out. All of it is checked in `_checks`.

- wa_plain_distance (checkpoints 1 and 3): no squared Mahalanobis distance equals the squared
  plain one;
- wa_c_not_inverted, wa_determinant_forgotten: d^T C d and d^T adj(C) d are never the answer
  (the determinant of C is at least 9);
- wa_variances_only: every detection has both entries of its offset from mu other than 0, and
  dx^2 / a + dy^2 / c is not its answer;
- wa_inverse_signs_not_flipped, wa_cross_term_once: b dx dy is not 0;
- wa_inverse_entry_by_entry: dx^2 / a + 2 dx dy / b + dy^2 / c is not the answer;
- wa_not_centred (all three checkpoints): mu is not 0, and the uncentred values differ from the
  answers;
- wa_distance_not_squared: no squared distance is 0 or 1;
- wa_detections_swapped: the two plain distances differ, and so do the two Mahalanobis ones;
- wa_inverse_not_rooted, wa_root_not_inverted, wa_eigenvalues_swapped, wa_root_entry_by_entry,
  wa_by_variance: s1 > s2 and s1 > 1, and C is not diagonal;
- wa_not_normalised: neither entry of v1 is 0, so its length is not 1;
- wa_pca_whitening, wa_zca_whitening: Lambda^(-1/2) Q^T is not symmetric, and y is not z (y has a
  root in it, z has none);
- wa_q_not_transposed: neither entry of v1 is 0, so Q is not symmetric, and no offset has an entry 0:
  the first entry of Q d is v1[0] dx - v1[1] dy, and that of Q^T d is v1[0] dx + v1[1] dy;
- wa_smaller_first: the two entries of y differ;
- wa_not_divided_by_spread: s1 > 1;
- wa_covariance_not_mapped, wa_covariance_scaled_once, wa_mean_not_mapped, wa_zoom_ignored: k is not
  1, mu is not 0, and the four values differ from the answer.

No field can be copied from another: the third detection is not a or b zoomed, nor either of them
mirrored in mu, and its squared distance is neither of theirs. The typing examples of the pages and
the results of their worked example (EXAMPLES_TYPED) are no entry of any answer, up to sign. No
coordinate of the third detection is 0.

Not every slip of the inverse can be kept out: in the family 1-1 the diagonal of C holds one number
twice, so "the diagonal not swapped" gives the right inverse there. There is no such wrong answer.

The 30 variants are drawn together, in index order from one fixed seed: the tracks come back in
mirrored forms (PLAN), so a later variant takes detections whose squared Mahalanobis distances no
earlier one has, while there are such (then at least a pair of distances that no earlier one has),
and among those the ones with the smallest denominators.

The concepts beside this problem have their own matrices (EXAMPLES): no C is one of them, nor a
mirror or a sign flip, and neither is the matrix of whole numbers in C^-1 or in W.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Keys under "for the after pages" hold answers: no brief of their own checkpoint shows
them, and ref.py computes from the givens.
"""

import math
from fractions import Fraction

COUNT = 30
SEED = 20261225
GATE = Fraction(599, 100)    # the gate of the pages: a detection passes when d^2 < 5.99
INSIDE = (Fraction(3, 2), Fraction(27, 5))     # d^2 of a detection inside the gate
OUTSIDE = (Fraction(13, 2), Fraction(13))      # and of one outside it
ZOOMS = ((2, 1), (1, 2), (3, 1))               # index % 3
MAX_MU = (24, 16)
MAX_W_DENOMINATOR = 120

# (family, wide, lean, s1, s2), by the index. C = s2^2 I + (s1^2 - s2^2) v1 v1^T / |v1|^2 is whole
# when |v1|^2 divides s1^2 - s2^2. Every third track, from index 1 on, is zoomed out to a half, and its
# offsets are even: those have a short axis of 2 pixels at least, or too few even offsets are left.
# The track with the spreads 3 and 2 comes three times and not four: it has only three pairs of
# detections with different distances.
PLAN = (
    ("1-2", "x", "down", 3, 2), ("1-2", "y", "up", 7, 3), ("1-1", "equal", "up", 3, 1),
    ("1-3", "y", "down", 6, 4), ("1-3", "x", "down", 6, 4), ("1-2", "y", "down", 6, 1),
    ("1-2", "x", "up", 3, 2), ("1-2", "x", "up", 7, 2), ("1-1", "equal", "down", 5, 1),
    ("1-2", "y", "down", 7, 3), ("1-2", "x", "up", 6, 4), ("1-3", "x", "up", 7, 3),
    ("1-2", "x", "down", 6, 1), ("1-1", "equal", "down", 5, 3), ("1-2", "y", "down", 3, 2),
    ("1-2", "y", "down", 7, 2), ("1-3", "y", "up", 7, 3), ("1-1", "equal", "up", 4, 2),
    ("1-2", "x", "up", 7, 3), ("1-1", "equal", "down", 6, 2), ("1-2", "x", "up", 6, 1),
    ("1-3", "x", "up", 6, 4), ("1-2", "y", "down", 6, 4), ("1-1", "equal", "up", 7, 3),
    ("1-2", "y", "up", 7, 2), ("1-1", "equal", "up", 6, 4), ("1-3", "y", "down", 7, 3),
    ("1-2", "y", "up", 6, 4), ("1-2", "x", "down", 7, 3), ("1-1", "equal", "down", 7, 1),
)

# the matrices of the concepts `spectral-theorem` (7, 2, 4, and 9, 2, 6 before it), `quadratic-forms`
# (8, -6, 17) and `matrix-inverse` (3, 1, 4, 2, not symmetric: its diagonal and one entry beside it),
# as (a, b, c), compared up to the sign of b and the order of the diagonal
EXAMPLES = ((7, 2, 4), (9, 2, 6), (8, 6, 17), (3, 1, 2), (3, 4, 2))
# what the pages show as examples of typing (47/12, 5/3, sqrt(13), 3/sqrt(13)), and the numbers that the
# worked example of checkpoints 1 and 2 ends in, for its own cloud C = [[16, 0], [0, 1]], which is
# diagonal as no variant is: the squared distances 4 and 9, and the entry 1/4 of its W
EXAMPLES_TYPED = (Fraction(47, 12), Fraction(5, 3), math.sqrt(13), 3 / math.sqrt(13), 4, 9, Fraction(1, 4))


# ---------------------------------------------------------------- the track

def _class(a, b, c) -> tuple:
    return (min(a, c), max(a, c), abs(b))


def _example(a, b, c) -> bool:
    return any(_class(a, b, c) == _class(*e) for e in EXAMPLES)


def _whole(M) -> list:
    """A matrix of fractions as whole numbers: times its common denominator."""
    k = math.lcm(*(Fraction(v).denominator for line in M for v in line))
    return [[int(v * k) for v in line] for line in M]


def _track(family, wide, lean, s1, s2) -> dict:
    p, q = (int(t) for t in family.split("-"))
    x, y = (q, p) if wide in ("x", "equal") else (p, q)
    v1 = [x, y if lean == "down" else -y]
    v2 = [-v1[1], v1[0]]                          # v1 turned by a right angle
    n = x * x + y * y
    gap = s1 * s1 - s2 * s2
    assert gap % n == 0
    t = gap // n
    C = [[s2 * s2 + t * v1[0] * v1[0], t * v1[0] * v1[1]], [t * v1[0] * v1[1], s2 * s2 + t * v1[1] * v1[1]]]
    return {"family": family, "wide": wide, "lean": lean, "C": C, "s1": s1, "s2": s2, "v1": v1, "v2": v2}


def _inverse(C):
    (a, b), (_, c) = C
    det = a * c - b * b
    return [[Fraction(c, det), Fraction(-b, det)], [Fraction(-b, det), Fraction(a, det)]]


def _root_inverse(t):
    """W = C^(-1/2) = q1 q1^T / s1 + q2 q2^T / s2, in fractions."""
    v1, v2 = t["v1"], t["v2"]
    n = v1[0] * v1[0] + v1[1] * v1[1]
    return [[Fraction(v1[i] * v1[j], n * t["s1"]) + Fraction(v2[i] * v2[j], n * t["s2"]) for j in (0, 1)]
            for i in (0, 1)]


def _form(M, d) -> Fraction:
    return M[0][0] * d[0] * d[0] + 2 * M[0][1] * d[0] * d[1] + M[1][1] * d[1] * d[1]


def _dist2(C, d) -> Fraction:
    """The squared Mahalanobis distance of the offset d."""
    return Fraction(_form(_inverse(C), d))


# ---------------------------------------------------------------- the detections

def _offsets(t, even=False):
    """Every whole offset from mu within three and a half spreads that lies on no axis of the image
    and on no axis of the cloud, with its squared Mahalanobis distance."""
    reach = math.ceil(3.5 * t["s1"])
    step = 2 if even else 1
    out = []
    for dx in range(-reach, reach + 1):
        for dy in range(-reach, reach + 1):
            if dx == 0 or dy == 0 or dx % step or dy % step:
                continue
            if any(v[0] * dx + v[1] * dy == 0 for v in (t["v1"], t["v2"])):
                continue
            out.append(((dx, dy), _dist2(t["C"], (dx, dy))))
    return out


def _slips(C, d, mu) -> list:
    """What the wrong methods of checkpoint 1 make of the squared Mahalanobis distance of mu + d."""
    (a, b), (_, c) = C
    det = a * c - b * b
    x = (mu[0] + d[0], mu[1] + d[1])
    return [Fraction(d[0] * d[0] + d[1] * d[1]),                                    # the plain distance
            Fraction(_form(C, d)),                                                   # C not inverted
            Fraction(c * d[0] * d[0] - 2 * b * d[0] * d[1] + a * d[1] * d[1]),      # the determinant forgotten
            Fraction(d[0] * d[0], a) + Fraction(d[1] * d[1], c),                     # the variances only
            Fraction(c * d[0] * d[0] + 2 * b * d[0] * d[1] + a * d[1] * d[1], det),  # signs not flipped
            Fraction(d[0] * d[0], a) + Fraction(2 * d[0] * d[1], b) + Fraction(d[1] * d[1], c),   # entry by entry
            _dist2(C, x)]                                                            # not centred


def _apart(d, e) -> bool:
    """Whether two offsets are drawn clear of each other: at least a third of the longer one apart."""
    gap = math.hypot(d[0] - e[0], d[1] - e[1])
    return gap >= max(math.hypot(*d), math.hypot(*e)) / 3


def _pairs(t, mu):
    """The pairs (offset of a, offset of b): a nearer in pixels and outside the gate, b at least an
    eighth further and inside it."""
    C = t["C"]
    offsets = _offsets(t)
    near = [(d, m) for d, m in offsets if OUTSIDE[0] <= m <= OUTSIDE[1]]
    far = [(d, m) for d, m in offsets if INSIDE[0] <= m <= INSIDE[1]]
    out = []
    for da, ma in near:
        if ma in _slips(C, da, mu):
            continue
        for db, mb in far:
            if 64 * (db[0] ** 2 + db[1] ** 2) < 81 * (da[0] ** 2 + da[1] ** 2) or mb in _slips(C, db, mu):
                continue
            if _apart(da, db):
                out.append((da, db))
    return out


def _thirds(t, mu, k, gate, da, db):
    """The offsets the third detection can have, in the image before the zoom."""
    lo, hi = INSIDE if gate == "inside" else OUTSIDE
    C = t["C"]
    ma, mb = _dist2(C, da), _dist2(C, db)
    out = []
    for d, m in _offsets(t, even=k.denominator == 2):
        if not lo <= m <= hi or m in (ma, mb) or d in (da, db, (-da[0], -da[1]), (-db[0], -db[1])):
            continue
        if m in _slips(C, d, mu):
            continue
        g = (k * (mu[0] + d[0]), k * (mu[1] + d[1]))
        if not g[0] or not g[1]:
            continue
        # the mean left where it was: the zoomed detection against the old mu, in the zoomed cloud
        left = _dist2(C, (g[0] - mu[0], g[1] - mu[1])) / (k * k)
        if left == m or Fraction(d[0] * d[0] + d[1] * d[1]) * k * k == m:
            continue
        out.append(d)
    return out


def _simplest(candidates, cost) -> list:
    """The third of the candidates with the smallest denominators in their answers (eight at least,
    while there are eight): a learner works these by hand."""
    ranked = sorted(candidates, key=lambda e: (cost(e), e))
    return ranked[:max(8, len(ranked) // 3)]


# ---------------------------------------------------------------- the rules, checked

def _checks(p):
    (a, b), (_, c) = p["C"]
    mu, s1, s2, v1, v2 = p["mu"], p["s1"], p["s2"], p["v1"], p["v2"]
    k = Fraction(*p["zoom"])
    t = {key: p[key] for key in ("C", "s1", "s2", "v1", "v2")}
    assert b != 0 and not _example(a, b, c) and s1 > s2 >= 1 and a * c - b * b == (s1 * s2) ** 2 >= 9
    assert (a == c) == (p["wide"] == "equal") and (p["wide"] == "equal" or (a > c) == (p["wide"] == "x"))
    assert (b > 0) == (p["lean"] == "down")
    for v, s in ((v1, s1), (v2, s2)):       # C v = s^2 v
        assert v[0] and v[1] and math.gcd(*v) == 1
        assert [a * v[0] + b * v[1], b * v[0] + c * v[1]] == [s * s * v[0], s * s * v[1]]
    assert v1[0] > 0 and v2 == [-v1[1], v1[0]]
    W = _root_inverse(t)
    inv = _inverse(p["C"])
    assert [[sum(W[i][m] * W[m][j] for m in (0, 1)) for j in (0, 1)] for i in (0, 1)] == inv
    for M in (_whole(W), _whole(inv)):
        assert not _example(M[0][0], M[0][1], M[1][1])
    assert max(Fraction(v).denominator for line in W for v in line) <= MAX_W_DENOMINATOR
    assert mu[0] and mu[1] and k != 1 and p["g"][0] and p["g"][1]
    da, db = ([p[name][i] - mu[i] for i in (0, 1)] for name in ("a", "b"))
    g0 = [Fraction(v) / k for v in p["g"]]          # the third detection before the zoom
    dg = [g0[i] - mu[i] for i in (0, 1)]
    assert all(v.denominator == 1 for v in dg)
    dg = [int(v) for v in dg]
    ma, mb, mg = (_dist2(p["C"], d) for d in (da, db, dg))
    ea, eb = da[0] ** 2 + da[1] ** 2, db[0] ** 2 + db[1] ** 2
    assert ea < eb and ma > GATE > mb and (mg < GATE) == (p["gate"] == "inside")
    assert len({ma, mb, mg, Fraction(ea), Fraction(eb)}) == 5
    assert tuple(dg) not in (tuple(da), tuple(db), (-da[0], -da[1]), (-db[0], -db[1]))
    for d, m in ((da, ma), (db, mb), (dg, mg)):
        assert d[0] and d[1] and m not in (0, 1) and m not in _slips(p["C"], d, mu)
        assert all(v[0] * d[0] + v[1] * d[1] for v in (v1, v2))
    # checkpoint 3: y for the detection `which`, by entries (times the root of |v1|^2, which both share)
    d = da if p["which"] == "a" else db
    y = [Fraction(v1[0] * d[0] + v1[1] * d[1], s1), Fraction(v2[0] * d[0] + v2[1] * d[1], s2)]
    assert y[0] != y[1]
    x = p[p["which"]]
    assert [Fraction(v1[0] * x[0] + v1[1] * x[1], s1), Fraction(v2[0] * x[0] + v2[1] * x[1], s2)] != y
    # the zoom: the four slips of the new covariance and the new mean
    gd = [Fraction(p["g"][i]) - k * mu[i] for i in (0, 1)]
    assert _dist2(p["C"], gd) / (k * k) == mg
    left = _dist2(p["C"], [Fraction(p["g"][i]) - mu[i] for i in (0, 1)]) / (k * k)
    assert mg not in (mg * k * k, mg * k, left, left * k * k, gd[0] ** 2 + gd[1] ** 2)
    # the typing examples are nobody's entry
    entries = [ea, eb, ma, mb, mg, *(v for line in W for v in line)]
    entries += [W[i][0] * e[0] + W[i][1] * e[1] for e in (da, db) for i in (0, 1)]
    n = math.sqrt(v1[0] ** 2 + v1[1] ** 2)
    entries += [float(v) / n for v in y]
    assert all(abs(abs(float(v)) - float(e)) > 1e-3 for v in entries for e in EXAMPLES_TYPED)


# ---------------------------------------------------------------- the thirty variants

def _one(rng, index, seen) -> dict:
    t = _track(*PLAN[index])
    k = Fraction(*ZOOMS[index % 3])
    which = "a" if index % 2 == 0 else "b"
    gate = "inside" if (index // 3) % 2 == 0 else "outside"
    step = 2 if k.denominator == 2 else 1
    dist2 = lambda d: _dist2(t["C"], d)
    for _ in range(200):
        mu = [int(rng.choice([-1, 1])) * int(rng.integers(4 // step, MAX_MU[i] // step + 1)) * step for i in (0, 1)]
        # two detections whose distances no earlier variant has, while there are such
        pairs = _pairs(t, mu)
        pairs = ([e for e in pairs if not {dist2(e[0]), dist2(e[1])} & seen]
                 or [e for e in pairs if (dist2(e[0]), dist2(e[1])) not in seen and dist2(e[0]) not in seen]
                 or [e for e in pairs if (dist2(e[0]), dist2(e[1])) not in seen] or pairs)
        pairs = _simplest(pairs, lambda e: dist2(e[0]).denominator * dist2(e[1]).denominator)
        if not pairs:
            continue
        da, db = pairs[int(rng.integers(len(pairs)))]
        thirds = _thirds(t, mu, k, gate, da, db)
        thirds = [d for d in thirds if dist2(d) not in seen] or thirds
        thirds = _simplest(thirds, lambda d: dist2(d).denominator)
        if not thirds:
            continue
        dg = thirds[int(rng.integers(len(thirds)))]
        g = [int(k * (mu[i] + dg[i])) for i in (0, 1)]
        p = {**{key: t[key] for key in ("family", "wide", "lean")},
             "mu": mu, "C": t["C"], "a": [mu[0] + da[0], mu[1] + da[1]], "b": [mu[0] + db[0], mu[1] + db[1]],
             "which": which, "zoom": [k.numerator, k.denominator], "gate": gate, "g": g,
             # for the after pages
             "s1": t["s1"], "s2": t["s2"], "v1": t["v1"], "v2": t["v2"]}
        try:
            _checks(p)
        except AssertionError:
            continue
        seen.update((dist2(da), dist2(db), dist2(dg), (dist2(da), dist2(db))))
        return p
    raise RuntimeError(f"no variant for index {index}")


_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together, in index order from one fixed seed, so that a later one can
    keep clear of the distances of the earlier ones; `rng` is not used."""
    global _ALL
    if _ALL is None:
        import numpy as np
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [_one(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
