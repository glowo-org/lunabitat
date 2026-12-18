"""Variants of one-map-two-bases (F-011).

Three independent parts, under their own keys:

1. `colour` (checkpoints 1 and 2): a luma-chroma colour space given by its basis, the columns of
   `P`: grey (1, 1, 1) and two chroma directions with whole entries. Checkpoint 1 asks for the
   matrix that turns RGB numbers into coordinates (the inverse of P) and for the coordinates of
   the pixel `x`. Checkpoint 2 asks for the RGB matrix that multiplies both chroma coordinates by
   `s` (given as [numerator, denominator]) and for what it makes of the pixel `y`.
2. `pose` (checkpoint 3): the motion of a camera between two frames of a video, X -> R X + t, in
   the axes of one convention (`src`), to be written in the axes of another (`dst`). `N` and
   `den` give the rotation R = N / den; `t` is whole.
3. `own` (checkpoint 4): a map of the plane and a basis `u`, `v` in which it is simple. In the
   mode "forward" the brief gives the usual matrix `A` and a point `x`, and asks for the matrix
   of the map in the basis and for the (u, v) coordinates of the point where x lands. In the mode
   "reversed" it gives where u and v land (`D`, and `lands` as text) and a point by its (u, v)
   coordinates `c`, and asks for the usual matrix and for the point where it lands.

What varies, besides every number:

- part 1: the factor `s` (2, -1 and 3 in eight variants each, 1/2 in six) and the denominator of
  the luma weights (the determinant of P up to sign: 2, 3 or 4). Checkpoint 2's matrix depends on
  the luma weights and on s only, so no two variants share that pair;
- part 2, by index % 4, the pair of conventions: OpenCV to ROS, ROS to OpenGL, OpenGL to ROS, ROS
  to OpenCV. Each has a matrix S that moves entries and is not its own inverse (the pair OpenCV
  and OpenGL, whose S only changes signs and is its own inverse, is the worked example of the
  page and no variant). By index % 3, the denominator of R: 3, 7 or 9;
- part 3, by index % 3, what the map is in its own basis: a stretch (u and v each multiplied by a
  number), a shear (one of the two stays, the other slides along it) or a swap (u lands on a
  multiple of v, and v on a multiple of u; a quarter turn of the slanted grid is one of these);
  and by (index // 3) % 2 the direction, forward or reversed. The basis has a determinant of
  size 1 to 4 (a stretch whose usual matrix is whole needs 2 at least) and its two directions are
  at least 25 degrees apart.

A part is redrawn until nothing is degenerate, the work stays small enough for pencil and paper,
and every wrong answer of its checkpoints misses the reference, by more than `GAP` times the
form's tolerance, in every field it gets wrong. The rule that rejects each one is written next to
its name below.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the basis of part 1, its pair (luma weights, s) or one of its
pixels; the rotation of part 2 or the sizes of its translation; the basis of part 3, its usual matrix,
or (within one direction) its matrix in its own basis. `rng` is not used.

Fixed examples of the pages, which no variant has: the colour space YCoCg (its luma weights
1/4, 1/2, 1/4 are kept out, and its basis with them) and the factors of its strip of swatches;
the conventions OpenCV and OpenGL with a rotation that has zeros and the translation (2, 1, 5);
and the basis (1, 1), (-2, 1) of the overview.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Everything under a part's "show" is for the after pages (and, for part 1, for the brief of
checkpoint 2, which opens only once checkpoint 1 is accepted); ref.py computes from the givens.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261218
TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 500                       # a wrong field misses by more than GAP times that


# ------------------------------------------------------------------ helpers

def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(Fraction(w) - Fraction(r)) > GAP * TOLERANCE * (1 + abs(Fraction(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _T(A):
    return [list(r) for r in zip(*A)]


def _scaled(A, k):
    return [[k * v for v in row] for row in A]


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _inv3(M):
    """The inverse of a 3x3 matrix, in fractions: its rows are the cross products of the columns
    of M, two at a time, divided by the determinant."""
    c = _T(M)
    rows = [_cross(c[1], c[2]), _cross(c[2], c[0]), _cross(c[0], c[1])]
    det = sum(a * b for a, b in zip(c[0], rows[0]))
    return [[Fraction(v, det) for v in r] for r in rows], det


def _inv2(M):
    (a, b), (c, d) = M
    det = a * d - b * c
    return [[Fraction(d, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(a, det)]], det


def _diag(values):
    n = len(values)
    return [[values[i] if i == j else 0 for j in range(n)] for i in range(n)]


def _tex(v):
    """A fraction as the pages show it: a whole number as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    return [_texs(r) for r in v] if isinstance(v, (list, tuple)) else _tex(v)


