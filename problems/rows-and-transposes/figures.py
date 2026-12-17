"""Figures of rows-and-transposes (D-020).

One colour for one role on every page. In a table of points, the rows are blue, orange and teal, and
so are the points they hold, before and after a map. In a product of two matrices, blue is the row of
the left factor, orange the column of the right factor, and purple the entry the two make. In a map of
the plane, blue is where e_1 lands (the first column) and orange where e_2 lands. In the two photos,
x is blue, x' orange, the line F x purple, the line l = F^T x' green (the answer), and red is the
slip F x'. Green is a result (the moved table, the line l), red a mistake, gray a guide. The columns
of the table D are blue and orange, as d_1 and d_2.

Tables and matrices are drawn in pixels (`Plane(scale=1, y_down=True)`), points in the problem's
units. Briefs draw the givens only: the moved table, (AB)^T, l and D^T D appear on after pages.
"""
import math

from draw import Plane, Space, canvas, fit, matrix, row, tick_step

ROWS = ("blue", "orange", "teal")       # the rows of a table of points, and its points
FAINT = {"blue": "#a9c1f5", "orange": "#f6b896", "teal": "#93d5cd"}
CELL = (36, 26)                         # a cell of a table or matrix, in pixels
OVERVIEW = [[4, 1], [1, 3], [-2, 0]]    # the overview's table: a 0, so no variant's P
EXAMPLE = ([[1, 2], [0, -1]], [[3, 1], [2, 4]])  # the worked product of checkpoint 1 (no variant's M, A or B)
TRANSPOSED = [[1, 2, 3], [4, 5, 6]]     # the worked transpose of checkpoint 1
ROW_EXAMPLE = ([2, 1, 3], [4, -1, -2])   # checkpoint 3's row times a column
F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]       # a letter F in the unit square: it shows how a map turns and flips

