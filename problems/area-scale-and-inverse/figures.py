"""Figures of area-scale-and-inverse (D-020).

One colour for one role on every page: blue is e_1 and the first column (or the first row) of a
matrix, orange e_2 and the second; a filled area is blue when its signed area is positive and red
when it is negative, as in the linear-map widget, which colours a flipped unit square red; purple
is a shape carried by a map (the letter F, a triangle on the brief, a disc) and what is derived
from the givens (a sheared row, the cross product n); teal is a shift; green is a point that a map
carries (z, w) and the row of k; gray marks guides, what was there before, and a mistake (dashed).
In the matrix figures a pivot is blue and `strong`, the entry elimination clears orange. Where a
shape may come out too thin to show its sign, a small letter F in a corner of the panel shows how
the picture reads: as it is (blue) or mirrored (red). Briefs draw the givens only: neither a
determinant, nor an inverse, nor the point a field asks for, nor the image triangle. Pictures with
y up are squared paper; the pixel pictures of checkpoint 3 are screens (y down).
"""
import math
from fractions import Fraction

from draw import Plane, Space, Widget, fit, matrix, row, tick_step

F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]  # a letter F inside the unit square: it shows a flip
SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]

# fixed example numbers, none of them a variant's (variants.py: part 1 has four nonzero whole entries
# of at least three different sizes, part 3 has |a| != |d|)
EXAMPLE = [[3, 1], [1, 2]]          # the worked example of checkpoint 1
SWAPPED = [[1, 3], [2, 1]]          # its columns in the other order
EX_TRIANGLE = [(1, 1), (5, 2), (2, 4)]
OVERVIEW = ([[1.5, 0.5], [0.25, 1.25]], [[0.3, 1.1], [1.1, 0.3]], [[1.2, 0.6], [0.6, 0.3]])
PULL = ([[1.428, -0.252], [0.252, 1.428]], [1.55, 0.2])  # the example warp of checkpoint 3: enlarges, turns a little
SHIFT_EX = ([[1, -1], [1, 1]], [3, 1])           # the example [A | t] of checkpoint 3
BOX = ((1.2, 1.4, 2.2), (3, 0.4, 0), (0.8, 2.6, 0))  # a, b, c of checkpoint 4's slanted box

WORDS = {
    "en": {"grows": "areas × 1.75", "mirrored": "areas × 1.12, mirrored", "flat": "pressed onto a line",
           "unit": "the unit square: +1", "columns": "columns (3, 1), (1, 2): +5",
           "swapped": "columns swapped: −5", "xyz": "$X, Y, Z$: counter-clockwise, +", "xzy": "$X, Z, Y$: clockwise, −",
           "your_triangle": "your triangle", "your_columns": "the columns of $A$",
           "step": "{n}. ${name}$", "after_step": "after ${name}$: det {det}",
           "disc": "disc: {r}²π = {area}π", "ellipse": "ellipse: {area}π",
           "push": "pushed forward: holes", "pull": "pulled back: one point each",
           "before_area": "signed area {v}", "after_area": "signed area {v}",
           "forward": "${g}$: first $A$, then $+t$", "back": "${q}$: first $-t$, then $A^{{-1}}$",
           "source": "the source", "output": "the output"},
    "vi": {"grows": "diện tích × 1,75", "mirrored": "diện tích × 1,12, bị lật", "flat": "bị ép thành một đường thẳng",
           "unit": "ô vuông đơn vị: +1", "columns": "các cột (3, 1), (1, 2): +5",
           "swapped": "đổi chỗ hai cột: −5", "xyz": "$X, Y, Z$: ngược chiều kim đồng hồ, +",
           "xzy": "$X, Z, Y$: theo chiều kim đồng hồ, −",
           "your_triangle": "tam giác của bạn", "your_columns": "các cột của $A$",
           "step": "{n}. ${name}$", "after_step": "sau ${name}$: det {det}",
           "disc": "hình tròn: {r}²π = {area}π", "ellipse": "elip: {area}π",
           "push": "đẩy đi: có lỗ hổng", "pull": "kéo về: mỗi pixel một điểm",
           "before_area": "diện tích có dấu {v}", "after_area": "diện tích có dấu {v}",
           "forward": "${g}$: trước $A$, rồi $+t$", "back": "${q}$: trước $-t$, rồi $A^{{-1}}$",
           "source": "ảnh nguồn", "output": "ảnh ra"},
}


# ---- helpers

def _apply(M, v):
    out = [sum(m * t for m, t in zip(r, v)) for r in M]
    if len(M[0]) == len(v) + 1:  # [A | t]
        out = [o + r[-1] for o, r in zip(out, M)]
    return out


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def _inv2(M):
    d = _det2(M)
    return [[M[1][1] / d, -M[0][1] / d], [-M[1][0] / d, M[0][0] / d]]


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _sign_colour(v):
    return "blue" if v > 0 else "red"


def _num(v) -> str:
    """A number for a label: whole, or a fraction a/b; a minus sign that reads as one."""
    v = Fraction(v).limit_denominator(1000)
    s = str(v.numerator) if v.denominator == 1 else f"{abs(v.numerator)}/{v.denominator}"
    if v.denominator != 1 and v < 0:
        s = "-" + s
    return s.replace("-", "−")


def _signed(v) -> str:
    return ("+" if v > 0 else "") + _num(v)


def _angle(v):
    return math.degrees(math.atan2(v[1], v[0]))


