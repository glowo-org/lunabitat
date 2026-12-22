"""Figures of rows-and-transposes (D-020).

One colour for one role on every page. In a table of points, the rows are blue, orange and teal, and
so are the points they hold. In a product of two matrices, blue is the row of
the left factor, orange the column of the right factor, and purple the entry the two make. In a map of
the plane, blue is where e_1 lands (the first column) and orange where e_2 lands. In the two photos,
x is blue, x' orange, the line F x purple, the line l = F^T x' green (the answer), and red is the
slip F x'. Gray is a guide. The columns of the table D are blue and orange, as d_1 and d_2.

Tables and matrices are drawn in pixels (`Plane(scale=1, y_down=True)`), points in the problem's
units. Briefs draw the givens only: Q, (AB)^T, l and D^T D appear on after pages.
"""
import math

from draw import Plane, canvas, fit, matrix, row, tick_step

ROWS = ("blue", "orange", "teal")       # the rows of a table of points, and its points
CELL = (36, 26)                         # a cell of a table or matrix, in pixels
OVERVIEW = [[4, 1], [1, 3], [-2, 0]]    # the overview's table: a 0, so no variant's P
EXAMPLE = ([[1, 2], [0, -1]], [[3, 1], [2, 4]])  # the worked product of checkpoint 1 (no variant's M, A or B)
F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]       # a letter F in the unit square: it shows how a map turns and flips

WORDS = {
    "en": {"photo1": "first photo", "photo2": "second photo"},
    "vi": {"photo1": "ảnh thứ nhất", "photo2": "ảnh thứ hai"},
}


# ---- helpers

def _apply(M, v):
    return [sum(m * t for m, t in zip(r, v)) for r in M]


def _T(M):
    return [list(c) for c in zip(*M)]


def _mul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def _num(v):
    return str(int(v)) if float(v).is_integer() else f"{v:g}"


def _factor(v):
    return f"({_num(v)})" if v < 0 else _num(v)


def _dot_text(a, b):
    return " + ".join(f"{_factor(x)} \\cdot {_factor(y)}" for x, y in zip(a, b))


def _cells(M):
    return [(i, j) for i in range(len(M)) for j in range(len(M[0]))]


def _table(T, colours=ROWS, by="row", names=None, heads=("x", "y"), title=None):
    """A table on its own: column heads above, row names on the left, rows (or columns) coloured, and
    the table's name in the corner above the row names."""
    if by == "row":
        bands = {"rows": {i: colours[i] for i in range(len(T))}}
        ink = {(i, j): colours[i] for i, j in _cells(T)}
        heads = [(h, "gray") for h in heads]
        names = [(n, colours[i]) for i, n in enumerate(names or [])]
    else:
        bands = {"cols": {j: colours[j] for j in range(len(T[0]))}}
        ink = {(i, j): colours[j] for i, j in _cells(T)}
        heads = [(h, colours[j]) for j, h in enumerate(heads)]
        names = [(n, "gray") for n in names or []]
    f = matrix(T, cell=CELL, colors=ink, heads=heads, names=names, **bands)
    if title:
        x0 = f.width - 10 - len(T[0]) * CELL[0]
        f.label((x0 - 12, 15), title, "ink", anchor="end")
    return f


def _points_plane(groups, room=230, high=30, low=6, clear=22):
    """A plane that holds every point of `groups` [(points, ...)] and the origin."""
    pts = [q for g in groups for q in g] + [(0, 0)]
    x, y, s = fit(pts, room=room, high=high, low=low, clear=clear)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes(names=("x", "y"))
    f.numbers(step)
    return f


def _product(A, B, i, j, names):
    """The product AB laid out on a grid: B above the result, A to its left. Row i of A and column j
    of B are shaded, and the entry they make; under it, that entry written out. The other entries
    are dim."""
    cw, ch = CELL
    gap, left, top = 18, 46, 8
    C = _mul(A, B)
    xa, ya = left, top + len(B) * ch + gap
    xb = xa + len(A[0]) * cw + gap
    width = xb + len(B[0]) * cw + 46
    height = ya + len(A) * ch + 34
    f = canvas(width, height)
    row_c, col_c, cell_c = "blue", "orange", "purple"
    f.matrix(A, at=(xa, ya), cell=CELL, rows={i: row_c}, colors={(i, c): row_c for c in range(len(A[0]))},
             dim=[q for q in _cells(A) if q[0] != i])
    f.matrix(B, at=(xb, top), cell=CELL, cols={j: col_c}, colors={(r, j): col_c for r in range(len(B))},
             dim=[q for q in _cells(B) if q[1] != j])
    f.matrix(C, at=(xb, ya), cell=CELL, fills={(i, j): cell_c}, strong=[(i, j)], colors={(i, j): cell_c},
             dim=[q for q in _cells(C) if q != (i, j)])
    # guides from the row and the column to the entry they make
    yc, xc = ya + (i + 0.5) * ch, xb + (j + 0.5) * cw
    f.segment((xa + len(A[0]) * cw + 6, yc), (xb - 6, yc), row_c, width=1.1, dashed=True)
    f.segment((xc, top + len(B) * ch + 4), (xc, ya - 4), col_c, width=1.1, dashed=True)
    f.label((xa - 12, ya + len(A) * ch / 2), names[0], "ink", anchor="end")
    f.label((xb - 12, top + len(B) * ch / 2), names[1], "ink", anchor="end")
    f.label((xb + len(B[0]) * cw + 12, ya + len(A) * ch / 2), names[2], "ink", anchor="start")
    text = f"{_dot_text(A[i], [r[j] for r in B])} = {_num(C[i][j])}"
    f.label(((xa + xb + len(B[0]) * cw) / 2, height - 12), text, cell_c)
    return f