WORDS = {
    "en": {"photo1": "first photo", "photo2": "second photo", "fits": "3 columns meet 3 rows: it fits",
           "no_product": "2 columns meet 4 rows: no product"},
    "vi": {"photo1": "ảnh thứ nhất", "photo2": "ảnh thứ hai", "fits": "3 cột gặp 3 hàng: khớp",
           "no_product": "2 cột gặp 4 hàng: không nhân được"},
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


def _points_plane(groups, room=230, high=30, low=6, extra=(), names=("x", "y"), clear=22):
    """A plane that holds every point of `groups` [(points, ...)] and the origin."""
    pts = [q for g in groups for q in g] + [(0, 0)] + list(extra)
    x, y, s = fit(pts, room=room, high=high, low=low, clear=clear)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes(names=names)
    f.numbers(step)
    return f


def _product(A, B, i, j, names, colours=("blue", "orange", "purple"), show_sum=True):
    """The product AB laid out on a grid: B above the result, A to its left. Row i of A and column j
    of B are shaded, and the entry they make; under it, that entry written out. The other entries
    are dim."""
    cw, ch = CELL
    gap, left, top = 18, 46, 8
    C = _mul(A, B)
    xa, ya = left, top + len(B) * ch + gap
    xb = xa + len(A[0]) * cw + gap
    width = xb + len(B[0]) * cw + 46
    height = ya + len(A) * ch + (34 if show_sum else 8)
    f = canvas(width, height)
    row_c, col_c, cell_c = colours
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
    if show_sum:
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
    """A table of three points, one per row, and the same points in the plane. Rows counted from 0,
    as numpy counts them (the page says the later pages count from 1)."""
    T = OVERVIEW
    f = _points_plane([T], room=170, high=28)
    f.polygon(T, "gray", opacity=0.08, stroke=False)
    for k, q in enumerate(T):
        f.point(q, color=ROWS[k], r=4.2)
        f.label(q, str(k), ROWS[k], **f.place(q, str(k), T))
    return row(_table(T, names=["0", "1", "2"]), f, gap=48)


# ---- checkpoint 1: a table of points

def product_example(p):
    """The worked product: row 1 of the left factor meets column 2 of the right factor."""
    A, B = EXAMPLE
    return _product(A, B, 0, 1, ("A", "B", "AB"))


def transpose_example(p):
    """Rows become columns."""
    T, Tt = TRANSPOSED, _T(TRANSPOSED)
    left = matrix(T, cell=CELL, rows={0: "blue", 1: "orange"}, colors={(i, j): ROWS[i] for i, j in _cells(T)})
    right = matrix(Tt, cell=CELL, cols={0: "blue", 1: "orange"}, colors={(i, j): ROWS[j] for i, j in _cells(Tt)})
    return row(left, right, between="→", gap=48, captions=["$A$", "$A^⊤$"])


def your_table(p):
    """The variant's table P and its three points (the givens; where they go is the question)."""
    P = p["P"]
    f = _points_plane([P], room=200, high=28)
    f.polygon(P, "gray", opacity=0.08, stroke=False)
    for k, q in enumerate(P):
        f.point(q, color=ROWS[k], r=4.2)
        f.label(q, f"p_{k + 1}", ROWS[k], **f.place(q, f"p_{k + 1}", P))
    return row(_table(P, names=[f"p_{k + 1}^⊤" for k in range(3)], title="P"), f, gap=48)


def table_moved(p):
    """The table before and after the map: each point goes to M p_i, and the triangle with them."""
    P, Q = p["P"], p["Q"]
    f = _points_plane([P, Q], room=400, high=26, low=5)
    f.polygon(P, "gray", opacity=0.1, width=1.2, dashed=True)
    f.polygon(Q, "green", opacity=0.12, width=1.4)
    spots = list(P) + list(Q) + list(zip(Q, Q[1:] + Q[:1])) + list(zip(P, P[1:] + P[:1]))
    for k in range(3):
        f.point(P[k], color=ROWS[k], hollow=True, r=4)
        f.point(Q[k], color=ROWS[k], r=4.4)
    for k in range(3):
        f.label(Q[k], f"Mp_{k + 1}", ROWS[k], **f.place(Q[k], f"Mp_{k + 1}", spots, inside=[Q]))
    for k in range(3):
        f.label(P[k], f"p_{k + 1}", ROWS[k], **f.place(P[k], f"p_{k + 1}", spots, dist=10))
    return row(_table(Q, names=[f"(Mp_{k + 1})^⊤" for k in range(3)], title="Q"), f, gap=36)


def one_product(p):
    """P M^T = Q: row 1 of P meets column 1 of M^T, which is row 1 of M."""
    return _product(p["P"], p["Mt"], 0, 0, ("P", "M^⊤", "Q"))


def slip(p):
    """P M against P M^T: the slip sends the triangle somewhere else."""
    Q, W = p["Q"], p["PM"]
    f = _points_plane([Q, W], room=300, high=26, low=5)
    f.polygon(Q, "green", opacity=0.12, width=1.4)
    f.polygon(W, "red", opacity=0.06, width=1.4, dashed=True)
    for k in range(3):
        f.point(Q[k], color=ROWS[k], r=4.4)
        f.point(W[k], color=ROWS[k], hollow=True, r=4.2)
    return f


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


def chain(p):
    """The letter F and its table through B, then through A: P, P B^T, P B^T A^T = P (AB)^T."""
    I = [[1, 0], [0, 1]]
    B, AB = p["B"], p["AB"]
    panels = [_letter_plane(M, room=130, high=30) for M in (I, B, AB)]
    return row(*panels, between="→", gap=40,
               captions=["$P$", "$PB^⊤$", "$PB^⊤A^⊤$"])


def wrong_order(p):
    """The letter and the arrows of e_1 and e_2 after "B, then A" (green) and after "A, then B" (red)."""
    AB, BA = p["AB"], _T(p["C_swapped"])
    shapes = [[_apply(M, q) for q in F_SHAPE] for M in (AB, BA)]
    cols = [_T(AB), _T(BA)]  # where e_1 and e_2 land under each
    x, y, s = fit([q for sh in shapes for q in sh] + [c for cs in cols for c in cs] + [(0, 0)],
                  room=280, high=26, low=5, clear=26)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes()
    f.numbers(step)
    f.polygon(shapes[0], "green", opacity=0.18, width=1.4)
    f.polygon(shapes[1], "red", opacity=0.08, width=1.4, dashed=True)
    arrows = [((0, 0), c) for cs in cols for c in cs]
    for c in cols[0]:
        f.vector(c, "green", width=2.0)
    for c in cols[1]:
        f.arrow((0, 0), c, "red", width=1.6, dashed=True)
    for cs, colour, name in ((cols[0], "green", "AB"), (cols[1], "red", "BA")):
        for k, c in enumerate(cs):
            text = f"{name}e_{k + 1}"
            f.label(c, text, colour, **f.place(c, text, arrows))
    return f


def shapes_fit(p, lang="en"):
    """Which products of B^T and A^T can be formed: drawn for m = 2, n = 3, k = 4. The blocks keep
    their own coloured cell borders (`matrix` draws numbers, these are only shapes)."""
    m, n, k = 2, 3, 4
    c = 15
    w = WORDS[lang]

    def block(f, x, y, rows, cols, colour, name):
        f.polygon([(x, y), (x + cols * c, y), (x + cols * c, y + rows * c), (x, y + rows * c)], colour, opacity=0.12,
                  width=1.3)
        for a in range(1, rows):
            f.segment((x, y + a * c), (x + cols * c, y + a * c), colour, width=0.6)
        for b in range(1, cols):
            f.segment((x + b * c, y), (x + b * c, y + rows * c), colour, width=0.6)
        f.label((x + cols * c / 2, y - 11), name, colour)
        return x + cols * c

    f = canvas(300, (k * c + 44) + (k * c + 40) + 10)
    y = 26
    x = block(f, 10, y, k, n, "orange", "B^⊤")
    x = block(f, x + 14, y, n, m, "blue", "A^⊤")
    f.label((x + 16, y + k * c / 2), "=", "gray")
    block(f, x + 32, y, k, m, "green", "B^⊤A^⊤")
    f.note((10, y + k * c + 14), w["fits"], "green", anchor="start")
    y += k * c + 48
    x = block(f, 10, y, n, m, "blue", "A^⊤")
    block(f, x + 14, y, k, n, "orange", "B^⊤")
    f.note((10, y + k * c + 14), w["no_product"], "red", anchor="start")
    return f


# ---- checkpoint 3: two points and a matrix

def row_times_column(p):
    """A row times a column: one entry, the dot product."""
    a, b = ROW_EXAMPLE
    return _product([a], [[t] for t in b], 0, 0, ("a^⊤", "b", "a^⊤b"))


def two_photos(p, lang="en"):
    """x in the first photo; x' and the line F x in the second (the brief's givens)."""
    return _two_photos(p, False, lang)


def both_lines(p, lang="en"):
    """The line l = F^T x' in the first photo next to x, the slip F x' beside it, and F x and x' in the
    second photo."""
    return _two_photos(p, True, lang)


# ---- checkpoint 4: a table and its transpose

def samples(p):
    """The table D, its columns d_1 and d_2 coloured, and its three samples as points (the first
    quantity across, the second up; the axes are not named d_1 and d_2, which are columns)."""
    D = p["D"]
    f = _points_plane([D], room=170, high=28, names=("", ""), clear=30)
    for k, q in enumerate(D):
        f.point(q, color="ink", r=4)
        f.label(q, str(k + 1), "ink", **f.place(q, str(k + 1), D))
    return row(_table(D, ("blue", "orange"), by="col", names=["1", "2", "3"], heads=("d_1", "d_2"), title="D"),
               f, gap=48)


def gram_product(p):
    """D^T D on the grid: row 1 of D^T is column 1 of D, and it meets column 2 of D."""
    return _product(p["Dt"], p["D"], 0, 1, ("D^⊤", "D", "D^⊤D"))


def _view(d1, d2):
    """A (turn, tilt) near the textbook view (z up, x towards you) that shows both arrows long, apart
    and off the axes. `Space.best_view` weighs a short arrow lightly, and one column could come out end-on."""
    best, pick = -1.0, (-115, 22)
    for turn in range(-165, -60, 5):
        for tilt in (14, 20, 26, 32):
            probe = Space(turn=turn, tilt=tilt)
            shown = [probe.project(d) for d in (d1, d2)]
            short = min(math.hypot(*q) / math.sqrt(sum(t * t for t in d)) for q, d in zip(shown, (d1, d2)))
            angle = [math.atan2(q[1], q[0]) for q in shown]
            a = abs(angle[0] - angle[1]) % (2 * math.pi)
            ends = [probe.project(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
            if min(math.hypot(*q) for q in ends) < 0.55:  # an axis seen nearly end-on
                continue
            axes = [math.atan2(q[1], q[0]) for q in ends]
            off = min(min(abs(t - e) % math.pi, math.pi - abs(t - e) % math.pi) for t in angle for e in axes)
            score = short + 0.6 * min(a, 2 * math.pi - a, 1.0) + 0.8 * min(off, 0.35)
            if score > best:
                best, pick = score, (turn, tilt)
    return pick


def columns_in_space(p):
    """The two columns of D as arrows of space: their lengths and the angle between them are what
    D^T D holds."""
    d1, d2 = p["d1"], p["d2"]
    turn, tilt = _view(d1, d2)
    box = [(min(0, d1[k], d2[k]) - 0.8, max(0, d1[k], d2[k]) + 1.2) for k in range(3)]
    probe = Space(*box, turn=turn, tilt=tilt, scale=1, pad=0)
    f = Space(*box, turn=turn, tilt=tilt, scale=min(46.0, 280 / max(probe.width, probe.height)), pad=26)
    f.axes()
    f.vector(d1, "blue", width=2.6).vector(d2, "orange", width=2.6)
    f.angle((0, 0, 0), d1, d2, "purple", radius=26, clamp=True)
    arrows = [((0, 0, 0), d1), ((0, 0, 0), d2)]
    f.label(d1, "d_1", "blue", **f.place(d1, "d_1", arrows, axes=True))
    f.label(d2, "d_2", "orange", **f.place(d2, "d_2", arrows, axes=True))
    return f


# ---- numbers the pages need that the variant does not hold

def show(p, lang="en"):
    """Tests the text needs: whether the slip F x' is a line at all, whether it passes through x
    (t = 0), and whether a point is drawn close to a line it is not on (a dotted gap shows it)."""
    x, xp = p["x1"][:2], p["x2"][:2]
    a, b, _ = p["slip"]
    return {"slip_is_line": bool(a or b), "t_zero": p["t"] == 0,
            "near_brief": _near(xp, p["line2"]),
            "near_after": _near(xp, p["line2"]) or _near(x, p["line1"]) or _near(x, p["slip"])}
