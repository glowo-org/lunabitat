"""Variants of straighten-a-frame (F-011).

Two independent parts, under their own keys:

1. `plane` (checkpoint 1): two vectors `a1`, `a2` of the plane. Asked: Gram-Schmidt's q1, what is
   left of a2 once its part along q1 is taken away (u2), and q2.
2. `space` (checkpoints 2 to 4): two vectors `a1`, `a2` of space, the six numbers of a pose
   network. Checkpoint 2 asks the rotation with the columns q1, q2, q1 x q2. Checkpoint 3 asks the
   triangular factor T with [a1 a2] = [q1 q2] T, and the coordinates T x in the frame q1, q2 of
   the vector b = x[0] a1 + x[1] a2 (`x`). Checkpoint 4 runs the method on a third vector `a3` and
   asks the third column of the factor and Gram-Schmidt's own q3.

How the numbers stay exact. Every pair is A = Q T read backwards: Q has orthonormal columns with
entries over one small denominator (5, 13 or 17 in the plane; 3, 7 or 9 in space) and T is upper
triangular with whole entries and a positive diagonal. The lists below hold every whole pair of the
box whose T is whole; so a1 has a whole length, q1 . a2 is whole, the rest of a2 has a whole length,
and every answer is a whole number or a fraction over that denominator. The third vector is
a3 = r13 q1 + r23 q2 - r33 (q1 x q2) with whole r and r33 >= 2.

What varies, besides every number:

- `plane`: the side of a1 on which a2 lies, by index % 2 (0: counter-clockwise from a1, so q2 is
  q1 turned to the left; 1: clockwise), and the family of a1 by index // 2 (`FAMILIES`): multiples
  of (3, 4) on 18 variants, (5, 12) on 8 and (8, 15) on 4, with the entries in either order and
  with any signs;
- `space`: the denominator of the frame by index % 3 (3, 7, 9).

In checkpoint 4 the third vector lies on the side of the plane of a1, a2 that q1 x q2 points away
from, on EVERY variant: Gram-Schmidt's q3 is then -(q1 x q2), and the three q's are a mirror image
of a rotation. That is the point of the checkpoint, and it is also what the judge needs: on a
variant with a3 on the other side, the cross product is simply right, so the wrong answer
`wa_cross_when_mirrored` would pass there (verify wants every wrong answer to fail on every variant).

No vector of space (a1, a2, b, a3) lies within 18 degrees of a coordinate axis, and no a2 of the
plane within 12 degrees, so that no drawing puts it over an axis; and in the plane the part of a2
along a1 is at least an eighth of a1.

A part is redrawn until nothing is degenerate and every wrong answer of its checkpoints misses the
reference by more than `GAP` times the form's tolerance, in every field it is meant to miss; the
rule for each is written next to its name below. Nothing here reads ref.py or wrong/: the variants
do not move when a wrong answer is added later (verify then says whether a rule is missing).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share a pair of the plane up to a turn or a mirror image (the same
factor up to the sign of t12), a frame of space, a pair of space up to a turn or a mirror image,
or, within a family of frames, a third column up to the signs of its first two numbers. `rng` is
not used.

Fixed examples of the pages, which no variant has: a1 = (2, 0), a2 = (3, 2) in checkpoint 1 (a
variant's a1 is never on an axis, here or in space).
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261219
TOLERANCE = 1e-4   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100          # a wrong field misses by more than GAP times that
# the plane: the hypotenuse of the triple a1 is a multiple of, for each pair of indices (index // 2)
FAMILIES = [5, 13, 5, 17, 5, 5, 13, 5, 5, 13, 5, 17, 5, 13, 5]
DENS = [3, 7, 9]               # space: the denominator of the frame


# ------------------------------------------------------------------ helpers

def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _root(n: int):
    r = math.isqrt(n)
    return r if r * r == n else None


def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(float(w) - float(r)) > GAP * TOLERANCE * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _unit(v):
    n = math.sqrt(_dot(v, v))
    return [x / n for x in v]


def _comb(*terms):
    """c1 v1 + c2 v2 + ... for terms (c, v)."""
    return [sum(c * v[i] for c, v in terms) for i in range(len(terms[0][1]))]


def _less(v, c, q):
    """v - c q."""
    return [a - c * b for a, b in zip(v, q)]


def _cols(*columns):
    """A matrix (a list of rows) from its columns."""
    return [list(r) for r in zip(*columns)]


def _shape(v):
    """A vector up to the signs and the order of its entries."""
    return tuple(sorted(abs(x) for x in v))


AXIS_COS2 = math.cos(math.radians(18)) ** 2


def _off_axes(v) -> bool:
    """Whether v stands at least 18 degrees from every coordinate axis, so that no drawing
    puts it over an axis, or its name beside the axis's."""
    return max(x * x for x in v) <= AXIS_COS2 * _dot(v, v)


