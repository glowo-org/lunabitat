"""Figures of orthogonality-gate (D-020).

One marker per attempt, and one colour for one role on every page: blue is the marker's first edge
(e_1 in the image, a_1 and q_1 in space, the axis x_m), orange its second edge (e_2, a_2, q_2, y_m),
teal the normal of its face (q_1 x q_2, z_m); the second marker's edges f_1, f_2 take the same two
colours. Green is a point or a vector that is carried from one set of coordinates to another (the
pixel q, the cross, the vector w, the point P). Purple is something derived: the picture after the
map, the part that Gram-Schmidt takes away. Gray marks guides, what was there before a map, and the
camera with its axes.

Images are drawn with y down. A scene of space is drawn in the coordinates of one frame, the
camera's or the marker's, and the caption says which. Camera coordinates (x right, y down, z
forward) are put on the page with x towards the reader, z to the right and y down the page; marker
coordinates as in textbooks, with the normal of the face up the page.

A gate checks, so its briefs draw the givens only: the corner and the edges (or the three reported
corners) and the pixel q, never the grid of the marker or the cross; the two markers, never w in
pixels; a_1 and a_2, never a q; the scene in the frame the pose is given in, never in the other
one. The after pages draw what the answer means. No widget.

Fixed numbers, which no variant has: the marker of the overview (EX_*; its edges are not whole).
"""
import math
from fractions import Fraction

from draw import Camera, Plane, Space, canvas, fit, row, tick_step

EX_O, EX_E1, EX_E2 = (1.5, 3.9), (2.9, 0.7), (0.8, -2.2)  # the overview's marker in the image
EX_BITS = ["1011", "0100", "1101", "0010"]                # its pattern: four rows of four cells inside a dark border
FLAG = [(0.22, 0.18), (0.22, 0.82), (0.72, 0.82), (0.72, 0.55), (0.4, 0.55), (0.4, 0.18)]  # a picture on the marker
LINE = "#a9c1f5"    # the line along a_1: a light blue under the blue arrows
SHEET = "#6b7280"   # the sheet the marker is printed on
AXES = ("blue", "orange", "teal")
WORDS = {
    "en": {"printed": "the marker as it is printed", "seen": "the marker in the image",
           "on_e": "on the grid of $e_1$, $e_2$", "on_f": "on the grid of $f_1$, $f_2$",
           "whole": "your two vectors", "units": "the columns of $R$, much larger",
           "scene": "in marker coordinates", "sensor": "$P$ in camera coordinates"},
    "vi": {"printed": "tấm đánh dấu khi in ra", "seen": "tấm đánh dấu trong ảnh",
           "on_e": "trên lưới của $e_1$, $e_2$", "on_f": "trên lưới của $f_1$, $f_2$",
           "whole": "hai vectơ của bạn", "units": "các cột của $R$, phóng to nhiều lần",
           "scene": "trong toạ độ tấm đánh dấu", "sensor": "$P$ trong toạ độ máy ảnh"},
}


