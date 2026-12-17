"""Figures of linear-systems-gate (D-020).

One warp per attempt, drawn the same way on every page of a variant. Pictures are squared paper,
y up, coordinates counted from the centre of each image. One colour for one role: ink is a point of
the source (the matches 1, 2, 3, a source point z); green a point of the
output (where the matches land, 1', 2', 3'; the pixel w; the one point a flat estimate reaches on
the asked column or row, and the source points sent there); a filled area is blue when its signed
area is positive and red when it is negative, as in *Undoing a Warp*; teal is the shift t; purple
what is derived (A^-1 on the way back, the line every output of a flat estimate lies on); orange
the point P or Q a question names, and the source points sent to P; gray guides (a given column or
row, the lines of one x' or y', the unit square). Matrices are `draw.matrix` grids of cells: a
pivot `strong` (blue), a multiplier orange, a finished part `dim`. Sources and outputs that need
their own scale are two panels side by side (`row(..., between="→")`), each framed to its points.

A gate checks, so its briefs draw the givens only: the three matches, the box and the order of its
corners, the output pixel among the landing points, the output point P and the column or row a
question names, three source points on one line (without that line). Never L, a row of the warp,
a determinant or a signed area, the inverse, a source point, or a line that a basis gives. The after
pages draw what the answer means. No widget: the briefs belong to a gate, and the after pages need
none.
"""
import math
from fractions import Fraction

from draw import Plane, fit, matrix, row, tick_step

# the overview's example: a warp with entries no variant has (a variant's are whole numbers)
EX_A, EX_T = [[0.85, 0.4], [-0.3, 0.95]], [0.4, -0.2]
EX_FRAME = [(-3, -2), (3, -2), (3, 2), (-3, 2)]
EX_LETTER = [(-1, -1.4), (-1, 1.4), (1.2, 1.4), (1.2, 0.8), (-0.3, 0.8), (-0.3, 0.3), (0.8, 0.3), (0.8, -0.3),
             (-0.3, -0.3), (-0.3, -1.4)]  # a letter F: it shows what the warp does
EX_MATCHES = [(-2.2, 1.2), (2.1, -1.3), (1.2, 1.4)]

WORDS = {
    "en": {"source": "source", "output": "output",
           "signed": "signed area {v}"},
    "vi": {"source": "ảnh nguồn", "output": "ảnh đầu ra",
           "signed": "diện tích có dấu {v}"},
}


def _words(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- arithmetic, in fractions (the same steps as the pages; nothing is read from ref.py)

def _apply(G, q):
    return tuple(G[r][0] * q[0] + G[r][1] * q[1] + G[r][2] for r in range(2))


def _det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def _det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def _lu(K):
    """K = L U without row exchanges or rescaling."""
    U = [[Fraction(v) for v in r] for r in K]
    L = [[Fraction(int(i == j)) for j in range(3)] for i in range(3)]
    for j in range(3):
        for i in range(j + 1, 3):
            L[i][j] = U[i][j] / U[j][j]
            U[i] = [v - L[i][j] * t for v, t in zip(U[i], U[j])]
    return L, U


def _source_of(G, w):
    """The source point that G sends to w, and w - t."""
    A = [[Fraction(v) for v in r[:2]] for r in G]
    d = _det2(A)
    m = (w[0] - G[0][2], w[1] - G[1][2])
    return ((A[1][1] * m[0] - A[0][1] * m[1]) / d, (-A[1][0] * m[0] + A[0][0] * m[1]) / d), m


def _signed_area(pts):
    return Fraction(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])), 2)


def _num(v) -> str:
    """A number for a figure: whole, or a fraction a/b, with a minus sign that reads as one."""
    v = Fraction(v).limit_denominator(1000)
    s = str(abs(v.numerator)) if v.denominator == 1 else f"{abs(v.numerator)}/{v.denominator}"
    return ("−" if v < 0 else "") + s


def _sign_colour(v):
    return "blue" if v > 0 else "red"


# ---- a plane framed to its points

