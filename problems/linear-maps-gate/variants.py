"""Variants of linear-maps-gate (F-011): two linear maps of the plane per attempt, A and B, the
steps of an augmentation pipeline, and four questions on them.

    checkpoint 1   A is known only from the images `w1`, `w2` of two points `u1`, `u2`: the learner
                   writes A and the image of the patch corner `corner`.
    checkpoint 2   B is told in words (`kind`): a turn by `deg` degrees in a `sense`, a mirror in
                   a line at `deg` degrees whose `slope` rises or falls to the right, or a shear
                   along `axis` that slides one named point (`dist` from the origin) by `slide`
                   `toward` one side. Every direction is as the eye sees it on a screen, where y
                   points down, on every variant: the learner writes B.
    checkpoint 3   the pipeline "first A, then B" as one matrix, M = B A. `stated` is how the
                   order is told: "words" (first A, then B), "lines" (`mid = A @ x`,
                   `out = B @ mid`) or "nested" (`out = B @ (A @ x)`, where the product is read off
                   as it stands and the factors swapped by rote are wrong).
    checkpoint 4   the two steps in the other order, first B, then A, on points kept as the rows
                   of a table P: the W with `P @ W`, which is (A B)^T = B^T A^T. It is neither M
                   nor M^T, so nothing typed in checkpoint 3 can be reused.

What the index decides, so that each mode gets its share of the 30 variants (g = index // 3):

- `kind`: index % 3 gives turn, mirror, shear, except that the turns of g = 4 and g = 9 are
  shears: a turn by 30, 60, 120 or 150 degrees has only eight matrices to offer. So eight turns
  (TURNS, each angle in each sense once), ten mirrors (MIRRORS, each of 15, 30, 45, 60, 75 degrees
  with each slope once) and twelve shears; no B comes twice;
- `stated` from (index + g) % 3: the nine combinations of kind and stated all come;
- a shear takes its axis in turn, x then y, six of each.

The rest is drawn, all 30 variants together in index order from one fixed seed (variants.py is
loaded once per process; `rng` is not used), so that the variants differ in substance:

- no two A hold the same four numbers up to their order and signs;
- a pair of given points comes at most twice, a patch (the sizes of the corner's coordinates) at
  most three times, and no corner twice;
- no two shears share the pair {dist, slide}, so no two share the size of their factor.

Rejection rules, and why every wrong answer fails on every variant. This file reads neither ref.py
nor wrong/, so the variants do not move when a wrong answer is added later. MARGIN, 0.2, is the
least miss asked of a wrong matrix in checkpoints 3 and 4, tested in exact arithmetic; the form's
tolerance is 1e-4.

A (whole numbers between -4 and 4, at most one zero, invertible, |a12| != |a21|)

checkpoint 1 (U = [u1 u2] holds the two given points side by side, so [w1 w2] = A U)
- neither given point is e_1 or e_2, so no column of A is handed over, and e_1, e_2 are whole or
  half combinations of the two points (determinant 1 or 2 in size); neither image is one of the
  two given points, and the corner is on neither of the lines from the origin through them;
- wa_images_as_rows (A transposed): a12 != a21, a miss of 1 at least;
- wa_given_images_as_columns ([w1 w2]): A (u1 - e_1) and A (u2 - e_2) are not zero, so both
  columns are wrong, by 1 at least;
- wa_points_as_rows (the system set up with the given points as the rows of a matrix, which
  gives [w1 w2] U^-T): U is not symmetric (rule below), so it differs from A = [w1 w2] U^-1, by
  1/2 at least since the determinant is 1 or 2;
- wa_point_on_rows (A^T Q): differs from A Q by (a12 - a21) (Q_y, -Q_x), and Q has no zero entry;
- wa_corner_on_given_images ([w1 w2] Q): checked below, (U - I) Q != 0.

checkpoint 2 (B is [[cos t, -sin t], [sin t, cos t]] for a turn by t, [[cos 2s, sin 2s],
[sin 2s, -cos 2s]] for a mirror in the line at s, [[1, k], [0, 1]] or [[1, 0], [k, 1]] for a
shear; t, s and k carry the sign that y down gives them)
- wa_frame_ignored (y taken to point up, as on paper: t, s, k with the other sign): t is never a
  multiple of 90 and 2s never a multiple of 180, so two entries differ by 2 |sin| >= 1; k is never
  0, and 2 |k| >= 2/7;
- wa_wrong_place: a turn with the minus sign on the other sine (as above); a mirror with the
  signs of a turn, whose second column is the opposite of the right one, a vector of length 1:
  one entry differs by sqrt(2) at least; a shear with k in the other corner, |k| >= 1/7 away;
- wa_wrong_numbers: a turn with cos and sin exchanged, and t is never 45 or -135 degrees: every
  entry differs by (sqrt(3) - 1) / 2 = 0.37 at least; a mirror with s where 2s belongs, and over
  the five angles one entry differs by 0.24 at least (sin 15 for sin 30); a shear with the ratio
  upside down, and dist != slide, both at most 7: the two differ by 7/6 - 6/7 = 0.31 at least.

checkpoint 3 (M = B A; rules checked below with MARGIN)
- wa_other_order (A B): A B is far from B A;
- wa_entry_by_entry (b_ij a_ij) and wa_rows_with_rows (B A^T) are far from M.

checkpoint 4 (W = (A B)^T = B^T A^T; rules checked below with MARGIN)
- wa_untransposed (A B): A B is not symmetric;
- wa_transposes_in_same_order (A^T B^T = M^T, which is also "the answer of checkpoint 3,
  transposed"): A B is far from B A, so their transposes are;
- wa_order_flipped_without_transposes (B A = M): B^T A^T is far from B A;
- M is not symmetric either, so these three wrong matrices are three different ones.

`A` and `B` are answers of checkpoints 1 and 2: their briefs and labels never show them, and the
later checkpoints, which open after them, do. The keys under `show` are worked values for the
after pages only. Each ref.py computes its answer from what its own page gives.
"""

