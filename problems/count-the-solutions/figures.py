"""Figures of count-the-solutions (D-020).

One colour for one role on every page: blue is the first line l_1 (and the samples of a disparity
plane), orange the second line l_2 (and the fourth sample Q), teal the third line l_3; green is what
a null space or a solution holds (the point on all three lines, the planes through points of space,
the third disparity a plane needs, the plane through four samples); purple is derived (the rows of R
drawn as lines, the planes that turn about three samples); gray marks guides.

Images are drawn with `y_down=True`. Briefs draw the givens only, and the variant's lines without
grid or numbers: their meeting point is R (checkpoint 1) and a null space (checkpoint 2). Points of
space are drawn on the after page only, since a picture shows whether they are on one line, and the
pages never say how many planes a basis holds. The pixels with their disparities are drawn on the
briefs; the disparity along their line, which gives k, on the after page.
"""
import math
from fractions import Fraction

from draw import Plane, Space, fit, row, tick_step

LINE_COLOURS = ("blue", "orange", "teal")
NAMES = ("l_1", "l_2", "l_3")
WORDS = {
    "en": {"one": "One point on all three lines", "none": "No point on all three lines",
           "same": "Three equations, one line: a whole line of points",
           "zero": "the zero vector alone: dimension 0", "line": "a line: dimension 1", "plane": "a plane: dimension 2"},
    "vi": {"one": "Một điểm nằm trên cả ba đường", "none": "Không điểm nào nằm trên cả ba đường",
           "same": "Ba phương trình, một đường thẳng: cả một đường điểm",
           "zero": "chỉ có vectơ không: 0 chiều", "line": "một đường thẳng: 1 chiều", "plane": "một mặt phẳng: 2 chiều"},
}


# ---- arithmetic

def _rref(rows):
    """The reduced row echelon form, in fractions."""
    R = [[Fraction(v) for v in r] for r in rows]
    r = 0
    for c in range(len(R[0])):
        i = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if i is None:
            continue
        R[r], R[i] = R[i], R[r]
        R[r] = [x / R[r][c] for x in R[r]]
        for j in range(len(R)):
            if j != r:
                R[j] = [x - R[j][c] * y for x, y in zip(R[j], R[r])]
        r += 1
        if r == len(R):
            break
    return R


def _num(t):
    t = Fraction(t).limit_denominator(1000)
    s = str(t.numerator) if t.denominator == 1 else f"{t.numerator}/{t.denominator}"
    return s.replace("-", "−")


def _pair(v):
    return "(" + ", ".join(_num(t) for t in v) + ")"


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _sub(a, b):
    return [x - y for x, y in zip(a, b)]


def _add(a, b):
    return [x + y for x, y in zip(a, b)]


def _scale(a, s):
    return [s * x for x in a]


def _norm(a):
    return math.sqrt(sum(x * x for x in a))


def _unit(a, length=1.0):
    return _scale(a, length / _norm(a))


def _foot(l, at=(0.0, 0.0)):
    """The point of the line l = (a, b, c) nearest to `at`."""
    a, b, c = (float(t) for t in l)
    s = (a * at[0] + b * at[1] + c) / (a * a + b * b)
    return (at[0] - s * a, at[1] - s * b)


def _meet(A):
    """The pixel where the lines of A meet (rank 2, its null vector ends in w), or None if parallel."""
    X, Y, W = _cross(A[0], A[1])
    return None if W == 0 else (X / W, Y / W)


def _null(S):
    """The null vector of the matrix S of three pixels (x, y, 1) on a line, scaled to end in 1."""
    l = _cross(S[0], S[1])
    return [Fraction(l[0], l[2]), Fraction(l[1], l[2]), Fraction(1)]


