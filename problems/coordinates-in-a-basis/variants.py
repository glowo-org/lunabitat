"""Variants of coordinates-in-a-basis (F-011).

One variant holds two independent settings.

A calibration board in an image, y down (checkpoints 1 and 2). The board's corner (0, 0) is at the
pixel `o`; one step along the board moves the pixel by `b1`, one step across it by `b2`.

    checkpoint 1   `pixel`: the pixel of the board point `at`, o + at[0] b1 + at[1] b2;
                   `c`: the board coordinates of the pixel `q`, the solution of B c = q - o
        board = "corner"   `at` is a corner (whole numbers) and `q` lies between corners (its
                           coordinates are fractions)
        board = "centre"   `at` is the centre of a square (two halves) and `q` is a corner
    checkpoint 2   a third direction `b3`. `dep`: (alpha, beta) with b3 = alpha b1 + beta b2;
                   `recipe`: (r1, r2, t) with q - o = r1 b1 + r2 b2 + t b3 for the given `t`

Three lamps over a matte object (checkpoint 3). `lamps` are three vectors of space, a basis of it;
`photos` are the three 2x2 photos they give. The scene itself, `scene`, is hidden: one vector m per
pixel (its tilt times its paint), and a lamp l gives that pixel the brightness m . l. No page shows
`scene` before the after page.

    light = "forward"   a new lamp `target` is given: `c` are its coordinates in the basis of the
                        three lamps, `out` is the photo it gives (2x2), the same combination of
                        the three photos
    light = "reverse"   a photo `shot` is given: `c` are its coordinates in the basis of the three
                        photos, `out` is the lamp that gave it (3 entries)

By the index: light (index % 2), board (index // 2 % 2) and the size of the determinant of the lamps
(1, 2 or 3 by index % 3), so every twelve variants hold every combination once. In the variants with
index % 3 == 0 one step of the board runs along an axis of the image (one of its entries is 0, so
one equation holds one unknown only); in the others no entry of b1 or b2 is 0.

The 30 variants are drawn together, in index order from one fixed seed, so that no two share the
two steps of their board (in any order, forwards or backwards) or their three lamps (`_all`); the
`rng` of `make` is not used.

A part is drawn again until nothing is degenerate, the work stays light by hand, and every wrong
answer of its checkpoints misses the reference in the field it gets wrong; the rule that rejects
each one stands next to its name below. Board numbers are whole or have a denominator of at most 6,
lamp numbers a denominator of at most 3, so a wrong field misses by far more than the form's
tolerance. This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer
is added later.
"""

from fractions import Fraction
from itertools import combinations

import numpy as np

COUNT = 30
SEED = 20261218
IMAGE = (24, 18)     # the image of the board: every pixel a page names lies inside it, 1 from the edge
EXAMPLE = ([2, 1], [-2, 2])  # the board of the worked examples (figures.py): no variant has its two steps
STEP = 4             # entries of b1 and b2, in -STEP..STEP
DETS = (2, 3, 4, 5, 6)  # sizes of the determinant of the board's basis
MAX_C = 4            # largest size of a board coordinate
MAX_DEP = 3          # largest size of alpha and beta
TS = (-2, -1, 2, 3)  # the coefficient of b3 that the recipe must have
MAX_RECIPE = 6       # largest size of an entry of the recipe
MAX_PHOTO = 9        # largest pixel value of the three photos
MAX_SHOT = 12        # largest pixel value of the fourth photo
MAX_LAMP_C = 3       # largest size of a coordinate of the lamp
MAX_WAY = 12         # largest size of a number met in the elimination of checkpoint 3
MAX_WAY_DEN = 3      # and its largest denominator
SCENES = 60          # scenes tried for one set of lamps
TARGETS = 60         # fourth lamps tried for one scene


class _Dice:
    """Whole numbers from one seeded stream. numpy's generator is slow one number at a time, so the
    stream is drawn in blocks of uniform numbers, each turned into one whole number."""

    def __init__(self, seed: int):
        self.source, self.block = np.random.default_rng(seed), []

    def __call__(self, low: int, high: int) -> int:
        """A whole number from low to high, both included."""
        if not self.block:
            self.block = self.source.random(4096).tolist()
        return low + int(self.block.pop() * (high - low + 1))


