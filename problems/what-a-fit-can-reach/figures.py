"""Figures of what-a-fit-can-reach (D-020), and the numbers its pages show (`show`).

One colour for one role on every page: blue is the first pattern or column (a, a1, q1), orange the
second (a2, q2), ink what is measured (the patch b, the edge points), green what the fit gives (the
part along the pattern, the fitted patch p, the fitted line after a slip), purple a leftover, red a
mistake, gray a guide (the piece of the plane of the columns, a right angle, the fitted line before
a slip).

A patch has three pixels, so it is drawn in two ways: as three bars (what a matcher sees) and as an
arrow in space with one axis for each pixel (where the projection can be seen).

Briefs draw the givens only: the patterns, the patch, the edge points. The part along a pattern, the
fitted patch, the leftover, the frame q1, q2, the fitted lines and the matrix P of the line fit are
drawn on the after pages.

Fixed examples, which no variant has: the constant pattern (1, 1, 1) with the patch (5, 2, 2) in
checkpoint 1; the columns (1, 1, 1) and (0, 1, 2) with the patch (1, 5, 3) in checkpoint 2; the
columns (3, 0, 4) and (3, 2, 4) with the patch (7, 4, 1) in checkpoint 3 (a variant's first column
has no 0); three points at the columns 1, 2, 6 in checkpoint 4 (a variant has four); the arrows of
the overview and of `separate_fails` are not whole numbers or not a variant's size.
"""
import math
from fractions import Fraction

from draw import Plane, Space, canvas, fit, matrix, row, tick_step

LINE = "#a9c1f5"    # the line of a pattern: a light blue under the blue arrow
PATCH = "#6b7280"   # the piece of the plane of two patterns
OVERVIEW = {"a1": (2.4, 0.3, 0.2), "a2": (0.2, 2.3, 0.5), "b": (1.7, 1.2, 2.2)}
MEAN_PATCH = (5, 2, 2)                              # checkpoint 1: the constant pattern takes (3, 3, 3)
RAMP_PATCH, RAMP_FIT = (1, 5, 3), (2, 3, 4)         # checkpoint 2: a brightness and a ramp
LEVER = {"xs": [1, 2, 6], "ys": [2, 3, 3], "far": 2, "delta": 2}   # checkpoint 4
SKEW = {"v": (3, 3), "d1": (2, 1), "d2": (1, 2)}    # `separate_fails`, left
SQUARE = {"v": (3, 3), "d1": (2, 1), "d2": (-1, 2)}  # ... and right
# the words drawn inside figures and written into sentences, by page language (D-021)
WORDS = {
    "en": {
        "pattern": "the pattern $a$", "patch": "the patch $b$", "is": "the patch", "along": "the part along $a$",
        "mean": "its mean", "left": "what is left", "leftover": "the leftover", "fit": "the nearest mix",
        "skew": "not at a right angle", "square": "at a right angle",
        "normal": "the normal equations", "triangular": "the triangular system",
        "and": "and", "down": "{} pixels further down", "up": "{} pixels further up",
    },
    "vi": {
        "pattern": "mẫu $a$", "patch": "mảnh ảnh $b$", "is": "mảnh ảnh", "along": "phần dọc theo $a$",
        "mean": "trung bình của nó", "left": "phần còn lại", "leftover": "phần dư", "fit": "tổ hợp gần nhất",
        "skew": "không vuông góc", "square": "vuông góc",
        "normal": "hệ phương trình chuẩn", "triangular": "hệ tam giác",
        "and": "và", "down": "lệch xuống {} điểm ảnh", "up": "lệch lên {} điểm ảnh",
    },
}


# ---- arithmetic, exact

def _dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _mul(c, v):
    return [c * x for x in v]


def _add(u, v):
    return [a + b for a, b in zip(u, v)]


def _sub(u, v):
    return [a - b for a, b in zip(u, v)]


def _outer(u, v):
    return [[Fraction(x) * y for y in v] for x in u]


def _root(q):
    """The square root of a rational square, as a Fraction."""
    q = Fraction(q)
    return Fraction(math.isqrt(q.numerator), math.isqrt(q.denominator))


def _fl(v):
    return tuple(float(x) for x in v)


def _unit(v):
    n = math.sqrt(sum(float(x) ** 2 for x in v))
    return tuple(float(x) / n for x in v)


def _whole(M):
    """A matrix of fractions as (denominator, whole-number matrix): M = whole / denominator."""
    den = math.lcm(*(Fraction(x).denominator for r in M for x in r))
    return den, [[int(Fraction(x) * den) for x in r] for r in M]


