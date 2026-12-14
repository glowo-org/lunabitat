"""Variants of rotate-about-centre (F-011).

Three independent parts, each under its own key; the last one serves two checkpoints.

1. `two` (checkpoint 1): a stretch S = diag(a, b) with a != b, a rotation R of the plane, and a
   point K. Two pipelines use both steps, one in each order: the learner writes the two matrices
   (R S and S R) and where each puts K. `first` ("stretch" or "rotation") says which step
   pipeline 1 does first; pipeline 2 does the other one first.
2. `about` (checkpoint 2): a rotation R of the plane and the centre c of an image: the learner
   writes the 3x3 homogeneous matrix T(c) R T(-c) of the turn about c, [R | c - R c].
3. `chain` (checkpoints 3 and 4): two rigid motions of space as 4x4 matrices A = [R_A t_A; 0 1]
   and B = [R_B t_B; 0 1], and a point X. The two checkpoints go the two ways between steps
   in time and a product:
   - checkpoint 3 names two steps in the order in which they act (`first3`, then `last3`) and asks
     for the product that does both, (last3) (first3): its rotation block and its translation.
     `stated3` is how the steps are told: "words" ("first A, then B") or "steps" (two lines of
     code, `Y = A @ X` and `Z = B @ Y`);
   - checkpoint 4 hands over a product, `M = (last4) @ (first4)` applied to X, and asks where X is
     after the motion that acts first (`first4`, the factor on the right) and at the end.
     `stated4` is how the product is told: "code" (`M = A @ B`, then `Y = M @ X`) or "formula"
     ($Y = MX$ with $M = AB$).
   Checkpoint 4 always runs the two motions in the opposite order to checkpoint 3 (first4 = last3),
   so its product shows the two letters in the order in which checkpoint 3 named the steps, and
   nothing computed in checkpoint 3 can be reused. One of the two checkpoints of a variant shows
   code and the other does not.

A rotation of the plane is kept as three integers: cos = cn / den, sin = sn / den, the matrix being
[[cos, -sin], [sin, cos]]. It is a quarter turn (0, +-1), a half turn (-1, 0) or one of the eight
rotations with cos and sin among +-3/5 and +-4/5 ("rational"). The rotation blocks of part 3 are
among the 23 rotations of space, other than the identity, that send every axis onto an axis
(signed permutation matrices of determinant 1), so every product there is in integers.

What the index decides, so that each mode gets its share of the 30 variants:

- `two.kind`: quarter when (index // 4) % 2 == 0, else rational (16 and 14 variants);
- `two.first`: stretch when index % 6 < 3, else rotation (15 and 15);
- `about.kind`: index % 5 picks rational, quarter, rational, half, quarter (12, 12 and 6);
- the chain's mode, index % 4:
      0   checkpoint 3 in words, first A then B;        checkpoint 4 as code, `M = A @ B` (B acts first)
      1   checkpoint 3 as two lines of code, B then A;  checkpoint 4 as a formula, M = BA (A acts first)
      2   checkpoint 3 in words, first B then A;        checkpoint 4 as code, `M = B @ A` (A acts first)
      3   checkpoint 3 as two lines of code, A then B;  checkpoint 4 as a formula, M = AB (B acts first)

The rest is drawn, all 30 variants together in index order from one fixed seed (variants.py is
loaded once per process; `rng` is not used), so that the variants differ in substance:

- `two`: no two variants share the set {a, b}, the kind of rotation and the set {|K_x|, |K_y|};
- `about`: no two variants share the kind of rotation and the set {c_x, c_y}; within one variant
  the rotation is not the one of `two`;
- `chain`: no two variants share the pair {R_A, R_B}, nor the pair of translations up to their
  order and the signs and order of their entries, nor the point X up to the order of its entries
  and an overall sign; and no rotation block is the answer of checkpoint 3 in more than two
  variants (there are only 23 such rotations for 30 variants).

Rejection rules, and why every wrong answer fails on every variant. This file reads neither ref.py
nor wrong/, so the variants do not move when a wrong answer is added later.

two (R S - S R = sin (a - b) [[0, 1], [1, 0]])
- a != b and sin != 0 (never a half turn, never a uniform scale): the two products differ by
  |sin| |a - b| >= 3/5 in both off-diagonal entries, so the products written in the order of the
  words (wa_products_in_spoken_order) are wrong in both matrices;
- K has two nonzero entries: the two landing points differ by |sin| |a - b| |K_y| and
  |sin| |a - b| |K_x|, at least 1 in each coordinate (K is in integers for a quarter turn and in
  multiples of 5 for a rational one), so wa_point_through_steps_backwards is wrong in both points;
- |K_x| != |K_y|, no landing point is K itself, and every number on the way stays within 45.

about (t = c - R c)
- c has two positive entries and R is not the identity: t is not zero, and it is in integers (c
  is in multiples of 5 for a rational rotation), so its largest entry is at least 1 in size. Then
  T(-c) R T(c), whose last column is -t (wa_translations_swapped), differs by at least 2, and R
  with no translation (wa_translations_cancel) by at least 1;
- R c is not zero and is in integers, so the last column c (wa_centre_as_translation) differs
  from c - R c by at least 1.

chain (first F = [R_F t_F], then L = [R_L t_L]: the product L F is [R_L R_F | R_L t_F + t_L])
All of these hold with (F, L) = (A, B) and with (F, L) = (B, A), since checkpoint 3 uses one order
and checkpoint 4 the other. Everything is an integer, so "differs" means by at least 1.
- R_A R_B and R_B R_A differ, and the two translations R_A t_B + t_A and R_B t_A + t_B differ in at
  least two entries: the product in the other order (wa_other_order) is wrong in both fields, and
  the translation of the other order next to the right rotation (wa_wrong_translation_rotated) is
  wrong in t;
- R_A t_B differs from t_B and R_B t_A from t_A in at least two entries: t_A + t_B
  (wa_translations_added) is wrong;
- A X and B X differ in at least two entries: the first step taken with the other motion
  (wa_first_step_misread, wa_chain_backwards) is wrong;
- A (B X) and B (A X) differ in at least two entries: the chain run backwards (wa_chain_backwards)
  ends somewhere else;
- R_A t_A differs from t_A and R_B t_B from t_B in at least two entries: shifting before turning,
  R (X + t) for R X + t (wa_shift_before_turn), is wrong from the first step on;
- the entries of each translation and of X are nonzero and of three different sizes, and every
  number on the way stays within 15.

The keys under "show" are for the after pages only: they hold answers. The briefs never use them,
and ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 2026121404

QUARTER = [(0, 1, 1), (0, -1, 1)]
HALF = [(-1, 0, 1)]
RATIONAL = [(c * sc, s * ss, 5) for c, s in ((3, 4), (4, 3)) for sc in (1, -1) for ss in (1, -1)]

TWO_LIMIT = 45     # the largest number of checkpoint 1, steps on the way included
ABOUT_LIMIT = 50   # the largest entry of checkpoint 2's matrix
CHAIN_LIMIT = 15   # the largest number of checkpoints 3 and 4

CHAIN_MODES = [("words", "A", "code"), ("steps", "B", "formula"), ("words", "B", "code"), ("steps", "A", "formula")]
ABOUT_KINDS = ["rational", "quarter", "rational", "half", "quarter"]


# ---------------------------------------------------------------- exact numbers and their LaTeX

def _show(v):
    """A fraction as the pages show it: an integer, or LaTeX such as -\\tfrac{12}{5} (a string
    entry of a vector or a matrix is kept as it is by the `tex` filter)."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _show_m(M):
    return [[_show(v) for v in row] for row in M]


