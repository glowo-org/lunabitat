"""Variants of damped-and-weighted (F-011).

One variant holds two windows of an optical-flow tracker, each of three pixels. A pixel has a
gradient (I_x, I_y) and a change of brightness I_t between the two frames, and gives the equation
I_x u + I_y v = -I_t for the flow f = (u, v): row i of A is the gradient of pixel i, b_i = -I_t.

1. `corner` (checkpoints 1 and 3): a window whose three gradients point in three directions, so
   A^T A has an inverse. `g` are the gradients, `it` the changes, `heavy` the index of the pixel
   at the centre of the window, `w` its weight (the other two count 1), `lam` the damping of
   checkpoint 3.
   Checkpoint 1 asks A^T W A, A^T W b and the weighted flow. Checkpoint 3 asks the damped flow
   (A^T A + lam I) f = A^T b with every weight 1, and the sum of squared leftovers of the plain
   least-squares flow and of the damped one.
2. `edge` (checkpoints 2 and 4): a window on a straight edge. Its gradients are multiples k_i n of
   one direction n, so A^T A = S n n^T (S the sum of the k_i^2) has no inverse. `g` and `it` as
   above, `lam` the damping of checkpoint 2, `prior` the flow of the last frame and `lam_prior` the
   damping of checkpoint 4.
   Checkpoint 2 asks the normal flow (the shortest of the least-squares flows, (T / S) n / n.n
   with T the sum of the k_i b_i) and the damped flow. Checkpoint 4 asks the flow damped towards
   the prior, (A^T A + lam_prior I) f = A^T b + lam_prior prior.

How the numbers stay exact. Everything is whole, so every answer is a fraction; a piece is kept
only when the denominators are small.

- `corner`: the plain, the weighted and the damped flow have denominators of at most MAX_DEN, the
  two sums of squares of at most MAX_DEN_SSE.
- `edge`: the normal flow is T n / (S n.n), the damped flow T n / (S n.n + lam), and the flow with
  a prior is prior + n (T - S n.prior) / (S n.n + lam_prior). The dampings are picked among those
  that leave denominators of at most MAX_DEN (the normal flow) and MAX_DEN_EDGE (the other two).

What varies, besides every number (the modes):

- the pixel at the centre of the corner window, which carries the weight: index % 3;
- the weight: WEIGHTS[(index // 3) % 3];
- the direction across the edge: BASES[index % 4], with the signs SIGNS[(index // 4) % 4], so the
  parallel lines of the edge window lean every way.

A piece is kept only when nothing is degenerate and every wrong answer of its checkpoints misses
the reference by more than GAP times the form's tolerance in every field it is meant to miss; the
rule for each stands next to its name below. The rules that shape the data:

- `corner`: no entry of a gradient is 0 (the examples of the pages have such entries) and no two
  gradients are parallel; neither A^T A nor A^T W A is a diagonal matrix (its two equations would
  be solved one by one, and that variant would be easier than the rest); the three lines form a
  triangle that fits the picture (BOX) and is not a point (MIN_SIDE: the system has no exact
  solution); each leftover of the plain fit is at most MAX_LEFT, like noise; A^T A is far from a multiple of I (its two eigenvalues differ by a factor
  between MIN_RATIO and MAX_RATIO): only on a multiple of I is "solve, then divide by 1 + lam"
  right; the damped flow turns as it shrinks, so it lies off the straight way from the plain flow
  to the origin (MIN_TURN: when the plain flow happens to be an eigenvector of A^T A, the path of
  the damped flow is that straight way, and the after page of checkpoint 3 would say something
  false); the weighted flow, the damped flow and the plain flow lie visibly apart, each from each
  (MIN_MOVE), and so do the damped flow and the plain flow divided by 1 + lam, and the weighted
  flow and the place it goes to as the weight grows without end; no entry of a flow
  is 0 (the plain flow would lie on an axis of the picture, and so would the dashed line from it
  to the origin).
- `edge`: n has two different sizes, neither 0 (on n = (1, 1), the example of the pages, "lam
  added to every entry" has no solution); the multiples k are not all equal; the three lines are
  different lines, MIN_GAP apart in the picture and at most MAX_OFF from the origin, and the line
  of the least-squares flows, which the after pages draw, is none of them (half of MIN_GAP off);
  the plain mean of the three lines is not the least-squares line; neither the normal flow nor the
  damped flow is n or the gradient of a pixel, with either sign (the direction read off the page
  and typed as the flow would pass); lam is at least 2 (lam squared
  is then another number) and takes between MIN_SHARE and MAX_SHARE of the flow across the edge
  away, less than half: the real pixels outweigh the made-up ones there, as the after page says;
  the prior has a part along the edge (MIN_ALONG) and lies off the least-squares line
  (MIN_OFF_PRIOR to MAX_OFF_PRIOR); lam_prior is another number than lam.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share a corner window or an edge window, and at most SAME_EDGE share the
gradients of the edge window. The `rng` of `make` is not used.

Fixed examples of the pages, which no variant has: the pixel with the gradient (5, 2) (a corner
gradient has entries up to GRAD, an edge gradient is a multiple of a direction of BASES); the window
with the gradients (1, 0), (0, 1), (1, 1) of checkpoints 1 and 3 (no variant has a 0 in a gradient)
and its damping 1 (a variant's is at least 2); the edge window with the gradients (1, 1) and (2, 2)
of checkpoints 2 and 4 (two pixels, and a direction no variant has) and its prior (5, -1) (an
entry of a variant's prior has a size of at most PRIOR).

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later (verify then says whether a rule is missing). It holds givens only; what the pages show of
the answers is worked out in figures.py (`show`), and ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261224
TOLERANCE = Fraction(1, 10000)   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100                        # a wrong number misses by more than GAP times that

# ---- the corner window (checkpoints 1 and 3)
GRAD = 3                         # largest size of an entry of a gradient; none is 0
CHANGE = 9                       # largest size of I_t
WEIGHTS = [2, 3, 4]              # the weight of the centre pixel, by (index // 3) % 3
DAMPS = [2, 3, 4, 5, 6]          # the damping of checkpoint 3
MAX_DEN = 10                     # largest denominator of an entry of a flow
MAX_DEN_DAMPED = 8               # and of the damped flow of the corner window, whose leftovers are squared
MAX_DEN_SSE = 100                # largest denominator of a sum of squared leftovers
MAX_FLOW = 6                     # largest size of an entry of a flow
MAX_LEFT = 3                     # largest size of a leftover of the plain fit
BOX = 7                          # the corners of the triangle of the three lines lie within this of the origin
MIN_SIDE = 1.2                   # shortest side of that triangle
MIN_RATIO, MAX_RATIO = 2.5, 14   # the larger eigenvalue of A^T A over the smaller
MIN_MOVE = 0.35                  # flows that the pictures tell apart lie at least this far apart
MIN_TURN = 0.3                   # the damped flow lies at least this far off the line from the origin to the plain flow
MIN_KEPT, MAX_KEPT = 0.45, 0.9   # the length of the damped flow over the length of the plain one
SAME_SSE = 3                     # at most this many variants share the sum of squares of the plain fit

# ---- the edge window (checkpoints 2 and 4)
BASES = [(1, 2), (2, 1), (1, 3), (3, 1)]                   # the direction across the edge, by index % 4
SIGNS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]               # its signs, by (index // 4) % 4
MULTIPLES = [(1, 1, 2), (1, 2, 2), (1, 2, 3)]              # how strong the three gradients are, in any order
GRAD_EDGE = 6                    # largest size of an entry of a gradient
CHANGE_EDGE = 24                 # largest size of I_t
NOISE_EDGE = 4                   # each b_i is off the common offset by at most this
MAX_OFF = 4.2                    # a line lies at most this far from the origin
MIN_NORMAL = 0.8                 # the normal flow is at least this long: it is drawn as an arrow
MIN_GAP = 0.3                    # two of the three lines are at least this far apart
MAX_SPREAD = 2.2                 # the outer two at most this far
MAX_DEN_EDGE = 12                # largest denominator of an entry of a damped flow
MIN_SHARE, MAX_SHARE = Fraction(1, 10), Fraction(3, 7)   # lam / (S n.n + lam): the part that damping takes away, under a half
MAX_DEN_SHARE = 8                # that part is a fraction with a denominator of at most this
MAX_DAMP = 90                    # largest damping of the edge window: the sums stay under 200
MAX_SIZE = 90                    # largest S n.n: the entries of A^T A stay under 100
PRIOR = 4                        # largest size of an entry of the prior
MIN_ALONG = 1.0                  # the prior's part along the edge is at least this long
MIN_OFF_PRIOR, MAX_OFF_PRIOR = 1.0, 4.0   # how far the prior lies from the least-squares line
SHARE_PRIOR = (Fraction(1, 5), Fraction(3, 4))   # lam_prior / (S n.n + lam_prior)
SAME_EDGE = 2                    # at most this many variants share the gradients of the edge window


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


def _system(g, b, weights=(1, 1, 1), lam=0, prior=(0, 0)):
    """The two sides of (A^T W A + lam I) f = A^T W b + lam prior."""
    N = [[sum(w * r[i] * r[j] for w, r in zip(weights, g)) + (lam if i == j else 0) for j in range(2)] for i in range(2)]
    r = [sum(w * row[i] * y for w, row, y in zip(weights, g, b)) + lam * prior[i] for i in range(2)]
    return N, r


def _solve(N, r):
    """The solution of a 2x2 system, in fractions; None when it has no inverse."""
    det = N[0][0] * N[1][1] - N[0][1] * N[1][0]
    if det == 0:
        return None
    return [Fraction(N[1][1] * r[0] - N[0][1] * r[1], det), Fraction(N[0][0] * r[1] - N[1][0] * r[0], det)]


def _left(g, b, f):
    """The leftovers b - A f."""
    return [y - (r[0] * f[0] + r[1] * f[1]) for r, y in zip(g, b)]


def _sse(g, b, f):
    return sum(e * e for e in _left(g, b, f))


def _far(u, v) -> float:
    return math.hypot(float(u[0]) - float(v[0]), float(u[1]) - float(v[1]))


def _slot(seen, name, value, times: int):
    """A key for a value that at most `times` variants may share, or None when all are taken."""
    return next(((name, value, k) for k in range(times) if (name, value, k) not in seen), None)


# ------------------------------------------------------------------ piece 1: the corner window

_GRADIENTS = [(x, y) for x in range(-GRAD, GRAD + 1) for y in range(-GRAD, GRAD + 1) if x and y]
_PAIRS = list(itertools.combinations(range(3), 2))
_CHANGES = None


def _candidates(g, weights, lam):
    """Every b (whole, no entry 0, sizes up to CHANGE) for which the plain, the weighted and the
    damped flow of the gradients g have small denominators and sizes, and the plain fit leaves
    every pixel a leftover that is not 0 and at most MAX_LEFT. Whole-number arithmetic on all the
    b at once; `_corner_rules` then checks the few that are left exactly."""
    global _CHANGES
    if _CHANGES is None:
        sizes = [x for x in range(-CHANGE, CHANGE + 1) if x]
        _CHANGES = np.array(list(itertools.product(sizes, repeat=3)), dtype=np.int64)
    B, G = _CHANGES, np.array(g, dtype=np.int64)

    def tops(N, r):
        """The solution of N f = r as two whole numbers over the determinant of N."""
        det = N[0][0] * N[1][1] - N[0][1] * N[1][0]
        return det, N[1][1] * r[:, 0] - N[0][1] * r[:, 1], N[0][0] * r[:, 1] - N[1][0] * r[:, 0]

    def light(det, top, den=MAX_DEN):
        return (det // np.gcd(det, np.abs(top)) <= den) & (np.abs(top) <= MAX_FLOW * det)

    N0, _ = _system(g, [0, 0, 0])
    Nw, _ = _system(g, [0, 0, 0], weights)
    Nd, _ = _system(g, [0, 0, 0], lam=lam)
    det, u, v = tops(N0, B @ G)
    keep = light(det, u) & light(det, v)
    B, u, v = B[keep], u[keep], v[keep]                # few are left: the rest is cheap
    left = det * B - np.outer(u, G[:, 0]) - np.outer(v, G[:, 1])          # det times the leftovers
    B = B[((left != 0) & (np.abs(left) <= MAX_LEFT * det)).all(axis=1)]
    for N, scale, den in ((Nw, np.array(weights), MAX_DEN), (Nd, 1, MAX_DEN_DAMPED)):
        det, u, v = tops(N, (B * scale) @ G)
        B = B[light(det, u, den) & light(det, v, den) & (u != 0) & (v != 0)]
    return B.tolist()


def _corner(rng, heavy: int, w: int, seen):
    """A window with gradients in three directions, or None: three gradients and a damping are
    drawn, and of the windows with them the first one, from a drawn start, that passes every rule
    and that `seen` does not hold yet."""
    g = [list(rng.pick(_GRADIENTS)) for _ in range(3)]
    if any(g[i][0] * g[j][1] == g[i][1] * g[j][0] for i, j in _PAIRS):
        return None
    N0, _ = _system(g, [0, 0, 0])
    trace, det = N0[0][0] + N0[1][1], N0[0][0] * N0[1][1] - N0[0][1] ** 2
    root = math.sqrt(trace * trace - 4 * det)
    if not MIN_RATIO <= (trace + root) / (trace - root) <= MAX_RATIO:
        return None
    triangle = ("triangle", tuple(sorted(tuple(r) for r in g)))
    if triangle in seen:
        return None
    lam = rng.pick(DAMPS)
    found = _candidates(g, [w if i == heavy else 1 for i in range(3)], lam)
    if not found:
        return None
    start = rng(0, len(found) - 1)
    for b in found[start:] + found[:start]:
        part = _corner_rules(g, b, heavy, w, lam, seen)
        if part:
            part["_keys"].append(triangle)
            return part
    return None


def _corner_rules(g, b, heavy: int, w: int, lam: int, seen):
    """The window with these gradients and this b when every rule holds, else None."""
    weights = [w if i == heavy else 1 for i in range(3)]
    N0, r0 = _system(g, b)
    Nw, rw = _system(g, b, weights)
    Nd, _ = _system(g, b, lam=lam)
    if N0[0][1] == 0 or Nw[0][1] == 0:         # the two normal equations would each hold one unknown
        return None
    plain, weighted, damped = _solve(N0, r0), _solve(Nw, rw), _solve(Nd, r0)
    if 0 in plain:             # the straight way from the plain flow to the origin would lie on an axis of the picture
        return None
    # ---- what the pictures need, in floats first
    kept = math.hypot(float(damped[0]), float(damped[1])) / math.hypot(float(plain[0]), float(plain[1]))
    if not MIN_KEPT <= kept <= MAX_KEPT:
        return None
    shrunk = [x / (1 + lam) for x in plain]
    if min(_far(weighted, plain), _far(damped, plain), _far(damped, shrunk), _far(weighted, damped)) < MIN_MOVE:
        return None
    # the damped flow turns: it is not a multiple of the plain flow
    turn = abs(float(plain[0] * damped[1] - plain[1] * damped[0])) / math.hypot(float(plain[0]), float(plain[1]))
    if turn < MIN_TURN:
        return None
    corners = [_solve([g[i], g[j]], [b[i], b[j]]) for i, j in _PAIRS]      # the triangle of the three lines
    if any(max(abs(c[0]), abs(c[1])) > BOX for c in corners):
        return None
    if min(_far(p, q) for p, q in itertools.combinations(corners, 2)) < MIN_SIDE:
        return None
    left = _left(g, b, plain)
    if abs(left[heavy]) < Fraction(1, 4):      # the weight shows: the leftover of the heavy pixel can shrink
        return None
    # where the weighted flow goes as the weight grows without end: the point of the heavy line that
    # the other two pixels like best. The picture marks it, so the weighted flow is not there yet
    gh, along = g[heavy], [-g[heavy][1], g[heavy][0]]
    start = [Fraction(b[heavy] * x, gh[0] * gh[0] + gh[1] * gh[1]) for x in gh]
    rest = [i for i in range(3) if i != heavy]
    pull = [g[i][0] * along[0] + g[i][1] * along[1] for i in rest]
    t = sum((b[i] - g[i][0] * start[0] - g[i][1] * start[1]) * m for i, m in zip(rest, pull)) / sum(m * m for m in pull)
    if _far(weighted, [start[0] + t * along[0], start[1] + t * along[1]]) < MIN_MOVE:
        return None
    # ---- the sums of squares, and what the other variants already have
    sse_plain, sse_damped = _sse(g, b, plain), _sse(g, b, damped)
    if not _light([sse_plain, sse_damped], MAX_DEN_SSE):
        return None
    keys = [("corner", tuple(sorted((tuple(r), y) for r, y in zip(g, b)))), ("plain", tuple(plain)),
            ("weighted", tuple(weighted)), ("damped", tuple(damped)), _slot(seen, "sse", sse_plain, SAME_SSE)]
    if None in keys or any(k in seen for k in keys):
        return None

    def solved(N, r):
        return [float(x) for x in _solve(N, r)]

    # ---- checkpoint 1 (fields N, r, flow)
    # wa_unweighted: every pixel counts once
    if not (_apart(N0, Nw) and _apart(r0, rw) and _apart(plain, weighted)):
        return None
    # wa_weights_squared: the row of the heavy pixel times w (not the root of w): its weight is w^2
    squared = [x * x for x in weights]
    N2, r2 = _system(g, b, squared)
    if not (_apart(N2, Nw) and _apart(r2, rw) and _apart(solved(N2, r2), weighted)):
        return None
    # wa_weight_on_left_only: A^T W A f = A^T b
    if not (_apart(r0, rw) and _apart(solved(Nw, r0), weighted)):
        return None
    # wa_weight_on_right_only: A^T A f = A^T W b
    if not (_apart(N0, Nw) and _apart(solved(N0, rw), weighted)):
        return None
    # wa_weight_inverted: the heavy pixel divided by w, as if a weight were a noise level
    inverse = [Fraction(1, x) for x in weights]
    Ni, ri = _system(g, b, inverse)
    if not (_apart(Ni, Nw) and _apart(ri, rw) and _apart(solved(Ni, ri), weighted)):
        return None
    # wa_row_scaled_once: the heavy row of A times w, b left alone: A^T W^2 A f = A^T W b
    if not (_apart(N2, Nw) and _apart(solved(N2, rw), weighted)):
        return None
    # wa_sign_of_it: b = I_t, the minus sign lost: the right-hand side and the flow reversed (no entry
    # of the weighted flow is 0, and A^T W b is not 0 then)
    if not (_apart([-x for x in rw], rw) and _apart([-x for x in weighted], weighted)):
        return None
    # wa_heavy_pixel_added: the weight added to the sums once more (w + 1 times the heavy pixel)
    more = [x + 1 if x > 1 else 1 for x in weights]
    Nm, rm = _system(g, b, more)
    if not (_apart(Nm, Nw) and _apart(rm, rw) and _apart(solved(Nm, rm), weighted)):
        return None

    # ---- checkpoint 3 (fields flow, sse_plain, sse_damped)
    def misses(flow):
        """A wrong damped flow, and the sum of squares that follows from it, both miss."""
        return _apart(flow, damped) and _apart(_sse(g, b, flow), sse_damped)

    # wa_shrink_afterwards: the plain flow divided by 1 + lam; it also fits worse than the damped flow
    # (the after page says so)
    if not misses(shrunk) or _sse(g, b, shrunk) <= sse_damped:
        return None
    # wa_lambda_squared: lam^2 on the diagonal (two rows lam (1, 0) and lam (0, 1) stacked under A)
    if not misses(_solve(_system(g, b, lam=lam * lam)[0], r0)):
        return None
    # wa_lambda_every_entry: lam added to all four entries of A^T A (its determinant stays positive)
    if not misses(_solve([[x + lam for x in row] for row in N0], r0)):
        return None
    # wa_lambda_subtracted: A^T A - lam I
    less = _solve(_system(g, b, lam=-lam)[0], r0)
    if less is None or not misses(less):
        return None
    # wa_not_damped: the plain flow typed for the damped one, and its sum of squares twice
    if not (_apart(plain, damped) and _apart(sse_plain, sse_damped)):
        return None
    # wa_sign_of_it: b = I_t, the minus sign lost: the damped flow reversed, both sums of squares right
    if not _apart([-x for x in damped], damped):
        return None
    # wa_weights_kept: the weight of checkpoint 1 left in: (A^T W A + lam I) f = A^T W b, and the
    # weighted flow for the plain one
    both = _solve(_system(g, b, weights, lam=lam)[0], rw)
    if not (misses(both) and _apart(_sse(g, b, weighted), sse_plain)):
        return None
    # wa_sse_with_penalty: the damped flow is right; lam |f|^2 added to its sum of squares
    if not _apart(sse_damped + lam * (damped[0] ** 2 + damped[1] ** 2), sse_damped):
        return None
    # wa_sse_swapped: the two sums in each other's box
    if not _apart(sse_plain, sse_damped):
        return None
    # wa_sse_shortcut: b.b - f.(A^T b) for both flows; it is right for the plain flow only
    short = sum(y * y for y in b) - (damped[0] * r0[0] + damped[1] * r0[1])
    if not _apart(short, sse_damped):
        return None
    # wa_leftovers_not_squared: the sizes of the leftovers added up, not their squares
    sizes = [sum(abs(e) for e in _left(g, b, f)) for f in (plain, damped)]
    if not (_apart(sizes[0], sse_plain) and _apart(sizes[1], sse_damped)):
        return None
    return {"g": g, "it": [-y for y in b], "heavy": heavy, "w": w, "lam": lam, "_keys": keys}


# ------------------------------------------------------------------ piece 2: the edge window

_DAMPINGS = {}


def _dampings(size: int, low, high) -> list:
    """The whole dampings lam, from 2 to MAX_DAMP, that take a simple part lam / (size + lam) away:
    a fraction with a denominator of at most MAX_DEN_SHARE, from low to high."""
    if (size, low, high) not in _DAMPINGS:
        out = set()
        for den in range(2, MAX_DEN_SHARE + 1):
            for top in range(1, den):
                share = Fraction(top, den)
                lam = size * share / (1 - share)
                if low <= share <= high and lam.denominator == 1 and 2 <= lam <= MAX_DAMP:
                    out.add(int(lam))
        _DAMPINGS[size, low, high] = sorted(out)
    return _DAMPINGS[size, low, high]


def _edge(rng, base, signs, seen):
    """A window on a straight edge, a damping, a prior and its damping, or None."""
    n = [base[0] * signs[0], base[1] * signs[1]]
    q = n[0] * n[0] + n[1] * n[1]
    size = math.sqrt(q)
    k = list(rng.pick(sorted(set(itertools.permutations(rng.pick(MULTIPLES))))))
    S = sum(m * m for m in k)
    if max(k) * max(base) > GRAD_EDGE or S * q > MAX_SIZE:
        return None
    g = [[m * n[0], m * n[1]] for m in k]
    shape = tuple(tuple(r) for r in g)
    again = _slot(seen, "gradients", shape, SAME_EDGE)
    if again is None:
        return None
    # the three lines n.f = b_i / k_i lie near one another: an offset for all, and noise for each
    centre = rng(-int(MAX_OFF * size), int(MAX_OFF * size))
    windows = [b for b in ([m * centre + e for m, e in zip(k, noise)]
                           for noise in itertools.product(range(-NOISE_EDGE, NOISE_EDGE + 1), repeat=3))
               if _edge_window(n, k, b)]
    if not windows:
        return None
    b = rng.pick(windows)
    T = sum(m * y for m, y in zip(k, b))
    level = Fraction(T, S)                      # the least-squares flows are the line n.f = level
    normal = [level * x / q for x in n]
    # wa_direction_only: n typed as the normal flow; the page shows the gradients, so none of them
    # is the normal flow either, with whatever sign
    directions = [[s * m * x for x in n] for m in {1, *k} for s in (1, -1)]
    if not all(_apart(d, normal) for d in directions):
        return None
    if ("edge", (shape, tuple(b))) in seen or ("normal", tuple(normal)) in seen:
        return None
    offsets = [Fraction(y, m) for y, m in zip(b, k)]
    N0, r0 = _system(g, b)

    def damped_by(lam, prior=(0, 0)):
        return _solve(*_system(g, b, lam=lam, prior=prior))

    # ---- the damping of checkpoint 2: it takes a simple part of the normal flow away
    lams = [lam for lam in _dampings(S * q, MIN_SHARE, MAX_SHARE)
            if _light(damped_by(lam), MAX_DEN_EDGE) and _far(damped_by(lam), normal) >= MIN_MOVE
            and all(_apart(d, damped_by(lam)) for d in directions)]
    if not lams:
        return None
    lam = rng.pick(lams)
    damped = damped_by(lam)
    if ("edge damped", tuple(damped)) in seen:
        return None

    # ---- checkpoint 2 (fields normal, flow)
    # wa_free_unknown_zero: a least-squares flow, not the shortest: v set to 0, u = level / n_1
    if not _apart([level / n[0], 0], normal):
        return None
    # wa_mean_of_lines: the line halfway by the plain mean of the three offsets b_i / k_i, each
    # pixel counted once whatever the size of its gradient
    mean = sum(offsets) / 3
    if not _apart([mean * x / q for x in n], normal):
        return None
    # wa_normal_not_divided: (T / S) n, the division by n.n forgotten
    if not _apart([level * x for x in n], normal):
        return None
    # wa_normal_divided_once: (T / S) n / |n|, divided by the length of n, not by its square
    if not _apart([float(level) * x / size for x in n], normal):
        return None
    # wa_strongest_pixel: the line of the pixel with the largest gradient taken for all
    strongest = offsets[max(range(3), key=lambda i: (k[i], -i))]
    if not _apart([strongest * x / q for x in n], normal):
        return None
    # wa_not_damped: the normal flow typed for the damped flow too
    if not _apart(normal, damped):
        return None
    # wa_shrink_afterwards: the normal flow divided by 1 + lam
    if not _apart([x / (1 + lam) for x in normal], damped):
        return None
    # wa_lambda_squared: lam^2 on the diagonal
    if not _apart(damped_by(lam * lam), damped):
        return None
    # wa_lambda_every_entry: lam added to all four entries of A^T A (n_1 and n_2 differ in size: it has an inverse)
    every = _solve([[x + lam for x in row] for row in N0], r0)
    if every is None or not _apart(every, damped):
        return None
    # wa_gives_up: (0, 0) for the damped flow, as Lucas-Kanade Flow answers on such a window
    if not _apart([0, 0], damped):
        return None
    # wa_sign_of_it: b = I_t, the minus sign lost: both flows reversed
    if not (_apart([-x for x in normal], normal) and _apart([-x for x in damped], damped)):
        return None

    # ---- the prior and the damping of checkpoint 4: any pair that every rule of checkpoint 4 lets through
    pairs = []
    for prior in itertools.product(range(-PRIOR, PRIOR + 1), repeat=2):
        across = n[0] * prior[0] + n[1] * prior[1]
        along = (-n[1] * prior[0] + n[0] * prior[1]) / size       # its part along the edge
        off = (across - float(level)) / size                      # how far it lies from the least-squares line
        if abs(along) < MIN_ALONG or not MIN_OFF_PRIOR <= abs(off) <= MAX_OFF_PRIOR:
            continue
        for m in _dampings(S * q, *SHARE_PRIOR):
            # the flow is prior + n (T - S n.prior) / (S n.n + m): small denominators first, in whole numbers
            den, top = S * q + m, T - S * across
            if m == lam or any(den // math.gcd(den, abs(top * x)) > MAX_DEN_EDGE for x in n):
                continue
            if _prior_rules(g, b, n, level, normal, lam, list(prior), m) and \
                    ("prior", tuple(damped_by(m, prior))) not in seen:
                pairs.append((list(prior), m))
    if not pairs:
        return None
    prior, lam_prior = rng.pick(pairs)
    return {"g": g, "it": [-y for y in b], "lam": lam, "prior": prior, "lam_prior": lam_prior,
            "_keys": [("edge", (shape, tuple(b))), again, ("normal", tuple(normal)), ("edge damped", tuple(damped)),
                      ("prior", tuple(damped_by(lam_prior, prior)))]}


def _edge_window(n, k, b) -> bool:
    """Whether the changes -b make a window for the gradients k_i n: three different lines that fit
    the picture, and a normal flow with small denominators that is long enough to draw."""
    if 0 in b or max(abs(y) for y in b) > CHANGE_EDGE:
        return False
    q = n[0] * n[0] + n[1] * n[1]
    size = math.sqrt(q)
    T, S = sum(m * y for m, y in zip(k, b)), sum(m * m for m in k)
    # the normal flow is T n / (S q)
    if T == 0 or any(S * q // math.gcd(S * q, abs(T * x)) > MAX_DEN or abs(T * x) > MAX_FLOW * S * q for x in n):
        return False
    if abs(T) / S / size < MIN_NORMAL:
        return False
    gaps = sorted(y / m / size for y, m in zip(b, k))
    if max(abs(gaps[0]), abs(gaps[2])) > MAX_OFF:
        return False
    if min(gaps[1] - gaps[0], gaps[2] - gaps[1]) < MIN_GAP or gaps[2] - gaps[0] > MAX_SPREAD:
        return False
    # the line of the least-squares flows is drawn too: it is none of the three lines
    return min(abs(T / S / size - gap) for gap in gaps) >= MIN_GAP / 2


def _prior_rules(g, b, n, level, normal, lam, prior, lam_prior) -> bool:
    """Whether the flow damped by lam_prior towards this prior has small numbers, lies visibly
    between the prior and the least-squares line, and is missed by every wrong answer of checkpoint 4."""
    q = n[0] * n[0] + n[1] * n[1]
    _, r0 = _system(g, b)

    def damped_by(m, to=(0, 0)):
        return _solve(*_system(g, b, lam=m, prior=to))

    flow = damped_by(lam_prior, prior)
    foot = [prior[i] - (n[0] * prior[0] + n[1] * prior[1] - level) * n[i] / q for i in range(2)]
    if not _light(flow, MAX_DEN_EDGE) or max(abs(x) for x in flow) > MAX_FLOW or 0 in flow:
        return False
    if min(_far(flow, foot), _far(flow, prior)) < MIN_MOVE:
        return False
    Np, _ = _system(g, b, lam=lam_prior)
    # wa_prior_dropped: (A^T A + lam I) f = A^T b, the flow damped towards (0, 0)
    dropped = damped_by(lam_prior)
    if not _apart(dropped, flow):
        return False
    # wa_prior_without_lambda: the prior added to the right-hand side once, not lam times
    if not _apart(_solve(Np, [r0[0] + prior[0], r0[1] + prior[1]]), flow):
        return False
    # wa_prior_added_afterwards: the flow damped towards (0, 0), plus the prior
    if not _apart([x + y for x, y in zip(dropped, prior)], flow):
        return False
    # wa_prior_along_edge_only: the least-squares flow nearest to the prior, as if lam were 0: the
    # prior fills the direction along the edge and has no say across it
    if not _apart(foot, flow):
        return False
    # wa_blend_afterwards: the normal flow and the prior mixed 1 to lam, (normal + lam prior) / (1 + lam)
    if not _apart([(x + lam_prior * y) / (1 + lam_prior) for x, y in zip(normal, prior)], flow):
        return False
    # wa_lambda_squared: lam^2 on both sides
    if not _apart(damped_by(lam_prior * lam_prior, prior), flow):
        return False
    # wa_prior_subtracted: A^T b - lam prior on the right
    if not _apart(_solve(Np, [r0[0] - lam_prior * prior[0], r0[1] - lam_prior * prior[1]]), flow):
        return False
    # wa_old_damping: the damping of checkpoint 2 used again
    if not _apart(damped_by(lam, prior), flow):
        return False
    # wa_sign_of_it: b = I_t, the minus sign lost: -A^T b + lam prior on the right (half of it flips)
    if not _apart(_solve(Np, [lam_prior * prior[0] - r0[0], lam_prior * prior[1] - r0[1]]), flow):
        return False
    # wa_mean_without_nn: the mean across the edge taken with the weights S : lam, not S n.n : lam
    # (the after page of checkpoint 2 teaches this route); the part along the edge is right
    S, across = Fraction(Np[0][0] + Np[1][1] - 2 * lam_prior, q), n[0] * prior[0] + n[1] * prior[1]
    mean = (S * level + lam_prior * across) / (S + lam_prior)
    if not _apart([prior[i] + (mean - across) * n[i] / q for i in range(2)], flow):
        return False
    # wa_prior_kept: the prior itself, the data left out
    return _apart(prior, flow)


# ------------------------------------------------------------------ drawing the thirty together

def _draw(rng, index: int, seen: set) -> dict:
    heavy, w = index % 3, WEIGHTS[(index // 3) % 3]
    base, signs = BASES[index % 4], SIGNS[(index // 4) % 4]
    parts = []
    for draw in (lambda: _corner(rng, heavy, w, seen), lambda: _edge(rng, base, signs, seen)):
        part = None
        while part is None:
            part = draw()
        seen.update(part.pop("_keys"))
        parts.append(part)
    return {"corner": parts[0], "edge": parts[1]}


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        dice, seen = _Dice(SEED), set()
        _ALL = [_draw(dice, i, seen) for i in range(COUNT)]
    return _ALL[index]