def _plane_through(pix, ds, Q=None, dq=None):
    """A disparity plane (u, v, h) through samples; with Q the one through all four."""
    S = [[x, y, 1] for x, y in pix]
    n = _null(S)
    # one solution: through samples 1 and 2 with h = 0 (pixels 1 and 2 are apart, the line misses (0, 0))
    (x1, y1), (x2, y2) = pix[0], pix[1]
    det = x1 * y2 - x2 * y1
    u = Fraction(ds[0] * y2 - ds[1] * y1, det)
    v = Fraction(x1 * ds[1] - x2 * ds[0], det)
    q0 = [u, v, Fraction(0)]
    if Q is None:
        return q0, n
    t = (dq - _dot(q0, [*Q, 1])) / _dot(n, [*Q, 1])
    return _add(q0, _scale(n, t)), n


# ---- lines of an image

def _clip_point(f, l, t):
    """The point at t (0..1) along the piece of the line l inside the frame, and that piece."""
    seg = f.visible_abc(l)
    if not seg:
        return None, None
    return tuple(seg[0][i] + t * (seg[1][i] - seg[0][i]) for i in range(2)), seg


def _draw_lines(f, lines, colours, names, extra_avoid=()):
    """Lines (a, b, c) with their names, each placed where it is far from the other lines."""
    segs = []
    for k, l in enumerate(lines):
        f.line_abc(l, colours[k], width=2.2)
        segs.append(_clip_point(f, l, 0)[1])
    avoid = [s for s in segs if s] + list(extra_avoid)
    for k, l in enumerate(lines):
        if not names[k] or not segs[k]:
            continue
        best = None
        for t in (0.12, 0.88, 0.3, 0.7, 0.5):
            at, _ = _clip_point(f, l, t)
            px = f.px(at)
            far = min([_seg_distance(px, f.px(s[0]), f.px(s[1])) for j, s in enumerate(segs) if s and j != k] + [80.0])
            if best is None or far > best[0] + 4:
                best = (far, at)
        f.label(best[1], names[k], colours[k], **f.place(best[1], names[k], avoid, dist=12))
    return avoid


def _axes(f, avoid):
    """The two axes, their names placed clear of the lines in `avoid` (`axes` writes them at fixed
    spots, where a line of the variant may pass)."""
    f.axes(names=("", ""))
    for end, name in (((f.x1, 0), "x"), ((0, f.y1), "y")):
        if (f.y0 <= 0 <= f.y1) if name == "x" else (f.x0 <= 0 <= f.x1):
            f.label(end, name, "gray", **f.place(end, name, avoid, dist=10))


