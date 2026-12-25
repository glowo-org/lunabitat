"""Variants of nearest-thing-to-an-inverse (F-011).

One variant holds four independent pieces, one per checkpoint. All of them are cameras far away
that give one number for a point: reading = row . point.

Three cameras seen from above (checkpoint 1). `A` (3x2) has one camera per row, entries from
-3..-1, 1..3; `b` are their three readings, whole numbers that no point gives exactly.

    checkpoint 1   A+ = (A^T A)^-1 A^T, and the point A+ b

One camera in space (checkpoint 2). `P` (2x3), entries as above; `pix` is the pixel of the point.

    checkpoint 2   P+ = P^T (P P^T)^-1, and the point P+ pix

Three cameras that look the same way (checkpoint 3). `S` (3x2) has the rows k_i w: one direction
`w` across the lines of sight and three zooms `k`; `r` are the readings, whole numbers.

    sigma = "whole" | "root"   w is (3, 4) turned or mirrored; k is 1, 2, 2 in some order, so the
                               one singular value is 15, or 1, 1, 2 in some order, so it is
                               sqrt(150) = 5 sqrt(6). By the index (ROOT).

    checkpoint 3   S+ = v u^T / sigma, the point S+ r, and the direction that S sends to 0

Two cameras that look almost the same way (checkpoint 4). The 2x2 matrix is given by its factors:
`U5` and `V5` are 5 U and 5 V (whole entries from 3-4-5, so U and V are orthogonal), the singular
values are 5 and 1/10 (SIGMA). `X0` is the true point, s v1 + t v2; `b0` its exact readings; `b4`
the readings as they came, b0 + delta u2: an error of the size |delta| along u2. `A4` is the
matrix itself, to three decimals (exact).

    larger = 1 | 2   the camera with the larger zoom (u1 is (3, 4)/5 or (4, 3)/5), by the index

    checkpoint 4   the point A+ b4, and the same with 1/sigma_2 set to 0

How the numbers stay exact. Checkpoints 1 and 2: whole matrices with det A^T A or
det P P^T of at most MAX_DET, whose pseudo-inverse has denominators of at most MAX_DEN_TALL (1) or
MAX_DEN_PINV (2), and right-hand sides for which the point has denominators of at most
MAX_DEN_POINT. Checkpoint 3: S+ = S^T / (k.k w.w), with k.k w.w = 225 or 150, and k.r is
a multiple of 45 or of 15, so the point is w times a number of fifths or of tenths. Checkpoint 4: 3-4-5 on both
sides, s whole, t a multiple of 1/2 and delta of 1/20: every reading has two decimals and every
answer at most two.

What is rejected, with the wrong answer it keeps out (`_far` asks for a gap of GAP, in the field
the wrong answer is meant to miss):

- wa_transpose_for_pinv (checkpoints 1, 2), wa_sigma_not_inverted (3, 4): A^T b is not A+ b;
- wa_two_cameras_only (1): the readings fit no point, so the crossing of any two lines of sight is
  not the least-squares point; no leftover is 0;
- wa_determinant_left_out (1): det A^T A is not 1 (it is at least 3 for three lines of sight);
- wa_any_solution (2): no entry of P+ pix is 0, and no 2x2 block of P is singular, so whichever
  unknown is set to 0 the answer differs; (3): w has no entry 0, so the least-squares point with
  y = 0 is not the shortest one;
- wa_sigma_left_out (3): sigma is not 1;
- wa_cameras_count_equally (3): the plain mean of the three lines is not the least-squares line;
- wa_direction_across (3): w is not along the lines of sight (it never is);
- wa_factors_not_swapped (4): U S+ V^T b4 is not V S+ U^T b4, in both fields;
- wa_cut_the_large_one (4): the two parts of the answer differ;
- wa_exact_readings (4): the error is not 0, so the answer is not the true point;
- wa_u_not_transposed (4): U is not its own transpose. With u1 = (4, 3) or (3, 4) it is one whenever
  U mirrors, so u2 is always u1 turned a quarter anticlockwise (u2 and v2 are both turned round where
  the draw has it the other way: A, the points and the readings stay the same).

What shapes the data besides:

- 1: the three lines of sight meet pairwise at more than MIN_ANGLE, the columns of A are not at a
  right angle (A^T A is not diagonal), no camera is the example of the overview, (2, 1); the three
  lines form a triangle with sides between MIN_SIDE and MAX_SIDE; the point is not whole (a
  denominator of 3 at least: the figure of the brief shows the triangle, and a whole point inside
  it could be guessed);
- 2: the rows of P are not at a right angle; the point is a mix of both rows (the after page writes
  the mix: neither coefficient is 0); it is between MIN_LEN and MAX_LEN from the origin, and the solution with z = 0 is clearly longer (LONGER) and within MAX_COORD: the after
  page draws both;
- 3: no camera's own line is the least-squares line, two lines are at least MIN_APART apart and all
  are within MAX_OFF of the least-squares line (in units of the scene), which is between MIN_LEN
  and MAX_LEN from the origin; the point is not whole;
- 4: both cameras stand on the same side (u1 has two positive entries); the error moves the point
  further (10 |delta|) than the cut answer is from the true point (|t|).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the cameras of a checkpoint (up to the order of the cameras and
the side a camera reads towards; in checkpoint 3, where there are 24 + 24 sets of cameras, up to
the order alone; in checkpoint 4, where there are 12 matrices for each `larger`, a matrix comes
twice at most, with another point), and no P is the transpose of an A. No A and no P, transposed
or not, is a matrix of another problem's variants (TAKEN_TALL, TAKEN_WIDE: checked against every
linear-algebra problem with variants on 2026-12-25, those of blocks 6 and 7 that were there included; the cameras of checkpoint 3 are multiples of
(3, 4), which no window of damped-and-weighted is). `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225

ENTRIES = (-3, -2, -1, 1, 2, 3)
EXAMPLE_ROW = (2, 1)          # the camera of the overview
MAX_DEN_TALL, MAX_DEN_PINV = 18, 12   # of the pseudo-inverse of checkpoint 1, and of checkpoint 2
MAX_DEN_POINT = 7
MAX_DET = 60                  # of A^T A and of P P^T: the 2x2 inverse stays light by hand
GAP = 0.02                    # two hundred times the form's tolerance
MIN_ANGLE = 25.0              # degrees, between two lines of sight of checkpoint 1
MIN_SIDE, MAX_SIDE = 0.4, 1.8
MIN_LEN, MAX_LEN = 1.2, 4.2
LONGER = 1.25
MAX_COORD = 6
MIN_APART, MAX_OFF = 0.15, 0.55
ROOT = (2, 5)                 # index % 6 of the variants of checkpoint 3 with sigma = sqrt(150)
SIGMA = (Fraction(5), Fraction(1, 10))
WHOLE_W, WHOLE_K = (3, 4), (1, 2, 2)
ROOT_W, ROOT_K = (3, 4), (1, 1, 2)
# cameras that are a matrix of another problem's variants (rows up to order and sign, as `_lines_of`)
TAKEN_TALL = {((1, -3), (1, -1), (1, 1)), ((1, -3), (1, 1), (2, -2)), ((1, -3), (1, 2), (2, -1)),
              ((1, -3), (2, -2), (3, -1)), ((1, 1), (2, -2), (3, -1))}
TAKEN_WIDE = {((1, -2, -1), (2, -1, 1)), ((1, -2, 3), (1, 2, -1)), ((1, 1, -1), (3, 1, 1)), ((1, 1, 1), (1, 3, -1)),
              ((1, 2, -3), (3, 3, -3)), ((1, 2, -1), (2, 1, -1)), ((1, 2, -1), (3, 2, 1)), ((1, 3, -2), (3, 1, -2)),
              ((2, -3, 1), (2, -1, 3))}


class _Dice:
    """Whole numbers from one seeded stream."""

    def __init__(self, seed: int):
        self.source = np.random.default_rng(seed)

    def __call__(self, low: int, high: int) -> int:
        return int(self.source.integers(low, high + 1))

    def pick(self, items):
        items = list(items)
        return items[self(0, len(items) - 1)]

    def shuffled(self, items):
        items = list(items)
        order = [int(k) for k in self.source.permutation(len(items))]
        return [items[k] for k in order]


# ---------------------------------------------------------------- small exact arithmetic

def _T(M):
    return [list(r) for r in zip(*M)]


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(M, v):
    return [sum(m * x for m, x in zip(r, v)) for r in M]


def _inv2(M):
    (a, b), (c, d) = M
    det = a * d - b * c
    return [[Fraction(d, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(a, det)]]


def _pinv_tall(A):
    """(A^T A)^-1 A^T, for independent columns."""
    return _mul(_inv2(_mul(_T(A), A)), _T(A))


def _pinv_wide(P):
    """P^T (P P^T)^-1, for independent rows."""
    return _mul(_T(P), _inv2(_mul(P, _T(P))))


def _den(values) -> int:
    return max(Fraction(v).denominator for v in values)


def _far(u, v) -> bool:
    return max(abs(float(a) - float(b)) for a, b in zip(u, v)) > GAP


def _angle(r, s) -> float:
    """The angle between two lines (not arrows) in degrees, 0 to 90."""
    cross = abs(r[0] * s[1] - r[1] * s[0])
    return math.degrees(math.asin(min(1.0, cross / (math.hypot(*r) * math.hypot(*s)))))


def _lines_of(M):
    """The rows of a matrix up to their order and their signs: what `seen` keeps."""
    def one(r):
        first = next(x for x in r if x)
        return tuple(x if first > 0 else -x for x in r)
    return tuple(sorted(one(r) for r in M))


# ---------------------------------------------------------------- 1: three cameras, seen from above

def _tall_pool():
    pool = []
    for g in itertools.product((0, *ENTRIES), repeat=6):
        A = [list(g[0:2]), list(g[2:4]), list(g[4:6])]
        if g.count(0) > 1 or any(_angle(r, s) < MIN_ANGLE for r, s in itertools.combinations(A, 2)):
            continue
        if any(tuple(r) in (EXAMPLE_ROW, tuple(-x for x in EXAMPLE_ROW)) for r in A):
            continue
        G = _mul(_T(A), A)
        if G[0][1] == 0 or G[0][0] * G[1][1] - G[0][1] ** 2 > MAX_DET:
            continue
        if _den(x for r in _pinv_tall(A) for x in r) > MAX_DEN_TALL:
            continue
        pool.append(A)
    return pool


def _cross2(r, s, br, bs):
    """Where the lines r . X = br and s . X = bs meet."""
    det = r[0] * s[1] - r[1] * s[0]
    return [Fraction(br * s[1] - r[1] * bs, det), Fraction(r[0] * bs - br * s[0], det)]


def _three_cameras(dice, pool, seen) -> dict:
    for A in dice.shuffled(pool):
        if ("tall", _lines_of(A)) in seen or _lines_of(A) in TAKEN_TALL:
            continue
        Ap = _pinv_tall(A)
        G = _mul(_T(A), A)
        assert G[0][0] * G[1][1] - G[0][1] ** 2 >= 3
        fits = []
        for T in itertools.product(range(-3, 4), repeat=2):
            if max(abs(t) for t in T) < 1:
                continue
            for e in itertools.product((-1, 0, 1), repeat=3):
                b = [x + n for x, n in zip(_apply(A, T), e)]
                if not any(e) or max(abs(x) for x in b) > 12:
                    continue
                X = _apply(Ap, b)
                if not 3 <= _den(X) <= MAX_DEN_POINT:
                    continue
                left = [bi - x for bi, x in zip(b, _apply(A, X))]
                if any(x == 0 for x in left):
                    continue
                corners = [_cross2(A[i], A[j], b[i], b[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
                sides = [math.dist([float(x) for x in c], [float(x) for x in d]) for c, d in itertools.combinations(corners, 2)]
                if min(sides) < MIN_SIDE or max(sides) > MAX_SIDE:
                    continue
                if not (_far(_apply(_T(A), b), X) and all(_far(c, X) for c in corners)):
                    continue
                fits.append(b)
        if fits:
            seen.add(("tall", _lines_of(A)))
            return {"A": A, "b": dice.pick(fits)}
    raise RuntimeError("no three cameras left")


# ---------------------------------------------------------------- 2: one camera in space

def _wide_pool():
    pool = []
    for g in itertools.product(ENTRIES, repeat=6):
        P = [list(g[0:3]), list(g[3:6])]
        minors = [P[0][i] * P[1][j] - P[0][j] * P[1][i] for i, j in ((0, 1), (0, 2), (1, 2))]
        if 0 in minors:
            continue
        G = _mul(P, _T(P))
        if G[0][1] == 0 or G[0][0] * G[1][1] - G[0][1] ** 2 > MAX_DET:
            continue
        if _den(x for r in _pinv_wide(P) for x in r) > MAX_DEN_PINV:
            continue
        pool.append(P)
    return pool


def _zero_free(P, pix, free):
    """The solution of P X = pix with the unknown `free` set to 0."""
    keep = [k for k in range(3) if k != free]
    block = [[P[0][keep[0]], P[0][keep[1]]], [P[1][keep[0]], P[1][keep[1]]]]
    two = _apply(_inv2(block), pix)
    out = [Fraction(0)] * 3
    out[keep[0]], out[keep[1]] = two
    return out


def _one_camera(dice, pool, seen) -> dict:
    for P in dice.shuffled(pool):
        if ("wide", _lines_of(P)) in seen or ("tall", _lines_of(_T(P))) in seen or _lines_of(P) in TAKEN_WIDE:
            continue
        Pp = _pinv_wide(P)
        inv = _inv2(_mul(P, _T(P)))
        fits = []
        for pix in itertools.product(range(-9, 10), repeat=2):
            if 0 in pix or 0 in _apply(inv, pix):     # the point is a mix of both rows of P
                continue
            X = _apply(Pp, pix)
            size = math.sqrt(sum(float(x) ** 2 for x in X))
            if any(x == 0 for x in X) or _den(X) > MAX_DEN_POINT or _den(X) == 1 or not MIN_LEN <= size <= MAX_LEN:
                continue
            others = [_zero_free(P, pix, k) for k in range(3)]
            if any(max(abs(x) for x in o) > MAX_COORD for o in others):
                continue
            if math.sqrt(sum(float(x) ** 2 for x in others[2])) < LONGER * size:
                continue
            if not (_far(_apply(_T(P), pix), X) and all(_far(o, X) for o in others)):
                continue
            fits.append(list(pix))
        if fits:
            seen.add(("wide", _lines_of(P)))
            return {"P": P, "pix": dice.pick(fits)}
    raise RuntimeError("no camera left")


# ---------------------------------------------------------------- 3: three cameras that look the same way

def _turned(w):
    """The eight vectors with the sizes of w's entries: turned by right angles and mirrored."""
    a, b = w
    return [(a, b), (b, a), (-a, b), (-b, a), (a, -b), (b, -a), (-a, -b), (-b, -a)]


