"""Figures of svd-gate (D-020), and the numbers its pages show (`show`).

Four kinds of picture, all with u to the right and v down, as in an image.

A window as pixels in a row (as in least-squares-gate and eigen-gate): each pixel is shaded the way
its brightness grows, steeper for a longer gradient, with the arrow of its gradient on it.

The plane of gradients: the gradients of a window as arrows from one point. A flow lives in the same
plane, so the directions that a window reads strongest and weakest are drawn there, with the shadow
of each gradient on such a direction: the reading of that pixel for a flow of length 1.

The curve of the readings: in every direction d, the point at the distance |A d| from the origin.

The plane of flows: a point is a flow (u, v). A pixel is the line of the flows for which it would
read exactly what it read; a flow is a dot.

One colour for one role on every page: blue is the direction a window reads strongest (v_1) and
what lies along it; orange the direction it reads weakest (v_2, d); ink is a measurement (a
gradient, the line of a pixel); green is what a fit gives (the flow A+ b, the flows that noise can
reach); purple is what belongs to the edge version (its flows, its flow A_1+ b); gray marks guides.

Briefs draw the givens only: the pixels of a window, its gradients from one point, the three lines
of a frame. The directions v_1 and d, the curve, the shadows, the layers, the flows and the reach of
the noise are drawn on after pages. The shadows on v_1 are the rows of A_1, so they wait for the page
after checkpoint 2.

The two windows of the overview (CORNER, EDGE) are no variant's: their entries are not whole.
"""
import math
from fractions import Fraction

from draw import Plane, canvas, fit, grey, row