# ------------------------------------------------------------------ part 1: in the plane

def _plane_pairs() -> dict:
    """{hypotenuse family: [(a1, a2, t11, t12, t22, turn)]}: every pair of the plane with a1 a
    multiple of a 3-4-5, 5-12-13 or 8-15-17 triple (entries in either order, any signs), a2 with
    entries up to 9 (up to 12 beside the two larger triples), and a whole factor T = [[t11, t12], [0, t22]]; turn is +1 when a2 lies
    counter-clockwise from a1."""
    out = {5: [], 13: [], 17: []}
    firsts = []
    for (s, t, h), ks in (((3, 4, 5), (1, 2, 3)), ((5, 12, 13), (1,)), ((8, 15, 17), (1,))):
        for k in ks:
            for x, y in ((s, t), (t, s)):
                for sx, sy in itertools.product((1, -1), repeat=2):
                    firsts.append(((sx * k * x, sy * k * y), k * h, h))
    for a1, t11, family in firsts:
        reach = 9 if family == 5 else 12  # the larger triples have fewer partners: a wider box for them
        for a2 in itertools.product(range(-reach, reach + 1), repeat=2):
            d, det = _dot(a1, a2), a1[0] * a2[1] - a1[1] * a2[0]
            if d % t11 or det % t11:
                continue
            t12, t22 = d // t11, abs(det) // t11
            # a2 already at a right angle to a1 (t12 = 0): nothing to take away, and the wrong answers
            # that take the wrong thing away would pass. A rest of length 1 (t22 = 1) is already q2:
            # wa_not_normalised would pass in that field. t22 = 0: a2 along a1, no frame at all.
            if t12 == 0 or t22 < 2 or abs(t12) > 9 or t22 > 9:
                continue
            # the part along a1 is not a sliver of a long a1: at least an eighth of its length (so |t12| >= 2
            # beside a1 of length 10, 13 or 15, and >= 3 beside 17), or the after page cannot show it
            if abs(t12) < t11 / 8:
                continue
            # a2 at least 12 degrees off the axes: nearer, its thin ray in the circle pictures runs over the
            # axis and its name. (18 degrees, as in space, leaves the 8-15-17 family two triangles of the four
            # it needs.)
            if max(x * x for x in a2) > math.cos(math.radians(12)) ** 2 * _dot(a2, a2):
                continue
            # the two arrows stand well apart: at least about 25 degrees, at most about 155
            if t22 * t22 < 0.18 * _dot(a2, a2):
                continue
            out[family].append((list(a1), list(a2), t11, t12, t22, 1 if det > 0 else -1))
    return out


PLANE = _plane_pairs()


def _plane_wrongs(a1, a2, t11, t12, t22, turn) -> bool:
    """Whether every wrong answer of checkpoint 1 misses, in the fields named."""
    q1 = [x / t11 for x in a1]
    u2 = _less(a2, t12, q1)
    q2 = [x / t22 for x in u2]
    checks = []
    # wa_projection_not_divided: takes (a1 . a2) a1 away from a2; misses u2 and q2
    w = _less(a2, _dot(a1, a2), a1)
    checks += [(w, u2), (_unit(w), q2)]
    # wa_divided_once: takes (a1 . a2 / ||a1||) a1 away, ||a1|| times too much; misses u2 and q2
    w = _less(a2, _dot(a1, a2) / t11, a1)
    checks += [(w, u2), (_unit(w), q2)]
    # wa_onto_a2: takes from a1 its part along a2 (the two vectors change roles); misses u2 and q2
    w = _less(a1, _dot(a1, a2) / _dot(a2, a2), a2)
    checks += [(w, u2), (_unit(w), q2)]
    # wa_starts_from_a2: Gram-Schmidt in the other order; misses all three fields
    f1 = _unit(a2)
    w = _less(a1, _dot(f1, a1), f1)
    checks += [(f1, q1), (w, u2), (_unit(w), q2)]
    # wa_not_normalised: q1 = a1 and q2 = u2; misses q1 (t11 >= 5) and q2 (t22 >= 2)
    checks += [(a1, q1), (u2, q2)]
    # wa_second_not_normalised: q2 = u2; misses q2, the check (u2, q2) of wa_not_normalised above
    # wa_part_along: the part of a2 along q1 in place of what is left; misses u2 and q2
    w = [t12 * x for x in q1]
    checks += [(w, u2), (_unit(w), q2)]
    # wa_subtracted_backwards: (q1 . a2) q1 - a2, which is -u2; misses u2 and q2
    checks += [([-x for x in u2], u2), ([-x for x in q2], q2)]
    return all(_apart(w, r) for w, r in checks)