def _same_way(dice, seen, root: bool) -> dict:
    base_w, base_k = (ROOT_W, ROOT_K) if root else (WHOLE_W, WHOLE_K)
    ww, kk = sum(x * x for x in base_w), sum(x * x for x in base_k)
    step = 15 if root else 45                      # k.r is a multiple of it
    choices = [(w, k) for w in _turned(base_w) for k in sorted(set(itertools.permutations(base_k)))]
    for w, k in dice.shuffled(choices):
        S = [[ki * w[0], ki * w[1]] for ki in k]
        if ("same", w, k) in seen:
            continue
        size = math.sqrt(ww)
        fits = []
        for kr in range(-int(MAX_LEN * size * kk), int(MAX_LEN * size * kk) + 1):
            if kr % step:
                continue
            level = Fraction(kr, kk)                # the least-squares line is w . X = level
            X = [Fraction(kr * x, kk * ww) for x in w]
            if _den(X) == 1 or not MIN_LEN <= abs(float(level)) / size <= MAX_LEN:
                continue
            reach = MAX_OFF * size                  # how far a camera's own line may be from that line
            near = [range(math.ceil(ki * (level - reach)), math.floor(ki * (level + reach)) + 1) for ki in k]
            for r1, r2 in itertools.product(near[0], near[1]):
                rest = kr - k[0] * r1 - k[1] * r2
                if rest % k[2] or rest // k[2] not in near[2]:
                    continue
                r = (r1, r2, rest // k[2])
                own = [Fraction(ri, ki) for ri, ki in zip(r, k)]      # each camera's own line: w . X = own_i
                if any(o == level for o in own) or max(abs(float(o - level)) for o in own) / size > MAX_OFF:
                    continue
                if min(abs(float(a - b)) for a, b in itertools.combinations(own, 2)) / size < MIN_APART:
                    continue
                mean = sum(own) / 3
                if not _far([mean * x / ww for x in w], X):
                    continue
                if not _far(_apply(_T(S), r), X) or not _far([level / w[0], 0], X):
                    continue
                fits.append(list(r))
        if fits:
            seen.add(("same", w, k))
            return {"S": S, "r": dice.pick(fits), "sigma": "root" if root else "whole", "w": list(w), "k": list(k)}
    raise RuntimeError("no cameras that look the same way left")


# ---------------------------------------------------------------- 4: two cameras that look almost the same way

def _quarter(v):
    return (-v[1], v[0])


def _close(dice, seen, larger: int) -> dict:
    s1, s2 = SIGMA
    while True:
        u1 = (4, 3) if larger == 1 else (3, 4)
        side_u, v1, side_v = dice.pick((-1, 1)), dice.pick(_turned((3, 4))), dice.pick((-1, 1))
        u2 = tuple(side_u * x for x in _quarter(u1))
        v2 = tuple(side_v * x for x in _quarter(v1))
        s = dice(1, 3)
        t = dice.pick((-1, 1)) * dice.pick((Fraction(1, 2), Fraction(1)))
        delta = dice.pick((-1, 1)) * (Fraction(3, 20) if abs(t) == 1 else dice.pick((Fraction(1, 10), Fraction(3, 20))))
        U = [[Fraction(u1[i], 5), Fraction(u2[i], 5)] for i in range(2)]
        V = [[Fraction(v1[i], 5), Fraction(v2[i], 5)] for i in range(2)]
        A = _mul(_mul(U, [[s1, 0], [0, s2]]), _T(V))
        X0 = [s * V[i][0] + t * V[i][1] for i in range(2)]
        key = ("close", tuple(tuple(r) for r in A))
        # a matrix comes twice at most (there are twelve for each `larger`), then with another point
        # (key, 1 or 2) counts its draws and (key, s) holds its points: s = 1 or 2 falls on a count and
        # only keeps out more. Two names for them would draw other variants, so they stay as they are.
        if (key, 2) in seen or (key, s) in seen or ("close", s, t, delta, v1) in seen:
            continue
        b0 = _apply(A, X0)
        b = [x + delta * U[i][1] for i, x in enumerate(b0)]
        c = _apply(_T(U), b)                                   # the readings along u1 and u2
        X = [c[0] / s1 * V[i][0] + c[1] / s2 * V[i][1] for i in range(2)]
        cut = [c[0] / s1 * V[i][0] for i in range(2)]
        # the rules of the docstring
        assert 10 * abs(delta) > abs(t) and c[1] != 0
        assert all(Fraction(x * 100).denominator == 1 for x in b + b0 + X + cut + X0)
        assert all(Fraction(x * 1000).denominator == 1 for r in A for x in r)
        cv = _apply(_T(V), b)                                  # the same, with U and V swapped
        swapped = [cv[0] / s1 * U[i][0] + cv[1] / s2 * U[i][1] for i in range(2)]
        swapped_cut = [cv[0] / s1 * U[i][0] for i in range(2)]
        kept = [c[1] / s2 * V[i][1] for i in range(2)]         # the large one cut
        plain = _apply(_T(A), b)                               # sigma not inverted
        plain_cut = [c[0] * s1 * V[i][0] for i in range(2)]
        if not (_far(swapped, X) and _far(swapped_cut, cut) and _far(kept, cut) and _far(plain, X)
                and _far(plain_cut, cut) and _far(X0, X) and _far(cut, X)):
            continue
        if side_u < 0:                                         # U would be its own transpose: see the docstring
            u2, v2 = tuple(-x for x in u2), tuple(-x for x in v2)
        turned = _apply([[Fraction(u1[i], 5), Fraction(u2[i], 5)] for i in range(2)], b)      # U b in place of U^T b
        assert _far([turned[0] / s1 * v1[i] / 5 + turned[1] / s2 * v2[i] / 5 for i in range(2)], X)
        assert _far([turned[0] / s1 * v1[i] / 5 for i in range(2)], cut)
        seen.update({(key, 2 if key in seen else 1), (key, s), key, ("close", s, t, delta, v1)})
        return {"larger": larger, "U5": [[u1[i], u2[i]] for i in range(2)], "V5": [[v1[i], v2[i]] for i in range(2)],
                "A4": [[float(x) for x in r] for r in A], "X0": [float(x) for x in X0],
                "b0": [float(x) for x in b0], "b4": [float(x) for x in b]}


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        dice, seen, _ALL = _Dice(SEED), set(), []
        tall, wide = _tall_pool(), _wide_pool()
        for i in range(COUNT):
            _ALL.append({**_three_cameras(dice, tall, seen), **_one_camera(dice, wide, seen),
                         **_same_way(dice, seen, i % 6 in ROOT), **_close(dice, seen, 1 + i % 2)})
    return _ALL[index]