def _turn_between(f, u, v, radius, colour="gray"):
    """A curved arrow at the origin from the direction of u to that of v, the short way round: it
    runs counter-clockwise exactly when u x v > 0 (y up)."""
    a, b = _angle(u), _angle(v)
    d = (b - a + 180) % 360 - 180
    f.turn_arrow((0, 0), radius, a + 0.12 * d, a + 0.88 * d, colour, width=1.5)
    return f.arc_segments((0, 0), radius, a, a + d)


def _corners_label(f, pts, names, colour, edges):
    """Names at the corners of a shape, each outside it and clear of its edges."""
    for q, name in zip(pts, names):
        f.point(q, color=colour, r=3.2)
        f.label(q, name, colour, **f.place(q, name, edges, inside=[pts]))


def _sized(points, room, high=40.0, low=0.5, clear=20, pad=22, numbers=True):
    """A plane of squared paper framed to the points, with its grid, axes and numbers."""
    x, y, s = fit(points, room=room, high=high, low=low, clear=clear)
    step = tick_step(s)
    x = (math.floor(x[0] / step) * step, math.ceil(x[1] / step) * step)
    y = (math.floor(y[0] / step) * step, math.ceil(y[1] / step) * step)
    f = Plane(x, y, scale=s, pad=pad)
    f.grid(step if s < 14 else 1).axes()
    if numbers:
        f.numbers(step)
    return f


def _at_least(x, y, s, width, height):
    """A frame widened (about its middle) to at least `width` by `height` pixels at the scale s."""
    def grow(r, px):
        need = px / s - (r[1] - r[0])
        return (r[0] - need / 2, r[1] + need / 2) if need > 0 else r
    return grow(x, width), grow(y, height)


def _badge(f, det):
    """A small letter F (22 px) on a white card in a top corner of the plane, away from the y axis:
    as it is when det > 0, mirrored left to right when det < 0, in the sign's colour. The plane must
    have room for it at the top (`_badge_room`)."""
    s, size = f.s, 22 / f.s
    left = abs(f.x0) > abs(f.x1)  # the corner further from the y axis
    x0 = f.x0 + 4 / s if left else f.x1 - size - 8 / s
    top = f.y1 - 3 / s
    f.polygon([(x0, top), (x0 + size + 4 / s, top), (x0 + size + 4 / s, top - size - 4 / s), (x0, top - size - 4 / s)],
              "#ffffff", opacity=1, stroke=False)
    glyph = [(x0 + 2 / s + size * ((1 - q[0]) if det < 0 else q[0]), top - 2 / s - size * (1 - q[1])) for q in F_SHAPE]
    f.polygon(glyph, _sign_colour(det), opacity=0.35, width=1.2)


def _badge_room(y, s):
    return (y[0], y[1] + 30 / s)


def _square_image(f, M, names=("", ""), turn=True):
    """The unit square's image under M, filled by the sign of det M, its two columns, and a curved
    arrow from the first column to the second."""
    a1, a2 = [M[0][0], M[1][0]], [M[0][1], M[1][1]]
    corner = [a1[0] + a2[0], a1[1] + a2[1]]
    det = _det2(M)
    f.polygon([(0, 0), a1, corner, a2], _sign_colour(det), opacity=0.18, stroke=False)
    f.vector(a1, "blue", width=2.4).vector(a2, "orange", width=2.4)
    avoid = [((0, 0), a1), ((0, 0), a2), (a1, corner), (a2, corner)]
    if turn:
        r = 0.4 * min(math.hypot(*a1), math.hypot(*a2))
        avoid += _turn_between(f, a1, a2, r)
    for v, colour, name in ((a1, "blue", names[0]), (a2, "orange", names[1])):
        if name:
            f.label(v, name, colour, **f.place(v, name, avoid))
    return avoid


# ---- the overview

def what_det_tells(p, lang="en"):
    """Three maps on the letter F: one that enlarges, one that mirrors, one that presses the plane flat."""
    w = WORDS[lang]
    panels = []
    for k, M in enumerate(OVERVIEW):
        f = Plane(x=(-0.6, 2.2), y=(-0.6, 2.2), scale=50, pad=10)
        if k < 2:
            f.grid_image(M, opacity=0.25)
        else:
            f.grid()
            f.line((0, 0), (M[0][0], M[1][0]), "purple", width=1.2, dashed=True)
        f.axes()
        f.polygon(F_SHAPE, "gray", opacity=0, width=1.2, dashed=True)
        if k < 2:
            a1, a2 = [M[0][0], M[1][0]], [M[0][1], M[1][1]]
            f.polygon([(0, 0), a1, [a1[0] + a2[0], a1[1] + a2[1]], a2], _sign_colour(_det2(M)), opacity=0.16,
                      stroke=False)
        f.polygon([_apply(M, q) for q in F_SHAPE], "purple", opacity=0.22)
        f.vector([M[0][0], M[1][0]], "blue", width=2.4).vector([M[0][1], M[1][1]], "orange", width=2.4)
        panels.append(f)
    return row(*panels, captions=[w["grows"], w["mirrored"], w["flat"]], gap=24)


# ---- checkpoint 1: a warp and a triangle