def _dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def _comb(coefficients, vectors):
    """c1 v1 + c2 v2 + ..."""
    return [sum(c * v[k] for c, v in zip(coefficients, vectors)) for k in range(len(vectors[0]))]


def _solve2(u, v, w):
    """(x, y) with x u + y v = w, in fractions (u and v not parallel)."""
    det = u[0] * v[1] - u[1] * v[0]
    return [Fraction(w[0] * v[1] - w[1] * v[0], det), Fraction(u[0] * w[1] - u[1] * w[0], det)]


def _whole(v) -> bool:
    return all(Fraction(t).denominator == 1 for t in v)


def _apart2(u, v, min_sin2: Fraction) -> bool:
    """The lines of u and v are far enough apart: sin^2 of their angle is at least `min_sin2`."""
    cross = u[0] * v[1] - u[1] * v[0]
    return cross * cross >= min_sin2 * _dot(u, u) * _dot(v, v)


def _off_arrow(d, v) -> Fraction:
    """The squared distance from the point d to the arrow from (0, 0) to v."""
    s = min(Fraction(1), max(Fraction(0), Fraction(_dot(d, v), _dot(v, v))))
    return (d[0] - s * v[0]) ** 2 + (d[1] - s * v[1]) ** 2


# ------------------------------------------------------------------ the board (checkpoints 1 and 2)

def _key2(b1, b2):
    """The two steps of a board, whatever their order and their sense."""
    return frozenset(max(tuple(v), (-v[0], -v[1])) for v in (b1, b2))


def _basis2(dice, easy: bool):
    """Two whole steps of an image that are a basis of the plane, neither orthogonal nor equally long."""
    while True:
        b1 = [dice(-STEP, STEP), dice(-STEP, STEP)]
        b2 = [dice(-STEP, STEP), dice(-STEP, STEP)]
        det = b1[0] * b2[1] - b1[1] * b2[0]
        if abs(det) not in DETS or _key2(b1, b2) == _key2(*EXAMPLE):
            continue
        # the two dot-product shortcuts are right only for an orthogonal basis (wa_dot_over_length) of
        # unit vectors (wa_dot_products): this basis is neither, and its steps differ in length
        if _dot(b1, b2) == 0 or _dot(b1, b1) == _dot(b2, b2):
            continue
        if not _apart2(b1, b2, Fraction(1, 4)):  # the cells of the board are not thin: 30 degrees or more
            continue
        if max(_dot(b1, b1), _dot(b2, b2)) > 4 * min(_dot(b1, b1), _dot(b2, b2)):  # nor long: at most 2 to 1
            continue
        # a step along an axis of the image makes one of the two equations trivial: one such step in
        # a third of the variants, none in the others
        if (b1 + b2).count(0) != (1 if easy else 0):
            continue
        if b1[1] == b2[0]:  # wa_basis_as_rows: a symmetric B is its own transpose
            continue
        return b1, b2


