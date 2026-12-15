"""Variants of area-scale-and-inverse (F-011).

Four independent parts, one per checkpoint, each under its own key:

1. `warp` (checkpoint 1): a 2x2 matrix `A` and a triangle `P`, `Q`, `R` on squared paper: the
   learner gives det A and the signed area of the triangle A P, A Q, A R.
2. `chain` (checkpoint 2): a pipeline of four or five steps, listed in the order in which they act
   (`steps`): a turn, a zoom, a mirror, a shear, and a map given by its matrix. The learner gives
   the determinant of the product and the area of the image of a disc of radius `r`.
3. `affine` (checkpoint 3): a 2x3 affine map `G` = [A | t] with whole entries and a point `w`: the
   learner writes the 2x3 matrix of the inverse map and the point that G sends to `w`.
4. `open` (checkpoint 4): a 3x3 matrix `H` with whole entries and one entry written `k` (row `row`,
   column `col`, counted from 0), and the value `k0` that the entry has at the moment: the learner
   gives det H for k = k0, the k that makes H singular, and a vector that the singular H sends to 0.

What varies, besides every number:

- part 1, by index % 3, which of the two signs is negative: the determinant's, the triangle's, or
  both. Never neither, so that an answer with the signs dropped fails on every variant;
- part 2, by index % 3, which steps the chain has: turn, zoom, mirror, shear (four steps); zoom,
  mirror, shear and a matrix B (four); or all five. The order of the steps is drawn, and no two
  variants with the same steps have them in the same order. The mirror is a left-right flip, an
  up-down flip or the mirror in a tilted line, the shear runs along x or along y, and the zoom
  enlarges or shrinks;
- part 3, by index % 2, the direction: "forward" hands over the map from source to output and
  asks for the one the warp loop needs; "backward" hands over the loop's map from output to
  source and asks for the one that moves the labels. The numbers work the same way in both;
- part 4, by index % 9, the place of `k` (each of the nine places gets its share), and whether
  the singular value is whole (a third of the variants) or a fraction.

A part is redrawn until nothing is degenerate, the work stays small enough for pencil and paper,
and every wrong answer of its checkpoint misses the reference, by more than `GAP` times the
form's tolerance, in a field it gets wrong. The rule that rejects each one is written next to its
name below. In particular no determinant that a learner divides by, or scales an area with, is 0,
1 or -1, and no shift is zero.

The 30 variants are drawn together, in index order from one fixed seed, so that they differ in
substance (`seen`): no two share the matrix of part 1 up to the order and signs of its entries, or
its pair (determinant, triangle); the determinant of the chain (among the chains without a matrix
B, whose determinant is minus the square of the zoom, and among the others) or the area of its
ellipse; the matrix or the shift of part 3 up to the order and signs of the entries, or its point;
the matrix of part 4 up to the order and signs of its entries, its singular value, or its lost
vector. `rng` is not used.

This file reads neither ref.py nor wrong/: the variants do not move when a wrong answer is added
later. Everything under a part's "show" is for the after pages, which open only once the
checkpoint is accepted; ref.py computes from the givens.
"""

import math
from fractions import Fraction

import numpy as np

COUNT = 30
SEED = 20261214
TOLERANCE = Fraction(1, 10000)  # the form's: |typed - right| <= TOLERANCE (1 + |right|)
GAP = 500                       # a wrong field misses by more than GAP times that


# ------------------------------------------------------------------ helpers

def _apart(wrong, right) -> bool:
    """Whether some entry of `wrong` misses `right` by more than GAP times the form's tolerance."""
    return any(abs(Fraction(w) - Fraction(r)) > GAP * TOLERANCE * (1 + abs(Fraction(r)))
               for w, r in zip(_flat(wrong), _flat(right)))


def _flat(v):
    if isinstance(v, (list, tuple)):
        return [x for r in v for x in _flat(r)]
    return [v]


def _parallel(u, v) -> bool:
    """Whether two vectors of space have the same direction up to a factor (or one is zero)."""
    return not any(_cross(u, v))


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


