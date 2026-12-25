"""Figures of how-much-an-error-grows (D-020), and the numbers its pages show (`show`).

Three kinds of picture.

The scene from above (the overview, checkpoints 1 and 2): x to the right and y up. A camera far away
is drawn as in nearest-thing-to-an-inverse: as a line of sight, the line a . X = b of the points it
reads as b, in the camera's colour, with a small mark at the end it stands on. No answer needs that
end; the pictures keep to the rule of that problem: the readings grow to the camera's right, so it
looks along a turned a quarter turn anticlockwise, (-a_2, a_1), and stands at the other end
(`_stands`).

The plane of the readings (the page after checkpoint 1, left part): b_1 to the right, b_2 up.

The image (checkpoint 3): x to the right, y down, both counted from the top left corner.

One colour for one role on every page: blue is camera 1, orange camera 2, teal camera 3; ink is what
is exact (the true point, the exact readings, the edge points); red is an error and what it does
(the error of the readings, the change of the point); green is a point computed from readings that
are off; purple is something derived (the diamond, the fitted line); gray are guides.

Briefs draw the givens only: the lines of sight, the edge points. The change of a point, a diamond
and a fitted line are on the pages after.

The numbers of the overview's figure are no variant's: its cameras have the zoom 1 and stand at
35 and at 6 degrees from the middle, angles that no Pythagorean triple gives.
"""
import math
from fractions import Fraction

from draw import Plane, fit, row, tick_step

CAMERAS = ("blue", "orange", "teal")

