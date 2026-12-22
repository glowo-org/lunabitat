"""Figures of split-along-a-line (D-020).

One colour for one role on every page, as the `vectors` widget draws them: blue is the direction (d,
the line along it, the line through A and B and its two points, a normal n); orange is what gets split
(v, the point Q or R, the light l); purple is the shadow (the projection p, the foot of a
perpendicular); green is what is left (the rest r, the segment from the foot to the point); teal is a
mirror image (m, Q' or R'); gray marks guides (right angles, dashed perpendiculars); red is a mistake.
Briefs draw the givens only; the shadow, the rest, the foot of a point that is not given, the distance
and the images are drawn on the after pages.

3D variants: briefs draw space (`Space`, from `Space.best_view`); after pages draw the flat plane that
holds the split (v and d, or the line and the point), laid on the page, so that a right angle looks
like one. p is drawn as a wide purple band under a thin d, so a short p still shows; a figure whose p
is short anyway, or whose point nearly lies on its line, says so through `show(p)` (the flags
`short_*` and `close_*`), which asks the figure itself.
"""
import math
from fractions import Fraction

from draw import Plane, Row, Space, Widget, fit, row, tick_step

LINE = "#a9c1f5"  # a line along a direction: a light blue under the blue arrow
SHORT = 30        # a p shorter than this many pixels gets a note in the caption
CLOSE = 36        # a point nearer its line than this many pixels gets a close-up
WORDS = {
    "en": {"distance": "distance to a line", "along": "light along the normal", "mirror": "mirror about the normal",
           "close": "close up"},
    "vi": {"distance": "khoảng cách tới một đường thẳng", "along": "phần ánh sáng dọc pháp tuyến",
           "mirror": "đối xứng qua pháp tuyến", "close": "phóng to"},
}


# ---- arithmetic

def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _add(a, b):
    return [x + y for x, y in zip(a, b)]


def _sub(a, b):
    return [x - y for x, y in zip(a, b)]


def _mul(c, a):
    return [c * x for x in a]


def _proj(a, b):
    """The projection of a onto b."""
    return _mul(_dot(a, b) / _dot(b, b), b)


def _unit(a):
    return _mul(1 / math.sqrt(_dot(a, a)), a)


def _flat(along, other, origin=None):
    """The map from space (or the plane) to the flat plane that holds `along` and `other`, seen from
    `origin`: the first direction along `along`, the second towards the part of `other` away from it."""
    o = origin if origin is not None else [0] * len(along)
    u1 = _unit(along)
    u2 = _unit(_sub(other, _proj(other, along)))
    return lambda q: (_dot(_sub(q, o), u1), _dot(_sub(q, o), u2))


def _same(q):
    return tuple(q)


# ---- drawing helpers

def _long(f, a, direction):
    """The line through a along `direction` as one long segment, for `place(avoid=…)`."""
    reach = 2 * (f.x1 - f.x0 + f.y1 - f.y0) / math.sqrt(_dot(direction, direction))
    return (tuple(_add(a, _mul(-reach, direction))), tuple(_add(a, _mul(reach, direction))))


def _plane(points, room=260, high=34, low=10, clear=24, grid=True, margin=1):
    """A plane that holds the points: with its grid, axes and numbers, or (grid=False, for a flat view
    of space) with nothing but the shapes."""
    points = [tuple(q) for q in points]
    if grid and max(q[0] for q in points) < 0.5 and max(q[1] for q in points) < 0.5:
        points.append((1, 1))  # the origin at the top right corner: room for the names of the axes
    x, y, s = fit(points, room=room, high=high, low=low, margin=margin, clear=clear)
    f = Plane(x, y, scale=s, pad=24 if grid else 14)
    if grid:
        step = tick_step(s)
        f.grid(step).axes()
        f.numbers(step)
    return f


def _names(f, items, avoid, dist=12, axes=None):
    """Labels [(at, text, colour)], each placed clear of `avoid` and of the labels before it."""
    for at, text, colour in items:
        f.label(at, text, colour, **f.place(at, text, avoid, dist=dist, axes=axes))


