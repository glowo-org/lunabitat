"""Figures of pca-gate (D-020), and the numbers its pages show (`show`).

Every picture is a piece of the chroma plane: a to the right, b upwards. A sample is a dot filled
with its own colour (Lab with the lightness 68, turned into the colours of the screen), and a pixel
of a later frame is a square filled with its own colour. The subject is colour, so no role colour
is used: the mean, the line along q_1, the rebuilt pixel and the ellipses are drawn in ink and gray.

Briefs draw the givens only: the samples, then the mean once checkpoint 1 has passed, and the new
pixels. No brief draws a direction, a line or an ellipse. The pages after draw what the answers
mean: the samples as seen from the mean, the pixel and its rebuilt one on the line along q_1, and
the two pixels against the ellipse of the cluster, before and after whitening.

The cluster of the overview is made up, with no numbers on it.

`_stats` works everything out from the table P, by the same steps as the pages; nothing is read
from ref.py.
"""
import math
import random
from fractions import Fraction

from draw import Plane, fit, rgb, row, tick_step

LIGHTNESS = 68.0     # of every colour drawn (variants.py keeps the colours within the screen at this lightness)
LIMIT = Fraction(599, 100)   # a pixel is taken for the object when its squared distance is below this

WORDS = {
    "en": {"grey": "grey"},
    "vi": {"grey": "xám"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- writing numbers

def _frac(v, small=True) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    kind = "\\tfrac" if small else "\\frac"
    return f"{'-' if v < 0 else ''}{kind}{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _column(v) -> str:
    gap = " \\\\[0.3em] " if any(Fraction(t).denominator > 1 for t in v) else " \\\\ "    # fractions need air between the rows
    return f"\\begin{{bmatrix}} {gap.join(_frac(t) for t in v)} \\end{{bmatrix}}"


def _inline(v) -> str:
    """A vector inside a sentence: (3, -1), with fractions where they are."""
    return f"({', '.join(_frac(t) for t in v)})"


def _whole_matrix(M) -> str:
    return "\\begin{bmatrix} " + " \\\\ ".join(" & ".join(str(int(v)) for v in r) for r in M) + " \\end{bmatrix}"


def _matrix(M) -> str:
    """A matrix of fractions as LaTeX: whole as it is, else its common denominator in front."""
    k = math.lcm(*(Fraction(v).denominator for r in M for v in r))
    body = _whole_matrix([[Fraction(v) * k for v in r] for r in M])
    return body if k == 1 else f"\\frac{{1}}{{{k}}} {body}"


def _root(n: int) -> str:
    r = math.isqrt(n)
    return str(r) if r * r == n else f"\\sqrt{{{n}}}"


def _unit_tex(v) -> str:
    """The unit vector along the whole vector v, as a column with its length outside."""
    n = sum(t * t for t in v)
    return f"\\tfrac{{1}}{{{_root(n)}}}\\begin{{bmatrix}} {' \\\\ '.join(str(t) for t in v)} \\end{{bmatrix}}"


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


def _dec(v, digits=2) -> str:
    """A decimal, with a half rounded away from zero: 25/8 is 3.13, as by hand."""
    v = Fraction(v)
    k = math.floor(abs(v) * 10 ** digits + Fraction(1, 2))
    whole, part = divmod(k, 10 ** digits)
    return ("-" if v < 0 and k else "") + str(whole) + (f".{part:0{digits}d}" if digits else "")


def _short(v) -> str:
    """A number for a sentence: whole as it is, else with two decimals."""
    return str(int(v)) if float(v).is_integer() else _dec(v)


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# ---- the numbers of the pages

def _stats(p) -> dict:
    P = p["P"]
    n = len(P)
    mean = [Fraction(sum(r[k] for r in P), n) for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    S = [[sum(r[i] * r[j] for r in X) for j in (0, 1)] for i in (0, 1)]
    C = [[v / n for v in row_] for row_ in S]
    tr, det = C[0][0] + C[1][1], C[0][0] * C[1][1] - C[0][1] ** 2
    disc = tr * tr - 4 * det
    root = Fraction(math.isqrt(disc.numerator), math.isqrt(disc.denominator))
    l1, l2 = (tr + root) / 2, (tr - root) / 2
    x, y = C[0][1], l1 - C[0][0]                 # the first row of C - l1 I is (C_aa - l1, C_ab)
    k = math.lcm(x.denominator, y.denominator)
    x, y = int(x * k), int(y * k)
    g = math.gcd(x, y)
    t = [x // g, y // g]
    t = [-v for v in t] if t[0] < 0 else t
    u = [-t[1], t[0]]                            # t turned by a right angle
    L = _dot(t, t)
    s1, s2 = math.isqrt(int(l1)), math.isqrt(int(l2))
    W = [[Fraction(t[i] * t[j], L * s1) + Fraction(u[i] * u[j], L * s2) for j in (0, 1)] for i in (0, 1)]
    return {"n": n, "P": P, "mean": mean, "X": X, "S": S, "C": C, "tr": tr, "det": det, "l1": l1, "l2": l2,
            "s1": s1, "s2": s2, "t": t, "u": u, "L": L, "W": W}


def _dist2(g, d) -> Fraction:
    return Fraction(_dot(d, g["t"]) ** 2, g["L"] * g["s1"] ** 2) + Fraction(_dot(d, g["u"]) ** 2, g["L"] * g["s2"] ** 2)


def _times(M, v):
    return [_dot(r, v) for r in M]


def show(p, lang="en"):
    """What the pages show besides the givens, under `sh`."""
    g = _stats(p)
    n, mean, C, t, u, L, s1, s2, W = g["n"], g["mean"], g["C"], g["t"], g["u"], g["L"], g["s1"], g["s2"], g["W"]
    l1, l2 = int(g["l1"]), int(g["l2"])
    raw = [[C[i][j] + mean[i] * mean[j] for j in (0, 1)] for i in (0, 1)]

    # checkpoint 2
    d = [p["pix"][i] - mean[i] for i in (0, 1)]
    along, off = int(_dot(d, t)), int(_dot(d, u))
    back = [mean[i] + Fraction(along * t[i], L) for i in (0, 1)]
    share = Fraction(l1, l1 + l2)
    far = [mean[i] + along * t[i] for i in (0, 1)]                  # the slip: t in the place of q_1

    # checkpoint 3
    pixels = {}
    for name in ("g", "h"):
        e = [p[name][i] - mean[i] for i in (0, 1)]
        z = _times(W, e)
        pixels[name] = {"off": _column(e), "z": _column(z), "m2": _frac(_dist2(g, e), small=False),
                        "m2_dec": _short(_dist2(g, e)), "sigmas": _short(math.sqrt(_dist2(g, e))),
                        "plain": _dec(math.sqrt(_dot(e, e)), 1)}
    T1 = [[t[i] * t[j] for j in (0, 1)] for i in (0, 1)]
    T2 = [[u[i] * u[j] for j in (0, 1)] for i in (0, 1)]

    sh = {
        "mean": _column(mean), "X": g["X"], "S": _whole_matrix(g["S"]), "C": _matrix(C),
        "whole": all(v.denominator == 1 for r in C for v in r),
        "va": _frac(C[0][0]), "vb": _frac(C[1][1]), "cov": _frac(C[0][1]), "up": C[0][1] > 0,
        "raw": _matrix(raw),
        # checkpoint 2
        "tr": _frac(g["tr"]), "det": _frac(g["det"]), "l1": l1, "l2": l2, "s1": s1, "s2": s2,
        "q1": _unit_tex(t), "q2": _unit_tex(u), "t": t, "root": _root(L),
        "total": l1 + l2, "share": _frac(share, small=False), "share_reduced": share.denominator != l1 + l2,
        "percent": _dec(100 * share, 0), "percent_exact": (100 * share).denominator == 1,
        "off": _column(d), "along": along, "z": _over_root(along, L), "z_said": (f"z = {_frac(Fraction(along, math.isqrt(L)))}" if math.isqrt(L) ** 2 == L
                   else f"z \\approx {_dec(along / math.sqrt(L))}"),
        "step_size": "" if abs(along) == L else _frac(Fraction(abs(along), L), small=False), "back": _column(back),
        "t_col": _column(t), "err": _short(abs(off) / math.sqrt(L)), "far": _inline(far), "times": L,
        # checkpoint 3
        "W": _matrix(W), "T1": _whole_matrix(T1), "T2": _whole_matrix(T2),
        "w1": f"\\frac{{1}}{{{s1 * L}}}", "w2": f"\\frac{{1}}{{{s2 * L}}}",
        "g": pixels["g"], "h": pixels["h"], "limit": _dec(LIMIT),
    }
    return {"sh": sh}


# ---- colours

def _lab(a: float, b: float, L: float = LIGHTNESS) -> str:
    """The chroma (a, b) at the lightness L as a colour of the screen (CIE Lab to sRGB, D65)."""
    fy = (L + 16) / 116
    fx, fz = fy + a / 500, fy - b / 200

    def inv(v):
        return v ** 3 if v > 6 / 29 else 3 * (6 / 29) ** 2 * (v - 4 / 29)

    X, Y, Z = 0.95047 * inv(fx), inv(fy), 1.08883 * inv(fz)
    lin = (3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z, 0.0557 * X - 0.2040 * Y + 1.0570 * Z)

    def gamma(v):
        v = min(1.0, max(0.0, v))
        return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055

    return rgb([gamma(v) for v in lin])


def _sample(f, q, r=5.6, colour_of=None):
    """A sample: a dot of its own colour with a thin ring. `colour_of` is the chroma whose colour it
    has, when it is drawn somewhere else (the whitened plane)."""
    c = colour_of or q
    f.point(q, color="ink", r=r + 1.0, hollow=True)
    f.point(q, color=_lab(float(c[0]), float(c[1])), r=r)


def _square(f, q, side=13.0, colour_of=None) -> list:
    """A pixel of a later frame: a square of its own colour, `side` pixels wide, with a frame in ink.
    Returns its corners, for the `avoid` of `place`."""
    c = colour_of or q
    h = side / 2 / f.s
    x, y = float(q[0]), float(q[1])
    corners = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
    f.polygon(corners, _lab(float(c[0]), float(c[1])), opacity=1, stroke=False)
    f.polygon(corners, "ink", opacity=0, width=1.5)
    return corners


def _edges(corners) -> list:
    return list(zip(corners, corners[1:] + corners[:1]))


# ---- the chroma plane

def _chroma(points, room=330, high=24, low=8, margin=2):
    """A piece of the chroma plane that holds the points, with its numbers along the edges."""
    x, y, s = fit([[float(v) for v in q] for q in points], room=room, high=high, low=low, margin=margin)
    f = Plane(x, y, scale=s, pad=28)
    step = tick_step(s)
    f.grid(step)
    f.numbers(step)
    f.label((x[1], y[0]), "a", "ink", offset=(16, 11))
    f.label((x[0], y[1]), "b", "ink", offset=(-9, -17))
    return f


def _mean_dot(f, g, avoid, dist=13):
    m = [float(v) for v in g["mean"]]
    f.point(m, color="ink", r=3.4)
    f.label(m, "\\mu", "ink", **f.place(m, "\\mu", avoid, dist=dist))
    return m


# ---- the overview

def cluster(p, lang="en"):
    """The overview: a made-up cluster of samples (dots) and three pixels of a new frame (squares) in
    the chroma plane, with the grey at (0, 0). No numbers."""
    w = _w(lang)
    rnd = random.Random(20261225)
    centre, along, across = (27.5, 22.5), (0.83, 0.56), (-0.56, 0.83)
    places = [(-9.5, 0.6), (-6.2, -1.7), (-3.4, 1.9), (-1.1, -0.4), (1.6, -2.1), (2.9, 1.3), (5.8, -0.6), (8.1, 2.0), (10.4, -1.2)]
    dots = [[centre[i] + s * along[i] + e * across[i] + rnd.uniform(-0.3, 0.3) for i in (0, 1)] for s, e in places]
    new = [[centre[i] + 5.6 * along[i] + 2.6 * across[i] for i in (0, 1)],      # on the cluster
           [centre[i] - 2.0 * along[i] + 9.0 * across[i] for i in (0, 1)],      # near it, off its narrow side
           [-13.0, 27.0]]                                                         # another colour altogether
    f = Plane((-22, 46), (-8, 40), scale=7.2, pad=22)
    f.segment((f.x0, 0), (f.x1, 0), "gray", width=1.0)
    f.segment((0, f.y0), (0, f.y1), "gray", width=1.0)
    f.label((f.x1, 0), "a", "ink", offset=(-8, 13))
    f.label((0, f.y1), "b", "ink", offset=(-12, 8))
    for q in new:
        _square(f, q)
    for q in dots:
        _sample(f, q)
    f.point((0, 0), color="ink", r=6.6, hollow=True)
    f.point((0, 0), color=_lab(0, 0), r=5.6)
    f.note((0, 0), w["grey"], "ink", offset=(-10, 14), anchor="end")
    return f


# ---- checkpoint 1

def samples(p, lang="en"):
    """The brief of checkpoint 1: the samples, and nothing else."""
    f = _chroma(p["P"])
    for q in p["P"]:
        _sample(f, q)
    return f


def centred(p, lang="en"):
    """After checkpoint 1: the mean, and each sample as seen from it (the rows of X)."""
    g = _stats(p)
    f = _chroma(g["P"])
    m = [float(v) for v in g["mean"]]
    for q in g["P"]:
        f.segment(m, q, "ink", width=1.3)
    for q in g["P"]:
        _sample(f, q)
    _mean_dot(f, g, [*g["P"], *[(m, q) for q in g["P"]]])
    return f


# ---- checkpoint 2

def new_pixel(p, lang="en"):
    """The brief of checkpoint 2: the samples, their mean (given by now) and the new pixel. No line."""
    g = _stats(p)
    f = _chroma(g["P"] + [p["pix"]])
    corners = _square(f, p["pix"])
    for q in g["P"]:
        _sample(f, q)
    m = _mean_dot(f, g, [*g["P"], *_edges(corners), p["pix"]])
    f.label(p["pix"], "p", "ink", **f.place(p["pix"], "p", [*g["P"], m, *_edges(corners)], dist=15))
    return f


def rebuilt(p, lang="en"):
    """After checkpoint 2: the line through the mean along q_1, the pixel, the pixel rebuilt from its
    score (hollow) and the error between the two."""
    g = _stats(p)
    m = [float(v) for v in g["mean"]]
    d = [p["pix"][i] - g["mean"][i] for i in (0, 1)]
    back = [float(g["mean"][i] + Fraction(_dot(d, g["t"]) * g["t"][i], g["L"])) for i in (0, 1)]
    f = _chroma(g["P"] + [p["pix"], back])
    ahead = [m[i] + g["t"][i] for i in (0, 1)]
    f.line(m, ahead, "ink", width=1.6)
    line = f.visible(m, ahead)
    corners = _square(f, p["pix"])
    err = [back[i] - p["pix"][i] for i in (0, 1)]
    k = 6.5 / f.s / max(abs(v) for v in err)                       # the segment starts at the edge of the square
    f.segment([p["pix"][i] + k * err[i] for i in (0, 1)], back, "ink", width=1.4)
    for q in g["P"]:
        _sample(f, q)
    f.point(back, color="ink", r=3.6, hollow=True)
    avoid = [*g["P"], line, *_edges(corners), (tuple(p["pix"]), tuple(back)), back, m, p["pix"]]
    _mean_dot(f, g, avoid)
    f.label(p["pix"], "p", "ink", **f.place(p["pix"], "p", avoid, dist=15))
    return f


# ---- checkpoint 3

def two_pixels(p, lang="en"):
    """The brief of checkpoint 3: the samples, their mean and the two pixels of the new frame. No ellipse."""
    g = _stats(p)
    f = _chroma(g["P"] + [p["g"], p["h"]])
    squares = [_square(f, p[name]) for name in ("g", "h")]
    for q in g["P"]:
        _sample(f, q)
    avoid = [*g["P"], *_edges(squares[0]), *_edges(squares[1]), p["g"], p["h"]]
    m = _mean_dot(f, g, avoid)
    for name in ("g", "h"):
        f.label(p[name], name, "ink", **f.place(p[name], name, avoid + [m], dist=15))
    return f


def _axes_of(g) -> tuple:
    """The two half-axes of the ellipse of the cluster, as vectors: one standard deviation each."""
    size = math.sqrt(g["L"])
    return ([g["s1"] * v / size for v in g["t"]], [g["s2"] * v / size for v in g["u"]])


def in_sigmas(p, lang="en"):
    """After checkpoint 3. Left: the chroma plane with the ellipse of the cluster and the limit
    (dashed), which is that ellipse grown to the root of 5.99 times its size. Right: the same after
    whitening: the circle of radius 1 and the limit as a circle."""
    g = _stats(p)
    m = [float(v) for v in g["mean"]]
    a1, a2 = _axes_of(g)
    grow = math.sqrt(float(LIMIT))
    rim = Plane.ellipse_points(m, [grow * v for v in a1], [grow * v for v in a2], n=36)
    left = _chroma(g["P"] + [p["g"], p["h"]] + rim, room=330, high=20, low=6.5, margin=1)
    left.ellipse(m, a1, a2, color="ink", opacity=0, width=1.5)
    left.ellipse(m, [grow * v for v in a1], [grow * v for v in a2], color="gray", opacity=0, width=1.4, dashed=True)
    squares = [_square(left, p[name]) for name in ("g", "h")]
    for q in g["P"]:
        _sample(left, q, r=4.6)
    outline = Plane.ellipse_segments(m, a1, a2) + Plane.ellipse_segments(m, [grow * v for v in a1], [grow * v for v in a2])
    avoid = [*g["P"], *outline]
    _mean_dot(left, g, [*avoid, *_edges(squares[0]), *_edges(squares[1])], dist=8)
    for name, other in (("g", squares[1]), ("h", squares[0])):     # close to its own square, clear of the other
        left.label(p[name], name, "ink", **left.place(p[name], name, [*avoid, m, *_edges(other)], dist=12))

    W = [[float(v) for v in r] for r in g["W"]]
    white = lambda q: _times(W, [float(q[i]) - m[i] for i in (0, 1)])
    zs = {name: white(p[name]) for name in ("g", "h")}
    reach = math.ceil(max(grow, *(abs(v) for z in zs.values() for v in z)) + 0.6)
    right = Plane((-reach, reach), (-reach, reach), scale=min(30.0, 250 / (2 * reach)), pad=28)
    right.grid(1)
    right.numbers(1 if reach <= 4 else 2)
    unit, limit = ((1.0, 0.0), (0.0, 1.0)), ((grow, 0.0), (0.0, grow))
    right.ellipse((0, 0), *unit, color="ink", opacity=0, width=1.5)
    right.ellipse((0, 0), *limit, color="gray", opacity=0, width=1.4, dashed=True)
    squares = [_square(right, zs[name], colour_of=p[name]) for name in ("g", "h")]
    spots = [white(q) for q in g["P"]]
    for q, z in zip(g["P"], spots):
        _sample(right, z, r=4.6, colour_of=q)
    outline = Plane.ellipse_segments((0, 0), *unit) + Plane.ellipse_segments((0, 0), *limit)
    for name, other in (("g", squares[1]), ("h", squares[0])):
        avoid = [*spots, *outline, *_edges(other)]
        right.label(zs[name], f"z_{name}", "ink", **right.place(zs[name], f"z_{name}", avoid, dist=15))
    return row(left, right, gap=22)
