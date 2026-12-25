"""Figures of linear-systems-gate (D-020).

One warp per attempt, drawn the same way on every page of a variant. Pictures are squared paper,
y up, coordinates counted from the centre of each image. One colour for one role: ink is a point of
the source (the matches 1, 2, 3, a source point z) and, dashed, a given column or row; green a point of the
output (where the matches land, 1', 2', 3'; the pixel w; the one point a flat estimate reaches on
the asked column or row, and the source points sent there); a filled area is blue when its signed
area is positive and red when it is negative, as in *Undoing a Warp*; teal is the shift t; purple
what is derived (A^-1 on the way back, the line every output of a flat estimate lies on); orange
the point P or Q a question names, and the source points sent to P; gray what
only helps (the box of a brief, the point w - t). Matrices are `draw.matrix` grids of cells: a
pivot `strong` (blue), a multiplier orange, a finished part `dim`, the columns that span (those
with a pivot) in a blue band. Sources and outputs that need
their own scale are two panels side by side (`row(..., between="→")`), each framed to its points.

A gate checks, so its briefs draw the givens only: the three matches, the box and the order of its
corners, the output pixel among the landing points, the output point P and the column or row a
question names, three source points on one line (without that line). Never L, a row of the warp,
a determinant or a signed area, the inverse, a source point, or a line that a basis gives; in
checkpoint 5 three source points (without their line, and without an x') or an output column in a
frame that is the same for every k. The after
pages draw what the answer means. No widget: the briefs belong to a gate, and the after pages need
none.

`show` works out what the after page of checkpoint 5 writes (`fifth`); the older pages take theirs
from the variant itself (`show` in variants.py), which stays as it was locked.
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
           "signed": "signed area {v}", "eliminated": "after elimination"},
    "vi": {"source": "ảnh nguồn", "output": "ảnh ra",
           "signed": "diện tích có dấu {v}", "eliminated": "sau phép khử"},
}


def _words(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- arithmetic, in fractions (the same steps as the pages; nothing is read from ref.py)

def _apply(G, q):
    return tuple(G[r][0] * q[0] + G[r][1] * q[1] + G[r][2] for r in range(2))


def _det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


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
    """The column x = at or the row y = at of the output, in dashed ink (gray would vanish on an axis),
    with its name."""
    at = s["at"]
    if s["line"] == "column":
        a, b = (at, f.y0), (at, f.y1)
        text, spot = f"x = {at}", (at, f.y1 - 0.9 * (f.y1 - f.y0) / 10)
    else:
        a, b = (f.x0, at), (f.x1, at)
        text, spot = f"y = {at}", (f.x1 - 0.9 * (f.x1 - f.x0) / 10, at)
    f.segment(a, b, "ink", width=1.8, dashed=True)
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
    f.label(spot, text, "ink", **f.place(spot, text, [seg, P]))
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
    out.label(spot, text, "ink", **out.place(spot, text, avoid + [fl(P), fl(reached)]))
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


# ---- checkpoint 5: a third frame

def _echelon(M):
    """What elimination leaves of a matrix, and its pivot cells: column by column from the left, the
    first entry that is not zero is exchanged up and clears what is under it."""
    U = [[Fraction(v) for v in r] for r in M]
    cells = []
    for c in range(len(U[0])):
        r = len(cells)
        if r == len(U):
            break
        i = next((i for i in range(r, len(U)) if U[i][c] != 0), None)
        if i is None:
            continue
        U[r], U[i] = U[i], U[r]
        for i in range(r + 1, len(U)):
            m = U[i][c] / U[r][c]
            U[i] = [x - m * y for x, y in zip(U[i], U[r])]
        cells.append((r, c))
    return U, cells


def _tex(v) -> str:
    """LaTeX of a fraction for the text: 3, -\\tfrac{2}{5}."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _br(v) -> str:
    """A number as a factor or a term: a negative one in brackets."""
    return rf"\left({_tex(v)}\right)" if Fraction(v) < 0 else _tex(v)


def _minus(name: str, v) -> str:
    """`name - v` with the sign worked in: k - 5, k + 20."""
    v = Fraction(v)
    return f"{name} {'-' if v >= 0 else '+'} {_tex(abs(v))}"


def _fifth(p):
    """The numbers of checkpoint 5, in fractions: the eliminated matrix and its pivots, the columns
    that span, and the k that is reached with the steps that lead to it."""
    third = p["third"]
    M = third["matrix"]
    U, cells = _echelon(M)
    cols = [c for _, c in cells]
    out = {"M": M, "U": U, "cells": cells, "cols": cols,
           "basis": [[r[c] for r in M] for c in cols], "left": [[r[c] for r in U] for c in cols],
           "ratio": Fraction(M[0][1], M[0][0])}
    if p["case"] == "landings":             # three source points on one line
        b1, b2 = third["rhs"][:2]
        l21, l31 = Fraction(M[1][0], M[0][0]), Fraction(M[2][0], M[0][0])
        t = Fraction(M[2][0] - M[0][0], M[1][0] - M[0][0])
        out.update(b=(b1, b2), l21=l21, l31=l31, t=t, z2=b2 - l21 * b1, k=b1 + t * (b2 - b1))
    else:                                    # a flat estimate
        at = third["at"]
        h = (M[0][2], M[1][2])
        alpha = Fraction(at - h[0], M[0][0])
        out.update(at=at, h=h, alpha=alpha, k=h[1] + alpha * M[1][0])
    return out