def square_to_parallelogram(p, lang="en"):
    """The unit square, and the parallelogram on the example's columns in both orders: the same
    shape, with + when the turn from the first column to the second is counter-clockwise."""
    w = WORDS[lang]
    unit = Plane(x=(-0.8, 2.6), y=(-0.8, 3.8), scale=36, pad=14)
    unit.grid().axes()
    _square_image(unit, [[1, 0], [0, 1]], ("e_1", "e_2"), turn=False)
    panels = [unit]
    for M in (EXAMPLE, SWAPPED):
        f = Plane(x=(-0.8, 4.8), y=(-0.8, 3.8), scale=36, pad=14)
        f.grid().axes()
        _square_image(f, M, ("a_1", "a_2"))
        det = _det2(M)
        f.label((2, 1.5), _signed(det), _sign_colour(det))
        panels.append(f)
    return row(*panels, captions=[w["unit"], w["columns"], w["swapped"]], gap=26)


def every_cell(p):
    """A disc on squared paper with the cells inside it, and the same after the example matrix: every
    cell becomes a copy of the parallelogram."""
    c, r = (2.5, 2.4), 2.15
    circle = [(c[0] + r * math.cos(2 * math.pi * k / 72), c[1] + r * math.sin(2 * math.pi * k / 72)) for k in range(72)]
    cells = [(i, j) for i in range(0, 5) for j in range(0, 5)
             if all(math.hypot(i + a - c[0], j + b - c[1]) <= r for a in (0, 1) for b in (0, 1))]
    left = Plane(x=(-0.5, 5), y=(-0.5, 5), scale=30, pad=16)
    left.grid().axes()
    for i, j in cells:
        left.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], "blue", opacity=0.22, width=1)
    left.polygon(circle, "purple", opacity=0.1)
    image = [_apply(EXAMPLE, q) for q in circle]
    x, y, s = fit(image + [(0, 0)], room=330, high=30, low=10, margin=0.5)
    right = Plane(x, y, scale=s, pad=16)
    right.grid_image(EXAMPLE, opacity=0.3).axes()
    for i, j in cells:
        right.polygon([_apply(EXAMPLE, q) for q in [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]], "blue",
                      opacity=0.22, width=1)
    right.polygon(image, "purple", opacity=0.1)
    return row(left, right, between="→", gap=44)


def signed_triangle(p, lang="en"):
    """The example triangle in both orders of its corners: + counter-clockwise, − clockwise."""
    w = WORDS[lang]
    X, Y, Z = EX_TRIANGLE
    panels = []
    for pts, names, sign in (([X, Y, Z], ("X", "Y", "Z"), 1), ([X, Z, Y], ("X", "Z", "Y"), -1)):
        f = Plane(x=(-0.5, 6), y=(-0.5, 5), scale=30, pad=14)
        f.grid().axes()
        colour = _sign_colour(sign)
        _corners_label(f, pts, names, "ink", f.cycle(pts, colour, stroke=colour))
        panels.append(f)
    return row(*panels, captions=[w["xyz"], w["xzy"]], gap=36)


def your_triangle(p, lang="en"):
    """The givens: the triangle P, Q, R with the order of its corners, and the two columns of A. No
    parallelogram, no sign, no image triangle: the fields ask for them."""
    w, W = WORDS[lang], p["warp"]
    pts = [tuple(W["P"]), tuple(W["Q"]), tuple(W["R"])]
    left = _sized(pts + [(0, 0)], room=220, high=30, clear=22)
    _corners_label(left, pts, ("P", "Q", "R"), "ink", left.cycle(pts, "purple", opacity=0.14, stroke="purple"))
    a1, a2 = W["show"]["a1"], W["show"]["a2"]
    right = _sized([(0, 0), a1, a2], room=200, high=30, clear=22)
    right.vector(a1, "blue", width=2.4).vector(a2, "orange", width=2.4)
    arrows = [((0, 0), a1), ((0, 0), a2)]
    right.label(a1, "a_1", "blue", **right.place(a1, "a_1", arrows))
    right.label(a2, "a_2", "orange", **right.place(a2, "a_2", arrows))
    return row(left, right, captions=[w["your_triangle"], w["your_columns"]], gap=40)


def your_parallelogram(p):
    """The unit square's image under the variant's A: the parallelogram on its columns, red when det A < 0."""
    W = p["warp"]
    a1, a2 = W["show"]["a1"], W["show"]["a2"]
    corner = [a1[0] + a2[0], a1[1] + a2[1]]
    f = _sized([(0, 0), (1, 1), a1, a2, corner], room=300, high=30, clear=22)
    _square_image(f, W["A"], ("a_1", "a_2"))
    f.polygon(SQUARE, "gray", opacity=0, width=1.2, dashed=True)
    return f


def triangle_before_after(p, lang="en"):
    """The triangle P, Q, R and its image, each filled by the sign of its area, with arrows in the
    order of the corners. Each panel is framed to its own triangle."""
    w, W = WORDS[lang], p["warp"]
    pts = [tuple(W["P"]), tuple(W["Q"]), tuple(W["R"])]
    imgs = [tuple(q) for q in W["show"]["images"]]
    tri = Fraction(W["show"]["twice"], 2)
    area = tri * W["show"]["det"]
    left = _sized(pts + [(0, 0)], room=200, high=30, clear=22)
    c = _sign_colour(tri)
    _corners_label(left, pts, ("P", "Q", "R"), "ink", left.cycle(pts, c, stroke=c))
    right = _sized(imgs, room=280, high=30, clear=26)
    c = _sign_colour(area)
    _corners_label(right, imgs, ("AP", "AQ", "AR"), "ink", right.cycle(imgs, c, stroke=c))
    return row(left, right, between="→", gap=44,
               captions=[w["before_area"].format(v=_num(tri)), w["after_area"].format(v=_num(area))])