def _px(f, a, b=None):
    """How long the segment from a (or the origin) to b is on the page, in pixels."""
    if b is None:
        a, b = (0,) * len(a), a
    A, B = f.px(a), f.px(b)
    return math.hypot(B[0] - A[0], B[1] - A[1])


def _shadow(f, q, width=7.0):
    """p (or a foot's shadow) as a wide purple band, drawn before the thin arrow that lies on it."""
    f.vector(q, "purple", width=width)


# ---- space

def _space(points, vectors, room=340, ok=None):
    """Space around the origin and the points, seen from `Space.best_view(vectors)`, with its floor and
    axes. `ok(f)` may turn a view down (a dashed line through a point): then the views nearby are tried."""
    pts = [(0, 0, 0)] + [tuple(q) for q in points]
    # every axis reaches past the origin, so that its arrow and name show
    box = {k: (min(q[i] for q in pts) - 0.6, max(max(q[i] for q in pts) + 0.6, 1.4)) for i, k in enumerate("xyz")}
    # the axes count as arrows, so that none of them is seen end-on either
    turn, tilt = Space.best_view(list(vectors) + [(1, 0, 0), (0, 1, 0), (0, 0, 1)], axes=False)
    tries = [(turn, tilt)] + [(turn + s * k, e) for k in (10, 20, 30, 40, 50, 60) for s in (1, -1)
                              for e in (tilt, 30)]
    for t, e in tries:
        probe = Space(**box, turn=t, tilt=e, scale=1, pad=0)
        f = Space(**box, turn=t, tilt=e, scale=min(48.0, room / max(probe.width, probe.height)), pad=26)
        if ok is None or ok(f):
            break
    size = max(b - a for a, b in box.values())
    f.floor(1 if size <= 14 else 2).axes()
    return f


def _drop(f, q):
    """A dashed guide from a point straight up or down to the floor, and a dot where it meets it."""
    if abs(q[2]) > 1e-9:
        f.drop(q, axes=False)
    f.point((q[0], q[1], 0), color="light", r=2.2)


def _far(f, a, b, d):
    """The two ends of the line through a along d within the box of f (`Space.line` draws it whole)."""
    lo, hi = -1e9, 1e9
    for k, (b0, b1) in enumerate(f.box):
        if d[k] == 0:
            continue
        t0, t1 = (b0 - a[k]) / d[k], (b1 - a[k]) / d[k]
        lo, hi = max(lo, min(t0, t1)), min(hi, max(t0, t1))
    return tuple(_add(a, _mul(lo, d))), tuple(_add(a, _mul(hi, d)))


# ---- the overview: three places where vision splits a vector (no variant: numbers of their own)

def _surface(f, half=2.2):
    f.segment((-half, 0), (half, 0), "ink", width=2)
    for k in range(12):
        x = -half + 0.15 + k * (2 * half - 0.3) / 11
        f.segment((x, 0), (x - 0.18, -0.18), "gray", width=1)


def three_uses(p, lang="en"):
    """A line fit and its residuals; the light split along a normal; the light mirrored about it."""
    w = WORDS[lang]
    fit_ = Plane(x=(-0.4, 5.6), y=(-0.6, 3.6), scale=44, pad=12)
    points = [(0.4, 1.3), (1.2, 0.4), (2.0, 1.9), (2.7, 1.0), (3.6, 2.6), (4.3, 1.5), (5.0, 2.9)]
    a, e = (0, 0.55), (1, 0.42)
    fit_.line(a, _add(a, e), "blue", width=2)
    for q in points:
        foot = _add(a, _proj(_sub(q, a), e))
        fit_.segment(q, foot, "green", width=1.6, dashed=True)
        fit_.point(q, color="orange", r=4)

    def light(show_mirror):
        f = Plane(x=(-2.4, 2.4), y=(-0.4, 2.6), scale=44, pad=12)
        _surface(f)
        n, l = (0, 1.9), (-1.3, 1.6)  # noqa: E741
        shadow = _proj(l, n)
        if show_mirror:
            f.segment(l, _sub(_mul(2, shadow), l), "gray", width=1.2, dashed=True)
            f.vector(_sub(_mul(2, shadow), l), "teal", width=2.6)
            f.label(_sub(_mul(2, shadow), l), "m", "teal", offset=(12, -6))
        else:
            f.segment(l, shadow, "gray", width=1.2, dashed=True)
            _shadow(f, shadow)
        f.vector(n, "blue", width=2.2)
        f.vector(l, "orange", width=2.6)
        f.label(n, "n", "blue", offset=(12, 4)).label(l, "l", "orange", offset=(-10, -6))
        return f

    return row(fit_, light(False), light(True), gap=30, captions=[w["distance"], w["along"], w["mirror"]])