CORNER = [[3.5, 0.5], [-1, 4.5], [2.5, -3.5]]     # the windows of the overview
EDGE = [[3.5, 2.5], [4.5, 3], [-3, -2.5]]
BESIDE = 13                                       # the number of a line stands so many pixels beside it
WORDS = {
    "en": {"pixel": "pixel {}", "corner": "gradients in many directions: a corner",
           "edge": "gradients nearly on one line: almost an edge",
           "window": "your window $A$", "nearest": "its nearest edge $A_1$", "left": "what is left, $A - A_1$",
           "three": "three pixels", "four": "with the fourth pixel"},
    "vi": {"pixel": "điểm ảnh {}", "corner": "gradient theo nhiều hướng: một góc",
           "edge": "gradient gần như trên một đường thẳng: gần như một cạnh",
           "window": "cửa sổ $A$ của bạn", "nearest": "cạnh gần nó nhất, $A_1$", "left": "phần còn lại, $A - A_1$",
           "three": "ba điểm ảnh", "four": "thêm điểm ảnh thứ tư"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- numbers, exact

def _dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def _times(M, v):
    return [_dot(r, v) for r in M]


def _gram(M):
    return sum(r[0] * r[0] for r in M), sum(r[0] * r[1] for r in M), sum(r[1] * r[1] for r in M)


def _roots(p, q, r):
    """The two whole eigenvalues of [[p, q], [q, r]], larger first."""
    root = math.isqrt((p + r) ** 2 - 4 * (p * r - q * q))
    return (p + r + root) // 2, (p + r - root) // 2


def _primitive(v):
    k = math.gcd(*v)
    v = [x // k for x in v]
    return v if v[0] > 0 else [-x for x in v]


def _parts(M):
    """The Gram matrix of a window, its eigenvalues l1 > l2, the whole eigenvector w1 of l1 (first
    entry positive) and w2, the same turned a quarter: an eigenvector of l2."""
    p, q, r = _gram(M)
    l1, l2 = _roots(p, q, r)
    w1 = _primitive([q, l1 - p])
    return {"p": p, "q": q, "r": r, "l1": l1, "l2": l2, "w1": w1, "w2": [-w1[1], w1[0]], "n": w1[0] ** 2 + w1[1] ** 2}


def _first(p):
    """The first window: its parts, the edge A1, the pseudo-inverse and the two flows of the frame."""
    A, b = p["A"], p["b"]
    k = _parts(A)
    w1, n, l1 = k["w1"], k["n"], k["l1"]
    Aw = [int(x) for x in _times(A, w1)]
    A1 = [[Fraction(x * y, n) for y in w1] for x in Aw]
    det = k["l1"] * k["l2"]
    tops = [[k["r"] * r[0] - k["q"] * r[1] for r in A], [k["p"] * r[1] - k["q"] * r[0] for r in A]]   # adj(A^T A) A^T
    Ap = [[Fraction(x, det) for x in r] for r in tops]
    c = int(_dot(Aw, b))
    return {**k, "Aw": Aw, "A1": A1, "rest": [[Fraction(a) - x for a, x in zip(ra, rx)] for ra, rx in zip(A, A1)],
            "det": det, "Ap": Ap, "f": _times(Ap, b), "c": c, "f1": [Fraction(x * c, n * l1) for x in w1]}


def _second(p):
    """The second window: its parts, and those of the window with the fourth pixel."""
    B = p["B"]
    k = _parts(B)
    B4 = [list(r) for r in B] + [list(p["g"])]
    g4 = _gram(B4)
    n1, n2 = _roots(*g4)
    w4 = _primitive([g4[1], n1 - g4[0]])
    return {**k, "Bw": [int(x) for x in _times(B, k["w2"])], "B4": B4, "g4": g4, "n1": n1, "n2": n2, "w41": w4, "w42": [-w4[1], w4[0]]}


# ---- how a number is written

def _tex(v):
    """A fraction for a formula: an integer as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    return [_texs(r) for r in v] if isinstance(v, (list, tuple)) else _tex(v)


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
    """sqrt(m) for a whole m, with what is a square taken out."""
    s, r = _root_parts(m)
    return str(s) if r == 1 else (("" if s == 1 else str(s)) + rf"\sqrt{{{r}}}")


def _ratio_root_tex(q) -> str:
    """sqrt(q) for a positive fraction q."""
    q = Fraction(q)
    if q.denominator == 1:
        return _root_tex(q.numerator)
    a, b = _root_parts(q.numerator), _root_parts(q.denominator)
    if a[1] == 1 and b[1] == 1:
        return str(_tex(Fraction(a[0], b[0])))
    return rf"\sqrt{{\tfrac{{{q.numerator}}}{{{q.denominator}}}}}"


def _ratio_root_value(q) -> str:
    """What follows sqrt(q) in a formula: ` = 3` or ` = \\tfrac{7}{3}` where the root is rational, else ` \\approx 3.55`."""
    root = _ratio_root_tex(q)
    return rf" \approx {_decimal(math.sqrt(q))}" if "sqrt" in root else f" = {root}"


def _one_over_root_tex(m: int) -> str:
    """1 / sqrt(m)."""
    s, r = _root_parts(m)
    return rf"\tfrac{{1}}{{{s}}}" if r == 1 else rf"\tfrac{{1}}{{{_root_tex(m)}}}"


def _over_root(v, n: int) -> str:
    """The whole vector v divided by sqrt(n), as a column with the factor in front."""
    return _one_over_root_tex(n) + r"\begin{bmatrix} " + r" \\ ".join(str(x) for x in v) + r" \end{bmatrix}"


def _decimal(v, digits=2) -> str:
    return f"{float(v):.{digits}f}"


def _as_decimal(q, digits=2) -> str:
    """What follows a fraction in a formula: ` \\approx 13.33`, ` = 13.5` where the decimal is exact,
    and nothing for a whole number."""
    q = Fraction(q)
    if q.denominator == 1:
        return ""
    short = f"{float(q):.{digits}f}"
    return rf" = {float(q):g}" if Fraction(short) == q else rf" \approx {short}"


def _root_as_decimal(m: int) -> str:
    """The same after sqrt(m)."""
    return "" if _root_parts(m)[1] == 1 else rf" \approx {_decimal(math.sqrt(m))}"


def _one_over_root_as_decimal(m: int) -> str:
    """The same after 1 / sqrt(m)."""
    s, r = _root_parts(m)
    return _as_decimal(Fraction(1, s)) if r == 1 else rf" \approx {_decimal(1 / math.sqrt(m))}"


def _poly(trace, det) -> str:
    return rf"\lambda^2 - {trace}\lambda + {det}"


def _factored(l1, l2) -> str:
    return rf"(\lambda - {l1})(\lambda - {l2})"


def _longest(M) -> int:
    """The index of the longest gradient (the first of them, should two be equally long)."""
    sizes = [r[0] * r[0] + r[1] * r[1] for r in M]
    return sizes.index(max(sizes))


def show(p, lang="en"):
    """What the labels, the briefs and the after pages say in numbers: `k1` to `k5`, one per checkpoint."""
    B, g = p["B"], p["g"]
    a, s = _first(p), _second(p)
    l1, l2, w1, n = a["l1"], a["l2"], a["w1"], a["n"]
    G = [[a["p"], a["q"]], [a["q"], a["r"]]]

    # checkpoint 1: the slip takes the lengths of the columns for the singular values
    k1 = {
        "G": G, "poly": _poly(a["p"] + a["r"], l1 * l2), "factored": _factored(l1, l2), "l1": l1, "l2": l2,
        "s1": _root_tex(l1), "s2": _root_tex(l2), "s1_dec": _root_as_decimal(l1), "s2_dec": _root_as_decimal(l2),
        "w1": w1, "v1": _over_root(w1, n), "a1": _over_root(a["Aw"], n),
        "col1": _root_tex(a["p"]), "col2": _root_tex(a["r"]),
        "col1_dec": _root_as_decimal(a["p"]), "col2_dec": _root_as_decimal(a["r"]),
    }

    # checkpoint 2: the slip leaves sigma_1 out of the layer
    k2 = {
        "A1": _texs(a["A1"]), "rest": _texs(a["rest"]), "n": n, "Aw": a["Aw"], "w1_row": [w1],
        "rest_sum": _tex(sum(x * x for r in a["rest"] for x in r)), "total": l1 + l2, "kept": _tex(Fraction(l1, l1 + l2)),
        "kept_reduced": math.gcd(l1, l1 + l2) > 1, "percent": round(100 * l1 / (l1 + l2)),
        "percent_exact": 100 * l1 % (l1 + l2) == 0,
    }

    # checkpoint 3: the slip divides by sigma_1 once
    f, f1, c = a["f"], a["f1"], a["c"]
    k3 = {
        "det": a["det"], "adj": [[a["r"], -a["q"]], [-a["q"], a["p"]]], "Ap": _texs(a["Ap"]),
        "f": _texs(f), "f1": _texs(f1), "c": c, "w1": w1, "n": n, "l1": l1,
        "once": _decimal(math.sqrt(l1) * math.hypot(float(f1[0]), float(f1[1]))), "right": _decimal(math.hypot(float(f1[0]), float(f1[1]))),
    }

    # checkpoint 4: the slip turns the longest gradient by a right angle
    m1, m2, d, n2 = s["l1"], s["l2"], s["w2"], s["n"]
    H = [[s["p"], s["q"]], [s["q"], s["r"]]]
    topb = _longest(B)
    gb = B[topb]
    across = [-gb[1], gb[0]]
    gg = gb[0] * gb[0] + gb[1] * gb[1]
    across_read = [int(_dot(r, across)) for r in B]
    k4 = {
        "H": H, "poly": _poly(s["p"] + s["r"], m1 * m2), "factored": _factored(m1, m2), "m2": m2,
        "shift": [[s["p"] - m2, s["q"]], [s["q"], s["r"] - m2]],
        "d": _over_root(d, n2), "miss": _over_root(s["Bw"], n2),
        "s1": _root_tex(m1), "s2": _root_tex(m2), "s1_dec": _root_as_decimal(m1), "s2_dec": _root_as_decimal(m2),
        "top": topb + 1, "across": across, "across_sum": _tex(Fraction(sum(x * x for x in across_read), gg)),
        "across_dec": _as_decimal(Fraction(sum(x * x for x in across_read), gg)),
    }

    # checkpoint 5: the slip leaves the root out
    n1, n2_ = s["n1"], s["n2"]
    g4 = s["g4"]
    kA, kB, k4_ = Fraction(l1, l2), Fraction(m1, m2), Fraction(n1, n2_)      # squares of the condition numbers
    sees = Fraction(int(_dot(g, d)) ** 2, n2)                                # what the new pixel reads along d, squared
    k5 = {
        "B4": s["B4"], "G4": [[g4[0], g4[1]], [g4[1], g4[2]]], "outer": [[g[0] * g[0], g[0] * g[1]], [g[0] * g[1], g[1] * g[1]]],
        "poly": _poly(g4[0] + g4[2], n1 * n2_), "factored": _factored(n1, n2_), "n1": n1, "n2": n2_, "m1": m1, "m2": m2,
        "kB": _ratio_root_value(kB), "k4": _ratio_root_value(k4_), "kA": _ratio_root_value(kA), "a1": l1, "a2": l2,
        "worst": [_one_over_root_tex(m2) + _one_over_root_as_decimal(m2), _one_over_root_tex(n2_) + _one_over_root_as_decimal(n2_)],
        "squared": _tex(kB) if kB.denominator == 1 else "", "squared_dec": _as_decimal(kB, 1),
        "sees": _tex(sees), "sees_dec": _as_decimal(sees, 1),
        "along": f"{float(m2 + sees):.4g}" if "approx" not in _as_decimal(sees, 1) else _decimal(m2 + sees, 1),
        "along_exact": "approx" not in _as_decimal(sees, 1),
        "same_weakest": m2 + sees == n2_,
    }
    return {"k1": k1, "k2": k2, "k3": k3, "k4": k4, "k5": k5}


# ---- a window as pixels in a row

def _fl(q):
    return tuple(float(x) for x in q)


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


def _strip(rows, lang, cell=100, gap=26, longest=None, numbers=True, strong=()):
    """The pixels of a window in a row. Each is shaded the way its brightness grows, steeper for a
    longer gradient (`longest` is the gradient that gets the steepest shading), with the arrow of
    its gradient on it, its number over it and, with `numbers`, the gradient's two numbers under it.
    A pixel of `strong` has a thick frame."""
    w = _w(lang)
    rows = [_fl(r) for r in rows]
    bands, top = 9, 30
    longest = longest or max(math.hypot(*r) for r in rows)
    f = canvas(len(rows) * cell + (len(rows) - 1) * gap + 12, top + cell + (34 if numbers else 10))
    for k, (ix, iy) in enumerate(rows):
        x0, y0 = 6 + k * (cell + gap), top
        cx, cy = x0 + cell / 2, y0 + cell / 2
        square = [(x0, y0), (x0 + cell, y0), (x0 + cell, y0 + cell), (x0, y0 + cell)]
        size = math.hypot(ix, iy)
        if size < 1e-9:                                     # a pixel that reads nothing: flat
            f.polygon(square, grey(0.62), opacity=1, stroke=False)
        else:
            ux, uy = ix / size, iy / size
            reach = cell / 2 * (abs(ux) + abs(uy))          # the corners lie this far along the gradient
            for j in range(bands):
                lo, hi = -reach + 2 * reach * j / bands, -reach + 2 * reach * (j + 1) / bands
                piece = _clipped(_clipped(square, ux, uy, ux * cx + uy * cy + hi), -ux, -uy, -(ux * cx + uy * cy + lo))
                if len(piece) >= 3:
                    mid = (j + 0.5) / bands - 0.5           # -0.5 at the dark end, 0.5 at the bright end
                    f.polygon(piece, grey(0.62 + 0.72 * mid * min(1.0, size / longest)), opacity=1, stroke=False)
            length = max(0.2 * cell, 0.44 * cell * min(1.0, size / longest))
            f.arrow((cx - ux * length / 2, cy - uy * length / 2), (cx + ux * length / 2, cy + uy * length / 2), "ink",
                    width=2.4 if cell >= 80 else 2.0)
        f.polygon(square, "ink" if k in strong else "gray", opacity=0, width=2.6 if k in strong else 1.2)
        f.note((cx, y0 - 13), w["pixel"].format(k + 1), "gray")
        if numbers:
            f.label((cx, y0 + cell + 17), f"({_g(ix)}, {_g(iy)})", "ink")
    return f


def overview(p, lang="en"):
    """Two example windows: one at a corner, one that is almost an edge."""
    w = _w(lang)
    return row(_strip(CORNER, lang, cell=88, gap=20), _strip(EDGE, lang, cell=88, gap=20), gap=56, captions=[w["corner"], w["edge"]])


def window_a(p, lang="en"):
    """Checkpoint 1's brief: the three pixels of the first window (givens)."""
    return _strip(p["A"], lang)


def window_b(p, lang="en"):
    """Checkpoint 4's brief: the three pixels of the second window (givens)."""
    return _strip(p["B"], lang)


def four_pixels(p, lang="en"):
    """Checkpoint 5's brief: the second window with its fourth pixel (givens)."""
    return _strip(p["B"] + [p["g"]], lang, strong=(3,))


def layers(p, lang="en"):
    """Checkpoint 2's after page: the window is its nearest edge plus what is left, another edge."""
    w = _w(lang)
    a = _first(p)
    longest = max(math.hypot(*r) for r in p["A"])
    strips = [_strip(M, lang, cell=62, gap=10, longest=longest, numbers=False) for M in (p["A"], a["A1"], a["rest"])]
    return row(*strips, gap=40, between=["=", "+"], captions=[w["window"], w["nearest"], w["left"]])


# ---- the plane of gradients

def _gradient_plane(rows, room=320, names=("u", "v")):
    """A square plane around the origin that holds the gradients, v down, with its grid and numbers."""
    reach = max(abs(x) for r in rows for x in r) + 1
    f = Plane((-reach, reach), (-reach, reach), y_down=True, scale=room / (2 * reach), pad=24)
    f.grid(1).axes(names=names)
    f.numbers(1 if reach <= 6 else 2)
    return f, reach


def _axes(f):
    """The two axes of a plane, for `place`: a pixel's number on an axis would read like a number of
    the axis."""
    return [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))]


def _arrows(f, rows, avoid, colour="ink"):
    """The gradients as arrows from the origin, each with the number of its pixel at its tip."""
    for r in rows:
        f.vector(r, colour, width=1.9)
    segs = [((0, 0), tuple(r)) for r in rows]
    for k, r in enumerate(rows):
        f.label(r, str(k + 1), colour, **f.place(r, str(k + 1), avoid + segs + _axes(f), dist=11))
    return segs


def gradients_a(p, lang="en"):
    """Checkpoint 2's brief: the three gradients of the first window from one point (givens)."""
    f, _ = _gradient_plane(p["A"], names=("I_x", "I_y"))
    _arrows(f, p["A"], [])
    return f


def _shadows(rows, w, other, colour, name):
    """The gradients, the line of the direction w with the shadow of each gradient on it, the line of
    the direction `other` at a right angle to it, and the unit vector along w with its name."""
    f, reach = _gradient_plane(rows)
    n = math.hypot(*w)
    u = (w[0] / n, w[1] / n)
    o = (other[0] / n, other[1] / n)
    far = 1.5 * reach
    faint = "#f6b896" if colour == "blue" else "#a9c1f5"
    f.line((0, 0), o, faint, width=1.2)
    f.line((0, 0), u, colour, width=1.4)
    lines = [((-far * u[0], -far * u[1]), (far * u[0], far * u[1])), ((-far * o[0], -far * o[1]), (far * o[0], far * o[1]))]
    feet = []
    for r in rows:
        t = r[0] * u[0] + r[1] * u[1]
        foot = (t * u[0], t * u[1])
        feet.append(foot)
        f.segment(r, foot, "gray", width=1.2, dashed=True)
    segs = _arrows(f, rows, lines + [(tuple(r), foot) for r, foot in zip(rows, feet)] + feet)
    for foot in feet:
        f.point(foot, color=colour, r=3.4)
    f.vector(u, colour, width=3.4)
    f.label(u, name, colour, **f.place(u, name, lines + segs + feet + _axes(f), dist=12))
    return f


def every_direction(p, lang="en"):
    """Checkpoint 1's after page: in every direction d the point at the distance |A d| from the
    origin. The largest distance is sigma_1 (blue), the smallest sigma_2 (orange), and the two dots
    on the axes are at the lengths of the columns."""
    A, k = p["A"], _parts(p["A"])
    s1, s2, n = math.sqrt(k["l1"]), math.sqrt(k["l2"]), math.sqrt(k["n"])
    half = math.ceil(s1) + 0.5
    f = Plane((-half, half), (-half, half), y_down=True, scale=320 / (2 * half), pad=24)
    f.grid(1).axes(names=("u", "v"))
    f.numbers(1 if half < 6 else 2)
    curve = []
    for j in range(180):
        d = (math.cos(math.pi * j / 90), math.sin(math.pi * j / 90))
        size = math.hypot(*(r[0] * d[0] + r[1] * d[1] for r in A))
        curve.append((size * d[0], size * d[1]))
    f.polygon(curve, "gray", opacity=0.12, width=1.6)
    far = (s1 * k["w1"][0] / n, s1 * k["w1"][1] / n)
    near = (s2 * k["w2"][0] / n, s2 * k["w2"][1] / n)
    if near[0] < 0:                                       # one side of the curve is like the other: take the
        near = (-near[0], -near[1])                       # right one, next to the end of the blue arrow
    f.segment((0, 0), far, "blue", width=2.6)
    f.segment((0, 0), near, "orange", width=2.6)
    dots = [(math.sqrt(k["p"]), 0), (0, math.sqrt(k["r"]))]
    for q in dots:
        f.point(q, color="ink", r=4)
    avoid = list(zip(curve, curve[1:] + curve[:1])) + [((0, 0), far), ((0, 0), near)] + dots + _axes(f)
    for tip, name, colour in ((far, r"\sigma_1", "blue"), (near, r"\sigma_2", "orange")):
        f.point(tip, color=colour, r=3.4)
        f.label(tip, name, colour, **f.place(tip, "s_1", avoid, dist=12))
    return f


def read_best(p, lang="en"):
    """Checkpoint 2's after page: the shadows of the gradients on v_1 are the rows of A_1."""
    k = _parts(p["A"])
    return _shadows(p["A"], k["w1"], k["w2"], "blue", "v_1")


def read_least(p, lang="en"):
    """Checkpoint 4's after page: the shadows of the gradients of the second window on d."""
    k = _parts(p["B"])
    return _shadows(p["B"], k["w2"], k["w1"], "orange", "d")


# ---- the plane of flows

def _solve(M, r):
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return [Fraction(M[1][1] * r[0] - M[0][1] * r[1], det), Fraction(M[0][0] * r[1] - M[1][0] * r[0], det)]


def _corners(g, b):
    """The three points where two of the three lines cross."""
    return [_solve([g[i], g[j]], [b[i], b[j]]) for i, j in ((0, 1), (0, 2), (1, 2))]


def _abc(g, b):
    """The lines of the pixels, each as (a, b, c) of a u + b v + c = 0."""
    return [(r[0], r[1], -y) for r, y in zip(g, b)]


def _seg_distance(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _plane(points, lines=(), room=400, margin=0.5):
    """The plane of flows around the origin and the points, v down, with a grid, the axes u and v,
    and numbers. It is a little wider where one of the `lines` (a, b, c) would run through the name
    of an axis."""
    x, y, _ = fit([(0, 0), *(_fl(q) for q in points)], room=room, margin=margin)

    def plane(more, room):
        (x0, x1), (y0, y1) = (x[0], x[1] + more[0]), (y[0], y[1] + more[1])
        return Plane((x0, x1), (y0, y1), y_down=True, scale=max(24, min(92, room / max(x1 - x0, y1 - y0))), pad=28)

    def names_free(more):
        f = plane(more, 400)
        pieces = [[f.px(q) for q in s] for l in lines if (s := f.visible_abc(l))]
        return all(_seg_distance((at[0] + aside, at[1]), *s) >= 10
                   for at, aside in zip(f._axis_names(), (-4, 4)) if at for s in pieces)

    sizes = [(a / 2, b / 2) for a in range(4) for b in range(4)]
    f = plane(next((m for m in sorted(sizes, key=sum) if names_free(m)), (0, 0)), room)
    f.grid(1)
    f.axes(names=("u", "v"))
    f.numbers(1)
    return f


def _lines(f, g, b, keep_off=(), light=False, clear=()):
    """The line of each pixel, in ink, and its number close beside it, where the other lines, the
    points of `keep_off` and the segments of `clear` are far. Returns the pieces drawn."""
    segs = []
    for line in _abc(g, b):
        f.line_abc(line, "gray" if light else "ink", width=1.8 * (0.7 if light else 1))
        segs.append(f.visible_abc(line))
    drawn = [s for s in segs if s]
    others = [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))] + [(_fl(s), _fl(t)) for s, t in clear] + [(_fl(q), _fl(q)) for q in keep_off]
    names = [q for q in f._axis_names() if q]
    taken = f.__dict__.setdefault("_taken", [])          # the boxes of the labels, which `place` reads
    for k, seg in enumerate(segs):
        if not seg:
            continue
        (x0, y0), (x1, y1) = f.px(seg[0]), f.px(seg[1])
        size = math.hypot(x1 - x0, y1 - y0)
        pieces = [[f.px(q) for q in s] for j, s in enumerate(segs) if s and j != k] + [[f.px(q) for q in s] for s in others]
        best = None
        for t in (0.08, 0.92, 0.14, 0.86, 0.2, 0.8, 0.27, 0.73, 0.35, 0.65, 0.43, 0.57, 0.5):
            for side in (BESIDE, -BESIDE):
                x, y = x0 + t * (x1 - x0) + side * (y1 - y0) / size, y0 + t * (y1 - y0) - side * (x1 - x0) / size
                room = min([_seg_distance((x, y), *s) for s in pieces] + [math.hypot(x - q[0], y - q[1]) for q in names]
                           + [math.hypot(x - (q[0] + q[2]) / 2, y - (q[1] + q[3]) / 2) for q in taken]
                           + [2 * BESIDE + 4 * min(x - f.pad - 14, f.width - f.pad - x, y - f.pad, f.height - f.pad - 10 - y, 0)])
                if best is None or room > best[0] + 1:   # clear is clear: then the first spot wins
                    best = (room, x, y)
        _, x, y = best
        taken.append((x - 6, y - 8, x + 6, y + 8))
        f.label(seg[0], str(k + 1), "gray" if light else "ink", offset=(x - x0, y - y0))
    return drawn