import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261215
MARGIN = Fraction(1, 5)

KINDS = ("turn", "mirror", "shear")
STATED = ("words", "lines", "nested")

# (degrees, sense as the eye sees it), one per turn in index order: the eight turns there are
TURNS = [(30, "clockwise"), (120, "counter-clockwise"), (150, "clockwise"), (60, "counter-clockwise"),
         (60, "clockwise"), (150, "counter-clockwise"), (120, "clockwise"), (30, "counter-clockwise")]
SHEAR_FOR_TURN = (4, 9)      # the values of g whose turn is a shear
# (degrees to the x axis, whether the line rises or falls to the right as the eye sees it), by g:
# the ten lines there are
MIRRORS = [(30, "rises"), (75, "falls"), (15, "rises"), (60, "falls"), (45, "rises"),
           (75, "rises"), (30, "falls"), (60, "rises"), (15, "falls"), (45, "falls")]

# the points whose images are given in checkpoint 1: never e_1 or e_2
POINTS = [(1, 1), (1, -1), (-1, 1), (2, 1), (1, 2), (1, -2), (2, -1), (-1, 2), (-2, 1),
          (3, 1), (1, 3), (3, 2), (2, 3)]
# a pair (u, v): e_1 and e_2 are whole or half combinations of u and v, and the matrix [u v] is
# not symmetric (wa_points_as_rows): 28 pairs, 20 up to their order
PAIRS = [(u, v) for u in POINTS for v in POINTS
         if abs(u[0] * v[1] - u[1] * v[0]) in (1, 2) and u[1] != v[0]]
# (slide, dist) of a shear: coprime, different, dist >= 2, so the factor is never a whole number
SHEARS = [(c, h) for h in range(2, 8) for c in range(1, 8) if c != h and math.gcd(c, h) == 1]
# matrices of the worked examples of the block's practice problems, which the gate does not repeat
EXAMPLES = ([[2, 1], [-1, 3]], [[1, 2], [0, -1]], [[3, 1], [2, 4]])


# ---------------------------------------------------------------- exact numbers a + b sqrt(3)

