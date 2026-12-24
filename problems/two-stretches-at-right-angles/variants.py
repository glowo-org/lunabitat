"""Variants of two-stretches-at-right-angles (F-011).

One variant holds three independent pieces.

A window of an image (checkpoints 1 and 2). `G` has the gradients (I_x, I_y) of three pixels as its
rows, each entry one of -3..-1, 1..3, and `M` = G^T G is its structure tensor, with two different
whole eigenvalues `lam1` > `lam2` >= 2 and whole eigenvectors `v1`, `v2` (not of length 1: the pages
and ref.py divide by the length; of its two signs, each has the one the three gradients lean to).

    family = "1-1" | "1-2" | "1-3" | "2-3"   the sizes of the two entries of v1 (and of v2, which is
                                             v1 turned by a right angle), by the index (FAMILIES)

    checkpoint 1   the two eigenvalues, and a unit eigenvector of each
    checkpoint 2   the layers lam1 q1 q1^T and lam2 q2 q2^T

A window of a video (checkpoint 3). `T` is a symmetric 3x3 matrix of whole numbers, built as
lam3 I + a u1 u1^T + b u2 u2^T on a frame of thirds: u1, u2, u3 are (1, 2, 2), (2, 1, -2), (2, -2, 1)
with their entries permuted and their signs changed, so u/3 has length 1 and T is whole. Its
eigenvalues are `tl1` = lam3 + 9a > `tl2` = lam3 + 9b > `tl3` = lam3 >= 1. The page gives `u1`, `u2`
(as q = u/3) without their eigenvalues; `u3` is the third direction, scaled so that its last entry is
positive.

    checkpoint 3   the third eigenvector (up to scale), the three eigenvalues, and the flow
                   (u3_x / u3_t, u3_y / u3_t)

    The last entry of u3 is always 2 or -2 before the scaling, never 1: with a last entry of 1 a
    learner who forgets to divide would type the right flow (wa_flow_not_divided).

Two more windows (checkpoint 4). `GA`, `MA` and `GB`, `MB`: gradients and structure tensors as
above. One is a corner (both eigenvalues at least 4, the larger at most three times the smaller),
the other an edge: either all three gradients on one line (smaller eigenvalue 0) or nearly so
(smaller eigenvalue 1, the larger more than 18, so that its Harris response for k = 1/20 is
negative). The larger eigenvalue of the edge is at least 12 and larger than that of the
corner: the after page shows with these numbers that the larger eigenvalue is no score.

    first = "corner" | "edge"    which of the two is window A, by the index (index % 2)
    edge  = "pure" | "noisy"     smaller eigenvalue 0, or 1, by the index (NOISY)

    checkpoint 4   the smaller eigenvalue of A and of B, and the Harris response of A

What is rejected, with the wrong answer it keeps out (most rules hold for every tensor of the pools,
and are checked all the same in `_checks`):

- wa_diagonal_entries (the diagonal for the eigenvalues), wa_diagonal_for_smallest: no tensor is
  diagonal, so each eigenvalue differs from both diagonal entries;
- wa_not_normalised, wa_divided_by_sum, wa_outer_not_divided, wa_divided_once: no eigenvector has a
  whole length 1 (both its entries are nonzero);
- wa_swapped_without_sign: for the same reason (y, x) is no multiple of (-y, x);
- wa_no_eigenvalue: both eigenvalues are at least 2;
- wa_smaller_first, wa_eigenvalues_swapped, wa_largest_for_smallest: the two eigenvalues of a
  tensor differ;
- wa_layers_from_columns: the off-diagonal entry of a layer is not 0;
- wa_flow_not_divided, wa_flow_upside_down, wa_cross_middle_sign: the last entry of u3 has size 2,
  one of the other two has size 1, and none is 0;
- wa_eigenvalue_zero: tl3 >= 1;
- wa_flow_least_squares: with f the flow and B the upper left 2x2 block of T, T (f, 1) = tl3 (f, 1)
  says B f = -(last column) + tl3 f, and least squares solves it without tl3 f, which is not 0;
- wa_harris_k_on_det, wa_trace_not_squared: they differ from det - tr^2 / 20 by more than 1 on
  every tensor of the pools.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance: no two share the tensor of a role (the window of checkpoints 1 and 2, the corner, the
edge) even up to the sign of its off-diagonal entry, where the pool allows it (there are six noisy
edges for twelve variants: each comes twice, with other gradients), and no two share T.
Within one variant the three tensors of an image differ. `rng` is not used.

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

ENTRIES = (-3, -2, -1, 1, 2, 3)   # what an entry of a gradient can be
# the sizes of the entries of the eigenvectors of checkpoint 1's window, by the index
FAMILIES = ("1-2", "1-3", "2-3", "1-2", "1-1", "2-3", "1-3", "1-2", "2-3", "1-3",
            "1-2", "1-1", "1-3", "2-3", "1-2", "1-3", "2-3", "1-2", "1-1", "1-3",
            "2-3", "1-2", "1-3", "2-3", "1-2", "1-1", "1-3", "2-3", "1-2", "1-2")
NOISY = (1, 3)                    # index % 5 of the variants whose edge is a noisy one
MAX_DIAGONAL = 22                 # of the window of checkpoints 1 and 2, and of a corner
MIN_EDGE, MAX_EDGE = 12, 44       # the larger eigenvalue of an edge
THIRDS = ((1, 2, 2), (2, 1, -2), (2, -2, 1))
HARRIS_K = Fraction(1, 20)
# fixed examples of the pages, never a variant's (their entries are outside ENTRIES anyway)
EXAMPLES = ((36, 18, 9), (21, 4, 21), (1, 0, 1))


# ---------------------------------------------------------------- tensors of three gradients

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


def _tensors():
    """Every tensor G^T G of three gradients with entries from ENTRIES that is not diagonal and has
    whole eigenvalues: (a, b, c) -> the windows G that give it."""
    pool = {}
    for g in itertools.product(ENTRIES, repeat=6):
        G = [list(g[0:2]), list(g[2:4]), list(g[4:6])]
        a = sum(r[0] * r[0] for r in G)
        b = sum(r[0] * r[1] for r in G)
        c = sum(r[1] * r[1] for r in G)
        if b == 0 or _eigen(a, b, c) is None:
            continue
        pool.setdefault((a, b, c), []).append(G)
    return pool


def _parallel(r, s) -> bool:
    return r[0] * s[1] == r[1] * s[0]


def _family(v) -> str:
    return "-".join(str(t) for t in sorted(abs(x) for x in v))


def _harris(a, b, c) -> Fraction:
    return (a * c - b * b) - HARRIS_K * (a + c) ** 2


def _checks(a, b, c):
    """The rules of the docstring that hold for every tensor of the pools, checked."""
    l1, l2, v1, v2 = _eigen(a, b, c)
    assert l1 != l2 and b != 0 and l1 not in (a, c) and l2 not in (a, c)
    assert all(v1) and all(v2) and v1[0] * v2[0] + v1[1] * v2[1] == 0
    det, tr = a * c - b * b, a + c
    right = _harris(a, b, c)
    assert abs(HARRIS_K * det - tr * tr - right) > 1 and abs(det - HARRIS_K * tr - right) > 1


class _Dice:
    """Whole numbers from one seeded stream."""

    def __init__(self, seed: int):
        self.source = np.random.default_rng(seed)

    def __call__(self, low: int, high: int) -> int:
        return int(self.source.integers(low, high + 1))

    def pick(self, items):
        items = list(items)
        return items[self(0, len(items) - 1)]


def _window(dice, pool, key, spread: bool):
    """One of the windows of a tensor. With `spread`, one whose three gradients lie on three
    different lines through the origin, when there is one. Without it (an edge), one whose three
    gradients point to the same side, as across a step of brightness, when there is one."""
    windows = pool[key]
    if spread:
        chosen = [G for G in windows if not any(_parallel(r, s) for r, s in itertools.combinations(G, 2))]
    else:
        chosen = [G for G in windows if all(r[0] * s[0] + r[1] * s[1] > 0 for r, s in itertools.combinations(G, 2))]
        chosen = [G for G in chosen if G[0] != G[1] or G[1] != G[2]] or chosen   # not one gradient three times
    return dice.pick(chosen or windows)


def _unsigned(key):
    return (key[0], abs(key[1]), key[2])


# ---------------------------------------------------------------- 1 and 2: a window of an image

def _image_window(dice, pool, seen, family) -> dict:
    keys = []
    for key in sorted(pool):
        a, b, c = key
        l1, l2, v1, v2 = _eigen(a, b, c)
        if max(a, c) > MAX_DIAGONAL or l2 < 2 or _family(v1) != family or key in EXAMPLES:
            continue
        if ("window", _unsigned(key)) in seen:
            continue
        keys.append(key)
    key = dice.pick(keys)
    seen.add(("window", _unsigned(key)))
    a, b, c = key
    _checks(a, b, c)
    l1, l2, v1, v2 = _eigen(a, b, c)
    G = _window(dice, pool, key, spread=True)
    # of the two signs of an eigenvector, the pages write the one the gradients lean to
    v1, v2 = ([-x for x in v] if sum(r[0] * v[0] + r[1] * v[1] for r in G) < 0 else v for v in (v1, v2))
    return {"G": G, "M": [[a, b], [b, c]], "family": family,
            # for the after pages
            "lam1": l1, "lam2": l2, "v1": v1, "v2": v2}


# ---------------------------------------------------------------- 3: a window of a video

def _video(dice, seen) -> dict:
    while True:
        order = dice.pick(list(itertools.permutations(range(3))))
        signs = [dice.pick((-1, 1)) for _ in range(3)]
        frame = [[signs[k] * u[order[k]] for k in range(3)] for u in THIRDS]
        third = dice.pick([u for u in frame if abs(u[2]) == 2])   # never a last entry of size 1
        rest = [u for u in frame if u is not third]
        if dice(0, 1):
            rest.reverse()
        s1, s2 = dice.pick((-1, 1)), dice.pick((-1, 1))   # a unit eigenvector comes with either sign
        u1, u2 = [s1 * x for x in rest[0]], [s2 * x for x in rest[1]]
        u3 = [x * (1 if third[2] > 0 else -1) for x in third]
        lam3 = dice(1, 5)
        a, b = dice.pick(((2, 1), (3, 1), (3, 2)))
        T = [[(lam3 if i == j else 0) + a * u1[i] * u1[j] + b * u2[i] * u2[j] for j in range(3)] for i in range(3)]
        if sum(T[i][j] == 0 for i in range(3) for j in range(i)) > 1:
            continue
        flow = (Fraction(u3[0], u3[2]), Fraction(u3[1], u3[2]))
        key = tuple(tuple(r) for r in T)
        # no T twice, and a flow with a lam3 only once
        if ("T", key) in seen or ("flow", flow, lam3) in seen:
            continue
        # the rules of the docstring: sizes 2, 2 and 1, the last one 2, and nothing 0
        assert abs(u3[2]) == 2 and 1 in (abs(u3[0]), abs(u3[1])) and all(u3) and lam3 >= 1
        # and what the page says: u1, u2, u3 are eigenvectors of T, each perpendicular to the others
        for u, lam in ((u1, lam3 + 9 * a), (u2, lam3 + 9 * b), (u3, lam3)):
            assert [sum(T[i][j] * u[j] for j in range(3)) for i in range(3)] == [lam * x for x in u]
        assert all(sum(x * y for x, y in zip(u, w)) == 0 for u, w in ((u1, u2), (u1, u3), (u2, u3)))
        seen.update({("T", key), ("flow", flow, lam3)})
        return {"T": T, "u1": u1, "u2": u2,
                # for the after page
                "tl1": lam3 + 9 * a, "tl2": lam3 + 9 * b, "u3": u3, "tl3": lam3}


# ---------------------------------------------------------------- 4: a corner and an edge

def _corner_and_edge(dice, pool, seen, used, taken, first, noisy) -> dict:
    def keys(role, fits):
        """The tensors that fit a role: those no variant has had in it, even with the other sign off
        the diagonal; when there is none left, those used least often (the noisy edges are few)."""
        fresh = [k for k in sorted(pool) if fits(k, *_eigen(*k)) and k not in EXAMPLES and k != taken]
        unused = [k for k in fresh if (role + ", unsigned", _unsigned(k)) not in seen]
        least = min(used.get((role, k), 0) for k in fresh)
        return unused or [k for k in fresh if used.get((role, k), 0) == least]

    def edge(k, l1, l2, v1, v2):
        if not MIN_EDGE <= l1 <= MAX_EDGE:
            return False
        return (l2 == 1 and l1 > 18) if noisy else l2 == 0

    def corner(k, l1, l2, v1, v2):
        # its larger eigenvalue is smaller than the edge's: the larger one alone would pick the edge
        # ... and when the edge has two equal diagonal entries, the corner has not: one of the two
        # tensors at least does not give its eigenvalues away as a + b and a - b
        (ea, _), (_, ec) = out["edge"]["M"]
        return (max(k[0], k[2]) <= MAX_DIAGONAL and l2 >= 4 and l1 <= 3 * l2 and l1 < out["edge"]["lams"][0]
                and (ea != ec or k[0] != k[2]))

    out = {}
    for role, fits in (("edge", edge), ("corner", corner)):
        key = dice.pick(keys(role, fits))
        seen.add((role + ", unsigned", _unsigned(key)))
        used[(role, key)] = used.get((role, key), 0) + 1
        _checks(*key)
        a, b, c = key
        l1, l2, _, _ = _eigen(a, b, c)
        if role == "edge":
            assert _harris(a, b, c) < 0
        else:
            assert _harris(a, b, c) > 0
        for _ in range(40):                      # a tensor that comes twice comes with other gradients
            G = _window(dice, pool, key, spread=(role == "corner"))
            rows = (role, tuple(sorted(map(tuple, G))))
            if rows not in seen:
                break
        seen.add(rows)
        out[role] = {"G": G, "M": [[a, b], [b, c]], "lams": [l1, l2]}
    A, B = (out["corner"], out["edge"]) if first == "corner" else (out["edge"], out["corner"])
    return {"first": first, "edge": "noisy" if noisy else "pure",
            "GA": A["G"], "MA": A["M"], "GB": B["G"], "MB": B["M"],
            # for the after page
            "lamsA": A["lams"], "lamsB": B["lams"]}


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        dice, pool, seen, used, _ALL = _Dice(SEED), _tensors(), set(), {}, []
        for i in range(COUNT):
            one = _image_window(dice, pool, seen, FAMILIES[i])
            taken = (one["M"][0][0], one["M"][0][1], one["M"][1][1])
            _ALL.append({**one, **_video(dice, seen),
                         **_corner_and_edge(dice, pool, seen, used, taken, "corner" if i % 2 == 0 else "edge", i % 5 in NOISY)})
    return _ALL[index]