# ---- checkpoint 1: the shadow

def split_idea(p):
    """The example of the brief, with d along the x axis (no variant has an axis as its direction):
    v = (3, 4) and d = (2, 0) split into p = (3, 0) and r = (0, 4)."""
    f = Plane(x=(-1, 5), y=(-1, 5), scale=38, pad=20)
    f.grid().axes()
    f.numbers()
    v, d, p_ = (3, 4), (2, 0), (3, 0)
    f.line((0, 0), d, LINE, width=2)
    f.segment(v, p_, "gray", width=1.2, dashed=True)
    f.right_angle(p_, v, (0, 0))
    _shadow(f, p_)
    f.vector(d, "blue", width=2.2)
    f.vector(v, "orange", width=2.6)
    f.arrow(p_, v, "green", width=2.2)
    avoid = [((0, 0), v), (p_, v), ((-1, 0), (5, 0))]
    _names(f, [(v, "v", "orange"), (d, "d", "blue")], avoid)
    f.label((3, 2), "r", "green", offset=(12, 0))
    f.label((3, 0), "p", "purple", offset=(10, 14))
    return f


def _vectors_plane(p):
    """The 2D plane with the line along d, d and v."""
    v, d = p["v"], p["d"]
    f = _plane([(0, 0), v, d], room=280, high=48, low=14, clear=26)
    f.line((0, 0), d, LINE, width=2)
    f.vector(d, "blue", width=2.2).vector(v, "orange", width=2.6)
    _names(f, [(v, "v", "orange"), (d, "d", "blue")], [_long(f, (0, 0), d), ((0, 0), v)])
    return f


def _vectors_space(p):
    v, d = p["v"], p["d"]
    f = _space([v, d], [v, d], room=320)
    f.line((0, 0, 0), d, LINE, width=2)
    for q in (v, d):
        _drop(f, q)
    f.vector(d, "blue", width=2.2).vector(v, "orange", width=2.6)
    _names(f, [(v, "v", "orange"), (d, "d", "blue")], [_far(f, (0, 0, 0), None, d), ((0, 0, 0), v)], axes=True)
    return f


def your_vectors(p):
    """The variant's v and d, and the line through the origin along d."""
    return _vectors_space(p) if p["dim"] == 3 else _vectors_plane(p)


