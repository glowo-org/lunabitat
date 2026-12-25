"""Figures of fewer-numbers-per-point (D-020), and the numbers its pages show (`show`).

Three kinds of picture.

The chroma plane (checkpoints 1 and 2): a to the right, b upwards. A pixel is a dot filled with its
own colour (Lab with the lightness 68, turned into the colours of the screen). The subject is
colour, so no role colour is used there: the mean, the line along q_1, the rebuilt pixels and the
errors are drawn in ink, and what a slip gives in dashed gray.

Colours in red, green and blue (the overview, checkpoint 3): swatches filled with the colour that
the numbers give, and bars for the three channels, which carry their own colours as data.

Space (checkpoint 4): the points in ink, with the textbook roles: blue the first given eigenvector,
orange the second, green what the answer is (the plane, its normal), gray the guides. The board is
always seen from the side that its normal with a positive last entry points to (`_board_view`).

Briefs draw the givens only: the pixels, then the mean and the line along q_1 once checkpoint 1 has
passed, the strips of colour along the three given axes, the six points. No brief draws a principal
direction, a rebuilt pixel, the moved pixel or the plane.

The cloud of the overview is made up, with no numbers on it.
"""
import math
import random
from fractions import Fraction

from draw import Plane, Space, bar_scale, bars, canvas, fit, rgb, row, tick_step