HALF = Fraction(1, 2)
ZERO, ONE = (Fraction(0), Fraction(0)), (Fraction(1), Fraction(0))
COS = {30: (0, HALF), 60: (HALF, 0), 90: (0, 0), 120: (-HALF, 0), 150: (0, -HALF)}
SIN = {30: (HALF, 0), 60: (0, HALF), 90: (1, 0), 120: (0, HALF), 150: (HALF, 0)}


def _neg(v):
    return (-v[0], -v[1])


def _mix(a, u, b, v):
    """a u + b v for whole numbers a, b and exact numbers u, v."""
    return (a * u[0] + b * v[0], a * u[1] + b * v[1])


def _value(v) -> float:
    return float(v[0]) + float(v[1]) * math.sqrt(3)


def _cos_sin(t: int):
    """cos and sin of t degrees, t being plus or minus one of 30, 60, 90, 120, 150."""
    c, s = COS[abs(t)], SIN[abs(t)]
    c, s = (Fraction(c[0]), Fraction(c[1])), (Fraction(s[0]), Fraction(s[1]))
    return c, (s if t > 0 else _neg(s))


def _frac(v) -> str:
    """LaTeX of a fraction: 3, -\\tfrac{2}{5}."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _tex(v) -> str:
    """LaTeX of a + b sqrt(3): 2, -\\tfrac{3}{4}, \\tfrac{\\sqrt{3}}{2}, \\tfrac{3\\sqrt{3} - 4}{2},
    -\\tfrac{4 + \\sqrt{3}}{2}."""
    a, b = Fraction(v[0]), Fraction(v[1])
    if b == 0:
        return _frac(a)
    if a == 0:
        n, d = abs(b.numerator), b.denominator
        top = ("" if n == 1 else str(n)) + r"\sqrt{3}"
        return ("-" if b < 0 else "") + (top if d == 1 else rf"\tfrac{{{top}}}{{{d}}}")
    d = math.lcm(a.denominator, b.denominator)
    x, y = int(a * d), int(b * d)
    root = ("" if abs(y) == 1 else str(abs(y))) + r"\sqrt{3}"
    if x > 0:
        terms = f"{x} {'+' if y > 0 else '-'} {root}"
    elif y > 0:
        terms = f"{root} - {abs(x)}"
    else:                    # both negative: the sign goes in front
        terms = f"{abs(x)} + {root}"
        return "-(" + terms + ")" if d == 1 else rf"-\tfrac{{{terms}}}{{{d}}}"
    return terms if d == 1 else rf"\tfrac{{{terms}}}{{{d}}}"


def _parts(v) -> list[int]:
    """a + b sqrt(3) as three whole numbers [x, y, d]: (x + y sqrt(3)) / d."""
    a, b = Fraction(v[0]), Fraction(v[1])
    d = math.lcm(a.denominator, b.denominator)
    return [int(a * d), int(b * d), d]


def _matrix_tex(M) -> list[list[str]]:
    return [[_tex(v) for v in row] for row in M]


def _floats(M) -> np.ndarray:
    return np.array([[_value(v) for v in row] for row in M])


def _exact(A) -> list:
    """A matrix of whole numbers as exact numbers."""
    return [[(Fraction(int(v)), Fraction(0)) for v in row] for row in A]


def _product(X, Y) -> list:
    """X Y for two 2x2 matrices of exact numbers, one of which holds whole numbers only (so no
    two square roots ever meet)."""
    out = []
    for i in range(2):
        row = []
        for j in range(2):
            total = (Fraction(0), Fraction(0))
            for k in range(2):
                x, y = X[i][k], Y[k][j]
                if x[1] == 0:
                    term = (x[0] * y[0], x[0] * y[1])
                else:
                    assert y[1] == 0
                    term = (x[0] * y[0], x[1] * y[0])
                total = (total[0] + term[0], total[1] + term[1])
            row.append(total)
        out.append(row)
    return out


def _transpose(X) -> list:
    return [[X[0][0], X[1][0]], [X[0][1], X[1][1]]]


def _combination(coefficients, terms) -> str:
    """LaTeX of c1 t1 + c2 t2, as in `2\\,(1, 1) - (2, 1)`; a coefficient 1 is left out, a term
    with the coefficient 0 too."""
    out = ""
    for c, t in zip(coefficients, terms):
        c = Fraction(c)
        if c == 0:
            continue
        if out:
            out += " - " if c < 0 else " + "
        elif c < 0:
            out += "-"
        out += (_frac(abs(c)) + r"\," if abs(c) != 1 else "") + t
    return out


def _landing(coefficients, w1, w2, column) -> str:
    """LaTeX of where a basis vector lands: the combination of the two given images and its value,
    or the value alone when the basis vector is itself one of the two given points."""
    value = _pair(column)
    if sorted(coefficients) == [0, 1]:
        return value
    return _combination(coefficients, [_pair(w1), _pair(w2)]) + " = " + value


def _pair(v) -> str:
    return "(" + ", ".join(_tex(t) if isinstance(t, tuple) else _frac(t) for t in v) + ")"


# ---------------------------------------------------------------- the second step, B

def _wrap(t: int) -> int:
    """An angle in degrees brought into (-180, 180]."""
    t = t % 360
    return t - 360 if t > 180 else t


UP = -1                      # y points down on a screen: what the eye calls "up" is towards -y
TOWARDS_Y = "clockwise"      # the sense, as the eye sees it there, from the x axis to the y axis


def _turn_matrix(t: int) -> list:
    c, s = _cos_sin(t)
    return [[c, _neg(s)], [s, c]]


def _mirror_matrix(s: int) -> list:
    c2, s2 = _cos_sin(2 * s)
    return [[c2, s2], [s2, _neg(c2)]]


def _shear_matrix(axis: str, k: Fraction) -> list:
    k = (Fraction(k), Fraction(0))
    return [[ONE, k], [ZERO, ONE]] if axis == "x" else [[ONE, ZERO], [k, ONE]]


def _second_step(rng, kind: str, number: int) -> dict:
    """The description of B (the `number`-th of its kind), its exact matrix, the matrix the same
    words give on paper, with y up, and what the after page of checkpoint 2 shows."""
    up = UP
    words = {"deg": 0, "sense": "", "slope": "", "runs": "", "axis": "", "dist": 0, "slide": 0, "toward": ""}
    if kind == "turn":
        deg, sense = TURNS[number]
        t = deg if sense == TOWARDS_Y else -deg
        B, other = _turn_matrix(t), _turn_matrix(-t)
        words.update(deg=deg, sense=sense)
        shown = {"t": t, "t_e2": _wrap(t + 90)}
        check = [[math.cos(math.radians(t)), -math.sin(math.radians(t))],
                 [math.sin(math.radians(t)), math.cos(math.radians(t))]]
    elif kind == "mirror":
        deg, slope = MIRRORS[number]
        s = deg * up if slope == "rises" else -deg * up
        B, other = _mirror_matrix(s), _mirror_matrix(-s)
        runs = "lower left to the upper right" if slope == "rises" else "upper left to the lower right"
        words.update(deg=deg, slope=slope, runs=runs)
        shown = {"s": s, "double": 2 * s, "e2_at": _wrap(2 * s - 90)}
        check = [[math.cos(math.radians(2 * s)), math.sin(math.radians(2 * s))],
                 [math.sin(math.radians(2 * s)), -math.cos(math.radians(2 * s))]]
    else:
        axis = "xy"[number % 2]
        slide, dist = SHEARS[int(rng.integers(len(SHEARS)))]
        if axis == "x":      # the point seen `dist` above the origin slides right or left
            toward = ("right", "left")[int(rng.integers(2))]
            start = [0, up * dist]
            move = slide if toward == "right" else -slide
            k = Fraction(move, start[1])
            end = [move, start[1]]
        else:                # the point `dist` to the right of the origin slides up or down
            toward = ("up", "down")[int(rng.integers(2))]
            start = [dist, 0]
            move = up * slide if toward == "up" else -up * slide
            k = Fraction(move, start[0])
            end = [start[0], move]
        B, other = _shear_matrix(axis, k), _shear_matrix(axis, -k)
        words.update(axis=axis, dist=dist, slide=slide, toward=toward)
        shown = {"start": start, "end": end, "move": move, "k": _frac(k), "minus_k": _frac(-k),
                 "upside": _frac(1 / k), "across": start[1] if axis == "x" else start[0]}
        check = [[1, float(k)], [0, 1]] if axis == "x" else [[1, 0], [float(k), 1]]
    assert np.allclose(_floats(B), check)        # the exact matrix is the one the words describe
    shown.update(e1=_pair([B[0][0], B[1][0]]), e2=_pair([B[0][1], B[1][1]]),
                 other_frame=_matrix_tex(other))
    return {"words": words, "B": B, "shown": shown, "shear": (words["slide"], words["dist"])}


# ---------------------------------------------------------------- one variant, all variants

def _positive(v) -> bool:
    """Whether a + b sqrt(3) > 0, decided in exact arithmetic."""
    a, b = v
    if a >= 0 and b >= 0:
        return a > 0 or b > 0
    if a <= 0 and b <= 0:
        return False
    return (a * a > 3 * b * b) == (a > 0)       # opposite signs: the larger of |a| and |b| sqrt(3) wins


def _far(X, Y) -> bool:
    """Whether two matrices of exact numbers differ by MARGIN at least in some entry. Exact, so
    that a difference of just MARGIN is judged alike on every machine (floats might not agree)."""
    for row_x, row_y in zip(X, Y):
        for x, y in zip(row_x, row_y):
            d = (x[0] - y[0], x[1] - y[1])
            if not _positive((MARGIN - d[0], -d[1])) or not _positive((MARGIN + d[0], d[1])):
                return True                      # d >= MARGIN or d <= -MARGIN
    return False


def _kind(index: int) -> str:
    g = index // 3
    return "shear" if index % 3 == 0 and g in SHEAR_FOR_TURN else KINDS[index % 3]


def _draw(rng, index: int, seen: dict) -> dict:
    kind = _kind(index)
    g = index // 3
    number = sum(_kind(i) == kind for i in range(index))     # how many of this kind came before
    stated = STATED[(index + g) % 3]
    while True:
        step = _second_step(rng, kind, number)
        if kind == "shear" and frozenset(step["shear"]) in seen["shear"]:
            continue

        # the first step
        A = rng.integers(-4, 5, size=(2, 2))
        if (A == 0).sum() > 1 or abs(A[0, 1]) == abs(A[1, 0]) or A[0, 0] * A[1, 1] == A[0, 1] * A[1, 0]:
            continue
        if A.tolist() in EXAMPLES or A.T.tolist() in EXAMPLES:
            continue
        key_A = tuple(sorted(abs(int(v)) for v in A.ravel()))
        if key_A in seen["A"]:
            continue

        # checkpoint 1: two points, their images, a corner of the patch
        u1, u2 = PAIRS[int(rng.integers(len(PAIRS)))]
        key_points = frozenset((u1, u2))
        if seen["points"].get(key_points, 0) >= 2:
            continue
        U = np.array([u1, u2]).T                     # the two points side by side
        images = A @ U
        if abs(images).max() > 12:
            continue
        if any(tuple(int(v) for v in images[:, c]) in (u1, u2) for c in range(2)):
            continue                                 # no image is one of the two given points
        size = rng.choice(np.arange(2, 8), size=2, replace=False)
        corner = [int(size[0]) * int(rng.choice([-1, 1])), int(size[1]) * int(rng.choice([-1, 1]))]
        key_patch = frozenset(int(v) for v in size)
        if tuple(corner) in seen["corner"] or seen["patch"].get(key_patch, 0) >= 3:
            continue
        q = np.array(corner)
        if any(q[0] * u[1] == q[1] * u[0] for u in (u1, u2)):   # the corner is on neither given line
            continue
        Aq = A @ q
        if abs(Aq).max() > 40:
            continue
        if (images @ q == Aq).all():                 # wa_corner_on_given_images
            continue
        assert (A.T @ q != Aq).all()                 # wa_point_on_rows (see the docstring)
        assert (images != A).any(axis=0).all()       # wa_given_images_as_columns: both columns

        # checkpoints 3 and 4, in exact numbers
        Bx, Ax = step["B"], _exact(A)
        Mx, ABx = _product(Bx, Ax), _product(Ax, Bx)
        if not _far(Mx, ABx):                        # wa_other_order, wa_transposes_in_same_order
            continue
        entrywise = [[(Bx[i][j][0] * Ax[i][j][0], Bx[i][j][1] * Ax[i][j][0]) for j in range(2)] for i in range(2)]
        if not _far(Mx, entrywise) or not _far(Mx, _product(Bx, _transpose(Ax))):
            continue                                 # wa_entry_by_entry, wa_rows_with_rows
        Wx = _transpose(ABx)                         # checkpoint 4: first B, then A, on rows
        if not _far(Wx, ABx):                        # wa_untransposed
            continue
        if not _far(Wx, Mx):                         # wa_order_flipped_without_transposes
            continue
        if not _far(_transpose(Mx), Mx):             # M^T and M are two different wrong answers
            continue

        seen["A"].add(key_A)
        seen["points"][key_points] = seen["points"].get(key_points, 0) + 1
        seen["corner"].add(tuple(corner))
        seen["patch"][key_patch] = seen["patch"].get(key_patch, 0) + 1
        if kind == "shear":
            seen["shear"].add(frozenset(step["shear"]))
        break

    A = A.tolist()
    w1, w2 = images[:, 0].tolist(), images[:, 1].tolist()
    # e_1 and e_2 as combinations of the two given points (Cramer's rule)
    det = u1[0] * u2[1] - u1[1] * u2[0]
    on_points = [[Fraction(e[0] * u2[1] - e[1] * u2[0], det), Fraction(u1[0] * e[1] - u1[1] * e[0], det)]
                 for e in ((1, 0), (0, 1))]
    names = [_pair(u1), _pair(u2)]
    a1, a2 = [A[0][0], A[1][0]], [A[0][1], A[1][1]]

    B = _floats(Bx)                                  # the exact products are the products
    assert np.allclose(_floats(Mx), B @ A) and np.allclose(_floats(ABx), A @ B)
    assert np.allclose(_floats(_product(_transpose(Bx), _transpose(Ax))), (A @ B).T)
    Mq = [_mix(corner[0], Mx[r][0], corner[1], Mx[r][1]) for r in range(2)]
    ABq = [_mix(corner[0], ABx[r][0], corner[1], ABx[r][1]) for r in range(2)]
    table = [corner, [-corner[0], corner[1]], [-corner[0], -corner[1]], [corner[0], -corner[1]]]

    return {
        # checkpoint 1
        "u1": list(u1), "u2": list(u2), "w1": w1, "w2": w2, "corner": corner, "table": table,
        # checkpoint 2
        "kind": kind, **step["words"],
        # checkpoint 3
        "stated": stated,
        # the two steps as matrices, for the pages that come after their checkpoints: A in whole
        # numbers, B as LaTeX and as [x, y, d] per entry, standing for (x + y sqrt(3)) / d
        "A": A, "B": _matrix_tex(Bx), "B_parts": [[_parts(v) for v in row] for row in Bx],
        # worked values, for the after pages only
        "show": {
            "e1_on": _combination(on_points[0], names), "e2_on": _combination(on_points[1], names),
            "e1_lands": _landing(on_points[0], w1, w2, a1), "e2_lands": _landing(on_points[1], w1, w2, a2),
            "a1": a1, "a2": a2, "rows": [a1, a2], "Aq": Aq.tolist(),
            "q_on_basis": _combination(corner, ["e_1", "e_2"]),
            "q_on_columns": _combination(corner, [_pair(a1), _pair(a2)]),
            **step["shown"],
            "M": _matrix_tex(Mx), "Mq": [_tex(v) for v in Mq],
            "W": _matrix_tex(Wx), "At": [a1, a2], "Bt": _matrix_tex(_transpose(Bx)),
            "ABq": [_tex(v) for v in ABq],
        },
    }


_ALL = None


def make(rng, index):
    """All the variants are drawn together (see the docstring), so `rng` is not used."""
    global _ALL
    if _ALL is None:
        draw = np.random.default_rng(SEED)
        seen = {"A": set(), "points": {}, "corner": set(), "patch": {}, "shear": set()}
        _ALL = [_draw(draw, i, seen) for i in range(COUNT)]
    return _ALL[index]