def _plane(points, room, high=30.0, low=5.0, clear=22, numbers=True, origin=True):
    """A plane that holds the points (and the origin, unless `origin=False`: an area does not depend
    on it), with a grid and numbers that stay readable."""
    pts = [tuple(float(v) for v in q) for q in points] + ([(0, 0)] if origin else [])
    x, y, s = fit(pts, room, high=high, low=low, clear=clear)
    step = tick_step(s)
    x = (math.floor(x[0] / step) * step, math.ceil(x[1] / step) * step)
    y = (math.floor(y[0] / step) * step, math.ceil(y[1] / step) * step)
    f = Plane(x, y, scale=s, pad=22)
    f.grid(step).axes()
    if numbers:
        f.numbers(step)
    return f


def _axes_of(f):
    """The two axes as segments, for `place(avoid=...)`: a label that crosses one is hard to read."""
    return [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))]


def _names(f, pts, names, colour, avoid, r=3.4, hollow=False, inside=()):
    for q in pts:
        f.point(q, color=colour, r=r, hollow=hollow)
    for q, name in zip(pts, names):
        f.label(q, name, colour, **f.place(q, name, avoid, inside=inside))


BELOW = [(1, 0), (2, 0), (2, 1)]


# ---- the overview

def overview(p, lang="en"):
    """An example warp: a picture with three matched points, and the picture after the warp, the
    matches landed on 1', 2', 3'. Straight lines stay straight and parallel ones parallel."""
    w = _words(lang)
    G = [EX_A[0] + [EX_T[0]], EX_A[1] + [EX_T[1]]]
    panels = []
    for k in range(2):
        f = Plane(x=(-4, 4), y=(-3.2, 3.2), scale=26, pad=10)
        move = (lambda q: _apply(G, q)) if k else (lambda q: q)
        frame = [move(q) for q in EX_FRAME]
        f.polygon(frame, "gray", opacity=0.07, width=1.4)
        f.polygon([move(q) for q in EX_LETTER], "purple", opacity=0.2, width=1.4)
        pts = [move(q) for q in EX_MATCHES]
        names = ["1'", "2'", "3'"] if k else ["1", "2", "3"]
        colour = "green" if k else "ink"
        letter = [move(q) for q in EX_LETTER]
        edges = list(zip(frame, frame[1:] + frame[:1])) + list(zip(letter, letter[1:] + letter[:1]))
        _names(f, pts, names, colour, edges)
        panels.append(f)
    return row(*panels, between="→", captions=[w["source"], w["output"]], gap=48)


# ---- checkpoint 1: three matches

def _matches(src, dst, Q=None, lang="en"):
    """Two panels, each framed to its own points: the source points (ink, 1 to 3), with Q as a hollow
    orange point when it is given, and the points where they land in the output (green, 1' to 3')."""
    w = _words(lang)
    src, dst = [tuple(q) for q in src], [tuple(q) for q in dst]
    left = _plane(src + ([tuple(Q)] if Q else []), 230, high=30, low=8, clear=20)
    _names(left, src, ["1", "2", "3"], "ink", src + ([tuple(Q)] if Q else []) + _axes_of(left))
    if Q:
        _names(left, [tuple(Q)], ["Q"], "orange", src + [tuple(Q)] + _axes_of(left), r=4, hollow=True)
    right = _plane(dst, 260, high=30, low=6, clear=20)
    _names(right, dst, ["1'", "2'", "3'"], "green", dst + _axes_of(right))
    return row(left, right, between="→", captions=[w["source"], w["output"]], gap=56)


def your_matches(p, lang="en"):
    return _matches(p["src"], p["dst"], lang=lang)


def lu_product(p, lang="en"):
    """L times U is K: the multipliers in L (orange) sit where U has the zeros they made; the pivots
    of U are blue."""
    L, U = _lu(p["K"])
    left = matrix(L, fills={c: "orange" for c in BELOW}, dim=[(0, 1), (0, 2), (1, 2)])
    pivots = [(k, k) for k in range(3)]
    mid = matrix(U, fills={c: "blue" for c in pivots}, strong=pivots, dim=BELOW)
    right = matrix(p["K"])
    return row(left, mid, right, between=["·", "="], gap=40, captions=["$L$", "$U$", "$K$"])