def _split(p, mirror=False, others=False):
    """v split along d: p (purple), r (green) from the tip of p to the tip of v, the right angle there;
    with `mirror`, -r and m too; with `others`, two more points of the line, beyond p, and their way to
    v. In the variant's plane in 2D, in the flat plane of v and d in 3D."""
    v, d = p["v"], p["d"]
    flat = _same if p["dim"] == 2 else _flat(d, v)
    V, D = flat(v), flat(d)
    P = flat(_proj(v, d))
    M = flat(_sub(_mul(2, _proj(v, d)), v))
    rest = math.dist(V, P)
    c = _dot(v, d) / _dot(d, d)
    pts = [(0, 0), V, D, P] + ([M] if mirror else [])
    near = []
    if others:  # two points of the line beyond the foot, away from the origin, a step apart
        step = max(0.8, 0.6 * rest) / math.sqrt(_dot(D, D))
        side = 1 if c >= 0 else -1
        near = [_mul(c + side * step, D), _mul(c + 2 * side * step, D)]
        pts += near
    f = _plane(pts, room=290, high=48, low=10, clear=26, grid=p["dim"] == 2)
    if rest * f.s < CLOSE:
        f = _plane(pts, room=420, high=70, low=10, clear=26, grid=p["dim"] == 2)
    f.line((0, 0), D, LINE, width=2)
    if p["dim"] == 3:
        f.point((0, 0), color="ink", r=3)
    for q in near:
        f.segment(q, V, "gray", width=1.3, dashed=True)
        f.point(q, color="blue", r=3.5, hollow=True)
    f.right_angle(P, V, (0, 0) if math.dist(P, (0, 0)) > 1e-9 else D)
    _shadow(f, P)
    f.vector(D, "blue", width=2.2)
    f.vector(V, "orange", width=2.6)
    f.arrow(P, V, "green", width=2.2)
    avoid = [_long(f, (0, 0), D), ((0, 0), V), (P, V)] + [(q, V) for q in near]
    items = [(V, "v", "orange"), (D, "d", "blue"), (P, "p", "purple")]
    if mirror:
        f.arrow(P, M, "green", width=2.2, dashed=True)
        f.vector(M, "teal", width=2.6)
        avoid += [((0, 0), M), (P, M)]
        items.append((M, "m", "teal"))
    _names(f, items, avoid)
    mid = ((P[0] + V[0]) / 2, (P[1] + V[1]) / 2)
    f.label(mid, "r", "green", **f.place(mid, "r", avoid, dist=10))
    if mirror:
        mid = ((P[0] + M[0]) / 2, (P[1] + M[1]) / 2)
        f.label(mid, "−r", "green", **f.place(mid, "-r", avoid, dist=10))
    f.short_p = _px(f, P) < SHORT
    return f


def projected(p):
    return _split(p)


WIDGET_3D = {"a": [3, 1], "b": [1, 3]}  # the widget's start for a 3D variant: it draws the plane only


def _widget_start(p):
    """The d and v the widget starts with."""
    return (p["d"], p["v"]) if p["dim"] == 2 else (WIDGET_3D["a"], WIDGET_3D["b"])


def drag_widget(p, lang="en"):
    """d and v to drag, and the shadow of v on d with its length: the variant's own in 2D. The page
    sends the tip of d to d / 2 and to -d (`show`): both are inside the range, on the steps of the snap."""
    a, b = _widget_start(p)
    reach = max(5, math.ceil(max(abs(t) for t in a + b)) + 1)
    fallback = Plane(x=(-reach, reach), y=(-reach, reach), scale=min(30, 300 / (2 * reach)), pad=14)
    fallback.grid().axes()
    shadow = _proj(b, a)
    fallback.segment(b, shadow, "gray", width=1.2, dashed=True)
    fallback.vector(shadow, "purple", width=4.5)
    fallback.vector(a, "blue", width=2.6).vector(b, "orange", width=2.6)
    return Widget("vectors", {"a": a, "b": b, "range": reach, "snap": 0.5, "show": ["projection"],
                              "names": ["d", "v"]}, fallback, lang)


# ---- checkpoint 2: what is left, and a point's distance from a line