def _plane(rng, index: int, seen: set) -> dict:
    turn = 1 if index % 2 == 0 else -1
    pool = PLANE[FAMILIES[(index // 2) % len(FAMILIES)]]
    while True:
        a1, a2, t11, t12, t22, s = pool[int(rng.integers(len(pool)))]
        if s != turn or not _plane_wrongs(a1, a2, t11, t12, t22, s):
            continue
        # no triangle twice: two pairs with the same factor, up to the sign of t12, are one pair turned or mirrored
        key = ("plane T", t11, abs(t12), t22)
        if key in seen:
            continue
        seen.add(key)
        return {"a1": a1, "a2": a2}


# ------------------------------------------------------------------ part 2: the six numbers, and a third vector

def _space_pairs() -> dict:
    """{den: [(a1, a2, t11, t12, t22, N)]}: every pair of space with entries up to 9, a1 off the
    coordinate planes, a whole factor T, and a frame q1, q2, q1 x q2 = columns of N / den with N whole."""
    out = {d: [] for d in DENS}
    box = range(-9, 10)
    for a1 in itertools.product(range(-8, 9), repeat=3):
        t11 = _root(_dot(a1, a1))
        if not t11 or 0 in a1:
            continue
        den = t11 // math.gcd(t11, *map(abs, a1))
        if den not in out:
            continue
        for a2 in itertools.product(box, repeat=3):
            d = _dot(a1, a2)
            c = _cross(a1, a2)
            k = _root(_dot(c, c))
            if d == 0 or d % t11 or not k or k % t11:
                continue
            t12, t22 = d // t11, k // t11
            # as in the plane: t12 = 0 leaves nothing to take away, and a rest of length 1 is q2 already
            if t22 < 2 or t22 > 8 or abs(t12) > 9 or sum(1 for v in a2 if v == 0) > 1:
                continue
            if not (_off_axes(a1) and _off_axes(a2)):
                continue
            if len({t11, abs(t12), t22}) < 3:  # three numbers of three sizes: none of T's entries can be taken for another
                continue
            if t22 * t22 < 0.18 * _dot(a2, a2):  # at least about 25 degrees apart
                continue
            n1 = [Fraction(den * x, t11) for x in a1]
            n2 = [Fraction(den * (t11 * x - t12 * y), t11 * t22) for x, y in zip(a2, a1)]
            n3 = [v / den for v in _cross(n1, n2)]
            if any(v.denominator != 1 or v == 0 for v in n1 + n2 + n3):  # whole numerators, no zero entry
                continue
            N = _cols([int(v) for v in n1], [int(v) for v in n2], [int(v) for v in n3])
            out[den].append((list(a1), list(a2), t11, t12, t22, N))
    return out


SPACE = _space_pairs()


def _frame_wrongs(a1, a2, t11, t12, t22, N, den) -> bool:
    """Whether every wrong answer of checkpoint 2 misses the rotation R."""
    q1, q2, q3 = ([row[j] / den for row in N] for j in range(3))
    R = _cols(q1, q2, q3)
    u2 = _less(a2, t12, q1)

    def frame(first, second):
        return _cols(first, second, _cross(first, second))

    wrongs = [
        frame(q1, _unit(_less(a2, _dot(a1, a2), a1))),                      # wa_projection_not_divided
        frame(q1, _unit(_less(a2, _dot(a1, a2) / t11, a1))),                # wa_divided_once
        frame(q1, _unit(_less(a1, _dot(a1, a2) / _dot(a2, a2), a2))),       # wa_onto_a2
        frame(_unit(a2), _unit(_less(a1, _dot(a1, a2) / _dot(a2, a2), a2))),  # wa_starts_from_a2
        frame(q1, _unit(a2)),                                               # wa_second_not_bent: a2 only made a unit vector
        frame(a1, u2),                                                      # wa_not_normalised
        _cols(q1, q2, _cross(q2, q1)),                                      # wa_left_handed
        _cols(q1, q2, _cross(a1, a2)),                                      # wa_third_not_normalised: a1 x a2 as it is
        [list(r) for r in zip(*R)],                                         # wa_rows_not_columns: the q's as rows
        _cols(q1, q2, [q3[0], -q3[1], q3[2]]),                              # wa_cross_middle_sign: its middle entry with the wrong sign
        _cols(q1, [-v for v in q2], [-v for v in q3]),                      # wa_subtracted_backwards: u2 = (q1 . a2) q1 - a2
    ]
    return all(_apart(W, R) for W in wrongs)


def _factor_wrongs(a1, a2, t11, t12, t22, x) -> bool:
    """Whether every wrong answer of checkpoint 3 misses, in the fields named."""
    T = [[t11, t12], [0, t22]]
    y = [t11 * x[0] + t12 * x[1], t22 * x[1]]
    inv = [[1 / t11, -t12 / (t11 * t22)], [0, 1 / t22]]

    def times(M, v):
        return [_dot(r, v) for r in M]

    checks = []
    for W in (
        [[t11, 0], [t12, t22]],                           # wa_factor_transposed
        [[t11, t11 * t12], [0, t22]],                     # wa_r12_from_a1: a1 . a2 in place of q1 . a2
        [[t11, t12 / t11], [0, t22]],                     # wa_coefficient: a1 . a2 / a1 . a1, the number that multiplies a1
        [[t11, t12], [0, math.sqrt(_dot(a2, a2))]],       # wa_length_of_a2: ||a2|| in place of the rest's length
        [[t11 * t11, t11 * t12], [0, t22 * t22]],         # wa_lengths_squared: a1 . a1, a1 . a2, u2 . u2
        inv,                                              # wa_other_direction: the matrix with Q = A T
    ):
        checks += [(W, T), (times(W, x), y)]              # each uses its own T for y, and misses both fields
    # with the right T: wa_recipe_unchanged (y = x), wa_dots_with_a (y = A^T b = T^T T x),
    # wa_coordinates_inverse (y = T^-1 x); each misses y
    checks += [(x, y), (times([[t11, 0], [t12, t22]], y), y), (times(inv, x), y)]
    return all(_apart(w, r) for w, r in checks)


def _third_wrongs(a1, a2, a3, t11, t12, t22, N, den, r) -> bool:
    """Whether every wrong answer of checkpoint 4 misses, in the fields named."""
    q1, q2, c = ([row[j] / den for row in N] for j in range(3))   # c = q1 x q2
    col = list(r)
    q3 = [-v for v in c]
    u3 = [r[2] * v for v in q3]
    checks = []
    # wa_cross_when_mirrored: q3 = q1 x q2 and its number (q1 x q2) . a3 = -r33; misses both
    checks += [(c, q3), ([r[0], r[1], -r[2]], col)]
    # wa_projection_not_divided: dot products with a1 and a2, and (a1 . a3) a1 + (a2 . a3) a2 taken away
    d1, d2 = _dot(a1, a3), _dot(a2, a3)
    w = _less(_less(a3, d1, a1), d2, a2)
    checks += [([d1, d2, math.sqrt(_dot(w, w))], col), (_unit(w), q3)]
    # wa_onto_a2: the second part taken along a2 itself, not along q2 (a2 is not at a right angle to q1)
    f2 = _unit(a2)
    w = _less(_less(a3, r[0], q1), _dot(f2, a3), f2)
    checks += [([r[0], _dot(f2, a3), math.sqrt(_dot(w, w))], col), (_unit(w), q3)]
    # wa_one_part_only: only the part along q2 taken away; misses both (r13 is not 0)
    w = _less(a3, r[1], q2)
    checks += [([r[0], r[1], math.sqrt(_dot(w, w))], col), (_unit(w), q3)]
    # wa_only_along_q1: only the part along q1 taken away, as move 2 did; misses both (r23 is not 0)
    w = _less(a3, r[0], q1)
    checks += [([r[0], r[1], math.sqrt(_dot(w, w))], col), (_unit(w), q3)]
    # wa_length_of_a3: ||a3|| in place of the rest's length; misses col
    checks.append(([r[0], r[1], math.sqrt(_dot(a3, a3))], col))
    # wa_rest_for_column: the rest u3 typed as the column; misses col
    checks.append((u3, col))
    # wa_third_row: the third row of the factor, (0, 0, r33); misses col
    checks.append(([0, 0, r[2]], col))
    # wa_not_normalised: q3 = u3; misses q3 (r33 >= 2)
    checks.append((u3, q3))
    # wa_third_not_bent: q3 = a3 / ||a3||, a3 only made a unit vector; misses q3 (r13, r23 are not 0)
    checks.append((_unit(a3), q3))
    return all(_apart(w, x) for w, x in checks)


RECIPES = [(x1, x2) for x1 in (-3, -2, -1, 1, 2, 3) for x2 in (-3, -2, -1, 1, 2, 3) if (abs(x1), abs(x2)) != (1, 1)]
THIRDS = [(r1, r2, r3) for r1 in range(-8, 9) for r2 in range(-8, 9) for r3 in range(2, 8) if r1 and r2]


def _space(rng, index: int, seen: set) -> dict:
    den = DENS[index % 3]
    pool = SPACE[den]
    while True:
        a1, a2, t11, t12, t22, N = pool[int(rng.integers(len(pool)))]
        # no frame twice, and no triangle twice (the same factor up to the sign of t12)
        keys = [("frame", tuple(_flat(N))), ("space T", t11, abs(t12), t22)]
        if any(k in seen for k in keys) or not _frame_wrongs(a1, a2, t11, t12, t22, N, den):
            continue
        # checkpoint 3: b = x1 a1 + x2 a2, a whole vector off the coordinate planes with entries up to 12
        recipe = None
        for pick in rng.permutation(len(RECIPES)):
            x = list(RECIPES[int(pick)])
            b = _comb((x[0], a1), (x[1], a2))
            y = [t11 * x[0] + t12 * x[1], t22 * x[1]]
            if 0 in b or max(map(abs, b)) > 12 or not _off_axes(b) or 0 in y or abs(y[0]) == abs(y[1]):
                continue
            if ("recipe", tuple(x)) in seen and rng.integers(4) > 0:  # other recipes first, mostly
                continue
            if _factor_wrongs(a1, a2, t11, t12, t22, x):
                recipe = x
                break
        if recipe is None:
            continue
        # checkpoint 4: a3 = r13 q1 + r23 q2 - r33 (q1 x q2), whole, on the far side of the plane
        third = None
        n1, n2, n3 = ([row[j] for row in N] for j in range(3))
        for pick in rng.permutation(len(THIRDS)):
            r = THIRDS[int(pick)]
            top = _comb((r[0], n1), (r[1], n2), (-r[2], n3))
            if any(v % den for v in top):
                continue
            a3 = [v // den for v in top]
            if sum(1 for v in a3 if v == 0) > 1 or max(map(abs, a3)) > 12 or not _off_axes(a3):
                continue
            # a3 stands clear of the plane of a1 and a2 (at least about 20 degrees), and is not straight above it
            if r[2] * r[2] < 0.12 * _dot(a3, a3) or r[2] * r[2] > 0.8 * _dot(a3, a3):
                continue
            # three numbers of three sizes: none can be taken for another, and the column is not (k, k, k)
            if len({abs(r[0]), abs(r[1]), r[2]}) < 3:
                continue
            # no third column twice within a family of frames, up to the signs of its first two numbers
            if _shape(a3) in (_shape(a1), _shape(a2)) or ("third", den, abs(r[0]), abs(r[1]), r[2]) in seen:
                continue
            if _third_wrongs(a1, a2, a3, t11, t12, t22, N, den, r):
                third = (a3, r)
                break
        if third is None:
            continue
        a3, r = third
        seen.update(keys + [("recipe", tuple(recipe)), ("third", den, abs(r[0]), abs(r[1]), r[2])])
        return {"a1": a1, "a2": a2, "x": recipe, "a3": a3}


# ------------------------------------------------------------------ drawing the thirty together

_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [{"plane": _plane(draw, i, seen), "space": _space(draw, i, seen)} for i in range(COUNT)]
    return _ALL[index]