def _br(v) -> str:
    """A number as a factor in a product: negative ones in brackets."""
    return f"({_tex(v)})" if v < 0 else str(_tex(v))


def _combo(coefficients, names) -> str:
    """LaTeX of c1 n1 + c2 n2 + ...: `3\\,u - v`; a coefficient 1 is left out, a zero term too."""
    out = ""
    for c, name in zip(coefficients, names):
        c = Fraction(c)
        if c == 0:
            continue
        size = "" if abs(c) == 1 else str(_tex(abs(c))) + r"\,"
        out += ((" - " if c < 0 else " + ") + size + name) if out else (("-" if c < 0 else "") + size + name)
    return out or "0"


def _whole(v) -> bool:
    return all(Fraction(x).denominator == 1 for x in _flat(v))


# ------------------------------------------------------------------ part 1: a luma-chroma colour space

EXAMPLE_LUMA = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]  # YCoCg, the worked example of checkpoint 1
WHOLE_S = [Fraction(2), Fraction(-1), Fraction(3)]
WHOLE_DEN = [3, 4, 2, 3, 3, 2, 4, 3]  # by run of three whole factors: each factor meets 3 four times, 2 and 4 twice
HALF_DEN = [2, 3, 2, 3, 2, 3]         # the denominator of the luma weights where s = 1/2