def drag_your_warp(p, lang="en"):
    """The variant's A as a map to hold, with its determinant read out: drag the columns and watch
    the unit square turn red when the map flips the plane."""
    A = p["warp"]["A"]
    a1, a2 = [A[0][0], A[1][0]], [A[0][1], A[1][1]]
    corner = [a1[0] + a2[0], a1[1] + a2[1]]
    reach = max(6, max(abs(t) for t in a1 + a2 + corner) + 1)
    f = Plane(x=(-reach, reach), y=(-reach, reach), scale=170 / reach, pad=2)
    f.grid().grid_image(A).axes()
    f.polygon([(0, 0), a1, corner, a2], _sign_colour(_det2(A)), opacity=0.13, stroke=False)
    f.polygon([_apply(A, q) for q in F_SHAPE], "purple", opacity=0.18)
    f.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    return Widget("linear-map", {"matrix": A, "range": reach, "snap": 1, "shape": F_SHAPE,
                                 "names": ["a_1", "a_2"], "readout": ["matrix", "det"]}, f, lang)


def pivots(p):
    """Elimination on A: the pivot a and the entry it clears, then U with its two pivots."""
    (a, b), (c, d) = p["warp"]["A"]
    U = [[a, b], [0, Fraction(a * d - b * c, a)]]
    left = matrix(p["warp"]["A"], fills={(0, 0): "blue", (1, 0): "orange"}, strong={(0, 0)}, label="A =")
    right = matrix(U, fills={(0, 0): "blue", (1, 1): "blue"}, strong={(0, 0), (1, 1)}, dim={(1, 0)}, label="U =")
    return row(left, right, between="→", gap=40)


def rows_shear(p):
    """The parallelogram on the two rows of A, and the one on row 1 and row 2 minus l21 times row 1:
    the same base and the same height."""
    (a, b), (c, d) = p["warp"]["A"]
    l = Fraction(c, a)
    r1, r2 = (a, b), (c, d)
    r2s = (0, float(Fraction(d) - l * b))
    det = a * d - b * c
    pts = [(0, 0), r1, r2, r2s, (r1[0] + r2[0], r1[1] + r2[1]), (r1[0] + r2s[0], r1[1] + r2s[1])]
    f = _sized(pts, room=300, high=30, clear=26)
    f.polygon([(0, 0), r1, pts[4], r2], "gray", opacity=0.08, width=1.2, dashed=True)
    f.polygon([(0, 0), r1, pts[5], r2s], _sign_colour(det), opacity=0.18, stroke=False)
    f.segment(r2, r2s, "purple", width=1.2, dashed=True)
    f.segment(pts[4], pts[5], "purple", width=1.2, dashed=True)
    f.vector(r1, "blue", width=2.4).vector(r2, "orange", width=2.4).vector(r2s, "purple", width=2.4)
    avoid = [((0, 0), r1), ((0, 0), r2), ((0, 0), r2s), (r2, r2s), (pts[4], pts[5]), (r1, pts[4]), (r1, pts[5])]
    for v, colour, name in ((r1, "blue", "r_1"), (r2, "orange", "r_2"), (r2s, "purple", "r_2'")):
        f.label(v, name, colour, **f.place(v, name, avoid, dist=15))
    return f


# ---- checkpoint 2: a chain of steps

def _rot(deg):
    t = math.radians(deg)
    return [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]


def _step_matrix(s):
    """The matrix of one step of the pipeline, on squared paper (y up), and its determinant."""
    k = s["kind"]
    if k == "turn":
        return _rot(s["deg"] if s["sense"] == "counter-clockwise" else -s["deg"]), Fraction(1)
    if k == "zoom":
        c = Fraction(*s["factor"])
        return [[float(c), 0], [0, float(c)]], c * c
    if k == "mirror":
        if s["line"] == "left-right":
            return [[-1, 0], [0, 1]], Fraction(-1)
        if s["line"] == "up-down":
            return [[1, 0], [0, -1]], Fraction(-1)
        t = math.radians(2 * s["deg"])
        return [[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]], Fraction(-1)
    if k == "shear":
        c = float(Fraction(*s["factor"]))
        return ([[1, c], [0, 1]] if s["axis"] == "x" else [[1, 0], [c, 1]]), Fraction(1)
    B = s["matrix"]
    return [[float(v) for v in r] for r in B], Fraction(_det2(B))


def _step_panel(M, room, guide=None, turn=None):
    """One step on its own: the letter F before (dashed) and after M, framed to hold both."""
    after = [_apply(M, q) for q in F_SHAPE]
    corners = [_apply(M, q) for q in SQUARE]
    ring = [(1.45 * math.cos(k * math.pi / 4), 1.45 * math.sin(k * math.pi / 4)) for k in range(8)] if turn else []
    x, y, s = fit(F_SHAPE + after + corners + ring + [(0, 0), (1, 1)], room=room, high=60, low=0.5, margin=0.4)
    f = Plane(x, y, scale=s, pad=8)
    f.grid(tick_step(s) if s < 14 else 1).axes(names=("", ""))
    if guide:
        f.line((0, 0), guide, "gray", width=1.4, dashed=True)
    f.polygon(F_SHAPE, "gray", opacity=0, width=1.1, dashed=True)
    f.polygon(after, "purple", opacity=0.22)
    if turn is not None:
        f.turn_arrow((0, 0), 1.3, 20, 20 + turn, "gray", width=1.6)
    return f


