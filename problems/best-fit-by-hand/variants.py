"""Variants of best-fit-by-hand (F-011).

One variant holds three independent pieces of data.

A patch seen in two photos (checkpoint 1). `first` and `second` are the patch (2x2 brightness
values) in photo 1 and in photo 2. `scaled` (1 or 2) is the photo that the gain multiplies, `other`
the photo it has to match; `a` is the patch of the scaled photo read row by row, `b` that of the
other one.

    checkpoint 1   the least-squares gain g of g a ≈ b, and the leftover b - g a

Edge points of a straight marking (checkpoints 2 and 3). `xs` are four columns of the image and
`ys` the row where the edge was found in each; `pts` the same as points (x, y).

    checkpoint 2   A^T A and A^T b for the line y = m x + q, A with the rows (x_i, 1)
    checkpoint 3   the line (m, q) and the sum of its squared leftovers

Disparities over a road (checkpoint 4). `pix` are `count` pixels (4 or 5), `dis` their disparities,
`Q` one more pixel. The model is d = u x + v y + h, as in count-the-solutions.

    checkpoint 4   the least-squares plane (u, v, h) and its disparity at Q

By the index: which photo is scaled (index % 2), four or five samples (index // 2 % 2), and whether
the pixels of checkpoint 4 lie so that x and y separate once the centroid is subtracted (`skew`
false: the sum of (x - mean x)(y - mean y) is 0) or do not (index // 4 % 2).

A piece is kept only when (the rule that rejects each wrong answer stands next to its name)

- the fit is real: no measurement is on the fitted line or plane (every leftover is at least
  MIN_LEFT in size), and none is far from it (at most MAX_LEFT; MAX_LEFT_EDGE for an edge point;
  for a pixel of the patch also at most 1/2 plus a quarter of its fitted brightness, and every
  pixel is brighter in the photo that is brighter overall), so the data still look like a patch
  under two exposures, a straight edge and a flat road;
- the work stays light by hand: whole-number data, and every answer a whole number or a fraction
  with a denominator of at most MAX_DEN (MAX_DEN_PLANE for the plane); the centroid of the pixels
  of checkpoint 4 is a pixel;
- nothing is degenerate: the gain is one of GAINS (from 2/5 to 13/5, not within 1/5 of 1); the
  line is not level, and not steeper than 2; the first three pixels of checkpoint 4 are not on one
  line of the image (a plane through them exists); u is not zero and v is at least twice as large
  as u in size (over a road the disparity grows down the image, and only a little across it); h is
  not zero; no two samples touch (by a side or a corner), Q touches no sample and is not the
  centroid;
- every wrong answer of every checkpoint misses the reference, by more than GAP times the form's
  tolerance, in a field it gets wrong (`_apart`). GAP is 100, not the 500 of the earlier problems:
  the data are small whole numbers and the noise is one unit, so some wrong answers land close to
  the right one. The tightest on the locked variants are wa_h_left_out (h = -1/4 next to a
  disparity of 43/4 at Q: 213 tolerances on v26) and wa_mean_of_slopes (256 on v7).

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share a patch `a`, a line, the shape of their edge points (the points
up to a shift along x or y), a plane or a set of pixels; at most SAME_GAIN of them share a gain,
at most SAME_COLUMNS the four columns of their edge points (and so the A^T A of checkpoint 2), and
at most SAME_SQUARES the sum of squared leftovers of their line. The `rng` of `make` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. It holds givens only; what the pages show of the answers is worked out in figures.py
(`show`), and ref.py computes from the givens.
"""

from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261218

MAX_DEN = 5                      # largest denominator of an answer
MIN_LEFT = Fraction(1, 5)        # no measurement closer to the fit than this ...
MAX_LEFT = Fraction(2)           # ... and none further away
MAX_LEFT_EDGE = Fraction(1)      # an edge point is at most one pixel off its line
SAME_COLUMNS = 2                 # at most this many variants share the four columns of their edge points
SAME_SQUARES = 5                 # at most this many variants share the sum of squared leftovers of the line
VALUE = (1, 8)                   # a brightness of the patch that is scaled
BRIGHT = 20                      # largest brightness of the other patch
MAX_SQUARES = 120                # largest a . a
# the gains a variant may have: fractions with a denominator of at most MAX_DEN from 2/5 to 13/5, not within 1/5 of 1
GAINS = sorted({Fraction(n, d) for d in range(1, MAX_DEN + 1) for n in range(1, 14)
                if Fraction(2, 5) <= Fraction(n, d) <= Fraction(13, 5) and abs(Fraction(n, d) - 1) >= Fraction(1, 5)})
