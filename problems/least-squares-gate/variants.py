"""Variants of least-squares-gate (F-011): one window of an optical-flow tracker per attempt.

The window has three pixels. Pixel i has a gradient (I_x, I_y), row i of `g`, and in every frame a
change of brightness I_t; it gives the equation I_x u + I_y v = -I_t for the flow f = (u, v). All the
pixels together are A f ~ b: A is `g`, and b is minus the list of the I_t. The window stays, and the
changes are new in every frame: `first`, `second`, `third` and `later` are the I_t of four frames.

    checkpoint 1   the least-squares flow of `first`, its leftovers b - A f and the sum of their squares
    checkpoint 2   the matrix P that projects onto the columns of A, and for `second` the part of b
                   that no flow explains, b - P b
    checkpoint 3   the pages show the factors of A = Q R (Gram-Schmidt, the first column first). For
                   `third`: c = Q^T b, the flow from R f = c, and |b|^2 - |c|^2
    checkpoint 4   for `later`: the flow when pixel `heavy` (an index, 0 to 2) counts `w` times, and,
                   with every pixel counting once, the flow damped with `lam` towards `prior`,
                   (A^T A + lam I) f = A^T b + lam prior

How the numbers stay exact. A is Q R read backwards: Q has orthonormal columns with entries over one
denominator d (3, 7 or 9) and R is upper triangular with whole entries, r11 = d and a positive
diagonal. So A is whole, its first column has the length d, and the plane of its columns has a whole
normal n with n.n = d^2: P = I - n n^T / d^2 has entries over d^2. The right-hand side b of the
first three frames is whole with n.b = d m for a whole m that is not 0. Then Q^T b is whole, the
least-squares flow has denominators that divide d r22, the leftover is (m / d) n, and the sum of its
squares is m^2. `later` is another kind: it is kept when the weighted and the damped flow have small
denominators (its plain flow is only shown, on an after page).

What the index decides, so that every mode gets its share of the 30 variants:

- index % 3: the pixel that counts more in checkpoint 4 (the next pixel, should no free plane give a
  variant with that one; no variant needs it today);
- `_den(index)`: the denominator of Q. 7 on ten variants, 9 on nineteen, 3 on one. The practice
  problem *What a Fit Can Reach* uses eleven of the twelve planes over 3, twelve of the 24 over 7 and
  seven of the 36 over 9, and the gate takes none of its planes (PRACTICE), so that no P of the gate is
  a P that a learner has met there. That leaves one plane over 3 and twelve over 7.
- the weight of that pixel is 2, 3 or 4, but not freely: the weighted flow has small denominators
  only for a few weights, which depend on d and on the size of the entry of n at the heavy pixel
  (WEIGHTS). A variant tries the weight FIRST[d][(index // 3) % ...] first, and `_plan` gives it a
  plane on which that weight can work when one is free. 4 comes most often.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the plane of the columns (so no two share P, nor a window); at most
SAME_WINDOW share a window up to the order of its pixels and the signs of its rows and columns (few
windows have whole factors, good conditioning and small entries at once: seventeen come up); no two
share, up to signs, the flow of checkpoint 1, the flow of checkpoint 3, or the pair of flows of
checkpoint 4; the damping is one that few variants have. The `rng` of `make` is not used.

A variant is kept only when nothing is degenerate and every wrong answer of every checkpoint misses
the reference by more than GAP times the form's tolerance in the field it gets wrong; the rule for
each stands next to its name below. The rules that shape the data:

- the window: no entry of a gradient is 0, and none is larger than ENTRY; the columns are not
  orthogonal (r12 is not 0: on orthogonal columns "project on each column and add" is right, and
  R would be diagonal); r22 is at most MAX_R22; the two eigenvalues of A^T A differ by a factor between
  MIN_RATIO and MAX_RATIO (on a multiple of I "solve, then divide by 1 + lam" would be right; a long
  thin one is a window on an edge, whose lines the pictures cannot show); over 3, the second column
  has an entry of 4 or more (a window of *When the Data Cannot Decide* has none).
- a frame: no I_t is 0 and none is larger than CHANGE, and the three are not one number; no
  right-hand side of a variant is a multiple of another; the three lines of the pixels form a
  triangle that a picture can show (frames 1, 3 and 4 are drawn: its sides lie between MIN_SIDE and
  MAX_SIDE, and in frames 1 and 3 its shortest side is at least one part in SHARE_SIDE of the width
  of the picture, which also holds the origin); no entry of an asked flow is 0, its two entries
  differ in size, and a flow has entries of at most MAX_FLOW with denominators of at most MAX_DEN; a
  leftover of a plain fit is at most MAX_LEFT, like noise.
- the three sizes of m of frames 1, 2 and 3 differ, so the leftovers of checkpoint 1, the leftover
  of checkpoint 2 and the number of checkpoint 3 cannot be copied from one another; in frame 1 the
  size of m is at least 2 (with 1 the sum of squares is 1, and so is its square root).
- frames 2 and 3, which are drawn in space: b is at least MIN_SIDE_B long, and its leftover is
  between MIN_OFF (frame 2) or MIN_SHARE (frame 3) and MAX_OFF of its length.
- frame 4: n.b is not 0; the plain flow, the weighted flow, the damped flow and the prior lie at
  least MIN_MOVE apart, each from each, and within MAX_SPREAD of one another; the pictures of the
  after page tell the plain flow from the weighted and from the damped one, and the damped one from
  the prior (one part in SHARE_MARK of their width); no entry of the prior is 0; lam is at least 2
  (lam squared is then another number).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later (verify then says whether a rule is missing). It holds givens only; what the pages show of
the answers is worked out in figures.py (`show`), and each ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261229
TOLERANCE = Fraction(1, 10000)   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100                        # a wrong number misses by more than GAP times that

ENTRY = 9                        # largest size of an entry of a gradient; none is 0
MAX_R22 = 8                      # largest r22
MIN_RATIO, MAX_RATIO = Fraction(2), Fraction(14)   # the larger eigenvalue of A^T A over the smaller
CHANGE = 9                       # largest size of I_t; none is 0
MAX_DEN = 9                      # largest denominator of an entry of an asked flow
MAX_FLOW = 4                     # largest size of an entry of a flow
MIN_SIDE, MAX_SIDE = Fraction(2, 5), Fraction(5)   # the triangle of the three lines: its shortest and its longest side
SHARE_SIDE = 18                  # a side of that triangle is at least one part in this many of the width of its picture
SHARE_MARK = 30                  # and two marks that a picture tells apart, one part in this many
MAX_M = 5                        # largest size of m = n.b / d
MAX_LEFT = Fraction(18, 5)       # largest size of a leftover of a plain fit
MIN_OFF, MAX_OFF = Fraction(1, 4), Fraction(17, 20)   # frame 2: |e| / |b| lies between these
MIN_SIDE_B = 6                   # frames 2 and 3: b is at least this long (it is drawn beside the columns of A)
MIN_SHARE = Fraction(1, 4)       # frame 3: |e| / |b| is at least this (and at most MAX_OFF)
# the weights that the heavy pixel may get: by the denominator of Q, then by the size of the entry
# of the normal at that pixel (the weighted flow has small denominators for no other weight up to 4)
WEIGHTS = {3: {2: [2, 4], 1: [4, 3]}, 7: {6: [3, 4], 2: [4]}, 9: {8: [2, 3, 4], 4: [4], 1: [2]}}
FIRST = {3: [2], 7: [3, 4], 9: [2, 4, 3]}   # the weight a variant tries first, by (index // 3)
DAMPS = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20]   # the damping of checkpoint 4
PRIOR = 3                        # largest size of an entry of the prior; none is 0
MIN_MOVE = Fraction(1, 4)        # flows that a picture tells apart lie at least this far apart
MAX_SPREAD = Fraction(9, 2)      # and the flows and the prior of frame 4 at most this far
SAME_WINDOW = 4                  # at most this many variants share a window up to the order and the signs of its rows and columns
LATER_TRIES = 60                 # right-hand sides tried for frame 4, among those whose weighted flow has small denominators

# the planes of the columns in *What a Fit Can Reach*, each by its whole normal (first entry
# positive). Written out, so that this file reads no other problem.
PRACTICE = {
    (1, -2, -2), (1, -2, 2), (1, 2, 2), (2, -2, -1), (2, -2, 1), (2, -1, -2), (2, -1, 2), (2, 1, -2), (2, 1, 2),
    (2, 2, -1), (2, 2, 1), (2, -6, -3), (2, -3, -6), (2, -3, 6), (2, 3, -6), (2, 6, -3), (3, -6, 2), (3, -2, -6),
    (6, -3, 2), (6, -2, -3), (6, -2, 3), (6, 2, -3), (6, 2, 3), (4, -7, -4), (4, -4, 7), (4, -1, -8), (4, -1, 8),
    (7, -4, -4), (7, 4, 4), (8, 4, -1),
}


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


# ------------------------------------------------------------------ helpers, exact

def _dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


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
    return any(abs(float(w) - float(r)) > float(GAP * TOLERANCE) * (1 + abs(float(r)))
               for w, r in zip(_flat(wrong), _flat(right), strict=True))


def _light(values, den) -> bool:
    return all(Fraction(v).denominator <= den for v in _flat(values))


def _outer(u, v, over=1):
    return [[Fraction(x) * y / over for y in v] for x in u]


def _times(M, v):
    return [_dot(r, v) for r in M]


def _less(u, v):
    return [Fraction(x) - y for x, y in zip(u, v)]


def _eye_less(M):
    """I - M."""
    return [[(1 if i == j else 0) - M[i][j] for j in range(len(M))] for i in range(len(M))]


def _product(M, N):
    return [[_dot(r, c) for c in zip(*N)] for r in M]


def _solve(N, r):
    """The solution of a 2x2 system, or None when it has none or many."""
    det = N[0][0] * N[1][1] - N[0][1] * N[1][0]
    if det == 0:
        return None
    return [Fraction(N[1][1] * r[0] - N[0][1] * r[1], det), Fraction(N[0][0] * r[1] - N[1][0] * r[0], det)]


def _system(g, b, weights=(1, 1, 1), lam=0, prior=(0, 0)):
    """The two sides of (A^T W A + lam I) f = A^T W b + lam prior."""
    N = [[sum(w * r[i] * r[j] for w, r in zip(weights, g)) + (lam if i == j else 0) for j in range(2)] for i in range(2)]
    r = [sum(w * row[i] * y for w, row, y in zip(weights, g, b)) + lam * prior[i] for i in range(2)]
    return N, r


def _triangle(g, b):
    """The three points where two of the three lines g_i . f = b_i cross."""
    return [_solve([g[i], g[j]], [b[i], b[j]]) for i, j in ((0, 1), (0, 2), (1, 2))]


def _drawable(g, S):
    """For every right-hand side of the rows of S, whether a picture can show the three lines: a
    triangle that is neither a point nor huge (its sides between MIN_SIDE and MAX_SIDE). In whole
    numbers: a corner is (X, Y) / D, and the square of a side is compared as a fraction."""
    corners = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        D = g[i][0] * g[j][1] - g[i][1] * g[j][0]
        corners.append((S[:, i] * g[j][1] - S[:, j] * g[i][1], g[i][0] * S[:, j] - g[j][0] * S[:, i], D))
    keep = np.ones(len(S), dtype=bool)
    for (X1, Y1, D1), (X2, Y2, D2) in ((corners[0], corners[1]), (corners[0], corners[2]), (corners[1], corners[2])):
        top = (X1 * D2 - X2 * D1) ** 2 + (Y1 * D2 - Y2 * D1) ** 2      # the side squared is top / (D1 D2)^2
        den = (D1 * D2) ** 2
        keep &= (top * MIN_SIDE.denominator ** 2 >= MIN_SIDE.numerator ** 2 * den)
        keep &= (top * MAX_SIDE.denominator ** 2 <= MAX_SIDE.numerator ** 2 * den)
    return keep


def _gap2(p, q):
    """The square of the distance between two flows."""
    return (Fraction(p[0]) - q[0]) ** 2 + (Fraction(p[1]) - q[1]) ** 2


def _seen_apart(points, pairs, share: int) -> bool:
    """Whether a picture tells the two points of each pair apart: the picture holds the origin and
    all of `points`, with a margin, and a pair must be at least one part in `share` of its width
    apart (about 400 pixels wide, so 16 pixels for a share of 25)."""
    xs, ys = [Fraction(0)] + [Fraction(q[0]) for q in points], [Fraction(0)] + [Fraction(q[1]) for q in points]
    span = max(max(xs) - min(xs), max(ys) - min(ys)) + 2
    return all(_gap2(p, q) * share * share >= span * span for p, q in pairs)


def _limit(g, b, heavy):
    """Where the weighted flow goes as the weight of the heavy pixel grows without end: the point of
    its line that the other two pixels like best."""
    gh, bh = g[heavy], b[heavy]
    qh = gh[0] * gh[0] + gh[1] * gh[1]
    start = [Fraction(bh * gh[0], qh), Fraction(bh * gh[1], qh)]
    along = [-gh[1], gh[0]]
    others = [i for i in range(3) if i != heavy]
    top = sum((b[i] - _dot(g[i], start)) * _dot(g[i], along) for i in others)
    t = top / sum(_dot(g[i], along) ** 2 for i in others)
    return [start[0] + t * along[0], start[1] + t * along[1]]


def _flow_ok(f) -> bool:
    """An asked flow: no entry 0, two sizes, small entries with small denominators."""
    return (0 not in f and abs(f[0]) != abs(f[1]) and _light(f, MAX_DEN) and max(abs(x) for x in f) <= MAX_FLOW)


# ------------------------------------------------------------------ the windows

def _windows() -> dict:
    """{d: [(g, r12, r22, n)]}: every whole 3x2 matrix A = [a1 a2] with entries up to ENTRY, none 0,
    whose Gram-Schmidt factors are a Q with entries over d (3, 7 or 9) and a whole R with r11 = d;
    n is the whole normal of the plane of the columns, n.n = d^2, its first entry positive."""
    out = {3: [], 7: [], 9: []}
    box = [v for v in range(-ENTRY, ENTRY + 1) if v]
    for a1 in itertools.product(box, repeat=3):
        d = _root(sum(x * x for x in a1))
        if d not in out:
            continue
        for a2 in itertools.product(box, repeat=3):
            d12 = a1[0] * a2[0] + a1[1] * a2[1] + a1[2] * a2[2]
            if d12 % d or d12 == 0:          # r12 whole, and not 0: the columns are not orthogonal
                continue
            r12 = d12 // d
            rest = sum(y * y for y in a2) - r12 * r12
            r22 = _root(rest) if rest > 0 else None
            if not r22 or r22 > MAX_R22:
                continue
            n = _cross(a1, a2)
            k = math.gcd(*n)
            n = [x // k for x in n]
            if n[0] < 0:
                n = [-x for x in n]
            if sum(x * x for x in n) != d * d or tuple(n) in PRACTICE:
                continue
            trace, det = d * d + r12 * r12 + r22 * r22, (d * r22) ** 2
            # the ratio of the eigenvalues is at most K when trace^2 - 4 det <= (trace (K - 1) / (K + 1))^2
            spread = trace * trace - 4 * det
            if not (trace * (MIN_RATIO - 1) / (MIN_RATIO + 1)) ** 2 <= spread <= (trace * (MAX_RATIO - 1) / (MAX_RATIO + 1)) ** 2:
                continue
            if d == 3 and max(abs(y) for y in a2) < 4:
                continue
            out[d].append(([[x, y] for x, y in zip(a1, a2)], r12, r22, n))
    return out


_WINDOWS = None


# ------------------------------------------------------------------ the frames

def _plain(win, b):
    """What a whole right-hand side with n.b = d m gives: m, c = Q^T b, the flow and the leftover;
    None when n.b is no such number."""
    g, r12, r22, n, d = win
    nb = sum(x * y for x, y in zip(n, b))
    if nb == 0 or nb % d:
        return None
    m = nb // d
    a1, a2 = [r[0] for r in g], [r[1] for r in g]
    c1 = _dot(a1, b) / d
    c2 = (_dot(a2, b) - r12 * c1) / r22
    v = c2 / r22
    flow = [(c1 - r12 * v) / d, v]
    left = [Fraction(m * x, d) for x in n]
    return m, [c1, c2], flow, left


_SIDES = None


def _sides():
    """Every right-hand side a frame may have, as rows of whole numbers: no entry 0 or larger than
    CHANGE, and not three times the same number."""
    global _SIDES
    if _SIDES is None:
        values = [v for v in range(-CHANGE, CHANGE + 1) if v]
        S = np.array(list(itertools.product(values, repeat=3)), dtype=np.int64)
        _SIDES = S[~((S[:, 0] == S[:, 1]) & (S[:, 1] == S[:, 2]))]
    return _SIDES


def _plain_sides(win) -> tuple:
    """The right-hand sides with n.b = d m, m not 0 and at most MAX_M in size, and leftovers of at
    most MAX_LEFT, in a fixed order: those that frames 1 to 3 choose from. Then those of them whose
    least-squares flow may be asked (`_flow_ok`) and whose lines can be drawn (`_drawable`). Found with whole numbers, all at once: the flow
    is (c1 r22 - r12 c2, d c2) / (d r22), with c = Q^T b."""
    g, r12, r22, n, d = win
    S = _sides()
    nb = S @ np.array(n, dtype=np.int64)
    keep = (nb != 0) & (nb % d == 0) & (np.abs(nb) <= MAX_M * d) & (np.abs(nb) * max(abs(x) for x in n) * MAX_LEFT.denominator <= MAX_LEFT.numerator * d * d)
    S = S[keep]
    c1 = (S @ np.array([r[0] for r in g], dtype=np.int64)) // d
    c2 = (S @ np.array([r[1] for r in g], dtype=np.int64) - r12 * c1) // r22
    tops, den = (c1 * r22 - r12 * c2, d * c2), d * r22
    nice = (np.abs(tops[0]) != np.abs(tops[1]))
    for t in tops:
        nice &= (t != 0) & (den // np.gcd(den, np.abs(t)) <= MAX_DEN) & (np.abs(t) <= MAX_FLOW * den)
    return S.tolist(), S[nice & _drawable(g, S)].tolist()


def _first(win, b):
    """Frame 1, for checkpoint 1, from a right-hand side of `_plain_sides`."""
    g = win[0]
    m, c, flow, left = _plain(win, b)
    if abs(m) < 2 or not _flow_ok(flow):
        return None
    sse = m * m
    corners = _triangle(g, b)
    if not _seen_apart(corners + [flow], [(corners[0], corners[1]), (corners[0], corners[2]), (corners[1], corners[2])], SHARE_SIDE):
        return None
    # wa_two_pixels_only: the first two equations solved exactly, the third left out
    if not _apart(corners[0], flow):
        return None
    # wa_middle_of_crossings: the mean of the three points where two lines cross
    middle = [sum(q[i] for q in corners) / 3 for i in range(2)]
    if not _apart(middle, flow):
        return None
    # wa_nearest_to_lines: the flow that makes the squares of its distances to the three lines small, every
    # row scaled to a gradient of length 1: the same as the weights 1 / |g_i|^2
    if not _apart(_solve(*_system(g, b, [Fraction(1, _dot(r, r)) for r in g])), flow):
        return None
    # wa_sign_of_it: b = I_t, not -I_t: the opposite flow (the same sum of squares). No entry is 0: always apart
    if not _apart([-x for x in flow], flow):
        return None
    # wa_entries_swapped: v typed for u and u for v. The two differ in size: always apart
    if not _apart([flow[1], flow[0]], flow):
        return None
    # wa_leftover_sign: A f - b typed for the leftovers. None of them is 0: always apart
    if not _apart([-x for x in left], left):
        return None
    # wa_leftovers_not_squared: the sizes of the leftovers added up
    if not _apart(sum(abs(x) for x in left), sse):
        return None
    # wa_length_of_leftover: the square root of the sum. |m| is at least 2: always apart
    if not _apart(abs(m), sse):
        return None
    # wa_mean_of_squares: the sum divided by 3
    if not _apart(Fraction(sse, 3), sse):
        return None
    # wa_fitted_for_leftover: the squares of the fitted values A f added up, |c|^2
    if not _apart(_dot(c, c), sse):
        return None
    return {"b": b, "m": m, "flow": flow}


def _second(win, b, taken):
    """Frame 2, for checkpoint 2. `taken`: the sizes of m of the other frames."""
    g, r12, r22, n, d = win
    m, c, flow, e = _plain(win, b)
    if abs(m) in taken:
        return None
    if not MIN_OFF ** 2 <= _dot(e, e) / _dot(b, b) <= MAX_OFF ** 2 or _dot(b, b) < MIN_SIDE_B ** 2:
        return None
    p = _less(b, e)
    if 0 in p:
        return None
    a1, a2 = [r[0] for r in g], [r[1] for r in g]
    P = _eye_less(_outer(n, n, d * d))

    def misses(M):
        """A wrong projection matrix and the leftover that follows from it both miss."""
        return _apart(M, P) and _apart(_less(b, _times(M, b)), e)

    # wa_sum_of_separate_projections: the projection on a1 plus the projection on a2
    aa1, aa2 = _dot(a1, a1), _dot(a2, a2)
    if not misses([[x + y for x, y in zip(r, s)] for r, s in zip(_outer(a1, a1, aa1), _outer(a2, a2, aa2))]):
        return None
    # wa_not_inverted: A A^T, the middle factor left out
    At = [a1, a2]
    if not misses(_product(g, At)):
        return None
    # wa_det_forgotten: A adj(A^T A) A^T, the division by the determinant forgotten
    N = _product(At, g)
    if not misses(_product(_product(g, [[N[1][1], -N[0][1]], [-N[1][0], N[0][0]]]), At)):
        return None
    # wa_normal_not_divided: I - n n^T with n = a1 x a2, the division by n.n forgotten
    cross = _cross(a1, a2)
    if not misses(_eye_less(_outer(cross, cross))):
        return None
    # wa_first_column_only: the projection on a1 alone
    if not misses(_outer(a1, a1, aa1)):
        return None
    # wa_onto_the_normal: n n^T / n.n typed for P, the projection onto the normal; the fitted part typed for e
    if not (_apart(_outer(n, n, d * d), P) and _apart(p, e)):
        return None
    # wa_fit_for_leftover: P is right, P b typed for e
    if not _apart(p, e):
        return None
    # wa_leftover_sign: P b - b. No entry of the leftover is 0: always apart
    if not _apart([-x for x in e], e):
        return None
    # wa_other_frame: the leftover of frame 1. The sizes of m differ (`taken`): always apart
    return {"b": b, "m": m, "e": e}


def _third(win, b, taken, flows):
    """Frame 3, for checkpoint 3. `flows`: the asked flows of the other frames."""
    g, r12, r22, n, d = win
    m, c, flow, e = _plain(win, b)
    if abs(m) in taken:
        return None
    if 0 in c or abs(c[0]) == abs(c[1]) or not _flow_ok(flow) or flow in flows:
        return None
    if not MIN_SHARE ** 2 <= _dot(e, e) / _dot(b, b) <= MAX_OFF ** 2 or _dot(b, b) < MIN_SIDE_B ** 2:     # the after page draws b, its fitted part and e as a triangle
        return None
    corners = _triangle(g, b)
    if not _seen_apart(corners + [flow], [(corners[0], corners[1]), (corners[0], corners[2]), (corners[1], corners[2])], SHARE_SIDE):
        return None
    left, bb, cc = m * m, _dot(b, b), _dot(c, c)
    a1, a2 = [r[0] for r in g], [r[1] for r in g]
    R = [[d, r12], [0, r22]]

    def back(M, r):
        """The solution of an upper triangular 2x2 system."""
        y = Fraction(r[1]) / M[1][1]
        return [(r[0] - M[0][1] * y) / M[0][0], y]

    # wa_normal_right_side: A^T b typed for Q^T b, the flow from R f = A^T b, and |b|^2 - |A^T b|^2
    Atb = [_dot(a1, b), _dot(a2, b)]
    if not (_apart(Atb, c) and _apart(back(R, Atb), flow) and _apart(bb - _dot(Atb, Atb), left)):
        return None
    # wa_multiplied_not_solved: f = R c
    if not _apart(_times(R, c), flow):
        return None
    # wa_frame_coordinates: c typed for the flow
    if not _apart(c, flow):
        return None
    # wa_factor_transposed: R^T f = c solved from the top
    top = c[0] / d
    if not _apart([top, (c[1] - r12 * top) / r22], flow):
        return None
    # wa_diagonal_only: f_i = c_i / r_ii, the entry above the diagonal forgotten
    if not _apart([c[0] / d, c[1] / r22], flow):
        return None
    # wa_lengths_not_squared: |b| - |c|
    if not _apart(math.sqrt(bb) - math.sqrt(cc), left):
        return None
    # wa_flow_for_coordinates: |b|^2 - |f|^2, the flow where its coordinates in the frame of Q belong
    if not _apart(bb - _dot(flow, flow), left):
        return None
    # wa_fitted_for_leftover: |c|^2, the squared length of the fitted part
    if not _apart(cc, left):
        return None
    # wa_square_of_difference: (|b| - |c|)^2 ... and wa_length_of_b: |b|^2 alone
    if not (_apart((math.sqrt(bb) - math.sqrt(cc)) ** 2, left) and _apart(bb, left)):
        return None
    # wa_other_frame: c, the flow and the number of frame 1. The flows differ (`flows`), and so do the sizes of m (`taken`)
    return {"b": b, "m": m, "flow": flow}


def _later_sides(win, heavy, w) -> list:
    """Every right-hand side of frame 4 whose weighted flow has small denominators, in a fixed
    order: found with whole numbers, all at once, since most right-hand sides fail here."""
    g, r12, r22, n, d = win
    weights = [w if i == heavy else 1 for i in range(3)]
    N = [[sum(k * r[i] * r[j] for k, r in zip(weights, g)) for j in range(2)] for i in range(2)]
    det = N[0][0] * N[1][1] - N[0][1] * N[1][0]
    S = _sides()
    nb = S @ np.array(n, dtype=np.int64)
    r = [S @ np.array([k * row[i] for k, row in zip(weights, g)], dtype=np.int64) for i in range(2)]
    tops = (N[1][1] * r[0] - N[0][1] * r[1], N[0][0] * r[1] - N[1][0] * r[0])
    keep = (nb != 0) & (np.abs(nb) * max(abs(x) for x in n) * MAX_LEFT.denominator <= MAX_LEFT.numerator * d * d)
    for t in tops:
        keep &= (t != 0) & (det // np.gcd(det, np.abs(t)) <= MAX_DEN)
    return S[keep & _drawable(g, S)].tolist()


def _later(rng, win, heavy, w, b, flows, used, fresh):
    """Frame 4, for checkpoint 4: for a right-hand side of `_later_sides`, the damping and the prior.
    `fresh(weighted, damped)` says whether no variant has these two flows yet."""
    g, r12, r22, n, d = win
    weights = [w if i == heavy else 1 for i in range(3)]
    plain = _solve(*_system(g, b))
    weighted = _solve(*_system(g, b, weights))
    if not _flow_ok(weighted) or weighted in flows or max(abs(x) for x in plain) > MAX_FLOW:
        return None
    if _dot(_less(weighted, plain), _less(weighted, plain)) < MIN_MOVE ** 2:
        return None
    corners, limit = _triangle(g, b), _limit(g, b, heavy)

    def other(ws):
        return _solve(*_system(g, b, ws))

    N0, r0 = _system(g, b)
    Nw, rw = _system(g, b, weights)
    wrong_w = [
        plain,                                                           # wa_unweighted
        other([w * w if i == heavy else 1 for i in range(3)]),           # wa_weights_squared: the row scaled by w
        _solve(Nw, r0),                                                  # wa_weight_on_left_only
        _solve(N0, rw),                                                  # wa_weight_on_right_only
        other([Fraction(1, w) if i == heavy else 1 for i in range(3)]),  # wa_weight_inverted
        other([w + 1 if i == heavy else 1 for i in range(3)]),           # wa_heavy_pixel_added: w more times, not w - 1
        other([w if i == (heavy + 1) % 3 else 1 for i in range(3)]),     # wa_next_pixel: the pixel after the heavy one
        other([1 if i == heavy else w for i in range(3)]),               # wa_other_pixels_weighted
        _solve(_system(g, b, [w * w if i == heavy else 1 for i in range(3)])[0], rw),   # wa_row_scaled_not_b: the heavy row of A times w, its b as it was
    ]
    if not all(x is not None and _apart(x, weighted) for x in wrong_w):
        return None

    priors = [(x, y) for x in range(-PRIOR, PRIOR + 1) for y in range(-PRIOR, PRIOR + 1) if x and y]
    P = np.array(priors, dtype=np.int64)
    for lam in sorted(rng.shuffled(DAMPS), key=lambda v: used.get(v, 0)):       # a damping that few variants have, first
        # with whole numbers, every prior at once: those whose damped flow has small denominators
        det = (N0[0][0] + lam) * (N0[1][1] + lam) - N0[0][1] * N0[1][0]
        sides = (r0[0] + lam * P[:, 0], r0[1] + lam * P[:, 1])
        tops = ((N0[1][1] + lam) * sides[0] - N0[0][1] * sides[1], (N0[0][0] + lam) * sides[1] - N0[1][0] * sides[0])
        light = np.abs(tops[0]) != np.abs(tops[1])
        for t in tops:
            light &= (t != 0) & (det // np.gcd(det, np.abs(t)) <= MAX_DEN) & (np.abs(t) <= MAX_FLOW * det)
        for prior in rng.shuffled([q for q, ok in zip(priors, light.tolist()) if ok]):
            Nd, rd = _system(g, b, lam=lam, prior=prior)
            damped = _solve(Nd, rd)
            if not _flow_ok(damped) or damped in flows or damped == weighted or not fresh(weighted, damped):
                continue
            marks = [plain, weighted, damped, prior]
            gaps = [_dot(_less(marks[i], marks[j]), _less(marks[i], marks[j])) for i in range(4) for j in range(i + 1, 4)]
            if min(gaps) < MIN_MOVE ** 2 or max(gaps) > MAX_SPREAD ** 2:
                continue
            # the pictures of the after page: the start and the dot of each path, and the prior
            if not _seen_apart(corners + marks + [limit], [(plain, weighted), (plain, damped), (damped, prior)], SHARE_MARK):
                continue
            every = [[N0[0][0] + lam, N0[0][1] + lam], [N0[1][0] + lam, N0[1][1] + lam]]
            wrong_d = [
                plain,                                                               # wa_not_damped
                _solve(Nd, r0),                                                      # wa_prior_dropped
                [x + y for x, y in zip(_solve(Nd, r0), prior)],                      # wa_prior_added_afterwards: damped towards (0, 0), then the prior added
                _solve(Nd, [r0[i] + prior[i] for i in range(2)]),                    # wa_prior_without_lambda
                _solve(*_system(g, b, lam=lam * lam, prior=prior)),                  # wa_lambda_squared
                _solve(every, rd),                                                   # wa_lambda_every_entry
                [x / (1 + lam) for x in plain],                                      # wa_shrink_afterwards
                [(x + lam * y) / (1 + lam) for x, y in zip(plain, prior)],           # wa_blend_afterwards
                _solve(Nd, [r0[i] - lam * prior[i] for i in range(2)]),              # wa_prior_subtracted
                _solve(*_system(g, b, weights, lam=lam, prior=prior)),               # wa_weight_kept
                _solve([[N0[0][0] - lam, N0[0][1]], [N0[1][0], N0[1][1] - lam]], rd),  # wa_lambda_subtracted
                [(x + y) / 2 for x, y in zip(plain, prior)],                         # wa_halfway
            ]
            if not all(x is not None and _apart(x, damped) for x in wrong_d):
                continue
            # wa_fields_swapped: each flow in the box of the other. The two lie MIN_MOVE apart: always apart
            return {"b": b, "lam": lam, "prior": list(prior), "flows": [weighted, damped]}
    return None


# ------------------------------------------------------------------ drawing the thirty together

def _shape(g) -> tuple:
    """A window up to the order of its pixels, the sign of a row (the same line) and the sign of a
    column (u or v counted the other way): the windows that give the same picture."""
    best = None
    for su in (1, -1):
        for sv in (1, -1):
            rows = tuple(sorted((su * a, sv * b) if su * a > 0 else (-su * a, -sv * b) for a, b in g))
            if best is None or rows < best:
                best = rows
    return best


def _flow_key(role: str, *flows) -> tuple:
    """The flows that one checkpoint asks, up to the signs of their entries."""
    return (role, *(abs(x) for f in flows for x in f))


def _den(index: int) -> int:
    """The denominator of Q on variant `index`: 7 on ten variants, 3 on one, 9 on the others."""
    if index % 5 in (0, 2) and index < 25:
        return 7
    return 3 if index == 16 else 9


def _weights(d: int, size: int, index: int) -> list:
    """The weights that the heavy pixel of variant `index` may get, its first choice first. `size`
    is the size of the entry of the normal at that pixel."""
    ways = WEIGHTS[d].get(size, [])
    first = FIRST[d][(index // 3) % len(FIRST[d])]
    return sorted(ways, key=lambda w: w != first)


def _plan(index: int, heavy: int, seen: set, bad: set):
    """A plane for variant `index`, whose heavy pixel is `heavy`, that leaves a plane for every later
    variant with the same denominator: each needs a plane of its own on which its heavy pixel (index
    % 3) can take a weight. Planes are tried in a fixed order; None when no plan is left."""
    d = _den(index)
    free = sorted({tuple(win[3]) for win in _WINDOWS[d]} - {k[1] for k in seen if k[0] == "plane"})
    later = [i for i in range(index, COUNT) if _den(i) == d]

    def place(k, used):
        if k == len(later):
            return []
        i = later[k]
        pixel = heavy if i == index else i % 3
        first = FIRST[d][(i // 3) % len(FIRST[d])]
        # the free planes, those on which variant i gets its first choice of weight first
        for n in sorted(free, key=lambda n: first not in WEIGHTS[d].get(abs(n[pixel]), [])):
            if n in used or (i, n) in bad or not _weights(d, abs(n[pixel]), i):
                continue
            rest = place(k + 1, used | {n})
            if rest is not None:
                return [n] + rest
        return None

    plan = place(0, frozenset())
    return plan[0] if plan else None


def _draw(rng, index: int, seen: set) -> dict:
    global _WINDOWS
    if _WINDOWS is None:
        _WINDOWS = _windows()
    d = _den(index)

    def frame(sides, make, role=None):
        """The first right-hand side, in a shuffled order, from which `make` gets a frame; with a
        `role`, a frame whose flow no variant has in that checkpoint, up to signs."""
        for b in rng.shuffled(sides):
            got = make(b)
            if got and (role is None or _flow_key(role, got["flow"]) not in seen):
                return got
        return None

    def search(heavy):
        """A variant whose heavy pixel is `heavy`, or None when no free plane gives one."""
        bad: set = set()
        while True:
            n = _plan(index, heavy, seen, bad)
            if n is None:
                return None

            def times(g):
                return sum(1 for k in range(SAME_WINDOW) if ("window", _shape(g), k) in seen)

            # a window that no variant has yet, first
            for g, r12, r22, normal in sorted(rng.shuffled([win for win in _WINDOWS[d] if tuple(win[3]) == n]), key=lambda win: times(win[0])):
                if times(g) == SAME_WINDOW:
                    continue
                win = (g, r12, r22, normal, d)
                sides, nice = _plain_sides(win)
                one = frame(nice, lambda b: _first(win, b), "flow 1")
                three = one and frame(nice, lambda b: _third(win, b, {abs(one["m"])}, [one["flow"]]), "flow 3")
                if not three:
                    continue
                for w in _weights(d, abs(n[heavy]), index):
                    four = None
                    used = {lam: sum(1 for k in seen if k[:2] == ("lam", lam)) for lam in DAMPS}
                    for b in rng.shuffled(_later_sides(win, heavy, w))[:LATER_TRIES]:
                        four = _later(rng, win, heavy, w, b, [one["flow"], three["flow"]], used,
                                      lambda *flows: _flow_key("flows 4", *flows) not in seen)
                        if four:
                            break
                    two = four and frame(sides, lambda b: _second(win, b, {abs(one["m"]), abs(three["m"])}))
                    if not two:
                        continue
                    # four different frames: no right-hand side is a multiple of another
                    sides4 = [x["b"] for x in (one, two, three, four)]
                    if any(_cross(sides4[i], sides4[j]) == [0, 0, 0] for i in range(4) for j in range(i + 1, 4)):
                        continue
                    flows = [one["flow"], three["flow"], *four["flows"]]
                    if len({_flow_key("", x) for x in flows}) < 4:
                        continue
                    seen.update([_flow_key("flow 1", flows[0]), _flow_key("flow 3", flows[1]), _flow_key("flows 4", *flows[2:])])
                    seen.update([("plane", n), ("window", _shape(g), times(g)), ("lam", four["lam"], index)])
                    return {"g": g, "first": [-y for y in one["b"]], "second": [-y for y in two["b"]],
                            "third": [-y for y in three["b"]], "later": [-y for y in four["b"]],
                            "heavy": heavy, "w": w, "lam": four["lam"], "prior": four["prior"]}
            bad.add((index, n))

    # the heavy pixel is index % 3; where no free plane gives a variant with it, the next pixel
    for turn in range(3):
        found = search((index + turn) % 3)
        if found:
            return found
    raise RuntimeError(f"least-squares-gate: no plane is left for variant {index}")


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        dice, seen = _Dice(SEED), set()
        _ALL = [_draw(dice, i, seen) for i in range(COUNT)]
    return _ALL[index]