def pipeline(p, lang="en"):
    """Each step of the pipeline on its own, in the order in which they act: what it does to the letter F."""
    w, steps = WORDS[lang], p["chain"]["steps"]
    room = 124 if len(steps) == 5 else 150
    panels, captions = [], []
    for n, s in enumerate(steps, 1):
        M, _ = _step_matrix(s)
        guide = None
        if s["kind"] == "mirror":
            guide = {"left-right": (0, 1), "up-down": (1, 0)}.get(s["line"]) or (math.cos(math.radians(s["deg"])),
                                                                                   math.sin(math.radians(s["deg"])))
        turn = None
        if s["kind"] == "turn":
            turn = s["deg"] if s["sense"] == "counter-clockwise" else -s["deg"]
        panels.append(_step_panel(M, room, guide=guide, turn=turn))
        captions.append(w["step"].format(n=n, name=s["name"]))
    return row(*panels, captions=captions, between="→", gap=26)


def _running(p):
    """The matrix and the determinant of the pipeline after each step."""
    M, det, out = [[1, 0], [0, 1]], Fraction(1), []
    for s in p["chain"]["steps"]:
        S, d = _step_matrix(s)
        M, det = _mul(S, M), det * d
        out.append((s, M, det))
    return out


def _running_panel(M, det, room, width):
    """What the steps so far have made of the unit square (filled by the sign of the determinant so
    far) and of the letter F, framed to that image alone, with the reading letter F in a corner."""
    pts = [_apply(M, q) for q in SQUARE] + [_apply(M, q) for q in F_SHAPE]
    x, y, s = fit(pts, room=room, high=60, low=0.5, margin=0.25)
    x, y = _at_least(x, y, s, width, 50)
    f = Plane(x, _badge_room(y, s), scale=s, pad=8)
    f.grid(tick_step(s)).axes(names=("", ""))
    f.polygon(pts[:4], _sign_colour(det), opacity=0.2, width=1.1)
    f.polygon(pts[4:], "purple", opacity=0.3, width=1)
    _badge(f, det)
    return f


def pipeline_running(p, lang="en"):
    """The pipeline step by step: each panel what all the steps so far have made of the unit square
    and the letter F, and how the picture reads."""
    w = WORDS[lang]
    run = _running(p)
    room, width = (118, 124) if len(run) == 5 else (140, 150)
    panels = [_running_panel(M, float(det), room, width) for _, M, det in run]
    captions = [w["after_step"].format(name=s["name"], det=_num(det)) for s, _, det in run]
    return row(*panels, captions=captions, between="→", gap=24)


def disc_to_ellipse(p, lang="en"):
    """The disc of radius r with a letter F in it, and the ellipse the pipeline makes of both, with
    the disc dashed beside it at the ellipse's scale; a letter F in a corner of each panel shows how
    the picture reads."""
    w, C = WORDS[lang], p["chain"]
    r = C["r"]
    _, M, det = _running(p)[-1]
    circle = [(r * math.cos(2 * math.pi * k / 96), r * math.sin(2 * math.pi * k / 96)) for k in range(96)]
    letter = [(r * 1.1 * (q[0] - 0.5), r * 1.1 * (q[1] - 0.5)) for q in F_SHAPE]
    image = [_apply(M, q) for q in circle]
    panels = []
    for shape, inner, d, room, before in ((circle, letter, 1, 170, False),
                                          (image, [_apply(M, q) for q in letter], float(det), 320, True)):
        x, y, s = fit(shape + (circle if before else []), room=room, high=26, low=0.5, margin=1)
        x, y = _at_least(x, y, s, 110, 60)
        f = Plane(x, _badge_room(y, s), scale=s, pad=14)
        f.grid(tick_step(s)).axes()
        if before:
            f.polygon(circle, "gray", opacity=0, width=1.2, dashed=True)
        f.polygon(shape, _sign_colour(d), opacity=0.14, width=1.4)
        f.polygon(inner, "purple", opacity=0.3, width=1)
        _badge(f, d)
        panels.append(f)
    area = abs(det) * r * r
    shown = _num(area) if area.denominator == 1 else f"({_num(area)})"
    return row(*panels, between="→", gap=44,
               captions=[w["disc"].format(r=r, area=r * r), w["ellipse"].format(area=shown)])


# ---- checkpoint 3: the way back

def push_or_pull(p, lang="en"):
    """An example warp that enlarges a little. Left: the pixels of the source pushed forward onto the
    output; the output pixels that got none stay white. Right: every output pixel pulled back into the
    source, where it lands between the source's pixels."""
    w = WORDS[lang]
    A, t = PULL
    G = [A[0] + [t[0]], A[1] + [t[1]]]
    n_src, n_out = 5, 9
    landed = [_apply(G, (i + 0.5, j + 0.5)) for i in range(n_src) for j in range(n_src)]
    left = Plane(x=(0, n_out), y=(0, n_out), y_down=True, scale=24, pad=12)
    hit = {(math.floor(x), math.floor(y)) for x, y in landed}
    for i, j in sorted(hit):
        left.polygon([(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)], "blue", opacity=0.18, stroke=False)
    left.grid()
    left.polygon([_apply(G, q) for q in [(0, 0), (n_src, 0), (n_src, n_src), (0, n_src)]], "purple", opacity=0,
                 width=1.2, dashed=True)
    for q in landed:
        left.point(q, color="blue", r=2.6)

    Ai = _inv2(A)
    back = []
    for i in range(n_out):
        for j in range(n_out):
            q = (i + 0.5 - t[0], j + 0.5 - t[1])
            z = (Ai[0][0] * q[0] + Ai[0][1] * q[1], Ai[1][0] * q[0] + Ai[1][1] * q[1])
            if 0 <= z[0] <= n_src and 0 <= z[1] <= n_src:
                back.append(z)
    right = Plane(x=(0, n_src), y=(0, n_src), y_down=True, scale=24 * n_out / n_src, pad=12)
    right.grid()
    for i in range(n_src):
        for j in range(n_src):
            right.point((i + 0.5, j + 0.5), color="light", r=2.2)
    for z in back:
        right.point(z, color="green", r=2.8)
    return row(left, right, captions=[w["push"], w["pull"]], gap=40)


