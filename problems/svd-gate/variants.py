"""Variants of svd-gate (F-011): two windows of an optical-flow tracker per attempt.

A window has three pixels. Pixel i has a gradient (I_x, I_y), row i of its matrix. When the window
moves by the flow f = (u, v), the three pixels read the numbers M f; a frame gives readings b with
noise in them, so M f ~ b.

    `A`   the first window (3x2), a corner: checkpoints 1 to 3
    `b`   the readings of the first window in one frame: checkpoint 3
    `B`   the second window (3x2), nearly an edge: checkpoints 4 and 5
    `g`   the gradient of a fourth pixel that the second window gets in checkpoint 5

    checkpoint 1   svd: the singular values of A, a unit flow v1 that is read strongest, and A v1
    checkpoint 2   low-rank-approximation: the matrix of rank 1 nearest to A, and the share of A that it
                   keeps, sigma_1^2 / (sigma_1^2 + sigma_2^2)
    checkpoint 3   pseudo-inverse: A+, the flow A+ b, and A1+ b for the rank-1 matrix A1
    checkpoint 4   svd-least-squares: the unit flow d with the smallest |B d|, and B d
    checkpoint 5   condition-number: kappa of B, kappa of B with the fourth pixel, and for each of the
                   two the largest change of the flow that noise of length 1 can cause

How the numbers stay exact. A^T A and B^T B are whole matrices with two whole eigenvalues, so the
unit singular vectors are whole vectors over one root (sqrt 5, sqrt 10, sqrt 13, sqrt 17, or 5). A
singular value is the root of a whole number. Every matrix asked is rational: A1 = A w w^T / (w.w)
for the whole eigenvector w, and A+ = adj(A^T A) A^T / det, with det at most MAX_DET and no entry
with a denominator above MAX_DEN_PINV. b is whole, chosen so that both flows have small
denominators. g is a whole multiple of the whole eigenvector of the smallest eigenvalue of B^T B, or
another whole vector for which the window of four pixels has two whole eigenvalues again.

The idea asked for windows with whole singular values, the pairs (5, 3), (6, 4), (7, 3) and (9, 1).
There are four such windows up to mirror images, and in every one the flow read strongest lies along
a diagonal, (1, 1) or (1, -1): v1 would be one of two vectors on every variant, and sigma_2 of B
would be 1 on every variant. So here only the squares of the singular values are whole.

What the index decides, so that every mode gets its share of the 30 variants:

- index % 2: the way v1 of A leans (even: down to the right, its two entries have one sign; y is down);
- (index // 2) % 2: the same for d of B.

The windows are taken from the list of all windows of their kind (`_pool`), a kind that fewer
variants have first; a matrix is skipped when a rule below rejects it. A variant is kept only when
every wrong answer of every checkpoint misses the reference by more than GAP times the form's
tolerance in each field it is meant to get wrong; the rule for each stands next to its name. The
rules that shape the data:

- both windows: no two gradients on one line, and the six entries have no common factor.
- A: entries up to ENTRY_A, at most one of them 0; the eigenvalues of
  A^T A are at least 2 and their ratio lies between MIN_RATIO_A and MAX_RATIO_A (a corner: kappa from
  1.2 to 2.45); v1 has no entry 0 and two entries of different sizes (on a diagonal, v1 with its
  entries exchanged would pass).
- b: no entry 0 and none larger than CHANGE, not three times one number, not a multiple of a column
  of A; the three lines of the pixels form a triangle that a picture can show (sides between
  MIN_SIDE and MAX_SIDE); both flows have entries that are not 0, of two different sizes, at most
  MAX_FLOW, with denominators up to MAX_DEN, and A+ b is not whole (the figure of the brief shows
  the triangle, and a whole point in it could be guessed); the two flows lie at least MIN_MOVE apart,
  and the leftover of the fit is not 0.
- B: entries up to ENTRY_B, at most one of them 0; the smaller eigenvalue of B^T B is
  at least 2 (with 1, B d would have the length 1, and B d made a unit vector would pass) and the
  larger at least MIN_RATIO_B times that (nearly an edge: kappa of 3 at least), and the ratio at
  least EDGIER times that of the variant's own A, or the pages could not call one window a corner and
  the other nearly an edge; d as v1 above.
- both windows: the sum of the three gradients is not (0, 0), and neither it nor the sum with every
  gradient turned to the side of the longest one gives v1 (or, turned by a right angle, d).
- g: entries up to ENTRY_G, none 0, on the line of no gradient of B; the window of four pixels has
  two whole eigenvalues, whose ratio is MIN_RATIO_4 at least (with equal ones every flow is read
  alike, and kappa is 1 whichever way it is divided) and at most the ratio of B divided by REPAIR
  (the new pixel repairs the window: kappa falls by a factor of 1.4 at least).

No window is one that a learner has met: not a window of *One Window, Checked*, *When the Data
Cannot Decide*, *Two Stretches at Right Angles*, *Bowl, Trough or Saddle* or *One Patch, Followed*,
not the matrix of *What a Fit Can Reach* or of *The Nearest Thing to an Inverse*, and not the
transpose of a drawing of *Turn, Stretch, Turn* or of a patch of *A Few Layers Are Enough*, nor a
mirror image of one of them (the pixels in another order, a gradient turned round, the two columns
exchanged, a column with the other sign). Their kinds are written out below (TAKEN), as far as their
A^T A has two whole eigenvalues: the others cannot come up here. *Lines That Almost Meet* and *How
Much an Error Grows* have no matrix of this shape. The symmetric matrices that the concepts
`spectral-theorem`, `quadratic-forms`, `svd` (the A^T A of its example) and `principal-direction` work
by hand are no A^T A and no B^T B here (CONCEPT_GRAMS), nor a mirror image of one.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): at most SAME_KIND share a first window up to mirror images, and then one has
its columns exchanged or a column with the other sign; no two share a second window up to mirror
images; a window whose singular values fewer variants have is taken first; no two share, up to the
signs and the order of its entries, a flow of checkpoint 3; no two share the four eigenvalues of
checkpoint 5. The `rng` of `make` is not used.

Fixed examples of the pages, which no variant has (`_checks`): the two windows of the overview (their
entries are not whole), the typing examples `sqrt(19)`, `3/sqrt(19)` and `11/17`: no eigenvalue is
19 (`_parts`, `_fourth`), and no entry of a matrix asked is 11/17 or -11/17, nor is the share of
checkpoint 2 (`_window_a`); the flows have smaller denominators; and no condition number is sqrt(19)
(`_window_b`, `_fourth`).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later (verify then says whether a rule is missing). It holds givens only; what the pages show of
the answers is worked out in figures.py (`show`), and each ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261225
TOLERANCE = 1e-4                 # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100                        # a wrong number misses by more than GAP times that

ENTRY_A, ENTRY_B, ENTRY_G = 6, 7, 6      # largest size of an entry of a gradient of A, of B, of g
MIN_RATIO_A, MAX_RATIO_A = Fraction(3, 2), Fraction(6)   # the larger eigenvalue of A^T A over the smaller
MIN_RATIO_B = Fraction(9)        # the same for B^T B: kappa of 3 at least
EDGIER = 2                       # and at least so many times the ratio of the variant's own A^T A
MIN_RATIO_4 = Fraction(6, 5)     # and for the window of four pixels, at least
REPAIR = 2                       # the fourth pixel divides the ratio of the eigenvalues by this at least
MAX_DET = 600                    # of A^T A: every entry of A+ is a whole number over it
MAX_DEN_PINV = 200               # largest denominator of an entry of A+, reduced
ARROW = 7                        # largest entry of a whole singular vector
CHANGE = 9                       # largest size of an entry of b; none is 0
MIN_DEN, MAX_DEN = 3, 12         # the denominators of A+ b: the largest of the two lies between these
MAX_DEN_EDGE = 15                # largest denominator of an entry of A1+ b
MAX_FLOW = 4                     # largest size of an entry of a flow
MIN_SIDE, MAX_SIDE = Fraction(2, 5), Fraction(5)   # the triangle of the three lines: its shortest and longest side
MIN_MOVE = Fraction(3, 10)       # A+ b and A1+ b lie at least this far apart, and A1+ b this far from (0, 0)
SAME_KIND = 2                    # at most this many variants share a first window up to mirror images
TYPED = (19, Fraction(11, 17))   # the numbers of the typing examples: sqrt(19), 3/sqrt(19), 11/17

# the symmetric matrices [[a, b], [b, c]] that concepts work by hand, as (a, b, c)
CONCEPT_GRAMS = [(7, 2, 4), (8, -6, 17), (8, 2, 5), (5, 2, 2)]

# the kinds of the windows of the other problems (see the docstring): a kind is `_kind(rows)`
T_A_FEW_LAYERS_ARE_ENOUGH = [
    ((1, -9), (1, -5), (7, -1)), ((1, -9), (2, -6), (5, -3)), ((1, -9), (2, -6), (9, -3)),
    ((1, -9), (2, -1), (5, -2)), ((1, -9), (3, -9), (5, -3)), ((1, -9), (3, -7), (9, -4)),
    ((1, -8), (1, -4), (8, -6)), ((1, -8), (1, -1), (4, -3)), ((1, -8), (2, -4), (8, -7)),
    ((1, -8), (2, -1), (4, -2)), ((1, -8), (3, -7), (4, -1)), ((1, -8), (3, -1), (5, -3)),
    ((1, -7), (2, -1), (3, -6)), ((1, -7), (2, -1), (3, -2)), ((1, -7), (5, -6), (5, -1)),
    ((1, -7), (7, -3), (9, -2)), ((1, -6), (2, -7), (6, -7)), ((1, -6), (2, -7), (6, -2)),
    ((1, -5), (1, -3), (2, -2)), ((1, -5), (7, -4), (9, -5)), ((1, -5), (7, -3), (8, -5)),
    ((1, -3), (1, -1), (6, -2)), ((1, -2), (2, -8), (7, -6)), ((2, -9), (2, -2), (6, -8)),
    ((2, -9), (3, -2), (5, -2)), ((2, -9), (4, -6), (5, -6)), ((2, -7), (4, -8), (4, -2)),
    ((2, -7), (4, -5), (5, -4)), ((2, -5), (3, -8), (4, -3)), ((3, -7), (4, -9), (7, -3)),
]
T_BOWL_TROUGH_OR_SADDLE = [
    ((0, 2), (1, -2), (2, 0)), ((0, 2), (2, 0), (4, -4)), ((0, 3), (0, 4), (3, -4)),
    ((0, 3), (0, 4), (4, -3)), ((0, 4), (2, -4), (4, 0)), ((1, -3), (2, -2), (2, 2)),
    ((2, -4), (3, -4), (4, 2)), ((2, -4), (3, 4), (4, 2)),
]
T_DAMPED_AND_WEIGHTED = [
    ((1, -3), (1, -3), (2, -6)), ((1, -3), (1, -1), (1, 1)), ((1, -3), (1, -1), (2, -1)),
    ((1, -3), (1, 1), (3, -1)), ((1, -3), (1, 2), (2, -1)), ((1, -3), (2, -6), (2, -6)),
    ((1, -3), (2, -2), (3, -1)), ((1, -2), (1, -2), (2, -4)), ((1, -2), (1, -1), (1, 1)),
    ((1, -2), (1, 1), (2, -1)), ((1, -2), (2, -4), (2, -4)), ((1, -2), (2, -4), (3, -6)),
    ((1, -1), (1, 1), (2, -3)),
]
T_EIGEN_GATE = [
    ((0, 1), (1, -3), (3, 3)), ((0, 1), (1, -2), (2, 0)), ((0, 1), (2, -4), (4, 3)),
    ((0, 1), (4, -4), (4, 3)), ((0, 2), (2, -4), (4, 0)), ((0, 2), (2, -3), (2, 1)),
    ((0, 3), (1, -3), (3, -1)), ((0, 3), (1, -2), (3, 0)), ((0, 3), (1, -1), (3, 0)),
    ((0, 3), (2, -1), (4, -1)), ((0, 4), (1, -3), (3, -1)), ((1, -4), (1, -1), (3, 3)),
    ((1, -4), (2, -3), (4, 1)), ((1, -4), (2, -1), (4, 3)), ((1, -4), (3, 1), (4, -3)),
    ((1, -3), (1, -1), (3, 1)), ((1, -3), (2, -1), (3, 2)), ((1, -2), (1, 1), (2, -1)),
    ((1, -2), (2, -3), (3, 4)), ((1, -2), (4, -3), (4, 2)), ((1, -2), (4, -2), (4, 4)),
    ((2, -3), (2, -2), (4, 4)),
]
T_LEAST_SQUARES_GATE = [
    ((1, -2), (2, 1), (2, 6)),
]
T_NEAREST_THING_TO_AN_INVERSE = [
    ((1, -3), (1, -1), (1, 1)), ((1, -2), (1, 1), (2, -1)), ((1, -2), (2, -1), (3, -3)),
    ((3, -4), (3, -4), (6, -8)), ((3, -4), (6, -8), (6, -8)),
]
T_TURN_STRETCH_TURN = [
    ((1, -4), (1, -3), (3, -1)), ((1, -4), (1, -1), (3, 3)), ((1, -4), (2, -1), (3, -2)),
    ((1, -3), (1, -1), (2, -1)), ((1, -3), (1, 1), (3, -1)), ((1, -3), (1, 1), (3, 4)),
    ((1, -3), (2, -1), (3, -2)), ((1, -3), (2, 1), (3, -2)), ((1, -2), (1, -1), (2, 3)),
    ((1, -2), (1, 1), (2, -1)), ((1, -2), (2, 4), (3, 2)), ((1, -2), (4, -3), (4, 2)),
    ((1, -2), (4, -2), (4, 4)), ((2, -4), (2, 2), (4, -2)), ((2, -4), (3, 3), (4, -2)),
    ((2, -3), (2, -2), (4, 4)),
]
T_TWO_STRETCHES_AT_RIGHT_ANGLES = [
    ((1, -3), (1, -3), (1, -3)), ((1, -3), (1, -2), (2, 1)), ((1, -3), (1, -2), (3, 1)),
    ((1, -3), (1, -1), (1, 1)), ((1, -3), (1, 1), (3, -1)), ((1, -3), (1, 2), (2, -1)),
    ((1, -3), (1, 2), (3, 1)), ((1, -3), (1, 3), (3, -1)), ((1, -3), (2, -3), (3, 1)),
    ((1, -3), (2, -3), (3, 2)), ((1, -3), (2, -2), (2, 2)), ((1, -3), (2, -2), (3, -1)),
    ((1, -3), (2, -2), (3, 1)), ((1, -3), (2, 3), (3, -2)), ((1, -2), (1, -2), (1, -2)),
    ((1, -2), (1, -1), (1, 1)), ((1, -2), (1, -1), (2, 3)), ((1, -2), (1, 2), (2, -2)),
    ((1, -2), (1, 2), (2, -1)), ((1, -2), (2, -3), (3, 2)), ((1, -2), (2, -2), (2, 1)),
    ((1, -2), (2, -2), (2, 2)), ((1, -2), (2, -1), (3, -3)), ((1, -2), (2, 1), (2, 3)),
    ((1, -2), (2, 3), (3, -2)), ((1, -2), (3, -3), (3, 3)), ((1, -1), (1, -1), (2, -2)),
    ((1, -1), (1, -1), (3, -3)), ((1, -1), (1, 1), (2, -3)), ((1, -1), (2, -3), (3, -2)),
    ((1, -1), (2, -2), (2, -2)), ((1, -1), (2, -2), (2, 2)), ((1, -1), (2, -2), (3, -3)),
    ((1, -1), (2, 2), (2, 2)), ((1, -1), (2, 2), (3, -3)), ((1, -1), (3, -3), (3, -3)),
    ((2, -3), (2, -3), (2, -3)), ((2, -3), (2, -2), (2, 2)), ((2, -3), (2, -2), (3, -2)),
    ((2, -3), (2, 3), (3, -2)), ((2, -3), (3, -3), (3, -2)), ((2, -2), (2, -2), (2, -2)),
    ((2, -2), (2, -2), (2, 2)), ((2, -2), (2, -2), (3, -3)), ((2, -2), (2, -2), (3, 3)),
    ((2, -2), (3, -3), (3, -3)),
]
TAKEN = set(T_A_FEW_LAYERS_ARE_ENOUGH + T_BOWL_TROUGH_OR_SADDLE + T_DAMPED_AND_WEIGHTED + T_EIGEN_GATE
            + T_LEAST_SQUARES_GATE + T_NEAREST_THING_TO_AN_INVERSE + T_TURN_STRETCH_TURN
            + T_TWO_STRETCHES_AT_RIGHT_ANGLES)


class _Dice:
    """Whole numbers from one seeded stream, drawn in blocks (numpy is slow one number at a time)."""

    def __init__(self, seed: int):
        self.source, self.block = np.random.default_rng(seed), []

    def __call__(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        if not self.block:
            self.block = self.source.random(4096).tolist()
        return low + int(self.block.pop() * (high - low + 1))

    def pick(self, items):
        return items[self(0, len(items) - 1)]

    def shuffled(self, items):
        items = list(items)
        for i in range(len(items) - 1, 0, -1):
            j = self(0, i)
            items[i], items[j] = items[j], items[i]
        return items


# ------------------------------------------------------------------ helpers

def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(float(w) - float(r)) > GAP * TOLERANCE * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right), strict=True))


def _apart_sign(wrong, right) -> bool:
    """The same for a field that passes with either sign."""
    return _apart(wrong, right) and _apart([-x for x in _flat(wrong)], _flat(right))


def _dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def _times(M, v):
    return [_dot(r, v) for r in M]


def _size(v) -> float:
    return math.sqrt(sum(float(x) ** 2 for x in v))


def _unit(v):
    s = _size(v)
    return [x / s for x in v]


def _gram(M):
    """(p, q, r) of M^T M = [[p, q], [q, r]]."""
    return sum(r[0] * r[0] for r in M), sum(r[0] * r[1] for r in M), sum(r[1] * r[1] for r in M)


def _whole_roots(p, q, r):
    """The two eigenvalues of [[p, q], [q, r]], larger first, when both are whole; else None."""
    trace, det = p + r, p * r - q * q
    root = math.isqrt(trace * trace - 4 * det)
    if root * root != trace * trace - 4 * det or (trace + root) % 2:
        return None
    return (trace + root) // 2, (trace - root) // 2


def _primitive(v):
    """The whole vector without its common factor, its first entry positive."""
    k = math.gcd(*v)
    v = [x // k for x in v]
    return v if v[0] > 0 else [-x for x in v]


def _canon(row):
    """A gradient or the same one turned round: the one whose first entry that is not 0 is positive."""
    return tuple(row) if tuple(row) > tuple(-x for x in row) else tuple(-x for x in row)


def _kind(rows) -> tuple:
    """One name for a window and its mirror images: the pixels in another order, a gradient turned
    round, the two columns exchanged, a column with the other sign."""
    best = None
    for swap in (False, True):
        for su in (1, -1):
            for sv in (1, -1):
                t = tuple(sorted(_canon((su * (b if swap else a), sv * (a if swap else b))) for a, b in rows))
                if best is None or t < best:
                    best = t
    return best


def _sums(M):
    """The sum of the gradients, and the sum with each one turned to the side of the longest."""
    top = max(M, key=lambda r: _dot(r, r))
    sides = [1 if _dot(r, top) >= 0 else -1 for r in M]
    return [[sum(r[j] for r in M) for j in (0, 1)], [sum(s * r[j] for s, r in zip(sides, M)) for j in (0, 1)]]


def _gram_kind(p, q, r) -> tuple:
    return (min(p, r), abs(q), max(p, r))


CONCEPT_KINDS = {_gram_kind(*m) for m in CONCEPT_GRAMS}


def _parts(M):
    """What both windows need: the Gram matrix, its eigenvalues, the whole eigenvector w1 of the
    larger one (first entry positive) and w2, the same turned a quarter; None when the window is not
    of the kind this problem uses."""
    p, q, r = _gram(M)
    roots = _whole_roots(p, q, r)
    if q == 0 or roots is None or roots[1] < 2 or TYPED[0] in roots:
        return None
    l1, l2 = roots
    w1 = _primitive([q, l1 - p])
    if 0 in w1 or abs(w1[0]) == abs(w1[1]) or max(map(abs, w1)) > ARROW:
        return None
    w2 = [-w1[1], w1[0]]
    assert _times([[p, q], [q, r]], w1) == [l1 * x for x in w1] and _times([[p, q], [q, r]], w2) == [l2 * x for x in w2]
    return {"p": p, "q": q, "r": r, "l1": l1, "l2": l2, "w1": w1, "w2": w2, "n": _dot(w1, w1)}


_POOL = None


def _pool() -> dict:
    """{"A": {kind: [windows]}, "B": {kind: [windows]}}: every window of each role, up to the order
    of its pixels and the sign of each gradient (`_draw` chooses those), by kind."""
    global _POOL
    if _POOL is not None:
        return _POOL
    out = {"A": {}, "B": {}}
    box = range(-ENTRY_B, ENTRY_B + 1)
    rows = sorted({_canon((a, b)) for a in box for b in box if (a, b) != (0, 0)})
    for g in itertools.combinations(rows, 3):
        if any(a[0] * b[1] == a[1] * b[0] for a, b in itertools.combinations(g, 2)):
            continue                                       # two gradients on one line
        if math.gcd(*(x for r in g for x in r)) > 1:
            continue                                       # a smaller window, with every number doubled or tripled
        k = _parts(g)
        if k is None or _gram_kind(k["p"], k["q"], k["r"]) in CONCEPT_KINDS:
            continue
        kind = _kind(g)
        if kind in TAKEN:
            continue
        ratio, big, zeros = Fraction(k["l1"], k["l2"]), max(abs(x) for r in g for x in r), sum(1 for r in g for x in r if x == 0)
        if MIN_RATIO_A <= ratio <= MAX_RATIO_A and big <= ENTRY_A and zeros <= 1 and k["l1"] * k["l2"] <= MAX_DET:
            out["A"].setdefault(kind, []).append([list(r) for r in g])
        if ratio >= MIN_RATIO_B and zeros <= 1:
            out["B"].setdefault(kind, []).append([list(r) for r in g])
    _POOL = out
    return out


# ------------------------------------------------------------------ the first window: checkpoints 1 and 2

def _window_a(A):
    """The rules of checkpoints 1 and 2 for a first window; its parts, or None."""
    k = _parts(A)
    if k is None:
        return None
    l1, l2, w1, w2, n = k["l1"], k["l2"], k["w1"], k["w2"], k["n"]
    s1, s2 = math.sqrt(l1), math.sqrt(l2)
    v1, v2 = _unit(w1), _unit(w2)
    a1 = _times(A, v1)
    cols = [[r[0] for r in A], [r[1] for r in A]]

    # ---- checkpoint 1: sigmas, v1 (either sign), a1 = A v1 (either sign)
    # wa_eigenvalues_not_rooted: the eigenvalues of A^T A typed for the singular values. Both are 2 at least
    if not _apart([l1, l2], [s1, s2]):
        return None
    # wa_column_lengths: the lengths of the two columns, the longer first, with e_1 or e_2 for v1 and that
    # column for A v1. The columns are not at a right angle (q is not 0), so no column is a singular direction
    lengths = sorted((_size(c) for c in cols), reverse=True)
    if not (_apart(lengths, [s1, s2]) and _apart_sign([1, 0], v1) and _apart_sign([0, 1], v1)):
        return None
    # wa_smaller_first: the two singular values in the other order, with v2 and A v2
    if not (_apart([s2, s1], [s1, s2]) and _apart_sign(v2, v1) and _apart_sign(_times(A, v2), a1)):
        return None
    # wa_not_normalised: the whole eigenvector w1 for v1, and A w1. w1.w1 is 5 at least
    if not (_apart_sign(w1, v1) and _apart_sign(_times(A, w1), a1)):
        return None
    # wa_longest_gradient: the direction of the longest gradient for v1. Checked for every pixel
    for g in A:
        if not (_apart_sign(_unit(g), v1) and _apart_sign(_times(A, _unit(g)), a1)):
            return None
    # wa_mean_gradient, wa_mean_gradient_one_side: the direction of the sum (or the mean) of the three
    # gradients for v1, as they are, and with each one turned to the side of the longest
    for m in _sums(A):
        if m == [0, 0] or not (_apart_sign(_unit(m), v1) and _apart_sign(_times(A, _unit(m)), a1)):
            return None
    # wa_unit_image: A v1 made a unit vector (u1). sigma_1 is not 1
    if not _apart_sign([x / s1 for x in a1], a1):
        return None
    # wa_v_read_as_row: v1 read off the first row of V = [v1 v2], which is (x, -y): its mirror image
    mirrored = _unit([w1[0], -w1[1]])
    if not (_apart_sign(mirrored, v1) and _apart_sign(_times(A, mirrored), a1)):
        return None
    # wa_entries_swapped: the two entries of v1 exchanged. Their sizes differ (`_parts`)
    if not _apart_sign([v1[1], v1[0]], v1):
        return None

    # ---- checkpoint 2: A1 = (A v1) v1^T, and its share l1 / (l1 + l2)
    Aw = _times(A, w1)
    A1 = [[Fraction(x * y, n) for y in w1] for x in Aw]
    rest = [[Fraction(a) - b for a, b in zip(ra, rb)] for ra, rb in zip(A, A1)]
    kept = Fraction(l1, l1 + l2)
    if kept == TYPED[1]:
        return None
    # wa_weaker_layer: the layer of sigma_2, A - A1, and its share
    if not (_apart(rest, A1) and _apart(1 - kept, kept)):
        return None
    # wa_layer_without_sigma: u1 v1^T, the layer without its strength; its six squares add up to 1
    if not (_apart([[x / s1 for x in r] for r in A1], A1) and _apart(Fraction(1, l1 + l2), kept)):
        return None
    # wa_not_normalised: A w1 w1^T with the whole eigenvector, w1.w1 times too large
    if not _apart([[n * x for x in r] for r in A1], A1):
        return None
    # wa_share_not_squared (sigma_1 / (sigma_1 + sigma_2)), wa_share_of_lengths (|A1| / |A|, the root
    # of the share), wa_lost_not_kept (the share of the other layer)
    if not all(_apart(x, kept) for x in (s1 / (s1 + s2), math.sqrt(kept), 1 - kept)):
        return None
    # wa_longest_gradient_edge: every gradient moved onto the line of the longest one. Checked for
    # every pixel. (Its share, computed honestly, is a little under the right one: the matrix is its miss.)
    for g in A:
        gg = _dot(g, g)
        if not _apart([[Fraction(_dot(r, g) * x, gg) for x in g] for r in A], A1):
            return None
    # wa_shorter_column_dropped: the shorter column set to 0 (the columns differ in length, or w1 would
    # lie on a diagonal), and the share of the longer column
    short = 0 if k["p"] < k["r"] else 1
    dropped = [[0 if j == short else x for j, x in enumerate(r)] for r in A]
    if not (_apart(dropped, A1) and _apart(Fraction(max(k["p"], k["r"]), k["p"] + k["r"]), kept)):
        return None
    # wa_row_and_column: the longest row times the longer column, divided by the entry where they cross
    # (the habit of a window of one layer). That entry is not 0, and the longest row is one row only
    sizes = [_dot(g, g) for g in A]
    top = sizes.index(max(sizes))
    if sizes.count(max(sizes)) > 1 or A[top][1 - short] == 0:
        return None
    cross = [[Fraction(r[1 - short] * x, A[top][1 - short]) for x in A[top]] for r in A]
    if not _apart(cross, A1):
        return None
    # wa_v_read_as_row: A v v^T with the mirror image of v1
    m = [w1[0], -w1[1]]
    if not _apart([[Fraction(_dot(r, m) * x, n) for x in m] for r in A], A1):
        return None

    # A+ = adj(A^T A) A^T / det
    det = l1 * l2
    Ap = [[Fraction(k["r"] * r[0] - k["q"] * r[1], det) for r in A], [Fraction(k["p"] * r[1] - k["q"] * r[0], det) for r in A]]
    if max(x.denominator for x in _flat(Ap)) > MAX_DEN_PINV or any(abs(x) == TYPED[1] for x in _flat([Ap, A1])):
        return None
    return {**k, "A1": A1, "Ap": Ap, "Aw": Aw, "det": det}


# ------------------------------------------------------------------ a frame of the first window: checkpoint 3

def _solve2(M, r):
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if det == 0:
        return None
    return [Fraction(M[1][1] * r[0] - M[0][1] * r[1], det), Fraction(M[0][0] * r[1] - M[1][0] * r[0], det)]


def _gap2(p, q):
    return (Fraction(p[0]) - q[0]) ** 2 + (Fraction(p[1]) - q[1]) ** 2


def _flow_ok(f, den) -> bool:
    """An asked flow: no entry 0, two sizes, small entries with small denominators."""
    return (0 not in f and abs(f[0]) != abs(f[1]) and max(abs(x) for x in f) <= MAX_FLOW
            and max(x.denominator for x in f) <= den)


def _frame(A, k, b):
    """The rules of checkpoint 3 for the readings b; the two flows, or None."""
    l1, w1, w2, n, Ap, det = k["l1"], k["w1"], k["w2"], k["n"], k["Ap"], k["det"]
    cols = [[r[0] for r in A], [r[1] for r in A]]
    if any(all(b[i] * c[j] == b[j] * c[i] for i in range(3) for j in range(3)) for c in cols):
        return None
    f = _times(Ap, b)
    c = _dot(k["Aw"], b)                                   # A w1 . b
    f1 = [Fraction(x * c, n * l1) for x in w1]             # A1+ b = v1 (u1 . b) / sigma_1
    if not (_flow_ok(f, MAX_DEN) and _flow_ok(f1, MAX_DEN_EDGE)) or max(x.denominator for x in f) < MIN_DEN:
        return None
    if _gap2(f, f1) < MIN_MOVE ** 2 or _gap2(f1, (0, 0)) < MIN_MOVE ** 2:
        return None
    left = [y - _dot(r, f) for r, y in zip(A, b)]
    if 0 in left:
        return None
    # the three lines of the pixels: a triangle that a picture can show
    corners = [_solve2([A[i], A[j]], [b[i], b[j]]) for i, j in ((0, 1), (0, 2), (1, 2))]
    sides = [_gap2(corners[i], corners[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
    if min(sides) < MIN_SIDE ** 2 or max(sides) > MAX_SIDE ** 2 or max(abs(x) for q in corners for x in q) > MAX_FLOW + 2:
        return None

    At = [[r[0] for r in A], [r[1] for r in A]]
    # wa_transpose_for_pinv: A^T for A+, A^T b for the flow, A1^T b for the flow of the edge
    edge_t = [Fraction(x * c, n) for x in w1]              # A1^T b = v1 (A v1 . b)
    if not (_apart(At, Ap) and _apart(_times(At, b), f) and _apart(edge_t, f1)):
        return None
    # wa_determinant_left_out: adj(A^T A) A^T, the division by the determinant forgotten (it is 30 at least)
    if not (_apart([[det * x for x in r] for r in Ap], Ap) and _apart([det * x for x in f], f)):
        return None
    # wa_two_pixels_only: two equations solved exactly and the third left out, with the inverse of that
    # 2x2 block for A+. The leftovers are not 0, so no two lines cross at the least-squares flow
    if not all(_apart(q, f) for q in corners):
        return None
    # wa_sigma_once: v1 (A v1 . b) / sigma_1, the length of A v1 divided out once only
    s1 = math.sqrt(l1)
    if not _apart([float(x) * s1 for x in f1], f1):
        return None
    # wa_edge_transposed: A1^T b alone (A+ and A+ b right): checked above
    # wa_same_flow: A+ b typed for the edge as well; wa_part_along_the_edge: what A+ b has along v2
    if not (_apart(f, f1) and _apart([x - y for x, y in zip(f, f1)], f1)):
        return None
    # wa_any_edge_flow: a least-squares flow of the edge with one unknown set to 0. All of them have
    # w1 . f = c / l1; the shortest is along w1, and w1 has no entry 0
    level = Fraction(c, l1)
    if not (_apart([level / w1[0], 0], f1) and _apart([0, level / w1[1]], f1)):
        return None
    # wa_not_normalised: w1 (A w1 . b) / l1, without the two divisions by the length of w1
    if not _apart([n * x for x in f1], f1):
        return None
    return {"f": f, "f1": f1}


_SIDES = None


def _sides(A, k) -> list:
    """The right-hand sides a frame of this window may have, in a fixed order: no entry 0 or larger
    than CHANGE, not three times one number, and both flows with small entries and small
    denominators. Found with whole numbers, all at once (most right-hand sides fail here); `_frame`
    then checks every rule on the ones that are left."""
    global _SIDES
    if _SIDES is None:
        values = [v for v in range(-CHANGE, CHANGE + 1) if v]
        _SIDES = np.array([s for s in itertools.product(values, repeat=3) if len(set(s)) > 1], dtype=np.int64)
    S, det, n, l1 = _SIDES, k["det"], k["n"], k["l1"]
    tops = [S @ np.array([int(x * det) for x in row], dtype=np.int64) for row in k["Ap"]]     # A+ b = tops / det
    keep = np.abs(tops[0]) != np.abs(tops[1])
    for t in tops:
        keep &= (t != 0) & (det // np.gcd(det, np.abs(t)) <= MAX_DEN) & (np.abs(t) <= MAX_FLOW * det)
    c = S @ np.array(k["Aw"], dtype=np.int64)                                                 # A1+ b = w1 c / (n l1)
    for x in k["w1"]:
        keep &= (c != 0) & ((n * l1) // np.gcd(n * l1, np.abs(x * c)) <= MAX_DEN_EDGE) & (np.abs(x * c) <= MAX_FLOW * n * l1)
    dens = [det // np.gcd(det, np.abs(t)) for t in tops]
    keep &= np.maximum(*dens) >= MIN_DEN
    # the triangle of the three lines, in whole numbers: a corner is (X, Y) / D
    corners = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        D = A[i][0] * A[j][1] - A[i][1] * A[j][0]
        X, Y = S[:, i] * A[j][1] - S[:, j] * A[i][1], A[i][0] * S[:, j] - A[j][0] * S[:, i]
        keep &= (np.abs(X) <= (MAX_FLOW + 2) * abs(D)) & (np.abs(Y) <= (MAX_FLOW + 2) * abs(D))
        corners.append((X, Y, D))
    for (X1, Y1, D1), (X2, Y2, D2) in ((corners[0], corners[1]), (corners[0], corners[2]), (corners[1], corners[2])):
        top = (X1 * D2 - X2 * D1) ** 2 + (Y1 * D2 - Y2 * D1) ** 2      # the side squared is top / (D1 D2)^2
        den = (D1 * D2) ** 2
        keep &= (top * MIN_SIDE.denominator ** 2 >= MIN_SIDE.numerator ** 2 * den)
        keep &= (top * MAX_SIDE.denominator ** 2 <= MAX_SIDE.numerator ** 2 * den)
    return S[keep].tolist()


# ------------------------------------------------------------------ the second window: checkpoints 4 and 5

def _window_b(B):
    """The rules of checkpoint 4 for a second window; its parts, or None."""
    k = _parts(B)
    if k is None:
        return None
    m1, m2, w1, w2 = k["l1"], k["l2"], k["w1"], k["w2"]
    d, v1 = _unit(w2), _unit(w1)
    miss = _times(B, d)
    if m1 == TYPED[0] * m2:
        return None
    # wa_largest_singular_vector: the flow that is read strongest, and its readings
    if not (_apart_sign(v1, d) and _apart_sign(_times(B, v1), miss)):
        return None
    # wa_not_unit: the whole eigenvector w2 for d, and B w2
    if not (_apart_sign(w2, d) and _apart_sign(_times(B, w2), miss)):
        return None
    # wa_across_one_gradient: one gradient turned by a right angle, made a unit vector: the flow that
    # this one pixel does not read at all. Checked for every pixel
    for g in B:
        across = _unit([-g[1], g[0]])
        if not (_apart_sign(across, d) and _apart_sign(_times(B, across), miss)):
            return None
    # wa_across_the_mean_gradient, wa_across_the_mean_one_side: the same with the sum of the three
    # gradients, as they are, and with each one turned to the side of the longest
    for m in _sums(B):
        if m == [0, 0]:
            return None
        across = _unit([-m[1], m[0]])
        if not (_apart_sign(across, d) and _apart_sign(_times(B, across), miss)):
            return None
    # wa_one_entry_fixed: ordinary least squares with one entry of d fixed to 1, then made a unit vector
    for fixed in (_unit([-k["q"], k["p"]]), _unit([k["r"], -k["q"]])):
        if not (_apart_sign(fixed, d) and _apart_sign(_times(B, fixed), miss)):
            return None
    # wa_v_read_as_row: d read off a row of V = [v1 v2]: its mirror image
    mirrored = _unit([w2[0], -w2[1]])
    if not (_apart_sign(mirrored, d) and _apart_sign(_times(B, mirrored), miss)):
        return None
    # wa_unit_miss: B d made a unit vector. Its length is the root of 2 at least
    if not _apart_sign([x / math.sqrt(m2) for x in miss], miss):
        return None
    # wa_entries_swapped: the two entries of d exchanged
    if not _apart_sign([d[1], d[0]], d):
        return None
    return k


def _fourth(B, k, g):
    """The rules of checkpoint 5 for the fourth pixel g; True when all hold."""
    m1, m2 = k["l1"], k["l2"]
    if 0 in g or any(g[0] * r[1] == g[1] * r[0] for r in B):
        return False
    B4 = [list(r) for r in B] + [list(g)]
    roots = _whole_roots(*_gram(B4))
    if roots is None or _gram(B4)[1] == 0 or TYPED[0] in roots or roots[0] == TYPED[0] * roots[1]:
        return False
    n1, n2 = roots
    # the two eigenvalues differ, and the new pixel repairs the window: its ratio is half at most
    if not MIN_RATIO_4 <= Fraction(n1, n2) <= Fraction(m1, m2) / REPAIR:
        return False
    kB, k4 = math.sqrt(m1 / m2), math.sqrt(n1 / n2)
    worst = [1 / math.sqrt(m2), 1 / math.sqrt(n2)]

    def columns(M):
        p, _, r = _gram(M)
        return math.sqrt(max(p, r) / min(p, r))

    def rows(M):
        sizes = [_dot(r, r) for r in M]
        return math.sqrt(max(sizes) / min(sizes))

    # wa_eigenvalues_not_rooted: the ratio of the eigenvalues of M^T M for kappa, and 1 / eigenvalue for the change
    if not (_apart(m1 / m2, kB) and _apart(n1 / n2, k4) and _apart(1 / m2, worst[0]) and _apart(1 / n2, worst[1])):
        return False
    # wa_ratio_of_column_lengths, wa_ratio_of_gradient_lengths: the longer column over the shorter, the
    # longest gradient over the shortest
    if not (_apart(columns(B), kB) and _apart(columns(B4), k4) and _apart(rows(B), kB) and _apart(rows(B4), k4)):
        return False
    # wa_smallest_over_largest: kappa upside down, and the noise divided by the largest singular value
    if not (_apart(1 / kB, kB) and _apart(1 / k4, k4) and _apart(1 / math.sqrt(m1), worst[0]) and _apart(1 / math.sqrt(n1), worst[1])):
        return False
    # wa_fourth_pixel_ignored: the numbers of B typed for the window of four pixels as well
    if not (_apart(kB, k4) and _apart(worst[0], worst[1])):
        return False
    # wa_noise_multiplied (the noise times the largest singular value), wa_worst_is_kappa (kappa typed
    # for the change), wa_noise_unchanged (1 and 1)
    for wrong in ([math.sqrt(m1), math.sqrt(n1)], [kB, k4], [1, 1]):
        if not (_apart(wrong[0], worst[0]) and _apart(wrong[1], worst[1])):
            return False
    return True


# ------------------------------------------------------------------ drawing the thirty together

def _mirrored(dice, g):
    """A window of the pool with its pixels in a random order and each gradient turned round or not."""
    rows = dice.shuffled(g)
    return [[x * s for x in r] for r, s in ((r, dice.pick([1, -1])) for r in rows)]


_PASSES = {}


def _passes(rules, g) -> bool:
    """Whether a window of the pool passes the rules of its checkpoints as it stands there. Nearly
    all of those rules hold or fail for all its mirror images alike, so a window that fails is not
    tried in other orders; `_draw` still checks the window it takes."""
    key = (rules.__name__, str(g))
    if key not in _PASSES:
        _PASSES[key] = rules(g) is not None
    return _PASSES[key]


def _leans(w) -> int:
    """0 when the two entries of the direction have one sign (it leans down to the right, y is down), else 1."""
    return 0 if w[0] * w[1] > 0 else 1


def _first(dice, index, seen):
    """A first window and its frame for variant `index`."""
    pool = _pool()["A"]

    def times(kind):
        return sum(1 for j in range(SAME_KIND) if ("A", kind, j) in seen)

    def pair(kind):
        k = _parts(pool[kind][0])
        return ("A squares", k["l1"], k["l2"])

    def shared(kind):
        return sum(1 for key in seen if key[:3] == pair(kind))

    # a kind that no variant has yet first, then one whose singular values few variants have
    for kind in sorted(dice.shuffled(sorted(pool)), key=lambda kind: (times(kind), shared(kind))):
        if times(kind) == SAME_KIND:
            continue
        for g in dice.shuffled(pool[kind]):
            # a kind that comes a second time comes with its columns exchanged, or one of them with the other sign
            if _leans(_parts(g)["w1"]) != index % 2 or ("A look", kind, str(g)) in seen or not _passes(_window_a, g):
                continue
            for _ in range(4):
                A = _mirrored(dice, g)
                k = _window_a(A)
                if k is None:
                    continue
                for b in dice.shuffled(_sides(A, k)):
                    got = _frame(A, k, b)
                    if got is None:
                        continue
                    keys = {("flow", tuple(sorted(abs(x) for x in got["f"]))), ("edge flow", tuple(sorted(abs(x) for x in got["f1"])))}
                    if keys & seen:
                        continue
                    seen.update(keys | {("A", kind, times(kind)), ("A look", kind, str(g)), (*pair(kind), index)})
                    return A, b
    raise RuntimeError(f"svd-gate: no first window is left for variant {index}")


def _second(dice, index, seen, A):
    """A second window and its fourth pixel for variant `index`, whose first window is A."""
    pool = _pool()["B"]
    ka = _parts(A)

    def shared(kind):
        k = _parts(pool[kind][0])
        return sum(1 for key in seen if key[:3] == ("B squares", k["l1"], k["l2"]))

    for kind in sorted(dice.shuffled(sorted(pool)), key=shared):
        kb = _parts(pool[kind][0])
        if ("B", kind) in seen or kb["l1"] * ka["l2"] < EDGIER * kb["l2"] * ka["l1"]:
            continue
        for g in dice.shuffled(pool[kind]):
            if _leans(_parts(g)["w2"]) != (index // 2) % 2 or not _passes(_window_b, g):
                continue
            for _ in range(4):
                B = _mirrored(dice, g)
                k = _window_b(B)
                if k is None:
                    continue
                box = [x for x in range(-ENTRY_G, ENTRY_G + 1) if x]
                for pixel in dice.shuffled([[x, y] for x in box for y in box]):
                    four = ("four", k["l1"], k["l2"], _whole_roots(*_gram(B + [pixel])))
                    if four not in seen and _fourth(B, k, pixel):
                        seen.update([("B", kind), ("B squares", k["l1"], k["l2"], index), four])
                        return B, pixel
    raise RuntimeError(f"svd-gate: no second window is left for variant {index}")


def _checks(variants):
    """The fixed numbers of the pages are no variant's."""
    root, fraction = TYPED
    for v in variants:
        ka, kb = _window_a(v["A"]), _parts(v["B"])
        gg = _dot(v["g"], v["g"])
        whole = [ka["l1"], ka["l2"], ka["n"], kb["l1"], kb["l2"], kb["n"], kb["l2"] + gg]
        assert root not in whole, "sqrt(19) is an answer of a variant"
        flows = _frame(v["A"], ka, v["b"])
        assert all(abs(x) != fraction for x in _flat([ka["Ap"], ka["A1"], flows["f"], flows["f1"]])), "11/17 is an answer of a variant"
        assert ka["l2"] * kb["l1"] >= EDGIER * ka["l1"] * kb["l2"]
        assert root * kb["l2"] != kb["l1"], "sqrt(19) is the condition number of a variant"
        assert len({str(v["A"]), str(v["B"])}) == 2


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        dice, seen, out = _Dice(SEED), set(), []
        for i in range(COUNT):
            A, b = _first(dice, i, seen)
            B, g = _second(dice, i, seen, A)
            out.append({"A": A, "b": b, "B": B, "g": g})
        _checks(out)
        _ALL = out
    return _ALL[index]