def _sum(terms) -> str:
    """`3 - 2 + 5` from (3, -2, 5): a sum written out, with the signs of its terms."""
    out = ""
    for t in terms:
        size = str(_tex(abs(t)))
        out += ((" - " if t < 0 else " + ") + size) if out else (("-" if t < 0 else "") + size)
    return out


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _primitive(v):
    """A vector of fractions scaled to whole entries without a common factor, first nonzero one positive."""
    den = math.lcm(*(Fraction(x).denominator for x in v))
    w = [int(Fraction(x) * den) for x in v]
    g = math.gcd(*w)
    w = [x // g for x in w]
    lead = next(x for x in w if x)
    return [-x for x in w] if lead < 0 else w


# ------------------------------------------------------------------ part 1: a warp and a triangle

SIGNS = [(-1, 1), (1, -1), (-1, -1)]  # (sign of det A, sign of the triangle's area), by index % 3


def _warp(rng, index: int, seen: set) -> dict:
    sign_det, sign_tri = SIGNS[index % 3]
    while True:
        A = rng.integers(-5, 7, size=(2, 2)).tolist()
        (a, b), (c, d) = A
        # four entries that all count, of at least three different sizes
        if 0 in (a, b, c, d) or len({abs(a), abs(b), abs(c), abs(d)}) < 3:
            continue
        det = a * d - b * c
        # the determinant is not 0, 1 or -1, and has the sign of this variant's mode
        if not 2 <= abs(det) <= 20 or (det > 0) != (sign_det > 0):
            continue
        P, Q, R = rng.integers(-4, 7, size=(3, 2)).tolist()
        u, w = [Q[0] - P[0], Q[1] - P[1]], [R[0] - P[0], R[1] - P[1]]
        twice = u[0] * w[1] - u[1] * w[0]
        # a real triangle, not too small, with the orientation of this variant's mode
        if not 3 <= abs(twice) <= 15 or (twice > 0) != (sign_tri > 0):
            continue
        if [0, 0] in (P, Q, R):
            continue
        images = [[a * x + b * y, c * x + d * y] for x, y in (P, Q, R)]
        if max(abs(v) for q in images for v in q) > 40:  # the long way stays possible by hand
            continue
        tri = Fraction(twice, 2)
        area = tri * det
        if abs(area) > 120:
            continue

        # wa_areas_made_positive: |det A| and |area|. The mode makes one of the two signs negative
        # at least, so one of the two fields is wrong
        if not (_apart([abs(det)], [det]) or _apart([abs(area)], [area])):
            continue
        # wa_products_swapped: bc - ad, and the area that goes with it
        if not (_apart([-det], [det]) and _apart([-area], [area])):
            continue
        # wa_products_added: ad + bc
        if not (_apart([a * d + b * c], [det]) and _apart([tri * (a * d + b * c)], [area])):
            continue
        # wa_triangle_not_halved: the parallelogram on the two edges for the triangle
        if not _apart([2 * area], [area]):
            continue
        # wa_area_not_scaled: the triangle's own signed area given for its image's
        if not _apart([tri], [area]):
            continue

        keys = [("warp", tuple(sorted(map(abs, (a, b, c, d))))), ("warp pair", (det, twice))]
        if any(k in seen for k in keys):
            continue
        seen.update(keys)

        iu = [images[1][0] - images[0][0], images[1][1] - images[0][1]]
        iw = [images[2][0] - images[0][0], images[2][1] - images[0][1]]
        l21 = Fraction(c, a)
        sense = {True: "counter-clockwise", False: "clockwise"}
        return {"A": A, "P": P, "Q": Q, "R": R,
                "show": {
                    "det": det, "a1": [a, c], "a2": [b, d],
                    "det_work": rf"{_br(a)} \cdot {_br(d)} - {_br(b)} \cdot {_br(c)}",
                    "u": u, "w": w, "twice": twice, "tri": _tex(tri),
                    "twice_work": rf"{_br(u[0])} \cdot {_br(w[1])} - {_br(u[1])} \cdot {_br(w[0])}",
                    "area": _tex(area), "area_work": rf"{_br(det)} \cdot {_br(tri)}",
                    "images": images, "iu": iu, "iw": iw, "itwice": twice * det,
                    "itwice_work": rf"{_br(iu[0])} \cdot {_br(iw[1])} - {_br(iu[1])} \cdot {_br(iw[0])}",
                    "sense": sense[twice > 0], "image_sense": sense[twice * det > 0],
                    "swapped": -det,
                    # the pivots of A
                    "l21": _tex(l21), "l21_work": rf"{c} / {_br(a)}",
                    "u22": _tex(Fraction(det, a)), "u22_work": rf"{d} - {_br(l21)} \cdot {_br(b)}",
                    "U": _texs([[a, b], [0, Fraction(det, a)]]),
                    "pivot_product": rf"{_br(a)} \cdot {_br(Fraction(det, a))}",
                }}


# ------------------------------------------------------------------ part 2: a chain of steps

TURNS = [20, 25, 35, 40, 50, 55, 65, 70, 75, 80, 100, 110, 115, 125, 140, 160]  # degrees, none with a tidy matrix
LINES = [15, 20, 25, 35, 40, 50, 55, 65, 70, 75]                                # tilt of a mirror line, degrees
ZOOMS = [Fraction(2), Fraction(3), Fraction(4), Fraction(5), Fraction(5, 2), Fraction(3, 2), Fraction(4, 3),
         Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(2, 3), Fraction(3, 4), Fraction(5, 3), Fraction(5, 4)]
SHEARS = [Fraction(2), Fraction(3), Fraction(4), Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)]
STEPS = [("turn", "zoom", "mirror", "shear"), ("zoom", "mirror", "shear", "warp"),
         ("turn", "zoom", "mirror", "shear", "warp")]  # by index % 3
