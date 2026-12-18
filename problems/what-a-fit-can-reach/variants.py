"""Variants of what-a-fit-can-reach (F-011).

One variant holds three independent pieces of data, under their own keys.

1. `one` (checkpoint 1): a pattern `a` over three pixels and a patch `b` of the same three pixels.
   Asked: the projection matrix a a^T / a.a, and what it leaves of the patch, b - P b.
2. `two` (checkpoints 2 and 3): two patterns, the columns of the 3x2 matrix `A`, and a patch `b`.
   Checkpoint 2 asks the projection matrix onto the columns, P = A (A^T A)^-1 A^T, the fitted patch
   p = P b and the leftover e = b - p. Checkpoint 3 asks the factors of A = Q R by Gram-Schmidt, the
   right-hand side Q^T b and the coefficients w of the fit, from R w = Q^T b.
3. `line` (checkpoint 4): four edge points, columns `xs` and rows `ys`, of which the point with the
   index `far` (0 or 3) lies far from the other three, and a slip `delta` of that point's row.
   Asked: the leverages (the diagonal of the projection matrix of the line fit) and how far each of
   the four fitted rows moves when the far point's row moves by `delta`.

How the numbers stay exact.

- `one`: a has whole entries, none of them 0, and a.a is 6, 9, 11 or 14 (`SHAPES`); b is whole and
  a.b / a.a is a whole number or a half or a third, so the leftover has denominators up to 3.
- `two`: A = Q R read backwards. Q has orthonormal columns with entries over one denominator d (3,
  7 or 9, by `_den`) and R is upper triangular with whole entries and a positive diagonal, so A
  is whole, a1 has a whole length, q1 . a2 is whole and what is left of a2 has a whole length. The
  plane of the columns has a whole normal n with n.n = d^2, so P = I - n n^T / d^2 has entries
  over d^2. b is whole with n.b / d^2 a whole number or a third: p and e have denominators up to
  3, Q^T b too, and w up to 4.
- `line`: whole columns whose mean is a whole number or a half; the leverages are fractions with a
  denominator of at most MAX_DEN_LINE, the moves of at most MAX_DEN_MOVE.

What varies, besides every number: the denominator of the frame of `two` (`_den`: 9 on every fourth variant from index 2, else 7 and
3 by turns; 11 of 3, 12 of 7, 7 of 9: a frame over 9 has only four triangular factors with a long
enough a2, and a frame over 3 only twelve planes), and
the side of the far point of `line` (index % 2: the last point, on the right, or the first, on the
left).

A piece is kept only when nothing is degenerate and every wrong answer of its checkpoints misses
the reference by more than GAP times the form's tolerance, in every field it is meant to miss; the
rule for each stands next to its name below. The rules that shape the data:

- `one`: a is not constant in size (the projection onto the constant patch is the matrix of
  thirds, which can be guessed; it is the example of the brief), no entry of the patch or of the
  leftover is 0, the part along a is between MIN_PART and MAX_PART of the length of the patch (the
  split can be seen in a drawing), and the patch minus its mean is not orthogonal to a (the after page shows that
  subtracting the mean does not remove this pattern);
- `two`: the two columns are not orthogonal (r12 is not 0: on orthogonal columns projecting on
  each column and adding is right) and not close to parallel (|r12| <= 2 r22); det A^T A =
  (r11 r22)^2 stays at most MAX_DET^2; b is neither in the plane of the columns nor close to its
  normal (the leftover is between MIN_OFF and MAX_OFF of the length of b); a2 is at least a quarter
  as long as a1 (the figures draw both; a third leaves too few factors over 7 and 9); no coefficient and no entry of Q^T b is 0;
- `line`: three points within NEAR columns of each other and the fourth at least as far from them
  as they are wide plus one, with a leverage of at least MIN_FAR; the rows are those of a line
  with a slope of at most 1/2 in size, each off by at most one pixel (only one of them when the
  three near points lie within 2 columns: four rows off on so few columns look like a cloud); the
  far point stays in the picture when its row moves.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share a projection matrix of checkpoint 1, a plane of the columns (and
so a projection matrix of checkpoint 2), a patch of either piece or the four points of the line;
at most SAME_FACTOR share the triangular factor of checkpoint 3, and at most SAME_SHAPE the
leverages of checkpoint 4 (the columns up to a shift), with different slips (the same slip would
give both fields of checkpoint 4 the same answer); two that share R have different Q^T b (so R,
Q^T b and w of checkpoint 3 are never all the same). The `rng` of `make` is not used.

Fixed examples of the pages, which no variant has: the constant pattern (1, 1, 1) in checkpoint 1;
the columns (1, 1, 1) and (0, 1, 2) in checkpoint 2 (sixths: no variant has them); the columns
(3, 0, 4) and (3, 2, 4) in checkpoint 3 (a variant's first column has no 0); three points at the
columns 1, 2 and 6 in checkpoint 4 (a variant has four).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later (verify then says whether a rule is missing). It holds givens only; what the pages show of
the answers is worked out in figures.py (`show`), and ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261221
TOLERANCE = Fraction(1, 10000)   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100                        # a wrong number misses by more than GAP times that

# ---- checkpoint 1
SHAPES = [(1, 1, 2), (1, 2, 2), (1, 1, 3), (1, 2, 3)]   # the sizes of the entries of a pattern
PATCH = (-6, 9)                  # an entry of a patch
MAX_DEN = 3                      # largest denominator of an entry of a leftover or of a fitted patch
MAX_SHARE = 3                    # largest size of a.b / a.a
MIN_PART, MAX_PART = Fraction(2, 5), Fraction(9, 10)   # |P b| / |b| lies between these

# ---- checkpoints 2 and 3
DENS = [3, 7, 9]                 # the denominator of the frame, by `_den`
ENTRY = 9                        # largest size of an entry of A
MAX_DET = 18                     # largest r11 r22
MAX_R12 = 6                      # largest size of r12
MAX_DEN_W = 4                    # largest denominator of a coefficient
MAX_W = 4                        # largest size of a coefficient
MIN_OFF, MAX_OFF = Fraction(3, 10), Fraction(17, 20)   # |e| / |b| lies between these
SAME_FACTOR = 2                  # at most this many variants share R

# ---- checkpoint 4
NEAR = 6                         # the three near points lie within this many columns
REACH = 14                       # the far point is at most this many columns from the nearest end
MIN_FAR = Fraction(7, 10)        # smallest leverage of the far point
MAX_DEN_LINE = 100               # largest denominator of a leverage
MAX_DEN_MOVE = 50                # largest denominator of a move
COLUMNS = (1, 16)                # a column of an edge point
ROWS = (2, 9)                    # its row
SLIPS = [-5, -4, -3, -2, 2, 3, 4, 5]   # how far the far point's row moves
SAME_SHAPE = 2                   # at most this many variants share the four leverages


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
               for w, r in zip(_flat(wrong), _flat(right)))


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


def _transposed(M):
    return [list(r) for r in zip(*M)]


def _product(M, N):
    return [[_dot(r, c) for c in zip(*N)] for r in M]


# ------------------------------------------------------------------ piece 1: one pattern

def _patterns():
    """Every pattern: the sizes of SHAPES in any order, with any signs."""
    out = set()
    for shape in SHAPES:
        for order in itertools.permutations(shape):
            for signs in itertools.product((1, -1), repeat=3):
                out.add(tuple(s * x for s, x in zip(signs, order)))
    return sorted(out)


_PATTERNS = _patterns()


def _one(rng):
    """A pattern a and a patch b of three pixels, or None."""
    a = list(rng.pick(_PATTERNS))
    b = [rng(*PATCH) for _ in range(3)]
    aa, ab = _dot(a, a), _dot(a, b)
    g = ab / aa
    along = [g * x for x in a]
    left = _less(b, along)
    if g == 0 or g.denominator > MAX_DEN or abs(g) > MAX_SHARE or 0 in left or len(set(b)) < 2 or 0 in b:
        return None
    if not _light(left, MAX_DEN):
        return None
    part = float(_dot(along, along)) / float(_dot(b, b))
    if not float(MIN_PART) ** 2 <= part <= float(MAX_PART) ** 2:   # the patch holds a fair part of the pattern, and more
        return None
    if 3 * ab == sum(a) * sum(b):       # the patch minus its mean still holds the pattern (the after page says so)
        return None
    P = _outer(a, a, aa)
    # wa_outer_not_divided: a a^T, and the leftover b - (a.b) a. a.a is at least 6: always apart
    if not (_apart(_outer(a, a), P) and _apart(_less(b, [ab * x for x in a]), left)):
        return None
    # wa_divided_by_length: a a^T over the length of a, not its square
    norm = math.sqrt(aa)
    if not (_apart([[x * y / norm for y in a] for x in a], P) and _apart([y - float(ab) / norm * x for x, y in zip(a, b)], left)):
        return None
    # wa_part_along: P is right, the part along a is typed for the leftover
    if not _apart(along, left):
        return None
    # wa_remover_for_projection: I - P typed for P (the leftover is right). Never equal: P has rank 1
    if not _apart(_eye_less(P), P):
        return None
    # wa_onto_the_patch: a and b change places: b b^T / b.b, and a - (a.b / b.b) b
    bb = _dot(b, b)
    if not (_apart(_outer(b, b, bb), P) and _apart(_less(a, [ab / bb * y for y in b]), left)):
        return None
    # wa_mean_subtracted: the pattern taken for the constant one: the matrix of thirds, b minus its mean
    mean = Fraction(sum(b), 3)
    if not (_apart([[Fraction(1, 3)] * 3] * 3, P) and _apart([y - mean for y in b], left)):
        return None
    # wa_leftover_sign: P b - b. No entry of the leftover is 0: always apart
    if not _apart([-e for e in left], left):
        return None
    line = tuple(a) if a > [-x for x in a] else tuple(-x for x in a)
    return {"a": a, "b": b, "_keys": [("pattern", line), ("patch", tuple(b))]}


# ------------------------------------------------------------------ piece 2: two patterns

def _pairs() -> dict:
    """{d: [(a1, a2, r11, r12, r22, n)]}: every whole 3x2 matrix [a1 a2] with entries up to ENTRY
    whose Gram-Schmidt factors are Q with entries over d (3, 7 or 9) and a whole R, with the whole
    normal n of the plane of its columns, n.n = d^2 (n = (a1 x a2) / (r11 r22 / d))."""
    out = {d: [] for d in DENS}
    box = range(-ENTRY, ENTRY + 1)
    firsts = [a for a in itertools.product(box, repeat=3) if all(a) and _root(sum(x * x for x in a))]
    for a1 in firsts:
        r11 = _root(sum(x * x for x in a1))
        for a2 in itertools.product(box, repeat=3):
            d12 = a1[0] * a2[0] + a1[1] * a2[1] + a1[2] * a2[2]
            if d12 % r11 or d12 == 0:        # r12 whole, and not 0: the columns are not orthogonal
                continue
            r12 = d12 // r11
            rest = sum(y * y for y in a2) - r12 * r12
            r22 = _root(rest) if rest > 0 else None
            if not r22 or r11 * r22 > MAX_DET or abs(r12) > min(MAX_R12, 2 * r22):
                continue
            if sum(1 for y in a2 if y == 0) > 1:                 # a2 is not along an axis
                continue
            if 16 * sum(y * y for y in a2) < r11 * r11:         # a2 is at least a quarter as long as a1 (drawn, not a stub)
                continue
            n = _cross(a1, a2)
            k = math.gcd(*n)
            n = [x // k for x in n]
            d = _root(sum(x * x for x in n))
            if d not in out:
                continue
            q = [Fraction(x, r11) for x in a1] + [(Fraction(y) - Fraction(r12 * x, r11)) / r22 for x, y in zip(a1, a2)]
            if math.lcm(*(v.denominator for v in q)) != d:       # the frame has the denominator of its family
                continue
            out[d].append((list(a1), list(a2), r11, r12, r22, n))
    return out


_PAIRS = None


def _two(rng, d: int):
    """Two patterns (the columns of A) and a patch b, or None."""
    global _PAIRS
    if _PAIRS is None:
        _PAIRS = _pairs()
    a1, a2, r11, r12, r22, n = rng.pick(_PAIRS[d])
    b = [rng(-ENTRY, ENTRY) for _ in range(3)]
    k = _dot(n, b) / (d * d)
    if k == 0 or k.denominator > MAX_DEN or len(set(b)) < 2 or 0 in b:
        return None
    e = [k * x for x in n]
    p = _less(b, e)
    off = float(_dot(e, e)) / float(_dot(b, b))
    if not float(MIN_OFF) ** 2 <= off <= float(MAX_OFF) ** 2 or 0 in p:
        return None
    q1 = [Fraction(x, r11) for x in a1]
    q2 = [(Fraction(y) - r12 * x) / r22 for x, y in zip(q1, a2)]
    c = [_dot(q1, b), _dot(q2, b)]
    w2 = c[1] / r22
    w = [(c[0] - r12 * w2) / r11, w2]
    if 0 in c or 0 in w or not _light(w, MAX_DEN_W) or max(abs(x) for x in w) > MAX_W or not _light(c, MAX_DEN):
        return None
    A = [[x, y] for x, y in zip(a1, a2)]
    At = [a1, a2]
    P = _eye_less(_outer(n, n, d * d))
    Q = [[x, y] for x, y in zip(q1, q2)]
    R = [[r11, r12], [0, r22]]

    def split(M):
        fit = _times(M, b)
        return fit, _less(b, fit)

    def misses(M):
        """A wrong projection matrix and the p and e that follow from it all miss."""
        fit, rest = split(M)
        return _apart(M, P) and _apart(fit, p) and _apart(rest, e)

    # ---- checkpoint 2
    # wa_sum_of_separate_projections: the projection on a1 plus the projection on a2
    aa1, aa2 = _dot(a1, a1), _dot(a2, a2)
    separate = [[x + y for x, y in zip(r, s)] for r, s in zip(_outer(a1, a1, aa1), _outer(a2, a2, aa2))]
    if not misses(separate):
        return None
    # wa_outer_not_divided: A A^T, the middle factor left out
    if not misses(_product(A, At)):
        return None
    # wa_not_inverted: A (A^T A) A^T, the middle factor not inverted
    N = _product(At, A)
    if not misses(_product(_product(A, N), At)):
        return None
    det = N[0][0] * N[1][1] - N[0][1] * N[1][0]
    # wa_inverse_signs: the inverse of A^T A with the diagonal swapped but the signs off it left alone
    if not misses(_product(_product(A, [[N[1][1] / det, N[0][1] / det], [N[1][0] / det, N[0][0] / det]]), At)):
        return None
    # wa_det_forgotten: A adj(A^T A) A^T, the division by the determinant forgotten
    if not misses(_product(_product(A, [[N[1][1], -N[0][1]], [-N[1][0], N[0][0]]]), At)):
        return None
    # wa_normal_not_subtracted: n n^T / n.n typed for P, the projection onto the normal; p and e change places
    if not (_apart(_outer(n, n, d * d), P) and _apart(e, p)):
        return None
    # wa_fit_and_leftover_swapped: P is right, e typed for p and p for e
    if not _apart(e, p):
        return None
    # wa_leftover_sign: e = p - b. The leftover is not 0: always apart
    if not _apart([-x for x in e], e):
        return None
    # wa_first_column_only: the projection on a1 alone
    if not misses(_outer(a1, a1, aa1)):
        return None

    # ---- checkpoint 3
    def solve(M, r):
        """The solution of an upper triangular 2x2 system, in floats."""
        y = float(r[1]) / float(M[1][1])
        return [(float(r[0]) - float(M[0][1]) * y) / float(M[0][0]), y]

    # wa_q_not_normalised: the columns a1 and u2 = a2 - (a1.a2 / a1.a1) a1, orthogonal but not of
    # length 1; the factor that goes with them; w from R w = Q^T b as if Q^T Q were I
    u2 = [y - Fraction(r12, r11) * x for x, y in zip(a1, a2)]
    Rn = [[1, Fraction(r12, r11)], [0, 1]]
    cn = [_dot(a1, b), _dot(u2, b)]
    if not (_apart([[x, y] for x, y in zip(a1, u2)], Q) and _apart(Rn, R) and _apart(cn, c) and _apart(solve(Rn, cn), w)):
        return None
    # wa_second_not_bent: q2 = a2 / |a2|, nothing taken away; R with |a2| in its corner
    l2 = math.sqrt(aa2)
    Qb = [[float(x), y / l2] for x, y in zip(q1, a2)]
    Rb = [[r11, r12], [0, l2]]
    cb = [c[0], float(_dot(a2, b)) / l2]
    if not (_apart(Qb, Q) and _apart(Rb, R) and _apart(cb, c) and _apart(solve(Rb, cb), w)):
        return None
    # wa_u2_with_a1: u2 = a2 - (q1 . a2) a1, the share taken along a1, not along q1; cut to length 1
    uw = [float(y) - float(r12) * x for x, y in zip(a1, a2)]
    lw = math.sqrt(sum(t * t for t in uw))
    Qw = [[float(x), t / lw] for x, t in zip(q1, uw)]
    Rw = [[r11, r12], [0, lw]]
    cw = [c[0], sum(t * y for t, y in zip(uw, b)) / lw]
    if not (_apart(Qw, Q) and _apart(Rw, R) and _apart(cw, c) and _apart(solve(Rw, cw), w)):
        return None
    # wa_r12_from_a1: r12 = a1 . a2, not q1 . a2; w from that R
    Rd = [[r11, r11 * r12], [0, r22]]
    if not (_apart(Rd, R) and _apart(solve(Rd, c), w)):
        return None
    # wa_factor_transposed: R^T typed for R, and the system solved from the top: w1 = c1 / r11 first
    v1 = c[0] / r11
    if not (_apart(_transposed(R), R) and _apart([v1, (c[1] - r12 * v1) / r22], w)):
        return None
    # wa_frame_coordinates: Q and R right; Q^T b typed for w
    if not _apart(c, w):
        return None
    # wa_multiplied_not_solved: w = R c
    if not _apart(_times(R, c), w):
        return None
    # wa_normal_right_side: R w = A^T b, the right-hand side of the normal equations, A^T b typed for Q^T b
    Atb = [_dot(a1, b), _dot(a2, b)]
    if not (_apart(Atb, c) and _apart(solve(R, Atb), w)):
        return None
    # wa_diagonal_only: w_i = c_i / r_ii, the entry above the diagonal forgotten
    if not _apart([c[0] / r11, c[1] / r22], w):
        return None
    plane = tuple(n) if n > [-x for x in n] else tuple(-x for x in n)
    return {"A": A, "b": b, "_keys": [("plane", plane), ("patch", tuple(b)), ("columns", (tuple(a1), tuple(a2))),
                                      ("fit", (r11, r12, r22), tuple(c))],
            "_some": [("factor", (r11, r12, r22), SAME_FACTOR)]}


# ------------------------------------------------------------------ piece 3: a far point

def _shapes():
    """Every set of four columns, the first at 0 and the far one last: three within NEAR of each
    other and the fourth further away, with light leverages."""
    out = []
    for near in itertools.combinations(range(NEAR + 1), 3):
        if near[0] != 0:
            continue
        span = near[-1]
        for far in range(span + span + 1, span + REACH + 1):
            xs = [*near, far]
            if math.gcd(*xs) > 1 or sum(xs) % 2:       # the mean is a whole number or a half
                continue
            lev = _hat(xs)
            if lev[3][3] < MIN_FAR or not _light(lev, MAX_DEN_LINE):
                continue
            out.append(xs)
    return out


def _hat(xs):
    """The projection matrix of the line fit through points at the columns xs."""
    n = len(xs)
    mean = Fraction(sum(xs), n)
    c = [x - mean for x in xs]
    S = _dot(c, c)
    return [[Fraction(1, n) + u * v / S for v in c] for u in c]


_SHAPES = _shapes()


def _line(rng, far: int):
    """Four edge points with one far from the others, and how far its row slips, or None."""
    shape = rng.pick(_SHAPES)
    if far == 0:                                            # the far point on the left: the mirror image
        shape = [shape[3] - x for x in reversed(shape)]
    start = rng(COLUMNS[0], COLUMNS[1] - shape[3])
    xs = [start + x for x in shape]
    slope, level = Fraction(rng(-4, 4), 8), rng(*ROWS)
    near = [x for i, x in enumerate(xs) if i != far]
    noisy = range(4) if max(near) - min(near) > 2 else [rng(0, 3)]   # close near points: one off the line, not a cloud
    ys = [round(level + slope * (x - xs[0])) + (rng(-1, 1) if i in noisy else 0) for i, x in enumerate(xs)]
    delta = rng.pick(SLIPS)
    if any(not ROWS[0] <= y <= ROWS[1] for y in ys) or len(set(ys)) < 3:
        return None
    if not ROWS[0] - 1 <= ys[far] + delta <= ROWS[1] + 1:
        return None
    n = 4
    H = _hat(xs)
    lev = [H[i][i] for i in range(n)]
    move = [delta * H[i][far] for i in range(n)]
    if 0 in move or not _light(move, MAX_DEN_MOVE):
        return None
    xx = _dot(xs, xs)
    # wa_leverage_uniform: every point counts one quarter: lev 1/4 each, and every fitted row moves delta / 4
    if not (_apart([Fraction(1, n)] * n, lev) and _apart([Fraction(delta, n)] * n, move)):
        return None
    # wa_not_centred: the projection on the column of ones plus the projection on the column x, not
    # centred: 1/4 + x_i x_j / sum of x^2
    H2 = [[Fraction(1, n) + u * v / xx for v in xs] for u in xs]
    if not (_apart([H2[i][i] for i in range(n)], lev) and _apart([delta * H2[i][far] for i in range(n)], move)):
        return None
    # wa_ones_forgotten: the centred column alone: c_i c_j / S
    H3 = [[H[i][j] - Fraction(1, n) for j in range(n)] for i in range(n)]
    if not (_apart([H3[i][i] for i in range(n)], lev) and _apart([delta * H3[i][far] for i in range(n)], move)):
        return None
    # wa_line_through_origin: the column x alone, as for y = m x: x_i x_j / sum of x^2
    H4 = [[u * v / xx for v in xs] for u in xs]
    if not (_apart([H4[i][i] for i in range(n)], lev) and _apart([delta * H4[i][far] for i in range(n)], move)):
        return None
    # wa_follows_the_point: the leverages are right; the fit moves by delta at the far point and nowhere else
    if not _apart([delta if i == far else 0 for i in range(n)], move):
        return None
    # wa_parallel_shift: the whole line moves by what the far point's fitted row moves
    if not _apart([delta * H[far][far]] * n, move):
        return None
    # wa_moves_by_own_leverage: each fitted row moves by delta times its own leverage (the diagonal for the column)
    if not _apart([delta * h for h in lev], move):
        return None
    # wa_slip_sign: the leverages are right, the moves have the wrong sign. No move is 0: always apart
    if not _apart([-m for m in move], move):
        return None
    # wa_example_thirds: 1/3 + c_i c_j / S, the three of the example's three points: the leverages miss by 1/12
    H5 = [[H[i][j] + Fraction(1, 12) for j in range(n)] for i in range(n)]
    if not (_apart([H5[i][i] for i in range(n)], lev) and _apart([delta * H5[i][far] for i in range(n)], move)):
        return None
    # wa_leftover_moves: what the leftovers move by, (I - P) times the slip, typed for the fitted rows
    if not _apart([delta * ((1 if i == far else 0) - H[i][far]) for i in range(n)], move):
        return None
    return {"xs": xs, "ys": ys, "far": far, "delta": delta,
            "_keys": [("points", tuple(zip(xs, ys))), ("slip", tuple(shape), far, delta)], "_some": [("leverages", (tuple(shape), far), SAME_SHAPE)]}


# ------------------------------------------------------------------ drawing the thirty together

def _den(index: int) -> int:
    """The denominator of the frame of variant `index`: 9 on every fourth from index 2, else 7 and 3 by turns."""
    if index % 4 == 2:
        return 9
    return (7, 3)[(index - (index + 1) // 4) % 2]


def _draw(rng, index: int, seen: set) -> dict:
    parts = []
    for draw in (lambda: _one(rng), lambda: _two(rng, _den(index)), lambda: _line(rng, 3 if index % 2 == 0 else 0)):
        while True:
            part = draw()
            if part is None or any(k in seen for k in part["_keys"]):
                continue
            # a triangular factor or a set of leverages may come back, a few times each
            free = [[(name, value, k) for k in range(times) if (name, value, k) not in seen][:1]
                    for name, value, times in part.pop("_some", [])]
            if not all(free):
                continue
            part["_keys"] += [k for ks in free for k in ks]
            break
        seen.update(part.pop("_keys"))
        parts.append(part)
    return {"one": parts[0], "two": parts[1], "line": parts[2]}


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        dice, seen = _Dice(SEED), set()
        _ALL = [_draw(dice, i, seen) for i in range(COUNT)]
    return _ALL[index]
