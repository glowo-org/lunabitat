"""Variants of bowl-trough-or-saddle (F-011).

One variant holds two independent pieces.

A window of an image (checkpoints 1 to 3). `M` = [[a, b], [b, c]] is the matrix of its matching
error E(d) = d^T M d: whole entries, b not 0, positive definite, with two whole eigenvalues
`lam1` > `lam2` > 0 whose ratio is the square of a fraction, and whole eigenvectors `v1` (of lam1)
and `v2` (of lam2, the shift that is noticed least), not of length 1: the pages and ref.py divide
by the length. `G` holds whole gradients of three or four pixels with G^T G = M: the window, drawn
from checkpoint 3 on.

    family = "1-1" | "1-2" | "1-3" | "2-3" | "3-4"   the sizes of the two entries of v2 (and of v1,
                                                     which is v2 turned by a right angle), by the
                                                     index (FAMILIES)

    checkpoint 1   `E10`, `E01`, `E11`: the error measured at the shifts (1, 0), (0, 1) and (1, 1),
                   that is a, c and a + 2b + c. The learner gives M, and the error at a fourth
                   shift `d4`
    checkpoint 2   over all shifts of length 1: the unit shift with the smallest error, that error
                   (lam2) and the largest (lam1)
    checkpoint 3   the level `k`, chosen so that the ellipse E(d) = k has the whole half-axes
                   `long` = sqrt(k / lam2) and `short` = sqrt(k / lam1). The learner gives both,
                   and the end of the long one, long * v2 / |v2|

A pair of keypoints of a blob detector (checkpoint 4). `HA` and `HB` are the Hessians of the
detector's response at two keypoints, whole and symmetric with whole eigenvalues, never diagonal.
One is a saddle: eigenvalues of both signs, and yet both diagonal entries positive. The other is a
blob: both eigenvalues of one sign, the larger 4 to 12 times the smaller in size, and never
exactly 10 times (the threshold of the page).

    mode   = "dark" | "bright"   the blob's eigenvalues are both positive (a bowl) or both negative
                                 (a bowl upside down), by the index (index % 2)
    saddle = "A" | "B"           which of the two keypoints is the saddle, by the index
    kept   = True | False        whether the blob's tr^2 / det is under 12.1, by the index (DROPPED)

    checkpoint 4   the eigenvalues of HA and of HB, and tr^2 / det of the blob

What is rejected, with the wrong answer it keeps out. Most rules hold for every matrix of the
pools; all are checked in `_checks`.

- wa_cross_term_not_halved, wa_cross_term_counted_once: b is not 0 and neither entry of d4 is 0,
  so the cross term of E(d4) is not 0;
- wa_third_value_for_entry: a + b + c is not 0 (M is positive definite);
- wa_linear_in_shift: u a + v c is not E(d4);
- wa_diagonal_entries (both checkpoints that have one): b is not 0, so no eigenvalue is on the
  diagonal;
- wa_direction_of_largest, wa_values_swapped, wa_long_axis_on_large_eigenvalue, wa_short_first:
  lam1 > lam2;
- wa_not_normalised, wa_divided_by_sum, wa_end_not_scaled: neither entry of v2 is 0, so its length
  and the sum of its entries' sizes are not 1, and `long` is at least 2;
- wa_half_axes_are_eigenvalues, wa_root_forgotten, wa_k_forgotten: k is not 1, k / lam2 is not 1,
  and (long, short) is not (lam1, lam2);
- wa_half_axes_are_roots: k is not lam1 lam2. At that level sqrt(lam1) and sqrt(lam2) are the two
  half-axes themselves, and both lengths would be marked right;
- wa_signs_from_diagonal: the saddle has both diagonal entries positive, so whoever judges by the
  diagonal can take it for a bowl. Their sum is also larger than the blob's;
- wa_signs_dropped: the saddle has a negative eigenvalue;
- wa_ratio_of_eigenvalues, wa_ratio_inverted, wa_trace_not_squared, wa_det_products_added: for the
  blob, tr^2 / det is none of r, det / tr^2, tr / det and tr^2 / (ac + b^2).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance: no two share M (nor, while the pool of a family lasts, M up to the sign of b and the
order of its diagonal), the fourth shift comes back as little as the pool allows, no two share
the blob's Hessian or the saddle's, even up to the sign of the off-diagonal entry and the order of
the diagonal where the pools allow it. `rng` is not used.

The examples of the two concepts beside this problem are no variant's: EXAMPLES below lists them,
and `_checks` looks. The overview's own three surfaces are diagonal, which no variant is.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Keys named under "for the after pages" hold answers: no brief of their own checkpoint shows
them, and ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225

# the sizes of the entries of v2, by the index
FAMILIES = ("1-2", "1-3", "1-2", "1-1", "2-3", "1-2", "1-3", "1-2", "3-4", "1-1",
            "1-2", "1-3", "1-2", "2-3", "1-1", "1-2", "1-3", "1-2", "3-4", "1-3",
            "1-2", "1-1", "1-3", "1-2", "2-3", "1-2", "1-3", "1-1", "1-2", "1-3")
SADDLE = ("A", "A", "B", "B", "B", "B", "A", "A")   # index % 8: every pair with the mode comes up
DROPPED = (2, 5, 9, 12, 16, 19, 23, 26)             # the indices whose blob fails the edge test
MAX_EIGENVALUE = 24   # of a blob, in size: its trace squared stays under 1000
MAX_HESSIAN = 20      # the largest size of an entry of a blob's Hessian; a saddle's stays under 16
# the indices whose blob, and those whose saddle, has two equal diagonal entries (its eigenvectors are then
# (1, 1) and (1, -1)); half of the dropped blobs are among them, since few others have a ratio over 10
EQUAL_BLOB = (0, 5, 7, 12, 14, 19, 21, 26)
EQUAL_SADDLE = (3, 6, 10, 13, 17, 20, 24, 27)
MAX_ENTRY = 45        # of M
MAX_LEVEL = 300       # of k
MAX_LONG = 6          # the longer half-axis
MAX_ERROR = 150       # E at the fourth shift
# the fourth shift, up to its sign: off the axes, and not along the measured (1, 1)
SHIFTS = [(1, -1)] + [(u, v) for u in range(1, 4) for v in range(-3, 4) if v and abs(u) != abs(v)]
EDGE_RATIO = 10       # the page's r: a blob is kept when tr^2 / det < (r + 1)^2 / r
# the examples of the concepts `quadratic-forms` (8, -6, 17) and `spectral-theorem` (7, 2, 4, and 9, 2, 6
# before it), never a variant's, nor their mirrors and sign flips: (a, b, c), compared by `_class`. The
# pages' own fixed examples are the overview's three surfaces, which are diagonal, and no variant is
EXAMPLES = ((8, 6, 17), (7, 2, 4), (9, 2, 6))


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


def _root(q: Fraction):
    """The square root of a fraction when it is a fraction itself, else None."""
    n, d = math.isqrt(q.numerator), math.isqrt(q.denominator)
    return Fraction(n, d) if n * n == q.numerator and d * d == q.denominator else None


def _family(v) -> str:
    return "-".join(str(t) for t in sorted(abs(x) for x in v))


def _class(a, b, c) -> tuple:
    """A matrix up to the sign of its off-diagonal entry and the order of its diagonal."""
    return (min(a, c), max(a, c), abs(b))


def _example(a, b, c) -> bool:
    """Whether [[a, b], [b, c]] is one of the fixed examples, up to mirrors and an overall sign."""
    return any(_class(a, b, c) == _class(*e) or _class(-a, -b, -c) == _class(*e) for e in EXAMPLES)


def _first(candidates, *wishes):
    """The candidates that meet as many of the wishes as can be met, the earlier wishes first."""
    for wish in wishes:
        better = [x for x in candidates if wish(x)]
        candidates = better or candidates
    return candidates


# ---------------------------------------------------------------- the window

def _windows():
    """Every tensor G^T G of three whole gradients with entries -4..4, and of four where three do
    not reach: (a, b, c) -> the lists of gradients that give it, the shortest lists only."""
    rows = [(x, y) for x in range(-4, 5) for y in range(-4, 5) if (x, y) != (0, 0)]
    pairs = {}
    for i, r in enumerate(rows):
        for s in rows[i:]:
            key = (r[0] * r[0] + s[0] * s[0], r[0] * r[1] + s[0] * s[1], r[1] * r[1] + s[1] * s[1])
            pairs.setdefault(key, []).append((r, s))
    return rows, pairs


def _gradients(a, b, c, rows, pairs) -> list:
    """The windows of three gradients whose tensor is [[a, b], [b, c]]; of four when there is none
    of three. No two gradients of a window are opposite, and no three are equal. Sorted, so that a
    draw from the list is the same on every run."""
    def apart(g):
        return (all(r != (-s[0], -s[1]) for r, s in itertools.combinations(g, 2))
                and all(g.count(r) <= 2 for r in g))

    found = set()
    for r in rows:
        for pair in pairs.get((a - r[0] * r[0], b - r[0] * r[1], c - r[1] * r[1]), []):
            found.add(tuple(sorted((*pair, r))))
    found = {g for g in found if apart(g)}
    if found:
        return sorted(found)
    for key, first in pairs.items():
        for f in first:
            for r in pairs.get((a - key[0], b - key[1], c - key[2]), []):
                if apart((*f, *r)):
                    found.add(tuple(sorted((*f, *r))))
    return sorted(found)


def _forms():
    """The pool of M: (a, b, c) -> (lam1, lam2, v1, v2, [(k, long, short), ...], its windows). A form
    that no window of three or four whole gradients has, or that has no fourth shift, is left out."""
    pool = {}
    for a in range(1, MAX_ENTRY + 1):
        for c in range(1, MAX_ENTRY + 1):
            for b in range(-MAX_ENTRY, MAX_ENTRY + 1):
                if b == 0 or a * c - b * b <= 0 or _example(a, b, c):
                    continue
                e = _eigen(a, b, c)
                if e is None:
                    continue
                l1, l2, v1, v2 = e
                ratio = _root(Fraction(l1, l2))
                if ratio is None:
                    continue
                levels = []
                for t in range(1, MAX_LONG + 1):
                    long, short = ratio.numerator * t, ratio.denominator * t
                    k = l2 * long * long
                    if long <= MAX_LONG and k <= MAX_LEVEL and k not in (1, l1 * l2) and (long, short) != (l1, l2):
                        levels.append((k, long, short))
                if levels:
                    pool[(a, b, c)] = (l1, l2, v1, v2, levels)
    rows, pairs = _windows()
    windows = {key: _gradients(*key, rows, pairs) for key in pool}
    return {key: (*value, windows[key]) for key, value in pool.items()
            if windows[key] and _shifts(*key, value[2], value[3])}


def _error(a, b, c, d) -> int:
    return a * d[0] * d[0] + 2 * b * d[0] * d[1] + c * d[1] * d[1]


def _shifts(a, b, c, v1, v2) -> list:
    """The fourth shifts a form can have: on neither eigenvector's line, with an error that stays
    small, and one that the slip of wa_linear_in_shift, u a + v c, misses for d and for -d."""
    return [d for d in SHIFTS
            if d[0] * v1[1] != d[1] * v1[0] and d[0] * v2[1] != d[1] * v2[0]
            and _error(a, b, c, d) <= MAX_ERROR
            and abs(d[0] * a + d[1] * c) != _error(a, b, c, d)]


def _window(rng, family, forms, seen) -> dict:
    keys = sorted(k for k, v in forms.items() if _family(v[3]) == family and ("M", k) not in seen)
    # a matrix that differs from the earlier ones by more than a sign or the order of its diagonal, while there is one
    keys = _first(keys, lambda k: ("class", _class(*k)) not in seen)
    a, b, c = keys[rng.integers(len(keys))]
    l1, l2, v1, v2, levels, windows = forms[(a, b, c)]
    # the fourth shift: one that has come least often so far
    shifts = _shifts(a, b, c, v1, v2)
    used = min(seen.get(("d4", d), 0) for d in shifts)
    shift = _first(shifts, lambda d: seen.get(("d4", d), 0) == used)
    shift = shift[rng.integers(len(shift))]
    d4 = [-shift[0], -shift[1]] if rng.integers(2) else list(shift)
    k, long, short = levels[rng.integers(len(levels))]
    # the window: as few zeros among its gradients as can be
    zeros = min(sum(x == 0 for r in g for x in r) for g in windows)
    windows = [g for g in windows if sum(x == 0 for r in g for x in r) == zeros]
    G = [list(r) for r in windows[rng.integers(len(windows))]]
    G = [G[i] for i in rng.permutation(len(G))]
    seen[("M", (a, b, c))] = seen[("class", _class(a, b, c))] = 1
    seen[("d4", shift)] = used + 1
    return {"family": family, "M": [[a, b], [b, c]],
            "E10": a, "E01": c, "E11": a + 2 * b + c, "d4": d4, "k": k, "G": G,
            # for the after pages
            "E4": _error(a, b, c, d4), "lam1": l1, "lam2": l2, "v1": v1, "v2": v2,
            "long": long, "short": short}


# ---------------------------------------------------------------- the two keypoints

def _hessians():
    """The pools of checkpoint 4. Blobs with positive eigenvalues (a bright blob negates one):
    (a, b, c) -> (larger, smaller); saddles: (a, b, c) -> (positive, negative)."""
    blobs, saddles = {}, {}
    for a in range(1, MAX_HESSIAN + 1):
        for c in range(1, MAX_HESSIAN + 1):
            for b in range(-MAX_HESSIAN, MAX_HESSIAN + 1):
                e = _eigen(a, b, c) if b else None
                if e is None or _example(a, b, c):
                    continue
                l1, l2 = e[0], e[1]
                if l2 > 0 and 4 <= Fraction(l1, l2) <= 12 and l1 != EDGE_RATIO * l2 and l1 <= MAX_EIGENVALUE:
                    blobs[(a, b, c)] = (l1, l2)
                if l2 < 0 < l1 and max(a, c, abs(b)) <= 15:
                    saddles[(a, b, c)] = (l1, l2)
    return blobs, saddles


def _keypoints(rng, index, blobs, saddles, seen) -> dict:
    mode = "dark" if index % 2 == 0 else "bright"
    which = SADDLE[index % 8]
    kept = index not in DROPPED
    sign = 1 if mode == "dark" else -1
    limit = Fraction((EDGE_RATIO + 1) ** 2, EDGE_RATIO)
    blob_keys = sorted(k for k, (l1, l2) in blobs.items()
                       if (Fraction((l1 + l2) ** 2, l1 * l2) < limit) == kept
                       and (k[0] == k[2]) == (index in EQUAL_BLOB) and ("blob", k) not in seen)
    saddle_keys = sorted(k for k in saddles
                         if (k[0] == k[2]) == (index in EQUAL_SADDLE) and ("saddle", k) not in seen)
    # wa_signs_from_diagonal: by its diagonal the saddle looks like a bowl, and a larger one than the blob
    pairs = [(blob, saddle) for blob in blob_keys for saddle in saddle_keys
             if saddle[0] + saddle[2] > sign * (blob[0] + blob[2])]
    # a blob and a saddle that differ from the earlier ones by more than a sign or the order of the
    # diagonal, and a ratio that has not come four times, while there are such
    pairs = _first(pairs,
                   lambda t: ("blob class", _class(*t[0])) not in seen,
                   lambda t: ("saddle class", _class(*t[1])) not in seen,
                   lambda t: seen.get(("ratio", Fraction(*blobs[t[0]])), 0) < 4,
                   lambda t: max(t[1]) <= 12)
    blob, saddle = pairs[rng.integers(len(pairs))]
    ratio = Fraction(*blobs[blob])
    seen[("blob", blob)] = seen[("saddle", saddle)] = 1
    seen[("blob class", _class(*blob))] = seen[("saddle class", _class(*saddle))] = 1
    seen[("ratio", ratio)] = seen.get(("ratio", ratio), 0) + 1
    H = [[sign * blob[0], sign * blob[1]], [sign * blob[1], sign * blob[2]]]
    S = [[saddle[0], saddle[1]], [saddle[1], saddle[2]]]
    HA, HB = (S, H) if which == "A" else (H, S)
    return {"mode": mode, "saddle": which, "kept": kept, "HA": HA, "HB": HB}


# ---------------------------------------------------------------- the rules, checked

def _checks(p):
    (a, b), (_, c) = p["M"]
    l1, l2, v1, v2 = _eigen(a, b, c)
    u, v = p["d4"]
    assert not _example(a, b, c) and b != 0 and a * c - b * b > 0 and l1 > l2 > 0
    assert (l1, l2, v1, v2) == (p["lam1"], p["lam2"], p["v1"], p["v2"])
    assert u and v and a + b + c != 0 and u * a + v * c != p["E4"] and p["E4"] == _error(a, b, c, (u, v))
    assert l1 not in (a, c) and l2 not in (a, c) and all(v1) and all(v2)
    assert v1[0] * v2[0] + v1[1] * v2[1] == 0
    assert p["k"] != 1 and p["k"] != l2 and p["long"] >= 2 and (p["long"], p["short"]) != (l1, l2)
    assert p["k"] != l1 * l2
    assert p["long"] ** 2 * l2 == p["k"] == p["short"] ** 2 * l1 and p["long"] > p["short"] >= 1
    assert [[sum(r[i] * r[j] for r in p["G"]) for j in range(2)] for i in range(2)] == p["M"]
    saddle, blob = (p["HA"], p["HB"]) if p["saddle"] == "A" else (p["HB"], p["HA"])
    for H in (saddle, blob):
        assert H[0][1] == H[1][0] != 0 and not _example(H[0][0], H[0][1], H[1][1])
    sl1, sl2 = _eigen(saddle[0][0], saddle[0][1], saddle[1][1])[:2]
    bl1, bl2 = _eigen(blob[0][0], blob[0][1], blob[1][1])[:2]
    assert sl2 < 0 < sl1 and saddle[0][0] > 0 and saddle[1][1] > 0
    assert bl1 * bl2 > 0 and (bl2 > 0) == (p["mode"] == "dark")
    assert saddle[0][0] + saddle[1][1] > blob[0][0] + blob[1][1]
    tr, det = blob[0][0] + blob[1][1], blob[0][0] * blob[1][1] - blob[0][1] ** 2
    edge = Fraction(tr * tr, det)
    big, small = max(abs(bl1), abs(bl2)), min(abs(bl1), abs(bl2))
    assert 4 <= Fraction(big, small) <= 12 and big != EDGE_RATIO * small
    assert (edge < Fraction((EDGE_RATIO + 1) ** 2, EDGE_RATIO)) == p["kept"]
    wrong = (Fraction(big, small), Fraction(det, tr * tr), Fraction(tr, det),
             Fraction(tr * tr, blob[0][0] * blob[1][1] + blob[0][1] ** 2))
    assert all(abs(w - edge) > Fraction(1, 100) for w in wrong)


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, seen, _ALL = np.random.default_rng(SEED), {}, []
        forms, (blobs, saddles) = _forms(), _hessians()
        for i in range(COUNT):
            p = {**_window(draw, FAMILIES[i], forms, seen), **_keypoints(draw, i, blobs, saddles, seen)}
            _checks(p)
            _ALL.append(p)
    return _ALL[index]
