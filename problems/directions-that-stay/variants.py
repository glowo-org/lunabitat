"""Variants of directions-that-stay (F-011).

Two independent parts, their keys side by side:

1. the warp of checkpoints 1 to 3: a 2x2 matrix `A` of four whole numbers, none of them zero, with
   two whole eigenvalues, and two arrows `u` and `w`. One of the two arrows is an eigenvector of A
   (`keeps` says which, "u" or "w"; the pages never do before checkpoint 1 is accepted), the other
   is turned. Checkpoint 1 asks for A u, A w and the factor of the arrow that keeps its direction;
   checkpoint 2 for p and q of det(A - lambda I) = lambda^2 + p lambda + q and for both
   eigenvalues; checkpoint 3 for an eigenvector of each.
2. the turn of checkpoint 4: a rotation of space R = `N` / `den` with rational entries. It asks
   for a vector along the axis and for the cosine of the angle.

What varies, besides every number:

- by index % 3, the signs of the two eigenvalues (`signs`): "stretch", both positive, in every
  third variant; "flip", one negative and one positive, in the others (whole matrices without a
  zero and with two positive eigenvalues are few);
- by index % 2, which of the two arrows keeps its direction, u or w;
- by (index // 6) % 2, whether that arrow belongs to the smaller or to the larger eigenvalue;
- by index % 3, the denominator of the rotation: 3, 7 or 9.

The warp. A is not symmetric (its eigenvectors would stand at a right angle, the subject of a
later problem) and has no zero entry (a triangular matrix shows its eigenvalues on the diagonal).
Its eigenvalues are whole, different in size, and neither 0, 1 nor -1; they lie between -5 and 6.
Its eigenvectors have whole entries up to 4, are at least 25 degrees apart, and where they land
stays within 12 units, as does the image of the turned arrow, for the pictures. The rules that keep each wrong answer out are written
next to its name in `_warp` and `_turn`: a wrong field misses by more than `GAP` times the form's
tolerance on every variant.

The turn. R comes from a whole quaternion (a; b, c, d): its axis is (b, c, d), and the cosine of
its angle is (a^2 - b^2 - c^2 - d^2) / (a^2 + b^2 + c^2 + d^2). No entry of R is zero, so the axis
is no coordinate axis; R is not symmetric, so it is no half turn; the angle is no quarter turn.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the matrix A or its pair of eigen-directions;
no pair of eigenvalues comes more than three times; no two share the rotation, or its axis with the same
denominator, and a cosine comes at most three times with one denominator. `rng` is not used.

Fixed examples of the pages, which no variant has: the map E = [[2, 1], [1/2, 3/2]] of the
overview and of the briefs of checkpoints 1 and 2 (its entries are not whole, nor is its eigenvalue
5/2, and no variant has its other one, 1; its eigen-directions (2, 1) and (-1, 1) are kept out as a
pair as well).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. It holds the givens only; what the pages show besides them is worked out in figures.py
(`show`).
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225
TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 500                       # a wrong field misses by more than GAP times that


# ------------------------------------------------------------------ helpers

def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right, gap: int = GAP) -> bool:
    """Whether some entry of `wrong` misses `right` by more than `gap` times the form's tolerance."""
    return any(abs(Fraction(w) - Fraction(r)) > gap * TOLERANCE * (1 + abs(Fraction(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _off_line(wrong, right) -> bool:
    """The same for a field compared up to scale: `wrong` is first scaled to fit `right` as well as
    it can (the form does that), and must still miss it."""
    ww = sum(Fraction(x) ** 2 for x in wrong)
    if ww == 0:
        return True  # the form refuses the zero vector
    c = sum(Fraction(x) * Fraction(y) for x, y in zip(wrong, right)) / ww
    return _apart([c * Fraction(x) for x in wrong], right)


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _T(A):
    return [list(r) for r in zip(*A)]


def _cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _primitive(v):
    """A whole vector without a common factor, its first nonzero entry positive."""
    g = math.gcd(*(int(x) for x in v))
    w = [int(x) // g for x in v]
    lead = next(x for x in w if x)
    return [-x for x in w] if lead < 0 else w


# ------------------------------------------------------------------ part 1: the warp

EXAMPLE_DIRECTIONS = frozenset({(2, 1), (1, -1)})  # of the map E of the overview, as _primitive writes them
ARROWS = [[x, y] for x in range(-4, 5) for y in range(-4, 5) if x and y and math.gcd(x, y) == 1]

_MATRICES: dict = {}


def _matrices(signs: str) -> list:
    """Every (A, l1, l2, v1, v2) a variant of this sign mode may have, in a fixed order: l1 < l2 the
    eigenvalues, v1 and v2 their eigenvectors as _primitive writes them."""
    if signs in _MATRICES:
        return _MATRICES[signs]
    out = _MATRICES[signs] = []
    for a, b, c, d in itertools.product(range(-6, 7), repeat=4):
        # no zero entry (not triangular: wa_diagonal_entries would pass there), not symmetric
        if 0 in (a, b, c, d) or b == c:
            continue
        # wa_lambda_from_every_entry: with lambda taken from all four entries the determinant is
        # (ad - bc) - (a + d - b - c) lambda. Its p must miss -(a + d), and it must have a root
        if b + c == 0 or a + d == b + c:
            continue
        trace, det = a + d, a * d - b * c
        disc = trace * trace - 4 * det
        root = math.isqrt(disc) if disc > 0 else 0
        if disc <= 0 or root * root != disc or (trace + root) % 2:
            continue
        l1, l2 = (trace - root) // 2, (trace + root) // 2
        # two factors of different sizes (wa_trace_sign and wa_roots_negated give -l1 and -l2, which then
        # are other numbers), neither 0 nor 1 nor -1 (wa_factor_inverted gives 1 / lambda), not too large
        if abs(l1) == abs(l2) or min(abs(l1), abs(l2)) < 2 or l1 < -5 or l2 > 6:
            continue
        if (signs == "stretch") != (l1 > 0) or l2 < 0:
            continue
        v1, v2 = _primitive([b, l1 - a]), _primitive([b, l2 - a])
        if max(map(abs, v1 + v2)) > 4 or frozenset({tuple(v1), tuple(v2)}) == EXAMPLE_DIRECTIONS:
            continue
        # the two directions at least 25 degrees apart, and their images on the picture
        if _cross2(v1, v2) ** 2 < 0.18 * (v1[0] ** 2 + v1[1] ** 2) * (v2[0] ** 2 + v2[1] ** 2):
            continue
        if max(map(abs, [l1 * x for x in v1] + [l2 * x for x in v2])) > 12:
            continue
        A = [[a, b], [c, d]]
        ok = True
        for lam, v, other in ((l1, v1, v2), (l2, v2, v1)):
            # checkpoint 3, each field up to scale:
            # wa_row_for_eigenvector: the first row of A - lambda I, which is at a right angle to v
            ok &= _off_line([a - lam, b], v)
            # wa_sign_not_flipped: (b, a - lambda), the term taken across the equals sign as it is
            ok &= _off_line([b, a - lam], v)
            # wa_left_eigenvector: the null space of (A - lambda I)^T, the eigenvector of the transpose
            ok &= _off_line([c, lam - a], v)
            # wa_eigenvectors_swapped: the eigenvector of the other eigenvalue
            ok &= _off_line(other, v)
        if ok:
            out.append((A, l1, l2, v1, v2))
    return out


def _warp(rng, index: int, seen: set) -> dict:
    signs = "stretch" if index % 3 == 0 else "flip"
    keeps = "u" if index % 2 == 0 else "w"
    large = (index // 6) % 2 == 1  # the arrow that keeps its direction belongs to the larger eigenvalue
    candidates = _matrices(signs)
    for pick in rng.permutation(len(candidates)):
        A, l1, l2, v1, v2 = candidates[int(pick)]
        keys = [("A", tuple(_flat(A))), ("directions", frozenset({tuple(v1), tuple(v2)}))]
        if any(k in seen for k in keys) or seen_count(seen, ("factors", l1, l2)) >= 3:
            continue
        lam, kept = (l2, v2) if large else (l1, v1)
        if rng.integers(2):  # either of the two arrows on the line
            kept = [-x for x in kept]
        At = _T(A)
        for turn_pick in rng.permutation(len(ARROWS)):
            turned = ARROWS[int(turn_pick)]
            image = _apply(A, turned)
            # on neither eigen-direction, and clearly turned: 20 degrees at least, either way
            if _cross2(turned, v1) == 0 or _cross2(turned, v2) == 0:
                continue
            size2 = (turned[0] ** 2 + turned[1] ** 2) * (image[0] ** 2 + image[1] ** 2)
            if _cross2(turned, image) ** 2 < 0.12 * size2 or max(map(abs, image)) > 12:
                continue
            # the two arrows of the brief at least 25 degrees apart, and of like size
            if _cross2(turned, kept) ** 2 < 0.18 * (turned[0] ** 2 + turned[1] ** 2) * (kept[0] ** 2 + kept[1] ** 2):
                continue
            if abs(max(map(abs, turned)) - max(map(abs, kept))) > 2:
                continue
            # checkpoint 1.
            # wa_wrong_vector: the turned arrow taken for the one that stays, its factor read from the
            # first entry or from the second
            if not all(_apart([Fraction(image[k], turned[k])], [lam]) for k in (0, 1)):
                continue
            # wa_rows_as_columns: A^T x for A x; it misses both products
            if not (_apart(_apply(At, kept), _apply(A, kept)) and _apart(_apply(At, turned), image)):
                continue
            # wa_factor_inverted: 1 / lambda (no eigenvalue is 1 or -1)
            if not _apart([Fraction(1, lam)], [lam]):
                continue
            break
        else:
            continue
        seen.update(keys)
        seen.add(("factors", l1, l2, seen_count(seen, ("factors", l1, l2))))
        # checkpoint 2: wa_diagonal_entries (q = ad, eigenvalues a and d) and wa_products_added (q = ad + bc)
        # miss because bc is not 0; the other rules are in _matrices
        u, w = (kept, turned) if keeps == "u" else (turned, kept)
        return {"A": A, "u": u, "w": w, "keeps": keeps, "signs": signs}
    raise ValueError(f"no warp left for variant {index}")


def seen_count(seen: set, key: tuple) -> int:
    """How many variants so far have this key (kept as key + (0,), key + (1,), ...)."""
    n = 0
    while key + (n,) in seen:
        n += 1
    return n


# ------------------------------------------------------------------ part 2: a turn of space

DENS = [3, 7, 9]  # of the rotation, by index % 3


def _rotations() -> dict:
    """The rotations of space with entries over 3, 7 or 9, from whole quaternions: {den: [(N, axis,
    cos), ...]} with R = N / den, in a fixed order."""
    found = {d: {} for d in DENS}
    for a, b, c, d in itertools.product(range(-4, 5), repeat=4):
        n = a * a + b * b + c * c + d * d
        if n == 0 or (b, c, d) == (0, 0, 0):
            continue
        N = [[a * a + b * b - c * c - d * d, 2 * (b * c - a * d), 2 * (b * d + a * c)],
             [2 * (b * c + a * d), a * a - b * b + c * c - d * d, 2 * (c * d - a * b)],
             [2 * (b * d - a * c), 2 * (c * d + a * b), a * a - b * b - c * c + d * d]]
        g = math.gcd(n, *(abs(v) for v in _flat(N)))
        den = n // g
        # no zero entry: the axis is no coordinate axis, and no column is one
        if den not in found or 0 in _flat(N):
            continue
        N = [[v // g for v in row] for row in N]
        if N == _T(N):  # a half turn: R - I would have a second eigenvalue, -1, with a whole plane
            continue
        axis = _primitive([b, c, d])
        cos = Fraction(a * a - b * b - c * c - d * d, n)
        trace = Fraction(N[0][0] + N[1][1] + N[2][2], den)
        # an angle that shows in the picture, and no quarter turn (wa_cos_not_halved gives 2 cos)
        if abs(cos) > Fraction(9, 10) or not _apart([trace - 1], [cos]):
            continue
        # wa_cos_trace_over_three (the mean of the diagonal) and wa_cos_trace_over_two (the 1 of the axis
        # forgotten). The mean is off by (1 - cos) / 3, which is small for a small angle: 100 times the
        # tolerance there, and for the next rule, so that small angles stay possible
        if not (_apart([trace / 3], [cos], gap=100) and _apart([trace / 2], [cos])):
            continue
        # wa_cos_top_left: the corner entry, as in a turn of the plane; right only if the axis has no x part.
        # It is cos + (1 - cos) k1^2 for the unit axis k
        if not _apart([Fraction(N[0][0], den)], [cos], gap=100):
            continue
        # wa_first_column_for_axis: where e1 lands; wa_row_for_axis: a row of R - I, at a right angle to the axis
        first_row = [N[0][0] - den, N[0][1], N[0][2]]
        if not (_off_line([N[0][0], N[1][0], N[2][0]], axis) and _off_line(first_row, axis)):
            continue
        found[den][tuple(map(tuple, N))] = (N, axis, cos)
    return {d: [found[d][k] for k in sorted(found[d])] for d in DENS}


ROTATIONS = _rotations()


def _turn(rng, index: int, seen: set) -> dict:
    den = DENS[index % 3]
    candidates = ROTATIONS[den]
    for pick in rng.permutation(len(candidates)):
        N, axis, cos = candidates[int(pick)]
        keys = [("N", tuple(_flat(N))), ("axis", den, tuple(axis))]
        if any(k in seen for k in keys) or seen_count(seen, ("cos", den, cos)) >= 3:
            continue
        seen.update(keys)
        seen.add(("cos", den, cos, seen_count(seen, ("cos", den, cos))))
        return {"N": N, "den": den}
    raise ValueError(f"no rotation left for variant {index}")


# ------------------------------------------------------------------ drawing the thirty together

_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [{**_warp(draw, i, seen), **_turn(draw, i, seen)} for i in range(COUNT)]
    return _ALL[index]