def _seg_distance(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _lines_frame(lines, extra=(), room=300, high=40, low=8, square=False, least=4):
    """An image (y down) that holds the origin, the piece of each line nearest to it, and `extra`."""
    pts = [(0, 0), *(_foot(l) for l in lines), *extra]
    x, y, s = fit(pts, room=room, high=high, low=low, margin=2, clear=26)
    if square:  # a little more room so that lines through a corner are long enough to see
        cx, cy = (x[0] + x[1]) / 2, (y[0] + y[1]) / 2
        half = max(x[1] - x[0], y[1] - y[0], least) / 2
        x, y = (math.floor(cx - half), math.ceil(cx + half)), (math.floor(cy - half), math.ceil(cy + half))
        s = max(low, min(high, room / (x[1] - x[0])))
    return Plane(x, y, y_down=True, scale=s, pad=24), s


def three_cases(p, lang="en"):
    """The overview: three equations in x and y are three lines, and they share one point, no point,
    or a whole line."""
    w = WORDS[lang]
    panels = []
    for case in ("one", "none", "same"):
        f = Plane(x=(0, 6), y=(0, 5), scale=30, pad=12)
        f.grid()
        if case == "one":
            for l, c in zip(([1, -1, -1], [1, 2, -10], [3, 1, -16]), LINE_COLOURS):
                f.line_abc(l, c, width=2.2)
            f.point((4, 3), color="green", r=5)
        elif case == "none":
            for l, c in zip(([1, -1, -1], [1, 2, -10], [0, 1, -1.2]), LINE_COLOURS):
                f.line_abc(l, c, width=2.2)
        else:
            for c, width in (("orange", 8), ("teal", 5), ("blue", 2)):
                f.line_abc([1, -2, 2], c, width=width)
            for x in (1, 2.5, 4, 5.5):
                f.point((x, (x + 2) / 2), color="green", r=3)
        panels.append(f)
    return row(*panels, captions=[w["one"], w["none"], w["same"]], gap=30)


def your_lines(p, lang="en"):
    """Checkpoint 1: the three lines of A in the image, without grid or numbers (where they meet is R)."""
    A = p["A"]
    m = _meet(A)
    f, _ = _lines_frame(A, [m] if m else [], room=280, square=True)
    _axes(f, _draw_lines(f, A, LINE_COLOURS, NAMES))
    return f


def reduced_lines(p, lang="en"):
    """Checkpoint 1, after: the three lines of A, and the rows of R as lines (no numbers: the point
    where they meet is a field of checkpoint 2)."""
    A = p["A"]
    R = [[float(v) for v in r] for r in _rref(A)]
    m = _meet(A)
    panels = []
    for k in range(2):
        f, _ = _lines_frame(A, [m] if m else [], room=240, square=True)
        if k == 0:
            avoid = _draw_lines(f, A, LINE_COLOURS, NAMES)
        elif m:
            avoid = _draw_lines(f, R[:2], ("purple", "purple"), ("r_1", "r_2"))
        else:
            avoid = _draw_lines(f, R[:1], ("purple",), ("r_1",))
        _axes(f, avoid)
        panels.append(f)
    return row(*panels, between="→", captions=["$A$", "$R$"], gap=44)


def vanishing_point(p, lang="en"):
    """Checkpoint 2, after: the three lines with grid and numbers, and the null space of A drawn: the
    pixel on all three, or the direction they share."""
    A = p["A"]
    m = _meet(A)
    if m:
        f, s = _lines_frame(A, [m], room=320, high=40, square=True, least=7)
    else:  # p = (-R[0][1], 1, 0): the arrow is its first two entries
        d = (-float(_rref(A)[0][1]), 1.0)
        start = _foot(A[0])
        f, s = _lines_frame(A, [_add(start, d)], room=320, high=40, square=True, least=7)
    step = tick_step(s)
    f.grid(step)
    f.numbers(step)
    avoid = _draw_lines(f, A, LINE_COLOURS, NAMES, [m] if m else [])
    if m:
        f.point(m, color="green", r=5)
        f.label(m, _pair(m), "green", **f.place(m, _pair(m), avoid, dist=14))
    else:
        avoid.append(_direction_arrow(f, A, d))
    _axes(f, avoid)
    return f


def _direction_arrow(f, lines, d):
    """The arrow d along the outermost of the parallel lines, named "d = (..)" on its outer side, so
    that the name covers no line: the clearest of a few places along the first and the last line."""
    text = "d = " + _pair(d)
    a, b = f.px((0, 0)), f.px(d)
    along = _unit([b[0] - a[0], b[1] - a[1]])
    out = [-along[1], along[0]]  # a normal of the lines, in px
    feet = sorted((_foot(l) for l in lines), key=lambda q: _dot(f.px(q), out))
    w, h = 7.6 * len(text), 16.0
    dist = 9 + w / 2 * abs(out[0]) + h / 2 * abs(out[1])
    best = None
    for foot, side in ((feet[-1], 1), (feet[0], -1)):
        for t in (-0.5, 0, -1, 0.5, -1.5, 1):
            start, tip = _add(foot, _scale(d, t)), _add(foot, _scale(d, t + 1))
            if not all(f.x0 <= q[0] <= f.x1 and f.y0 <= q[1] <= f.y1 for q in (start, tip)):
                continue
            mid = f.px(_scale(_add(start, tip), 0.5))
            x, y = mid[0] + side * dist * out[0], mid[1] + side * dist * out[1]
            box = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
            left, top = f.px((f.x0, min(f.y0, f.y1)))
            right, bottom = f.px((f.x1, max(f.y0, f.y1)))
            room = [box[0] - left, box[1] - min(top, bottom), right - box[2], max(top, bottom) - box[3]]
            for o in f.__dict__.get("_taken", []):  # the names of the lines, placed before
                room.append(max(o[0] - box[2], box[0] - o[2], o[1] - box[3], box[1] - o[3]))
            ax, ay = f.px((0, 0))  # clear of the two axes if that costs nothing
            soft = min(max(box[0] - ax, ax - box[2]), max(box[1] - ay, ay - box[3]))
            score = min(*room, 8.0) + 0.3 * max(0.0, min(soft, 8.0))
            if best is None or score > best[0] + 1e-9:
                best = (score, start, tip, (x - mid[0], y - mid[1]), box)
    _, start, tip, offset, box = best
    f.arrow(start, tip, "green", width=2.8)
    f.label(_scale(_add(start, tip), 0.5), text, "green", offset=offset, anchor="middle")
    f.__dict__.setdefault("_taken", []).append(box)
    return start, tip


# ---- null spaces in space

def null_shapes(p, lang="en"):
    """Checkpoint 2: what a null space can look like: the zero vector, a line or a plane through the
    origin, with a basis. Fixed vectors, none of them a variant's (the plane's normal (2, 1, 2) is no
    first line of a variant), chosen for the textbook view below: on the page they keep clear of the
    three axes, taken as whole lines, and of each other."""
    w = WORDS[lang]
    u, v = (0, 2, -1), (-2, 0, 2)
    line = (1, -1, 2)
    panels = []
    for case in ("zero", "line", "plane"):
        f = Space(x=(-3, 3), y=(-3, 3), z=(-3, 3), turn=-120, tilt=22, scale=26, pad=20)
        f.axes(names=("x_1", "x_2", "x_3"))
        if case == "zero":
            f.point((0, 0, 0), color="green", r=5)
        elif case == "line":
            f.line((0, 0, 0), line, "green", width=2)
            f.vector(_scale(line, 0.8), "green", width=2.8)
        else:
            corners = [_add(_scale(u, 0.62 * s), _scale(v, 0.62 * t)) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            f.polygon(corners, "green", opacity=0.16, width=1.2)
            f.vector(_scale(u, 0.6), "green", width=2.8).vector(_scale(v, 0.6), "green", width=2.8)
        panels.append(f)
    return row(*panels, captions=[w["zero"], w["line"], w["plane"]], gap=26)


def _patch(centre, e1, e2, a, b):
    """The rectangle centre ± a e1 ± b e2 (e1, e2 unit vectors of one plane)."""
    return [_add(centre, _add(_scale(e1, s * a), _scale(e2, t * b))) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def _hinge_view(d, sheets):
    """A (turn, tilt) for planes through one line of space (direction d), each drawn as a strip from
    the line along its unit vector in `sheets`. `Space.best_view(faces=normals)` sees such a fan from
    the side, with the line at full length and the strips stacked on one another; here the line is
    seen at a slant (its drawing 0.45 to 0.75 of its length), so that the fan opens like a star while
    the points along the line stay apart, with the strips apart on the page and the axes neither
    end-on nor on top of one another."""
    best, pick = None, (-115, 22)
    for turn in range(-180, 180, 5):
        for tilt in (12, 18, 24, 30, 36):
            a, e = math.radians(turn), math.radians(tilt)
            ca, sa, se, ce = math.cos(a), math.sin(a), math.sin(e), math.cos(e)

            def proj(v):
                return (ca * v[0] - sa * v[1], ce * v[2] + se * (sa * v[0] + ca * v[1]))

            axes = [proj(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
            if not 0.45 <= math.hypot(*proj(d)) <= 0.75 or min(math.hypot(*q) for q in axes) < 0.5:
                continue
            ups = [math.atan2(q[1], q[0]) for q in axes]
            spread = min(abs(math.sin(s - t)) for i, s in enumerate(ups) for t in ups[i + 1:])
            if spread < 0.4:
                continue
            angles = [math.atan2(q[1], q[0]) for q in map(proj, sheets)]
            apart = min(abs(math.sin(s - t)) for i, s in enumerate(angles) for t in angles[i + 1:])
            score = apart + 0.3 * spread
            if best is None or score > best:
                best, pick = score, (turn, tilt)
    return pick


def planes_through_points(p, lang="en"):
    """Checkpoint 2, after: the three points of space and the planes through them: one plane, or, when
    a line holds all three, a fan of planes through that line (three of the many, evenly turned)."""
    pts = [list(map(float, q)) for q in p["pts"]]
    planes = p["show"]["planes_whole"]
    centre = [sum(q[i] for q in pts) / 3 for i in range(3)]
    patches = []
    if p["space"] == "plane":
        n = planes[0][:3]
        e1 = _unit(_sub(pts[1], pts[0]))
        e2 = _unit(_cross(n, e1))
        reach = max(abs(_dot(_sub(q, centre), e)) for q in pts for e in (e1, e2)) + 1.2
        patches.append(_patch(centre, e1, e2, reach, reach))
        dirs = [e1, e2]
    else:
        d = _unit(_sub(max(pts), min(pts)))
        along = max(abs(_dot(_sub(q, centre), d)) for q in pts) + 1.2
        a = _unit(_cross(d, (0, 0, 1) if abs(d[2]) < 0.9 else (1, 0, 0)))
        b = _cross(d, a)
        dirs = [d]
        for k in range(3):
            t = math.pi * k / 3
            e2 = _add(_scale(a, math.cos(t)), _scale(b, math.sin(t)))
            patches.append(_patch(centre, d, e2, along, 2.2))
            dirs.append(e2)
    every = [q for patch in patches for q in patch] + pts
    box = {k: (math.floor(min(0, *(q[i] for q in every))) - 0.5, math.ceil(max(0, *(q[i] for q in every))) + 0.5)
           for i, k in enumerate("xyz")}
    if p["space"] == "plane":
        turn, tilt = Space.best_view(dirs, turns=range(-180, 180, 5), faces=[planes[0][:3]], axis_lines=True)
    else:
        turn, tilt = _hinge_view(d, dirs[1:])
    (x0, x1), (y0, y1), (z0, z1) = box.values()
    drawn = every + [(0, 0, 0), (x1, 0, 0), (0, y1, 0), (0, 0, z1)] + [(a, b, 0) for a in (x0, x1) for b in (y0, y1)]
    probe = Space(**box, turn=turn, tilt=tilt, scale=1, pad=0, fit=drawn)
    f = Space(**box, turn=turn, tilt=tilt, scale=min(44.0, 330 / max(probe.width, probe.height)), pad=28, fit=drawn)
    f.floor()
    f.axes(names=("X", "Y", "Z"))
    for patch in patches:
        f.polygon(patch, "green", opacity=0.14, width=1.3)
    avoid = []  # the names may sit on the light planes, not on the points, the line or the drops
    if p["space"] == "hinge":
        f.line(pts[0], pts[1], "gray", width=1.4, dashed=True)
    if p["space"] == "plane":
        for k in range(3):
            f.segment(pts[k], pts[(k + 1) % 3], "gray", width=1.2)
    for q in pts:
        f.drop(q, axes=False)
        f.point(q, color="ink", r=3.8)
    if p["space"] == "plane":
        avoid += [(pts[k], pts[(k + 1) % 3]) for k in range(3)]
    else:
        avoid.append((min(pts), max(pts)))
    avoid += [((q[0], q[1], 0), q) for q in pts] + pts
    for k, q in enumerate(pts):
        f.label(q, f"P_{k + 1}", "ink", **f.place(q, f"P_{k + 1}", avoid, dist=12, axes=True))
    return f


# ---- disparities

def _pixel_plane(points):
    """The image around the pixels (1..9 on both axes), y down, with grid and numbers."""
    xs = [q[0] for q in points]
    ys = [q[1] for q in points]
    f = Plane(x=(min(0, min(xs) - 1), max(10, max(xs) + 1)), y=(min(0, min(ys) - 1), max(10, max(ys) + 1)),
              y_down=True, scale=24, pad=24)
    f.grid().axes()
    f.numbers(2)
    return f


def three_samples(p, lang="en"):
    """Checkpoint 3: the three pixels in the image, each with its disparity (k unknown)."""
    pix = p["pix"]
    f = _pixel_plane(pix)
    texts = [f"d = {p['dis'][0]}", f"d = {p['dis'][1]}", "d = k"]
    for q, colour in zip(pix, ("blue", "blue", "ink")):
        f.point(q, color=colour, r=4.5, hollow=colour == "ink")
    for q, t, colour in zip(pix, texts, ("blue", "blue", "ink")):
        f.label(q, t, colour, **f.place(q, t, pix, dist=12))
    return f


def four_samples(p, lang="en"):
    """Checkpoint 4: the three pixels of both frames and the fourth pixel Q, without the line through
    them (a field asks for it)."""
    pix, Q = p["pix"], p["Q"]
    f = _pixel_plane([*pix, Q])
    for q in pix:
        f.point(q, color="blue", r=4.5)
    f.point(Q, color="orange", r=4.5)
    for k, q in enumerate(pix):
        f.label(q, f"p_{k + 1}", "blue", **f.place(q, f"p_{k + 1}", [*pix, Q], dist=12))
    f.label(Q, "Q", "orange", **f.place(Q, "Q", pix, dist=12))
    return f


def disparity_line(p, lang="en"):
    """Checkpoint 3, after: the disparity along the line of the pixels, against x. Over a plane it
    changes evenly, so the first two samples fix a straight line, and with it the third (green)."""
    xs = [q[0] for q in p["pix"]]
    d1, d2 = p["dis"]
    slope = Fraction(d2 - d1, xs[1] - xs[0])
    needed = d1 + slope * (xs[2] - xs[0])
    D1 = 5 * math.ceil((float(max(d1, d2, needed)) + 2) / 5)
    k = 8.0 / D1  # disparity to drawing units: the chart is 8 units tall

    def y(d):
        return float(d) * k

    X0, X1 = 0, 10
    f = Plane(x=(X0 - 0.4, X1 + 0.6), y=(-0.2, 8.9), scale=24, pad=26)
    for d in range(0, D1 + 1, 5):
        f.segment((X0, y(d)), (X1, y(d)), "#e8eaee", width=1)
        f.note((X0, y(d)), _num(d), offset=(-8, 0), anchor="end")
    for x in range(X0, X1 + 1, 2):
        f.note((x, 0), str(x), offset=(0, 12))
    f.arrow((X0, 0), (X1 + 0.5, 0), "gray", width=1.2)
    f.arrow((X0, 0), (X0, 8.7), "gray", width=1.2)
    f.label((X1 + 0.5, 0), "x", "gray", offset=(-4, -12))
    f.label((X0, 8.7), "d", "gray", offset=(12, 4))
    at = [(x, y(d)) for x, d in zip(xs, [d1, d2, needed])]
    # the straight line of the first two samples, as far as the chart goes
    ends = [(x, y(d1 + slope * (x - xs[0]))) for x in (X0, X1)]
    for i, (x, v) in enumerate(ends):
        if not 0 <= v <= 8:  # cut where it leaves the chart at the top or the bottom
            edge = 0 if v < 0 else D1
            ends[i] = (xs[0] + float((edge - d1) / slope), y(edge))
    f.segment(ends[0], ends[1], "gray", width=1.6, dashed=True)
    for q in at[:2]:
        f.point(q, color="blue", r=4.5)
    f.point(at[2], color="green", r=5)
    avoid = [(ends[0], ends[1]), *at, ((X0, 0), (X1 + 0.5, 0)), ((X0, 0), (X0, 8.7))]
    for q, t, c in zip(at, (_num(d1), _num(d2), "k = " + _num(needed)), ("blue", "blue", "green")):
        f.label(q, t, c, **f.place(q, t, avoid, dist=12))
    return f


def planes_on_a_hinge(p, lang="en"):
    """Checkpoint 4, after: the image as a floor and disparity as height. Over the three pixels the
    samples of the flat frame stand as posts; the planes through them turn about their tops (purple),
    and the post at Q picks one (green). The planes are drawn over a band of the floor from the line of
    the pixels to a little past Q, and seen across that line, so that they fan out."""
    pix, Q, dq = p["pix"], p["Q"], p["dq"]
    flat = p["da"] if p["show"]["flat"] == "A" else p["db"]
    best, n = _plane_through(pix, flat, Q, dq)
    d = _unit(_sub(pix[1], pix[0]))
    across = [-d[1], d[0]]
    base = [float(t) for t in pix[0]]
    ts = [_dot(_sub(q, base), d) for q in [*pix, Q]]
    side = _dot(_sub(Q, base), across)
    if side < 0:  # the band runs from the line to Q's side
        across, side = [-across[0], -across[1]], -side
    t0, t1 = min(ts) - 0.8, max(ts) + 0.8
    w0, w1 = -0.6, max(side, 2.5) + 0.8

    def at(t, s):
        return _add(base, _add(_scale(d, t), _scale(across, s)))

    corners = [at(t0, w0), at(t1, w0), at(t1, w1), at(t0, w1)]

    def height(q, plane):
        return float(plane[0]) * q[0] + float(plane[1]) * q[1] + float(plane[2])

    # the other planes: best + t n, with t so that the band's far edge moves by a third of the tallest post
    span = float(max(max(flat), dq))
    edge = abs(float(_dot(n, [*at((t0 + t1) / 2, w1), 1])))
    family = [_add([float(v) for v in best], _scale([float(v) for v in n], s * span / 3 / edge)) for s in (-1, 1)]
    tops = [height(q, pl) for q in corners for pl in [best, *family]] + [float(v) for v in flat] + [float(dq)]
    low, high = min(0.0, *tops), max(tops)
    xs = [q[0] for q in corners]
    ys = [q[1] for q in corners]
    reach = max(max(xs) - min(xs), max(ys) - min(ys))
    zk = 0.75 * reach / (high - low)  # disparity to drawing units: the box about as tall as it is wide

    def lift(q, dz):
        return (q[0], q[1], dz * zk)

    box = {"x": (math.floor(min(xs)), math.ceil(max(xs))), "y": (math.floor(min(ys)), math.ceil(max(ys))),
           "z": (low * zk, high * zk)}
    # the green plane open, and the posts apart: the steps between their feet not seen end-on
    normal = [float(best[0]) * zk, float(best[1]) * zk, -1]
    steps = [[Q[0] - q[0], Q[1] - q[1], 0] for q in pix] + [[*d, 0], [*across, 0], (0, 0, 1)]
    turn, tilt = Space.best_view(steps, turns=range(-180, 180, 5), axes=False, faces=[normal])
    probe = Space(**box, turn=turn, tilt=tilt, scale=1, pad=0)
    f = Space(**box, turn=turn, tilt=tilt, scale=min(34.0, 340 / max(probe.width, probe.height)), pad=24)
    f.floor()
    a, b = at(t0, 0), at(t1, 0)
    f.segment((*a, 0), (*b, 0), "gray", width=1.2, dashed=True)
    for q, dz in zip(pix, flat):
        f.segment((*q, 0), lift(q, dz), "blue", width=3)
    f.segment((*Q, 0), lift(Q, dq), "orange", width=3)
    for pl in family:
        f.polygon([lift(q, height(q, pl)) for q in corners], "purple", opacity=0.07, width=1.2, dashed=True)
    f.polygon([lift(q, height(q, best)) for q in corners], "green", opacity=0.2, width=1.6)
    f.segment(lift(a, height(a, best)), lift(b, height(b, best)), "ink", width=1.4)
    for q, dz in zip(pix, flat):
        f.point(lift(q, dz), color="blue", r=3.6)
    f.point(lift(Q, dq), color="orange", r=4)
    top = lift(Q, dq)
    f.label(top, "Q", "orange", **f.place(top, "Q", [lift(q, dz) for q, dz in zip(pix, flat)], dist=12))
    return f

