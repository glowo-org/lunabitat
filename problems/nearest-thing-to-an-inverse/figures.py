"""Figures of nearest-thing-to-an-inverse (D-020), and the numbers its pages show (`show`).

Two kinds of picture.

The scene from above: x to the right and y up. A camera far away is drawn as a line of sight, the
line a . X = b of the points it reads as b, in the camera's colour, with a small mark at the end it
stands on. No page says which end that is, and no answer needs it; the pictures keep to one rule:
the readings grow to the camera's right, so it looks along a turned a quarter turn anticlockwise,
(-a_2, a_1), and stands at the other end of its line (`_stands`). Cameras whose rows are positive
multiples of one vector therefore stand on the same side.

Space (the page after checkpoint 2): the three axes of the scene, z up, and the line of all the
points that are drawn at one image point. The side it is seen from is chosen per variant (`_space`),
from all around: the plane of the origin and the line lies differently every time, and the arrow to
the nearest point and the way to the point with z = 0 must be seen apart. Every such side is a
plain view of a right-handed frame, never a mirror image. Nothing the page says depends on the side:
it shows a line, the origin and two points of the line, each where its coordinates put it; the
arrow to the nearest point is also drawn shorter than the way to the other one on every variant.

One colour for one role on every page: blue is camera 1 and what belongs to it (in checkpoint 2,
the only camera and its line of sight), orange camera 2, teal camera 3; green is the answer of the
pseudo-inverse, and the line of all least-squares points; purple is something derived (the
direction d, the cut answer); red is a slip; ink is a given point (the image point p, the true
point X_0); gray are guides.

Briefs draw the givens only: the lines of sight of the readings (in checkpoint 4 those of the exact
readings, which cross at the given true point), the columns of P, the true point.
Never the point a field asks for, and no grid: the axes have numbers, and the points asked for
have denominators (variants.py), so they cannot be read off.

The camera of the overview, a = (2, 1), is no variant's (variants.py keeps it out).
"""
import math
from fractions import Fraction

from draw import Plane, Space, View, fit, tick_step

EX_A = (2, 1)                                  # the camera of the overview
EX_POINTS = ((1, 1), (0, 3), (2, 2))           # the points it reads: 3, 3 and 6
SIGMA = (Fraction(5), Fraction(1, 10))         # the singular values of checkpoint 4, on every variant
CAMERAS = ("blue", "orange", "teal")