def _board(dice, board: str, easy: bool) -> dict:
    while True:
        b1, b2 = _basis2(dice, easy)
        Bt = ([b1[0], b2[0]], [b1[1], b2[1]])  # the rows of B, which wa_basis_as_rows takes for its columns

        # ---- the point of the board whose pixel is asked for
        if board == "corner":
            at = [dice(-3, 4), dice(-3, 4)]
        else:
            at = [Fraction(2 * dice(-3, 3) + 1, 2), Fraction(2 * dice(-3, 3) + 1, 2)]
        if 0 in at or at[0] == at[1]:  # wa_steps_swapped: at[1] b1 + at[0] b2 is the same point when the two are equal
            continue
        away = _comb(at, [b1, b2])  # pixel - o
        if _comb(at, Bt) == away:  # wa_basis_as_rows, in the field `pixel`
            continue
        # wa_origin_forgotten misses `pixel` on every variant: o is never (0, 0)

        # ---- the pixel whose board coordinates are asked for
        if board == "corner":
            d = [dice(-14, 14), dice(-14, 14)]  # q - o
            c = _solve2(b1, b2, d)
            if _whole(c):  # between the corners: a coordinate at least is a fraction
                continue
        else:
            c = [Fraction(dice(-3, 4)), Fraction(dice(-3, 4))]
            d = _comb(c, [b1, b2])
        if 0 in c or c[0] == c[1] or max(map(abs, c)) > MAX_C:  # wa_steps_swapped, in the field `c`
            continue
        if c == at or 0 in d:
            continue
        # for the picture of the dot-product shortcut: q is 2 pixels or more from the line of b1, and
        # the projection lands a pixel or more from where the coordinate is read
        det = b1[0] * b2[1] - b1[1] * b2[0]
        if (c[1] * det) ** 2 < 4 * _dot(b1, b1) or (c[1] * _dot(b1, b2)) ** 2 < _dot(b1, b1):
            continue
        if _dot(b1, d) == 0:  # nor does the projection land on o itself
            continue
        if [_dot(b1, d), _dot(b2, d)] == c:  # wa_dot_products
            continue
        if [Fraction(_dot(b1, d), _dot(b1, b1)), Fraction(_dot(b2, d), _dot(b2, b2))] == c:  # wa_dot_over_length
            continue
        if _solve2(*Bt, d) == c:  # wa_basis_as_rows, in the field `c`
            continue
        # wa_inverse_not_swapped: the inverse of B written as [[a, -b], [-c, d]] / det, the diagonal left in place
        if [Fraction(b1[0] * d[0] - b2[0] * d[1], det), Fraction(-b1[1] * d[0] + b2[1] * d[1], det)] == c:
            continue
        # wa_origin_forgotten misses `c` on every variant (B^-1 o is never zero), and so does
        # wa_difference_reversed (c is never zero)

        # ---- a third direction, and the recipe with t steps along it
        b3 = [dice(-5, 5), dice(-5, 5)]
        if _dot(b3, b3) < 5 or not (_apart2(b3, b1, Fraction(1, 8)) and _apart2(b3, b2, Fraction(1, 8))):
            continue  # a step of some length, about 20 degrees from both others: alpha and beta are not zero
        if any(_off_arrow(d, v) < 4 for v in (b1, b2, b3)):  # q is 2 pixels or more from the three arrows drawn at o
            continue
        dep = _solve2(b1, b2, b3)
        if dep[0] == dep[1] or max(map(abs, dep)) > MAX_DEP:  # wa_dep_swapped needs alpha != beta
            continue
        if dep in (c, [-c[0], -c[1]], at, [-at[0], -at[1]]):  # b3 is a direction of its own, not the way to a point of the page
            continue
        if abs(dep[0]) == 1 and abs(dep[1]) == 1:  # not a diagonal of one cell: that one is read off the picture
            continue
        if [_dot(b1, b3), _dot(b2, b3)] == dep:  # wa_dot_products
            continue
        if [Fraction(_dot(b1, b3), _dot(b1, b1)), Fraction(_dot(b2, b3), _dot(b2, b2))] == dep:  # wa_dot_over_length
            continue
        if _solve2(*Bt, b3) == dep:  # wa_basis_as_rows
            continue
        t = TS[dice(0, len(TS) - 1)]
        recipe = [c[0] - t * dep[0], c[1] - t * dep[1]]
        if 0 in recipe or max(map(abs, recipe)) > MAX_RECIPE:
            continue
        # wa_dep_sign, wa_recipe_sign and wa_recipe_unchanged miss on every variant: t, alpha and
        # beta are never zero
        # the after page also writes q - o in the bases (b1, b3) and (b2, b3): plain numbers there too
        others = _solve2(b1, b3, d) + _solve2(b2, b3, d)
        if max(v.denominator for v in others) > 6 or max(map(abs, others)) > MAX_RECIPE:
            continue

        # ---- the corner (0, 0) of the board, placed so that every pixel of the pages is in the image,
        # and with them the corners of the walks the after pages draw: along b1 first, then b2; the
        # loop; and the recipe as t b3, then r1 b1, then r2 b2
        along3 = [t * b3[0], t * b3[1]]
        drawn = [[0, 0], b1, b2, b3, away, d, [at[0] * v for v in b1], [c[0] * v for v in b1], [dep[0] * v for v in b1],
                 along3, [along3[k] + recipe[0] * b1[k] for k in (0, 1)]]
        low = [min(v[k] for v in drawn) for k in (0, 1)]
        high = [max(v[k] for v in drawn) for k in (0, 1)]
        first = [_ceil(1 - low[k]) for k in (0, 1)]
        last = [_floor(IMAGE[k] - 1 - high[k]) for k in (0, 1)]
        if first[0] > last[0] or first[1] > last[1]:
            continue
        o = [dice(first[k], last[k]) for k in (0, 1)]
        q = [o[0] + int(d[0]), o[1] + int(d[1])]
        return {"board": board, "o": o, "b1": b1, "b2": b2, "at": [float(v) if board == "centre" else int(v) for v in at],
                "q": q, "b3": b3, "t": t}


