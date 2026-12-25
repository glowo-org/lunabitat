"""Figures of distance-in-units-of-spread (D-020), and the numbers its pages show (`show`).

Every picture of the image has x to the right and y down, in pixels counted from the centre of the
image; the whitened pictures keep that sense, so none of them is mirrored: Q is a rotation.

One colour for one role on every page: green is the track (its predicted position, the ellipse of
its cloud, the axes of the cloud); blue is the detection a and orange the detection b; purple is
the third detection, g, of the zoomed image; gray is a guide (the places of the cloud, a circle of
plain distance, the gate).

Briefs draw the givens only: the track with its ellipse, which every brief gives, the detections,
and in checkpoint 2 sixty places of the cloud. No brief draws an ellipse through a detection,
a whitened point or a distance. The sixty places are one fixed list of points with the mean 0 and
the covariance I (`ROUND`), carried into the image by the square root of C: whitening brings back
the list itself.

The overview's picture is a fixed example without numbers; its cloud is no variant's.
"""
import math
from fractions import Fraction

from draw import Plane, fit, row, tick_step

GATE = 5.99   # the squared distance of the gate, as on the pages

WORDS = {
    "en": {
        "pixels": "in pixels: circles around $\\mu$", "sigmas": "in sigmas: the ellipse, blown up",
        "image": "the image, in pixels", "white": "whitened: $z = W(p - \\mu)$",
        "zca": "ZCA: $z = W(p - \\mu)$", "pca": "PCA: $u = Λ^{-1/2} Q^\\top (p - \\mu)$",
        "before": "before the zoom", "after": "after the zoom",
        "in": "in", "out": "out",
        "size": {(2, 1): "twice as large", (3, 1): "three times as large", (1, 2): "half as large"},
        "passes": "is inside it", "fails": "is outside it",
    },
    "vi": {
        "pixels": "theo điểm ảnh: đường tròn quanh $\\mu$", "sigmas": "theo sigma: hình elip phóng to dần",
        "image": "ảnh, tính bằng điểm ảnh", "white": "sau khi làm trắng: $z = W(p - \\mu)$",
        "zca": "ZCA: $z = W(p - \\mu)$", "pca": "PCA: $u = Λ^{-1/2} Q^\\top (p - \\mu)$",
        "before": "trước khi zoom", "after": "sau khi zoom",
        "in": "phóng to", "out": "thu nhỏ",
        "size": {(2, 1): "to lên gấp đôi", (3, 1): "to lên gấp ba", (1, 2): "nhỏ lại còn một nửa"},
        "passes": "nằm trong ngưỡng", "fails": "nằm ngoài ngưỡng",
    },
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- numbers

def _frac(v, big=False) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{'-' if v < 0 else ''}\\{'frac' if big else 'tfrac'}{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _n(v) -> str:
    """A number as a factor of a written product: negative ones in brackets."""
    return f"({v})" if v < 0 else str(v)


def _dec(v, places=2) -> str:
    return f"{float(v):.{places}f}"


def _column(entries, tall=False) -> str:
    """A column vector; `tall` leaves room between rows that hold fractions."""
    between = " \\\\[5pt] " if tall else " \\\\ "
    return "\\begin{bmatrix} " + between.join(str(e) for e in entries) + " \\end{bmatrix}"


def _matrix(M) -> str:
    return "\\begin{bmatrix} " + " \\\\ ".join(" & ".join(str(v) for v in line) for line in M) + " \\end{bmatrix}"


def _scaled(M) -> str:
    """A matrix of fractions as one fraction in front of a matrix of whole numbers."""
    k = math.lcm(*(Fraction(v).denominator for line in M for v in line))
    whole = [[int(Fraction(v) * k) for v in line] for line in M]
    return (f"\\frac{{1}}{{{k}}}" if k != 1 else "") + _matrix(whole)


def _root_tex(n: int) -> str:
    r = math.isqrt(n)
    return str(r) if r * r == n else f"\\sqrt{{{n}}}"


def _unit_tex(v) -> str:
    """The unit vector along the whole vector v, as a column with its length outside."""
    n = v[0] * v[0] + v[1] * v[1]
    return f"\\tfrac{{1}}{{{_root_tex(n)}}}" + _column(v)


def _over_root(t: Fraction, n: int) -> str:
    """The number t / sqrt(n) as LaTeX, with the root moved to the top when that leaves no fraction
    under it: 10 / sqrt(5) is 2 sqrt(5)."""
    t = Fraction(t)
    sign = "-" if t < 0 else ""
    top, bottom = abs(t.numerator), t.denominator
    if top % n == 0:
        top //= n
        head = f"{'' if top == 1 else top}\\sqrt{{{n}}}"
        return f"{sign}{head}" if bottom == 1 else f"{sign}\\frac{{{head}}}{{{bottom}}}"
    return f"{sign}\\frac{{{top}}}{{{'' if bottom == 1 else bottom}\\sqrt{{{n}}}}}"


def _numbers(p) -> dict:
    """Everything the pages and the pictures compute from one variant, in fractions."""
    (a, b), (_, c) = p["C"]
    mu, s1, s2, v1, v2 = p["mu"], p["s1"], p["s2"], p["v1"], p["v2"]
    det = a * c - b * b
    n = v1[0] * v1[0] + v1[1] * v1[1]
    W = [[Fraction(v1[i] * v1[j], n * s1) + Fraction(v2[i] * v2[j], n * s2) for j in (0, 1)] for i in (0, 1)]
    k = Fraction(*p["zoom"])
    out = {"det": det, "n": n, "W": W, "k": k, "adj": [[c, -b], [-b, a]]}
    for name in ("a", "b"):
        d = [p[name][i] - mu[i] for i in (0, 1)]
        out[name] = {"d": d, "e2": d[0] * d[0] + d[1] * d[1],
                     "top": c * d[0] * d[0] - 2 * b * d[0] * d[1] + a * d[1] * d[1],
                     "z": [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)],
                     "t": [v1[0] * d[0] + v1[1] * d[1], v2[0] * d[0] + v2[1] * d[1]],   # v_i . d
                     "plain": Fraction(d[0] * d[0], a) + Fraction(d[1] * d[1], c)}
        out[name]["m2"] = Fraction(out[name]["top"], det)
    mu2 = [k * v for v in mu]                       # the track after the zoom
    d2 = [p["g"][i] - mu2[i] for i in (0, 1)]       # the step from it to g
    back = [Fraction(v) / k for v in p["g"]]        # g in the image before the zoom
    d0 = [back[i] - mu[i] for i in (0, 1)]
    top = c * d0[0] * d0[0] - 2 * b * d0[0] * d0[1] + a * d0[1] * d0[1]
    out["g"] = {"mu": mu2, "d": d2, "back": back, "d0": d0, "m2": Fraction(top, det),
                "top": c * d2[0] * d2[0] - 2 * b * d2[0] * d2[1] + a * d2[1] * d2[1],
                "e0": math.sqrt(d0[0] ** 2 + d0[1] ** 2), "e": math.sqrt(d2[0] ** 2 + d2[1] ** 2)}
    return out


# ---- the pieces of a picture

def _axes(p, times=1.0):
    """The two half-axes of the ellipse of the cloud, blown up `times`, as vectors: the long one first."""
    n = math.hypot(*p["v1"])
    return (tuple(times * p["s1"] * v / n for v in p["v1"]), tuple(times * p["s2"] * v / n for v in p["v2"]))


def _round() -> list:
    """Sixty points with the mean 0 and the covariance I, exactly: a fixed list, made once."""
    state, raw = 20261225, []
    while len(raw) < 60:
        pair = []
        for _ in range(2):
            state = (1103515245 * state + 12345) % 2 ** 31
            pair.append((state + 0.5) / 2 ** 31)
        r, t = math.sqrt(-2 * math.log(pair[0])), 2 * math.pi * pair[1]
        if r < 2.5:                                 # no point far outside: the frame stays small
            raw.append((r * math.cos(t), r * math.sin(t)))
    mx, my = sum(q[0] for q in raw) / 60, sum(q[1] for q in raw) / 60
    pts = [(x - mx, y - my) for x, y in raw]
    a = sum(x * x for x, _ in pts) / 60
    b = sum(x * y for x, y in pts) / 60
    c = sum(y * y for _, y in pts) / 60
    # the inverse square root of [[a, b], [b, c]]: (M + sqrt(det) I) / sqrt(trace + 2 sqrt(det)), inverted
    s = math.sqrt(a * c - b * b)
    t = math.sqrt(a + c + 2 * s)
    r = [[(a + s) / t, b / t], [b / t, (c + s) / t]]
    d = r[0][0] * r[1][1] - r[0][1] * r[1][0]
    w = [[r[1][1] / d, -r[0][1] / d], [-r[1][0] / d, r[0][0] / d]]
    return [(w[0][0] * x + w[0][1] * y, w[1][0] * x + w[1][1] * y) for x, y in pts]


ROUND = _round()


def _places(p, centre=None, times=1.0) -> list:
    """The sixty places of the cloud in the image: centre + sqrt(C) n for each n of ROUND."""
    u, v = _axes(p, times)
    n = math.hypot(*p["v1"])
    q1, q2 = [t / n for t in p["v1"]], [t / n for t in p["v2"]]
    m = p["mu"] if centre is None else centre
    out = []
    for x, y in ROUND:
        s, t = q1[0] * x + q1[1] * y, q2[0] * x + q2[1] * y      # along the two axes of the cloud
        out.append((m[0] + s * u[0] + t * v[0], m[1] + s * u[1] + t * v[1]))
    return out


def _image(points, room=340, high=30, numbers=True, box=None):
    """A piece of the image that holds the points, y down, with a grid of whole pixels. `box` = (x, y,
    scale) gives the frame instead; the drawing keeps its own as `f.box`."""
    x, y, s = box or fit(points, room=room, high=high, low=1.5, margin=1, clear=20)
    f = Plane(x, y, y_down=True, scale=s, pad=26)
    f.box = (x, y, s)
    step = tick_step(s)
    f.grid(step)
    if numbers:
        f.numbers(step)
        f.label((x[1], y[1]), "x", "gray", offset=(21, 11))
        f.label((x[0], y[0]), "y", "gray", offset=(-9, -19))
    return f


def _cloud(f, places):
    for q in places:
        f.point(q, color="light", r=2.0)


def _outward(f, centre, at, dist=15):
    """The offset, in pixels, that puts a name `dist` beyond `at` as seen from `centre`."""
    (cx, cy), (x, y) = f.px(centre), f.px(at)
    size = math.hypot(x - cx, y - cy) or 1.0
    return (dist * (x - cx) / size, dist * (y - cy) / size)


def _spot(f, centre, at, dist=15):
    """Where `_outward` writes, in the coordinates of the plane: for the `avoid` of other names."""
    dx, dy = _outward(f, centre, at, dist)
    return (at[0] + dx / f.s, at[1] + (dy if f.y_down else -dy) / f.s)


def _named(f, spots, avoid, outward=True):
    """Points with their names: spots = [(at, name, colour, r)], the centre first. Its name is put clear
    of what is drawn. The name of every other point stands beyond it as seen from the centre, where no
    ring around the centre passes; with `outward=False` it is put clear of what is drawn too (in the
    whitened pictures, where rings and axes pass near the points)."""
    centre = spots[0][0]
    for at, _, colour, r in spots:
        f.point(at, color=colour, r=r)
    taken = [*avoid, *(at for at, *_ in spots)]
    for at, name, colour, _ in spots[1:]:
        if name and outward:
            dist = 20 if "_" in name else 15        # an index needs room beside the point
            f.label(at, name, colour, offset=_outward(f, centre, at, dist))
            taken.append(_spot(f, centre, at, dist))
        elif name:
            f.label(at, name, colour, **f.place(at, name, taken, dist=13))
    name, colour = spots[0][1], spots[0][2]
    if name:
        f.label(centre, name, colour, **f.place(centre, name, taken, dist=14))


def _track(p, extra=(), room=340, places=False, times=(1,), numbers=True, mu=None, scale=1.0, frame=(), box=None):
    """The track on a piece of the image: the ellipse of its cloud (and the same ellipse blown up),
    the predicted position, and the detections of `extra` = [(at, name, colour)]. `mu` and `scale`
    move the track for the zoomed image."""
    m = p["mu"] if mu is None else mu
    cloud = _places(p, m, scale) if places else []
    rings = [_axes(p, scale * t) for t in times]
    points = [*(q for u, v in rings for q in Plane.ellipse_points(m, u, v)), *(at for at, *_ in extra), *cloud, *frame]
    f = _image(points, room=room, numbers=numbers, box=box)
    _cloud(f, cloud)
    for k, (u, v) in enumerate(rings):
        f.ellipse(m, u, v, "green", opacity=0.10 if k == 0 else 0, width=2.0 if k == 0 else 1.4)
    avoid = [seg for u, v in rings for seg in Plane.ellipse_segments(m, u, v)]
    name = "\\mu" if mu is None else "\\mu'"
    _named(f, [(m, name, "green", 4.6), *((at, n, c, 4.4) for at, n, c in extra)], avoid)
    return f


def _detections(p):
    return [(p["a"], "a", "blue"), (p["b"], "b", "orange")]


# ---- checkpoint 1

def track(p, lang="en"):
    """The brief of checkpoint 1: the predicted position, the ellipse of the cloud, the two detections."""
    return _track(p, _detections(p))


def _through(p, name) -> float:
    """How many times the ellipse must grow to pass through the detection: its Mahalanobis distance."""
    return math.sqrt(_numbers(p)[name]["m2"])


def two_rulers(p, lang="en"):
    """After checkpoint 1: the two detections by plain distance (circles around mu) and by the
    Mahalanobis distance (the ellipse blown up through each), with the gate dashed."""
    w, m, num = _w(lang), p["mu"], _numbers(p)
    grown = {name: _axes(p, _through(p, name)) for name in ("a", "b")}
    gate = _axes(p, math.sqrt(GATE))
    radius = {name: math.sqrt(num[name]["e2"]) for name in ("a", "b")}
    # both panels show the same piece of the image
    frame = [q for u, v in (*grown.values(), gate) for q in Plane.ellipse_points(m, u, v)]
    frame += [(m[0] + s * radius["b"], m[1] + t * radius["b"]) for s, t in ((1, 0), (-1, 0), (0, 1), (0, -1))]

    def panel():
        f = _image(frame, room=280, numbers=False)
        return f

    left = panel()
    for name, colour in (("a", "blue"), ("b", "orange")):
        left.ellipse(m, (radius[name], 0), (0, radius[name]), colour, opacity=0, width=1.8)
    circles = [seg for name in ("a", "b") for seg in Plane.ellipse_segments(m, (radius[name], 0), (0, radius[name]))]
    _named(left, [(m, "\\mu", "green", 4.6), *((at, n, c, 4.4) for at, n, c in _detections(p))], circles)

    right = panel()
    u, v = _axes(p)
    right.ellipse(m, u, v, "green", opacity=0.10, width=2.0)
    right.ellipse(m, *gate, "gray", opacity=0, width=1.4, dashed=True)
    for name, colour in (("a", "blue"), ("b", "orange")):
        right.ellipse(m, *grown[name], colour, opacity=0, width=1.8)
    rings = [seg for e in (*grown.values(), gate, (u, v)) for seg in Plane.ellipse_segments(m, *e)]
    _named(right, [(m, "\\mu", "green", 4.6), *((at, n, c, 4.4) for at, n, c in _detections(p))], rings)
    return row(left, right, captions=[w["pixels"], w["sigmas"]], gap=30)


# ---- checkpoint 2

def cloud(p, lang="en"):
    """The brief of checkpoint 2: sixty places of the cloud, its ellipse and the two detections."""
    return _track(p, _detections(p), places=True)


def _white(points, room=280):
    """The whitened plane around the origin: one unit is one standard deviation, y down as in the image."""
    reach = max(max(abs(v) for q in points for v in q), 2.6) + 0.8
    reach = math.ceil(2 * reach) / 2
    s = min(44, room / (2 * reach))
    f = Plane((-reach, reach), (-reach, reach), y_down=True, scale=s, pad=26)
    f.grid(1)
    f.numbers(1 if s >= 24 else 2)
    return f


def _circle(f):
    """The ellipse of the cloud after whitening: the circle of radius 1."""
    f.ellipse((0, 0), (1, 0), (0, 1), "green", opacity=0.10, width=2.0)


def whitened(p, lang="en"):
    """After checkpoint 2: the image with the ellipse of the cloud and the same ellipse twice as large,
    and the whitened plane, where they are the circles of radius 1 and 2."""
    w, num = _w(lang), _numbers(p)
    left = _track(p, _detections(p), room=280, places=True, times=(1, 2), numbers=False,
                  frame=Plane.ellipse_points(p["mu"], *_axes(p, math.sqrt(GATE))))
    left.ellipse(p["mu"], *_axes(p, math.sqrt(GATE)), "gray", opacity=0, width=1.4, dashed=True)
    spots = [([float(v) for v in num[name]["z"]], f"z_{name}", colour) for name, colour in (("a", "blue"), ("b", "orange"))]
    right = _white([at for at, *_ in spots])
    _cloud(right, ROUND)
    _circle(right)
    r = math.sqrt(GATE)
    right.ellipse((0, 0), (r, 0), (0, r), "gray", opacity=0, width=1.4, dashed=True)
    right.ellipse((0, 0), (2, 0), (0, 2), "green", opacity=0, width=1.4)
    rings = [seg for t in (1, 2, r) for seg in Plane.ellipse_segments((0, 0), (t, 0), (0, t))]
    _named(right, [((0, 0), "", "green", 4.6), *((at, n, c, 4.4) for at, n, c in spots)], rings, outward=False)
    return row(left, right, captions=[w["image"], w["white"]], gap=30, between="→")


# ---- checkpoint 3

def own_axes(p, lang="en"):
    """The brief of checkpoint 3: the track with the two axes of its cloud as arrows from mu, each
    one standard deviation long, and the detection that is whitened."""
    m = p["mu"]
    which = [d for d in _detections(p) if d[1] == p["which"]]
    u, v = _axes(p)
    tips = [(m[0] + u[0], m[1] + u[1]), (m[0] + v[0], m[1] + v[1])]
    f = _image([*Plane.ellipse_points(m, u, v), *(at for at, *_ in which),
                *((m[0] + 1.25 * (t[0] - m[0]), m[1] + 1.25 * (t[1] - m[1])) for t in tips)])
    f.ellipse(m, u, v, "green", opacity=0.10, width=2.0)
    for tip in tips:
        f.line(m, tip, "green", width=1.0, dashed=True)
        f.arrow(m, tip, "green", width=2.6)
    avoid = [*Plane.ellipse_segments(m, u, v), *(f.visible(m, t) for t in tips), *tips]
    _named(f, [(m, "\\mu", "green", 4.6), *((at, n, c, 4.4) for at, n, c in which)], avoid)
    taken = [*avoid, m, *(at for at, *_ in which), *(_spot(f, m, at) for at, *_ in which)]
    for tip, name in zip(tips, ("q_1", "q_2")):
        f.label(tip, name, "green", **f.place(tip, name, taken, dist=12))
    return f


def _turned(p, q):
    """A point of the ZCA picture in the PCA picture: Q^T q."""
    n = math.hypot(*p["v1"])
    return ((p["v1"][0] * q[0] + p["v1"][1] * q[1]) / n, (p["v2"][0] * q[0] + p["v2"][1] * q[1]) / n)


def two_whitenings(p, lang="en"):
    """After checkpoint 3: the two whitened pictures side by side. Left ZCA, where the axes of the cloud
    keep their directions; right PCA, where they are the axes of the picture. The two arrows of the axes
    are one standard deviation long, as in `own_axes`, so they end on the circle."""
    w, num = _w(lang), _numbers(p)
    n = math.hypot(*p["v1"])
    zs = [([float(v) for v in num[name]["z"]], name, colour) for name, colour in (("a", "blue"), ("b", "orange"))]
    us = [(_turned(p, z), name, colour) for z, name, colour in zs]
    reach = [at for at, *_ in (*zs, *us)]
    panels = []
    for spots, letter, turn in ((zs, "z", False), (us, "u", True)):
        f = _white(reach, room=270)
        places = [_turned(p, q) for q in ROUND] if turn else ROUND
        _cloud(f, places)
        _circle(f)
        tips = [(1.0, 0.0), (0.0, 1.0)] if turn else [tuple(v / n for v in p["v1"]), tuple(v / n for v in p["v2"])]
        for tip, name in zip(tips, ("q_1", "q_2")):
            f.arrow((0, 0), tip, "green", width=2.4)
            # beyond the tip, as far out as keeps the name clear of the places: a dot beside q_1 reads as a prime
            dist = max(range(13, 21), key=lambda d: min(12, *(math.dist(_spot(f, (0, 0), tip, d), q) * f.s for q in places)))
            f.label(tip, name, "green", offset=_outward(f, (0, 0), tip, dist))
        avoid = [*Plane.ellipse_segments((0, 0), (1, 0), (0, 1)), *(f.visible((0, 0), t) for t in tips),
                 *(_spot(f, (0, 0), t) for t in tips)]
        _named(f, [((0, 0), "", "green", 4.6), *((at, f"{letter}_{name}", c, 4.4) for at, name, c in spots)], avoid,
               outward=False)
        panels.append(f)
    return row(*panels, captions=[w["zca"], w["pca"]], gap=30)


def same_picture(p, lang="en"):
    """After checkpoint 3: the track and the third detection before the zoom and after it, each in a
    frame of its own: the same picture with other numbers along the edges."""
    w, num = _w(lang), _numbers(p)
    g, times = num["g"], math.sqrt(num["g"]["m2"])
    k = float(num["k"])
    before = _track(p, [([float(v) for v in g["back"]], "g_0", "purple")], room=270, times=(1, times))
    x, y, s = before.box            # the same frame, zoomed: the second picture is the first with other numbers
    after = _track(p, [(p["g"], "g", "purple")], room=270, times=(1, times), mu=[float(v) for v in g["mu"]], scale=k,
                   box=((x[0] * k, x[1] * k), (y[0] * k, y[1] * k), s / k))
    return row(before, after, captions=[w["before"], w["after"]], gap=30)


# ---- the overview

def which_one(p, lang="en"):
    """The overview: a predicted position with its cloud, and two detections. The one nearer in pixels
    stands off the narrow side of the cloud. A fixed example without numbers."""
    turn = math.radians(-24)
    c, s = math.cos(turn), math.sin(turn)
    u, v = (3.3 * c, 3.3 * s), (-1.05 * s, 1.05 * c)
    m = (0.0, 0.0)
    a = (2.9 * s, -2.9 * c)                                    # off the narrow side
    b = (5.6 * c + 0.5 * s, 5.6 * s - 0.5 * c)                 # out along the cloud
    places = [(x * u[0] + y * v[0], x * u[1] + y * v[1]) for x, y in ROUND]
    f = Plane((-8, 8), (-5, 5), y_down=True, scale=30, pad=10)
    f.polygon([(-8, -5), (8, -5), (8, 5), (-8, 5)], "gray", opacity=0.04, width=1.2)
    _cloud(f, places)
    f.ellipse(m, u, v, "green", opacity=0.10, width=2.0)
    r = math.hypot(*a)
    f.ellipse(m, (r, 0), (0, r), "gray", opacity=0, width=1.4, dashed=True)
    avoid = [*Plane.ellipse_segments(m, u, v), *Plane.ellipse_segments(m, (r, 0), (0, r))]
    _named(f, [(m, "\\mu", "green", 4.6), (a, "a", "blue", 4.6), (b, "b", "orange", 4.6)], avoid)
    return f


# ---- numbers the pages need that the variant does not hold

def show(p, lang="en"):
    """Everything the pages write besides the givens, under `sh`, as LaTeX or words ready for the templates."""
    w, num = _w(lang), _numbers(p)
    (a, b), (_, c) = p["C"]
    mu, s1, s2, v1, v2 = p["mu"], p["s1"], p["s2"], p["v1"], p["v2"]
    det, n, W, k = num["det"], num["n"], num["W"], num["k"]
    sh = {
        # checkpoint 1
        "inv": f"\\frac{{1}}{{{det}}}" + _matrix(num["adj"]),
        "gate": f"{GATE}",
    }
    for name in ("a", "b"):
        e = num[name]
        d = e["d"]
        sh.update({
            f"off_{name}": _column(d), f"px_{name}": _dec(math.sqrt(e["e2"]), 1),
            f"sum_{name}": (f"\\frac{{{c} \\cdot {_n(d[0])}^2 - 2 \\cdot {_n(b)} \\cdot {_n(d[0])} \\cdot {_n(d[1])} "
                            f"+ {a} \\cdot {_n(d[1])}^2}}{{{det}}}"),
            f"m2_{name}": _frac(e["m2"], big=True), f"m2_{name}_dec": _dec(e["m2"]),
            f"sig_{name}": _dec(math.sqrt(e["m2"])),
            f"only_{name}": _dec(e["plain"]),
            # checkpoint 2
            f"z_{name}": _column([_frac(v, big=True) for v in e["z"]], tall=True),
        })
        zk = math.lcm(*(v.denominator for v in e["z"]))
        tops = [int(v * zk) for v in e["z"]]
        sh[f"len_{name}"] = (f"\\frac{{{_n(tops[0])}^2 + {_n(tops[1])}^2}}{{{zk}^2}}" if zk != 1
                             else f"{_n(tops[0])}^2 + {_n(tops[1])}^2")
    # checkpoint 2
    outer = lambda v: _matrix([[v[i] * v[j] for j in (0, 1)] for i in (0, 1)])
    layer = lambda s, v: (f"\\frac{{1}}{{{s}}} \\cdot " if s != 1 else "") + f"\\frac{{1}}{{{n}}}" + outer(v)
    sh.update({
        "poly": f"\\lambda^2 - {a + c}\\lambda + {det}",
        "factored": f"(\\lambda - {s1 * s1})(\\lambda - {s2 * s2})",
        "lam1": s1 * s1, "lam2": s2 * s2, "q1": _unit_tex(v1), "q2": _unit_tex(v2),
        "layers": layer(s1, v1) + " + " + layer(s2, v2),
        "W": _scaled(W), "ratio": _frac(Fraction(s1, s2)),
        "W_eigen": (f"{_frac(Fraction(1, s1))}\\, q_1 q_1^\\top + "
                    + (f"{_frac(Fraction(1, s2))}\\, " if s2 != 1 else "") + "q_2 q_2^\\top"),
    })
    # checkpoint 3: the other whitening
    e = num[p["which"]]
    t = e["t"]
    u = [Fraction(t[0], s1), Fraction(t[1], s2)]         # each still over the root of n
    spread = lambda s: f" \\cdot \\frac{{1}}{{{s}}}" if s != 1 else ""
    sh.update({
        "x": p[p["which"]], "off": ", ".join(str(v) for v in e["d"]),
        "u_steps": _column([f"\\frac{{{t[0]}}}{{\\sqrt{{{n}}}}}{spread(s1)}", f"\\frac{{{t[1]}}}{{\\sqrt{{{n}}}}}{spread(s2)}"], tall=True),
        "u": _column([_over_root(v, n) for v in u], tall=True),
        "u_len": f"\\frac{{{_n(t[0])}^2}}{{{n} \\cdot {s1 * s1}}} + \\frac{{{_n(t[1])}^2}}{{{n} \\cdot {s2 * s2}}}",
        "m2": _frac(e["m2"], big=True),
    })
    # checkpoint 3: the zoom
    g = num["g"]
    k2 = k * k
    d2 = [int(v) for v in g["d"]]
    sh.update({
        "k": _frac(k), "k2": _frac(k2), "zoom_how": w[("in" if k > 1 else "out")], "zoom_size": w["size"][tuple(p["zoom"])],
        "mu2": _column([int(v) for v in g["mu"]]),
        "C2": _scaled([[k2 * v for v in line] for line in p["C"]]),
        "inv2_factor": _frac(1 / k2, big=True),
        "off_g": _column(d2),
        "sum_g": (f"{_frac(1 / k2, big=True)} \\cdot \\frac{{{c} \\cdot {_n(d2[0])}^2 - 2 \\cdot {_n(b)} \\cdot {_n(d2[0])} "
                  f"\\cdot {_n(d2[1])} + {a} \\cdot {_n(d2[1])}^2}}{{{det}}}"),
        "m2_g": _frac(g["m2"], big=True), "m2_g_dec": _dec(g["m2"]), "sig_g": _dec(math.sqrt(g["m2"])),
        "back": ", ".join(str(int(v)) for v in g["back"]), "off_back": ", ".join(str(int(v)) for v in g["d0"]),
        "px_before": _dec(g["e0"], 1), "px_after": _dec(g["e"], 1),
        "slip_once": _dec(g["m2"] * k), "slip_old": _dec(g["m2"] * k2),
        "g_passes": w["passes" if p["gate"] == "inside" else "fails"],
    })
    return {"sh": sh}