def _one(p):
    """Checkpoint 1: the pattern, the patch, and the split of the patch."""
    a, b = p["one"]["a"], p["one"]["b"]
    aa, ab = _dot(a, a), _dot(a, b)
    g = ab / aa
    along = _mul(g, a)
    return {"a": a, "b": b, "aa": aa, "ab": ab, "g": g, "along": along, "left": _sub(b, along)}


def _two(p):
    """Checkpoints 2 and 3: the columns, the patch, the projection, Gram-Schmidt and the fit."""
    A, b = p["two"]["A"], p["two"]["b"]
    a1, a2 = [r[0] for r in A], [r[1] for r in A]
    r11 = _root(_dot(a1, a1))
    q1 = [Fraction(x) / r11 for x in a1]
    r12 = _dot(q1, a2)
    u2 = _sub(a2, _mul(r12, q1))
    r22 = _root(_dot(u2, u2))
    q2 = [x / r22 for x in u2]
    c = [_dot(q1, b), _dot(q2, b)]
    w2 = c[1] / r22
    w = [(c[0] - r12 * w2) / r11, w2]
    fitted = _add(_mul(w[0], a1), _mul(w[1], a2))
    cross = _cross(a1, a2)
    k = math.gcd(*cross)
    n = [x // k for x in cross]
    if n < [-x for x in n]:       # the normal with its first entry positive
        n, k = [-x for x in n], -k
    return {"A": A, "b": b, "a1": a1, "a2": a2, "r11": r11, "r12": r12, "r22": r22, "q1": q1, "q2": q2, "u2": u2,
            "c": c, "w": w, "p": fitted, "e": _sub(b, fitted), "cross": cross, "factor": k, "n": n}


def _hat(xs):
    """The projection matrix of the line fit through points at the columns xs, with what it is made of."""
    n = len(xs)
    mean = Fraction(sum(xs), n)
    c = [x - mean for x in xs]
    S = _dot(c, c)
    return {"mean": mean, "c": c, "S": S, "P": [[Fraction(1, n) + u * v / S for v in c] for u in c]}


def _fitted(xs, ys):
    """The least-squares line through points: its slope and its row at x = 0."""
    h = _hat(xs)
    m = _dot(h["c"], ys) / h["S"]
    return m, Fraction(sum(ys), len(ys)) - m * h["mean"]


# ---- how a number is written: in a formula (LaTeX) and inside a figure (plain)

def _tex(v):
    """A fraction for a formula: an integer as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _texs(v):
    return [_texs(r) for r in v] if isinstance(v, (list, tuple)) else _tex(v)


def _bracket(v) -> str:
    """A number as a factor or a term: a negative one in brackets."""
    return f"({_tex(v)})" if Fraction(v) < 0 else str(_tex(v))


def _products(u, v) -> str:
    return " + ".join(rf"{_bracket(x)} \cdot {_bracket(y)}" for x, y in zip(u, v))


def _squares(v) -> str:
    """`3^2 + (-2)^2 + (\\tfrac{8}{3})^2`: a negative number or a fraction in brackets."""
    return " + ".join(f"({_tex(x)})^2" if Fraction(x) < 0 or Fraction(x).denominator != 1 else f"{_tex(x)}^2" for x in v)


def _ratio(n, d) -> str:
    """`\\frac{6}{9} = \\tfrac{2}{3}`: a quotient as it is first written, then reduced when that changes it."""
    v = Fraction(n, d)
    first = ("-" if v < 0 else "") + rf"\frac{{{abs(n)}}}{{{abs(d)}}}"
    return first if (v.denominator == abs(d) and abs(d) != 1) else f"{first} = {_tex(v)}"


def _scaled(c, name: str, lead: bool = True) -> str:
    """`c name` with the sign worked in: `-\\tfrac{1}{3}\\,a`, `a`, `- 2\\,q_1` (not leading)."""
    c = Fraction(c)
    size = "" if abs(c) == 1 else f"{_tex(abs(c))}\\,"
    sign = ("-" if c < 0 else "") if lead else ("- " if c < 0 else "+ ")
    return sign + size + name


def _over(top, S) -> str:
    """`top / S` as a fraction for a formula, top a square c_i^2 that may be a number of quarters:
    `\\frac{9}{14}`, or `\\frac{49}{4 \\cdot 49}` (S is a whole number)."""
    top, S = Fraction(top), Fraction(S)
    assert S.denominator == 1
    under = str(S.numerator) if top.denominator == 1 else f"{top.denominator} \\cdot {S.numerator}"
    return rf"\frac{{{top.numerator}}}{{{under}}}"


def _num(v, sign=False) -> str:
    """A fraction inside a figure: 3/5, −3/5, and +3/5 when the sign is asked for."""
    v = Fraction(v)
    body = str(abs(v.numerator)) + (f"/{v.denominator}" if v.denominator != 1 else "")
    return ("−" if v < 0 else "+" if sign else "") + body


def _run(c, name: str) -> str:
    """`c name` inside a figure: 3/2 a_1, −a_1, a_1."""
    return ("−" if c < 0 else "") + ("" if abs(c) == 1 else _num(abs(c)) + " ") + name


def _pair(q) -> str:
    return "(" + ", ".join(_num(t) for t in q) + ")"


# ---- drawing helpers

def _names(f, items, avoid, dist=12, axes=None):
    """Labels [(at, text, colour)], each placed clear of `avoid` and of the labels before it."""
    for at, text, colour in items:
        f.label(at, text, colour, **f.place(at, text, avoid, dist=dist, axes=axes))


def _bars(values, colour, low, high, unit, width=42, gap=12):
    """Three pixels as bars on a line (the middle gray), each with its number at its end."""
    pad, top = 16, 22
    f = canvas(2 * pad + len(values) * width + (len(values) - 1) * gap, 2 * top + (high - low) * unit)
    zero = top + high * unit
    f.segment((4, zero), (f.width - 4, zero), "gray", width=1.2)
    for i, v in enumerate(values):
        x0 = pad + i * (width + gap)
        y = zero - float(v) * unit
        if v != 0:
            f.polygon([(x0, zero), (x0 + width, zero), (x0 + width, y), (x0, y)], colour, opacity=0.45, width=1.4)
        f.note((x0 + width / 2, y + (-10 if v >= 0 else 11)), _num(v), colour)
    return f


def _bar_row(parts, between, captions, room=150, most=13.0):
    """Patches as bars side by side on one scale: parts [(values, colour)]."""
    values = [float(v) for part, _ in parts for v in part]
    low, high = min(values + [0.0]), max(values + [0.0])
    unit = min(most, room / max(high - low, 1e-9))
    return row(*[_bars(part, colour, low, high, unit) for part, colour in parts], between=between, captions=captions, gap=30)


def _view(vectors, normal=None, face=0.55, weight=1.5, band=0.5, seen_cap=0.6, seen_weight=1.0, gap_weight=1.0,
          turns=range(-160, -64, 5)):
    """The side from which space is seen, as (turn, tilt): the arrows apart from each other and from
    the axes, none end-on, and the plane with this normal seen at a slant (`face` is how squarely: 1
    is face-on, where an arrow that leaves the plane would point at the reader; 0 is edge-on).
    `weight` and `band` say how much a slant near `face` counts and how near it must be; `seen_cap`
    and `seen_weight`, how much the shortest-drawn arrow counts; `gap_weight`, how much the two arrows
    (or arrow and axis) drawn closest in direction count.
    `Space.best_view` only keeps a face from being edge-on; here the plane is the subject."""
    vs = [_fl(v) for v in vectors]
    axes = [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)]
    n = _unit(normal) if normal else None
    best = None
    for turn in turns:
        for tilt in (12, 18, 24, 30, 36, 42):
            a, e = math.radians(turn), math.radians(tilt)
            ca, sa, se, ce = math.cos(a), math.sin(a), math.sin(e), math.cos(e)
            shown = [(ca * x - sa * y, ce * z + se * (sa * x + ca * y)) for x, y, z in vs + axes]
            seen = min(math.hypot(*q) / math.sqrt(sum(c * c for c in v)) for q, v in zip(shown, vs))
            gap = math.pi
            for i in range(len(vs)):
                for j in range(i + 1, len(shown)):
                    d = abs(math.atan2(shown[i][1], shown[i][0]) - math.atan2(shown[j][1], shown[j][0])) % (2 * math.pi)
                    gap = min(gap, min(d, 2 * math.pi - d) * (1.0 if j < len(vs) else 1.6))  # an axis may come closer
            spread = math.pi   # the three axes, as lines: no two of them on top of each other
            for i in range(3):
                for j in range(i + 1, 3):
                    d = abs(math.atan2(shown[-3 + i][1], shown[-3 + i][0]) - math.atan2(shown[-3 + j][1], shown[-3 + j][0])) % math.pi
                    spread = min(spread, d, math.pi - d)
            score = seen_weight * min(seen, seen_cap) / seen_cap + gap_weight * min(gap, 0.45) / 0.45 + min(spread, 0.3) / 0.3
            if n:
                squarely = abs(sum(x * y for x, y in zip(n, (-sa * ce, -ca * ce, se))))
                score += weight * max(0.0, 1 - abs(squarely - face) / band)
            if best is None or score > best[0] + 1e-9:
                best = (score, (turn, tilt))
    return best[1]


def _scene(points, view, room=420, cap=70.0, margin=0.7, least=1.4, step=None):
    """Space around the origin and the points, seen from `view`, with its floor and axes: one axis
    for each pixel of a patch."""
    pts = [(0.0, 0.0, 0.0)] + [_fl(q) for q in points]
    box = {k: (min(q[i] for q in pts) - margin, max(max(q[i] for q in pts) + margin, least)) for i, k in enumerate("xyz")}
    turn, tilt = view
    probe = Space(**box, turn=turn, tilt=tilt, scale=1, pad=0)
    f = Space(**box, turn=turn, tilt=tilt, scale=min(cap, room / max(probe.width, probe.height)), pad=26)
    size = max(b - a for a, b in box.values())
    f.floor(step or (1 if size <= 12 else 2)).axes(names=("1", "2", "3"))
    return f


def _drop(f, q):
    """A dashed guide from a point straight up or down to the floor, and a dot where it meets it."""
    q = _fl(q)
    if abs(q[2]) > 1e-9:
        f.drop(q, axes=False)
    f.point((q[0], q[1], 0), color="light", r=2.2)


def _widened(low, high, wide):
    """The range low..high with a margin, made at least `wide` long about its middle."""
    low, high = low - 0.12 * (high - low) - 0.4, high + 0.12 * (high - low) + 0.4
    more = max(0.0, wide - (high - low)) / 2
    return low - more, high + more


def _corners(u, v, points):
    """The corners of a piece of the plane of the orthonormal u, v around the origin, large enough
    for `points` of it."""
    u, v = _fl(u), _fl(v)
    us = [sum(a * b for a, b in zip(u, _fl(q))) for q in points] + [0.0]
    vs = [sum(a * b for a, b in zip(v, _fl(q))) for q in points] + [0.0]
    wide = 0.6 * max(max(us) - min(us), max(vs) - min(vs))   # a strip does not read as a plane: at least this wide
    low_u, high_u = _widened(min(us), max(us), wide)
    low_v, high_v = _widened(min(vs), max(vs), wide)
    return [tuple(s * a + t * b for a, b in zip(u, v)) for s, t in (
        (high_u, high_v), (low_u, high_v), (low_u, low_v), (high_u, low_v))]


def _piece(f, corners):
    """A piece of a plane, gray, with a thin edge."""
    f.polygon(corners, PATCH, opacity=0.10, stroke=False)
    for a, b in zip(corners, corners[1:] + corners[:1]):
        f.segment(a, b, "light", width=1)


# ---- the overview: what a fit can reach (numbers of its own)

def reach(p, lang="en"):
    """Two columns, the plane of their mixes, a measured vector off the plane, its foot and the leftover."""
    a1, a2, b = OVERVIEW["a1"], OVERVIEW["a2"], OVERVIEW["b"]
    u = _unit(a1)
    rest = [y - sum(s * t for s, t in zip(u, a2)) * x for x, y in zip(u, a2)]
    v = _unit(rest)
    foot = tuple(sum(s * t for s, t in zip(u, b)) * x + sum(s * t for s, t in zip(v, b)) * y for x, y in zip(u, v))
    normal = _cross(u, v)
    turn, tilt = _view([a1, a2, b, foot], normal)
    corners = _corners(u, v, [a1, a2, foot])
    f = Space(x=(-0.5, 2.8), y=(-0.5, 2.7), z=(-0.3, 2.5), turn=turn, tilt=tilt, scale=92, pad=24, fit=corners + [b])
    _piece(f, corners)
    f.right_angle(foot, (0, 0, 0), b)
    f.vector(a1, "blue", width=2.4).vector(a2, "orange", width=2.4)
    f.vector(foot, "green", width=2.6).vector(b, "ink", width=2.6)
    f.arrow(foot, b, "purple", width=2.6)
    mid = tuple((s + t) / 2 for s, t in zip(foot, b))
    arrows = [((0, 0, 0), a1), ((0, 0, 0), a2), ((0, 0, 0), b), ((0, 0, 0), foot), (foot, b)]
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange"), (b, "b", "ink"), (foot, "p", "green"), (mid, "e", "purple")],
           arrows)
    return f


# ---- checkpoint 1: onto one direction

def one_given(p, lang="en"):
    """The variant's pattern and patch as bars (givens)."""
    w = WORDS[lang]
    g = _one(p)
    return _bar_row([(g["a"], "blue"), (g["b"], "ink")], None, [w["pattern"], w["patch"]])


def mean_example(p, lang="en"):
    """The example of the brief: (5, 2, 2) is its mean in every pixel plus what is left."""
    w = WORDS[lang]
    mean = sum(MEAN_PATCH) // 3
    return _bar_row([(MEAN_PATCH, "ink"), ([mean] * 3, "green"), ([v - mean for v in MEAN_PATCH], "purple")],
                    ["=", "+"], [w["is"], w["mean"], w["left"]])


def one_split(p, lang="en"):
    """The variant's patch as the part along the pattern plus the leftover, as bars."""
    w = WORDS[lang]
    g = _one(p)
    return _bar_row([(g["b"], "ink"), (g["along"], "green"), (g["left"], "purple")], ["=", "+"],
                    [w["patch"], w["along"], w["leftover"]])


def one_space(p, lang="en"):
    """The same split in space: the line of the pattern, the patch, its foot on the line, the leftover."""
    g = _one(p)
    a, b, foot = _fl(g["a"]), _fl(g["b"]), _fl(g["along"])
    f = _scene([a, b, foot], _view([a, b, _fl(g["left"])], _cross(a, b), face=0.9))
    f.line((0, 0, 0), a, LINE, width=2)
    f.right_angle(foot, b, (0, 0, 0))
    f.vector(foot, "green", width=5)
    f.vector(a, "blue", width=2).vector(b, "ink", width=2.6)
    f.arrow(foot, b, "purple", width=2.6)
    reach = _mul(6, a)
    mid = tuple((s + t) / 2 for s, t in zip(foot, b))
    avoid = [(tuple(_mul(-1, reach)), tuple(reach)), ((0, 0, 0), b), (foot, b)]
    _names(f, [(b, "b", "ink"), (a, "a", "blue"), (foot, "P b", "green"), (mid, "b - P b", "purple")], avoid, axes=True)
    return f


# ---- checkpoint 2: onto two columns

def _plane_view(g, more=()):
    """The plane of the columns seen clearly open (neither edge-on nor face-on, where the leftover
    would point at the reader), with no arrow drawn much shorter than it is."""
    return _view([g["a1"], g["a2"], g["b"], *more], g["n"], face=0.62, weight=3, band=0.25, seen_cap=0.75,
                 seen_weight=2, gap_weight=2, turns=range(-175, -49, 5))


def two_given(p, lang="en"):
    """The variant's two patterns, a piece of their plane, and the patch (givens)."""
    g = _two(p)
    a1, a2, b = _fl(g["a1"]), _fl(g["a2"]), _fl(g["b"])
    corners = _corners(g["q1"], g["q2"], [a1, a2])
    f = _scene([a1, a2, b] + corners, _plane_view(g))
    _piece(f, corners)
    for q in (a1, a2, b):
        _drop(f, q)
    f.vector(a1, "blue", width=2.4).vector(a2, "orange", width=2.4).vector(b, "ink", width=2.6)
    arrows = [((0, 0, 0), a1), ((0, 0, 0), a2), ((0, 0, 0), b)]
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange"), (b, "b", "ink")], arrows, axes=True)
    return f


def ramp_example(p, lang="en"):
    """The example of the brief: (1, 5, 3) is the mix (2, 3, 4) of a brightness and a ramp plus what is left."""
    w = WORDS[lang]
    left = [x - y for x, y in zip(RAMP_PATCH, RAMP_FIT)]
    return _bar_row([(RAMP_PATCH, "ink"), (RAMP_FIT, "green"), (left, "purple")], ["=", "+"],
                    [w["is"], w["fit"], w["left"]], most=16.0)


def two_foot(p, lang="en"):
    """The patch, the fitted patch in the plane and the leftover, at a right angle to the plane."""
    g = _two(p)
    a1, a2, b, foot = _fl(g["a1"]), _fl(g["a2"]), _fl(g["b"]), _fl(g["p"])
    corners = _corners(g["q1"], g["q2"], [a1, a2, foot])
    f = _scene([a1, a2, b, foot] + corners, _plane_view(g, [g["p"], g["e"]]), room=470)
    _piece(f, corners)
    f.right_angle(foot, (0, 0, 0), b)
    f.vector(a1, "blue", width=2).vector(a2, "orange", width=2)
    f.vector(foot, "green", width=2.8).vector(b, "ink", width=2.6)
    f.arrow(foot, b, "purple", width=2.6)
    mid = tuple((s + t) / 2 for s, t in zip(foot, b))
    arrows = [((0, 0, 0), a1), ((0, 0, 0), a2), ((0, 0, 0), b), ((0, 0, 0), foot), (foot, b)]
    _names(f, [(b, "b", "ink"), (foot, "p", "green"), (mid, "e", "purple"), (a1, "a_1", "blue"), (a2, "a_2", "orange")],
           arrows, axes=True)
    return f


def _shadows(case, caption_ok: bool):
    """One panel of `separate_fails`: a vector, its shadows on two directions, and their sum."""
    v, d1, d2 = case["v"], case["d1"], case["d2"]
    dot = lambda s, t: sum(a * b for a, b in zip(s, t))
    s1 = tuple(dot(v, d1) / dot(d1, d1) * x for x in d1)
    s2 = tuple(dot(v, d2) / dot(d2, d2) * x for x in d2)
    total = (s1[0] + s2[0], s1[1] + s2[1])
    f = Plane(x=(-1.6, 6), y=(-0.8, 6), scale=36, pad=14)
    f.grid().axes(names=("", ""))
    f.line((0, 0), d1, LINE, width=1.6).line((0, 0), d2, "#f6c3a4", width=1.6)
    for s in (s1, s2):
        f.segment(v, s, "gray", width=1.2, dashed=True)
        f.right_angle(s, v, (0, 0))
    f.vector(s1, "blue", width=3.4).vector(s2, "orange", width=3.4)
    f.arrow(s1, total, "orange", width=1.6, dashed=True)
    if caption_ok:
        f.vector(v, "ink", width=2.4)
        f.label(v, "v", "ink", **f.place(v, "v", [((0, 0), v), (s1, total), (v, s1), (v, s2)]))
    else:
        f.vector(total, "red", width=2.4).vector(v, "ink", width=2.4)
        f.label(v, "v", "ink", **f.place(v, "v", [((0, 0), v), ((0, 0), total), (s1, total), (v, s1), (v, s2)]))
    return f


def separate_fails(p, lang="en"):
    """Shadows on two directions, added: wrong when the directions are skew, right at a right angle."""
    w = WORDS[lang]
    return row(_shadows(SKEW, False), _shadows(SQUARE, True), gap=30, captions=[w["skew"], w["square"]])


# ---- checkpoint 3: with orthonormal columns

def triangle_cells(p, lang="en"):
    """The example of the brief as two systems: the normal equations and R w = Q^T b."""
    w = WORDS[lang]
    cell = (46, 42)
    left = matrix([[25, 25, 25], [25, 29, 33]], cell=cell, bar=2, cols={0: "blue", 1: "orange"}, shade=0.10)
    right = matrix([[5, 5, 5], [0, 2, 4]], cell=cell, bar=2, cols={0: "blue", 1: "orange"}, shade=0.10, dim=[(1, 0)])
    return row(left, right, gap=44, captions=[w["normal"] + ": $A^\\top A\\,w = A^\\top b$", w["triangular"] + ": $R\\,w = Q^\\top b$"])


def frame_paper(p, lang="en"):
    """The plane of the patterns laid on the page, ruled along q1 and q2: a1 and a2 end where the
    columns of R say, the fitted patch at Q^T b, and the walk w1 a1 + w2 a2 ends there too."""
    g = _two(p)
    A1, A2, C = (float(g["r11"]), 0.0), (float(g["r12"]), float(g["r22"])), _fl(g["c"])
    w1, w2 = g["w"]
    corner = (float(w1) * A1[0], 0.0)
    x, y, s = fit([(0, 0), A1, A2, C, corner, (A1[0] + 2, 0)], room=400, high=40, low=8, margin=1, clear=28)
    short = math.ceil((0.4 * (x[1] - x[0]) - (y[1] - y[0])) / 2)   # a flat frame: give it height, for the labels
    if short > 0:
        y = (y[0] - short, y[1] + short)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes(names=("q_1", "q_2"))
    f.numbers(step)
    f.vector(C, "green", width=3)
    f.vector(A1, "blue", width=2.4).vector(A2, "orange", width=2.4)
    f.arrow((0, 0), corner, "blue", width=1.3, dashed=True)
    f.arrow(corner, C, "orange", width=1.3, dashed=True)
    avoid = [((0, 0), A1), ((0, 0), A2), ((0, 0), C), ((0, 0), corner), (corner, C)]
    mid1, mid2 = (corner[0] / 2, 0.0), ((corner[0] + C[0]) / 2, C[1] / 2)
    run1, run2 = _run(w1, "a_1"), _run(w2, "a_2")
    _names(f, [(C, "p", "green"), (A1, "a_1", "blue"), (A2, "a_2", "orange")], avoid)
    f.label(mid1, run1, "blue", upright=False, **f.place(mid1, run1, avoid, dist=11))
    f.label(mid2, run2, "orange", upright=False, **f.place(mid2, run2, avoid, dist=11))
    return f


# ---- checkpoint 4: leverage

def _image(points, room=340, clear=30, high=34, low=16):
    """A piece of the image around points, y down, with grid and numbers."""
    x, y, s = fit(list(points), room=room, high=high, low=low, clear=clear)
    f = Plane((max(x[0], 0), x[1]), (max(y[0], 0), y[1]), y_down=True, scale=s, pad=24)  # an image starts at 0
    f.grid()
    f.numbers(tick_step(s))
    return f


def far_given(p, lang="en"):
    """The four edge points with their numbers and coordinates. No line: it is not asked, and not needed."""
    line = p["line"]
    pts = [(x, y) for x, y in zip(line["xs"], line["ys"])]
    f = _image(pts, clear=44)
    for q in pts:
        f.point(q, r=4.5)
    for k, q in enumerate(pts):
        text = f"{k + 1}: {_pair(q)}"
        f.label(q, text, "ink", upright=True, **f.place(q, text, pts, dist=12))
    return f


def _slip(xs, ys, far, delta, room=360, high=46):
    """Points, the far one before (a ring) and after its slip (a dot), the fitted line before (gray)
    and after (green), and how far the line moves at each column."""
    before = _fitted(xs, ys)
    moved = [y + (delta if i == far else 0) for i, y in enumerate(ys)]
    after = _fitted(xs, moved)
    h = _hat(xs)
    moves = [delta * h["P"][i][far] for i in range(len(xs))]
    on0 = [(x, float(before[0] * x + before[1])) for x in xs]
    on1 = [(x, float(after[0] * x + after[1])) for x in xs]
    pts, new = list(zip(xs, ys)), (xs[far], ys[far] + delta)
    f = _image(pts + on0 + on1 + [new], room=room, clear=34, high=high, low=18)
    ends0 = f.visible((0, float(before[1])), (1, float(before[0] + before[1])))
    ends1 = f.visible((0, float(after[1])), (1, float(after[0] + after[1])))
    f.line(*ends0, "gray", width=1.8)
    f.line(*ends1, "green", width=2.2)
    f.segment(pts[far], new, "light", width=1.4, dashed=True)
    for i, q in enumerate(pts):
        f.point(q, r=4.5, hollow=(i == far))
    f.point(new, r=4.5)
    drawn = [ends0, ends1, (pts[far], new)] + pts + [new] + list(zip(on0, on1))
    for a, b in zip(on0, on1):   # how far the line moves at each column: from the gray line to the green one
        f.segment(a, b, "green", width=4)
    for a, b, m in zip(on0, on1, moves):
        text, at = _num(m, sign=True), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        f.label(at, text, "green", upright=True, **f.place(at, text, drawn, dist=11))
    return f


def lever_example(p, lang="en"):
    """The example of the brief: three points, the third slips 2 pixels down."""
    return _slip(LEVER["xs"], LEVER["ys"], LEVER["far"], LEVER["delta"], room=300, high=44)


def two_lines(p, lang="en"):
    """The variant's points, the slip of the far one, and the fitted line before and after."""
    line = p["line"]
    return _slip(line["xs"], line["ys"], line["far"], line["delta"])


def hat_cells(p, lang="en"):
    """The 4x4 projection matrix of the line fit: the leverages on its diagonal, the far point's column boxed."""
    line = p["line"]
    P, far = _hat(line["xs"])["P"], line["far"]
    heads = [str(k + 1) for k in range(4)]
    return matrix(P, cell=(64, 46), fills={(i, i): "blue" for i in range(4)}, strong=[(i, i) for i in range(4)],
                  outline=((0, far), (3, far)), heads=heads, names=heads, label="P =")


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _show_one(p):
    g = _one(p)
    a, b, aa = g["a"], g["b"], g["aa"]
    outer = [[x * y for y in a] for x in a]
    P = [[Fraction(v, aa) for v in r] for r in outer]
    mean = Fraction(sum(b), 3)
    mean_left = [y - mean for y in b]
    return {
        "aa": _tex(aa), "aa_work": _squares(a), "ab": _tex(g["ab"]), "ab_work": _products(a, b),
        "g_work": _ratio(int(g["ab"]), int(aa)), "along_name": _scaled(g["g"], "a"),
        "outer": outer, "P": _texs(P), "reduces": any(v.denominator != aa for r in P for v in r),
        "along": _texs(g["along"]), "left": _texs(g["left"]), "check": _products(a, g["left"]),
        "remover": [[(int(aa) if i == j else 0) - outer[i][j] for j in range(3)] for i in range(3)],
        "mean": _tex(mean), "mean_left": _texs(mean_left), "mean_check": _products(a, mean_left),
        "mean_dot": _tex(_dot(a, mean_left)),
    }


def _show_two(p):
    g = _two(p)
    A, b, a1, a2 = g["A"], g["b"], g["a1"], g["a2"]
    N = [[int(_dot(u, v)) for v in (a1, a2)] for u in (a1, a2)]
    det = N[0][0] * N[1][1] - N[0][1] * N[1][0]
    adj = [[N[1][1], -N[0][1]], [-N[1][0], N[0][0]]]
    half = [[sum(A[i][k] * adj[k][j] for k in range(2)) for j in range(2)] for i in range(3)]
    raw = [[sum(half[i][k] * A[j][k] for k in range(2)) for j in range(3)] for i in range(3)]
    P_den, P_num = _whole([[Fraction(v, det) for v in r] for r in raw])
    n = g["n"]
    nn = int(_dot(n, n))
    share = _dot(n, b) / nn
    separate = _add(_mul(_dot(a1, b) / _dot(a1, a1), a1), _mul(_dot(a2, b) / _dot(a2, a2), a2))
    k2 = {
        "N": N, "det": det, "adj": adj, "raw": raw, "P_den": P_den, "P_num": P_num,
        "p": _texs(g["p"]), "e": _texs(g["e"]), "check1": _products(a1, g["e"]), "check2": _products(a2, g["e"]),
        "cross": g["cross"], "cross_factor": g["factor"], "cross_scale": "-" if g["factor"] == -1 else f"{g['factor']}\\,", "n": n, "nn": nn, "n_outer": [[x * y for y in n] for x in n],
        "share": _scaled(share, "n"), "separate": _texs(separate), "a1a2": N[0][1],
    }
    q1, q2, r11, r12, r22, c, w = g["q1"], g["q2"], g["r11"], g["r12"], g["r22"], g["c"], g["w"]
    den = math.lcm(*(v.denominator for v in q1 + q2))
    k3 = {
        "sq1": _squares(a1), "n1": _tex(_dot(a1, a1)), "r11": _tex(r11), "q1": _texs(q1),
        "dots": _products(q1, a2), "r12": _tex(r12), "less": _scaled(-r12, "q_1", lead=False), "u2": _texs(g["u2"]),
        "sq2": _squares(g["u2"]), "n2": _tex(_dot(g["u2"], g["u2"])), "r22": _tex(r22), "q2": _texs(q2),
        "Q": [[_tex(q1[i]), _tex(q2[i])] for i in range(3)], "R": [[_tex(r11), _tex(r12)], [0, _tex(r22)]],
        "c": _texs(c), "w": _texs(w), "w1": _tex(w[0]), "w2": _tex(w[1]),
        "row2": f"{_scaled(r22, 'w_2')} = {_tex(c[1])}",
        "row1": f"{_scaled(r11, 'w_1')} {'-' if r12 < 0 else '+'} {_tex(abs(r12))} \\cdot {_bracket(w[1])} = {_tex(c[0])}",
        "mix": f"{_scaled(w[0], 'a_1')} {_scaled(w[1], 'a_2', lead=False)}",
        "den2": den * den,
        "outer1": [[int(x * y * den * den) for y in q1] for x in q1],
        "outer2": [[int(x * y * den * den) for y in q2] for x in q2],
        "bb": _tex(_dot(b, b)), "cc": _tex(_dot(c, c)), "ee": _tex(_dot(g["e"], g["e"])), "ee_work": _squares(g["e"]),
    }
    return k2, k3


def _show_line(p, w):
    line = p["line"]
    xs, ys, far, delta = line["xs"], line["ys"], line["far"], line["delta"]
    h = _hat(xs)
    c, S, P = h["c"], h["S"], h["P"]
    lev = [P[i][i] for i in range(4)]
    column = [P[i][far] for i in range(4)]
    move = [delta * v for v in column]
    pairs = [f"$({x}, {y})$" for x, y in zip(xs, ys)]
    xx = _dot(xs, xs)
    uncentred = Fraction(1, 4) + xs[far] * xs[far] / xx
    pivot = h["mean"] - S / (4 * c[far])
    return {
        "far_no": far + 1, "xf": xs[far], "yf": ys[far], "yf_new": ys[far] + delta, "slip": delta,
        "slip_words": w["down" if delta > 0 else "up"].format(abs(delta)),
        "points": ", ".join(pairs[:-1]) + f" {w['and']} " + pairs[-1],
        "mean": _tex(h["mean"]), "c": _texs(c), "S_work": _squares(c), "S": _tex(S),
        "rows": [{"no": i + 1, "x": xs[i], "share": _over(c[i] * c[i], S), "lev": _tex(lev[i])}
                 for i in range(4)],
        "delta_factor": f"{delta}\\,", "column": _texs(column), "move": _texs(move),
        "sum_work": " + ".join(str(_tex(v)) for v in lev), "lev_far": _tex(lev[far]), "move_far": _tex(move[far]),
        "hidden": _tex(delta - move[far]),
        "pivot": str(_tex(pivot)) + ("" if pivot.denominator == 1 else rf" \approx {float(pivot):.1f}"),
        "uncentred": _tex(uncentred), "uncentred_above": uncentred > 1,
    }


def show(p, lang="en"):
    k2, k3 = _show_two(p)
    return {"k1": _show_one(p), "k2": k2, "k3": k3, "k4": _show_line(p, WORDS[lang])}
