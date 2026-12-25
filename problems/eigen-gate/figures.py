"""Figures of eigen-gate (D-020), and the numbers its pages show (`show`).

Four kinds of picture, all with x to the right and y down, as in an image.

The plane of the patch (checkpoints 1 and 2): arrows and points measured from the centre of the
patch, and what a warp makes of them: W in checkpoint 1, U in checkpoint 2, which keeps the same two
lines.

The patch as three pixels in a row (checkpoint 3), each shaded the way its brightness grows, with the
arrow of its gradient on it (as in least-squares-gate and two-stretches-at-right-angles), and the
plane of gradients, where the directions q_1 and q_2 live.

The plane of shifts (checkpoint 4): a point is a shift (u, v) of the patch.

The circle of directions (checkpoint 5): vectors drawn with the length 1, since power iteration is
about where they point.

One colour for one role on every page: blue is the first of a pair (the first column of W, v_1, q_1
and the half-axis along it, the start z_0), orange the second (the second column, v_2, q_2 and the
half-axis along it); purple is a shape that the warp carries and a step on the way (z_1); green is a
result (the ellipse, z_2); ink is a measurement (a gradient on its pixel, an error at a shift, a
corner); gray marks guides, what was there before the warp, and the gradients where they are only
the background.

Briefs draw the givens only: the columns of W without a line along an eigenvector, the corner in
frame 0 without its pieces, the pixels without q_1 and q_2, the three shifts without the ellipse, z_0
and the direction of z_1 without the line they turn to.

The fixed example of the overview (EXAMPLE) is no variant's: its entries are not whole.
"""
import math
from fractions import Fraction

from draw import Plane, canvas, fit, grey, row, tick_step

EXAMPLE = [[1.2, 0.3], [0.15, 0.85]]     # the warp of the overview: eigenvalues 1.3 and 0.75
FAINT = {"blue": "#a9c1f5", "orange": "#f6b896"}   # an arrow before the warp, under the arrow after it