def block_then_shift(p):
    """The example [A | t] on the letter F: the block A acts first (light), then the shift t moves the
    result (purple)."""
    A, t = SHIFT_EX
    big = [[1.6 * q[0], 1.6 * q[1]] for q in F_SHAPE]  # the letter on 1.6 units, so the steps show
    mid = [_apply(A, q) for q in big]
    end = [[q[0] + t[0], q[1] + t[1]] for q in mid]
    f = Plane(x=(-2.5, 5), y=(-0.5, 4.5), scale=34, pad=14)
    f.grid().axes()
    f.polygon(big, "gray", opacity=0, width=1.2, dashed=True)
    f.polygon(mid, "purple", opacity=0.08, width=1.2, dashed=True)
    f.polygon(end, "purple", opacity=0.22)
    tip = mid[2]
    head = (tip[0] + t[0], tip[1] + t[1])
    f.arrow(tip, head, "teal", width=2.2)
    at = ((tip[0] + head[0]) / 2, (tip[1] + head[1]) / 2)
    f.label(at, "t", "teal", **f.place(at, "t", [(tip, head)] + list(zip(end, end[1:])) + list(zip(mid, mid[1:]))))
    return f


SIDE = 16  # the square of pixels that `your_warp` carries through the given map


def your_warp(p, lang="en"):
    """The givens of checkpoint 3 on screens (y down): a square of SIDE pixels where the given map
    starts, with its two edges from the origin in blue and orange; its image under G, a parallelogram
    whose edges from G(0) = t are SIDE times the columns of A; and the given point w. No lattice and no
    letter (z is whole and could be read off them), neither z nor the inverse."""
    w, F = WORDS[lang], p["affine"]
    G, wp = F["G"], F["w"]
    sq = [(0, 0), (SIDE, 0), (SIDE, SIDE), (0, SIDE)]
    image = [_apply(G, q) for q in sq]
    xs, ys = [q[0] for q in image] + [wp[0], 0], [q[1] for q in image] + [wp[1], 0]
    ext = max(max(xs) - min(xs), max(ys) - min(ys))
    s = min(12.0, 330 / (ext + 2))
    step = tick_step(s)
    sides = []
    for pts in (sq, image + [tuple(wp), (0, 0)]):
        x, y, _ = fit(pts, room=1, margin=1)
        x = (math.floor(x[0] / step) * step, math.ceil(x[1] / step) * step)
        y = (math.floor(y[0] / step) * step, math.ceil(y[1] / step) * step)
        f = Plane(x, y, y_down=True, scale=s, pad=22)
        f.grid(step).axes()
        f.numbers(step)
        sides.append(f)
    for f, (o, e1, c, e2) in zip(sides, (sq, image)):
        f.polygon([o, e1, c, e2], "gray" if f is sides[0] else "purple", opacity=0.12, width=1.2,
                  dashed=f is sides[0])
        f.arrow(o, e1, "blue", width=2.2).arrow(o, e2, "orange", width=2.2)
    sides[1].point(wp, color="green", r=4)
    sides[1].label(wp, "w", "green", **sides[1].place(wp, "w", list(zip(image, image[1:] + image[:1]))))
    fwd = F["mode"] == "forward"
    names = (w["source"], w["output"]) if fwd else (w["output"], w["source"])
    return row(*sides, between="→", gap=44, captions=list(names))


def the_way_back(p, lang="en"):
    """The variant's point z, A z = w - t, and w: the way there (A, then + t) and the way back
    (- t, then A^-1), which undoes the last step first."""
    w, F = WORDS[lang], p["affine"]
    sh = F["show"]
    fwd = F["mode"] == "forward"
    g, q = ("M", "N") if fwd else ("N", "M")
    z, s, wp = sh["z"], sh["s"], F["w"]
    pts = [(0, 0), tuple(z), tuple(s), tuple(wp)]
    panels = []
    for back in (False, True):
        f = _sized(pts, room=250, high=34, low=6, clear=30)
        f.point((0, 0), color="gray", r=2.5)
        avoid = [(tuple(z), tuple(s)), (tuple(s), tuple(wp))]
        if back:
            f.arrow(wp, s, "teal", width=2.2)
            f.arrow(s, z, "purple", width=2.2)
            labels = (((s[0] + wp[0]) / 2, (s[1] + wp[1]) / 2, "-t", "teal"),
                      ((z[0] + s[0]) / 2, (z[1] + s[1]) / 2, "A^{-1}", "purple"))
        else:
            f.arrow(z, s, "purple", width=2.2)
            f.arrow(s, wp, "teal", width=2.2)
            labels = (((z[0] + s[0]) / 2, (z[1] + s[1]) / 2, "A", "purple"),
                      ((s[0] + wp[0]) / 2, (s[1] + wp[1]) / 2, "+t", "teal"))
        for x, y, text, colour in labels:
            f.label((x, y), text, colour, **f.place((x, y), text, avoid, dist=10))
        for at, name, colour in ((z, "z", "green"), (s, "w - t", "gray"), (wp, "w", "green")):
            f.point(at, color=colour, r=3.6)
            f.label(at, name, colour, **f.place(at, name, avoid))
        panels.append(f)
    return row(*panels, captions=[w["forward"].format(g=g), w["back"].format(q=q)], gap=36)


