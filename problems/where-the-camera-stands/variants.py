"""Variants of where-the-camera-stands (F-011).

Four independent parts, under their own keys:

1. `frame` (checkpoint 1): a matrix `M` of the plane in tenths, a rotation that has drifted, whose
   product M^T M is asked; and a rotation of space with entries over `den` (3, 7 or 9), of which the
   page shows the first column `r1` and the second column `r2` with one entry missing (the string
   "?" at the row `hole`). The whole rotation is asked: the missing entry and the third column.
2. `pose` (checkpoint 2): the pose of a camera, one frame = M (other frame) + v, with the rotation
   M = `N` / `den` and a whole `v`, and a direction `d`. In the mode "w2c" the pose turns world
   coordinates into camera coordinates (M is R, v is t, d is a direction in camera coordinates) and
   the fields are the camera's place in the world and the direction in world coordinates. In the
   mode "c2w" it turns camera coordinates into world coordinates (M is Q, v is the camera's place C,
   d is a direction in world coordinates) and the fields are the world's origin and the direction
   in camera coordinates. In both, the answers are -M^T v and M^T d.
3. `pair` (checkpoint 3): two cameras with the poses X1 = R1 X + t1 and X2 = R2 X + t2. One of
   them (`aligned`, 1 or 2) has its axes along the world's: its rotation `S` only moves entries and
   changes signs. The other has the rotation `N` / `den`. `X1` is a point in the coordinates of
   camera 1. Asked: the rotation R2 R1^T from camera 1 to camera 2, and the point in camera 2.
4. `patch` (checkpoint 4): a patch `x` of two rows of two pixels. Asked: its four coordinates in
   the basis of the four Hadamard patterns (each with entries +-1/2), the patch built from the two
   coordinates of largest size alone, and the length of what that leaves out.

What varies, besides every number:

- the denominators: with index % 3, part 1 takes 3, 7, 9 in turn, part 2 the next one and part 3
  the one after, so every attempt meets all three families of rotations;
- part 1: the row of the missing entry, by (index // 3) % 3;
- part 2: the mode, by index % 2;
- part 3: the camera that is aligned, by (index // 2) % 2;
- part 4: the pattern whose coordinate is kept beside the flat one, by index % 3 (left-right,
  top-bottom, checker); its sign and the signs of the two dropped ones are free. The patch built
  from two coordinates has whole pixels or halves.

A part is redrawn until nothing is degenerate, every number a page shows is whole (or a fraction
over `den`, in part 1), and every wrong answer of its checkpoint misses the reference in every field
it gets wrong, by more than `GAP` times the form's tolerance. The rule that rejects each one is
written next to its name below.

The scenes of parts 2 and 3 are also kept plausible, since the pages draw them: in part 2 the
camera is above the ground of the world (z up) and held about upright (its y axis points
downwards, within 53 degrees), the world's
origin is in front of it, and the camera sees along the direction d; in part 3 the point is in
front of both cameras and not close to either, and the cameras stand apart.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the drifted matrix or its product, a rotation within a part, the
sizes of a translation, or a patch up to the order of its pixels. `rng` is not used.

Fixed examples of the pages, which no variant has: the exact rotation of the plane with the
columns (0.8, 0.6) and (-0.6, 0.8) (a variant's M has always drifted), the slanted pair (1, 0),
(0.6, 0.8), the floor plan of checkpoint 2 (a pose of the plane), and the patch 9, 3 / 4, 2 of
checkpoint 4 (kept out below).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. It holds the givens only; what the after pages show is worked out by figures.py's show().
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261218
TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100                       # a wrong field misses by more than GAP times that
DENS = [3, 7, 9]


# ------------------------------------------------------------------ helpers

def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(Fraction(w) - Fraction(r)) > GAP * TOLERANCE * (1 + abs(Fraction(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _T(A):
    return [list(r) for r in zip(*A)]


def _over(A, den):
    return [[Fraction(v, den) for v in row] for row in A]


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _add(u, v):
    return [a + b for a, b in zip(u, v)]


def _sub(u, v):
    return [a - b for a, b in zip(u, v)]


def _neg(u):
    return [-a for a in u]


def _whole(v) -> bool:
    return all(Fraction(x).denominator == 1 for x in _flat(v))


def _ints(v):
    return [int(x) for x in v]


def _rotations() -> dict:
    """The rotations of space with rational entries over 3, 7 or 9, no zero entry and a matrix that
    is not symmetric (a half turn is its own inverse), from whole quaternions: {den: [N, ...]} with
    R = N / den."""
    found = {d: set() for d in DENS}
    for a, b, c, d in itertools.product(range(-3, 4), repeat=4):
        n = a * a + b * b + c * c + d * d
        if n == 0:
            continue
        N = [[a * a + b * b - c * c - d * d, 2 * (b * c - a * d), 2 * (b * d + a * c)],
             [2 * (b * c + a * d), a * a - b * b + c * c - d * d, 2 * (c * d - a * b)],
             [2 * (b * d - a * c), 2 * (c * d + a * b), a * a - b * b - c * c + d * d]]
        g = math.gcd(n, *(abs(v) for v in _flat(N)))
        den = n // g
        if den in found and 0 not in _flat(N) and N != _T(N):
            found[den].add(tuple(tuple(v // g for v in row) for row in N))
    return {d: sorted(found[d]) for d in DENS}


ROTATIONS = _rotations()


def _rotation(rng, den):
    return [list(r) for r in ROTATIONS[den][int(rng.integers(len(ROTATIONS[den])))]]


# ------------------------------------------------------------------ part 1: a frame, tested

def _drifted() -> list:
    """Every matrix of the plane in tenths that a variant may have: a rotation with the entries
    0.6 and 0.8, each entry moved by at most 0.2. As (M, G) in tenths and hundredths."""
    out = []
    for c, s in [(a * x, b * y) for x, y in ((6, 8), (8, 6)) for a in (1, -1) for b in (1, -1)]:
        for dr in itertools.product(range(-2, 3), repeat=4):
            if sum(1 for v in dr if v) < 2:  # two entries at least have moved
                continue
            M = [[c + dr[0], -s + dr[1]], [s + dr[2], c + dr[3]]]
            G = _mul(_T(M), M)  # in hundredths
            # still close to a rotation: lengths between about 0.85 and 1.15, less than 20 degrees off the right angle
            if not (72 <= G[0][0] <= 132 and 72 <= G[1][1] <= 132) or not 4 <= abs(G[0][1]) <= 30:
                continue
            # the two columns have different lengths, and one of them at least is not a unit vector any more
            if G[0][0] == G[1][1]:
                continue
            rows = _mul(M, _T(M))   # wa_rows_not_columns: M M^T, the dot products of the rows
            square = _mul(M, M)     # wa_not_transposed: M M
            # each of them misses G (all three in hundredths here; 3 hundredths is more than GAP allows)
            if not all(any(abs(w - g) >= 3 for w, g in zip(_flat(W), _flat(G))) for W in (rows, square)):
                continue
            out.append((M, G))
    return out


DRIFTED = _drifted()


def _frame(rng, index: int, seen: set) -> dict:
    den = DENS[index % 3]
    hole = (index // 3) % 3
    while True:
        M, G = DRIFTED[int(rng.integers(len(DRIFTED)))]
        N = _rotation(rng, den)
        c1, c2, c3 = _T(N)
        # wa_left_handed: the third column r2 x r1 is the negative of the right one, which has no zero entry
        # wa_hole_sign: the missing entry with the other sign; it is not zero
        # wa_third_not_scaled: the cross product of the numerators over den, which is den times too long
        # (no rotation of ROTATIONS has a zero entry, so the three always miss)
        # wa_r_transposed: R typed with its columns as rows; no rotation of ROTATIONS is symmetric
        if 0 in c2 or 0 in c3:
            continue
        gram = (G[0][0], abs(G[0][1]), G[1][1])
        keys = [("frame M", tuple(_flat(M))), ("frame G", gram), ("frame N", tuple(_flat(N))),
                ("frame columns", (tuple(c1), tuple(c2)))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)
        r2 = list(c2)
        r2[hole] = "?"
        return {"M": [[v / 10 for v in row] for row in M], "den": den, "r1": c1, "r2": r2, "hole": hole}


# ------------------------------------------------------------------ part 2: where is the camera?

BOX = list(itertools.product([v for v in range(-9, 10) if v], repeat=3))
SMALL = list(itertools.product([v for v in range(-5, 6) if v], repeat=3))


def _pose(rng, index: int, seen: set) -> dict:
    mode = "w2c" if index % 2 == 0 else "c2w"
    den = DENS[(index + 1) % 3]
    while True:
        N = _rotation(rng, den)
        M, Mt = _over(N, den), _over(_T(N), den)
        # the rotation from world to camera, whichever of the two the page gives
        R = N if mode == "w2c" else _T(N)
        if 5 * R[1][2] > -3 * den:  # the camera is held about upright: its y axis (down) points downwards in the world
            continue
        key = ("pose N", tuple(_flat(N)))
        if key in seen:
            continue
        found = None
        for pick in rng.permutation(len(BOX))[:1500]:
            v = list(BOX[int(pick)])
            origin = _neg(_apply(Mt, v))
            # whole answers without a zero, and three sizes that can be told apart on both sides
            if not _whole(origin) or 0 in origin or max(map(abs, origin)) > 9:
                continue
            if len(set(map(abs, v))) < 3 or len(set(map(abs, origin))) < 2:
                continue
            if sum(x * x for x in v) < 45:  # the two frames stand apart in the picture
                continue
            centre, t = (origin, v) if mode == "w2c" else (v, origin)
            if centre[2] < 1 or t[2] < 2:  # the camera is above the ground, and the world's origin in front of it
                continue
            # wa_minus_t: -v, as if the axes of the two frames were parallel
            # wa_r_not_transposed: -M v
            # wa_sign_forgotten: M^T v, which misses as soon as the answer is not zero
            if not (_apart(_neg(v), origin) and _apart(_neg(_apply(M, v)), origin)):
                continue
            if ("pose v", tuple(sorted(map(abs, v)))) in seen:
                continue
            found = (v, origin)
            break
        if not found:
            continue
        v, origin = found
        ray = None
        for pick in rng.permutation(len(SMALL)):
            d = list(SMALL[int(pick)])
            turned = _apply(Mt, d)
            if not _whole(turned) or 0 in turned or len(set(map(abs, d))) < 2:
                continue
            in_camera = d if mode == "w2c" else turned
            # the camera sees along it: in front, and not far off to the side
            if in_camera[2] < 1 or max(abs(in_camera[0]), abs(in_camera[1])) > 2 * in_camera[2]:
                continue
            # d is not close to the line between the camera and the world's origin (25 degrees at least, in
            # either sense), nor to the line along which the camera looks (20 degrees): the pictures draw all three
            dd, vv = sum(x * x for x in d), sum(x * x for x in v)
            if sum(a * b for a, b in zip(d, v)) ** 2 > 0.82 * dd * vv or in_camera[2] ** 2 > 0.88 * dd:
                continue
            if sorted(map(abs, d)) == sorted(map(abs, v)):
                continue
            # wa_r_not_transposed: M d;  wa_ray_shifted: M^T (d - v), a direction moved like a point
            # wa_ray_not_turned: d itself
            # wa_ray_reversed: -M^T d, which misses as soon as the answer is not zero (no entry of it is)
            if not all(_apart(w, turned) for w in (_apply(M, d), _apply(Mt, _sub(d, v)), d)):
                continue
            ray = d
            break
        if not ray:
            continue
        seen.update([key, ("pose v", tuple(sorted(map(abs, v))))])
        return {"mode": mode, "N": N, "den": den, "v": v, "d": ray}


# ------------------------------------------------------------------ part 3: two cameras

def _aligned() -> list:
    """The rotations that send every axis onto an axis and are not symmetric: quarter turns about an
    axis and third turns about a diagonal of the cube."""
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            S = [[signs[i] if perm[i] == j else 0 for j in range(3)] for i in range(3)]
            det = sum(a * b for a, b in zip(S[0], _cross(S[1], S[2])))
            if det == 1 and S != _T(S):
                out.append(S)
    return out


ALIGNED = _aligned()


def _pair(rng, index: int, seen: set) -> dict:
    aligned = 1 if (index // 2) % 2 == 0 else 2
    den = DENS[(index + 2) % 3]
    while True:
        N = _rotation(rng, den)
        S = ALIGNED[int(rng.integers(len(ALIGNED)))]
        key = ("pair N", tuple(_flat(N)))
        if key in seen:
            continue
        Rn = _over(N, den)
        R1, R2 = (S, Rn) if aligned == 1 else (Rn, S)
        R12 = _mul(R2, _T(R1))
        # wa_r_not_transposed: R2 R1;  wa_order_swapped: R1^T R2;  wa_other_way: R1 R2^T
        others = [_mul(R2, R1), _mul(_T(R1), R2), _mul(R1, _T(R2))]
        if not all(_apart(W, R12) for W in others):
            continue
        found = None
        for _ in range(4000):
            t1 = list(BOX[int(rng.integers(len(BOX)))])
            t2 = list(BOX[int(rng.integers(len(BOX)))])
            W = rng.integers(-9, 10, size=3).tolist()
            X1, X2 = _add(_apply(R1, W), t1), _add(_apply(R2, W), t2)
            t12 = _sub(t2, _apply(R12, t1))
            # whole numbers on the page and in the answer, the translation from camera 1 to camera 2 included
            if not (_whole(X1) and _whole(X2) and _whole(t12)):
                continue
            X1, X2, t12 = _ints(X1), _ints(X2), _ints(t12)
            if 0 in X1 or 0 in X2 or 0 in W or max(map(abs, X1 + X2)) > 12 or max(map(abs, t12)) > 15:
                continue
            if X1[2] < 2 or X2[2] < 2:  # in front of both cameras
                continue
            # the picture: the point is 6 away from each camera at least, and the cameras 4 from each other
            c1, c2 = _neg(_apply(_T(R1), t1)), _neg(_apply(_T(R2), t2))
            if min(sum(x * x for x in X1), sum(x * x for x in X2)) < 36 or sum((a - b) ** 2 for a, b in zip(c1, c2)) < 16:
                continue
            if len(set(map(abs, t1))) < 2 or len(set(map(abs, t2))) < 2 or sorted(map(abs, t1)) == sorted(map(abs, t2)):
                continue
            wrongs = [_add(_apply(A, _sub(X1, t1)), t2) for A in others[:2]]   # the same two, with their rotation
            wrongs.append(_add(_apply(others[2], _sub(X1, t2)), t1))           # wa_other_way: from camera 2 to camera 1
            wrongs.append(_add(_apply(R12, X1), _sub(t2, t1)))                 # wa_translations_subtracted: t2 - t1
            wrongs.append(_add(_apply(R12, X1), t2))                           # wa_t1_not_removed: R12 X1 + t2
            wrongs.append(_apply(R12, X1))                                     # wa_turned_only: R12 X1
            wrongs.append(_add(_apply(R2, _sub(_apply(_T(R1), X1), t1)), t2))  # wa_translation_not_turned: R2 (R1^T X1 - t1) + t2
            if not all(_apart(w, X2) for w in wrongs):
                continue
            keys = [("pair t", tuple(sorted(map(abs, t1)))), ("pair t", tuple(sorted(map(abs, t2)))),
                    ("pair X", tuple(sorted(map(abs, X1))))]
            if any(k in seen for k in keys):
                continue
            found = (t1, t2, X1, keys)
            break
        if not found:
            continue
        t1, t2, X1, keys = found
        seen.update([key, *keys])
        return {"aligned": aligned, "S": S, "N": N, "den": den, "t1": t1, "t2": t2, "X1": X1}


# ------------------------------------------------------------------ part 4: a patch in another basis

EXAMPLE_PATCH = [9, 3, 4, 2]  # the worked example of checkpoint 4
# the four patterns without their factor 1/2, as (top left, top right, bottom left, bottom right)
PATTERNS = [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]


def _patch(rng, index: int, seen: set) -> dict:
    keep = 1 + index % 3  # the pattern kept beside the flat one: 1 left-right, 2 top-bottom, 3 checker
    while True:
        x = rng.integers(1, 15, size=4).tolist()
        sums = [sum(h * v for h, v in zip(H, x)) for H in PATTERNS]
        if sums[0] % 2:  # whole coordinates
            continue
        c = [s // 2 for s in sums]
        sizes = [abs(v) for v in c]
        # four coordinates of four different sizes, none of them zero; the flat one is the largest
        if 0 in c or len(set(sizes)) < 4 or sizes[0] <= max(sizes[1:]):
            continue
        dropped = [k for k in (1, 2, 3) if k != keep]
        # the kept one is clearly the largest of the three contrasts, and the two dropped ones are small
        if sizes[keep] < max(sizes[k] for k in dropped) + 2 or max(sizes[k] for k in dropped) > 6:
            continue
        if len(set(x)) < 4 or sorted(x) == sorted(EXAMPLE_PATCH):
            continue
        # wa_not_normalised (patterns of +-1): every coordinate doubles;  wa_average_weights (1/4): every one halves
        # wa_patterns_swapped: the coordinates of left-right and top-bottom change places, and differ in size
        # wa_drop_largest: the other two coordinates kept; they differ in size from the right two, so the patch
        # changes, and the length with it
        # wa_error_added, wa_error_not_rooted: the two dropped coordinates are not zero, so the sum of their
        # sizes and the sum of their squares are both larger than the root of that sum
        e2 = sum(c[k] ** 2 for k in dropped)
        if e2 in (c[0] ** 2 + c[keep] ** 2, (sizes[dropped[0]] + sizes[dropped[1]]) ** 2) or e2 < 2:
            continue
        key = ("patch", tuple(sorted(x)))
        signs = ("patch signs", keep, tuple(v > 0 for v in c[1:]))
        if key in seen or (signs in seen and rng.integers(3) > 0):  # signs that were not seen yet, mostly
            continue
        # the third field, the root of e2, takes many values over the variants: none more than three times
        uses = sum(1 for k in seen if k[:2] == ("patch length", e2))
        if uses >= 3:
            continue
        seen.update([key, signs, ("patch length", e2, uses)])
        return {"x": [x[:2], x[2:]]}


# ------------------------------------------------------------------ drawing the thirty together

_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [{"frame": _frame(draw, i, seen), "pose": _pose(draw, i, seen), "pair": _pair(draw, i, seen),
                 "patch": _patch(draw, i, seen)} for i in range(COUNT)]
    return _ALL[index]