def row_levels(p, lang="en"):
    """The source plane with three lines of the row found: on each, x' (or y') has one value, the one
    of a match, and the source point of that match sits on it."""
    col = "xy".index(p["which"])
    a, b, t = p["G"][col]
    name = "x'" if col == 0 else "y'"
    src = [tuple(q) for q in p["src"]]
    f = _plane(src, 300, high=34, low=10, clear=40)
    values = sorted(set(p["rhs"]))
    segs = []
    for v in values:
        f.line_abc((a, b, t - v), "gray", width=1.3)
        segs.append(f.visible_abc((a, b, t - v)))
    avoid = [q for q in segs if q] + src + _axes_of(f)
    for q in src:
        f.point(q, color="ink", r=3.6)
    for q, v in zip(src, p["rhs"]):
        text = f"{name} = {_num(v)}"
        f.label(q, text, "green", **f.place(q, text, avoid))
    return f


# ---- checkpoint 2: a box

def your_box(p, lang="en"):
    """The box, its corners numbered in the order of the list, an arrow along each edge in that order."""
    box = [tuple(q) for q in p["box"]]
    f = _plane(box, 300, high=30, low=10, clear=20)
    edges = f.cycle(box, "gray", opacity=0.1)
    _names(f, box, ["1", "2", "3", "4"], "ink", edges, inside=[box])
    return f


def box_and_image(p, lang="en"):
    """The box and the parallelogram the warp makes of it, corners in the same order, each filled by
    the sign of its signed area."""
    w = _words(lang)
    box = [tuple(q) for q in p["box"]]
    image = [_apply(p["G"], q) for q in box]
    panels, caps = [], []
    for pts, room, origin in ((box, 220, True), (image, 280, False)):
        area = _signed_area(pts)
        f = _plane(pts, room, high=30, low=2, clear=20, origin=origin)
        edges = f.cycle(pts, _sign_colour(area), opacity=0.2)
        _names(f, pts, ["1", "2", "3", "4"], "ink", edges, inside=[pts])
        panels.append(f)
        caps.append(w["signed"].format(v=_num(area)))
    return row(*panels, between="→", captions=caps, gap=56)


def zoom_square(p, lang="en"):
    """The unit square (gray, dashed) and the square the scaling makes of it, both cut into the same
    small cells (1/d on a side for the factor n/d): the scaled square holds c^2 times as many."""
    c = Fraction(*p["zoom"])
    cell = Fraction(1, c.denominator)
    side = max(float(c), 1.0)
    scale = 150 / side
    edge = side + 30 / scale  # room in pixels past the square, for the names of the axes
    f = Plane(x=(-14 / scale, edge), y=(-14 / scale, edge), scale=scale, pad=16)
    f.axes()
    f.polygon([(0, 0), (c, 0), (c, c), (0, c)], "purple", opacity=0.2, width=1.6)
    big = max(c, Fraction(1))
    k = cell
    while k < big:  # the cells, inside the larger of the two squares
        f.segment((k, 0), (k, big), "purple" if k < c else "gray", width=0.8)
        f.segment((0, k), (big, k), "purple" if k < c else "gray", width=0.8)
        k += cell
    f.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "gray", opacity=0, width=1.6, dashed=True)
    return f


# ---- checkpoint 3: an output pixel

def _pixel_cell(f, w):
    """The pixel w as a shaded cell of one unit around its point."""
    x, y = w
    f.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], "green",
              opacity=0.35, width=1.2)


def your_pixel(p, lang="en"):
    """The output: where the three matches landed (green, 1' to 3'), and the pixel w."""
    dst = [tuple(q) for q in p["dst"]]
    w = tuple(p["pixel"])
    f = _plane(dst + [w], 320, high=30, low=6, clear=20)
    _pixel_cell(f, w)
    _names(f, dst, ["1'", "2'", "3'"], "green", [w] + dst)
    f.label(w, "w", "green", **f.place(w, "w", dst))
    return f


