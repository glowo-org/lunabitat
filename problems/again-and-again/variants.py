"""Variants of again-and-again (F-011).

Four independent parts, under their own keys. A fraction is given as [numerator, denominator].

1. `track` (checkpoint 1): a tracker that coasts. The state (position, velocity) goes through
   F = [[1, 1], [0, d]] every frame. The checkpoint gives the start `x0` and the number of frames
   `n`, and asks for the coordinates of x0 in the basis of the eigenvectors of F (first entry 1, the
   one of the larger eigenvalue first), for F^n x0, and for the state at rest, the limit of F^n x0.
2. `steer` (checkpoint 2): a camera that steers back towards its object. The state (offset,
   velocity) goes through S = [[1, 1], [-k, d]] every frame; the checkpoint asks for S^n.
3. `blur` (checkpoint 3): the kernel (a, 1 - 2a, a) on a ring of three pixels `x`, applied `k`
   times. The checkpoint asks for the pixels after k passes and for the factor that their
   differences from the mean have been multiplied by.
4. `power` (checkpoint 4): a filter on two pixels, the matrix `M` (symmetric, whole numbers), and a
   start `x0`. The checkpoint asks for M^3 x0, up to scale, and for its Rayleigh quotient.

What varies, besides every number:

- part 1, by index % 5, the fading factor d: 1/2, 1/3, 2/3, 3/4 or 2/5; every third variant has an
  object that moves to the left (a negative velocity); n is 4, 5 or 6;
- part 2: the two eigenvalues of S, both between 0 and 1 (k = (1 - l1)(1 - l2), d = l1 + l2 - 1 > 0),
  and n from 5 to 8. S^n depends on the eigenvalues and n only, so no two variants share them;
- part 3, by index % 5, the weight a: 1/4, 1/5 and 1/6 give a positive second eigenvalue 1 - 3a
  (the detail fades), 2/5 and 1/2 a negative one (the detail also changes its sign with every
  pass; k is odd there, so that the sign shows in the answer). Never 1/3, which makes the image
  flat in one pass;
- part 4, by index % 2, the sign of the second eigenvalue of M: positive (the vectors close in on
  the eigenvector from one side) or negative (they jump from one side of it to the other).

A part is redrawn until the hand work stays small, nothing is degenerate, and every wrong answer
of its checkpoints misses the reference, by more than `GAP` times the form's tolerance, in every
field it gets wrong. Answers here are powers of fractions, so every power that an answer needs is
also at least `SEEN_FROM` times 1/10000. That is measured against 1/10000 alone: the form's
tolerance grows with the entry, so in a large position the fading part may be only a few tolerances.
There the velocity, which is small, tells right from wrong. The rule that rejects each wrong answer
is written next to its name below.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the pair (d, start) of part 1, the pair (eigenvalues, n) of part 2,
the pixels of part 3, or the Rayleigh quotient of part 4. `rng` is not used.

Fixed examples of the pages, which no variant has: the map of the overview (eigenvalues 5/4 and
5/8), the expressions `5*(3/7)^4` and `5*(3/7)^6 + 2/3*(1/9)^6` (no eigenvalue is 3/7 or 1/9), the
pixels (5, 2, 2) of checkpoint 3 (two equal pixels) and the matrix [[4, 1], [1, 1]] of checkpoint 4
(its eigenvalues are too far apart).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. What the pages show besides the givens is computed in figures.py (`show`).
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225
TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 20                        # a wrong field misses by more than GAP times that
SEEN_FROM = 40                  # a power that an answer needs is at least this many times TOLERANCE


# ------------------------------------------------------------------ helpers

def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(Fraction(w) - Fraction(r)) > GAP * TOLERANCE * (1 + abs(Fraction(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _apart_up_to_scale(wrong, right) -> bool:
    """The same for a field compared up to scale: `wrong` is first scaled to fit `right` best."""
    ww = sum(Fraction(w) ** 2 for w in wrong)
    if ww == 0:
        return True
    c = sum(Fraction(w) * Fraction(r) for w, r in zip(wrong, right)) / ww
    return _apart([c * Fraction(w) for w in wrong], right)


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _T(A):
    return [list(r) for r in zip(*A)]


def _inv2(M):
    (a, b), (c, d) = M
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def _power(A, n):
    out = [[Fraction(int(i == j)) for j in range(len(A))] for i in range(len(A))]
    for _ in range(n):
        out = _mul(out, A)
    return out


def _entrywise(A, n):
    return [[Fraction(v) ** n for v in row] for row in A]


def _pair(v: Fraction) -> list:
    return [v.numerator, v.denominator]


def _eigenbasis(l1, l2):
    """V for a matrix [[1, 1], [*, *]] with the eigenvalues l1 and l2: the eigenvector of l is
    (1, l - 1), since its first row says x + y = l x."""
    return [[Fraction(1), Fraction(1)], [l1 - 1, l2 - 1]]


def _through(V, l1, l2, n):
    """V diag(l1^n, l2^n) V^-1."""
    return _mul(_mul(V, [[l1 ** n, 0], [0, l2 ** n]]), _inv2(V))


# ------------------------------------------------------------------ part 1: a tracker that coasts

FADES = [Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(3, 4), Fraction(2, 5)]  # by index % 5
FRAMES = [4, 5, 6]


def _track(rng, index: int, seen: set) -> dict:
    d = FADES[index % 5]
    left = index % 3 == 2                      # the object moves to the left
    F = [[Fraction(1), Fraction(1)], [Fraction(0), d]]
    V = _eigenbasis(Fraction(1), d)            # v1 = (1, 0) for the eigenvalue 1, v2 = (1, d - 1) for d
    Vinv = _inv2(V)
    while True:
        n = FRAMES[int(rng.integers(3))]
        p0, w0 = int(rng.integers(1, 21)), int(rng.integers(1, 7)) * (-1 if left else 1)
        x0 = [p0, w0]
        c = _apply(Vinv, x0)
        # whole coordinates of different sizes; the object comes to rest on the row, from 1 to 30
        if any(v.denominator > 1 for v in c) or abs(c[0]) == abs(c[1]) or not 1 <= c[0] <= 30:
            continue
        if abs(c[1] * d ** n) < SEEN_FROM * TOLERANCE:  # what is left of the fading part at frame n
            continue
        xn = _apply(_through(V, Fraction(1), d, n), x0)
        by_dot = _apply(_T(V), x0)
        by_v = _apply(V, x0)
        whole_v2 = [c[0], c[1] / (1 - d).denominator]  # v2 scaled to whole numbers, (2, -1) for (1, -1/2)
        wrongs_c = [
            by_dot,              # wa_coordinates_by_dot: V^T x0, a dot product with each eigenvector
            by_v,                # wa_v_instead_of_inverse: V x0
            [c[1], c[0]],        # wa_order_swapped: the smaller eigenvalue first
            whole_v2,            # wa_whole_eigenvectors: v2 scaled to whole numbers instead of a first entry 1
        ]
        wrongs_xn = [
            _apply(V, [by_dot[0], by_dot[1] * d ** n]),            # wa_coordinates_by_dot, carried on to frame n
            _apply(V, [by_v[0], by_v[1] * d ** n]),                # wa_v_instead_of_inverse, carried on
            [n * v for v in _apply(F, x0)],                        # wa_lambda_times_n: n times the eigenvalue
            _apply(_power(F, n - 1), x0),                          # wa_one_step_off: frame n - 1
            _apply(_entrywise(F, n), x0),                          # wa_powers_of_entries: the entries of F to the power n
            [c[0], c[1] * d ** n],                                 # wa_not_brought_back: coordinates typed as the state
            [c[0], 0],                                             # the state at rest, typed for frame n
        ]
        rest = [c[0], 0]
        wrongs_rest = [
            [p0, 0],             # wa_rest_where_lost: the velocity is gone at once; wa_coordinates_by_dot, carried on
            [p0 + w0, 0],        # wa_powers_of_entries, wa_v_instead_of_inverse: one more frame, then nothing
            [0, 0],              # everything fades
        ]
        if (not all(_apart(w, c) for w in wrongs_c) or not all(_apart(w, xn) for w in wrongs_xn)
                or not all(_apart(w, rest) for w in wrongs_rest)):
            continue

        keys = [("track", (d, p0, w0)), ("track c", tuple(c))]
        if any(key in seen for key in keys):
            continue
        seen.update(keys)
        return {"d": _pair(d), "x0": x0, "n": n}


# ------------------------------------------------------------------ part 2: a camera that steers back

EIGENVALUES = [Fraction(1, 3), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5), Fraction(2, 3), Fraction(3, 4),
               Fraction(4, 5), Fraction(5, 6)]
STEPS = [5, 6, 7, 8]
_STEERS = None


def _steers() -> list:
    """Every (l1, l2, n) a variant may have, l1 the larger eigenvalue, in a fixed order."""
    global _STEERS
    if _STEERS is not None:
        return _STEERS
    _STEERS = []
    for l2, l1 in itertools.combinations(EIGENVALUES, 2):
        k, d = (1 - l1) * (1 - l2), l1 + l2 - 1
        # the old velocity counts for something, and the two numbers of S are small fractions
        if d <= 0 or k.denominator > 24 or d.denominator > 20:
            continue
        S = [[Fraction(1), Fraction(1)], [-k, d]]
        V = _eigenbasis(l1, l2)
        Vinv = _inv2(V)
        fast = _mul([[0, V[0][1]], [0, V[1][1]]], Vinv)  # the part of S^n that carries l2^n: v2 times row 2 of V^-1
        for n in STEPS:
            Sn = _through(V, l1, l2, n)
            # every entry, and in every entry the power of the smaller eigenvalue, is large enough to be seen
            if min(abs(v) for v in _flat(Sn)) < 2 * SEEN_FROM * TOLERANCE:
                continue
            if min(abs(v) * l2 ** n for v in _flat(fast)) < SEEN_FROM * TOLERANCE:
                continue
            wrongs = [
                _entrywise(S, n),                                    # wa_powers_of_entries
                [[n * v for v in row] for row in S],                 # wa_lambda_times_n: V (n L) V^-1 = n S
                _mul(_mul(Vinv, [[l1 ** n, 0], [0, l2 ** n]]), V),   # wa_conjugation_reversed: V^-1 L^n V
                _power(S, n - 1),                                    # wa_one_step_off
                [[l1 ** n, 0], [0, l2 ** n]],                        # wa_powers_without_v: left in the eigenbasis
                _through(V, l2, l1, n),                              # wa_order_mismatched: V in one order, L in the other
                _mul(_mul(V, [[l1 ** n, 0], [0, l2 ** n]]), _T(V)),  # wa_transpose_for_inverse: V L^n V^T
            ]
            if all(_apart(w, Sn) for w in wrongs):
                _STEERS.append((l1, l2, n))
    return _STEERS


def _steer(rng, index: int, seen: set) -> dict:
    candidates = _steers()
    for pick in rng.permutation(len(candidates)):
        l1, l2, n = candidates[int(pick)]
        # a pair of eigenvalues comes back at most three times, each time with another n; and every n
        # has its share of the variants
        uses = sum(1 for key in seen if key[0] == "steer pair" and key[1] == (l1, l2))
        of_n = sum(1 for key in seen if key[0] == "steer" and key[1][2] == n)
        if ("steer", (l1, l2, n)) in seen or uses >= 3 or of_n >= math.ceil(COUNT / len(STEPS)):
            continue
        seen.add(("steer", (l1, l2, n)))
        seen.add(("steer pair", (l1, l2), uses))
        return {"k": _pair((1 - l1) * (1 - l2)), "d": _pair(l1 + l2 - 1), "n": n}
    raise ValueError(f"no camera left for variant {index}")


# ------------------------------------------------------------------ part 3: a blur on a ring of three pixels

WEIGHTS = [Fraction(1, 4), Fraction(1, 5), Fraction(1, 6), Fraction(2, 5), Fraction(1, 2)]  # by index % 5
PASSES = {Fraction(1, 4): [3], Fraction(1, 5): [3, 4], Fraction(1, 6): [3, 4, 5],
          Fraction(2, 5): [3], Fraction(1, 2): [3, 5]}  # odd where 1 - 3a is negative


def _blur(rng, index: int, seen: set) -> dict:
    a = WEIGHTS[index % 5]
    lam = 1 - 3 * a
    B = [[1 - 2 * a if i == j else a for j in range(3)] for i in range(3)]
    while True:
        k = PASSES[a][int(rng.integers(len(PASSES[a])))]
        x = rng.integers(0, 13, size=3).tolist()
        mean = Fraction(sum(x), 3)
        dev = [v - mean for v in x]
        # three different pixels with a whole mean, none of them at the mean
        if len(set(x)) < 3 or mean.denominator > 1 or 0 in dev:
            continue
        if min(abs(v) for v in dev) * abs(lam) ** k < SEEN_FROM * TOLERANCE:  # what is left of the smallest detail
            continue
        f = lam ** k
        xk = [mean + f * v for v in dev]
        centre = (1 - 2 * a) ** k
        wrongs_xk = [
            [f * v for v in x],                              # wa_mean_shrinks_too: the whole image times the factor
            [mean + centre * v for v in dev],                # wa_centre_weight: the weight 1 - 2a as the factor
            [mean + k * lam * v for v in dev],               # wa_lambda_times_n
            [mean + lam ** (k - 1) * v for v in dev],        # wa_one_step_off
            _apply(_entrywise(B, k), x),                     # wa_powers_of_entries
        ]
        wrongs_f = [
            centre,              # wa_centre_weight
            k * lam,             # wa_lambda_times_n
            lam ** (k - 1),      # wa_one_step_off
            1 / f,               # wa_factor_inverted: by how much the detail was divided
        ]
        if not all(_apart(w, xk) for w in wrongs_xk) or not all(_apart(w, f) for w in wrongs_f):
            continue
        key = ("blur", tuple(sorted(x)))
        if key in seen:
            continue
        seen.add(key)
        return {"a": _pair(a), "x": x, "k": k}


# ------------------------------------------------------------------ part 4: a filter on two pixels

STARTS = [[1, 0], [0, 1], [1, 1], [1, -1], [2, 1], [1, 2], [2, -1], [1, -2]]
EXAMPLE_M = [[4, 1], [1, 1]]  # the worked example of checkpoint 4
_POWERS = None


def _powers() -> dict:
    """Every (M, x0) a variant may have, by the sign of the second eigenvalue, in a fixed order."""
    global _POWERS
    if _POWERS is not None:
        return _POWERS
    _POWERS = {1: [], -1: []}
    for a, c, b in itertools.product(range(1, 8), range(1, 8), (-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6)):
        M = [[a, b], [b, c]]
        # equal weights on the diagonal would give the eigenvectors (1, 1) and (1, -1) away; a common
        # factor is a smaller matrix made larger
        if a == c or math.gcd(a, b, c) > 1 or M == EXAMPLE_M:
            continue
        trace, det = a + c, a * c - b * b
        if det == 0:
            continue
        root = math.sqrt(trace * trace - 4 * det)
        l1, l2 = (trace + root) / 2, (trace - root) / 2
        # three steps come close and have not landed: the second eigenvalue is a third to a half of the first
        if not 0.33 <= abs(l2) / l1 <= 0.55:
            continue
        for x0 in STARTS:
            x1 = _apply(M, x0)
            x2 = _apply(M, x1)
            x3 = _apply(M, x2)
            x4 = _apply(M, x3)
            if 0 in x3 or max(abs(v) for v in x3) // math.gcd(*x3) > 400:  # numbers that a hand can carry
                continue

            def quotient(x):
                return Fraction(sum(p * q for p, q in zip(x, _apply(M, x))), sum(p * p for p in x))

            rq = quotient(x3)
            if l1 - rq > 0.05 * l1:  # the quotient of the third vector is within 5% of the eigenvalue
                continue
            cubes = _apply(_entrywise(M, 3), x0)
            lengths = math.sqrt(sum(v * v for v in x4) / sum(v * v for v in x3))
            wrongs_x3 = [
                x2,              # wa_one_step_off: M^2 x0
                x1,              # wa_lambda_times_n: 3 M x0, the direction of M x0
                cubes,           # wa_powers_of_entries
            ]
            wrongs_rq = [
                sum(p * q for p, q in zip(x3, x4)),            # wa_rayleigh_not_divided: x . Mx alone
                Fraction(l1).limit_denominator(10 ** 9),       # wa_exact_eigenvalue: the eigenvalue itself
                quotient(x2),                                  # wa_one_step_off
                quotient(x1),                                  # wa_lambda_times_n
                quotient(cubes),                               # wa_powers_of_entries
                Fraction(lengths).limit_denominator(10 ** 9),  # wa_ratio_of_lengths: |Mx| / |x|
                Fraction(x4[0], x3[0]),                        # wa_ratio_of_entries: the first entry of Mx over that of x
                *[Fraction(float(rq) * math.sqrt(sum(v * v for v in x)))  # wa_divided_by_length: x . Mx / |x|, for x3
                  for x in (x3, [v // math.gcd(*x3) for v in x3])],       # and for x3 without its common factor
            ]
            if not all(_apart_up_to_scale(w, x3) for w in wrongs_x3) or not all(_apart(w, rq) for w in wrongs_rq):
                continue
            _POWERS[1 if l2 > 0 else -1].append((M, x0, rq))
    return _POWERS


def _power_part(rng, index: int, seen: set) -> dict:
    candidates = _powers()[1 if index % 2 == 0 else -1]
    for pick in rng.permutation(len(candidates)):
        M, x0, rq = candidates[int(pick)]
        # no quotient twice: a matrix with its two pixels swapped, or with the sign of one pixel
        # changed, is the same work with the same quotient
        if ("power", rq) in seen:
            continue
        seen.add(("power", rq))
        return {"M": M, "x0": x0}
    raise ValueError(f"no filter left for variant {index}")


# ------------------------------------------------------------------ drawing the thirty together

_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [{"track": _track(draw, i, seen), "steer": _steer(draw, i, seen), "blur": _blur(draw, i, seen),
                 "power": _power_part(draw, i, seen)} for i in range(COUNT)]
    return _ALL[index]