def _words(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- arithmetic, in fractions (the same steps as the pages; nothing is read from ref.py)

def _dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def _T(A):
    return [list(r) for r in zip(*A)]


def _add(u, v):
    return [a + b for a, b in zip(u, v)]


def _sub(u, v):
    return [a - b for a, b in zip(u, v)]


def _scale(c, v):
    return [c * x for x in v]


def _cols(*columns):
    return [list(r) for r in zip(*columns)]


def _inv2(M):
    (a, b), (c, d) = M
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def _root(q):
    q = Fraction(q)
    n, d = math.isqrt(q.numerator), math.isqrt(q.denominator)
    assert n * n == q.numerator and d * d == q.denominator, "a length that is not a fraction"
    return Fraction(n, d)


def _fl(v):
    return tuple(float(x) for x in v)


def _marker(p):
    """Checkpoint 1 in numbers: the corner, the edges, E and its inverse, the way to q, the
    coordinates of q, the marker point and its pixel."""
    o, e1, e2 = p["o"], p["e1"], p["e2"]
    E = _cols(e1, e2)
    d = _sub(p["q"], o)
    at = [Fraction(v) for v in p["at"]]
    return {"o": o, "e1": e1, "e2": e2, "E": E, "Einv": _inv2(E), "d": d, "c": _apply(_inv2(E), d), "at": at,
            "pixel": _add(o, _apply(E, at)), "corners": [o, _add(o, e1), _add(_add(o, e1), e2), _add(o, e2)]}


def _maps(p):
    """Checkpoint 2 in numbers: the map on the marker and on pixel offsets, and the vector w."""
    m = _marker(p)
    E, Einv, D = m["E"], m["Einv"], p["map"]["D"]
    F = _cols(p["f1"], p["f2"])
    pix = _apply(E, p["w"])
    return {**m, "D": D, "ED": _mul(E, D), "M": _mul(_mul(E, D), Einv), "other": _mul(_mul(Einv, D), E),
            "F": F, "Finv": _inv2(F), "pix": pix, "c2": _apply(_inv2(F), pix)}


def _frame(p):
    """Checkpoint 3 in numbers: Gram-Schmidt on a1, a2, exactly, and the rotation as N / den."""
    a1, a2 = p["a1"], p["a2"]
    t11 = _root(_dot(a1, a1))
    q1 = [Fraction(x) / t11 for x in a1]
    t12 = _dot(q1, a2)
    part = _scale(t12, q1)
    u2 = _sub(a2, part)
    t22 = _root(_dot(u2, u2))
    q2 = [x / t22 for x in u2]
    q3 = _cross(q1, q2)
    den = max(v.denominator for v in q1 + q2 + q3)
    N = [[int(c[i] * den) for c in (q1, q2, q3)] for i in range(3)]
    return {"a1": a1, "a2": a2, "t11": t11, "t12": t12, "t22": t22, "q1": q1, "part": part, "u2": u2, "q2": q2,
            "q3": q3, "den": den, "N": N, "R": _cols(q1, q2, q3)}


def _pose(p):
    """Checkpoint 4 in numbers: the rotation, the marker's corner t in camera coordinates, the camera's
    place C in marker coordinates, and the point P in both."""
    g = _frame(p)
    R, Rt = g["R"], _T(g["R"])
    mode, v, P = p["pose"]["mode"], p["pose"]["v"], p["pose"]["P"]
    if mode == "into":
        t, C = v, [-x for x in _apply(Rt, v)]
    else:
        C, t = v, [-x for x in _apply(R, v)]
    X = _apply(Rt, _sub(P, t))
    whole = lambda w: [int(x) for x in w]
    return {**g, "Rt": Rt, "mode": mode, "v": v, "P": P, "t": whole(t), "C": whole(C), "X": whole(X)}


# ---- words and numbers

def _num(v) -> str:
    """A number for a label inside a figure: whole, or a/b."""
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def _times(n, name: str) -> str:
    """The label of n edges along `name`: e_1, -e_1, 3e_1, 5/2 e_1."""
    n = Fraction(n)
    if abs(n) == 1:
        return ("-" if n < 0 else "") + name
    return _num(n) + ("" if n.denominator == 1 else "\\,") + name


def _pair(v) -> str:
    return "(" + ", ".join(_num(t) for t in v) + ")"


def _plain(v):
    v = Fraction(v)
    return int(v) if v.denominator == 1 else float(v)


def _tex(v):
    """A fraction as the pages show it: a whole number as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    return [_texs(r) for r in v] if isinstance(v, (list, tuple)) else _tex(v)


def _br(v) -> str:
    """A number as a factor: a negative one in brackets."""
    return f"({_tex(v)})" if Fraction(v) < 0 else str(_tex(v))


def _column(v) -> str:
    return r"\begin{bmatrix} " + r" \\ ".join(str(_tex(t)) for t in v) + r" \end{bmatrix}"


def _combo(coefficients, names, lead: bool = False) -> str:
    """LaTeX of c1 n1 + c2 n2 + ...: `3\\,e_1 - \\tfrac{1}{2}\\,e_2`; a coefficient 1 is left out and a
    term with 0 dropped. `lead`: a sign before the first term too (the sum goes on from something)."""
    out = ""
    for c, name in zip(coefficients, names):
        c = Fraction(c)
        if c == 0:
            continue
        if out or lead:
            out += " - " if c < 0 else " + "
        elif c < 0:
            out += "-"
        out += ("" if abs(c) == 1 else str(_tex(abs(c))) + r"\,") + name
    return out or "0"


def _products(us, vs) -> str:
    """`3 \\cdot 2 + (-1) \\cdot 5`: a sum of products written out."""
    return " + ".join(rf"{_br(u)} \cdot {_br(v)}" for u, v in zip(us, vs))


def _squares(v) -> str:
    """The squares of the entries, added: a negative entry or a fraction in brackets."""
    return " + ".join(f"({_tex(x)})^2" if Fraction(x) < 0 or Fraction(x).denominator > 1 else f"{_tex(x)}^2" for x in v)


def _less(c, name: str) -> str:
    """" - c name" with the sign worked in: "- 3\\,q_1" or "+ 2\\,q_1"."""
    c = Fraction(c)
    size = "" if abs(c) == 1 else str(_tex(abs(c))) + r"\,"
    return ("- " if c > 0 else "+ ") + size + name


def _equation(coefficients, names, right) -> str:
    return _combo(coefficients, names).replace(r"\,", "") + f" = {_tex(right)}"


# ---- the image: planes with y down

def _names(f, items, avoid, dist=12, axes=None, inside=()):
    """Labels [(at, text, colour)], each placed clear of `avoid` and of the labels before it."""
    for at, text, colour in items:
        f.label(at, text, colour, **f.place(at, text, avoid, dist=dist, axes=axes, inside=inside))


def _mid(a, b):
    return tuple((float(s) + float(t)) / 2 for s, t in zip(a, b))


def _image(points, room: float = 380, high: float = 44, grid: bool = True, numbers: bool = True) -> Plane:
    """A part of the image around the points, y down, as large as `room` allows, with its pixel grid and
    (unless the picture is about vectors only) the pixel numbers along its edges."""
    x, y, s = fit([_fl(q) for q in points], room=room, high=high, low=12, clear=30)
    f = Plane(x, y, y_down=True, scale=s, pad=26 if numbers else 12)
    if grid:
        f.grid(1 if s >= 9 else tick_step(s))
    f.polygon([(x[0], y[0]), (x[1], y[0]), (x[1], y[1]), (x[0], y[1])], "light", opacity=0, width=1)  # its edge
    if numbers:
        f.axes()
        f.numbers(tick_step(s))
    return f


def _sides(corners):
    return list(zip(corners, corners[1:] + corners[:1]))


def _stops(start, runs):
    """The corners of the walk `Plane.walk(runs, start=start)` draws, for frames and for `place`."""
    out = [tuple(float(s) for s in start)]
    for n, v, *_ in runs:
        out.append(tuple(s + float(n) * t for s, t in zip(out[-1], v)))
    return out


def _pattern(f, to, bits, n: int = 6):
    """A marker of n by n cells with a dark border: `to(a, b)` is the place of its point (a, b), in
    edges from its corner; `bits` are the rows of its inner cells from the far side of the second edge
    to the near one."""
    f.polygon([to(0, 0), to(1, 0), to(1, 1), to(0, 1)], "ink", opacity=0.03, width=1.2)
    for i in range(n):
        for j in range(n):
            inner = 0 < i < n - 1 and 0 < j < n - 1
            if inner and bits[n - 2 - j][i - 1] == "0":
                continue
            a, b = i / n, j / n
            f.polygon([to(a, b), to(a + 1 / n, b), to(a + 1 / n, b + 1 / n), to(a, b + 1 / n)], "ink", opacity=0.72,
                      stroke=False)


def overview(p, lang="en"):
    """The example marker as it is printed, and as a far camera sees it: a parallelogram."""
    w = _words(lang)
    flat = Plane(x=(-0.3, 1.3), y=(-0.3, 1.3), scale=118, pad=8)
    _pattern(flat, lambda a, b: (a, b), EX_BITS)
    seen = Plane(x=(0, 6.2), y=(0.6, 5.2), y_down=True, scale=52, pad=8)
    seen.polygon([(0, 0.6), (6.2, 0.6), (6.2, 5.2), (0, 5.2)], "light", opacity=0, width=1)
    to = lambda a, b: (EX_O[0] + a * EX_E1[0] + b * EX_E2[0], EX_O[1] + a * EX_E1[1] + b * EX_E2[1])
    _pattern(seen, to, EX_BITS)
    for f, at in ((flat, lambda a, b: (a, b)), (seen, to)):
        gap = 0.09  # the two edges, drawn just outside the dark border
        f.arrow(at(0, -gap), at(1, -gap), "blue", width=2.8)
        f.arrow(at(-gap, 0), at(-gap, 1), "orange", width=2.8)
        f.point(at(-gap, -gap), color="ink", r=4)
        f.label(at(-gap, -gap), "o", "ink", offset=(-13, 9))  # below and left: clear of both arrows on both panels
    return row(flat, seen, between="→", gap=48, captions=[w["printed"], w["seen"]])


# ---- checkpoint 1: the marker in the image

def your_marker(p, lang="en"):
    """Checkpoint 1's brief: the corner and the two edges, or the three corners that are reported, and
    the pixel q. Neither the grid of the marker nor the cross."""
    m = _marker(p)
    o, e1, e2, corners, q = m["o"], m["e1"], m["e2"], m["corners"], p["q"]
    f = _image(corners + [q])
    f.polygon(corners, "gray", opacity=0.14, width=1.4)
    avoid = _sides(corners) + [q]
    if p["given"] == "edges":
        f.vector(e1, "blue", start=o, width=2.8).vector(e2, "orange", start=o, width=2.8)
        f.point(o, color="ink", r=4.5)
        items = [(_mid(o, corners[1]), "e_1", "blue"), (_mid(o, corners[3]), "e_2", "orange"), (o, "o", "ink")]
    else:
        items = []
        for at, name in zip((o, corners[1], corners[3]), ("p_0", "p_1", "p_2")):
            f.point(at, color="ink", r=4.5)
            items.append((at, name, "ink"))
    f.point(q, color="green", r=4.5)
    _names(f, items + [(q, "q", "green")], avoid + corners, inside=[corners])
    return f


def on_the_marker(p, lang="en"):
    """After checkpoint 1: the grid of the two edges, the walk from o to q, and the cross."""
    m = _marker(p)
    o, e1, e2, c, corners, cross, q = m["o"], m["e1"], m["e2"], m["c"], m["corners"], m["pixel"], p["q"]
    runs = [(c[0], e1, "blue", _times(c[0], "e_1")), (c[1], e2, "orange", _times(c[1], "e_2"))]
    stops = _stops(o, runs)
    f = _image(corners + stops + [cross], room=420, high=40, grid=False)
    f.sheet(e1, e2, start=o, opacity=0.3)
    f.polygon(corners, "gray", opacity=0.2, stroke=False)
    paths = list(zip(stops, stops[1:]))
    f.walk(runs, width=2.0, avoid=[o, _fl(cross)], start=o)
    f.point(o, color="ink", r=4.5)
    f.point(q, color="green", r=4.5)
    f.point(cross, color="green", r=5.5, hollow=True)
    _names(f, [(o, "o", "ink"), (q, "q", "green"), (_fl(cross), _pair(m["at"]), "green")], paths + [o, q, _fl(cross)])
    return f


# ---- checkpoint 2: a map given on the marker, and a second marker

def _plain_plane(points, room: float = 400, high: float = 34, scale: float | None = None) -> Plane:
    """Squared paper around the points, y down, each square a pixel: no axes and no numbers, for a
    picture of vectors, which have no place."""
    x, y, s = fit([_fl(q) for q in points], room=room, high=high, low=10, clear=26)
    f = Plane(x, y, y_down=True, scale=scale or s, pad=10)
    f.grid(1 if (scale or s) >= 9 else tick_step(scale or s))
    return f


def _box(points):
    xs, ys = [float(q[0]) for q in points], [float(q[1]) for q in points]
    return min(xs), max(xs), min(ys), max(ys)


def two_markers(p, lang="en"):
    """Checkpoint 2's brief: the marker with o, e1, e2, and the second marker with f1, f2, side by side
    on the pixel grid. The second marker is put beside the first: its place is not a given."""
    e1, e2, f1, f2 = p["e1"], p["e2"], p["f1"], p["f2"]
    first = [(0, 0), tuple(e1), tuple(_add(e1, e2)), tuple(e2)]
    second = [(0, 0), tuple(f1), tuple(_add(f1, f2)), tuple(f2)]
    a, b = _box(first), _box(second)
    shift = (a[1] + 4 - b[0], round((a[2] + a[3]) / 2 - (b[2] + b[3]) / 2))
    second = [_add(q, shift) for q in second]
    f = _plain_plane(first + second, room=460, high=32)
    items, avoid = [], _sides(first) + _sides(second)
    for corners, names in ((first, ("e_1", "e_2")), (second, ("f_1", "f_2"))):
        f.polygon(corners, "gray", opacity=0.14, width=1.4)
        f.arrow(corners[0], corners[1], "blue", width=2.8).arrow(corners[0], corners[3], "orange", width=2.8)
        f.point(corners[0], color="ink", r=4.2)
        items += [(_mid(corners[0], corners[1]), names[0], "blue"), (_mid(corners[0], corners[3]), names[1], "orange")]
    items.append((first[0], "o", "ink"))
    _names(f, items, avoid + first + second, inside=[first, second])
    return f


def map_in_image(p, lang="en"):
    """After checkpoint 2: the marker before the map (dashed) and after it (purple), with a flag drawn
    on it, and where the two edges land."""
    k = _maps(p)
    e1, e2, E, D, M = k["e1"], k["e2"], k["E"], k["D"], k["M"]
    m1, m2 = _fl(_apply(M, e1)), _fl(_apply(M, e2))
    before = [(0, 0), tuple(e1), tuple(_add(e1, e2)), tuple(e2)]
    after = [(0.0, 0.0), m1, tuple(_add(m1, m2)), m2]
    flag = [_fl(_apply(E, q)) for q in FLAG]
    flagged = [_fl(_apply(_mul(E, D), q)) for q in FLAG]
    f = _plain_plane(before + after, room=400, high=40)
    f.polygon(before, "gray", opacity=0.06, width=1.4, dashed=True)
    f.polygon(flag, "gray", opacity=0.3, stroke=False)
    f.polygon(after, "purple", opacity=0.12, width=1.6)
    f.polygon(flagged, "purple", opacity=0.42, stroke=False)
    f.arrow((0, 0), m1, "blue", width=2.8).arrow((0, 0), m2, "orange", width=2.8)
    f.point((0, 0), color="ink", r=4.2)
    lines = _sides(before) + _sides(after)
    _names(f, [(m1, "M\\,e_1", "blue"), (m2, "M\\,e_2", "orange"), ((0, 0), "o", "ink")], lines + before + after,
           inside=[before, after])
    return f


def _vector_panel(b1, b2, coefficients, names, scale=None):
    """The grid of b1 and b2, the walk with these coefficients, and the arrow w that it ends on."""
    runs = [(coefficients[0], b1, "blue", _times(coefficients[0], names[0])),
            (coefficients[1], b2, "orange", _times(coefficients[1], names[1]))]
    stops = _stops((0, 0), runs)
    points = stops + [tuple(b1), tuple(b2)]
    if scale is None:
        return fit([_fl(q) for q in points], room=300, high=34, low=10, clear=26)[2]
    x, y, _ = fit([_fl(q) for q in points], room=300, high=34, low=10, clear=26)
    short = max(0.0, 190 / scale - (x[1] - x[0])) / 2   # wide enough for its caption on one line
    x = (x[0] - short, x[1] + short)
    f = Plane(x, y, y_down=True, scale=scale, pad=10)
    f.sheet(b1, b2, opacity=0.3)
    f.walk(runs, width=2.0, end=("green", "w"))
    f.point((0, 0), color="ink", r=4)
    return f


def same_vector(p, lang="en"):
    """After checkpoint 2: w on the grid of e1, e2 and on the grid of f1, f2, at one scale."""
    w = _words(lang)
    k = _maps(p)
    panels = [(k["e1"], k["e2"], p["w"], ("e_1", "e_2")), (p["f1"], p["f2"], k["c2"], ("f_1", "f_2"))]
    scale = min(_vector_panel(*panel) for panel in panels)
    return row(*(_vector_panel(*panel, scale=scale) for panel in panels), gap=36, captions=[w["on_e"], w["on_f"]])


# ---- space: camera coordinates on the page

def _page_cam(v):
    """Camera coordinates (x right, y down, z forward) as a point of the drawing: x towards the
    reader, z to the right of the page, y down the page."""
    return (float(v[0]), float(v[2]), -float(v[1]))


def _page_marker(v):
    """Marker coordinates as a point of the drawing: the normal of the face up the page."""
    return tuple(float(t) for t in v)


def _unit(v):
    n = math.sqrt(sum(float(t) ** 2 for t in v)) or 1.0
    return tuple(float(t) / n for t in v)


def _along(start, direction, length):
    return tuple(s + length * t for s, t in zip(start, direction))


def _camera_axes(f, arrows=()):
    """The camera's three axes through the origin of a drawing in camera coordinates, with their
    names: x towards the reader, z to the right, y down. A name stands past the tip of its axis, or
    beside the tip when one of `arrows` (segments of space) runs through that place. Returns what a
    label has to keep clear of: the three lines, and the places of the names."""
    (x0, x1), (y0, y1), (z0, z1) = f.box
    lines = [((x0, 0, 0), (x1, 0, 0)), ((0, y0, 0), (0, y1, 0)), ((0, 0, z0), (0, 0, z1))]
    names = []
    for name, a, b in (("x", *lines[0]), ("z", *lines[1]), ("y", *lines[2][::-1])):
        (u, v), (s, t) = f.project(a), f.project(b)
        far = 14 / f.s / (math.hypot(s - u, t - v) or 1.0)   # `arrow` writes the name 14 px past the tip
        u, v, half = s + far * (s - u), t + far * (t - v), 5 / f.s
        if any(_seg_gap((u, v), (u, v), f.project(q), f.project(e)) * f.s < 9 for q, e in arrows):
            f.arrow(a, b, "gray", width=1.2)
            f.label(b, name, "gray", **f.place(b, name, [*lines, *arrows], dist=9))
        else:
            f.arrow(a, b, "gray", label=name, width=1.2)
            names.append(((u, v - half), (u, v + half)))
    return lines + names


def _edge_view(groups, normal):
    """The side from which a scene with a plane is seen: how open the plane looks counts as much as
    the arrows do, and no arrow lies on an axis. Never from straight in front of the x axis, which
    would be drawn on the z axis."""
    def score(view):
        opened = view.opens[0]
        if opened < 0.35:  # the plane seen too nearly from its edge
            return None
        balance = min(opened, 0.6) + min(*view.seen, 0.6) + min(*view.gaps, 0.5) + 4 * min(*view.off_axes, 0.15)
        return round(balance, 9), -view.tilt, -view.turn  # of equal views the lowest

    return Space.best_view([[_fl(v) for v in group] for group in groups], faces=[_fl(normal)], tilts=range(12, 49, 3),
                           turns=[t for t in range(-160, -64, 5) if abs(t + 90) > 12], score=score)


def _edge_scene(points, view, room=340, cap=48.0, margin=0.6, least=1.4, step=None, arrows=()):
    """A drawing in camera coordinates around the origin and the points (already on the page), seen
    from `view`, with the grid of the plane y = 0 and the camera's axes, whose names keep off `arrows`.
    Returns it and what `_camera_axes` returns."""
    pts = [(0.0, 0.0, 0.0)] + [_fl(q) for q in points]
    least = max(least, 0.3 * max(abs(v) for q in pts for v in q))  # no axis is a stub beside a long arrow
    box = {}
    for i, k in enumerate("xyz"):
        lo, hi = min(q[i] for q in pts) - margin, max(q[i] for q in pts) + margin
        # each axis shows a piece of its positive half (for y, which runs down the page, the lower half)
        box[k] = (min(lo, -least), hi) if k == "z" else (lo, max(hi, least))
    (x0, x1), (y0, y1), (z0, z1) = box["x"], box["y"], box["z"]
    shown = pts + [(x0, 0, 0), (x1, 0, 0), (0, y0, 0), (0, y1, 0), (0, 0, z0), (0, 0, z1),
                   (x0, y0, 0), (x0, y1, 0), (x1, y0, 0), (x1, y1, 0)]
    turn, tilt = view
    probe = Space(**box, turn=turn, tilt=tilt, scale=1, pad=0, fit=shown)
    f = Space(**box, turn=turn, tilt=tilt, scale=min(cap, room / max(probe.width, probe.height)), pad=30, fit=shown)
    size = max(b - a for a, b in box.values())
    f.floor(step or (1 if size <= 14 else 2))
    return f, _camera_axes(f, arrows)


def _drop(f, q):
    """A dashed guide from a point straight up or down to the plane y = 0, and a dot where it meets it."""
    q = _fl(q)
    if abs(q[2]) > 1e-9:
        f.drop(q, axes=False)
    f.point((q[0], q[1], 0), color="light", r=2.2)


def _frame_view(g):
    a1, a2, u2, c = (_page_cam(g[k]) for k in ("a1", "a2", "u2", "q3"))
    return _edge_view([[a1, a2], [a1, u2, c]], c)


# ---- checkpoint 3: two raw edges, one rotation

def your_edges(p, lang="en"):
    """Checkpoint 3's brief: a1 and a2 in camera coordinates (givens)."""
    g = _frame(p)
    a1, a2 = _page_cam(g["a1"]), _page_cam(g["a2"])
    O = (0, 0, 0)
    f, axes = _edge_scene([a1, a2], _frame_view(g), room=360, arrows=[(O, a1), (O, a2)])
    for q in (a1, a2):
        _drop(f, q)
    f.vector(a1, "blue", width=2.4).vector(a2, "orange", width=2.4)
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange")], [(O, a1), (O, a2)] + axes)
    return f


def frame_made(p, lang="en"):
    """After checkpoint 3. Left: a2 split along q1. Right: the three columns of the rotation."""
    w = _words(lang)
    g = _frame(p)
    view = _frame_view(g)
    a1, a2, foot = _page_cam(g["a1"]), _page_cam(g["a2"]), _page_cam(g["part"])
    O = (0, 0, 0)
    f, axes = _edge_scene([a1, a2, foot], view, room=330, arrows=[(O, a1), (O, a2), (O, foot), (foot, a2)])
    f.line((0, 0, 0), a1, LINE, width=2)
    f.segment((0, 0, 0), foot, "purple", width=7)
    f.vector(a1, "blue", width=2.2).vector(a2, "orange", width=2.4)
    f.arrow(foot, a2, "green", width=2.4)
    reach = _scale(3, a1)
    avoid = [(tuple(_scale(-1, reach)), tuple(reach)), ((0, 0, 0), a2), (foot, a2)] + axes
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange"), (_mid(foot, a2), "u_2", "green")], avoid)

    q1, q2, q3 = _page_cam(g["q1"]), _page_cam(g["q2"]), _page_cam(g["q3"])
    r, axes = _edge_scene([q1, q2, q3], view, room=300, cap=120.0, margin=0.3, least=0.6, step=1,
                          arrows=[(O, q) for q in (q1, q2, q3)])
    r.vector(q1, "blue", width=2.8).vector(q2, "orange", width=2.8).vector(q3, "teal", width=2.8)
    _names(r, [(q1, "q_1", "blue"), (q2, "q_2", "orange"), (q3, "q_1 \\times q_2", "teal")],
           [(O, q) for q in (q1, q2, q3)] + axes)
    return row(f, r, gap=34, captions=[w["whole"], w["units"]])


def factor_found(p, lang="en"):
    """After checkpoint 3: A = Q T as three matrices of cells."""
    g = _frame(p)
    A = [[g["a1"][i], g["a2"][i]] for i in range(3)]
    Q = [[g["q1"][i], g["q2"][i]] for i in range(3)]
    T = [[g["t11"], g["t12"]], [0, g["t22"]]]
    cw, ch = 50, 46
    f = canvas(6 * cw + 200, 3 * ch + 44)
    top, x = 30, 54
    f.matrix(A, at=(x, top), cell=(cw, ch), heads=[("a_1", "blue"), ("a_2", "orange")], cols={0: "blue", 1: "orange"},
             shade=0.10, label="A =")
    x += 2 * cw + 34
    f.label((x - 17, top + 1.5 * ch), "=", "ink")
    f.matrix(Q, at=(x, top), cell=(cw, ch), heads=[("q_1", "blue"), ("q_2", "orange")], cols={0: "blue", 1: "orange"},
             shade=0.10)
    x += 2 * cw + 28
    f.matrix(T, at=(x, top + 0.5 * ch), cell=(cw, ch), outline=((0, 0), (1, 1)), label=None)
    f.label((x + cw, top + 0.5 * ch - 14), "T", "purple")
    return f


# ---- checkpoint 4: the camera and the marker, two frames

def _seg_gap(a, b, c, d) -> float:
    """The distance between the segments ab and cd of the page: 0 when they cross."""
    def cross(o, p, q):
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])

    if (cross(a, b, c) > 0) != (cross(a, b, d) > 0) and (cross(c, d, a) > 0) != (cross(c, d, b) > 0):
        return 0.0

    def to_seg(p, s, e):
        dx, dy = e[0] - s[0], e[1] - s[1]
        k = max(0.0, min(1.0, ((p[0] - s[0]) * dx + (p[1] - s[1]) * dy) / ((dx * dx + dy * dy) or 1.0)))
        return math.hypot(p[0] - s[0] - k * dx, p[1] - s[1] - k * dy)

    return min(to_seg(a, c, d), to_seg(b, c, d), to_seg(c, a, b), to_seg(d, a, b))