def origin_test(p):
    """The origin goes to t (teal); the right way back brings t to the origin (green); the matrix with
    -t as its last column sends t elsewhere (gray, dashed)."""
    F = p["affine"]
    sh = F["show"]
    fwd = F["mode"] == "forward"
    g, q = ("M", "N") if fwd else ("N", "M")
    t = tuple(sh["t"])
    bad = tuple(float(v) for v in _back_wrong(sh))
    f = _sized([(0, 0), t, bad], room=260, high=40, low=6, clear=34)
    size = math.hypot(*t)
    off = (-t[1] / size * 4 / f.s, t[0] / size * 4 / f.s)  # the two arrows 8 pixels apart
    go = (off, (t[0] + off[0], t[1] + off[1]))
    back = ((t[0] - off[0], t[1] - off[1]), (-off[0], -off[1]))
    f.arrow(*go, "teal", width=2.2)
    f.arrow(*back, "green", width=2.2)
    f.arrow(t, bad, "gray", width=1.8, dashed=True)
    avoid = [go, back, (t, bad)]
    for (a, b), name, colour in ((go, g, "teal"), (back, q, "green")):
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        f.label(mid, name, colour, **f.place(mid, name, avoid, dist=10))
    f.point((0, 0), color="ink", r=3.4)
    f.label((0, 0), "0", "ink", **f.place((0, 0), "0", avoid))
    f.point(t, color="teal", r=3.4)
    f.label(t, "t", "teal", **f.place(t, "t", avoid))
    f.point(bad, color="gray", r=4, hollow=True)
    f.label(bad, "A^{-1}t - t", "gray", **f.place(bad, "A^{-1}t - t", avoid))
    return f


def _back_wrong(sh):
    """A^-1 t - t, computed from the matrix A and the shift t."""
    A, t = sh["A"], sh["t"]
    d = Fraction(_det2(A))
    Ai = [[A[1][1] / d, -A[0][1] / d], [-A[1][0] / d, A[0][0] / d]]
    return [Ai[0][0] * t[0] + Ai[0][1] * t[1] - t[0], Ai[1][0] * t[0] + Ai[1][1] * t[1] - t[1]]


# ---- checkpoint 4: one entry open

def _space(pts, turn, tilt, room, pad=20, high=70.0):
    """A Space framed to the points as drawn, `room` pixels on its longer side."""
    box = [(min(q[i] for q in pts) - 0.3, max(q[i] for q in pts) + 0.3) for i in range(3)]
    probe = Space(*box, turn=turn, tilt=tilt, scale=1, pad=0, fit=pts)
    s = min(high, room / max(probe.width, probe.height))
    return Space(*box, turn=turn, tilt=tilt, scale=s, pad=pad, fit=pts)


def _box_panel(top, normal):
    """The box on `top`, b and c of BOX: the base on b and c (shaded), and with `normal` the cross
    product b x c and the height of `top` over the base."""
    a, b, c = BOX
    n = _cross(b, c)
    size = math.sqrt(sum(v * v for v in n))
    nn = tuple(2.4 * v / size for v in n)
    turn, tilt = Space.best_view([a, b, c, nn], faces=[n])
    corners = [tuple(i * p_ + j * q + k * r for p_, q, r in zip(top, b, c)) for i in (0, 1) for j in (0, 1)
               for k in (0, 1)]
    f = _space(corners + ([nn] if normal else []), turn, tilt, room=300)
    f.floor()
    f.polygon([(0, 0, 0), b, tuple(x + y for x, y in zip(b, c)), c], "gray", opacity=0.16, stroke=False)
    f.box_edges((0, 0, 0), top, b, c, color="gray", width=1.1)
    lines = [((0, 0, 0), b), ((0, 0, 0), c), ((0, 0, 0), top)]
    if normal:
        foot = (top[0], top[1], 0)
        f.segment(top, foot, "gray", width=1.2, dashed=True)
        f.vector(nn, "purple", width=2.2)
        lines += [((0, 0, 0), nn), (top, foot)]
        f.label(nn, "b\\times c", "purple", **f.place(nn, "b\\times c", lines))
    f.vector(b, "blue", width=2.4).vector(c, "orange", width=2.4).vector(top, "green", width=2.4)
    for v, colour, name in ((b, "blue", "b"), (c, "orange", "c"), (top, "green", "a")):
        f.label(v, name, colour, **f.place(v, name, lines))
    return f


def slanted_box(p):
    """The box on a, b and c: the base on b and c, its normal b x c, and the height of a over it."""
    return _box_panel(BOX[0], True)


def flat_box(p):
    """The same b and c, with a in their plane: the box is flat."""
    return _box_panel((1.9, 1.6, 0), False)


def your_h(p):
    """The variant's H: the entry k (green, strong), and the two other rows in blue and orange, as in
    `rows_fall_flat`."""
    O = p["open"]
    row_, col = O["row"], O["col"]
    return matrix(O["H"], fills={(row_, col): "green"}, strong={(row_, col)},
                  rows={(row_ + 1) % 3: "blue", (row_ + 2) % 3: "orange"}, label="H =")