def _frame(R, s):
    f = Plane(x=(-R, R), y=(-R, R), y_down=True, scale=s, pad=22)
    f.grid().axes(names=("u", "v"))
    f.numbers(2 if s >= 14 else 4)
    f.polygon([(-R, -R), (R, -R), (R, R), (-R, R)], "gray", opacity=0, width=1.2)
    return f


def _gap(q, l):
    """How far the point q = (u, v) is from the line l = (a, b, c), in units; None for no line."""
    a, b, c = l
    if a == 0 and b == 0:
        return None
    return abs(a * q[0] + b * q[1] + c) / math.hypot(a, b)


NEAR = 0.6  # a point closer than this to a drawn line, and not on it, gets a dotted gap to the line


def _near(q, l):
    d = _gap(q, l)
    return d is not None and 0 < d < NEAR


def _foot(q, l):
    a, b, c = l
    k = (a * q[0] + b * q[1] + c) / (a * a + b * b)
    return (q[0] - k * a, q[1] - k * b)


def _draw_line(f, l, colour, name, avoid, dashed=False):
    seg = f.visible_abc(l)
    if not seg:
        return avoid
    f.line_abc(l, colour, width=2.0, dashed=dashed)
    at = (seg[0][0] + 0.82 * (seg[1][0] - seg[0][0]), seg[0][1] + 0.82 * (seg[1][1] - seg[0][1]))
    f.label(at, name, colour, **f.place(at, name, list(avoid) + [seg]))
    return list(avoid) + [seg]


def _mark_gap(f, q, l):
    """A point close to a line it is not on: a short gray dotted segment to the line shows the gap."""
    if _near(q, l):
        f.segment(q, _foot(q, l), "gray", width=1.3, dashed=True)


def _photo_size(p):
    """One frame for both photos: it holds the two points and the nearest point of each line drawn."""
    reach = 4
    for q in (p["x1"], p["x2"]):
        reach = max(reach, abs(q[0]) + 1.6, abs(q[1]) + 1.6)
    for key in ("line1", "line2", "slip"):
        a, b, c = p[key]
        if a or b:
            reach = max(reach, math.ceil(abs(c) / math.hypot(a, b)) + 1.5)
    R = math.ceil(reach)
    return R, 236 / (2 * R)


def _two_photos(p, after, lang):
    R, s = _photo_size(p)
    x, xp = p["x1"][:2], p["x2"][:2]
    one, two = _frame(R, s), _frame(R, s)
    avoid1 = [x]
    if after:
        avoid1 = _draw_line(one, p["line1"], "green", "l", avoid1)
        avoid1 = _draw_line(one, p["slip"], "red", "Fx'", avoid1, dashed=True)
        _mark_gap(one, x, p["line1"])
        _mark_gap(one, x, p["slip"])
    close1 = after and (_near(x, p["line1"]) or _near(x, p["slip"]))
    one.point(x, color="blue", r=2.4 if close1 else 3.6)  # a small dot leaves the gap visible
    one.label(x, "x", "blue", **one.place(x, "x", avoid1))
    avoid2 = _draw_line(two, p["line2"], "purple", "Fx", [xp])
    _mark_gap(two, xp, p["line2"])
    two.point(xp, color="orange", r=2.4 if _near(xp, p["line2"]) else 3.6)
    two.label(xp, "x'", "orange", **two.place(xp, "x'", avoid2))
    w = WORDS[lang]
    return row(one, two, captions=[w["photo1"], w["photo2"]], gap=36)


def _flat(M):
    """The map M lays e_1 and e_2 within about 20 degrees of one line."""
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return abs(det) < 0.35 * math.hypot(M[0][0], M[1][0]) * math.hypot(M[0][1], M[1][1])