def _show_v(v):
    return [_show(x) for x in v]


def _rotation(cn, sn, den):
    c, s = Fraction(cn, den), Fraction(sn, den)
    return [[c, -s], [s, c]]


def _mul(A, B):
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*B)] for row in A]


def _apply(A, x):
    return [sum(a * b for a, b in zip(row, x)) for row in A]


def _degrees(cn, den) -> int:
    """The size of the angle, to the degree (53 for cos = 3/5)."""
    return int(round(math.degrees(math.acos(cn / den))))


def _homogeneous(L, t):
    """[L | t; 0 0 1] as rows."""
    return [[L[0][0], L[0][1], t[0]], [L[1][0], L[1][1], t[1]], [0, 0, 1]]


# ---------------------------------------------------------------- 1: a stretch and a rotation

def _two(rng, seen, kind: str, first: str) -> dict:
    while True:
        a, b = (int(v) for v in rng.choice([1, 2, 3, 4], size=2, replace=False))  # never a uniform scale
        if kind == "quarter":
            cn, sn, den = QUARTER[rng.integers(len(QUARTER))]
            K = [int(v) for v in rng.integers(1, 7, size=2) * rng.choice([-1, 1], size=2)]
        else:
            cn, sn, den = RATIONAL[rng.integers(len(RATIONAL))]
            K = [int(v) for v in 5 * rng.integers(1, 4, size=2) * rng.choice([-1, 1], size=2)]
        if abs(K[0]) == abs(K[1]):
            continue
        S, R = [[a, 0], [0, b]], _rotation(cn, sn, den)
        RS, SR = _mul(R, S), _mul(S, R)
        SK, RK = _apply(S, K), _apply(R, K)
        RSK, SRK = _apply(R, SK), _apply(S, RK)
        numbers = [*SK, *RK, *RSK, *SRK]
        if any(v.denominator != 1 for v in map(Fraction, numbers)) or max(abs(v) for v in numbers) > TWO_LIMIT:
            continue
        # wa_products_in_spoken_order: the two products differ in both off-diagonal entries
        if min(abs(RS[0][1] - SR[0][1]), abs(RS[1][0] - SR[1][0])) < Fraction(1, 2):
            continue
        # wa_point_through_steps_backwards: the two landing points differ in both coordinates
        if min(abs(RSK[0] - SRK[0]), abs(RSK[1] - SRK[1])) < 1:
            continue
        if K in (RSK, SRK, SK, RK):
            continue
        key = ("two", frozenset((a, b)), kind, frozenset((abs(K[0]), abs(K[1]))))
        if key in seen:
            continue
        seen.add(key)

        def pipe(first_step):
            """One pipeline for the after page: the step that acts first stands on the right."""
            if first_step == "stretch":
                return {"product": r"R\,S", "left": _show_m(R), "right": S, "M": _show_m(RS),
                        "first_name": "S", "last_name": "R", "first_word": "stretch", "last_word": "rotation",
                        "step": _show_v(SK), "end": _show_v(RSK)}
            return {"product": r"S\,R", "left": S, "right": _show_m(R), "M": _show_m(SR),
                    "first_name": "R", "last_name": "S", "first_word": "rotation", "last_word": "stretch",
                    "step": _show_v(RK), "end": _show_v(SRK)}

        second = "rotation" if first == "stretch" else "stretch"
        column1, column2 = [SR[0][0], SR[1][0]], [SR[0][1], SR[1][1]]
        return {"a": a, "b": b, "S": S, "cn": cn, "sn": sn, "den": den, "R": _show_m(R), "kind": kind,
                "deg": _degrees(cn, den), "K": K, "first": first,
                "show": {"pipe1": pipe(first), "pipe2": pipe(second),
                         "stretch_first": 1 if first == "stretch" else 2,
                         "rotation_first": 2 if first == "stretch" else 1,
                         "RS_columns": [_show_v([RS[0][0], RS[1][0]]), _show_v([RS[0][1], RS[1][1]])],
                         "SR_columns": [_show_v(column1), _show_v(column2)],
                         "SR_dot": _show(column1[0] * column2[0] + column1[1] * column2[1])}}