def show(p, lang="en"):
    """What the after page of checkpoint 5 writes, as LaTeX. Nothing here is part of the variant."""
    if not p or "third" not in p:
        return {}
    d = _fifth(p)
    tex = lambda v: [tex(x) for x in v] if isinstance(v, (list, tuple)) else _tex(v)
    out = {"U": tex(d["U"]), "ratio": _tex(d["ratio"]), "basis": tex(d["basis"]), "left": tex(d["left"]),
           "k": _tex(d["k"])}
    if p["case"] == "landings":
        b1, b2 = d["b"]
        out.update(
            z=[_tex(b1), _tex(d["z2"]), _minus("k", d["k"])], last=_minus("k", d["k"]), t=_tex(d["t"]),
            work=rf"{_tex(b1)} + {_br(d['t'])} \cdot \left({_tex(b2)} - {_br(b1)}\right)")
    else:
        h, M = d["h"], d["M"]
        out.update(
            h=[h[0], h[1]], u=[M[0][0], M[1][0]], alpha=_tex(d["alpha"]),
            first=rf"{_tex(h[0])} + \alpha \cdot {_br(M[0][0])} = {d['at']}",
            work=rf"{_tex(h[1])} + {_br(d['alpha'])} \cdot {_br(M[1][0])}")
    return {"fifth": out}


def third_points(p, lang="en"):
    """The three source points of the third frame (ink, 1 to 3): the givens, without their line."""
    src = [tuple(q) for q in p["third"]["src"]]
    f = _plane(src, 300, high=30, low=10, clear=22)
    _names(f, src, ["1", "2", "3"], "ink", src + _axes_of(f))
    return f


TALL = 16      # the frame of the brief reaches this far up and down, whatever k is (it is 15 at most)


def third_column(p, lang="en"):
    """The output, and the column x = at of the question (dashed). The frame is as tall for every
    variant, so it says nothing about where on the column the estimate lands."""
    at = p["third"]["at"]
    f = Plane((min(0, at) - 8, max(0, at) + 8), (-TALL, TALL), scale=9, pad=22)
    f.grid(4).axes()
    f.numbers(4)
    _column(f, at)
    return f


def pivot_columns(p, lang="en"):
    """The matrix and what elimination leaves of it: the pivots (blue, strong) are in columns 1 and
    3, and those columns of the matrix itself (blue bands) are a basis of its column space."""
    d = _fifth(p)
    name = "$K$" if p["case"] == "landings" else "$T$"
    left = matrix(d["M"], cell=(52, 44), cols={c: "blue" for c in d["cols"]})
    zero_rows = [(i, j) for i in range(len(d["cells"]), 3) for j in range(3)]
    right = matrix(d["U"], cell=(52, 44), fills={c: "blue" for c in d["cells"]}, strong=d["cells"], dim=zero_rows)
    return row(left, right, between="→", gap=48, captions=[name, _words(lang)["eliminated"]])