def _scene_view(groups, turns, tilts, apart=(), long=(), spots=(), beside=(), faces=()):
    """The (turn, tilt) from which the arrows of every group stand apart on the page and none is seen
    end-on. A group holds the directions of arrows that start at one point.

    `apart` holds pairs of lists of segments of space (two frames, each with what starts from it),
    each with a weight. A view is first judged by its flaws, weighed: an arrow seen at under 45 per
    cent of its length (2), two arrows of a group under 12 degrees apart on the page (1), a segment
    of one list that crosses a segment of the other or comes within 3 per cent of the drawing's size
    (the pair's weight), an arrow of `long` seen at under 70 per cent of its length (2: the camera's z
    axis, which its pyramid hides), a point of `spots` within 4 per cent of a segment, those of
    `beside` included (1: a named point on a line), a flat shape of `faces` (its normal) seen so nearly from its edge that it shows under
    30 per cent of its area (2: the marker would be a line). Then by its blemishes, the same with 55
    per cent, 15 degrees, 5 and 6 per cent, and 45 per cent of the area. Among the views with the
    fewest of both, the best worst case wins."""
    def score(view):
        worst = min(2.2 * min(view.seen), *view.gaps)
        flat = [([(view.page(s), view.page(t)) for s, t in one], [(view.page(s), view.page(t)) for s, t in other], weight)
                for one, other, weight in apart]
        ends = [q for one, other, _ in flat for seg in one + other for q in seg]
        size = max(max(q[k] for q in ends) - min(q[k] for q in ends) for k in (0, 1)) or 1.0
        crossings = [(_seg_gap(*s, *t) / size, weight) for one, other, weight in flat for s in one for t in other]
        every = [seg for one, other, _ in flat for seg in one + other]
        every += [(view.page(s), view.page(t)) for s, t in beside]
        near = [min(_seg_gap(view.page(q), view.page(q), *seg) for seg in every) / size for q in spots]

        def count(short, narrow, close, touching, shut):
            return (sum(2 for s in view.seen if s < short) + sum(1 for g in view.gaps if g < math.radians(narrow))
                    + sum(weight for g, weight in crossings if g < close) + sum(1 for g in near if g < touching)
                    + sum(2 for a in view.opens if a < shut))

        hidden = sum(2 for v in long if math.hypot(*view.page(v)) < 0.7 * math.hypot(*v))
        return -count(0.45, 12, 0.03, 0.04, 0.3) - hidden, -count(0.55, 15, 0.05, 0.06, 0.45), worst

    return Space.best_view(groups, turns=turns, tilts=tilts, faces=faces, score=score)