def way_back(p, lang="en"):
    """From the pixel w: take t off (teal), then undo A (purple), to the source point z."""
    w = tuple(p["pixel"])
    z, m = _source_of(p["G"], w)
    z, m = tuple(float(v) for v in z), tuple(float(v) for v in m)
    f = _plane([w, m, z], 330, high=55, low=6, clear=26)
    f.arrow(w, m, "teal", width=2.2)
    f.arrow(m, z, "purple", width=2.2)
    avoid = [(w, m), (m, z)]
    for a, b, text, colour in ((w, m, "-t", "teal"), (m, z, "A^{-1}", "purple")):
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        f.label(mid, text, colour, **f.place(mid, text, avoid, dist=10))
    for at, name, colour in ((w, "w", "green"), (m, "w - t", "gray"), (z, "z", "ink")):
        f.point(at, color=colour, r=3.8)
        f.label(at, name, colour, **f.place(at, name, avoid + [w, m, z]))
    return f


# ---- checkpoint 4: a second estimate

def _flat(p):
    """The numbers of a flat estimate F = [H | h]: the line of its outputs, the point it reaches on
    the asked column or row, and the lines of the source points sent there and to P."""
    s = p["second"]
    F = [[Fraction(v) for v in r] for r in s["F"]]
    H, h = [r[:2] for r in F], [r[2] for r in F]
    u = (H[0][0], H[1][0])                      # every output is h plus a multiple of u
    i = 0 if s["line"] == "column" else 1
    lam = (s["at"] - h[i]) / u[i]
    reached = (h[0] + lam * u[0], h[1] + lam * u[1])
    # the source points sent to a point w solve row 1 of H z = w - h (row 2 says the same)
    r0 = 0 if H[0][0] != 0 else 1
    row_ = H[r0]
    sources = lambda w: (row_[0], row_[1], -(w[r0] - h[r0]))
    P = tuple(Fraction(v) for v in s["P"])
    on_line = (P[0] - h[0]) * u[1] == (P[1] - h[1]) * u[0]
    pin = "xy".index(s["pin"])
    a, b, c = sources(reached)
    if pin == 1:
        member = ((-c - b * s["pin_value"]) / a, Fraction(s["pin_value"]))
    else:
        member = (Fraction(s["pin_value"]), (-c - a * s["pin_value"]) / b)
    return {"h": tuple(h), "u": u, "reached": reached, "P": P, "on_line": on_line, "i": i,
            "to_reached": sources(reached), "to_P": sources(P) if on_line else None, "member": member}


def _given_line(f, s):
    """The column x = at or the row y = at of the output, gray and dashed, with its name."""
    at = s["at"]
    if s["line"] == "column":
        a, b = (at, f.y0), (at, f.y1)
        text, spot = f"x = {at}", (at, f.y1 - 0.9 * (f.y1 - f.y0) / 10)
    else:
        a, b = (f.x0, at), (f.x1, at)
        text, spot = f"y = {at}", (f.x1 - 0.9 * (f.x1 - f.x0) / 10, at)
    f.segment(a, b, "gray", width=1.4, dashed=True)
    return (a, b), text, spot


def your_output(p, lang="en"):
    """The output of the flat estimate: the point P and the column or row the page names."""
    s = p["second"]
    P = tuple(s["P"])
    at = s["at"]
    near = (at, P[1]) if s["line"] == "column" else (P[0], at)
    room = [(min(P[0], near[0]) - 3, min(P[1], near[1]) - 3), (max(P[0], near[0]) + 3, max(P[1], near[1]) + 3)]
    f = _plane([P, near] + room, 300, high=30, low=8, clear=26)
    seg, text, spot = _given_line(f, s)
    f.point(P, color="orange", r=4)
    f.label(P, "P", "orange", **f.place(P, "P", [seg]))
    f.label(spot, text, "gray", **f.place(spot, text, [seg, P]))
    return f