def _line_plane(p, point, name, foot=None, unknown=None, room=360):
    """The line through A and B, its two points, the point (when known) and a foot (when given); in
    `unknown`, the index of the lost coordinate: the dashed line of the places the point can be."""
    A, B = p["A"], p["B"]
    pts = [A, B] + ([point] if point else []) + ([foot] if foot else []) + ([p["Q"]] if unknown is not None else [])
    f = _plane(pts, room=room, high=44, low=10, clear=26)
    e = _sub(B, A)
    f.line(A, B, LINE, width=2)
    avoid = [_long(f, A, e), ((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1)),
             (f.x1 - 0.4, 0.4), (0.4, f.y1 - 0.4)]  # the axes and their names
    if unknown is not None:
        along = [0, 0]
        along[unknown] = 1
        f.line(p["Q"], _add(p["Q"], along), "orange", width=1.4, dashed=True)
        avoid.append(_long(f, p["Q"], along))
    f.point(A, color="blue", r=4).point(B, color="blue", r=4)
    items = [(A, "A", "blue"), (B, "B", "blue")]
    if foot:
        f.point(foot, color="purple", r=4.5)
        items.append((foot, "F", "purple"))
    if point:
        f.point(point, color="orange", r=4.5)
        items.append((point, name, "orange"))
    _names(f, items, avoid)
    if unknown is not None:
        text = "(" + ", ".join(p["Q_t"]) + ")"
        # the label on the dashed line, at a place of it inside the frame, away from F and the line AB
        spots = []
        for t in range(-12, 13):
            q = list(p["Q"])
            q[unknown] += t
            if f.x0 + 0.5 <= q[0] <= f.x1 - 0.5 and f.y0 + 0.5 <= q[1] <= f.y1 - 0.5:
                spots.append((min(math.dist(q, foot), math.dist(q, A), math.dist(q, B)) - 0.3 * abs(t), q))
        at = max(spots)[1]
        f.label(at, text, "orange", **f.place(at, text, avoid, dist=8))
    return f


def _clear_of(f, a, d, points, gap=16):
    """Whether the line through a along d passes at least `gap` pixels from each of the points on the page."""
    A, B = f.px(a), f.px(_add(a, d))
    ux, uy = B[0] - A[0], B[1] - A[1]
    L = math.hypot(ux, uy)
    if L < 1e-6:
        return False
    for q in points:
        X = f.px(q)
        if abs((X[0] - A[0]) * uy - (X[1] - A[1]) * ux) / L < gap:
            return False
    return True


def _line_space(p, point, name, foot=None, unknown=None, room=360):
    A, B = p["A"], p["B"]
    e = _sub(B, A)
    shown = [A, B] + ([point] if point else []) + ([foot] if foot else [])
    pts = shown + ([p["Q"]] if unknown is not None else [])
    vectors = [e] + ([_sub(point, A)] if point else [])
    ok, along = None, None
    if unknown is not None:
        along = [0, 0, 0]
        along[unknown] = 1
        vectors.append(_sub(p["Q"], foot))
        ok = lambda f: _clear_of(f, p["Q"], along, [A, B, foot])  # noqa: E731
    f = _space(pts, vectors, room=room, ok=ok)
    f.line(A, B, LINE, width=2)
    avoid = [_far(f, A, None, e)]
    for q in shown:
        _drop(f, q)
    if unknown is not None:
        f.line(p["Q"], _add(p["Q"], along), "orange", width=1.4, dashed=True)
        c0, c1 = _far(f, p["Q"], None, along)
        avoid.append((c0, c1))
    f.point(A, color="blue", r=4).point(B, color="blue", r=4)
    items = [(A, "A", "blue"), (B, "B", "blue")]
    if foot:
        f.point(foot, color="purple", r=4.5)
        items.append((foot, "F", "purple"))
    if point:
        f.point(point, color="orange", r=4.5)
        items.append((point, name, "orange"))
    _names(f, items, avoid, axes=True)
    if unknown is not None:
        text = "(" + ", ".join(p["Q_t"]) + ")"
        # the label at the end of the dashed line further from the other points, on the page
        ends = [(min(_px(f, c, q) for q in shown), c) for c in (c0, c1)]
        at = tuple(_add(max(ends)[1], _mul(-0.4 if max(ends)[1] == c1 else 0.4, along)))
        f.label(at, text, "orange", **f.place(at, text, avoid, dist=8, axes=True))
    return f


def your_line(p):
    """The line through A and B, and Q; in reverse mode the foot F and the places Q can be instead."""
    draw = _line_space if p["dim"] == 3 else _line_plane
    if p["mode"] == "forward":
        return draw(p, p["Q"], "Q")
    return draw(p, None, "Q", foot=p["F"], unknown=p["Q_t"].index("t"))