def _scene_space(points, view, room=430.0, cap=60.0):
    turn, tilt = view
    box = [(min(q[i] for q in points), max(q[i] for q in points)) for i in range(3)]
    probe = Space(*box, turn=turn, tilt=tilt, scale=1, pad=0, fit=points)
    scale = min(cap, room / max(probe.width, probe.height, 1e-9))
    return Space(*box, turn=turn, tilt=tilt, scale=scale, pad=30, fit=points)


def _two_frames(k, ref, link, point=True, height=False, room=430.0):
    """The camera and the marker in one drawing, in the coordinates of the frame `ref` ("cam" or
    "marker"), whose origin is the origin of the drawing. The camera is a gray pyramid with gray axes;
    the marker is a dark square on a lighter piece of its sheet, with its three axes in colour. `link`
    names the dashed arrow from the origin to the other frame; `point` draws P (green), and `height` a
    dashed guide from P to the sheet."""
    R, t, C = k["R"], k["t"], k["C"]
    if ref == "cam":
        to = _page_cam
        cam_at, cam_axes = (0.0, 0.0, 0.0), [to(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        mark_at, mark_axes = to(t), [to(col) for col in _T(R)]      # the columns of R
        P = to(k["P"])
    else:
        to = _page_marker
        mark_at, mark_axes = (0.0, 0.0, 0.0), [to(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        cam_at, cam_axes = to(C), [to(r) for r in R]                # the rows of R: the camera's axes
        P = to(k["X"])
    O = (0.0, 0.0, 0.0)
    far = mark_at if ref == "cam" else cam_at
    reach = math.sqrt(sum(v * v for v in far))
    L = max(1.8, min(3.2, 0.32 * reach))

    def on_sheet(a, b, h=0.0):
        return tuple(mark_at[i] + a * mark_axes[0][i] + b * mark_axes[1][i] + h * mark_axes[2][i] for i in range(3))

    camera = Camera(cam_at, cam_axes, 0.38 * L)
    sheet = [on_sheet(-0.5, -0.5), on_sheet(L, -0.5), on_sheet(L, L), on_sheet(-0.5, L)]
    marker = [on_sheet(0, 0), on_sheet(1, 0), on_sheet(1, 1), on_sheet(0, 1)]
    cam_ends = [_along(cam_at, a, 1.25 * L) for a in cam_axes]
    mark_ends = [_along(mark_at, a, 1.25 * L) for a in mark_axes]
    foot = on_sheet(k["X"][0], k["X"][1])
    points = [O, far] + camera.points + sheet + cam_ends + mark_ends
    points += [_along(q, a, 0.28 * L) for q, a in zip(cam_ends + mark_ends, cam_axes + mark_axes)]  # room for the names
    points += ([P] if point else []) + ([foot] if point and height else [])

    cam_segs = [(cam_at, e) for e in cam_ends] + camera.edges
    mark_segs = [(mark_at, e) for e in mark_ends]
    back = tuple(-v for v in far)   # the dashed arrow, as it leaves the far frame
    cam_group, mark_group = list(cam_axes), list(mark_axes)
    (cam_group if ref == "cam" else mark_group).append(far)
    (mark_group if ref == "cam" else cam_group).append(back)
    view = _scene_view([cam_group, mark_group], range(-175, -54, 5), (14, 20, 26, 32, 38, 44, 50),
                       apart=[(cam_segs, mark_segs, 1)], long=[cam_axes[2]], spots=([P] if point else []) + ([foot] if point and height else []),
                       beside=[(O, far)], faces=[mark_axes[2]])
    f = _scene_space(points, view, room=room)

    f.polygon(sheet, SHEET, opacity=0.10, stroke=False)
    for a, b in _sides(sheet):
        f.segment(a, b, "light", width=1)
    f.polygon(marker, "ink", opacity=0.62, width=1)
    lines = f.camera(camera) + cam_segs + mark_segs + [(O, far)] + _sides(sheet)
    f.arrow(O, far, "ink", width=1.3, dashed=True)
    for end in cam_ends:
        f.arrow(cam_at, end, "gray", width=1.5)
    for end, colour in zip(mark_ends, AXES):
        f.arrow(mark_at, end, colour, width=2.6)
    f.point(cam_at, color="ink", r=3.2)
    f.point(mark_at, color="ink", r=3.2)
    if point:
        if height:
            f.segment(P, foot, "green", width=1.2, dashed=True)
            f.point(foot, color="green", r=2.4)
            lines.append((P, foot))
        f.point(P, color="green", r=4.5)
    items = [(end, f"{name}_c", "gray") for end, name in zip(cam_ends, "xyz")]
    items += [(end, f"{name}_m", colour) for end, name, colour in zip(mark_ends, "xyz", AXES)]
    items += [(P, "P", "green")] if point else []
    items += [(_mid(O, far), link, "ink"), (mark_at, "o", "ink")]
    _names(f, items, lines + ([P] if point else []), dist=11, inside=[marker])
    return f


def _sensor(k, room=250.0):
    """The point P as the camera measures it: the camera at the origin of its own coordinates, its
    axes, and P."""
    axes = [_page_cam(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    O, P = (0.0, 0.0, 0.0), _page_cam(k["P"])
    reach = math.sqrt(sum(v * v for v in P))
    L = max(1.4, min(3.2, 0.3 * reach))
    camera = Camera(O, axes, 0.38 * L)
    ends = [_along(O, a, 1.25 * L) for a in axes]
    points = [O, P] + camera.points + ends + [_along(q, a, 0.3 * L) for q, a in zip(ends, axes)]
    segs = [(O, e) for e in ends] + camera.edges
    view = _scene_view([axes + [P]], range(-175, -54, 5), (14, 20, 26, 32, 38, 44, 50),
                       apart=[(segs, [(O, P)], 1)], long=[axes[2]], spots=[P])
    f = _scene_space(points, view, room=room, cap=44.0)
    lines = f.camera(camera) + segs + [(O, P)]
    f.segment(O, P, "green", width=1.2, dashed=True)
    for end in ends:
        f.arrow(O, end, "gray", width=1.5)
    f.point(O, color="ink", r=3.2)
    f.point(P, color="green", r=4.5)
    _names(f, [(end, f"{name}_c", "gray") for end, name in zip(ends, "xyz")] + [(P, "P", "green")], lines + [P], dist=11)
    return f


def your_scene(p, lang="en"):
    """Checkpoint 4's brief: the scene in the frame the pose is given in. Mode "into": in camera
    coordinates, with the marker's corner at t, the marker's axes along the columns of R, and P where
    the sensor measured it. Mode "centre": in marker coordinates, with the camera at C; P is given in
    camera coordinates, so it gets a small drawing of its own beside it."""
    w = _words(lang)
    k = _pose(p)
    if k["mode"] == "into":
        return _two_frames(k, "cam", "t")
    return row(_two_frames(k, "marker", "C", point=False, room=380.0), _sensor(k), gap=30,
               captions=[w["scene"], w["sensor"]])


def other_side(p, lang="en"):
    """After checkpoint 4: the same scene in the other frame, where the answers are."""
    k = _pose(p)
    if k["mode"] == "into":
        return _two_frames(k, "marker", "C", height=True)
    return _two_frames(k, "cam", "t", height=True)


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """What the labels, the briefs and the after pages say in numbers: `k1` to `k4`, one per checkpoint."""
    m = _maps(p)
    e1, e2, d, c, at = m["e1"], m["e2"], m["d"], m["c"], m["at"]
    dots = [_dot(e1, d), _dot(e2, d)]
    k1 = {
        "at": _texs(at), "d": d, "c": _texs(c), "pixel": [_plain(v) for v in m["pixel"]],
        "eq_x": _equation([e1[0], e2[0]], ["c_1", "c_2"], d[0]),
        "eq_y": _equation([e1[1], e2[1]], ["c_1", "c_2"], d[1]),
        "walk": _combo(at, [_column(e1), _column(e2)], lead=True),
        "dots": dots, "s": [_tex(Fraction(dots[0], _dot(e1, e1))), _tex(Fraction(dots[1], _dot(e2, e2)))],
        "e12": _dot(e1, e2),
    }

    D, w = m["D"], p["w"]
    k2 = {
        "E": m["E"], "Einv": _texs(m["Einv"]), "ED": m["ED"], "M": _texs(m["M"]), "other": _texs(m["other"]),
        "Me1": _texs(_apply(m["M"], e1)), "Me2": _texs(_apply(m["M"], e2)), "other_e1": _texs(_apply(m["other"], e1)),
        "lands": [_combo([D[0][j], D[1][j]], ["e_1", "e_2"]) for j in (0, 1)],
        "w_recipe": _combo(w, ["e_1", "e_2"]), "pix": m["pix"], "Finv": _texs(m["Finv"]),
        "c2": _texs(m["c2"]), "c2_recipe": _combo(m["c2"], ["f_1", "f_2"]),
        "parts": any(v.denominator > 1 for v in m["c2"]),  # the picture of w has arrows shorter than an edge
    }

    g = _frame(p)
    a1, a2 = g["a1"], g["a2"]
    k3 = {
        "t11": _tex(g["t11"]), "t12": _tex(g["t12"]), "t22": _tex(g["t22"]),
        "q1": _texs(g["q1"]), "u2": _texs(g["u2"]), "q2": _texs(g["q2"]), "q3": _texs(g["q3"]),
        "sq1": _squares(a1), "n1": _dot(a1, a1), "dots": _products(g["q1"], a2),
        "sq2": _squares(g["u2"]), "n2": _tex(_dot(g["u2"], g["u2"])), "less": _less(g["t12"], "q_1"),
        "R": _texs(g["R"]), "seen": [a1[:2], a2[:2]],
    }

    k = _pose(p)
    N, den, v, P, t, C, X = k["N"], k["den"], k["v"], k["P"], k["t"], k["C"], k["X"]
    Nt = _T(N)
    if k["mode"] == "into":
        origin, moved = C, _sub(P, t)
        origin_rows, point_rows, point_of = Nt, Nt, moved     # columns of R, dotted with t and with P - t
        swapped = [Fraction(-x, den) for x in _apply(N, v)]   # -R t
    else:
        origin, moved = t, None
        origin_rows, point_rows, point_of = N, Nt, P          # rows of R with C, columns of R with P
        swapped = [Fraction(-x, den) for x in _apply(Nt, v)]  # -R^T C
    origin_sum, point_sum = _apply(origin_rows, v), _apply(point_rows, point_of)
    k4 = {
        "den": den, "N": N, "Nt": Nt, "t": t, "C": C, "origin": origin, "point": X, "moved": moved,
        "origin_work": [f"{_products(origin_rows[i], v)} &= {origin_sum[i]}" for i in range(3)],
        "origin_sum": origin_sum,
        "point_work": [f"{_products(point_rows[i], point_of)} &= {point_sum[i]}" for i in range(3)],
        "point_sum": point_sum, "turned": [x // den for x in point_sum],
        "len_v": f"{_squares(v)} = {_dot(v, v)}", "len_origin": f"{_squares(origin)} = {_dot(origin, origin)}",
        "minus_v": [-x for x in v],
        "swapped": _texs(swapped), "swapped_whole": all(x.denominator == 1 for x in swapped),
    }
    return {"k1": k1, "k2": k2, "k3": k3, "k4": k4}