WORDS = {
    "en": {"pixel": "pixel {}", "frame": "frame {}"},
    "vi": {"pixel": "điểm ảnh {}", "frame": "khung hình {}"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- numbers

def _apply(M, v):
    return [sum(m * t for m, t in zip(r, v)) for r in M]


def _primitive(v):
    """A whole vector without a common factor, its first nonzero entry positive."""
    g = math.gcd(*(int(x) for x in v))
    w = [int(x) // g for x in v]
    lead = next(x for x in w if x)
    return [-x for x in w] if lead < 0 else w


def _roots(trace, det):
    """The two whole roots of x^2 - trace x + det, larger first."""
    root = math.isqrt(trace * trace - 4 * det)
    return (trace + root) // 2, (trace - root) // 2


def _warp(p):
    """l1 > l2, the eigenvalues of W, and an eigenvector of each as the pages write it."""
    (a, b), (c, d) = p["W"]
    l1, l2 = _roots(a + d, a * d - b * c)
    return l1, l2, _primitive([b, l1 - a]), _primitive([b, l2 - a])


def _ahead(p, n):
    """The two pieces of the corner after n frames of the warp U, c1 mu1^n v1 and c2 mu2^n v2, and
    their sum."""
    _, _, v1, v2 = _warp(p)
    pieces = [[int(c) * m ** n * t for t in v] for c, m, v in zip(_coordinates(p), p["mu"], (v1, v2))]
    return *pieces, [a + b for a, b in zip(*pieces)]


def _coordinates(p):
    """The coordinates of x0 in the basis (v1, v2): whole numbers."""
    _, _, v1, v2 = _warp(p)
    x = p["x0"]
    det = v1[0] * v2[1] - v2[0] * v1[1]
    return [Fraction(v2[1] * x[0] - v2[0] * x[1], det), Fraction(-v1[1] * x[0] + v1[0] * x[1], det)]


def _symmetric(M):
    """l1 > l2 of a symmetric whole matrix with whole eigenvalues, and a whole eigenvector of each.
    Of its two signs, v1 has the one with a positive first entry, and v2 is v1 turned by a right angle."""
    (a, b), (_, c) = M
    l1, l2 = _roots(a + c, a * c - b * b)
    v1 = _primitive([b, l1 - a])
    return l1, l2, v1, [-v1[1], v1[0]]


def _tensor(p):
    """The same for the structure tensor M, but of its two signs v1 has the one that the three
    gradients lean to (their sum has a positive part along it); v2 is still v1 turned by a right angle."""
    l1, l2, v1, _ = _symmetric(p["M"])
    lean = sum(r[0] * v1[0] + r[1] * v1[1] for r in p["G"])
    if lean < 0:
        v1 = [-v1[0], -v1[1]]
    return l1, l2, v1, [-v1[1], v1[0]]


def _form(p):
    """The matrix N of the matching error of checkpoint 4."""
    a, c = p["E10"], p["E01"]
    b = (p["E11"] - a - c) // 2
    return [[a, b], [b, c]]


def _steps(p):
    """z1 = M x0, z2 = M z1 as it comes, the common factor of its entries, z2 without it, M times
    that, and the Rayleigh quotient."""
    M = p["M"]
    z1 = _apply(M, [1, 0])
    z2 = _apply(M, z1)
    factor = math.gcd(*z2)
    short = [x // factor for x in z2]
    y = _apply(M, short)
    top, bottom = short[0] * y[0] + short[1] * y[1], short[0] ** 2 + short[1] ** 2
    return z1, z2, factor, short, y, Fraction(top, bottom)


# ---- writing numbers

def _tex(v):
    """A fraction as the pages show it: a whole number as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _br(v) -> str:
    """A number as a factor in a product: negative ones in brackets."""
    return f"({_tex(v)})" if Fraction(v) < 0 else str(_tex(v))


def _terms(pairs) -> str:
    """`3x - y` from ((3, "x"), (-1, "y")): a sum written out; a coefficient 1 is left out, a zero
    term too. A term without a name is a number."""
    out = ""
    for c, name in pairs:
        c = Fraction(c)
        if c == 0:
            continue
        size = "" if abs(c) == 1 and name else str(_tex(abs(c)))
        out += ((" - " if c < 0 else " + ") + size + name) if out else (("-" if c < 0 else "") + size + name)
    return out or "0"


def _less_lambda(a) -> str:
    """A diagonal entry of W - lambda I, with lambda as a letter."""
    return f"{a} - \\lambda" if a else "-\\lambda"


def _poly(trace, det) -> str:
    return _terms(((1, r"\lambda^2"), (-trace, r"\lambda"), (det, "")))


def _factored(l1, l2) -> str:
    return "".join(f"(\\lambda {'-' if l > 0 else '+'} {abs(l)})" for l in (l1, l2))


def _root_parts(m: int):
    """m = s*s*r with r square-free, so sqrt(m) = s sqrt(r)."""
    s, r, f = 1, m, 2
    while f * f <= r:
        while r % (f * f) == 0:
            r //= f * f
            s *= f
        f += 1
    return s, r


def _root_tex(m: int) -> str:
    s, r = _root_parts(m)
    return str(s) if r == 1 else (("" if s == 1 else str(s)) + rf"\sqrt{{{r}}}")


def _root_typed(m: int) -> str:
    s, r = _root_parts(m)
    return str(s) if r == 1 else (f"sqrt({r})" if s == 1 else f"{s}*sqrt({r})")


def _root_plain(m: int) -> str:
    """For a label inside a picture."""
    s, r = _root_parts(m)
    return str(s) if r == 1 else (("" if s == 1 else str(s)) + f"√{r}")


def _unit_tex(v) -> str:
    """The unit vector along the whole vector v, as a column with the root outside."""
    n = v[0] * v[0] + v[1] * v[1]
    return f"\\tfrac{{1}}{{\\sqrt{{{n}}}}}\\begin{{bmatrix}} {v[0]} \\\\ {v[1]} \\end{{bmatrix}}"


def _decimal(v, digits=3) -> str:
    return f"{float(v):.{digits}f}"


def show(p, lang="en"):
    """What the pages show besides the givens, under `sh`."""
    W = p["W"]
    (a, b), (c, d) = W
    n = p["n"]
    l1, l2, v1, v2 = _warp(p)
    x0 = p["x0"]
    det = v1[0] * v2[1] - v2[0] * v1[1]
    c1, c2 = (int(t) for t in _coordinates(p))
    m1, m2 = p["mu"]

    M = p["M"]
    t1, t2, u1, u2 = _tensor(p)
    size = u1[0] ** 2 + u1[1] ** 2
    L1 = [[Fraction(t1 * u1[i] * u1[j], size) for j in (0, 1)] for i in (0, 1)]
    L2 = [[Fraction(t2 * u2[i] * u2[j], size) for j in (0, 1)] for i in (0, 1)]

    N = _form(p)
    (na, nb), (_, nc) = N
    n1, n2, _, _ = _symmetric(N)
    k = p["k"]

    z1, z2, factor, short, y, rq = _steps(p)
    top, bottom = short[0] * y[0] + short[1] * y[1], short[0] ** 2 + short[1] ** 2
    whole_image = _apply(M, z2)

    sh = {
        # checkpoint 1: the warp W
        "l1": l1, "l2": l2, "v1": v1, "v2": v2,
        "Wl": [[_less_lambda(a), b], [c, _less_lambda(d)]],
        "poly": _poly(a + d, a * d - b * c), "factored": _factored(l1, l2),
        "B1": [[a - l1, b], [c, d - l1]], "B2": [[a - l2, b], [c, d - l2]],
        "eq1": _terms(((a - l1, "x"), (b, "y"))), "eq2": _terms(((a - l2, "x"), (b, "y"))),
        "row": [a - l1, b], "row_image": _apply(W, [a - l1, b]),
        # checkpoint 2: the warp U, with the eigenvalues m1 and m2
        "m1": m1, "m2": m2,
        "Vinv": [[_tex(Fraction(v2[1], det)), _tex(Fraction(-v2[0], det))],
                 [_tex(Fraction(-v1[1], det)), _tex(Fraction(v1[0], det))]],
        "c": [c1, c2], "mix": _terms(((c1, "v_1"), (c2, "v_2"))),
        "p1": m1 ** n, "p2": m2 ** n, "p2_br": _br(m2 ** n), "c1_br": _br(c1), "c2_br": _br(c2),
        "ahead": _ahead(p, n)[2],
        "by_dot": [v1[0] * x0[0] + v1[1] * x0[1], v2[0] * x0[0] + v2[1] * x0[1]],
        "v1v2": v1[0] * v2[0] + v1[1] * v2[1],
        # checkpoint 3: the structure tensor
        "t1": t1, "t2": t2, "u1": u1, "size": size,
        "q1": _unit_tex(u1), "q2": _unit_tex(u2),
        "outer": [[u1[i] * u1[j] for j in (0, 1)] for i in (0, 1)],
        "L1": [[_tex(x) for x in r] for r in L1], "L2": [[_tex(x) for x in r] for r in L2],
        "slip": [[t1 * u1[i] * u1[j] for j in (0, 1)] for i in (0, 1)],
        # checkpoint 4: the form of a later frame
        "N": N, "twice_b": 2 * nb, "left_sum": _terms(((p["E11"], ""), (-na, ""), (-nc, ""))),
        "n1": n1, "n2": n2, "form_st": _terms(((n1, "s^2"), (n2, "t^2"))),
        "poly_n": _poly(na + nc, na * nc - nb * nb), "factored_n": _factored(n1, n2),
        "long": _root_tex(k // n2), "short": _root_tex(k // n1),
        "long_typed": _root_typed(k // n2), "short_typed": _root_typed(k // n1),
        "long_decimal": None if _root_parts(k // n2)[1] == 1 else _decimal(math.sqrt(k / n2)),
        "short_decimal": None if _root_parts(k // n1)[1] == 1 else _decimal(math.sqrt(k / n1)),
        "root1": _root_tex(n1), "root2": _root_tex(n2), "cost": n1 * n1,
        # checkpoint 5: two steps of power iteration
        "z1": z1, "z2": z2, "factor": factor, "short_x": short, "image": y,
        "top_sum": f"{_br(short[0])} \\cdot {_br(y[0])} + {_br(short[1])} \\cdot {_br(y[1])}",
        "bottom_sum": f"{_br(short[0])}^2 + {_br(short[1])}^2",
        "top": top, "bottom": bottom, "rq": _tex(rq), "rq_whole": rq.denominator == 1,
        "rq_decimal": _decimal(rq), "gap": _decimal(t1 - rq, 2), "ratio": _decimal(Fraction(t2, t1), 2),
        "undivided": z2[0] * whole_image[0] + z2[1] * whole_image[1], "undivided_short": top,
    }
    return {"sh": sh}


# ---- frames

def _frame(points, room, high=46.0, low=5.0, clear=26, least=0, names=("x", "y")):
    """A plane around the points, y down, with its grid, its axes and its numbers; `least` units to
    every side of the origin at least."""
    around = [(-least, -least), (least, least)] if least else [(0, 0)]
    x, y, s = fit(around + [tuple(q) for q in points], room=room, high=high, low=low, clear=clear)
    f = Plane(x, y, y_down=True, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes(names=names)
    f.numbers(step)
    return f


def _axes_lines(f):
    """The two axes of a plane as segments, for `place(avoid=...)`."""
    return [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))]


def _axis_names(f):
    """Where the names of the two axes stand (y is down), as points for `place(avoid=...)`."""
    dx, dy = 14 / f.s, 14 / f.s
    return [(f.x1 - dx, -dy), (f.x1 - 2 * dx, -dy), (dx, f.y1 - dy), (dx, f.y1 - 2 * dy)]


def _sides(shape):
    return list(zip(shape, shape[1:] + shape[:1]))


# ---- the overview

def followed(p, lang="en"):
    """One patch in three frames in a row: the same warp between every two of them (a fixed example)."""
    w = _w(lang)
    square = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    mark = [(-1, 1), (-1, 0.1), (-0.2, -0.3), (0.5, 1)]      # a dark corner of something inside the patch
    panels, shape, inside = [], square, mark
    for k in range(3):
        f = Plane((-2.9, 2.9), (-1.7, 1.7), y_down=True, scale=38, pad=8)
        f.grid(1)
        f.polygon(square, "gray", opacity=0, width=1.2, dashed=True)
        f.polygon(shape, "purple", opacity=0.10, width=2.0)
        f.polygon(inside, "purple", opacity=0.34, stroke=False)
        f.point((0, 0), color="gray", r=2.4)
        panels.append(f)
        shape = [tuple(_apply(EXAMPLE, q)) for q in shape]
        inside = [tuple(_apply(EXAMPLE, q)) for q in inside]
    return row(*panels, captions=[w["frame"].format(k) for k in range(3)], gap=22, between="→")


# ---- checkpoint 1: the warp

def your_warp(p, lang="en"):
    """The brief: the unit square and what W makes of it, with the two columns of W as arrows."""
    (a, b), (c, d) = p["W"]
    e1, e2 = (a, c), (b, d)
    after = [(0, 0), e1, (a + b, c + d), e2]
    before = [(0, 0), (1, 0), (1, 1), (0, 1)]
    f = _frame(before + after, room=340, high=40, clear=14, least=1)
    f.polygon(after, "purple", opacity=0.14, width=1.4)
    f.polygon(before, "gray", opacity=0.16, dashed=True, width=1.4)
    f.vector(e1, "blue", width=2.6).vector(e2, "orange", width=2.6)
    return f


def two_lines(p, lang="en"):
    """After checkpoint 1: the two lines that stay, an eigenvector on each (faint) and where W takes it."""
    l1, l2, v1, v2 = _warp(p)
    Wv1, Wv2 = [l1 * x for x in v1], [l2 * x for x in v2]
    f = _frame([v1, v2, Wv1, Wv2], room=400, high=42, clear=30, least=2)
    lines = []
    for v, colour in ((v1, "blue"), (v2, "orange")):
        # 1.2 wide, not 1: headless Chromium draws a line of width 1 at 45 degrees nearly black
        f.line((0, 0), v, colour, width=1.2)
        lines.append(f.visible((0, 0), v))
    f.arrow((0, 0), v1, FAINT["blue"], width=6)
    f.arrow((0, 0), v2, FAINT["orange"], width=6)
    f.vector(Wv1, "blue", width=2.2).vector(Wv2, "orange", width=2.2)
    avoid = [s for s in lines if s] + _axes_lines(f) + [tuple(v1), tuple(v2), tuple(Wv1), tuple(Wv2)]
    names = [(Wv1, "Wv_1", "blue"), (Wv2, "v_2" if l2 == 1 else "Wv_2", "orange"), (v1, "v_1", "blue")]
    if l2 != 1:             # with the factor 1 the arrow has not moved: one name for both
        names.append((v2, "v_2", "orange"))
    for at, name, colour in names:
        # the tip of v lies on the arrow W v when the factor is larger than 1: its name stands further off
        f.label(at, name, colour, **f.place(at, name, avoid, dist=17 if name.startswith("v") else 13))
    return f


# ---- checkpoint 2: a corner of the patch

def _patch(p):
    x, y = abs(p["x0"][0]), abs(p["x0"][1])
    return [(-x, -y), (x, -y), (x, y), (-x, y)]


def your_corner(p, lang="en"):
    """The brief: the patch in frame 0 with its corner x0."""
    x0 = tuple(p["x0"])
    before = _patch(p)
    f = _frame(before, room=300, high=40, low=4, clear=24, least=2)
    f.polygon(before, "purple", opacity=0.14, width=1.4)
    f.point(x0, color="ink", r=4.2)
    avoid = _sides(before) + _axes_lines(f) + [x0] + _axis_names(f)
    f.label(x0, "x_0", "ink", **f.place(x0, "x_0", avoid, dist=14, inside=[before]))
    return f


def split_corner(p, lang="en"):
    """After checkpoint 2: x0 as a piece along v1 and then a piece along v2, and the same two pieces
    one frame later, each multiplied by its eigenvalue of U."""
    w = _w(lang)
    _, _, v1, v2 = _warp(p)
    panels = []
    for k, name in ((0, "x_0"), (1, "x_1")):
        a, _, tip = (tuple(q) for q in _ahead(p, k))
        f = _frame([a, tip], room=250 if k == 0 else 300, high=40, low=4, clear=26, least=1)
        lines = []
        for v, colour in ((v1, "blue"), (v2, "orange")):
            f.line((0, 0), v, FAINT[colour], width=1.3)
            lines.append(f.visible((0, 0), v))
        f.arrow((0, 0), a, "blue", width=2.6)
        f.arrow(a, tip, "orange", width=2.6)
        f.point(tip, color="ink", r=4.2)
        avoid = [s for s in lines if s] + [((0, 0), a), (a, tip), a] + _axes_lines(f) + _axis_names(f)
        f.label(tip, name, "ink", **f.place(tip, name, avoid, dist=14))
        panels.append(f)
    return row(*panels, captions=[w["frame"].format(0), w["frame"].format(1)], gap=34, between="→")


# ---- checkpoint 3: the patch as three pixels

def _clipped(poly, a, b, c):
    """The part of a convex polygon where a x + b y <= c (pixels)."""
    out = []
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        s0, s1 = a * x0 + b * y0 - c, a * x1 + b * y1 - c
        if s0 <= 0:
            out.append((x0, y0))
        if (s0 < 0 < s1) or (s1 < 0 < s0):
            t = s0 / (s0 - s1)
            out.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
    return out


def _g(v) -> str:
    return f"{v:g}".replace("-", "−")


def _strip(f, g, at, cell, gap, lang, bands=9):
    """Three pixels in a row on the canvas `f`, the first with its top left corner at `at`. Each is
    shaded the way its brightness grows, steeper for a longer gradient, with the arrow of its
    gradient on it, its number over it and the gradient's two numbers under it."""
    w = _w(lang)
    longest = max(math.hypot(*r) for r in g)
    for k, (ix, iy) in enumerate(g):
        x0, y0 = at[0] + k * (cell + gap), at[1]
        cx, cy = x0 + cell / 2, y0 + cell / 2
        square = [(x0, y0), (x0 + cell, y0), (x0 + cell, y0 + cell), (x0, y0 + cell)]
        size = math.hypot(ix, iy)
        ux, uy = ix / size, iy / size
        reach = cell / 2 * (abs(ux) + abs(uy))             # the corners lie this far along the gradient
        for j in range(bands):
            lo, hi = -reach + 2 * reach * j / bands, -reach + 2 * reach * (j + 1) / bands
            piece = _clipped(_clipped(square, ux, uy, ux * cx + uy * cy + hi), -ux, -uy, -(ux * cx + uy * cy + lo))
            if len(piece) >= 3:
                mid = (j + 0.5) / bands - 0.5               # -0.5 at the dark end, 0.5 at the bright end
                f.polygon(piece, grey(0.62 + 0.72 * mid * size / longest), opacity=1, stroke=False)
        length = max(0.2 * cell, 0.44 * cell * size / longest)
        f.arrow((cx - ux * length / 2, cy - uy * length / 2), (cx + ux * length / 2, cy + uy * length / 2), "ink",
                width=2.4)
        f.polygon(square, "gray", opacity=0, width=1.2)
        f.note((cx, y0 - 13), w["pixel"].format(k + 1), "gray")
        f.label((cx, y0 + cell + 17), f"({_g(ix)}, {_g(iy)})", "ink")


def your_pixels(p, lang="en"):
    """The brief: the three pixels of the patch with their gradients."""
    cell, gap = 100, 26
    f = canvas(3 * cell + 2 * gap + 12, 30 + cell + 34)
    _strip(f, p["G"], (6, 30), cell, gap, lang)
    return f


def two_directions(p, lang="en"):
    """After checkpoint 3: the gradients from one point, and the unit eigenvectors q_1 and q_2 at a right angle."""
    _, _, u1, u2 = _tensor(p)
    q1, q2 = (tuple(x / math.hypot(*v) for x in v) for v in (u1, u2))
    reach = max(abs(x) for r in p["G"] for x in r) + 0.5
    f = Plane((-reach, reach), (-reach, reach), y_down=True, scale=300 / (2 * reach), pad=24)
    f.grid(1).axes(names=("x", "y"))
    f.numbers(1)
    for q, colour in ((q1, "blue"), (q2, "orange")):
        f.line((0, 0), q, colour, width=1.2)
    f.right_angle((0, 0), q1, q2, size=8)
    f.vector(q1, "blue", width=3.2).vector(q2, "orange", width=3.2)
    for r in p["G"]:                 # thin, over the thick arrows: one that lies along q_1 or q_2 still shows
        f.vector(r, "gray", width=1.5)
    avoid = [((0, 0), tuple(r)) for r in p["G"]]
    avoid += [((-reach * q[0], -reach * q[1]), (reach * q[0], reach * q[1])) for q in (q1, q2)] + _axes_lines(f)
    for q, colour, name in ((q1, "blue", "q_1"), (q2, "orange", "q_2")):
        f.label(q, name, colour, **f.place(q, name, avoid))
    return f


# ---- checkpoint 4: the plane of shifts

MEASURED = ((1, 0), (0, 1), (1, 1))


def three_shifts(p, lang="en"):
    """The brief: the three shifts with the error measured at each."""
    x, y, s = fit([(0, 0), *MEASURED], room=250, high=84, low=4, margin=1, clear=24)
    f = Plane(x, y, y_down=True, scale=s, pad=26)
    f.grid(1).axes(names=("u", "v"))
    f.numbers(1)
    dots = [(0, 0), *MEASURED]
    f.point((0, 0), color="ink", r=3.0)
    f.label((0, 0), "0", "ink", offset=(-10, -11))
    for d, value in zip(MEASURED, (p["E10"], p["E01"], p["E11"])):
        f.point(d, color="ink", r=4.2)
        f.label(d, str(value), "ink", **f.place(d, str(value), dots, dist=15))
    return f


def error_ellipse(p, lang="en"):
    """After checkpoint 4: the ellipse E = k with its two half-axes, along q_2 (long) and q_1 (short)."""
    N = _form(p)
    n1, n2, u1, u2 = _symmetric(N)
    k = p["k"]
    q1, q2 = (tuple(x / math.hypot(*v) for x in v) for v in (u1, u2))
    long, short = math.sqrt(k / n2), math.sqrt(k / n1)
    far, near = (long * q2[0], long * q2[1]), (short * q1[0], short * q1[1])
    outline = Plane.ellipse_points((0, 0), far, near)
    x, y, s = fit([(0, 0), *outline], room=330, high=110, low=4, margin=0, clear=30)
    f = Plane(x, y, y_down=True, scale=s, pad=26)
    step = tick_step(s)
    f.grid(step).axes(names=("u", "v"))
    f.numbers(step)
    f.ellipse((0, 0), far, near, "green", opacity=0.12, width=2.0)
    for end, colour in ((far, "orange"), (near, "blue")):
        f.segment((0, 0), end, colour, width=3.0)
    f.right_angle((0, 0), far, near, size=9)
    avoid = [((0, 0), far), ((0, 0), near)] + Plane.ellipse_segments((0, 0), far, near) + _axes_lines(f)
    for end, colour, m in ((far, "orange", k // n2), (near, "blue", k // n1)):
        # beyond the middle, away from the axes; a wide name further off, or it touches its half-axis
        spot, text = (0.62 * end[0], 0.62 * end[1]), _root_plain(m)
        f.label(spot, text, colour, **f.place(spot, text, avoid, dist=12 + 2 * (len(text) - 1)))
    return f


# ---- checkpoint 5: directions on the circle

def _circle_plane():
    f = Plane((-1.7, 1.7), (-1.7, 1.7), y_down=True, scale=78, pad=12)
    f.axes(names=("x", "y"))
    ring = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(0, 360, 4)]
    f.polygon(ring, "gray", opacity=0, width=1.2)
    return f


def _unit(v):
    size = math.hypot(*v)
    return (v[0] / size, v[1] / size)


def _off_axes(angle, gap=12.0):
    """The angle moved until it is `gap` degrees from the nearest axis at least."""
    near = 90 * round(angle / 90)
    diff = angle - near
    return angle if abs(diff) >= gap else near + (gap if diff >= 0 else -gap)


def _on_circle(f, arrows):
    """Arrows of length 1, each with its name outside the circle on its own ray. The first arrow lies
    along the x axis: its name stands just off the axis, on the side that the other arrows do not
    turn to. The other arrows all turn to one side, each further than the one before: their names
    follow in that order, the first 9 degrees from the axis at least, each 14 degrees from the one
    before."""
    angles = [math.degrees(math.atan2(u[1], u[0])) for u, _, _ in arrows]
    side = 1 if angles[-1] > 0 else -1
    spots, last = [-13 * side], 9 - 14
    for angle in angles[1:]:
        last = max(side * angle, last + 14)
        spots.append(side * last)
    for (u, colour, name), angle in zip(arrows, spots):
        f.vector(u, colour, width=2.4)
        r = math.radians(angle)
        f.label((1.24 * math.cos(r), 1.24 * math.sin(r)), name, colour)


def first_step(p, lang="en"):
    """The brief: z0 and the direction of z1 = M z0, both with the length 1."""
    z1 = _steps(p)[0]
    f = _circle_plane()
    _on_circle(f, [((1.0, 0.0), "blue", "z_0"), (_unit(z1), "purple", "z_1")])
    return f


def closing_in(p, lang="en"):
    """After checkpoint 5: z0, z1 and z2 with the length 1, and the line of q_1 that they turn towards.
    The line ends just outside the circle on the side of the arrows, and has its name at the other end."""
    z1, z2, *_ = _steps(p)
    _, _, u1, _ = _symmetric(p["M"])
    q = _unit(u1)                   # its first entry is positive, as that of every arrow here
    f = _circle_plane()
    f.segment((-1.4 * q[0], -1.4 * q[1]), (1.06 * q[0], 1.06 * q[1]), "gray", width=1.4, dashed=True)
    r = math.radians(_off_axes(math.degrees(math.atan2(-q[1], -q[0]))))
    f.label((1.56 * math.cos(r), 1.56 * math.sin(r)), "q_1", "gray")
    _on_circle(f, [((1.0, 0.0), "blue", "z_0"), (_unit(z1), "purple", "z_1"), (_unit(z2), "green", "z_2")])
    return f