SYMBOL = {"turn": "R", "zoom": "Z", "mirror": "F", "shear": "S", "warp": "B"}
RADII = [2, 3, 4, 5, 6]


def _step(rng, kind: str) -> dict:
    """One step of the pipeline: what ref.py needs of it, its sentence on the page, and its determinant."""
    name = SYMBOL[kind]
    if kind == "turn":
        deg = int(rng.choice(TURNS))
        sense = str(rng.choice(["counter-clockwise", "clockwise"]))
        return {"kind": kind, "name": name, "deg": deg, "sense": sense, "det": Fraction(1),
                "text": rf"${name}$: a turn about the origin by ${deg}^\circ$, {sense}."}
    if kind == "zoom":
        c = ZOOMS[int(rng.integers(len(ZOOMS)))]
        return {"kind": kind, "name": name, "factor": [c.numerator, c.denominator], "det": c * c,
                "factor_tex": _tex(c), "shrinks": c < 1,
                "text": rf"${name}$: a zoom about the origin by the factor ${_tex(c)}$: every point $x$ goes to ${_tex(c)}\,x$."}
    if kind == "mirror":
        line = str(rng.choice(["left-right", "up-down", "tilted"]))
        step = {"kind": kind, "name": name, "line": line, "det": Fraction(-1)}
        if line == "left-right":
            step["text"] = rf"${name}$: a left-right flip, the mirror in the $y$ axis."
        elif line == "up-down":
            step["text"] = rf"${name}$: an up-down flip, the mirror in the $x$ axis."
        else:
            step["deg"] = int(rng.choice(LINES))
            step["text"] = (rf"${name}$: the mirror in the line through the origin that rises to the right "
                            rf"at ${step['deg']}^\circ$ to the $x$ axis.")
        return step
    if kind == "shear":
        k = SHEARS[int(rng.integers(len(SHEARS)))] * int(rng.choice([1, -1]))
        axis = str(rng.choice(["x", "y"]))
        slide = (" - " if k < 0 else " + ") + (str(_tex(abs(k))) + r"\,")
        goes = rf"(x{slide}y,\ y)" if axis == "x" else rf"(x,\ y{slide}x)"
        matrix = [[1, _tex(k)], [0, 1]] if axis == "x" else [[1, 0], [_tex(k), 1]]
        return {"kind": kind, "name": name, "axis": axis, "factor": [k.numerator, k.denominator], "det": Fraction(1),
                "factor_tex": _tex(k), "matrix": matrix,
                "text": rf"${name}$: a shear along the ${axis}$ axis with the factor ${_tex(k)}$: the point $(x, y)$ goes to ${goes}$."}
    while True:  # a map known only by its matrix
        B = rng.integers(-4, 6, size=(2, 2)).tolist()
        (a, b), (c, d) = B
        det = a * d - b * c
        if 0 in (a, b, c, d) or not 2 <= abs(det) <= 7:
            continue
        body = r" \\ ".join(" & ".join(map(str, r)) for r in B)
        return {"kind": kind, "name": name, "matrix": B, "det": Fraction(det),
                "det_work": rf"{_br(a)} \cdot {_br(d)} - {_br(b)} \cdot {_br(c)}",
                "text": rf"${name}$: the map with the matrix $B = \begin{{bmatrix}} {body} \end{{bmatrix}}$."}