# ---------------------------------------------------------------- 2: a turn about the centre

def _about(rng, seen, kind: str, other: tuple) -> dict:
    while True:
        if kind == "rational":
            cn, sn, den = RATIONAL[rng.integers(len(RATIONAL))]
            c = [int(v) for v in 5 * rng.integers(1, 6, size=2)]
        else:
            pool = QUARTER if kind == "quarter" else HALF
            cn, sn, den = pool[rng.integers(len(pool))]
            c = [int(v) for v in rng.integers(2, 13, size=2)]
            if c[0] == c[1]:
                continue
        if (cn, sn, den) == other:  # not the rotation of checkpoint 1 again
            continue
        R = _rotation(cn, sn, den)
        Rc = _apply(R, c)
        t = [c[0] - Rc[0], c[1] - Rc[1]]
        if any(Fraction(v).denominator != 1 for v in [*Rc, *t]) or max(abs(v) for v in [*Rc, *t]) > ABOUT_LIMIT:
            continue
        # wa_translations_swapped (-t) and wa_translations_cancel (0): t is not zero
        if max(abs(v) for v in t) < 1:
            continue
        # wa_centre_as_translation (c): R c is not zero
        if max(abs(v) for v in Rc) < 1:
            continue
        key = ("about", kind, frozenset(c))
        if key in seen:
            continue
        seen.add(key)
        minus_c, minus_Rc, minus_t = [-c[0], -c[1]], [-Rc[0], -Rc[1]], [-t[0], -t[1]]
        zero = [0, 0]
        identity = [[1, 0], [0, 1]]
        return {"cn": cn, "sn": sn, "den": den, "R": _show_m(R), "kind": kind, "deg": _degrees(cn, den), "c": c,
                "show": {"R3": _show_m(_homogeneous(R, zero)), "Tc": _homogeneous(identity, c),
                         "Tmc": _homogeneous(identity, minus_c), "RTmc": _show_m(_homogeneous(R, minus_Rc)),
                         "Rc": _show_v(Rc), "minus_Rc": _show_v(minus_Rc), "minus_c": minus_c,
                         "t": _show_v(t), "M": _show_m(_homogeneous(R, t)),
                         "t_swapped": _show_v(minus_t), "M_swapped": _show_m(_homogeneous(R, minus_t)),
                         "centre_goes": _show_v([2 * Rc[0] - c[0], 2 * Rc[1] - c[1]])}}


