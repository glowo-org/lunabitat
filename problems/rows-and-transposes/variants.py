"""Variants of rows-and-transposes (F-011).

Four independent parts, one per checkpoint, all in small integers:

1. a 2x2 matrix `M` and three points of the plane in the rows of `P` (3x2): the learner sends every
   point through M and writes the table of the results, which is P M^T;
2. the transposes `At` and `Bt` of two 2x2 matrices A and B: the learner finds (AB)^T = B^T A^T;
3. a 3x3 matrix `F` and two image points `x1` = (u, v, 1) and `x2` = (u', v', 1): the learner
   computes s = x2^T F x1, then the vector l = F^T x2 with x2^T F y = l . y for every y (x2 kept,
   the other point free). The other reading, x1 kept and l' = F x1, needs no transpose and is the
   intermediate of s, so it is never asked (review, 2026-12-14);
4. a table `D` with three rows and two columns: the learner computes D^T D (2x2).

Each part is redrawn until nothing is degenerate and every wrong answer of its checkpoint differs
from the reference in the field it gets wrong; the rule that rejects each one is written next to
its name below. Every answer is an integer, so a wrong field misses by at least 1, far outside the
form's tolerance.

No matrix is symmetric, nor symmetric up to the signs of its entries (a transpose would change
too little), and the two matrices of part 2 never commute.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance: no two 2x2 matrices of parts 1 and 2 (90 in all), no two point tables, no two F and no
two D hold the same entries up to their order and an overall sign, and no answer comes back
(`_fresh`). `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. The keys under "for the after pages" hold answers: the briefs never show them, and ref.py
computes from the givens.
"""

import itertools

import numpy as np

COUNT = 30
SEED = 20261214
EXAMPLE = ([[1, 2], [0, -1]], [[3, 1], [2, 4]])  # the worked product of checkpoint 1's brief


def _key(*arrays) -> tuple:
    """The entries of some matrices up to their order and an overall sign."""
    flat = sorted(int(v) for a in arrays for v in np.ravel(a))
    return min(tuple(flat), tuple(sorted(-v for v in flat)))


def _fresh(seen: set, kind: str, *keys) -> bool:
    """True when none of the keys was used by an earlier variant (or twice here)."""
    tagged = [(kind, k) for k in keys]
    return len(set(tagged)) == len(tagged) and not any(t in seen for t in tagged)


def _take(seen: set, kind: str, *keys) -> None:
    seen.update((kind, k) for k in keys)


def _square(rng, low: int, high: int, zeros: int) -> np.ndarray:
    """A 2x2 integer matrix with at most `zeros` zero entries, invertible, whose two off-diagonal
    entries differ in size: it is not symmetric, and not its own transpose up to signs either."""
    while True:
        m = rng.integers(low, high + 1, size=(2, 2))
        if (m == 0).sum() > zeros or abs(m[0, 1]) == abs(m[1, 0]):
            continue
        if m[0, 0] * m[1, 1] == m[0, 1] * m[1, 0]:
            continue
        return m


def _n(v) -> str:
    """A number as a factor of a written product: negative ones in brackets."""
    return f"({int(v)})" if v < 0 else str(int(v))


def _dot(a, b) -> str:
    """LaTeX of a dot product written out, as in `2 \\cdot 3 + (-1) \\cdot 4`."""
    return " + ".join(f"{_n(x)} \\cdot {_n(y)}" for x, y in zip(a, b))


def _row(v) -> str:
    return "(" + ", ".join(str(int(t)) for t in v) + ")"


# ---------------------------------------------------------------- 1: a table of points

def _table(rng, seen) -> dict:
    while True:
        M = _square(rng, -4, 5, zeros=0)
        P = rng.integers(-4, 7, size=(3, 2))
        # no point on an axis or on a diagonal, and no two on one line through the origin
        if 0 in P or (abs(P[:, 0]) == abs(P[:, 1])).any():
            continue
        if any(P[a, 0] * P[b, 1] == P[a, 1] * P[b, 0] for a, b in itertools.combinations(range(3), 2)):
            continue
        Q, PM = P @ M.T, P @ M
        if abs(Q).max() > 25 or abs(PM).max() > 25:
            continue
        # wa_table_times_matrix (P M for P M^T): no entry of the table survives the slip. (It follows
        # from the rules above: row i of P M^T - P M is (m12 - m21) (y_i, -x_i). Checked all the same.)
        if (Q == PM).any():
            continue
        if M.tolist() in EXAMPLE or not _fresh(seen, "square", _key(M)) or not _fresh(seen, "points", _key(P)):
            continue
        _take(seen, "square", _key(M))
        _take(seen, "points", _key(P))
        p1 = P[0].tolist()
        return {"M": M.tolist(), "P": P.tolist(),
                # for the after pages
                "Q": Q.tolist(), "Mt": M.T.tolist(), "PM": PM.tolist(),
                "first_point": p1, "first_image": Q[0].tolist(), "first_slip": PM[0].tolist(),
                "first_by_rows": [_dot(M[0], p1), _dot(M[1], p1)],
                "first_by_columns": [_dot(p1, M[:, 0]), _dot(p1, M[:, 1])]}


# ---------------------------------------------------------------- 2: two transposes