WORDS = {
    "en": {"far": "the camera, far away", "image": "its image line",
           "much": "too much", "little": "too little", "cut": "the cut answer"},
    "vi": {"far": "máy ảnh, ở rất xa", "image": "đường ảnh của nó",
           "much": "dư", "little": "thiếu", "cut": "đáp án đã cắt"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- arithmetic in fractions (the steps of the pages; nothing is read from ref.py)

def _T(M):
    return [list(r) for r in zip(*M)]


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _apply(M, v):
    return [sum(m * x for m, x in zip(r, v)) for r in M]


def _inv2(M):
    (a, b), (c, d) = M
    det = a * d - b * c
    return [[Fraction(d, det), Fraction(-b, det)], [Fraction(-c, det), Fraction(a, det)]]


def _fl(v):
    return [float(x) for x in v]


def _frac(v) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{'-' if v < 0 else ''}\\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _dec(v) -> str:
    """A number with at most three decimals, as a decimal."""
    text = f"{float(v):.3f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def _tall(p):
    """Checkpoint 1: A+, the point, the readings it would give, the leftovers, and where each two
    lines of sight cross (cameras 1 and 2 first)."""
    A, b = p["A"], p["b"]
    Ap = _mul(_inv2(_mul(_T(A), A)), _T(A))
    X = _apply(Ap, b)
    fitted = _apply(A, X)
    corners = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        corners.append(_apply(_inv2([A[i], A[j]]), [b[i], b[j]]))
    return Ap, X, fitted, [y - f for y, f in zip(b, fitted)], corners


def _wide(p):
    """Checkpoint 2: P+, the point, the coefficients c of the rows (P P^T c = p), the whole direction
    d the camera looks along, and the solution with z = 0."""
    P, pix = p["P"], p["pix"]
    inv = _inv2(_mul(P, _T(P)))
    Pp = _mul(_T(P), inv)
    X = _apply(Pp, pix)
    r, s = P
    d = [r[1] * s[2] - r[2] * s[1], r[2] * s[0] - r[0] * s[2], r[0] * s[1] - r[1] * s[0]]
    g = math.gcd(*d)
    d = [x // g for x in d]
    if next(x for x in d if x) < 0:
        d = [-x for x in d]
    two = _apply(_inv2([r[:2], s[:2]]), pix)
    return Pp, X, _apply(inv, pix), d, [two[0], two[1], Fraction(0)]


def _same(p):
    """Checkpoint 3: S+ = S^T / (k.k w.w), the point, the level of the least-squares line
    w . X = level, each camera's own level, and the least-squares point with y = 0."""
    S, r, w, k = p["S"], p["r"], p["w"], p["k"]
    ww, kk = sum(x * x for x in w), sum(x * x for x in k)
    Sp = [[Fraction(row[i], kk * ww) for row in S] for i in range(2)]
    X = _apply(Sp, r)
    level = Fraction(sum(a * b for a, b in zip(k, r)), kk)
    own = [Fraction(ri, ki) for ri, ki in zip(r, k)]
    return Sp, X, level, own, [level / w[0], Fraction(0)], ww, kk


def _close(p):
    """Checkpoint 4 in fractions: U, V, A, the true point, the exact readings and those that came,
    U^T b for both, the answer and the cut answer."""
    U = [[Fraction(x, 5) for x in r] for r in p["U5"]]
    V = [[Fraction(x, 5) for x in r] for r in p["V5"]]
    A = _mul(_mul(U, [[SIGMA[0], 0], [0, SIGMA[1]]]), _T(V))
    X0, b0, b = ([Fraction(str(x)) for x in p[name]] for name in ("X0", "b0", "b4"))
    c, c0 = _apply(_T(U), b), _apply(_T(U), b0)
    scaled = [c[0] / SIGMA[0], c[1] / SIGMA[1]]
    X = [scaled[0] * V[i][0] + scaled[1] * V[i][1] for i in range(2)]
    cut = [scaled[0] * V[i][0] for i in range(2)]
    return {"U": U, "V": V, "A": A, "X0": X0, "b0": b0, "b": b, "c": c, "c0": c0, "scaled": scaled, "X": X, "cut": cut}


# ---- the scene from above

def _plane(points, room=330, high=64, low=24, margin=1, shown=None):
    """The frame around the points, with numbers on its axes: every second one only where the point
    `shown` would lie under a number."""
    x, y, scale = fit([_fl(q) for q in points], room, high=high, low=low, margin=margin)
    f = Plane(x, y, scale=scale)
    f.step = tick_step(scale)
    if shown and any(_px_gap(f, shown, seg) < 9 for seg in _tick_numbers(f)):
        f.step *= 2
    f.axes(ticks=f.step)
    return f


def _zoom(points, room=330, pad=0.3, least=1.0):
    """A frame cut close around the points, for a picture that does not hold the origin."""
    xs, ys = [float(q[0]) for q in points], [float(q[1]) for q in points]
    size = max(max(xs) - min(xs), max(ys) - min(ys), least)
    grow = pad * size
    x = (min(xs) - grow, max(xs) + grow)
    y = (min(ys) - grow, max(ys) + grow)
    return Plane(x, y, scale=room / max(x[1] - x[0], y[1] - y[0]), pad=24)


def _stands(a, seg):
    """The end of the visible piece of a line of sight on which its camera stands (see the docstring)."""
    d = (-a[1], a[0])
    return min(seg, key=lambda q: q[0] * d[0] + q[1] * d[1])


def _sight(f, a, b, color, back=18.0, width=1.8, mark=True, half=7.0, start=None, clear=()):
    """The line of sight a . X = b across the frame, with the mark of its camera `back` pixels in from
    the end it stands on: a small body with the lens towards the scene. `start` is another point to count
    `back` from (its foot on the line); `clear` are spots the mark keeps off, like the axis names.
    Returns the visible piece of the line and the middle of the mark."""
    a = _fl(a)
    line = (a[0], a[1], -float(b))
    seg = f.visible_abc(line)
    if not seg:
        return None, None
    f.line_abc(line, color, width=width)
    if not mark:
        return seg, None
    n = math.hypot(*a)
    u, s, k = (-a[1] / n, a[0] / n), (a[0] / n, a[1] / n), 1 / f.s      # looking, along the image line, a pixel
    end = _stands(a, seg)
    if start is not None:
        t = (float(b) - a[0] * start[0] - a[1] * start[1]) / (n * n)
        end = (start[0] + t * a[0], start[1] + t * a[1])
    names = [f.px((f.x1, 0)), f.px((0, f.y1))]            # where the axes end and their names stand
    for _ in range(4):                                    # a mark there moves further in
        c = (end[0] + u[0] * back * k, end[1] + u[1] * back * k)
        if all(math.dist(f.px(c), q) > 30 for q in names) and all(math.dist(f.px(c), f.px(q)) > 17 for q in clear):
            break
        back += 26

    def at(along, forward):
        return (c[0] + (s[0] * along + u[0] * forward) * k, c[1] + (s[1] * along + u[1] * forward) * k)

    f.polygon([at(-half, -4.5), at(half, -4.5), at(half, 4.5), at(-half, 4.5)], color, opacity=0.9, width=1.0)
    f.polygon([at(-2.5, 4.5), at(2.5, 4.5), at(4.5, 9.5), at(-4.5, 9.5)], color, opacity=0.9, width=1.0)
    return seg, c


def _tick_middles(f):
    return [((q[0] + r[0]) / 2, (q[1] + r[1]) / 2) for q, r in _tick_numbers(f)]


def _number(f, c, a, text, color, lines, side=None):
    """The number of a camera beside its mark, off the lines."""
    a = _fl(a)
    n = math.hypot(*a)
    k = 1 / f.s
    spots = [(c[0] + sign * a[0] / n * 17 * k, c[1] + sign * a[1] / n * 17 * k) for sign in ((1, -1) if side is None else (side,))]

    def clear(q):
        Q = f.px(q)
        inside = 10 < Q[0] < f.width - 10 and 10 < Q[1] < f.height - 10
        gap = min((_px_gap(f, q, seg) for seg in lines if seg), default=99.0)
        return (inside, gap)

    best = max(spots, key=clear)
    f.label(best, text, color)


def _px_gap(f, q, seg) -> float:
    """How far the point q is from a segment, in pixels."""
    (x, y), (x0, y0), (x1, y1) = f.px(q), f.px(seg[0]), f.px(seg[1])
    dx, dy = x1 - x0, y1 - y0
    t = max(0.0, min(1.0, ((x - x0) * dx + (y - y0) * dy) / ((dx * dx + dy * dy) or 1.0)))
    return math.hypot(x - x0 - t * dx, y - y0 - t * dy)


def _cameras(f, rows, readings, backs=None, numbers=True, half=7.0):
    """Every camera's line of sight with its mark and its number. Returns the visible pieces."""
    drawn = []
    for i, (a, b) in enumerate(zip(rows, readings)):
        seg, c = _sight(f, a, b, CAMERAS[i], back=(backs[i] if backs else 18.0), half=half, clear=_tick_middles(f))
        drawn.append((seg, c, a))
    lines = [seg for seg, _, _ in drawn]
    if numbers:
        for i, (seg, c, a) in enumerate(drawn):
            if c:
                axes = [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1)), *_tick_numbers(f)]
                _number(f, c, a, str(i + 1), CAMERAS[i], [s for j, s in enumerate(lines) if j != i] + axes)
    return lines


def _tick_numbers(f):
    """Where `axes` writes the numbers of the axes of `_plane`, each as the short segment it covers:
    `place` does not know them."""
    step, k, out = f.step, 1 / f.s, []
    for low, high, along_x in ((f.x0, f.x1, True), (f.y0, f.y1, False)):
        for i in range(math.ceil(low / step), math.floor(high / step) + 1):
            v = i * step
            if not i or v > high - 1e-9:
                continue
            half = 3.0 * len(str(abs(v))) - 2 + (3 if v < 0 else 0)          # half its width, in pixels
            out.append(((v - half * k, -13 * k), (v + half * k, -13 * k)) if along_x
                       else ((-(6 + 2 * half) * k, v), (-8 * k, v)))
    return out


def _mark(f, at, text, color, avoid, dist=13, ticks=True):
    taken = [s for s in avoid if s] + (_tick_numbers(f) if ticks else [])
    f.label(at, text, color, **f.place(at, text, avoid=taken, dist=dist))


# ---- the overview

def one_camera(p, lang="en"):
    """One camera far away: lines of sight, its image line with the readings of three points, and
    its row a at a right angle to the lines of sight."""
    w = _w(lang)
    a = EX_A
    n = math.hypot(*a)
    u, s = (-a[1] / n, a[0] / n), (a[0] / n, a[1] / n)
    f = Plane(x=(-2.4, 6.7), y=(-3.6, 4.3), scale=44)
    f.axes()
    base = (-u[0] * 2.7, -u[1] * 2.7)             # where the image line is drawn: the origin's shadow

    def shadow(reading):
        return (base[0] + reading / n * s[0], base[1] + reading / n * s[1])

    readings = sorted({a[0] * q[0] + a[1] * q[1] for q in EX_POINTS} | {0})
    for reading in readings:
        foot = shadow(reading)
        far = f.visible(foot, (foot[0] + u[0], foot[1] + u[1]))
        top = max(far, key=lambda q: q[0] * u[0] + q[1] * u[1])
        f.segment(foot, top, "blue", width=1.2, dashed=True)
        f.note(foot, str(reading), color="blue", offset=(-u[0] * 15, u[1] * 15 + 1))
    f.segment(shadow(-1.6), shadow(8.2), "blue", width=3.0)
    f.note(shadow(8.2), w["image"], color="blue", offset=(7, 0), anchor="start")
    # the camera itself, behind its image line
    c = (shadow(3.3)[0] - u[0] * 0.95, shadow(3.3)[1] - u[1] * 0.95)
    k = 1 / f.s

    def at(along, forward):
        return (c[0] + (s[0] * along + u[0] * forward) * k, c[1] + (s[1] * along + u[1] * forward) * k)

    f.polygon([at(-11, -7), at(11, -7), at(11, 7), at(-11, 7)], "blue", opacity=0.9, width=1.0)
    f.polygon([at(-4, 7), at(4, 7), at(7, 14), at(-7, 14)], "blue", opacity=0.9, width=1.0)
    f.note(c, w["far"], color="blue", offset=(16, 12), anchor="start")
    f.arrow((0, 0), a, "blue", width=2.4)
    f.right_angle((0, 0), a, u, "gray")
    f.label(a, "a", "blue", offset=(13, 7))
    for q in EX_POINTS:
        f.point(q, color="ink")
        f.note(q, f"({q[0]}, {q[1]})", color="ink", offset=(9, -11), anchor="start")
    f.point((0, 0), color="ink", r=3)
    return f


# ---- checkpoint 1: three cameras

def three_cameras(p, lang="en"):
    """The brief: the three lines of sight of the readings. They form a small triangle."""
    _, _, _, _, corners = _tall(p)
    f = _plane([(0, 0), *corners], room=340, high=64, low=26)
    _cameras(f, p["A"], p["b"])
    return f


def best_point(p, lang="en"):
    """The page after: the triangle from close by, the least-squares point with its three misses,
    and the point where the lines of cameras 1 and 2 cross (the slip)."""
    A, b = p["A"], p["b"]
    _, X, _, _, corners = _tall(p)
    f = _zoom([*corners, X], room=330, pad=0.42, least=0.8)
    lines = [_sight(f, a, y, CAMERAS[i], mark=False)[0] for i, (a, y) in enumerate(zip(A, b))]
    guides = []
    for a, y in zip(A, b):
        t = (y - a[0] * X[0] - a[1] * X[1]) / (a[0] * a[0] + a[1] * a[1])
        foot = (float(X[0] + t * a[0]), float(X[1] + t * a[1]))
        f.segment(_fl(X), foot, "gray", width=1.3, dashed=True)
        guides.append((_fl(X), foot))
    f.point(_fl(corners[0]), color="red", r=5.2, hollow=True)
    f.point(_fl(X), color="green", r=5)
    _mark(f, _fl(X), "A^+b", "green", lines + guides + [_fl(corners[0])], dist=14, ticks=False)
    return f


# ---- checkpoint 2: one camera in space

def your_camera(p, lang="en"):
    """The brief: the image, with the three columns of P as arrows and the image point p."""
    P, pix = p["P"], p["pix"]
    cols = [(P[0][k], P[1][k]) for k in range(3)]
    f = _plane([(0, 0), *cols, pix], room=360, high=44, low=14)
    arrows = [((0, 0), c) for c in cols]
    for k, c in enumerate(cols):
        f.arrow((0, 0), c, CAMERAS[k], width=2.4)
    for k, c in enumerate(cols):
        _mark(f, c, f"Pe_{k + 1}", CAMERAS[k], arrows + [pix])
    f.point(pix, color="ink", r=4.4)
    _mark(f, pix, "p", "ink", arrows + list(cols))
    return f


def _space(p):
    """The frame and the side for the page after checkpoint 2: the box holds the origin, the point
    and the solution with z = 0; the side shows the two arrows from the origin apart and the line of
    sight at more than half its length."""
    _, X, _, d, Z = _wide(p)
    X, Z = _fl(X), _fl(Z)
    box = []
    for k in range(3):
        low, high = min(0.0, X[k], Z[k]), max(0.0, X[k], Z[k])
        box.append((min(-1.0, math.floor(low - 0.4)), max(1.0, math.ceil(high + 0.4))))

    def score(v):
        # neither axis of the floor end-on, or the floor is a strip and the picture has no depth
        floor = [v.page(e) for e in ((1, 0, 0), (0, 1, 0))]
        if min(v.seen) < 0.5 or min(math.hypot(*q) for q in floor) < 0.5:
            return None
        if min(abs(q[0]) / math.hypot(*q) for q in floor) < 0.3:      # nor drawn along the z axis
            return None
        if v.off_axes[0] < 0.3:                       # the arrow to the point must not lie along an axis
            return None
        apart = min(v.gaps, default=2.0)             # between the arrow to the point and the way to the ring
        return 2 * min(apart, 0.9) + min(v.seen) + v.seen[0] + 0.5 * min(v.off_axes[0], 0.5)

    # from any side: the plane of the origin and the line lies differently on every variant
    turn, tilt = Space.best_view([[X, Z], [d]], turns=range(-180, 180, 5), tilts=(18, 24, 30, 36), score=score)
    view = View(turn, tilt)
    # the frame holds what is drawn, not the whole box: the floor, the axes and the line of sight
    held = [(x, y, 0) for x in box[0] for y in box[1]] + [(0, 0, z) for z in box[2]] + _through(box, X, d)
    corners = [view.page(q) for q in held]
    wide = max(max(q[0] for q in corners) - min(q[0] for q in corners), max(q[1] for q in corners) - min(q[1] for q in corners))
    return box, turn, tilt, min(54.0, 400 / wide), held


def _through(box, at, d):
    """The two points where the line through `at` along d leaves the box (what `Space.line` draws)."""
    lo, hi = -math.inf, math.inf
    for k, (low, high) in enumerate(box):
        if d[k]:
            a, b = sorted(((low - at[k]) / d[k], (high - at[k]) / d[k]))
            lo, hi = max(lo, a), min(hi, b)
    return [tuple(at[k] + t * d[k] for k in range(3)) for t in (lo, hi)]


def nearest_on_the_line(p, lang="en"):
    """The page after: the line of all the points drawn at p, the point P+ p on it nearest to the
    origin, with the right angle there, and the solution with z = 0 (the slip), which lies on the floor."""
    _, X, _, d, Z = _wide(p)
    X, Z = _fl(X), _fl(Z)
    box, turn, tilt, scale, held = _space(p)
    f = Space(*box, turn=turn, tilt=tilt, scale=scale, fit=held)
    f.floor(step=1 if scale >= 24 else 2)
    f.axes()
    ahead = tuple(X[k] + d[k] for k in range(3))
    f.line(X, ahead, "blue", width=2.0)
    f.drop(X, axes=False)
    f.segment((0, 0, 0), Z, "red", width=1.5, dashed=True)
    f.arrow((0, 0, 0), X, "green", width=2.6)
    f.right_angle(X, (0, 0, 0), ahead, "green", size=11)
    f.point(Z, color="red", r=5, hollow=True)
    f.point(X, color="green", r=3.6)
    behind = tuple(X[k] - d[k] for k in range(3))
    avoid = [((0, 0, 0), X), ((0, 0, 0), Z), (behind, ahead), (tuple(X[k] - 3 * d[k] for k in range(3)), tuple(X[k] + 3 * d[k] for k in range(3)))]
    f.label(X, "P^+p", "green", **f.place(X, "P^+p", avoid=avoid, dist=15, axes=True))
    f.label(Z, "z = 0", "red", **f.place(Z, "z = 0", avoid=avoid, dist=14, axes=True))
    return f


# ---- checkpoint 3: three cameras that look the same way

def _same_points(p):
    """What the pictures of checkpoint 3 must hold: the origin, the point, and the foot of each
    camera's own line."""
    _, X, level, own, Z, ww, _ = _same(p)
    w = p["w"]
    feet = [(float(o) * w[0] / ww, float(o) * w[1] / ww) for o in own]
    return X, level, own, Z, feet


def _along(p):
    """The direction d along the lines of sight as the page after checkpoint 3 writes and draws it:
    w turned by a right angle, with the sign that leads from the point away from the slip (the
    least-squares point with y = 0), where the picture has room for an arrow."""
    _, X, _, _, Z, _, _ = _same(p)
    w = p["w"]
    d = [-w[1], w[0]]
    return [-x for x in d] if (Z[0] - X[0]) * d[0] + (Z[1] - X[1]) * d[1] > 0 else d


def _same_lines(f, p, width=1.8, marks=True):
    lines = []
    for i, (a, b) in enumerate(zip(p["S"], p["r"])):
        seg, c = _sight(f, a, b, CAMERAS[i], back=16.0 + 24 * i, width=width, mark=marks, half=5.0,
                        clear=_tick_middles(f))
        lines.append(seg)
    return lines


def same_way(p, lang="en"):
    """The brief: the three parallel lines of sight of the readings."""
    X, _, _, _, feet = _same_points(p)
    f = _plane([(0, 0), X, *feet], room=340, high=70, low=30)
    _same_lines(f, p)
    return f


def shortest_of_the_best(p, lang="en"):
    """The page after: the three lines, the line of all least-squares points (dashed), the point of
    it nearest to the origin as an arrow, the direction d along the lines, and the least-squares
    point with y = 0 (the slip)."""
    X, level, _, Z, feet = _same_points(p)
    w = p["w"]
    X, Z = _fl(X), _fl(Z)
    f = _plane([(0, 0), X, Z, *feet], room=340, high=70, low=26)
    lines = _same_lines(f, p, width=1.1, marks=False)
    best = (w[0], w[1], -float(level))
    f.line_abc(best, "green", width=2.0, dashed=True)
    f.arrow((0, 0), X, "green", width=2.6)
    n = math.hypot(*w)
    d = [x / n for x in _along(p)]
    reach = min(1.2, 0.5 * math.dist(X, Z) + 0.6)
    tip = (X[0] + d[0] * reach, X[1] + d[1] * reach)
    f.right_angle(X, (0, 0), tip, "green")
    f.arrow(X, tip, "purple", width=2.4)
    f.point(Z, color="red", r=5, hollow=True)
    seg = f.visible_abc(best)
    avoid = [*lines, seg, ((0, 0), X), (X, tip)]
    _mark(f, tip, "d", "purple", avoid)
    _mark(f, (X[0] / 2, X[1] / 2), "A^+b", "green", avoid, dist=15)
    return f


# ---- checkpoint 4: two cameras that look almost the same way

def close_cameras(p, lang="en"):
    """The brief: the lines of sight of the exact readings, which cross at the true point. The lines of
    the readings that came would cross at the answer."""
    c = _close(p)
    X0 = _fl(c["X0"])
    v2 = [float(c["V"][i][1]) for i in range(2)]
    # the frame holds the same stretch of the lines on both sides of the true point: it does not say
    # on which side they cross
    ends = [(X0[0] + side * 2.2 * v2[0], X0[1] + side * 2.2 * v2[1]) for side in (-1, 1)]
    f = _plane([(0, 0), X0, *ends], room=330, high=56, low=26, margin=0.5, shown=X0)
    lines, start = [], None
    for i in range(2):
        # the second mark is counted from the first, or they may lie on each other
        seg, start = _sight(f, c["A"][i], c["b0"][i], CAMERAS[i], back=30.0 if i else 16.0, width=1.4, half=5.0,
                            start=start, clear=_tick_middles(f))
        lines.append(seg)
    f.point(X0, color="ink", r=4.2)
    _mark(f, X0, "X_0", "ink", lines, dist=14)
    return f


def error_grows(p, lang="en"):
    """The page after: the two lines from close by. They cross at the answer, far from the true
    point, which lies between them; the cut answer is the point of the picture nearest to the origin
    along v_1."""
    c = _close(p)
    X0, X, cut = _fl(c["X0"]), _fl(c["X"]), _fl(c["cut"])
    f = _zoom([X0, X, cut], room=340, pad=0.22, least=1.2)
    lines = [_sight(f, c["A"][i], c["b"][i], CAMERAS[i], width=1.3, mark=False)[0] for i in range(2)]
    f.point(cut, color="purple", r=4.6)
    f.point(X, color="green", r=4.6)
    f.point(X0, color="ink", r=4.2)
    marks = [X0, X, cut]
    for at, text, color in ((X0, "X_0", "ink"), (X, "A^+b", "green")):
        _mark(f, at, text, color, lines + [q for q in marks if q is not at], dist=15, ticks=False)
    f.note(cut, _w(lang)["cut"], color="purple", **f.place(cut, _w(lang)["cut"], avoid=[s for s in lines if s] + [X0, X], dist=15))
    return f


# ---- what the pages write

def _unit_tex(v, square) -> str:
    """The unit vector along the whole vector v, whose squared length is `square`, as a column with
    its factor in front."""
    root = math.isqrt(square)
    front = f"\\tfrac{{1}}{{{root}}}" if root * root == square else f"\\tfrac{{1}}{{\\sqrt{{{square}}}}}"
    return front + "\\begin{bmatrix} " + " \\\\ ".join(str(x) for x in v) + " \\end{bmatrix}"


def _root_tex(square) -> str:
    """The square root of a whole number, simplified: 15, or 5 \\sqrt{6}."""
    out = 1
    for f in range(2, math.isqrt(square) + 1):
        while square % (f * f) == 0:
            out, square = out * f, square // (f * f)
    if square == 1:
        return str(out)
    return (str(out) if out > 1 else "") + f"\\sqrt{{{square}}}"


def _mix(parts) -> str:
    """Terms with fractions joined with their signs: "\\tfrac{5}{3}\\,r_1 - r_2"."""
    out = ""
    for number, name in parts:
        size = "" if abs(number) == 1 else _frac(abs(number)) + "\\,"
        out += (("-" if number < 0 else "") if not out else (" - " if number < 0 else " + ")) + size + name
    return out


def _plus(parts) -> str:
    """Terms joined with their signs: "3 v_1 - 0.5 v_2"."""
    out = ""
    for number, name in parts:
        size = "" if abs(number) == 1 else _dec(abs(number)) + "\\,"
        if not out:
            out = ("-" if number < 0 else "") + size + name
        else:
            out += (" - " if number < 0 else " + ") + size + name
    return out


def show(p, lang="en"):
    """The answers and the steps of the after pages, as the pages write them, one dict per
    checkpoint: fractions as LaTeX for checkpoints 1 to 3, decimals for checkpoint 4."""
    w = _w(lang)
    A, b = p["A"], p["b"]
    Ap, X, fitted, left, corners = _tall(p)
    k1 = {"Ap": [[_frac(x) for x in r] for r in Ap], "X": [_frac(x) for x in X],
          "fitted": [_frac(x) for x in fitted], "left": [_frac(x) for x in left],
          "two": [_frac(x) for x in corners[0]],
          "L": [[_frac(x) for x in r] + ["0"] for r in _inv2([A[0], A[1]])]}

    P, pix = p["P"], p["pix"]
    Pp, X2, y, d, Z = _wide(p)
    k2 = {"Pp": [[_frac(x) for x in r] for r in Pp], "X": [_frac(x) for x in X2],
          "d": d, "Z": [_frac(x) for x in Z],
          "len2": _frac(sum(x * x for x in X2)), "len2_Z": _frac(sum(x * x for x in Z)),
          }
    k2["rows"] = _mix([(y[0], "r_1"), (y[1], "r_2")])

    S, wv, k = p["S"], p["w"], p["k"]
    _, X3, level, _, Z3, ww, kk = _same(p)
    k3 = {"sigma": _root_tex(kk * ww), "u": _unit_tex(k, kk), "v": _unit_tex(wv, ww),
          "X": [_frac(x) for x in X3],
          "d": _along(p), "G": _mul(_T(S), S), "ratio": " : ".join(str(x) for x in k),
          "front": _frac(Fraction(1, kk * ww)), "vu": [[wv[i] * k[j] for j in range(3)] for i in range(2)],
          "Z": [_frac(x) for x in Z3],
          "line": _line_tex(wv, level)}

    c = _close(p)
    e = [x - y0 for x, y0 in zip(c["b"], c["b0"])]
    rows = [[float(x) for x in rw] for rw in c["A"]]
    cos = sum(x * y0 for x, y0 in zip(*rows)) / (math.hypot(*rows[0]) * math.hypot(*rows[1]))
    err = Fraction(math.isqrt(int(sum(x * x for x in e) * 10000)), 100)
    assert err * err == sum(x * x for x in e)
    move = c["scaled"][1] - c["c0"][1] / SIGMA[1]            # how far the answer went along v_2
    t = c["c0"][1] / SIGMA[1]                                # the true point's own part along v_2
    k4 = {"angle": f"{math.degrees(math.acos(min(1.0, cos))):.1f}",
          "A": [[_dec(x) for x in rw] for rw in c["A"]], "X0": [_dec(x) for x in c["X0"]],
          "b0": [_dec(x) for x in c["b0"]], "b": [_dec(x) for x in c["b"]],
          "off": [_dec(abs(x)) for x in e], "way": [w["much"] if x > 0 else w["little"] for x in e],
          "c": [_dec(x) for x in c["c"]], "c0": [_dec(x) for x in c["c0"]], "scaled": [_dec(x) for x in c["scaled"]],
          "X": [_dec(x) for x in c["X"]], "cut": [_dec(x) for x in c["cut"]],
          "sum": _plus([(c["scaled"][0], "v_1"), (c["scaled"][1], "v_2")]),
          "true_sum": _plus([(c["scaled"][0], "v_1"), (t, "v_2")]), "cut_sum": _plus([(c["scaled"][0], "v_1")]),
          "err": _dec(err), "move": _dec(abs(move)), "lost": _dec(abs(t)),
          "v1": f"\\tfrac{{1}}{{5}}({p['V5'][0][0]},\\ {p['V5'][1][0]})", "v2": f"\\tfrac{{1}}{{5}}({p['V5'][0][1]},\\ {p['V5'][1][1]})"}
    return {"k1": k1, "k2": k2, "k3": k3, "k4": k4}


def _line_tex(w, level) -> str:
    """The line w . X = level as the page writes it: "3x - 4y = 5"."""
    def term(c, name, first):
        size = "" if abs(c) == 1 else str(abs(c))
        sign = ("-" if c < 0 else "") if first else (" - " if c < 0 else " + ")
        return f"{sign}{size}{name}"
    return term(w[0], "x", True) + term(w[1], "y", False) + " = " + _frac(level)