def _ceil(v) -> int:
    v = Fraction(v)
    return -((-v.numerator) // v.denominator)


def _floor(v) -> int:
    v = Fraction(v)
    return v.numerator // v.denominator


# ------------------------------------------------------------------ the lamps (checkpoint 3)

def _det3(M) -> int:
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def _solve3(M, w, way=None):
    """The solution of M x = w by elimination as a textbook does it (a row exchange only where a zero
    stands in the place of a pivot), in fractions; None when M is singular. `way` collects every
    number written on the way."""
    A = [[Fraction(v) for v in row] + [Fraction(b)] for row, b in zip(M, w)]
    n = len(A)
    for k in range(n):
        i = next((i for i in range(k, n) if A[i][k] != 0), None)
        if i is None:
            return None
        A[k], A[i] = A[i], A[k]
        for i in range(k + 1, n):
            l = A[i][k] / A[k][k]
            A[i] = [x - l * y for x, y in zip(A[i], A[k])]
            if way is not None:
                way += [l, *A[i]]
    x = [Fraction(0)] * n
    for k in reversed(range(n)):
        x[k] = (A[k][n] - sum(A[k][j] * x[j] for j in range(k + 1, n))) / A[k][k]
        if way is not None:
            way.append(x[k])
    return x


def _columns(M):
    return [[row[k] for row in M] for k in range(len(M[0]))]


def _lamps(dice, light: str, size: int) -> dict:
    while True:
        # three lamps above the table (z up), as the columns of L
        lamps = [[dice(-3, 3), dice(-3, 3), dice(1, 3)] for _ in range(3)]
        if any(l[0] == 0 and l[1] == 0 for l in lamps):  # none straight above the object: its arrow would lie on the z axis
            continue
        L = _columns(lamps)
        if abs(_det3(L)) != size:
            continue
        if any(_dot(u, v) == 0 for u, v in combinations(lamps, 2)):  # no two at a right angle
            continue
        if len({_dot(l, l) for l in lamps}) < 3:  # three different strengths
            continue
        # no two closer than 30 degrees: the three arrows stay apart in the picture
        if any(4 * _dot(u, v) ** 2 > 3 * _dot(u, u) * _dot(v, v) for u, v in combinations(lamps, 2)):
            continue
        for _ in range(SCENES):
            found = _scene(dice, light, size, lamps)
            if found:
                return {"light": light, "lamps": lamps, **found}


def _scene(dice, light: str, size: int, lamps) -> dict | None:
    """A scene for the three lamps, and a fourth lamp with its photo; None when the draw fails."""
    # one vector m per pixel, facing up; the lamps light every pixel (no pixel is in shadow)
    scene = [[dice(-2, 2), dice(-2, 2), dice(1, 3)] for _ in range(4)]
    values = [[_dot(m, l) for l in lamps] for m in scene]  # row k: pixel k under the three lamps
    if min(map(min, values)) < 1 or max(map(max, values)) > MAX_PHOTO:
        return None
    if any(_det3(list(three)) == 0 for three in combinations(scene, 3)):  # any three pixels fix the lamp
        return None
    if abs(_det3(scene[:3])) != 1:  # the first three pixels are the lightest system to solve
        return None
    if len({tuple(v) for v in _columns(values)}) < 3 or len({tuple(v) for v in values}) < 4:
        return None  # three different photos, and four pixels that differ
    if any(len(set(v)) < 2 for v in _columns(values)):  # no photo is one flat grey
        return None
    photos = [[[values[0][i], values[1][i]], [values[2][i], values[3][i]]] for i in range(3)]
    L = _columns(lamps)

    for _ in range(TARGETS):
        target = [dice(-4, 4), dice(-4, 4), dice(1, 4)]
        if target[0] == 0 and target[1] == 0:  # nor is the fourth lamp
            continue
        shot_values = [_dot(m, target) for m in scene]
        if min(shot_values) < 1 or max(shot_values) > MAX_SHOT:  # the fourth lamp lights every pixel too
            continue
        if len(set(shot_values)) < 3:
            continue
        # about 20 degrees or more from each of the three lamps: its arrow stands apart in the picture
        if any(8 * _dot(target, l) ** 2 > 7 * _dot(target, target) * _dot(l, l) for l in lamps):
            continue
        way = []
        if light == "forward":
            c = _solve3(L, target, way)
        else:
            c = _solve3(values[:3], shot_values[:3], way)
        if max(abs(v) for v in way) > MAX_WAY or max(v.denominator for v in way) > MAX_WAY_DEN:
            continue  # the elimination stays light by hand
        if 0 in c or max(map(abs, c)) > MAX_LAMP_C or (size > 1 and _whole(c)):
            continue  # every lamp counts; a fraction shows when the determinant allows one
        if sum(1 for v in c if abs(v) != 1) < 2 or len(set(c)) < 2:  # not whole photos added and subtracted only,
            continue                                                 # nor one number three times
        if min(c) > 0:  # one photo at least is subtracted: no setting of the three lamps gives this light
            continue
        if c == target:  # wa_standard_coordinates: the lamp's x, y, z taken for its coordinates, or the other way round
            continue

        # the basis the checkpoint solves in, and what it solves for: lamps and a lamp, or photos and a photo
        if light == "forward":
            basis, goal = lamps, target
        else:
            basis, goal = _columns(values), shot_values
        if [_dot(v, goal) for v in basis] == c:  # wa_dot_products
            continue
        if [Fraction(_dot(v, goal), _dot(v, v)) for v in basis] == c:  # wa_dot_over_length
            continue
        # wa_basis_as_rows: the three basis vectors written as the rows of the system (of the first
        # three pixels, for photos); a singular system gives no answer at all
        if _solve3([v[:3] for v in basis], goal[:3]) == c:
            continue
        if light == "forward":
            return {"photos": photos, "scene": scene, "target": target}
        return {"photos": photos, "scene": scene, "shot": [shot_values[:2], shot_values[2:]]}
    return None


_ALL: list = []


def _all() -> list:
    """Every variant, drawn in index order from one stream: raising COUNT keeps the old ones."""
    if not _ALL:
        dice, seen = _Dice(SEED), set()
        for index in range(COUNT):
            light = "forward" if index % 2 == 0 else "reverse"
            board = "corner" if index // 2 % 2 == 0 else "centre"
            while True:
                first = _board(dice, board, index % 3 == 0)
                if _key2(first["b1"], first["b2"]) not in seen:
                    break
            while True:
                second = _lamps(dice, light, (1, 2, 3)[index % 3])
                if frozenset(map(tuple, second["lamps"])) not in seen:
                    break
            seen.update((_key2(first["b1"], first["b2"]), frozenset(map(tuple, second["lamps"]))))
            _ALL.append({**first, **second})
    return _ALL


def make(rng, index) -> dict:
    return _all()[index]