def rows_fall_flat(p):
    """The two rows without k span a plane; the row of k at k0 (gray, dashed) stands out of it, and at
    the singular value (green) lies in it. n, their cross product, is perpendicular to all three; it is
    drawn at a length that fits, not to scale."""
    O = p["open"]
    sh = O["show"]
    row_, col = O["row"], O["col"]
    rb, rc = [float(v) for v in sh["row_b"]], [float(v) for v in sh["row_c"]]
    ks = float(Fraction(-sh["beta"], sh["alpha"]))
    base = [float(v) if v != "k" else 0.0 for v in sh["row_k"]]
    r0, rs = list(base), list(base)
    r0[col], rs[col] = float(O["k0"]), ks
    n = [float(v) for v in sh["lost"]]
    size = math.sqrt(_dot(n, n))
    nh = [v / size for v in n]
    reach = max(math.sqrt(_dot(v, v)) for v in (rb, rc, r0, rs))
    nn = [v * 0.6 * reach for v in nh]
    # the patch of plane: a rectangle in the plane round the points of it that are drawn
    u1 = [v / math.sqrt(_dot(rb, rb)) for v in rb]
    u2 = _cross(nh, u1)
    foot = [x - _dot(r0, nh) * h for x, h in zip(r0, nh)]
    flat = [[0, 0, 0], rb, rc, rs, foot]
    cu, cv = [_dot(q, u1) for q in flat], [_dot(q, u2) for q in flat]
    m = 0.12 * reach
    patch = [tuple(a * x + b * y for x, y in zip(u1, u2))
             for a, b in ((min(cu) - m, min(cv) - m), (max(cu) + m, min(cv) - m), (max(cu) + m, max(cv) + m),
                          (min(cu) - m, max(cv) + m))]
    pts = patch + [tuple(r0), tuple(rs), tuple(nn), (0, 0, 0)]
    turn, tilt = Space.best_view([rb, rc, rs, r0, nn], faces=[n])
    f = _space(pts, turn, tilt, room=330, pad=24, high=45.0)
    f.polygon(patch, "gray", opacity=0.12, width=1)
    f.segment(r0, rs, "gray", width=1.2, dashed=True)
    f.arrow((0, 0, 0), r0, "gray", width=1.8, dashed=True)
    f.vector(rb, "blue", width=2.4).vector(rc, "orange", width=2.4)
    f.vector(rs, "green", width=2.6)
    f.vector(nn, "purple", width=2.4)
    nb, nc = sh["other_rows"]
    lines = [((0, 0, 0), tuple(v)) for v in (rb, rc, r0, rs, nn)] + [(tuple(r0), tuple(rs))]
    for v, colour, name in ((rb, "blue", f"r_{nb}"), (rc, "orange", f"r_{nc}"), (nn, "purple", "n"),
                            (rs, "green", f"r_{row_ + 1}"), (r0, "gray", f"k = {O['k0']}")):
        f.label(tuple(v), name, colour, **f.place(tuple(v), name, lines, dist=15))
    return f


# ---- words of the variant in the page's language (D-021)

SENSE_VI = {"counter-clockwise": "ngược chiều kim đồng hồ", "clockwise": "theo chiều kim đồng hồ"}


def _step_text_vi(s):
    """The sentence of one step of the pipeline in Vietnamese, with the same formulas as its English `text`."""
    name = s["name"]
    if s["kind"] == "turn":
        return rf"${name}$: phép quay quanh gốc toạ độ một góc ${s['deg']}^\circ$, {SENSE_VI[s['sense']]}."
    if s["kind"] == "zoom":
        c = s["factor_tex"]
        return rf"${name}$: phép phóng (zoom) quanh gốc toạ độ với hệ số ${c}$: mỗi điểm $x$ tới ${c}\,x$."
    if s["kind"] == "mirror":
        if s["line"] == "left-right":
            return rf"${name}$: phép lật trái–phải, tức phép đối xứng qua trục $y$."
        if s["line"] == "up-down":
            return rf"${name}$: phép lật trên–dưới, tức phép đối xứng qua trục $x$."
        return (rf"${name}$: phép đối xứng qua đường thẳng đi qua gốc toạ độ, đi lên về bên phải và nghiêng "
                rf"${s['deg']}^\circ$ so với trục $x$.")
    if s["kind"] == "shear":
        k = s["factor_tex"]
        size = str(k)[1:] if str(k).startswith("-") else str(k)
        slide = (" - " if str(k).startswith("-") else " + ") + size + r"\,"
        goes = rf"(x{slide}y,\ y)" if s["axis"] == "x" else rf"(x,\ y{slide}x)"
        return (rf"${name}$: phép trượt dọc trục ${s['axis']}$ với hệ số ${k}$: điểm $(x, y)$ tới ${goes}$.")
    body = r" \\ ".join(" & ".join(map(str, r)) for r in s["matrix"])
    return rf"${name}$: ánh xạ có ma trận $B = \begin{{bmatrix}} {body} \end{{bmatrix}}$."


def show(p, lang="en"):
    """The words of the variant for the Vietnamese pages: the sense of the triangle and the sentences of
    the pipeline's steps. The English pages read them from the variant itself."""
    if lang != "vi":
        return {}
    return {"words": {"sense": SENSE_VI[p["warp"]["show"]["sense"]],
                      "steps": [_step_text_vi(s) for s in p["chain"]["steps"]]}}