def _frame_plane(p):
    """The numbers of the frame, the line of the edge's flows, and the plane of both pictures of
    checkpoint 3: they hold the same part of the plane, and no line of either runs through the name
    of an axis where a little more room avoids it."""
    a, A, b = _first(p), p["A"], p["b"]
    w1 = a["w1"]
    level = (w1[0], w1[1], -float(Fraction(a["c"], a["l1"])))         # w1 . f = c / l1: the flows of the edge
    lines = [*_abc(A, b), level, (w1[1], -w1[0], 0)]                  # and the line of v1
    return a, level, _plane(_corners(A, b) + [a["f"], a["f1"]], lines)


def frame_lines(p, lang="en"):
    """Checkpoint 3's brief: the three lines of the frame (givens)."""
    _, _, f = _frame_plane(p)
    _lines(f, p["A"], p["b"])
    return f


def two_flows(p, lang="en"):
    """Checkpoint 3's after page: the flow of the window, the line of all the least-squares flows of
    its edge version, and the shortest of them."""
    A, b = p["A"], p["b"]
    a, level, fig = _frame_plane(p)
    f, f1, w1 = _fl(a["f"]), _fl(a["f1"]), a["w1"]
    edge = fig.visible_abc(level)
    along = fig.visible((0, 0), (w1[0], w1[1]))                       # the line of v1
    drawn = _lines(fig, A, b, keep_off=[f, f1], light=True, clear=[s for s in (edge, along) if s])
    fig.line((0, 0), (w1[0], w1[1]), "blue", width=1.2)
    fig.line_abc(level, "purple", width=1.6, dashed=True)
    fig.right_angle(f1, (0, 0), f, size=8)
    fig.arrow((0, 0), f1, "purple", width=2.4)
    fig.point(f, color="green", r=4.6)
    fig.point(f1, color="purple", r=4.2)
    avoid = drawn + [s for s in (edge, along) if s] + [((0, 0), f1), f, f1] + _axes(fig)
    fig.label(f, "f", "green", **fig.place(f, "f", avoid, dist=12))
    fig.label(f1, "f_1", "purple", **fig.place(f1, "f_1", avoid, dist=12))
    return fig