def _point_split(p, point, name, mirror=False, origin_slip=False, lang="en"):
    """The line through A and B, a point, the foot of its perpendicular (purple) and the segment from
    the foot to the point (green); with `mirror`, the image beyond the foot (teal). Forward, without
    `mirror`: also the point seen from A, w, and its shadow from A to the foot. `origin_slip` (2D): the
    parallel line through the origin and the image across it (red). A point nearly on its line gets a
    close-up beside the figure."""
    A, B = p["A"], p["B"]
    e = _sub(B, A)
    w = _sub(point, A)
    G = _add(A, _proj(w, e))
    image = _sub(_mul(2, G), point)
    flat = _same if p["dim"] == 2 else _flat(e, w, origin=A)
    pA, pB, pX, pG, pI = (flat(q) for q in (A, B, point, G, image))
    slip = tuple(_sub(_mul(2, _proj(point, e)), point)) if origin_slip else None
    pts = [pA, pB, pX, pG] + ([pI] if mirror else []) + ([(0, 0), slip] if origin_slip else [])
    show_w = p["mode"] == "forward" and not mirror
    grid = p["dim"] == 2
    f = _plane(pts, room=300, high=44, low=9, clear=26, grid=grid)
    if math.dist(pX, pG) * f.s < CLOSE or (show_w and math.dist(pA, pG) * f.s < CLOSE):
        f = _plane(pts, room=440, high=110, low=9, clear=26, grid=grid)
    E = _sub(pB, pA)
    foot = "F" if p["mode"] == "forward" or not mirror else "G"

    def draw(f, whole):
        f.line(pA, pB, LINE, width=2)
        avoid = [_long(f, pA, E)]
        if whole and origin_slip:
            f.line((0, 0), E, "gray", width=1.4, dashed=True)
            f.segment(pX, slip, "red", width=1.2, dashed=True)  # on the perpendicular, under the green
            f.point(slip, color="red", r=4.5, hollow=True)
            avoid += [_long(f, (0, 0), E), slip]
        if whole and show_w:
            f.arrow(pA, pX, "orange", width=1.6)
            f.vector(_sub(pG, pA), "purple", width=5, start=pA)
            avoid += [(pA, pX), (pA, pG)]
        f.right_angle(pG, pX, pA if math.dist(pA, pG) > 1e-9 else pB)
        f.segment(pX, pG, "green", width=2.4)
        avoid.append((pX, pG))
        if mirror:
            f.segment(pG, pI, "green", width=2.4, dashed=True)
            f.point(pI, color="teal", r=4.5)
            avoid.append((pG, pI))
        f.point(pG, color="purple", r=4.5)
        f.point(pX, color="orange", r=4.5)
        items = [(pX, name, "orange"), (pG, foot, "purple")]
        if mirror:
            items.insert(1, (pI, name + "'", "teal"))
        if whole:
            f.point(pA, color="blue", r=4).point(pB, color="blue", r=4)
            items += [(pA, "A", "blue"), (pB, "B", "blue")]
            if show_w:
                items.append((((pA[0] + pX[0]) / 2, (pA[1] + pX[1]) / 2), "w", "orange"))
        _names(f, items, avoid)

    draw(f, True)
    if math.dist(pX, pG) * f.s >= CLOSE:
        return f
    # the point nearly on the line: the foot and the point (and the image) close up, beside the figure
    near = [pX, pG] + ([pI] if mirror else [])
    xs, ys = [q[0] for q in near], [q[1] for q in near]
    half = max(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 0.35
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    z = Plane((cx - half, cx + half), (cy - half, cy + half), scale=200 / (2 * half), pad=24 if grid else 14)
    if grid:
        z.grid(0.5).axes()
        z.numbers(0.5)
    draw(z, False)
    return row(f, z, gap=32, captions=["", WORDS[lang]["close"]])


def point_line(p, lang="en"):
    """How far Q is from the line: from the foot F to Q, at a right angle to the line."""
    return _point_split(p, p["Q"], "Q", lang=lang)


def nearest(p):
    return _split(p, others=True)


# ---- checkpoint 3: the other side

def mirror_idea(p):
    """A mirror image, with numbers of its own: the point and its image on one perpendicular to the line,
    at the same distance from it."""
    f = Plane(x=(-0.5, 6.5), y=(-0.5, 4.5), scale=36, pad=14)
    f.grid()
    a, e = (0, 0.6), (2, 1)
    X = (1.6, 3.6)
    G = _add(a, _proj(_sub(X, a), e))
    image = _sub(_mul(2, G), X)
    f.line(a, _add(a, e), "blue", width=2)
    f.right_angle(G, X, a)
    f.segment(X, G, "green", width=2.2).segment(G, image, "green", width=2.2, dashed=True)
    for q in (X, image):  # a tick across each half: the two halves are as long
        mid = _mul(0.5, _add(q, G))
        u = _mul(0.18, _unit(e))
        f.segment(_sub(mid, u), _add(mid, u), "green", width=1.6)
    f.point(G, color="purple", r=4).point(X, color="orange", r=5).point(image, color="teal", r=5)
    return f


def your_point(p):
    """The point to mirror and the line through A and B."""
    draw = _line_space if p["dim"] == 3 else _line_plane
    return draw(p, p["X"], p["X_name"])


def mirrored(p):
    return _split(p, mirror=True)


def point_mirrored(p, lang="en"):
    """The point, its foot and its image across the line through A and B; in 2D also the slip of
    mirroring across the parallel line through the origin."""
    return _point_split(p, p["X"], p["X_name"], mirror=True, origin_slip=p["dim"] == 2, lang=lang)


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _tex(x: Fraction) -> str:
    if x.denominator == 1:
        return str(x.numerator)
    return ("-" if x < 0 else "") + rf"\frac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def _sqrt_tex(q: Fraction) -> str:
    """The square root of q >= 0 in its simplest form, in LaTeX: 3, \\sqrt{2}, \\frac{3\\sqrt{2}}{5}."""
    n = q.numerator * q.denominator  # sqrt(a / b) = sqrt(a b) / b
    k = max(t for t in range(1, math.isqrt(n) + 1) if n % (t * t) == 0) if n else 0
    rest = n // (k * k) if k else 0
    c = Fraction(k, q.denominator)
    if rest <= 1:
        return _tex(c)
    top = ("" if c.numerator == 1 else str(c.numerator)) + rf"\sqrt{{{rest}}}"
    return top if c.denominator == 1 else rf"\frac{{{top}}}{{{c.denominator}}}"


def _texs(vector):
    return [_tex(x) for x in vector]


def show(p, lang="en"):
    v, d, A, e, X = p["v"], p["d"], p["A"], p["e"], p["X"]
    c = Fraction(p["vd"], p["dd"])
    proj = [c * x for x in d]
    dist2 = Fraction(p["ww"] * p["ee"] - p["we"] ** 2, p["ee"])
    foot_Q = [a + Fraction(p["we"], p["ee"]) * x for a, x in zip(A, e)]
    k = Fraction(_dot(_sub(X, A), e), p["ee"])
    foot_X = [a + k * x for a, x in zip(A, e)]
    return {
        "proj": _texs(proj), "rest": _texs(_sub(v, proj)), "mirror": _texs(_sub(_mul(2, proj), v)),
        "dist_tex": _sqrt_tex(dist2),
        # where the page sends the tip of the widget's d: written as the widget writes numbers
        "half_d": [f"{x / 2:g}" for x in _widget_start(p)[0]], "minus_d": [-x for x in _widget_start(p)[0]],
        "foot_Q": _texs(foot_Q), "foot_X": _texs(foot_X), "image_X": _texs(_sub(_mul(2, foot_X), X)),
        "foot_name": "F" if p["mode"] == "forward" else "G",
        # what the figures had to do on this variant, for their captions
        "short_split": projected(p).short_p, "short_nearest": nearest(p).short_p, "short_mirror": mirrored(p).short_p,
        "close_Q": isinstance(point_line(p), Row), "close_X": isinstance(point_mirrored(p), Row),
    }