def _chain(rng, index: int, seen: set) -> dict:
    kinds = STEPS[index % 3]
    while True:
        order = [kinds[i] for i in rng.permutation(len(kinds))]
        steps = [_step(rng, kind) for kind in order]
        r = int(rng.choice(RADII))
        by = {s["kind"]: s for s in steps}
        c = Fraction(*by["zoom"]["factor"])
        k = Fraction(*by["shear"]["factor"])
        det = math.prod(s["det"] for s in steps)
        # not 1 or -1 (a guess), and of a size and with a denominator that pencil and paper carry
        if abs(det) == 1 or abs(det.numerator) > 200 or det.denominator > 16:
            continue
        disc = abs(det) * r * r  # the area of the ellipse is this times pi
        if disc == r * r or disc == 1 or disc.numerator > 1000:
            continue

        total = sum(s["det"] for s in steps)
        # wa_zoom_counted_once: the zoom given the determinant c, not c^2
        if not (_apart([det / c], [det]) and _apart([abs(det / c) * r * r], [disc])):
            continue
        # wa_mirror_counted_as_plus_one: the sign of the determinant is lost (the area is right)
        if not _apart([-det], [det]):
            continue
        # wa_determinants_added: the sum of the steps' determinants for their product
        if not (_apart([total], [det]) and _apart([abs(total) * r * r], [disc])):
            continue
        # wa_shear_factor_as_scale: the shear given the determinant k, not 1
        if not (_apart([det * k], [det]) and _apart([abs(det * k) * r * r], [disc])):
            continue

        keys = [("chain order", (index % 3, tuple(order))), ("chain det", (index % 3 == 0, det)), ("chain disc", disc)]
        if any(key in seen for key in keys):
            continue
        seen.update(keys)

        product = r"\,".join(s["name"] for s in reversed(steps))
        shown = [{**s, "det": _tex(s["det"])} for s in steps]
        return {"steps": shown, "r": r, "product": product,
                "show": {
                    "det": _tex(det), "negative": det < 0, "size": _tex(abs(det)), "shrinks": abs(det) < 1,
                    "per_output": _tex(1 / abs(det)),
                    "det_names": r" \cdot ".join(rf"\det {s['name']}" for s in reversed(steps)),
                    "det_values": r" \cdot ".join(_br(s["det"]) for s in reversed(steps)),
                    "zoom": _tex(c), "zoom_det": _tex(c * c), "zoom_once": _tex(det / c),
                    "disc_before": r * r, "disc": _tex(disc),
                    "disc_tex": (rf"{_tex(disc)}\,\pi" if disc != 1 else r"\pi"),
                    "sum": _tex(total), "sum_work": _sum([s["det"] for s in reversed(steps)]),
                    "has_turn": "turn" in by, "has_warp": "warp" in by,
                }}