# ---- checkpoint 5: where noise can move a flow

def _reach_panel(M, half, colour="green"):
    """The flows that a noise of length 1 can add to the flow of the window M: an ellipse with the
    half-axes v_i / sigma_i. `half` is half the width of the picture, in pixels of flow."""
    p, q, r = _gram(M)
    l1, l2 = _roots(p, q, r)
    w1 = _primitive([q, l1 - p])
    n = math.hypot(*w1)
    short = (w1[0] / n / math.sqrt(l1), w1[1] / n / math.sqrt(l1))
    long = (-w1[1] / n / math.sqrt(l2), w1[0] / n / math.sqrt(l2))
    f = Plane((-half, half), (-half, half), y_down=True, scale=130 / half, pad=36)
    step = 0.25 if half <= 0.6 else 0.5
    f.grid(step).axes(names=("u", "v"))
    f.numbers(step)
    f.ellipse((0, 0), short, long, colour, opacity=0.18, width=1.8)
    f.segment((-long[0], -long[1]), long, "orange", width=2.2)
    f.segment((-short[0], -short[1]), short, "blue", width=2.2)
    return f


def noise_reach(p, lang="en"):
    """Checkpoint 5's after page: how far a noise of length 1 can move the flow, with three pixels
    and with four, at one scale."""
    w = _w(lang)
    s = _second(p)
    half = math.ceil(4 / math.sqrt(s["l2"]) + 0.6) / 4            # the long half-axis of the first panel, and some room
    return row(_reach_panel(p["B"], half), _reach_panel(s["B4"], half), gap=40, captions=[w["three"], w["four"]])