WORDS = {
    "en": {"red": "red", "green": "green", "blue": "blue", "grey": "grey", "pad": 40,
           "sd": "standard deviations", "mean": "mean",
           "pixel": "the pixel $x$", "step": "the step", "moved": "after the step"},
    "vi": {"red": "đỏ", "green": "xanh lá", "blue": "xanh dương", "grey": "xám", "pad": 56,      # room for the name on the left
           "sd": "độ lệch chuẩn", "mean": "trung bình",
           "pixel": "điểm ảnh $x$", "step": "bước đi", "moved": "sau bước đi"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- writing numbers

def _frac(v) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{'-' if v < 0 else ''}\\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _root(n: int) -> str:
    """The square root of a whole number: whole when it is, else under the root sign."""
    r = math.isqrt(n)
    return str(r) if r * r == n else f"\\sqrt{{{n}}}"


def _over_root(v, n: int) -> str:
    """v / sqrt(n) as LaTeX, for a whole v: a plain fraction when n is a square, a whole multiple of
    the root when n divides v (20 / sqrt(5) is 4 sqrt(5)), else a fraction with the root below."""
    r = math.isqrt(n)
    if r * r == n:
        return _frac(Fraction(v, r))
    if v % n == 0:
        k = abs(v) // n
        return f"{'-' if v < 0 else ''}{k if k > 1 else ''}\\sqrt{{{n}}}"
    return f"{'-' if v < 0 else ''}\\tfrac{{{abs(v)}}}{{\\sqrt{{{n}}}}}"


def _unit_tex(v) -> str:
    """The unit vector along the whole vector v, as a column with its length outside."""
    n = sum(t * t for t in v)
    r = math.isqrt(n)
    outside = f"\\tfrac{{1}}{{{r}}}" if r * r == n else f"\\tfrac{{1}}{{\\sqrt{{{n}}}}}"
    return f"{outside}\\begin{{bmatrix}} {' \\\\ '.join(str(t) for t in v)} \\end{{bmatrix}}"


def _unit_inline(v) -> str:
    """The same inside a sentence: \\tfrac{1}{3}(1, 2, 2)."""
    n = sum(t * t for t in v)
    r = math.isqrt(n)
    outside = f"\\tfrac{{1}}{{{r}}}" if r * r == n else f"\\tfrac{{1}}{{\\sqrt{{{n}}}}}"
    return f"{outside}({', '.join(str(t) for t in v)})"


def _column(v) -> str:
    return f"\\begin{{bmatrix}} {' \\\\[0.3em] '.join(_frac(t) for t in v)} \\end{{bmatrix}}"


def _dec(v, digits=2) -> str:
    text = f"{float(v):.{digits}f}"
    return text[1:] if text.startswith("-") and float(text) == 0 else text   # never "-0.00"


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# ---- the numbers of the pages (the same steps as the pages; nothing is read from ref.py)

def _cloud(p) -> dict:
    c = p["cloud"]
    n, P = c["n"], c["P"]
    mean = [Fraction(sum(r[k] for r in P), n) for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    C = [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]
    tr, det = C[0][0] + C[1][1], C[0][0] * C[1][1] - C[0][1] ** 2
    root = math.isqrt(int(tr * tr - 4 * det))
    l1, l2 = (tr + root) / 2, (tr - root) / 2
    x, y = C[0][1], l1 - C[0][0]
    g = math.gcd(int(x), int(y))
    t = [int(x) // g, int(y) // g]
    t = [-v for v in t] if t[0] < 0 else t
    s = [-t[1], t[0]]                                       # along q_2
    len2 = t[0] ** 2 + t[1] ** 2
    size = math.sqrt(len2)
    q1, q2 = [v / size for v in t], [v / size for v in s]
    along = [int(_dot(r, t)) for r in X]                    # the scores, times |t|
    off = [int(_dot(r, s)) for r in X]
    k = c["k"] - 1
    back = [mean[i] + Fraction(along[k] * t[i], len2) for i in (0, 1)]
    shadows = [[float(mean[i]) + along[j] * t[i] / len2 for i in (0, 1)] for j in range(n)]
    # the table that was not centred
    R = [[C[i][j] + mean[i] * mean[j] for j in (0, 1)] for i in (0, 1)]
    ra, rb, rc = float(R[0][0]), float(R[0][1]), float(R[1][1])
    raw_lam = (ra + rc + math.sqrt((ra - rc) ** 2 + 4 * rb * rb)) / 2
    rx, ry = (rb, raw_lam - ra) if abs(rb) > 1e-12 else ((1.0, 0.0) if ra >= rc else (0.0, 1.0))   # a diagonal matrix: an axis
    rs = math.hypot(rx, ry)
    raw = [rx / rs, ry / rs]
    if _dot(raw, [float(v) for v in mean]) < 0:             # from the grey towards the cloud
        raw = [-v for v in raw]
    return {"n": n, "P": P, "mean": mean, "X": X, "C": C, "tr": tr, "det": det, "l1": l1, "l2": l2, "t": t, "s": s,
            "len2": len2, "q1": q1, "q2": q2, "along": along, "off": off, "k": k, "back": back, "shadows": shadows,
            "R": R, "raw": raw, "raw_lam": raw_lam}


def _photo(p) -> dict:
    f = p["colour"]
    den, M, lams, mu, x = f["den"], f["M"], f["lams"], f["mu"], f["x"]
    cols = [[M[i][j] for i in range(3)] for j in range(3)]
    v = [x[i] - mu[i] for i in range(3)]
    c = [Fraction(_dot(cols[j], v), den) for j in range(3)]
    sd = math.isqrt(lams[0])
    alpha = Fraction(*f["alpha"])
    step = [alpha * sd * Fraction(cols[0][i], den) for i in range(3)]
    moved = [x[i] + step[i] for i in range(3)]
    return {"den": den, "cols": cols, "lams": lams, "mu": mu, "x": x, "v": v, "c": c, "sd": sd, "alpha": alpha,
            "step": step, "moved": moved}


def _board(p) -> dict:
    g = p["plane"]
    P, u, w, den = g["P"], g["u"], g["w"], g["den"]
    mean = [Fraction(sum(r[k] for r in P), 6) for k in range(3)]
    D = [[r[k] - mean[k] for k in range(3)] for r in P]
    S = [[sum(d[i] * d[j] for d in D) for j in range(3)] for i in range(3)]
    cross = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
    common = math.gcd(*(abs(t) for t in cross))
    normal = [t // common for t in cross]
    if normal[2] < 0:
        normal, common = [-t for t in normal], -common      # cross = common * normal
    Sn = [_dot(r, normal) for r in S]
    six = Fraction(_dot(Sn, normal), _dot(normal, normal))  # the eigenvalue of S
    lam3 = six / 6
    lam = {name: Fraction(_dot([_dot(r, vec) for r in S], vec), 6 * _dot(vec, vec)) for name, vec in (("u", u), ("w", w))}
    unit = [Fraction(t, den) for t in normal]
    dist = [_dot(unit, d) for d in D]
    return {"P": P, "u": u, "w": w, "den": den, "mean": mean, "D": D, "S": S, "cross": cross, "common": common,
            "normal": normal, "Sn": Sn, "six": six, "lam3": lam3, "lam": lam, "unit": unit, "dist": dist,
            "d": _dot(unit, mean)}


# ---- colours

def _lab(a: float, b: float, L: float = 68.0) -> str:
    """The chroma (a, b) at the lightness L as a colour of the screen (CIE Lab to sRGB, D65)."""
    fy = (L + 16) / 116
    fx, fz = fy + a / 500, fy - b / 200

    def inv(t):
        return t ** 3 if t > 6 / 29 else 3 * (6 / 29) ** 2 * (t - 4 / 29)

    X, Y, Z = 0.95047 * inv(fx), inv(fy), 1.08883 * inv(fz)
    lin = (3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z, 0.0557 * X - 0.2040 * Y + 1.0570 * Z)

    def gamma(v):
        v = min(1.0, max(0.0, v))
        return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055

    return rgb([gamma(v) for v in lin])


def _pixel(f, q, r=5.6):
    """A pixel of the chroma plane: a dot of its own colour with a thin ring."""
    f.point(q, color="ink", r=r + 1.0, hollow=True)
    f.point(q, color=_lab(q[0], q[1]), r=r)


# ---- the overview

def colour_cloud(p, lang="en"):
    """The overview: the pixels of a made-up photo as dots of their own colour in the cube of red, green
    and blue. The cloud is thin and runs from dark to light."""
    w = _w(lang)
    rnd = random.Random(20261225)
    base, side = (1.0, 0.8, 0.58), 4.0
    dots = []
    for _ in range(70):
        t = rnd.uniform(0.14, 0.93)
        c = [min(1.0, max(0.0, t * base[k] + rnd.gauss(0, 0.035) + 0.05)) for k in range(3)]
        dots.append(c)
    # seen from in front of the corner where the three edges start: all three are drawn solid, the
    # far corner of the floor is the hidden one, and the cloud runs up and to the right
    turn, tilt = 28, 20
    f = Space((0, side), (0, side), (0, side), turn=turn, tilt=tilt, scale=62, pad=w["pad"])
    f.box_edges((0, 0, 0), (side, 0, 0), (0, side, 0), (0, 0, side), color="gray", width=1.1)
    a, e = math.radians(turn), math.radians(tilt)
    dots.sort(key=lambda c: -(math.sin(a) * c[0] + math.cos(a) * c[1]) * math.cos(e) + math.sin(e) * c[2])  # the far ones first
    for c in dots:
        at = tuple(side * v for v in c)
        f.point(at, color="gray", r=5.4, hollow=True)
        f.point(at, color=rgb(c), r=4.8)
    f.note((side, 0, 0), w["red"], "ink", offset=(8, 12), anchor="start")
    f.note((0, side, 0), w["green"], "ink", offset=(-8, 12), anchor="end")
    f.note((0, 0, side), w["blue"], "ink", offset=(-8, 16), anchor="end")
    return f


# ---- the chroma plane

def _chroma(points, room=330, high=24, origin=False, margin=2):
    """A piece of the chroma plane that holds the points, with its numbers along the edges."""
    pts = list(points) + ([(0, 0)] if origin else [])
    x, y, s = fit(pts, room=room, high=high, low=8, margin=margin)
    f = Plane(x, y, scale=s, pad=28)
    step = tick_step(s)
    f.grid(step)
    f.numbers(step)
    f.label((x[1], y[0]), "a", "ink", offset=(16, 11))
    f.label((x[0], y[1]), "b", "ink", offset=(-9, -17))
    return f


def _mean_dot(f, g, avoid):
    m = [float(v) for v in g["mean"]]
    f.point(m, color="ink", r=3.4)
    f.label(m, "\\mu", "ink", **f.place(m, "\\mu", avoid, dist=13))
    return m


def chroma_cloud(p, lang="en"):
    """The brief of checkpoint 1: the pixels, and nothing else."""
    f = _chroma(p["cloud"]["P"])
    for q in p["cloud"]["P"]:
        _pixel(f, q)
    return f


def principal_axes(p, lang="en"):
    """After checkpoint 1: the mean and the two principal directions, each arrow one standard
    deviation long."""
    g = _cloud(p)
    m = [float(v) for v in g["mean"]]
    tips = [[m[i] + math.sqrt(float(lam)) * q[i] for i in (0, 1)] for lam, q in ((g["l1"], g["q1"]), (g["l2"], g["q2"]))]
    f = _chroma(g["P"] + tips)
    for q in g["P"]:
        _pixel(f, q)
    for tip in tips:
        f.arrow(m, tip, "ink", width=2.2)
    avoid = [*g["P"], (m, tips[0]), (m, tips[1])]
    for tip, name in zip(tips, ("q_1", "q_2")):
        f.label(tip, name, "ink", **f.place(tip, name, avoid + [m], dist=14))
    _mean_dot(f, g, avoid + tips)
    return f


def towards_the_mean(p, lang="en"):
    """After checkpoint 1, the slip: seen from the grey at (0, 0), the first eigenvector of the table
    that was not centred (dashed) points at the cloud; the line along q_1 does not."""
    w = _w(lang)
    g = _cloud(p)
    m = [float(v) for v in g["mean"]]
    reach = math.hypot(*m) * 0.8
    tip = [reach * v for v in g["raw"]]
    f = _chroma(g["P"] + [tip], room=330, high=18, origin=True)
    f.segment((f.x0, 0), (f.x1, 0), "gray", width=1.0)
    f.segment((0, f.y0), (0, f.y1), "gray", width=1.0)
    f.line(m, [m[i] + g["q1"][i] for i in (0, 1)], "ink", width=1.6)
    f.arrow((0, 0), tip, "gray", width=2.0, dashed=True)
    for q in g["P"]:
        _pixel(f, q, r=4.2)
    f.point((0, 0), color="ink", r=6.0, hollow=True)
    f.point((0, 0), color=_lab(0, 0), r=5.0)
    line = f.visible(m, [m[i] + g["q1"][i] for i in (0, 1)])
    avoid = [*g["P"], ((0, 0), tip), line, ((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))]
    f.note((0, 0), w["grey"], "ink", **_note_spot(f.place((0, 0), w["grey"], avoid, dist=15)))
    return f


def _note_spot(spot):
    return {"offset": spot["offset"], "anchor": spot["anchor"]}


def _line_scene(p, with_shadows: bool):
    g = _cloud(p)
    m = [float(v) for v in g["mean"]]
    f = _chroma(g["P"] + (g["shadows"] if with_shadows else []))
    ahead = [m[i] + g["q1"][i] for i in (0, 1)]
    f.line(m, ahead, "ink", width=1.6)
    line = f.visible(m, ahead)
    if with_shadows:
        for q, s in zip(g["P"], g["shadows"]):
            f.segment(q, s, "ink", width=1.4)
    for q in g["P"]:
        _pixel(f, q)
    if with_shadows:
        for s in g["shadows"]:
            f.point(s, color="ink", r=3.2, hollow=True)
    avoid = [*g["P"], line] + ([*g["shadows"], *zip(g["P"], g["shadows"])] if with_shadows else [])
    _mean_dot(f, g, avoid)
    for i, q in enumerate(g["P"]):                          # the rows of P, so that a pixel can be found
        name = str(i + 1)
        f.note(q, name, "ink" if i == g["k"] else "gray", **_note_spot(f.place(q, name, avoid + [m], dist=14)))
    return f


def principal_line(p, lang="en"):
    """The brief of checkpoint 2: the pixels with their row numbers, the mean, and the line through it
    along q_1 (all given by now)."""
    return _line_scene(p, False)


def shadows(p, lang="en"):
    """After checkpoint 2: each pixel, its rebuilt pixel on the line (hollow), and the error between them."""
    return _line_scene(p, True)


# ---- checkpoint 3: colours in red, green and blue

def colour_axes(p, lang="en"):
    """The brief of checkpoint 3: three strips of swatches. Each starts at the mean colour, in the
    middle, and goes two standard deviations of the cloud to each side along one of the given axes."""
    w = _w(lang)
    g = _photo(p)
    size, gap, left, pitch = 46, 6, 54, 62
    f = canvas(left + 5 * (size + gap) + 16, 30 + 3 * pitch + 22)
    steps = (-2, -1, 0, 1, 2)
    for n, s in enumerate(steps):
        text = w["mean"] if s == 0 else f"{'+' if s > 0 else '−'}{abs(s)}"
        f.note((left + n * (size + gap) + size / 2, 14), text, "ink")
    for k in range(3):
        y = 30 + k * pitch
        sd = math.sqrt(g["lams"][k])
        f.label((24, y + size / 2), f"q_{k + 1}", "ink")
        for n, s in enumerate(steps):
            colour = [g["mu"][i] + s * sd * g["cols"][k][i] / g["den"] for i in range(3)]
            f.swatch((left + n * (size + gap), y), size, rgb(colour, 255))
    f.note((left + 2.5 * (size + gap) - gap / 2, 30 + 3 * pitch + 8), w["sd"], "gray")
    return f


def step_along_first(p, lang="en"):
    """After checkpoint 3: the pixel, the step along q_1, and the pixel after the step, as bars."""
    w = _w(lang)
    g = _photo(p)
    x, step, moved = g["x"], [float(v) for v in g["step"]], [float(v) for v in g["moved"]]
    scale = bar_scale(x, step, moved)
    return row(bars(x, w["pixel"], scale, swatch=True, white=255), bars(step, w["step"], scale),
               bars(moved, w["moved"], scale, swatch=True, white=255), between=["+", "="], gap=26)


# ---- checkpoint 4: the board in space

def _board_view(g):
    """The side from which the board is seen: always from the side that its normal with a positive last
    entry points to, and at a slant (between 17 and 37 degrees over its surface), so that the distances
    of the points from the plane, which stand along the normal, are seen at 80% of their length or more.
    Among those sides, the one where the six points spread widest across their narrow way on the page,
    so that the board reads as a plane and not as a line; the points stay apart and no axis is a stub."""
    pts = [[float(v) for v in r] for r in g["P"]]
    size = math.sqrt(_dot(g["normal"], g["normal"]))
    unit = [v / size for v in g["normal"]]

    def score(view):
        turn, tilt = view.turn, view.tilt
        a, e = math.radians(turn), math.radians(tilt)
        sight = (-math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))   # towards the reader
        front = _dot(unit, sight)
        if front < 0.2:
            return None
        page = [view.page(q) for q in pts]
        near = min(math.dist(q, r) for i, q in enumerate(page) for r in page[:i])
        mx, my = sum(q[0] for q in page) / 6, sum(q[1] for q in page) / 6
        sxx = sum((q[0] - mx) ** 2 for q in page) / 6
        syy = sum((q[1] - my) ** 2 for q in page) / 6
        sxy = sum((q[0] - mx) * (q[1] - my) for q in page) / 6
        thin = math.sqrt(max(0.0, (sxx + syy - math.sqrt((sxx - syy) ** 2 + 4 * sxy * sxy)) / 2))
        stub = min(math.hypot(*view.page(q)) for q in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
        return 1.2 * min(thin / 2.0, 1.0) + min(near / 2.0, 1.0) + min(stub, 0.5) \
            - 4 * max(0.0, 0.3 - front, front - 0.6) \
            - 0.0015 * min(abs(turn + 115), 360 - abs(turn + 115)) - 0.004 * abs(tilt - 22)

    # any side: a board that leans towards -x is seen from there
    return Space.best_view([unit], turns=range(-175, 180, 5), tilts=range(10, 47, 4), score=score)


def _board_scene(p, extra=()):
    """The six points over the floor, seen from `_board_view`; `extra` are further points to hold."""
    g = _board(p)
    pts = [[float(v) for v in r] for r in g["P"]] + [list(map(float, q)) for q in extra]
    hi = [max(q[k] for q in pts) + 1 for k in range(3)]
    box = ((0, hi[0]), (0, hi[1]), (0, hi[2]))
    turn, tilt = _board_view(g)
    held = pts + [(x, y, 0) for x in box[0] for y in box[1]] + [(0, 0, hi[2])]
    probe = Space(*box, turn=turn, tilt=tilt, scale=1, pad=0, fit=held)
    f = Space(*box, turn=turn, tilt=tilt, scale=min(34.0, 380 / max(probe.width, probe.height)), pad=30, fit=held)
    f.floor(step=2)
    f.axes()
    return f, g


def board_points(p, lang="en"):
    """The brief of checkpoint 4: the six points in space, each joined to the floor."""
    f, g = _board_scene(p)
    for q in g["P"]:
        f.drop(q, color="gray", axes=False)
        f.point((q[0], q[1], 0), color="light", r=2.0)
    for q in g["P"]:
        f.point(q, color="ink", r=4.2)
    return f


def _patch(g, margin=1.2):
    """The corners of a piece of the plane of best fit around the points: a rectangle along u and w."""
    m = [float(v) for v in g["mean"]]
    den = g["den"]
    u, w = [v / den for v in g["u"]], [v / den for v in g["w"]]
    su = [_dot(u, [float(t) for t in d]) for d in g["D"]]
    sw = [_dot(w, [float(t) for t in d]) for d in g["D"]]
    return [[m[i] + a * u[i] + b * w[i] for i in range(3)]
            for a, b in ((min(su) - margin, min(sw) - margin), (max(su) + margin, min(sw) - margin),
                         (max(su) + margin, max(sw) + margin), (min(su) - margin, max(sw) + margin))]


def fitted_plane(p, lang="en"):
    """After checkpoint 4: the plane of best fit through the mean, its unit normal drawn three units
    long, and the distance of each point from the plane. A point behind the plane is hollow."""
    g0 = _board(p)
    m = [float(v) for v in g0["mean"]]
    unit = [float(v) for v in g0["unit"]]
    tip = [m[i] + 3 * unit[i] for i in range(3)]
    corners = _patch(g0)
    f, g = _board_scene(p, extra=[tip] + [q for q in corners if min(q) >= 0])
    f.polygon(corners, "green", opacity=0.16, width=1.2)
    feet = []
    for q, d in zip(g["P"], g["dist"]):
        foot = [q[i] - float(d) * unit[i] for i in range(3)]
        feet.append(foot)
        f.segment(q, foot, "purple", width=1.8)
    for q, d in zip(g["P"], g["dist"]):
        f.point(q, color="ink", r=4.2, hollow=d < 0)
    f._arrow(f.px(m), f.px(tip), "green", 2.4, layer=4)     # over the points: one may lie where the tip is
    f.point(m, color="green", r=3.8)
    avoid = [*g["P"], *feet, (m, tip), *zip(g["P"], feet)]
    f.label(tip, "n", "green", **f.place(tip, "n", avoid, dist=13))
    f.label(m, "\\mu", "green", **f.place(m, "\\mu", avoid + [tip], dist=14))
    return f


# ---- words and numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """What the pages write beside the variant's own numbers."""
    out = {}

    # checkpoints 1 and 2
    g = _cloud(p)
    n, t, s, len2, k = g["n"], g["t"], g["s"], g["len2"], g["k"]
    l1, total = int(g["l1"]), int(g["l1"] + g["l2"])
    C = [[int(v) for v in r] for r in g["C"]]
    share = Fraction(l1, total)
    wide = 0 if C[0][0] > C[1][1] else 1
    R = [[int(v) for v in r] for r in g["R"]]
    raw_share = g["raw_lam"] / (R[0][0] + R[1][1])
    zk = g["along"][k]
    no_mean = [Fraction(zk * t[i], len2) for i in (0, 1)]
    out["one"] = {
        "tr": int(g["tr"]), "det": int(g["det"]), "q1": _unit_tex(t), "q2": _unit_tex(s),
        "total": total, "share": _frac(share), "share_reduced": share.denominator != total,
        "percent": round(100 * l1 / total),
        "axis": "ab"[wide], "axis_var": C[wide][wide], "axis_percent": round(100 * C[wide][wide] / total),
        "R": R, "raw": f"({_dec(g['raw'][0])},\\ {_dec(g['raw'][1])})",
        "raw_percent": round(100 * raw_share), "q1_dec": f"({_dec(g['q1'][0])},\\ {_dec(g['q1'][1])})",
    }
    out["two"] = {
        "q1": _unit_tex(t), "root": _root(len2), "rational": math.isqrt(len2) ** 2 == len2,
        "along": g["along"],
        "squares": " + ".join(f"{v * v}" for v in g["along"]), "square_sum": sum(v * v for v in g["along"]),
        "pk": g["P"][k], "zk": _over_root(zk, len2),
        "plus_factor": ("- " if zk < 0 else "+ ") + _frac(Fraction(abs(zk), len2)), "back": _column(g["back"]),
        "count": n * len2,
        "no_mean": ",\\ ".join(_frac(v) for v in no_mean),
        "off_k": _over_root(abs(g["off"][k]), len2), "err2_k": _frac(Fraction(g["off"][k] ** 2, len2)),
        "sigma2": n * l1,
    }

    # checkpoint 3
    h = _photo(p)
    den, cols, lams = h["den"], h["cols"], h["lams"]
    alpha = h["alpha"]
    c_new = h["c"][0] + alpha * h["sd"]
    far = [alpha * lams[0] * Fraction(cols[0][i], den) for i in range(3)]
    out["three"] = {
        "qcol": [_unit_tex(cols[j]) for j in range(3)],
        "alpha": _frac(alpha), "alpha_negative": alpha < 0, "sd": h["sd"],
        "alpha_paren": f"({_frac(alpha)})" if alpha < 0 else _frac(alpha),
        "v": h["v"], "c": [int(v) for v in h["c"]], "dots": [_dot(cols[j], h["v"]) for j in range(3)],
        "signed": _frac(alpha * h["sd"]),
        "step": [_frac(v) for v in h["step"]], "moved": [_frac(v) for v in h["moved"]],
        "c_new": _frac(c_new), "total": sum(lams), "percent": round(100 * lams[0] / sum(lams)),
        "far": [_frac(v) for v in far], "far_pixel": [_frac(h["x"][i] + far[i]) for i in range(3)],
    }

    # checkpoint 4
    b = _board(p)
    lam3 = b["lam3"]
    big = "u" if b["lam"]["u"] > b["lam"]["w"] else "w"
    out["four"] = {
        "mean": [int(v) for v in b["mean"]], "cross": b["cross"], "normal": b["normal"],
        "Sn": b["Sn"], "six": _frac(b["six"]), "lam3": _frac(lam3), "unit": _unit_inline(b["normal"]),
        "d": _frac(b["d"]),
        "common_signed": b["common"],
        "terms": " + ".join(f"{'(' + str(x) + ')' if x < 0 else x} \\cdot {int(m)}" for x, m in zip(b["normal"], b["mean"])),
        "rms": f"\\sqrt{{{_frac(lam3)}}}", "rms_dec": _dec(math.sqrt(lam3)),
        "dist": ",\\ ".join(_frac(v) for v in b["dist"]),
        "big": big, "big_rms": _dec(math.sqrt(b["lam"][big]), 1),
    }
    return out