def _letter_plane(M, room=150, high=26, names=None):
    """The letter F and the unit square after the map M, with M's two columns as arrows: the first
    wide under the second, so that both show when they nearly lie on one line."""
    a1, a2 = [M[0][0], M[1][0]], [M[0][1], M[1][1]]
    corners = [(0, 0), a1, a2, (a1[0] + a2[0], a1[1] + a2[1])]
    x, y, s = fit(corners, room=room, high=high, low=4, clear=18)
    f = Plane(x, y, scale=s, pad=22)
    f.sheet(a1, a2, opacity=0.18)
    f.axes()
    f.polygon(corners[:2] + [corners[3], corners[2]], "blue", opacity=0.1, stroke=False)
    f.polygon([_apply(M, q) for q in F_SHAPE], "purple", opacity=0.2, width=1.4)
    f.vector(a1, "blue", width=4.0).vector(a2, "orange", width=2.0)
    if names:
        arrows = [((0, 0), a1), ((0, 0), a2)]
        f.label(a1, names[0], "blue", **f.place(a1, names[0], arrows))
        f.label(a2, names[1], "orange", **f.place(a2, names[1], arrows))
    return f


# ---- the overview

def rows_and_points(p):
    """A table of three points, one per row, and the same points in the plane."""
    T = OVERVIEW
    f = _points_plane([T], room=170, high=28)
    f.polygon(T, "gray", opacity=0.08, stroke=False)
    for k, q in enumerate(T):
        f.point(q, color=ROWS[k], r=4.2)
        f.label(q, str(k + 1), ROWS[k], **f.place(q, str(k + 1), T))
    return row(_table(T, names=["1", "2", "3"]), f, gap=48)


# ---- checkpoint 1: a table of points

def product_example(p):
    """The worked product: row 1 of the left factor meets column 2 of the right factor."""
    A, B = EXAMPLE
    return _product(A, B, 0, 1, ("A", "B", "AB"))


def your_table(p):
    """The variant's table P and its three points (the givens; where they go is the question)."""
    P = p["P"]
    f = _points_plane([P], room=200, high=28)
    f.polygon(P, "gray", opacity=0.08, stroke=False)
    for k, q in enumerate(P):
        f.point(q, color=ROWS[k], r=4.2)
        f.label(q, f"p_{k + 1}", ROWS[k], **f.place(q, f"p_{k + 1}", P))
    return row(_table(P, names=[f"p_{k + 1}^⊤" for k in range(3)], title="P"), f, gap=48)


def one_product(p):
    """P M^T = Q: row 1 of P meets column 1 of M^T, which is row 1 of M."""
    return _product(p["P"], p["Mt"], 0, 0, ("P", "M^⊤", "Q"))


# ---- checkpoint 2: two transposes

def stored_maps(p):
    """The two maps of the brief: row 1 of the stored matrix is where the map sends e_1, row 2 where
    it sends e_2."""
    panels = []
    for stored, name in ((p["At"], "A"), (p["Bt"], "B")):
        t = matrix(stored, cell=CELL, rows={0: "blue", 1: "orange"}, names=[(f"{name}^⊤", "ink"), ""],
                   colors={(i, j): ROWS[i] for i, j in _cells(stored)})
        panels += [t, _letter_plane(_T(stored), room=150, names=[f"{name}e_1", f"{name}e_2"])]
    return row(*panels, gap=18)


# ---- checkpoint 3: two points and a matrix

def two_photos(p, lang="en"):
    """x in the first photo; x' and the line F x in the second (the brief's givens)."""
    return _two_photos(p, False, lang)


def both_lines(p, lang="en"):
    """The line l = F^T x' in the first photo next to x, the slip F x' beside it, and F x and x' in the
    second photo."""
    return _two_photos(p, True, lang)


# ---- checkpoint 4: a table and its transpose

def samples(p):
    """The table D, its columns d_1 and d_2 coloured, its samples numbered."""
    return _table(p["D"], ("blue", "orange"), by="col", names=["1", "2", "3"], heads=("d_1", "d_2"), title="D")


def gram_product(p):
    """D^T D on the grid: row 1 of D^T is column 1 of D, and it meets column 2 of D."""
    return _product(p["Dt"], p["D"], 0, 1, ("D^⊤", "D", "D^⊤D"))


# ---- numbers the pages need that the variant does not hold

def show(p, lang="en"):
    """Tests the text needs: whether the slip F x' is a line at all, and whether a point is drawn close to a line it is not on (a dotted gap shows it);
    and whether the letter F comes out nearly flat in `stored_maps`."""
    x, xp = p["x1"][:2], p["x2"][:2]
    a, b, _ = p["slip"]
    return {"slip_is_line": bool(a or b),
            "flat_brief": _flat(p["A"]) or _flat(p["B"]),
            "near_brief": _near(xp, p["line2"]),
            "near_after": _near(xp, p["line2"]) or _near(x, p["line1"]) or _near(x, p["slip"])}