SAME_GAIN = 2                    # at most this many variants share a gain
COLUMN = (1, 8)                  # x of an edge point
ROW = (1, 8)                     # its y
PIXEL = (1, 7)                   # x and y of a pixel with a disparity
DISPARITY = (2, 24)              # a disparity of a sample
NEW = (1, 9)                     # x and y of the new pixel
MAX_AT_Q = 40                    # largest disparity the plane gives the new pixel
MAX_DEN_PLANE = 4                # largest denominator of u, v, h and of that disparity
MAX_SPREAD = 30                  # largest sum of squared distances from the centroid, in x or in y
TRIES = 40                       # draws of disparities for one set of pixels, and of new pixels for one plane
TOLERANCE = Fraction(1, 10000)   # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 100                        # a wrong number misses by more than GAP times that


class _Dice:
    """Whole numbers from one seeded stream, drawn in blocks (numpy is slow one number at a time)."""

    def __init__(self, seed: int):
        self.source, self.block = np.random.default_rng(seed), []

    def __call__(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        if not self.block:
            self.block = self.source.random(4096).tolist()
        return low + int(self.block.pop() * (high - low + 1))


def _dot(a, b):
    return sum(Fraction(x) * y for x, y in zip(a, b))


def _flat(v):
    return [x for r in v for x in r] if isinstance(v[0], (list, tuple)) else list(v)


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(w - r) > GAP * TOLERANCE * (1 + abs(r)) for w, r in zip(_flat(wrong), _flat(right)))


def _light(values, den=MAX_DEN) -> bool:
    return all(Fraction(v).denominator <= den for v in values)


def _near(leftovers, far=None) -> bool:
    """Every measurement off the fit, none far from it."""
    return all(MIN_LEFT <= abs(e) <= (far or MAX_LEFT) for e in leftovers)