WORDS = {
    "en": {"much": "too much", "little": "too little", "wide": "Wide: the point hardly moves.",
           "narrow": "Narrow: it moves far.", "readings": "The readings", "scene": "The scene",
           "wide_pair": "The wide pair, cameras 1 and 2", "narrow_pair": "The narrow pair, cameras 1 and 3",
           "whole": "The whole image", "close": "The square, enlarged"},
    "vi": {"much": "dư", "little": "thiếu", "wide": "Rộng: điểm gần như đứng yên.",
           "narrow": "Hẹp: điểm dời đi xa.", "readings": "Các số đọc", "scene": "Cảnh",
           "wide_pair": "Cặp rộng, máy ảnh 1 và 2", "narrow_pair": "Cặp hẹp, máy ảnh 1 và 3",
           "whole": "Cả bức ảnh", "close": "Hình vuông, phóng to"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- arithmetic in fractions (the steps of the pages; nothing is read from ref.py)

def _apply(M, v):
    return [sum(m * x for m, x in zip(r, v)) for r in M]


def _inv2(M):
    (a, b), (c, d) = M
    det = a * d - b * c
    return [[Fraction(d) / det, Fraction(-b) / det], [Fraction(-c) / det, Fraction(a) / det]]


def _fl(v):
    return [float(x) for x in v]


def _frac(v) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{'-' if v < 0 else ''}\\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _dec(v, digits: int = 4) -> str:
    """A number as a decimal with at most `digits` decimals."""
    text = f"{float(v):.{digits}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _num(v) -> str:
    """A fraction as the pages write a result: a decimal when it ends within three places, else a fraction."""
    v = Fraction(v)
    return _dec(v) if Fraction(v * 1000).denominator == 1 else _frac(v)


def _thousands(n) -> str:
    """A large whole number for LaTeX, in groups of three: 67\\,087."""
    return f"{int(round(n)):,}".replace(",", "\\,")


def _whole_root(n: int):
    r = math.isqrt(n) if n >= 0 else 0
    return r if r * r == n else None


def _root_tex(v) -> str:
    """The square root of a positive fraction, simplified: 4, \\sqrt{14}, \\sqrt{\\tfrac{14}{3}}."""
    v = Fraction(v)
    top, bottom = _whole_root(v.numerator), _whole_root(v.denominator)
    if top and bottom:
        return _frac(Fraction(top, bottom))
    return f"\\sqrt{{{_frac(v)}}}"


def _unit_tex(v) -> str:
    """The unit vector along a whole vector, with its factor in front."""
    square = sum(x * x for x in v)
    root = _whole_root(square)
    front = f"\\tfrac{{1}}{{{root}}}" if root else f"\\tfrac{{1}}{{\\sqrt{{{square}}}}}"
    return f"{front}({v[0]},\\ {v[1]})"


def _primitive(v):
    g = math.gcd(*[int(x) for x in v])
    return [int(x) // g for x in v]


# ---- checkpoint 1 in fractions

def _first(p):
    """A, the exact readings, the error, the point, its change, A^T A and the singular values."""
    A = [[Fraction(x) for x in r] for r in p["A"]]
    b = [Fraction(x) for x in p["b"]]
    db = [Fraction(str(x)) for x in p["db"]]
    inv = _inv2(A)
    X, dX = _apply(inv, b), _apply(inv, db)
    G = [[sum(A[k][i] * A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    trace, det = G[0][0] + G[1][1], G[0][0] * G[1][1] - G[0][1] ** 2
    root = _whole_root(int(trace * trace - 4 * det))
    l1, l2 = (trace + root) / 2, (trace - root) / 2
    s1, s2 = _whole_root(int(l1)), _whole_root(int(l2))
    return {"A": A, "b": b, "db": db, "X": X, "dX": dX, "G": G, "l": (int(l1), int(l2)), "s": (s1, s2),
            "det": A[0][0] * A[1][1] - A[0][1] * A[1][0]}


def _ratio(u, v) -> Fraction:
    """|u| / |v| for two vectors whose lengths hold the same root."""
    q = Fraction(sum(x * x for x in u), sum(x * x for x in v))
    top, bottom = _whole_root(q.numerator), _whole_root(q.denominator)
    assert top is not None and bottom
    return Fraction(top, bottom)


# ---- checkpoint 2 in fractions

def _rows(p):
    return [[Fraction(r[0], r[2]), Fraction(r[1], r[2])] for r in p["R"]]


def _pair(p, other: int):
    """Cameras 1 and `other` (2 or 3): the matrix, the dot product of its rows, its determinant, kappa
    and the angle between the two lines of sight in degrees."""
    rows = _rows(p)
    A = [rows[0], rows[other - 1]]
    c = A[0][0] * A[1][0] + A[0][1] * A[1][1]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    square = (1 + abs(c)) / (1 - abs(c))
    kappa = Fraction(_whole_root(square.numerator), _whole_root(square.denominator))
    return {"A": A, "c": c, "det": det, "kappa": kappa, "angle": math.degrees(math.acos(abs(float(c))))}


# ---- checkpoint 3

def _edge(p):
    """The x of the points, their mean t and offsets d, the least-squares line through the points (slope
    m, its height at the mean and at x = 0), the point that is read one pixel lower and what that does
    (to the slope, at the mean, at x = 0)."""
    xs, ys = p["xs"], p["ys"]
    t = sum(xs) // 3
    d = [x - t for x in xs]
    dd = sum(x * x for x in d)
    m = Fraction(sum(a * y for a, y in zip(d, ys)), dd)
    mid = Fraction(sum(ys), 3)
    k = max(range(3), key=lambda i: abs(d[i]))
    dm = Fraction(d[k], dd)
    return {"t": t, "d": d, "dd": dd, "m": m, "mid": mid, "k": k, "dm": dm, "dmid": Fraction(1, 3),
            "q": mid - m * t, "dq": Fraction(1, 3) - dm * t,
            "width": 20 * math.ceil((1.2 * t + 40) / 20), "height": max(ys) + 120}


def _kappa_rows(first) -> float:
    """sigma_1 / sigma_2 of the matrix with the rows (first_i, 1)."""
    trace = sum(x * x for x in first) + len(first)
    det = len(first) * sum(x * x for x in first) - sum(first) ** 2
    large = (trace + math.sqrt(trace * trace - 4 * det)) / 2
    return large / math.sqrt(det)


# ---- the scene from above (as in nearest-thing-to-an-inverse)

def _plane(points, room=330, high=64, low=24, margin=1, names=("x", "y")):
    x, y, scale = fit([_fl(q) for q in points], room, high=high, low=low, margin=margin)
    f = Plane(x, y, scale=scale)
    f.axes(names=names, ticks=tick_step(scale))
    return f


def _stands(a, seg):
    """The end of the visible piece of a line of sight on which its camera stands (see the docstring)."""
    d = (-a[1], a[0])
    return min(seg, key=lambda q: q[0] * d[0] + q[1] * d[1])


def _sight(f, a, b, color, back=18.0, width=1.8, mark=True, half=7.0, dashed=False):
    """The line of sight a . X = b across the frame, with the mark of its camera `back` pixels in from
    the end it stands on: a small body with the lens towards the scene. Returns the visible piece of
    the line and the middle of the mark."""
    a = _fl(a)
    line = (a[0], a[1], -float(b))
    seg = f.visible_abc(line)
    if not seg:
        return None, None
    f.line_abc(line, color, width=width, dashed=dashed)
    if not mark:
        return seg, None
    n = math.hypot(*a)
    u, s, k = (-a[1] / n, a[0] / n), (a[0] / n, a[1] / n), 1 / f.s      # looking, along the image line, a pixel
    end = _stands(a, seg)
    names = [f.px((f.x1, 0)), f.px((0, f.y1))]            # where the axes end and their names stand
    for _ in range(4):                                    # a mark there moves further in
        c = (end[0] + u[0] * back * k, end[1] + u[1] * back * k)
        if all(math.dist(f.px(c), q) > 30 for q in names):
            break
        back += 26

    def at(along, forward):
        return (c[0] + (s[0] * along + u[0] * forward) * k, c[1] + (s[1] * along + u[1] * forward) * k)

    f.polygon([at(-half, -4.5), at(half, -4.5), at(half, 4.5), at(-half, 4.5)], color, opacity=0.9, width=1.0)
    f.polygon([at(-2.5, 4.5), at(2.5, 4.5), at(4.5, 9.5), at(-4.5, 9.5)], color, opacity=0.9, width=1.0)
    return seg, c


def _px_gap(f, q, seg) -> float:
    """How far the point q is from a segment, in pixels."""
    (x, y), (x0, y0), (x1, y1) = f.px(q), f.px(seg[0]), f.px(seg[1])
    dx, dy = x1 - x0, y1 - y0
    t = max(0.0, min(1.0, ((x - x0) * dx + (y - y0) * dy) / ((dx * dx + dy * dy) or 1.0)))
    return math.hypot(x - x0 - t * dx, y - y0 - t * dy)


def _number(f, c, a, text, color, lines):
    """The number of a camera beside its mark, off the lines."""
    a = _fl(a)
    n = math.hypot(*a)
    k = 1 / f.s
    spots = [(c[0] + sign * a[0] / n * 17 * k, c[1] + sign * a[1] / n * 17 * k) for sign in (1, -1)]

    def clear(q):
        Q = f.px(q)
        inside = 10 < Q[0] < f.width - 10 and 10 < Q[1] < f.height - 10
        gap = min((_px_gap(f, q, seg) for seg in lines if seg), default=99.0)
        return (inside, gap)

    f.label(max(spots, key=clear), text, color)


def _cameras(f, rows, readings, backs=None, numbers=True, half=7.0, colors=CAMERAS, width=1.8, axes=True):
    """Every camera's line of sight with its mark and its number. Returns the visible pieces."""
    drawn = []
    for i, (a, b) in enumerate(zip(rows, readings)):
        seg, c = _sight(f, a, b, colors[i], back=(backs[i] if backs else 18.0), half=half, width=width)
        drawn.append((seg, c, a))
    lines = [seg for seg, _, _ in drawn]
    if numbers:
        for i, (seg, c, a) in enumerate(drawn):
            if c:
                edges = [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))] if axes else []
                _number(f, c, a, numbers[i] if isinstance(numbers, (list, tuple)) else str(i + 1), colors[i],
                        [s for j, s in enumerate(lines) if j != i] + edges)
    return lines


# ---- the overview

def same_error(p, lang="en"):
    """Two pairs of cameras of zoom 1 look at one point. Each reading is off by the same amount: the
    crossing of the wide pair hardly moves, that of the narrow pair moves far."""
    w = _w(lang)
    point, off = (0.0, 0.9), 0.13
    out = []
    for half in (35.0, 6.0):
        t = math.radians(half)
        rows = [(math.cos(t), -math.sin(t)), (math.cos(t), math.sin(t))]
        exact = [a[0] * point[0] + a[1] * point[1] for a in rows]
        came = [exact[0] + off, exact[1] - off]
        f = Plane(x=(-2.3, 2.3), y=(-2.6, 2.6), scale=40)
        for i, a in enumerate(rows):
            f.line_abc((a[0], a[1], -came[i]), CAMERAS[i], width=1.3, dashed=True)
        _cameras(f, rows, exact, numbers=False, axes=False)
        moved = _fl(_apply(_inv2([[Fraction(x).limit_denominator(10 ** 6) for x in a] for a in rows]),
                           [Fraction(x).limit_denominator(10 ** 6) for x in came]))
        f.point(moved, color="green", r=4.4)
        f.point(point, color="ink", r=4.0)
        out.append(f)
    return row(*out, captions=[w["wide"], w["narrow"]], gap=36)


# ---- checkpoint 1: two cameras with different zooms

def _clear_names(f, lines) -> tuple:
    """How good a frame is for the lines a . X = b: whether none runs over the name of an axis, and
    whether every camera's mark, 18 pixels in from the end it stands on, keeps off the axes and names."""
    x, y = f._axis_names()
    k = 1 / f.s
    names = [(f.x0 + (q[0] + dx - f.pad) * k, f.y1 - (q[1] - f.pad) * k) for q, dx in ((x, -4), (y, 4))]
    free = marks = True
    for a, b in lines:
        seg = f.visible_abc((a[0], a[1], -b))
        free = free and min(_px_gap(f, q, seg) for q in names) > 11
        end, n = _stands(a, seg), math.hypot(*a)
        c = (end[0] - a[1] / n * 18 * k, end[1] + a[0] / n * 18 * k)
        ends = [(f.x1, 0), (0, f.y1)]                          # `_sight` moves a mark that is near one of these
        near = min(math.dist(f.px(c), f.px(q)) for q in names + ends)
        marks = marks and min(abs(c[0]), abs(c[1])) * f.s > 14 and near > 34
    return free, marks


def two_cameras(p, lang="en"):
    """The brief: the two lines of sight of the exact readings, in the best of a few frames (the first
    of them when several are as good)."""
    c = _first(p)
    lines = list(zip([_fl(a) for a in p["A"]], _fl(p["b"])))
    X = _fl(c["X"])
    corner = (max(0.0, X[0]), max(0.0, X[1]))
    frames = [_plane([(0, 0), X, (corner[0] + right, corner[1] + up)], room=330, high=56, low=24, margin=2)
              for right, up in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (0, 2), (2, 1), (0, 3))]
    f = max(frames, key=lambda g: _clear_names(g, lines))
    _cameras(f, p["A"], p["b"])
    return f


def _framed(points, scale, names, margin=30.0):
    """A plane at a given scale whose frame holds the points and `margin` pixels around them."""
    xs, ys = [float(q[0]) for q in points], [float(q[1]) for q in points]
    grow = margin / scale
    f = Plane((min(xs) - grow, max(xs) + grow), (min(ys) - grow, max(ys) + grow), scale=scale)
    step = next(k for k in (1, 2, 5, 10, 20, 50) if k * scale >= 30)
    # a name with an index hangs lower: it stands a little higher, off the arrow of its axis
    lift = 6 if "_" in names[0] else 0
    f.axes(names=("" if lift else names[0], names[1]), ticks=step)
    if lift:
        x, _ = f._axis_names()
        end = f.px((f.x1, 0))
        dy = x[1] - end[1]
        f.label((f.x1, 0), names[0], "gray", offset=(x[0] - end[0], dy - lift if dy < 0 else dy), anchor="end")
    return f


def error_ellipse(p, lang="en"):
    """The page after. Left, the plane of the readings: b, the circle of every error as long as
    yours, and your error. Right, the scene: X, the ellipse that solving makes of the circle, and the
    change of the point. Each part has the scale at which its arrow is ARROW pixels long, so a
    length in it shows as a share of b, or of X: the ellipse is as wide as the circle along X, and
    kappa times as wide across it. The long half-axis of the ellipse is the change itself."""
    w = _w(lang)
    c = _first(p)
    b, db, X, dX = _fl(c["b"]), _fl(c["db"]), _fl(c["X"]), _fl(c["dX"])
    radius = math.hypot(*db)
    s1 = c["s"][0]
    ARROW = 210.0
    # the readings
    came = (b[0] + db[0], b[1] + db[1])
    ring = [(b[0] + sx * radius, b[1] + sy * radius) for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    f = _framed([(0, 0), b, *ring], ARROW / math.hypot(*b), ("b_1", "b_2"))
    f.ellipse(b, (radius, 0), (0, radius), "gray", opacity=0.16, width=1.2)
    f.arrow((0, 0), b, "ink", width=2.2)
    f.segment(b, came, "red", width=2.6)
    f.point(came, color="red", r=3.0)
    half = (b[0] / 2, b[1] / 2)
    f.label(half, "b", "ink", **f.place(half, "b", avoid=[((0, 0), b)], dist=14))
    # the scene: the short half-axis lies along X, the long one is the change itself
    n = math.hypot(*X)
    short = (X[0] / n * radius / s1, X[1] / n * radius / s1)
    moved = (X[0] + dX[0], X[1] + dX[1])
    ends = [moved, (X[0] - dX[0], X[1] - dX[1]), (X[0] + short[0], X[1] + short[1])]
    g = _framed([(0, 0), X, *ends], ARROW / n, ("x", "y"))
    g.ellipse(X, dX, short, "gray", opacity=0.16, width=1.2)
    g.arrow((0, 0), X, "ink", width=2.2)
    g.segment(X, moved, "red", width=2.6)
    g.point(moved, color="green", r=3.6)
    half = (X[0] / 2, X[1] / 2)
    g.label(half, "X", "ink", **g.place(half, "X", avoid=[((0, 0), X)], dist=14))
    return row(f, g, captions=[w["readings"], w["scene"]], gap=30)


# ---- checkpoint 2: three cameras of zoom 1

def _towards(a):
    """The unit direction of a line of sight, from the scene towards the camera."""
    n = math.hypot(*a)
    return (a[1] / n, -a[0] / n)


def three_units(p, lang="en"):
    """The brief: the three lines of sight through the point, without axes."""
    rows = [_fl(r) for r in _rows(p)]
    f = Plane(x=(-3.0, 3.0), y=(-3.0, 3.0), scale=52)
    _cameras(f, rows, [0, 0, 0], backs=[16.0, 16.0, 44.0], axes=False)
    f.point((0, 0), color="ink", r=4.2)
    return f


def _diamond(a, b, eps):
    """The corners of the diamond |a . d| <= eps, |b . d| <= eps, in order round it."""
    inv = _inv2([[Fraction(x).limit_denominator(10 ** 6) for x in a], [Fraction(x).limit_denominator(10 ** 6) for x in b]])
    return [_fl(_apply(inv, [s * eps, t * eps])) for s, t in ((1, 1), (1, -1), (-1, -1), (-1, 1))]


def diamonds(p, lang="en"):
    """The page after: the bands of the two readings and the diamond they cross in, for the wide
    pair and for the narrow pair at the same scale; and where the error of one reading moves the
    point (camera 2 for the wide pair, camera 3 for the narrow one)."""
    w = _w(lang)
    rows = [_fl(r) for r in _rows(p)]
    eps = float(p["eps"])
    shapes = [_diamond(rows[0], rows[other], eps) for other in (1, 2)]
    reach = max(math.hypot(*q) for shape in shapes for q in shape)
    size = 1.12 * reach
    out = []
    for other, shape in zip((1, 2), shapes):
        f = Plane(x=(-size, size), y=(-size, size), scale=140 / size, pad=14)
        pair = [rows[0], rows[other]]
        colors = [CAMERAS[0], CAMERAS[other]]
        for a, color in zip(pair, colors):
            u = _towards(a)
            far = 3 * size
            band = [(u[0] * far + a[0] * eps, u[1] * far + a[1] * eps), (u[0] * far - a[0] * eps, u[1] * far - a[1] * eps),
                    (-u[0] * far - a[0] * eps, -u[1] * far - a[1] * eps), (-u[0] * far + a[0] * eps, -u[1] * far + a[1] * eps)]
            f.polygon(band, color, opacity=0.13, stroke=False, clip=True)
            f.line_abc((a[0], a[1], 0), color, width=1.2)
        f.polygon(shape, "purple", opacity=0.22, width=1.6)
        inv = _inv2([[Fraction(x).limit_denominator(10 ** 6) for x in a] for a in pair])
        moved = _fl(_apply(inv, [0, Fraction(str(p["eps"]))]))
        f.segment((0, 0), moved, "red", width=2.4)
        f.point(moved, color="green", r=3.8)
        f.point((0, 0), color="ink", r=3.8)
        out.append(f)
    return row(*out, captions=[w["wide_pair"], w["narrow_pair"]], gap=30)


# ---- checkpoint 3: three edge points

def edge_points(p, lang="en"):
    """The brief: the whole image with a small square around the three points, and that square
    enlarged, one shaded cell per point."""
    w = _w(lang)
    e = _edge(p)
    xs, ys = p["xs"], p["ys"]
    W, H = e["width"], e["height"]
    scale = 250 / max(W, H)
    f = Plane(x=(0, W), y=(0, H), y_down=True, scale=scale, pad=30)
    f.polygon([(0, 0), (W, 0), (W, H), (0, H)], "gray", opacity=0.05, width=1.2)
    half = max(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 9
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    half = max(half, 9 / scale)
    f.polygon([(cx - half, cy - half), (cx + half, cy - half), (cx + half, cy + half), (cx - half, cy + half)], "ink", opacity=0.0, width=1.4)
    f.note((0, 0), "(0, 0)", offset=(0, -9), anchor="middle")
    f.note((W, 0), f"x = {W}", offset=(0, -9), anchor="end")
    f.note((0, H), f"y = {H}", offset=(0, 14), anchor="start")
    # the square, enlarged: x and y run over whole pixels, each drawn as a cell around its centre
    side = max(max(xs) - min(xs), max(ys) - min(ys)) + 5
    x0 = (min(xs) + max(xs) - side + 1) // 2
    y0 = (min(ys) + max(ys) - side + 1) // 2
    g = Plane(x=(x0 - 0.5, x0 - 0.5 + side), y=(y0 - 0.5, y0 - 0.5 + side), y_down=True, scale=250 / side, pad=30)
    step = 1 if side <= 10 else 2
    for k in range(side + 1):
        g.segment((x0 - 0.5 + k, y0 - 0.5), (x0 - 0.5 + k, y0 - 0.5 + side), "light", width=0.7)
        g.segment((x0 - 0.5, y0 - 0.5 + k), (x0 - 0.5 + side, y0 - 0.5 + k), "light", width=0.7)
    for k in range(side):
        if (x0 + k) % step == 0:
            g.note((x0 + k, y0 - 0.5), str(x0 + k), offset=(0, -7))
        if (y0 + k) % step == 0:
            g.note((x0 - 0.5, y0 + k), str(y0 + k), offset=(-5, 4), anchor="end")
    cells = []
    for i, (x, y) in enumerate(zip(xs, ys)):
        g.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], "ink", opacity=0.75, width=1.0)
        cells.append((x, y))
    def around(q):
        return [q] + [(q[0] + sx * 0.5, q[1] + sy * 0.5) for sx in (-1, 1) for sy in (-1, 1)]

    for i, (x, y) in enumerate(cells):
        others = [r for q in cells if q != (x, y) for r in around(q)]
        g.label((x, y), f"P_{i + 1}", "ink", **g.place((x, y), "P_1", avoid=others, dist=20))
    return row(f, g, captions=[w["whole"], w["close"]], gap=30)


def two_lines(p, lang="en"):
    """The page after: the whole image with the least-squares line through the three points, and the
    line after one point is read one pixel lower. At x = 0 the two are far apart; at the mean of the
    x they are a third of a pixel apart."""
    e = _edge(p)
    W, H = e["width"], e["height"]
    t = e["t"]
    scale = 330 / max(W, H)
    f = Plane(x=(0, W), y=(0, H), y_down=True, scale=scale, pad=34)
    f.polygon([(0, 0), (W, 0), (W, H), (0, H)], "gray", opacity=0.05, width=1.2)
    m, q, m2, q2 = float(e["m"]), float(e["q"]), float(e["m"] + e["dm"]), float(e["q"] + e["dq"])
    f.segment((t, 0), (t, H), "gray", width=1.0, dashed=True)
    f.segment((0, q2), (W, q2 + m2 * W), "purple", width=1.4, dashed=True)
    f.segment((0, q), (W, q + m * W), "purple", width=2.0)
    f.segment((0, q), (0, q2), "red", width=3.0)
    f.point((0, q), color="purple", r=3.4)
    f.point((0, q2), color="purple", r=3.4, hollow=True)
    mid = float(e["mid"])
    f.point((t, mid), color="ink", r=4.0)
    f.note((0, 0), "x = 0", offset=(0, -10), anchor="middle")
    f.note((t, 0), f"x = {t}", offset=(0, -10), anchor="middle")
    return f


# ---- what the pages write

def show(p, lang="en"):
    """The givens as the pages write them and the steps of the after pages, one dict per checkpoint."""
    w = _w(lang)

    c = _first(p)
    s1, s2 = c["s"]
    kappa = Fraction(s1, s2)
    rel_b, rel_x = _ratio(c["db"], c["b"]), _ratio(c["dX"], c["X"])
    assert rel_x / rel_b == kappa
    u1, u2 = _primitive(c["b"]), _primitive([x * 100 for x in c["db"]])
    k1 = {"db": [_dec(x) for x in c["db"]], "came": [_dec(x + e) for x, e in zip(c["b"], c["db"])],
          "off": [_dec(abs(x)) for x in c["db"]], "way": [w["much"] if x > 0 else w["little"] for x in c["db"]],
          "X": [int(x) for x in c["X"]], "dX": [_dec(x) for x in c["dX"]],
          "rel_b": _frac(rel_b), "rel_x": _frac(rel_x),
          "kappa": _frac(kappa), "G": [[int(x) for x in r] for r in c["G"]],
          "l1": c["l"][0], "l2": c["l"][1], "s1": s1, "s2": s2, "k2": _frac(kappa * kappa),
          "u1": _unit_tex(u1), "u2": _unit_tex(u2),
          "det": abs(int(c["det"])), "det_small": _dec(Fraction(abs(c["det"]), 10000), 4)}

    rows = _rows(p)
    wide, narrow = _pair(p, 2), _pair(p, 3)
    eps = Fraction(str(p["eps"]))
    dX = _apply(_inv2(narrow["A"]), [0, eps])
    move = eps / abs(narrow["det"])
    least, most = (float(eps) / math.sqrt(1 + sign * abs(float(narrow["c"]))) for sign in (1, -1))     # eps / sigma

    def pair_tex(q):
        return {"A": [[_frac(x) for x in r] for r in q["A"]], "c": _frac(abs(q["c"])), "kappa": _frac(q["kappa"]),
                "kappa_plain": _num(q["kappa"]) if Fraction(q["kappa"] * 100).denominator == 1 else _dec(q["kappa"], 2),
                "angle": f"{q['angle']:.1f}", "plus": abs(q["c"]).denominator + abs(q["c"]).numerator,
                "minus": abs(q["c"]).denominator - abs(q["c"]).numerator}

    k2 = {"a": ["(" + ",\\ ".join(_frac(x) for x in r) + ")" for r in rows], "wide": pair_tex(wide), "narrow": pair_tex(narrow),
          "eps": _dec(eps), "dX": [_num(x) for x in dX], "move": _num(move),
          "move_wide": _dec(eps / abs(wide["det"]), 2), "times": _num(eps * narrow["kappa"]),
          "least": _dec(least, 3), "most": _dec(most, 3)}

    e = _edge(p)
    xs, ys, d, dd, t = p["xs"], p["ys"], e["d"], e["dd"], e["t"]
    square, total = sum(x * x for x in xs), sum(xs)
    trace, det = square + 3, 3 * dd
    raw = _kappa_rows(xs)
    cos = total / math.sqrt(square * 3)
    k3 = {"points": [f"({x},\\ {y})" for x, y in zip(xs, ys)], "xs": xs, "t": t, "d": d, "dd": dd,
          "square": _thousands(square), "total": total, "trace": _thousands(trace), "det": det,
          "raw": _thousands(raw),
          "centred": _root_tex(Fraction(dd, 3)), "centred_plain": _dec(math.sqrt(dd / 3), 2),
          "over3": _frac(Fraction(dd, 3)),
          "xn": [_dec(x / math.sqrt(dd / 3), 3) for x in d],
          "angle": f"{math.degrees(math.acos(min(1.0, cos))):.2f}", "longer": _thousands(math.sqrt(square / 3)),
          "k": e["k"] + 1, "dq": _dec(abs(e["dq"]), 0 if abs(e["dq"]) >= 20 else 1),
          "scaled": _thousands(_kappa_rows([x / t for x in xs])),
          "width": e["width"], "height": e["height"]}
    return {"k1": k1, "k2": k2, "k3": k3}