def _pair(rng, seen) -> dict:
    while True:
        At, Bt = _square(rng, -4, 4, zeros=1), _square(rng, -4, 4, zeros=1)
        C, swapped = Bt @ At, At @ Bt          # (AB)^T and (BA)^T
        if abs(C).max() > 30 or abs(swapped).max() > 30:
            continue
        if (C != swapped).sum() < 3:           # wa_same_order (A^T B^T): the pair does not commute
            continue
        if C[0, 1] == C[1, 0]:                 # wa_not_transposed_back (AB): (AB)^T is not symmetric
            continue
        if (C == swapped.T).all():             # BA, the fourth matrix one can arrive at, is not the answer either
            continue
        if At.tolist() in EXAMPLE or Bt.tolist() in EXAMPLE:
            continue
        if not _fresh(seen, "square", _key(At), _key(Bt)) or not _fresh(seen, "product", _key(C)):
            continue
        _take(seen, "square", _key(At), _key(Bt))
        _take(seen, "product", _key(C))
        return {"At": At.tolist(), "Bt": Bt.tolist(),
                # for the after pages
                "C": C.tolist(), "C_swapped": swapped.tolist(),
                "A": At.T.tolist(), "B": Bt.T.tolist(), "AB": C.T.tolist()}


# ---------------------------------------------------------------- 3: two points and a matrix

def _form(rng, seen) -> dict:
    while True:
        F = rng.integers(-3, 4, size=(3, 3))
        # at most two zeros, never two in one row or column
        if (F == 0).sum() > 2 or ((F == 0).sum(axis=0) > 1).any() or ((F == 0).sum(axis=1) > 1).any():
            continue
        # no row or column made of one number three times
        if any(len(set(line)) == 1 for line in [*F.tolist(), *F.T.tolist()]):
            continue
        # not symmetric in any pair of entries, and not symmetric up to signs
        if any(abs(F[i, j]) == abs(F[j, i]) for i, j in itertools.combinations(range(3), 2)):
            continue
        uv = rng.integers(-3, 5, size=4)
        if 0 in uv or abs(uv[0]) == abs(uv[1]) or abs(uv[2]) == abs(uv[3]):
            continue
        if sorted(abs(uv[:2]).tolist()) == sorted(abs(uv[2:]).tolist()):  # two points that are not mirror images
            continue
        x1, x2 = np.array([*uv[:2], 1]), np.array([*uv[2:], 1])
        line1, line2 = F.T @ x2, F @ x1        # F^T x' and F x: the two right readings
        slip1, slip2 = F @ x2, F.T @ x1        # the same two without, or with, the transpose they need
        # wa_untransposed (F x' for F^T x'; F^T x for F x), wa_other_point (F x for F^T x' and back),
        # and whatever else mixes the four vectors up: any two of them differ in at least two entries
        if any((a != b).sum() < 2 for a, b in itertools.combinations([line1, line2, slip1, slip2], 2)):
            continue
        if max(abs(line1).max(), abs(line2).max(), abs(slip1).max(), abs(slip2).max()) > 16:
            continue
        if not line1[:2].any() or not line2[:2].any():  # each is a line a x + b y + c = 0 of an image
            continue
        s, t = int(x2 @ line2), int(x1 @ slip1)  # x'^T F x, and x^T F x' (the points swapped)
        if not 2 <= abs(s) <= 30 or abs(t) > 30:
            continue
        if abs(s) == abs(t):                   # wa_points_swapped; it also keeps `l . x = s` a real check
            continue
        answer = line1
        if not _fresh(seen, "F", _key(F)) or not _fresh(seen, "form", (s, *answer.tolist())):
            continue
        _take(seen, "F", _key(F))
        _take(seen, "form", (s, *answer.tolist()))
        slip = slip1
        return {"F": F.tolist(), "x1": x1.tolist(), "x2": x2.tolist(),
                # for the after pages
                "s": s, "t": t, "Ft": F.T.tolist(), "line1": line1.tolist(), "line2": line2.tolist(),
                "slip": slip.tolist(),
                "s_by_line1": _dot(line1, x1), "s_by_line2": _dot(x2, line2),
                "t_by_slip": _dot(slip, x1)}


# ---------------------------------------------------------------- 4: a table and its transpose

def _tall(rng, seen) -> dict:
    while True:
        D = rng.integers(-3, 5, size=(3, 2))
        if (D == 0).sum() > 1:
            continue
        # three different samples: no two rows on one line through the origin (so no zero row)
        if any(D[a, 0] * D[b, 1] == D[a, 1] * D[b, 0] for a, b in itertools.combinations(range(3), 2)):
            continue
        G = D.T @ D
        # the two columns are neither perpendicular nor of one length, so every entry of D^T D says something
        if G[0, 1] == 0 or G[0, 0] == G[1, 1] or G.max() > 45:
            continue
        # wa_rows_with_rows (D D^T) needs no rule: it has three rows and three columns, never the shape of D^T D
        u = rng.integers(-2, 4, size=2)
        if 0 in u or abs(u[0]) == abs(u[1]):
            continue
        Du = D @ u
        if abs(Du).max() > 9 or not Du.all():
            continue
        gram = (min(G[0, 0], G[1, 1]), max(G[0, 0], G[1, 1]), abs(G[0, 1]))
        if not _fresh(seen, "D", _key(D)) or not _fresh(seen, "gram", tuple(int(v) for v in gram)):
            continue
        _take(seen, "D", _key(D))
        _take(seen, "gram", tuple(int(v) for v in gram))
        Gu = G @ u
        return {"D": D.tolist(),
                # for the after pages
                "G": G.tolist(), "DDt": (D @ D.T).tolist(), "Dt": D.T.tolist(),
                "d1": D[:, 0].tolist(), "d2": D[:, 1].tolist(),
                "u": u.tolist(), "Du": Du.tolist(), "Gu": Gu.tolist(), "norm2": int(Du @ Du),
                "norm2_by_Du": " + ".join(f"{_n(v)}^2" for v in Du), "norm2_by_G": _dot(u, Gu)}


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, seen, _ALL = np.random.default_rng(SEED), set(), []
        for i in range(COUNT):
            _ALL.append({**_table(draw, seen), **_pair(draw, seen), **_form(draw, seen), **_tall(draw, seen)})
    return _ALL[index]