def _solve3(M, r):
    """The solution of a 3x3 system in fractions (Cramer's rule), or None when it is singular."""
    def det(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    d = det(M)
    if d == 0:
        return None
    return [Fraction(det([[r[i] if j == k else M[i][j] for j in range(3)] for i in range(3)]), d) for k in range(3)]


# ------------------------------------------------------------------ a patch in two photos

def _gain(rng, scaled: int):
    """A 2x2 patch in two photos and the gain that takes the scaled one to the other, or None."""
    a = [rng(*VALUE) for _ in range(4)]
    target = GAINS[rng(0, len(GAINS) - 1)]
    b = [round(target * x) + rng(-1, 1) for x in a]
    if len(set(a)) < 3 or any(not 1 <= y <= BRIGHT for y in b) or sorted(a) == sorted(b):
        return None
    aa, ab, bb = _dot(a, a), _dot(a, b), _dot(b, b)
    g = ab / aa
    left = [y - g * x for x, y in zip(a, b)]
    if g != target or not _near(left) or aa > MAX_SQUARES:
        return None
    # every pixel is brighter in the brighter photo, and the noise is in proportion: a dark pixel is
    # not off by as much as a bright one may be
    if any((y > x) != (g > 1) or y == x for x, y in zip(a, b)):
        return None
    if any(abs(e) > Fraction(1, 2) + g * x / 4 for x, e in zip(a, left)):
        return None
    # wa_ratio_of_sums: the sum of b over the sum of a
    if not _apart([Fraction(sum(b), sum(a))], [g]):
        return None
    # wa_mean_of_ratios: the mean of the four ratios b_i / a_i
    if not _apart([sum(Fraction(y, x) for x, y in zip(a, b)) / 4], [g]):
        return None
    # wa_other_photo_scaled: the gain that takes b to a, a.b / b.b, and its leftover a - g' b
    back = ab / bb
    if not (_apart([back], [g]) and _apart([x - back * y for x, y in zip(a, b)], left)):
        return None
    # wa_formula_inverted: a.a / a.b, which is 1 / g. No gain of GAINS is within 1/5 of 1: always apart
    if not _apart([1 / g], [g]):
        return None
    # wa_leftover_sign: g a - b. Every leftover is at least MIN_LEFT in size: always apart
    if not _apart([-e for e in left], left):
        return None
    square = lambda v: [v[:2], v[2:]]
    first, second = (a, b) if scaled == 1 else (b, a)
    return {"first": square(first), "second": square(second), "scaled": scaled, "other": 3 - scaled,
            "a": a, "b": b, "_keys": [("patch", tuple(sorted(a)))], "_some": [("gain", g, SAME_GAIN)]}


# ------------------------------------------------------------------ four edge points

def _line(rng):
    """Four edge points and their least-squares line y = m x + q, or None."""
    xs = sorted({rng(*COLUMN) for _ in range(4)})
    slope, start = Fraction(rng(-8, 8), 4), rng(*ROW)
    if len(xs) < 4 or slope == 0:
        return None
    ys = [round(start + slope * (x - xs[0])) + rng(-1, 1) for x in xs]
    if any(not ROW[0] <= y <= ROW[1] for y in ys):
        return None
    n, sx, sy = 4, sum(xs), sum(ys)
    sxx, sxy = _dot(xs, xs), _dot(xs, ys)
    det = n * sxx - sx * sx
    m, q = (n * sxy - sx * sy) / det, (sxx * sy - sx * sxy) / det
    left = [y - m * x - q for x, y in zip(xs, ys)]
    sse = _dot(left, left)
    if not _light([m, q, sse]) or not _near(left, MAX_LEFT_EDGE) or m == 0 or abs(m) > 2 or abs(m) * (xs[3] - xs[0]) < 2:
        return None
    N, r = [[sxx, sx], [sx, n]], [sxy, sy]
    # ---- checkpoint 2
    # wa_columns_swapped: the columns of A in the order (1, x): both answers turned round
    if not (_apart([[n, sx], [sx, sxx]], N) and _apart([sy, sxy], r)):
        return None
    # wa_square_of_sum: (sum of x)^2 where the sum of the x^2 belongs, and (sum x)(sum y) for the sum of the x y
    if not (_apart([[sx * sx, sx], [sx, n]], N) and _apart([sx * sy, sy], r)):
        return None
    # wa_ones_not_counted: 1 in the corner of A^T A where the number of points belongs. 4 is not 1: always apart
    if not _apart([[sxx, sx], [sx, 1]], N):
        return None
    # ---- checkpoint 3
    def squares(m2, q2):
        return sum((y - m2 * x - q2) ** 2 for x, y in zip(xs, ys))
    # wa_through_two_points: the line through the first and the last point
    m2 = Fraction(ys[3] - ys[0], xs[3] - xs[0])
    q2 = ys[0] - m2 * xs[0]
    if not (_apart([m2, q2], [m, q]) and _apart([squares(m2, q2)], [sse])):
        return None
    # wa_mean_of_slopes: the mean of the three slopes between neighbours, through the centroid
    m3 = sum(Fraction(ys[i + 1] - ys[i], xs[i + 1] - xs[i]) for i in range(3)) / 3
    q3 = Fraction(sy, n) - m3 * Fraction(sx, n)
    if not (_apart([m3], [m]) and _apart([squares(m3, q3)], [sse])):
        return None
    # wa_slope_intercept_swapped: (q, m) typed for (m, q)
    if not _apart([q, m], [m, q]):
        return None
    # wa_leftovers_not_squared: the sizes of the leftovers added up
    if not _apart([sum(abs(e) for e in left)], [sse]):
        return None
    # wa_perpendicular_distances: distances at a right angle to the line, squared: sse / (1 + m^2)
    if not _apart([sse / (1 + m * m)], [sse]):
        return None
    # wa_length_of_leftover: the length of the leftover, the square root of sse. sse is not 1
    if sse == 1 or not _apart([float(sse) ** 0.5], [sse]):
        return None
    # wa_mean_of_squares: sse / 4. sse is not 0: always apart
    if not _apart([sse / 4], [sse]):
        return None
    return {"xs": xs, "ys": ys, "pts": [[x, y] for x, y in zip(xs, ys)],
            # the same points moved along x or y are the same exercise: one key for their shape
            "_keys": [("line", (m, q)), ("shape", (tuple(x - xs[0] for x in xs), tuple(y - ys[0] for y in ys)))], "_some": [("squares", sse, SAME_SQUARES), ("columns", tuple(xs), SAME_COLUMNS)]}


# ------------------------------------------------------------------ disparities over a road

def _beside(p, q) -> bool:
    """Two pixels that touch, by a side or a corner: their labels would not fit in a figure."""
    return max(abs(p[0] - q[0]), abs(p[1] - q[1])) < 2


def _layout(rng, count: int, skew: bool):
    """`count` pixels in reading order whose centroid is a pixel, with their centred sums, or None."""
    pix = sorted({(rng(*PIXEL), rng(*PIXEL)) for _ in range(count)}, key=lambda q: (q[1], q[0]))
    if len(pix) < count or any(_beside(p, q) for i, p in enumerate(pix) for q in pix[:i]):
        return None
    xs, ys = [q[0] for q in pix], [q[1] for q in pix]
    if sum(xs) % count or sum(ys) % count:                       # the centroid is a pixel
        return None
    cx, cy = sum(xs) // count, sum(ys) // count
    sxx, syy = sum((x - cx) ** 2 for x in xs), sum((y - cy) ** 2 for y in ys)
    sxy = sum((x - cx) * (y - cy) for x, y in pix)
    if (sxy != 0) != skew or sxx * syy == sxy * sxy or max(sxx, syy) > MAX_SPREAD:
        return None
    (x1, y1), (x2, y2), (x3, y3) = pix[:3]
    if (x2 - x1) * (y3 - y1) == (y2 - y1) * (x3 - x1):           # a plane through the first three exists
        return None
    return pix, [cx, cy]


def _disparities(rng, pix):
    """Disparities at the pixels and their least-squares plane d = u x + v y + h, or None."""
    u0, v0, h0 = Fraction(rng(-5, 5), 4), Fraction(rng(2, 10), 4), rng(-6, 12)
    dis = [round(u0 * x + v0 * y + h0) + rng(-1, 1) for x, y in pix]
    if any(not DISPARITY[0] <= d <= DISPARITY[1] for d in dis) or len(set(dis)) < 3:
        return None
    rows = [[x, y, 1] for x, y in pix]
    N = [[sum(r[i] * r[j] for r in rows) for j in range(3)] for i in range(3)]
    plane = _solve3(N, [sum(r[i] * d for r, d in zip(rows, dis)) for i in range(3)])
    u, v, h = plane
    left = [d - _dot(plane, r) for r, d in zip(rows, dis)]
    if not _light(plane, MAX_DEN_PLANE) or not _near(left) or 0 in (u, h) or 2 * abs(u) > v:
        return None
    # wa_first_three_samples: the plane that passes through the first three samples, the others not used
    three = _solve3(rows[:3], dis[:3])
    if not _apart(three, plane):
        return None
    # wa_mean_for_h: u and v from the centred pixels, then the mean disparity typed for h
    mean = Fraction(sum(dis), len(dis))
    if not _apart([mean], [h]):
        return None
    # wa_x_and_y_swapped: the columns of A in the order (y, x, 1), the answer typed as it comes out.
    # v is at least twice u in size: always apart
    if not _apart([v, u, h], plane):
        return None
    # wa_no_column_of_ones: A without its column of ones, so h is typed as 0. h is not 0: always apart
    if not _apart([0], [h]):
        return None
    return dis, plane, three, mean


def _new_pixel(rng, pix, centroid, plane, three, mean):
    """One more pixel, where the plane and the wrong planes give different disparities, or None."""
    Q = [rng(*NEW), rng(*NEW)]
    u, v, h = plane
    at_q = _dot(plane, [*Q, 1])
    if any(_beside(Q, q) for q in pix) or Q == centroid or not _light([at_q], MAX_DEN_PLANE) or not 1 <= at_q <= MAX_AT_Q:
        return None
    # wa_first_three_samples and wa_mean_for_h, in the field `d`
    if not (_apart([_dot(three, [*Q, 1])], [at_q]) and _apart([u * Q[0] + v * Q[1] + mean], [at_q])):
        return None
    # wa_h_left_out: the plane is right, the disparity at Q is u x + v y without h. h is not 0
    if not _apart([at_q - h], [at_q]):
        return None
    return Q


def _plane(rng, count: int, skew: bool):
    """`count` pixels with disparities, their least-squares plane and a new pixel, or None.

    wa_slopes_one_at_a_time (u from x alone, v from y alone, as if x and y never mixed) is right
    when they do not mix (`skew` false). It can only be told apart on the skew variants, so no
    wrong/ file is kept for it; the after page names the slip on those variants."""
    layout = _layout(rng, count, skew)
    if layout is None:
        return None
    pix, centroid = layout
    for _ in range(TRIES):
        got = _disparities(rng, pix)
        if got is None:
            continue
        dis, plane, three, mean = got
        for _ in range(TRIES):
            Q = _new_pixel(rng, pix, centroid, plane, three, mean)
            if Q is not None:
                return {"count": count, "skew": skew, "pix": [list(q) for q in pix], "dis": dis, "Q": Q,
                        "_keys": [("plane", tuple(plane)), ("pixels", tuple(pix))]}
    return None


# ------------------------------------------------------------------ drawing the thirty together

def _draw(rng, index: int, seen: set) -> dict:
    parts = []
    for draw in (lambda: _gain(rng, 1 + index % 2), lambda: _line(rng),
                 lambda: _plane(rng, 5 if (index // 2) % 2 == 0 else 4, (index // 4) % 2 == 1)):
        while True:
            part = draw()
            if part is None or any(k in seen for k in part["_keys"]):
                continue
            # a gain, a sum of squares or a set of columns may come back, a few times each
            free = [[(name, value, k) for k in range(times) if (name, value, k) not in seen][:1]
                    for name, value, times in part.pop("_some", [])]
            if not all(free):
                continue
            part["_keys"] += [k for ks in free for k in ks]
            break
        seen.update(part.pop("_keys"))
        parts.append(part)
    return {**parts[0], **parts[1], **parts[2]}


_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        dice, seen = _Dice(SEED), set()
        _ALL = [_draw(dice, i, seen) for i in range(COUNT)]
    return _ALL[index]