# ---------------------------------------------------------------- 3 and 4: two rigid motions of space

def _axis_rotations() -> list:
    """The 23 rotations of space, other than the identity, that send every axis onto an axis."""
    out = []
    for rows in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            R = np.zeros((3, 3), dtype=int)
            for column, (row, sign) in enumerate(zip(rows, signs)):
                R[row, column] = sign
            if round(float(np.linalg.det(R))) == 1 and not (R == np.eye(3, dtype=int)).all():
                out.append(R)
    return out


AXIS_ROTATIONS = _axis_rotations()


def _triple(rng, high: int) -> np.ndarray:
    """Three nonzero integers of three different sizes, each at most `high` in size."""
    sizes = rng.choice(np.arange(1, high + 1), size=3, replace=False)
    return sizes * rng.choice([-1, 1], size=3)


def _far(u, v) -> bool:
    """True when two integer vectors or matrices differ in at least two entries."""
    return int((np.asarray(u) != np.asarray(v)).sum()) >= 2


def _pose(R, t) -> list:
    M = np.eye(4, dtype=int)
    M[:3, :3], M[:3, 3] = R, t
    return M.tolist()


def _chain(rng, seen, mode: tuple) -> dict:
    stated3, first3, stated4 = mode
    while True:
        i, j = (int(v) for v in rng.choice(len(AXIS_ROTATIONS), size=2, replace=False))
        RA, RB = AXIS_ROTATIONS[i], AXIS_ROTATIONS[j]
        tA, tB, X = _triple(rng, 5), _triple(rng, 5), _triple(rng, 6)
        R_AB, R_BA = RA @ RB, RB @ RA                    # B first; A first
        t_AB, t_BA = RA @ tB + tA, RB @ tA + tB
        AX, BX = RA @ X + tA, RB @ X + tB
        ABX, BAX = RA @ BX + tA, RB @ AX + tB
        if max(int(abs(v).max()) for v in (t_AB, t_BA, AX, BX, ABX, BAX)) > CHAIN_LIMIT:
            continue
        # wa_other_order, wa_wrong_translation_rotated: the two orders differ in both blocks
        if not _far(R_AB, R_BA) or not _far(t_AB, t_BA):
            continue
        # wa_translations_added: the rotation that acts last moves the translation of the first
        if not _far(RA @ tB, tB) or not _far(RB @ tA, tA):
            continue
        # wa_first_step_misread, wa_chain_backwards: the first step and the end depend on the order
        if not _far(AX, BX) or not _far(ABX, BAX):
            continue
        # the two translations differ, also up to the signs and order of their entries, and neither
        # rotation leaves their difference in place: a translation given to the wrong motion
        # (R_L t_L + t_F for checkpoint 3, R_F X + t_L for the first step of checkpoint 4) is then wrong
        if sorted(abs(tA).tolist()) == sorted(abs(tB).tolist()):
            continue
        if not _far(RA @ (tA - tB), tA - tB) or not _far(RB @ (tA - tB), tA - tB):
            continue
        # wa_shift_before_turn: a motion's rotation moves its own translation
        if not _far(RA @ tA, tA) or not _far(RB @ tB, tB):
            continue
        # no step leaves the point where it was, and the two ends are not the point itself
        if any((u == v).all() for u, v in ((AX, X), (BX, X), (ABX, X), (BAX, X), (ABX, BX), (BAX, AX))):
            continue
        sizes = lambda v: tuple(sorted(int(abs(x)) for x in v))
        signed = sorted(int(x) for x in X)
        keys = [("rotations", frozenset((i, j))),
                ("translations", frozenset((sizes(tA), sizes(tB)))),
                ("point", min(tuple(signed), tuple(sorted(-x for x in signed))))]
        if any(k in seen for k in keys):
            continue
        # the rotation block that checkpoint 3 asks for comes back at most once
        composed = ("composed", tuple(int(v) for v in np.ravel(R_BA if first3 == "A" else R_AB)))
        if (*composed, 2) in seen:
            continue
        seen.add((*composed, 2 if (*composed, 1) in seen else 1))
        seen.update(keys)

        last3 = "B" if first3 == "A" else "A"
        first4, last4 = last3, first3                    # checkpoint 4 runs the other way round
        R = {"A": RA, "B": RB}
        t = {"A": tA, "B": tB}
        product = {"A": (R_BA, t_BA, BAX), "B": (R_AB, t_AB, ABX)}  # keyed by the motion that acts first
        R3, t3, end3 = product[first3]
        R_other, t_other, end4 = product[first4]
        mid4 = AX if first4 == "A" else BX
        return {"A": _pose(RA, tA), "B": _pose(RB, tB), "X": X.tolist(),
                "stated3": stated3, "first3": first3, "last3": last3,
                "stated4": stated4, "first4": first4, "last4": last4,
                "show": {"RA": RA.tolist(), "RB": RB.tolist(), "tA": tA.tolist(), "tB": tB.tolist(),
                         "R_first3": R[first3].tolist(), "R_last3": R[last3].tolist(),
                         "t_first3": t[first3].tolist(), "t_last3": t[last3].tolist(),
                         "R3": R3.tolist(), "t3": t3.tolist(),
                         "turned3": (R[last3] @ t[first3]).tolist(),
                         "t_sum": (tA + tB).tolist(),
                         "R_other": R_other.tolist(), "t_other": t_other.tolist(),
                         "R_first4": R[first4].tolist(), "R_last4": R[last4].tolist(),
                         "t_first4": t[first4].tolist(), "t_last4": t[last4].tolist(),
                         "turned_X": (R[first4] @ X).tolist(), "mid4": mid4.tolist(),
                         "turned_mid": (R[last4] @ mid4).tolist(), "end4": end4.tolist(),
                         "turned_X3": (R3 @ X).tolist(), "end3": end3.tolist()}}


# ---------------------------------------------------------------- the thirty variants

_ALL = None


def make(rng, index) -> dict:
    """All the variants are drawn together (see the docstring); `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw, seen, _ALL = np.random.default_rng(SEED), set(), []
        for i in range(COUNT):
            two = _two(draw, seen, "quarter" if (i // 4) % 2 == 0 else "rational",
                       "stretch" if i % 6 < 3 else "rotation")
            about = _about(draw, seen, ABOUT_KINDS[i % 5], (two["cn"], two["sn"], two["den"]))
            _ALL.append({"two": two, "about": about, "chain": _chain(draw, seen, CHAIN_MODES[i % 4])})
    return _ALL[index]