def _beside_line(f, at, text, normal, others=(), lines=()):
    """Where the label of a point on a slanted line goes, as `offset` and `anchor` for `label`: on one
    of the two sides of the line, off it at a right angle and running away from it, or straight above
    or below the point (a little aside, too), so far that its box stays off the line. Of these spots,
    the nearest one that is clearest of the other points (`others`), of other segments (`lines`) and of
    the labels placed before, and then of the axes. `normal` is a unit normal of the line on the page
    (y down). `Plane.place` has eight fixed directions, and on a flat line near the centre all its
    clear ones lie across an axis; the box goes where `place` keeps its own, so later labels stay off
    this one."""
    X, Y = f.px(at)
    ox, oy = f.px((0, 0))
    w, h = 7.6 * len(text.replace("_", "")) + 4, 16.0
    taken = f.__dict__.setdefault("_taken", [])
    points = [f.px(q) for q in others]
    dots = list(points)
    for a, b in lines:
        (x0, y0), (x1, y1) = f.px(a), f.px(b)
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 5))
        dots += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n + 1)]

    def gap(box, other):
        dx = max(other[0] - box[2], box[0] - other[2], 0)
        dy = max(other[1] - box[3], box[1] - other[3], 0)
        return math.hypot(dx, dy)

    spots = []                                                   # (x, y, anchor), from the point
    for dist in (14, 26):
        for nx, ny in (normal, (-normal[0], -normal[1])):
            side = 1 if nx > 0 else -1
            spots.append((side * max(abs(nx) * dist, 7), ny * dist, "start" if nx > 0 else "end"))   # sideways by 7 px at least
    slope = -normal[0] / normal[1] if abs(normal[1]) > 0.7 else None
    if slope is not None:                                        # a flat line: above and below it there is room
        for aside in (0, 10, -10, 20, -20):
            for side in (1, -1):
                spots.append((aside, slope * aside + side * (abs(slope) * w / 2 + h / 2 + 5), "middle"))

    best = None
    for dx, dy, anchor in spots:
        x0 = X + dx - {"start": 0, "middle": w / 2, "end": w}[anchor]
        box = (x0, Y + dy - h / 2, x0 + w, Y + dy + h / 2)
        hard = min([gap(box, b) or -30 for b in taken] + [gap(box, (x, y, x, y)) for x, y in dots]
                   + [box[0] - 3, box[1] - 3, f.width - 3 - box[2], f.height - f.pad - box[3]])
        own = gap(box, (X, Y, X, Y))
        # a label along the x axis is struck through, one across the y axis only cut once
        along, across = gap(box, (0, oy, f.width, oy)), gap(box, (ox, 0, ox, f.height))
        score = min(hard, 8.0) + 0.5 * min(along, 8.0) + 0.2 * min(across, 8.0)
        if own + 6 > min([gap(box, (x, y, x, y)) for x, y in points] + [99.0]):   # it would read as the other point's
            score -= 20
        if best is None or score > best[0] + 1e-9:
            best = (score, box, (dx, dy), anchor)
    taken.append(best[1])
    return {"offset": best[2], "anchor": best[3]}


def _normal(f, a, b):
    """A unit normal, on the page, of the line through the points a and b."""
    (x0, y0), (x1, y1) = f.px(a), f.px(b)
    length = math.hypot(x1 - x0, y1 - y0)
    return ((y1 - y0) / length, -(x1 - x0) / length)


def _column(f, at, top=True):
    """The output column x = at in dashed ink, and its name beside one of its ends, on the side
    away from the y axis. Returns the segment."""
    a, b = (at, f.y0), (at, f.y1)
    f.segment(a, b, "ink", width=1.8, dashed=True)
    X, Y = f.px(b if top else a)
    text = f"x = {at}"
    w, dx = 7.6 * len(text) + 4, (9 if at > 0 else -9)
    y = Y + (16 if top else -16)
    f.label((at, f.y1 if top else f.y0), text, "ink", offset=(dx, 16 if top else -16), anchor="start" if at > 0 else "end")
    f.__dict__.setdefault("_taken", []).append((X + dx - (0 if at > 0 else w), y - 8, X + dx + (w if at > 0 else 0), y + 8))
    return (a, b)


def along_the_line(p, lang="en"):
    """The three source points on their line through the centre (green), each with its x'; the
    third one is the k that the system reaches."""
    d = _fifth(p)
    src = [tuple(q) for q in p["third"]["src"]]
    f = _plane(src, 420, high=30, low=9, clear=72)       # room for a label beside the outermost points
    f.line((0, 0), src[0], "green", width=2)
    values = list(d["b"]) + [d["k"]]
    for q in src:
        f.point(q, color="ink", r=3.6)
    normal = _normal(f, (0, 0), src[0])
    for i, q in enumerate(src):
        text = f"x'_{i + 1} = {_num(values[i])}"
        f.label(q, text, "green" if i == 2 else "ink", **_beside_line(f, q, text, normal, [o for o in src if o != q]))
    return f


def reached_line(p, lang="en"):
    """The output: every point the flat estimate reaches is on the purple line, which starts from
    the last column of T (purple point); the column x = at (dashed) meets it in one point (green)."""
    d = _fifth(p)
    fl = lambda q: tuple(float(v) for v in q)
    h, reached = fl(d["h"]), (float(d["at"]), float(d["k"]))
    for clear in (72, 90, 110):                       # the first frame whose axis names the line does not run through
        f = _plane([h, reached], 400, high=30, low=5, clear=clear)
        (x0, y0), (x1, y1) = (f.px(q) for q in f.visible(h, reached))
        dots = [(x0 + (x1 - x0) * i / 80, y0 + (y1 - y0) * i / 80) for i in range(81)]
        if all(math.hypot(x - n[0], y - n[1]) > 14 for n in f._axis_names() if n for x, y in dots):
            break
    f.line(h, reached, "purple", width=2)
    column = _column(f, d["at"], top=reached[1] < (f.y0 + f.y1) / 2)      # its name at the end far from the point
    f.point(h, color="purple", r=3.6)
    f.point(reached, color="green", r=4)
    normal = _normal(f, h, reached)
    name = f"({_num(d['at'])}, {_num(d['k'])})"
    start = f"({_num(d['h'][0])}, {_num(d['h'][1])})"
    f.label(reached, name, "green", **_beside_line(f, reached, name, normal, [h], [column]))
    f.label(h, start, "purple", **_beside_line(f, h, start, normal, [reached], [column]))
    return f