def _plan(index: int):
    """The factor s of a variant and the denominator of its luma weights. Every fifth variant has
    s = 1/2; the others take 2, -1 and 3 in turn."""
    run, place = divmod(index, 5)
    if place == 4:
        return Fraction(1, 2), HALF_DEN[run]
    k = 4 * run + place
    return WHOLE_S[k % 3], WHOLE_DEN[k // 3]


def _colour(rng, index: int, seen: set) -> dict:
    s, den = _plan(index)
    ones = [1, 1, 1]
    while True:
        p2, p3 = rng.integers(-2, 3, size=(2, 3)).tolist()
        # a chroma direction pulls between two hues: it has a positive and a negative entry
        if not (min(p2) < 0 < max(p2) and min(p3) < 0 < max(p3)):
            continue
        if sum(map(abs, p2 + p3)) > 8:  # small columns
            continue
        P = [[1, p2[i], p3[i]] for i in range(3)]
        n = _cross(p2, p3)
        det = sum(n)
        if abs(det) != den:
            continue
        T, _ = _inv3(P)
        luma = T[0]
        # brightness is a weighted mean of the channels: no negative weight, two channels at least
        if min(luma) < 0 or sum(1 for v in luma if v == 0) > 1 or luma == EXAMPLE_LUMA:
            continue
        if sum(1 for v in _flat(T) if v.denominator > 1) < 3:  # the division by the determinant shows
            continue

        # ---- checkpoint 1: the pixel x and its coordinates
        x = rng.integers(1, 13, size=3).tolist()
        c = _apply(T, x)
        # three different channels; whole coordinates, both chroma coordinates at work, of different sizes
        if len(set(x)) < 3 or not _whole(c) or 0 in c or abs(c[1]) == abs(c[2]) or max(map(abs, c)) > 12:
            continue
        Pt = _T(P)
        wrongs = [
            (P, _apply(P, x)),                                     # wa_p_instead_of_inverse: P for P^-1
            (_T(T), _apply(_T(T), x)),                             # wa_basis_as_rows: the basis vectors as the rows of P
            (Pt, _apply(Pt, x)),                                   # wa_dot_with_the_basis: P^T for P^-1
            (_scaled(T, det), [det * v for v in c]),               # wa_no_division: the inverse without 1 / det
        ]
        # each of them misses both fields: the matrix and the coordinates
        if not all(_apart(matrix, T) and _apart(vector, c) for matrix, vector in wrongs):
            continue
        c = [int(v) for v in c]

        # ---- checkpoint 2: the factor s and the pixel y
        y = rng.integers(1, 13, size=3).tolist()
        cy = _apply(T, y)
        D = _diag([1, s, s])
        A = _mul(_mul(P, D), T)
        out = _apply(A, y)
        # a pixel with colour in it, other than x; whole numbers before and after, nothing below zero
        if len(set(y)) < 3 or sorted(y) == sorted(x) or not _whole(cy) or not _whole(out):
            continue
        if min(out) < 0 or max(out) > 24 or len(set(out)) < 3 or 0 in cy[1:]:
            continue
        back, luma_only = _mul(_mul(T, D), P), _mul(_mul(P, _diag([s, 1, 1])), T)
        wrongs = [
            back,                    # wa_conjugation_reversed: P^-1 D P
            _mul(D, T),              # wa_not_converted_back: D P^-1, the result left in luma and chroma
            _mul(P, D),              # wa_not_converted_in: P D, the RGB numbers taken for coordinates
            _diag([s, s, s]),        # wa_everything_scaled: s times the pixel, brightness included
            luma_only,               # wa_luma_scaled: the factor on the grey coordinate, not on the chroma
            D,                       # wa_d_on_rgb: D applied straight to the RGB numbers
        ]
        # each of them misses both fields: the matrix and the pixel
        if not all(_apart(W, A) and _apart(_apply(W, y), out) for W in wrongs):
            continue
        if not _apart(_apply(back, ones), ones):  # the after page tests P^-1 D P on a grey pixel: it must fail there
            continue
        cy, out = [int(v) for v in cy], [int(v) for v in out]

        keys = [("colour basis", frozenset((tuple(p2), tuple(p3)))), ("colour luma", (tuple(luma), s)),
                ("colour x", tuple(sorted(x))), ("colour y", tuple(sorted(y)))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)

        chroma = [T[1], T[2]]
        names = ["r", "g", "b"]
        return {"P": P, "x": x, "s": [s.numerator, s.denominator], "y": y,
                "show": {
                    "p2": p2, "p3": p3, "T": _texs(T), "luma": _texs(luma),
                    "luma_formula": _combo(luma, names),
                    "chroma_formulas": [_combo(chroma[0], names), _combo(chroma[1], names)],
                    "c": c, "recipe": _combo(c, [r"p_1", r"p_2", r"p_3"]),
                    "Px": _apply(P, x), "dots": _apply(Pt, x),
                    # checkpoint 2
                    "s": _tex(s), "D": _texs(D), "PD": _texs(_mul(P, D)),
                    "A": _texs(A), "cy": cy, "dcy": _texs(_apply(D, cy)), "out": out,
                    "luma_y": cy[0], "blend": _combo([s, 1 - s], ["x", r"\ell\,p_1"]),
                    "reversed": _texs(back), "reversed_grey": _texs(_apply(back, ones)),
                    "s_negative": s < 0, "s_half": s == Fraction(1, 2),
                }}


# ------------------------------------------------------------------ part 2: two camera conventions

# the axes x, y, z of each convention, in the directions (right, up, forward) of the camera
FRAMES = {
    "cv": [[1, 0, 0], [0, -1, 0], [0, 0, 1]],    # OpenCV: x right, y down, z forward
    "gl": [[1, 0, 0], [0, 1, 0], [0, 0, -1]],    # OpenGL: x right, y up, z backward
    "ros": [[0, 0, 1], [-1, 0, 0], [0, 1, 0]],   # ROS: x forward, y left, z up
}
PAIRS = [("cv", "ros"), ("ros", "gl"), ("gl", "ros"), ("ros", "cv")]  # (src, dst), by index % 4
DENS = [3, 7, 9]                                                     # of the rotation, by index % 3
EXAMPLE_T = [1, 2, 5]                                                # the sizes of the page's example translation (2, 1, 5)


def _convert(src: str, dst: str):
    """S, with (coordinates in dst) = S (coordinates in src): entry (i, j) is axis i of dst dotted
    with axis j of src."""
    return [[sum(a * b for a, b in zip(FRAMES[dst][i], FRAMES[src][j])) for j in range(3)] for i in range(3)]


def _rotations() -> dict:
    """The rotations of space with rational entries over 3, 7 or 9 and no zero entry, from whole
    quaternions: {den: [N, ...]} with R = N / den."""
    found = {d: set() for d in DENS}
    for a, b, c, d in itertools.product(range(-3, 4), repeat=4):
        n = a * a + b * b + c * c + d * d
        if n == 0:
            continue
        N = [[a * a + b * b - c * c - d * d, 2 * (b * c - a * d), 2 * (b * d + a * c)],
             [2 * (b * c + a * d), a * a - b * b + c * c - d * d, 2 * (c * d - a * b)],
             [2 * (b * d - a * c), 2 * (c * d + a * b), a * a - b * b - c * c + d * d]]
        g = math.gcd(n, *(abs(v) for v in _flat(N)))
        den = n // g
        if den in found and 0 not in _flat(N):
            found[den].add(tuple(tuple(v // g for v in row) for row in N))
    return {d: sorted(found[d]) for d in DENS}


ROTATIONS = _rotations()


def _pose(rng, index: int, seen: set) -> dict:
    src, dst = PAIRS[index % 4]
    den = DENS[index % 3]
    S = _convert(src, dst)
    St = _T(S)
    while True:
        N = [list(r) for r in ROTATIONS[den][int(rng.integers(len(ROTATIONS[den])))]]
        if N == _T(N):  # a half turn: its matrix is symmetric, and its own inverse
            continue
        t = rng.integers(-9, 10, size=3).tolist()
        if 0 in t or len(set(map(abs, t))) < 3:  # three entries that can be told apart, whatever their signs
            continue
        if sorted(map(abs, t)) == EXAMPLE_T:
            continue
        N2, t2 = _mul(_mul(S, N), St), _apply(S, t)

        # wa_one_sided_left: S R, only the result of the motion is renamed (its translation S t is right)
        if not _apart(_mul(S, N), N2):
            continue
        # wa_one_sided_right: R S^-1, only the point that goes in is renamed; the translation stays t
        if not (_apart(_mul(N, St), N2) and _apart(t, t2)):
            continue
        # wa_s_inverted: S^-1 R S and S^-1 t, the conversion matrix built the wrong way round
        if not (_apart(_mul(_mul(St, N), S), N2) and _apart(_apply(St, t), t2)):
            continue
        # wa_same_s_both_sides: S R S, as if S were its own inverse (its translation S t is right)
        if not _apart(_mul(_mul(S, N), S), N2):
            continue
        # wa_translation_not_converted: S R S^-1 with the old t (covered by the rule above: t != S t)
        # wa_rotation_not_converted: the old R with S t
        if not _apart(N, N2):
            continue

        keys = [("pose R", tuple(map(tuple, N))), ("pose t", tuple(sorted(map(abs, t))))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)

        return {"src": src, "dst": dst, "N": N, "den": den, "t": t,
                "show": {
                    "S": S, "N2": N2, "t2": t2,
                    "trace": _tex(Fraction(N[0][0] + N[1][1] + N[2][2], den)),
                    "left_only": _texs([[Fraction(v, den) for v in row] for row in _mul(S, N)]),
                }}


# ------------------------------------------------------------------ part 3: a map in its own basis

KINDS = ["stretch", "shear", "swap"]  # by index % 3
OVERVIEW_BASIS = ((1, 1), (-2, 1))    # the example of the overview and of checkpoint 4
FACTORS = [-2, -1, 1, 2]
OWN = {  # the matrix of the map in its own basis: its columns are where u and v land, in (u, v) coordinates
    "stretch": [[[a, 0], [0, b]] for a in (-2, -1, 1, 2, 3) for b in (-2, -1, 1, 2, 3)
                if a != b and abs(a * b) != 1],  # two different factors, and not the mirror (1, -1)
    "shear": [[[1, k], [0, 1]] for k in FACTORS] + [[[1, 0], [k, 1]] for k in FACTORS],
    "swap": [[[0, k], [m, 0]] for k in FACTORS for m in FACTORS],
}


_CANDIDATES: dict = {}


def _own_candidates(kind: str) -> list:
    """Every (u, v, D, A) of a kind that a variant may have, in a fixed order."""
    if kind in _CANDIDATES:
        return _CANDIDATES[kind]
    out = _CANDIDATES[kind] = []
    for u in itertools.product(range(-4, 5), repeat=2):
        for v in itertools.product(range(-4, 5), repeat=2):
            det = u[0] * v[1] - u[1] * v[0]
            # the inverse of P has halves, thirds or quarters at worst
            if not 1 <= abs(det) <= 4 or {u, v} == set(OVERVIEW_BASIS):
                continue
            dot, uu, vv = u[0] * v[0] + u[1] * v[1], u[0] ** 2 + u[1] ** 2, v[0] ** 2 + v[1] ** 2
            # a slanted grid, not a turned one: u and v are neither at a right angle nor of one length;
            # and not a thin one: at least 25 degrees between its two directions
            if dot == 0 or uu == vv or det * det < 0.18 * uu * vv:
                continue
            # at most one zero entry, and not a smaller basis made longer (no factor shared by all four entries)
            if sum(1 for e in u + v if e == 0) > 1 or math.gcd(*u, *v) > 1:
                continue
            P = [[u[0], v[0]], [u[1], v[1]]]
            Pinv, _ = _inv2(P)
            for D in OWN[kind]:
                A = _mul(_mul(P, D), Pinv)
                # the usual matrix is whole, neither triangular nor symmetric, and small enough for the picture
                if not _whole(A) or A[0][1] == 0 or A[1][0] == 0 or A[0][1] == A[1][0]:
                    continue
                if max(abs(e) for e in _flat(A)) > 6 or max(abs(A[0][0]) + abs(A[0][1]), abs(A[1][0]) + abs(A[1][1])) > 8:
                    continue
                out.append((list(u), list(v), D, [[int(e) for e in row] for row in A]))
    return out


def _own(rng, index: int, seen: set) -> dict:
    kind = KINDS[index % 3]
    mode = "forward" if (index // 3) % 2 == 0 else "reversed"
    candidates = _own_candidates(kind)
    for pick in rng.permutation(len(candidates)):
        u, v, D, A = candidates[int(pick)]
        keys = [("own basis", frozenset((tuple(u), tuple(v)))), ("own A", tuple(_flat(A))),
                ("own D", (mode, tuple(_flat(D))))]
        if any(k in seen for k in keys):
            continue
        P = [[u[0], v[0]], [u[1], v[1]]]
        Pinv, _ = _inv2(P)
        Pt = _T(P)
        Ptinv, _ = _inv2(Pt)
        for _ in range(40):  # a point for this map
            c = rng.integers(-3, 4, size=2).tolist()
            x = _apply(P, c)
            Dc = _apply(D, c)
            land = _apply(P, Dc)
            # a point off the two grid directions and away from u and v, that moves, and stays on the picture
            if 0 in c or abs(c[0]) == abs(c[1]) or 0 in x or max(map(abs, x)) > 7 or max(map(abs, land)) > 12:
                continue
            if land == x or abs(Dc[0]) == abs(Dc[1]) or x in (u, v):
                continue
            if mode == "forward":  # the answer is D = P^-1 A P and D c = P^-1 A x
                right = (D, Dc)
                wrongs = [
                    # wa_conjugation_reversed: P A P^-1 and P A x
                    (_mul(_mul(P, A), Pinv), _apply(P, land), True, True),
                    # wa_one_sided: P^-1 A, the result renamed and the input not (the point is right)
                    (_mul(Pinv, A), Dc, True, False),
                    # wa_point_not_converted: A x, left in the usual coordinates (the matrix is right)
                    (D, land, False, True),
                    # wa_point_not_into_basis: D applied to the usual coordinates x (the matrix is right)
                    (D, _apply(D, x), False, True),
                    # wa_basis_as_rows: u and v as the rows of P
                    (_mul(_mul(Ptinv, A), Pt), _apply(Ptinv, land), True, True),
                    # wa_transpose_for_inverse: P^T A P and P^T A x
                    (_mul(_mul(Pt, A), P), _apply(Pt, land), True, True),
                ]
            else:  # the answer is A = P D P^-1 and P D c
                right = (A, land)
                wrongs = [
                    # wa_conjugation_reversed: P^-1 D P and P^-1 D c
                    (_mul(_mul(Pinv, D), P), _apply(Pinv, Dc), True, True),
                    # wa_one_sided: P D, which still takes (u, v) coordinates (the point is right)
                    (_mul(P, D), land, True, False),
                    # wa_point_not_converted: D c, left in (u, v) coordinates (the matrix is right)
                    (A, Dc, False, True),
                    # wa_point_not_into_basis: A applied to the (u, v) coordinates c (the matrix is right)
                    (A, _apply(A, c), False, True),
                    # wa_basis_as_rows: u and v as the rows of P
                    (_mul(_mul(Pt, D), Ptinv), _apply(Pt, Dc), True, True),
                    # wa_transpose_for_inverse: P D P^T (the point needs no inverse, and is right)
                    (_mul(_mul(P, D), Pt), land, True, False),
                ]
            # each of them misses every field it gets wrong
            if all((_apart(M, right[0]) or not m_wrong) and (_apart(w, right[1]) or not w_wrong)
                   for M, w, m_wrong, w_wrong in wrongs):
                break
        else:
            continue
        seen.update(keys)

        lands = [_combo([D[0][0], D[1][0]], ["u", "v"]), _combo([D[0][1], D[1][1]], ["u", "v"])]
        show = {"kind": kind, "P": P, "Pinv": _texs(Pinv), "D": D, "A": A, "c": c, "x": x,
                "Dc": Dc, "land": land, "Au": _apply(A, u), "Av": _apply(A, v), "lands": lands,
                "AP": _mul(A, P), "PD": _mul(P, D),
                "x_recipe": _combo(c, ["u", "v"]), "land_recipe": _combo(Dc, ["u", "v"]),
                "other_way": _texs(_mul(_mul(P, A), Pinv)) if mode == "forward" else _texs(_mul(_mul(Pinv, D), P))}
        if mode == "forward":
            return {"mode": mode, "u": u, "v": v, "A": A, "x": x, "show": show}
        return {"mode": mode, "u": u, "v": v, "D": D, "lands": lands, "c": c, "show": show}
    raise ValueError(f"no basis left for variant {index}")


# ------------------------------------------------------------------ drawing the thirty together

_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [{"colour": _colour(draw, i, seen), "pose": _pose(draw, i, seen), "own": _own(draw, i, seen)}
                for i in range(COUNT)]
    return _ALL[index]