# ------------------------------------------------------------------ part 3: the inverse of an affine map

def _affine(rng, index: int, seen: set) -> dict:
    mode = "forward" if index % 2 == 0 else "backward"
    while True:
        A = rng.integers(-4, 6, size=(2, 2)).tolist()
        (a, b), (c, d) = A
        det = a * d - b * c
        # four entries that all count; the determinant is not 0, 1 or -1 and small enough to divide by
        if 0 in (a, b, c, d) or not 2 <= abs(det) <= 6:
            continue
        if abs(a) == abs(d):  # the swap of the diagonal shows (wa_diagonal_not_swapped needs a != d)
            continue
        if b == c:  # a symmetric block: the transposed formula [[d, -c], [-b, a]] / det would pass
            continue
        t = rng.integers(-9, 10, size=2).tolist()
        if 0 in t:  # a real shift, in both coordinates
            continue
        adj = [[d, -b], [-c, a]]
        Ainv = [[Fraction(v, det) for v in row] for row in adj]
        if all(v.denominator == 1 for v in _flat(Ainv)):  # the division by the determinant shows
            continue
        tinv = [-(Ainv[0][0] * t[0] + Ainv[0][1] * t[1]), -(Ainv[1][0] * t[0] + Ainv[1][1] * t[1])]
        if 0 in tinv or max(abs(v) for v in tinv) > 12:
            continue
        inverse = [Ainv[0] + [tinv[0]], Ainv[1] + [tinv[1]]]
        z = rng.integers(1, 13, size=2).tolist()  # the point asked for; w is where G sends it
        w = [a * z[0] + b * z[1] + t[0], c * z[0] + d * z[1] + t[1]]
        # both are pixels with positive coordinates, and not the same pixel
        if min(w) < 1 or max(w) > 30 or z == w or z[0] == z[1]:
            continue
        s = [w[0] - t[0], w[1] - t[1]]  # w with the shift taken off

        no_swap_inv = [[Fraction(a, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(d, det)]]
        signs_kept_inv = [[Fraction(d, det), Fraction(b, det)], [Fraction(c, det), Fraction(a, det)]]
        wrongs = [
            # wa_shift_only_negated: [A^-1 | -t]
            _affine_at(Ainv, [-t[0], -t[1]], w),
            # wa_no_division_by_determinant: the swapped and negated matrix without the 1 / det
            _affine_at(adj, _minus(adj, t), w),
            # wa_diagonal_not_swapped: [[a, -b], [-c, d]] / det
            _affine_at(no_swap_inv, _minus(no_swap_inv, t), w),
            # wa_off_diagonal_signs_kept: [[d, b], [c, a]] / det
            _affine_at(signs_kept_inv, _minus(signs_kept_inv, t), w),
            # wa_shift_sign_kept: [A^-1 | +A^-1 t]
            _affine_at(Ainv, [-tinv[0], -tinv[1]], w),
        ]
        # each of them misses both fields: the matrix and the point
        if not all(_apart(matrix, inverse) and _apart(point, z) for matrix, point in wrongs):
            continue

        keys = [("affine A", tuple(sorted(map(abs, (a, b, c, d))))), ("affine t", tuple(sorted(map(abs, t)))),
                ("affine z", tuple(z))]
        if any(key in seen for key in keys):
            continue
        seen.update(keys)

        no_swap = [[a, -b], [-c, d]]
        no_swap_product = [[a * a - b * c, a * b - b * d], [-c * a + d * c, -c * b + d * d]]
        back_wrong = [-tinv[0] - t[0], -tinv[1] - t[1]]  # where [A^-1 | -t] sends the point t
        return {"mode": mode, "G": [A[0] + [t[0]], A[1] + [t[1]]], "w": w,
                "show": {
                    "A": A, "t": t, "det": det, "det_work": rf"{_br(a)} \cdot {_br(d)} - {_br(b)} \cdot {_br(c)}",
                    "adj": adj, "Ainv": _texs(Ainv), "tinv": _texs(tinv), "Ainv_t": _texs([-tinv[0], -tinv[1]]),
                    "inverse": _texs(inverse), "minus_t": [-t[0], -t[1]], "back_wrong": _texs(back_wrong),
                    "no_swap": no_swap, "no_swap_product": no_swap_product,
                    "det_inverse": _tex(Fraction(1, det)),
                    "G3": [A[0] + [t[0]], A[1] + [t[1]], [0, 0, 1]],
                    "inverse3": _texs([inverse[0], inverse[1], [0, 0, 1]]),
                    "z": z, "s": s,
                    "eq1": _formula([a, b], ("x", "y")), "eq2": _formula([c, d], ("x", "y")),
                }}


def _affine_at(B, shift, w):
    """The 2x3 matrix [B | shift], and where that map sends the point w."""
    return [B[0] + [shift[0]], B[1] + [shift[1]]], [B[0][0] * w[0] + B[0][1] * w[1] + shift[0],
                                                   B[1][0] * w[0] + B[1][1] * w[1] + shift[1]]


def _minus(B, t):
    """-B t: the shift that goes with the block B when the two steps are undone in the right order."""
    return [-(B[0][0] * t[0] + B[0][1] * t[1]), -(B[1][0] * t[0] + B[1][1] * t[1])]


def _formula(coefficients, names) -> str:
    """`2x - 3y` from (2, -3) and ("x", "y")."""
    out = ""
    for c, name in zip(coefficients, names):
        if c == 0:
            continue
        size = _tex(abs(Fraction(c)))
        term = name if (size == 1 and name) else f"{size}{name}"
        out += ((" - " if c < 0 else " + ") + term) if out else (("-" if c < 0 else "") + term)
    return out or "0"


# ------------------------------------------------------------------ part 4: one entry open

PLACES = [(0, 0), (1, 2), (2, 1), (1, 1), (0, 2), (2, 0), (1, 0), (2, 2), (0, 1)]  # of k, by index % 9


def _triple(H):
    """Row 1 dotted with the cross product of rows 2 and 3."""
    return _dot(H[0], _cross(H[1], H[2]))


def _cross_slip(b, c):
    """The cross product with the classic slip: the middle entry without its minus sign."""
    return [b[1] * c[2] - b[2] * c[1], b[0] * c[2] - b[2] * c[0], b[0] * c[1] - b[1] * c[0]]


def _with(H, row, col, value):
    out = [[Fraction(v) for v in r] for r in H]
    out[row][col] = Fraction(value)
    return out


def _open(rng, index: int, seen: set) -> dict:
    row, col = PLACES[index % 9]
    whole = (index % 9 + index // 9) % 3 == 0  # the singular value is a whole number
    while True:
        H = rng.integers(-3, 5, size=(3, 3)).tolist()
        H[row][col] = 0
        if sum(v == 0 for v in _flat(H)) > 2:  # at most one zero besides the open place
            continue
        nxt, last = (row + 1) % 3, (row + 2) % 3
        lost = _cross(H[nxt], H[last])  # the cross product of the two rows without k
        alpha, beta = lost[col], int(_triple(_with(H, row, col, 0)))
        # det H = alpha k + beta: k counts (alpha != 0), and the singular value is small and not 0
        if alpha == 0 or abs(alpha) > 7 or beta == 0:
            continue
        ks = Fraction(-beta, alpha)
        if (ks.denominator == 1) != whole or ks.denominator > 5 or abs(ks) > 8:
            continue
        k0 = int(rng.integers(-6, 8))
        # the value of the moment: a whole number, not the singular one, not far from it, not 0
        if k0 == 0 or k0 == ks or abs(k0 - ks) > 4:
            continue
        H0, Hs = _with(H, row, col, k0), _with(H, row, col, ks)
        det0 = _triple(H0)
        assert det0 == alpha * (k0 - ks) and _triple(Hs) == 0
        if not 2 <= abs(det0) <= 40:
            continue
        # no two rows and no two columns of the singular matrix are parallel: any two rows give
        # the lost direction by their cross product, and the matrix flattens space onto a plane, no further
        cols = [list(c) for c in zip(*Hs)]
        if any(_parallel(Hs[i], Hs[j]) or _parallel(cols[i], cols[j]) for i, j in ((0, 1), (0, 2), (1, 2))):
            continue
        v = _primitive(lost)
        if max(map(abs, v)) > 20 or any(_dot(r, v) != 0 for r in Hs):
            continue

        # wa_cross_of_columns: the cross product of two columns, which the transpose sends to zero
        u = _cross(cols[0], cols[1])
        if _parallel(u, v):
            continue
        # wa_vector_from_the_estimate: the row of k with its value of the moment, crossed with the next row
        stale = _cross(H0[row], H0[nxt])
        if _parallel(stale, v):
            continue
        # wa_two_diagonals_only: the main diagonal's product minus the other diagonal's, as for 2x2
        diagonals = H0[0][0] * H0[1][1] * H0[2][2] - H0[0][2] * H0[1][1] * H0[2][0]
        if not _apart([diagonals], [det0]):
            continue
        # wa_middle_sign: every cross product with its middle entry unsigned. The determinant is
        # then another line in k (slip_alpha k + slip_beta), with another zero and another vector
        slip0 = _dot(_with(H, row, col, 0)[0], _cross_slip(*_with(H, row, col, 0)[1:]))
        slip1 = _dot(_with(H, row, col, 1)[0], _cross_slip(*_with(H, row, col, 1)[1:]))
        slip_alpha, slip_beta = slip1 - slip0, slip0
        if slip_alpha == 0:
            continue
        slip_k = -slip_beta / slip_alpha
        slip_H = _with(H, row, col, slip_k)
        slip_v = _cross_slip(slip_H[0], slip_H[1])
        if not (_apart([slip_alpha * k0 + slip_beta], [det0]) and _apart([slip_k], [ks])) or _parallel(slip_v, v):
            continue

        keys = [("open H", tuple(sorted(map(abs, _flat(H))))), ("open k", ks), ("open v", tuple(v))]
        if any(key in seen for key in keys):
            continue
        seen.update(keys)

        shown = [[int(x) for x in r] for r in H]
        shown[row][col] = "k"
        dot_work = " + ".join(rf"k \cdot {_br(lost[j])}" if j == col else rf"{_br(H[row][j])} \cdot {_br(lost[j])}"
                              for j in range(3))
        line = _formula([alpha, beta], ("k", ""))
        Hu = [_dot(r, u) for r in Hs]
        return {"H": shown, "row": row, "col": col, "k0": k0,
                "show": {
                    "ks": _tex(ks), "whole": whole, "det0": int(det0), "alpha": alpha, "beta": beta, "line": line,
                    "k_row": row + 1, "other_rows": [nxt + 1, last + 1],
                    "row_k": shown[row], "row_b": H[nxt], "row_c": H[last], "lost": lost, "v": v,
                    "lost_is_v": lost == v, "dot_work": dot_work,
                    "line_at_k0": rf"{_br(alpha)} \cdot {_br(k0)} {'-' if beta < 0 else '+'} {abs(beta)}",
                    "Hs": _texs(Hs), "H0": [[int(x) for x in r] for r in H0],
                    "gap": _tex(abs(k0 - ks)),
                    "u": _texs(u), "Hu": _texs(Hu),
                }}


# ------------------------------------------------------------------ drawing the thirty together

_ALL = None


def make(rng, index):
    global _ALL
    if _ALL is None:
        draw, seen = np.random.default_rng(SEED), set()
        _ALL = [{"warp": _warp(draw, i, seen), "chain": _chain(draw, i, seen),
                 "affine": _affine(draw, i, seen), "open": _open(draw, i, seen)} for i in range(COUNT)]
    return _ALL[index]