def flat_estimate(p, lang="en"):
    """Left, the source: the source points that F sends to the reached point (a green line through the
    one asked for) and, when P is reached, those it sends to P (orange). Right, the output: every
    output of F on the purple line; P on it or off it; the given column or row and the point reached."""
    s = p["second"]
    d = _flat(p)
    h, u, reached, P = d["h"], d["u"], d["reached"], d["P"]
    fl = lambda q: tuple(float(v) for v in q)
    # the output
    out = _plane([fl(h), fl(reached), fl(P)], 260, high=30, low=4, clear=22)
    out.line(fl(h), fl((h[0] + u[0], h[1] + u[1])), "purple", width=2)
    seg, text, spot = _given_line(out, s)
    lu = out.visible(fl(h), fl((h[0] + u[0], h[1] + u[1])))
    avoid = [seg] + ([lu] if lu else [])
    out.point(fl(P), color="orange", r=4.2, hollow=not d["on_line"])
    out.point(fl(reached), color="green", r=4)
    name = f"({_num(reached[0])}, {_num(reached[1])})"
    out.label(fl(P), "P", "orange", **out.place(fl(P), "P", avoid + [fl(reached)]))
    out.label(fl(reached), name, "green", **out.place(fl(reached), name, avoid + [fl(P)]))
    out.label(spot, text, "gray", **out.place(spot, text, avoid + [fl(P), fl(reached)]))
    # the source
    m = fl(d["member"])
    pts = [m]
    a, b, c = d["to_reached"]
    if d["to_P"]:
        a2, b2, c2 = d["to_P"]
        n2 = a2 * a2 + b2 * b2
        pts.append(fl((-a2 * c2 / n2, -b2 * c2 / n2)))
    pts += [(m[0] - 3, m[1] - 3), (m[0] + 3, m[1] + 3)]
    src = _plane(pts, 260, high=30, low=6, clear=40)
    src.line_abc((float(a), float(b), float(c)), "green", width=2)
    lines = []
    if d["to_P"]:
        src.line_abc((float(a2), float(b2), float(c2)), "orange", width=2)
    for l in ([d["to_reached"]] + ([d["to_P"]] if d["to_P"] else [])):
        seg2 = src.visible_abc(fl(l))
        if seg2:
            lines.append(seg2)
    src.point(m, color="green", r=4)
    name = f"({_num(d['member'][0])}, {_num(d['member'][1])})"
    src.label(m, name, "green", **src.place(m, name, lines + _axes_of(src)))
    return row(src, out, between="→", gap=56, captions=[_words(lang)["source"], _words(lang)["output"]])


def your_second_matches(p, lang="en"):
    s = p["second"]
    return _matches(s["src"], s["dst"], s["Q"], lang=lang)


def points_on_line(p, lang="en"):
    """The three source points and Q on their line, the line whose three numbers are the null space."""
    s = p["second"]
    src = [tuple(q) for q in s["src"]]
    Q = tuple(s["Q"])
    n = p["show"]["second"]["null"]
    f = _plane(src + [Q], 300, high=34, low=10, clear=22)
    f.line_abc(n, "green", width=2)
    avoid = [f.visible_abc(n)] + src + [Q] + _axes_of(f)
    _names(f, src, ["1", "2", "3"], "ink", avoid)
    _names(f, [Q], ["Q"], "orange", avoid, r=4, hollow=True)
    return f


# ---- the last page

def triangle_areas(p, lang="en"):
    """The triangle of the three source points and that of their landing points, in the order of the
    matches, each filled by the sign of its signed area: det A times the first is the second."""
    w = _words(lang)
    panels, caps = [], []
    for pts, names, colour in ((p["src"], ["1", "2", "3"], "ink"), (p["dst"], ["1'", "2'", "3'"], "green")):
        pts = [tuple(q) for q in pts]
        area = _signed_area(pts)
        f = _plane(pts, 240, high=34, low=5, clear=20, origin=False)
        edges = f.cycle(pts, _sign_colour(area), opacity=0.2)
        _names(f, pts, names, colour, edges, inside=[pts])
        panels.append(f)
        caps.append(w["signed"].format(v=_num(area)))
    return row(*panels, between="→", captions=caps, gap=56)
