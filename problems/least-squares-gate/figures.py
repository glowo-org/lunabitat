"""Figures of least-squares-gate (D-020), and the numbers its pages show (`show`).

Two kinds of picture.

The plane of flows: u to the right and v down, as in the image, so an arrow from the origin points
the way the window moves. A pixel is the line of the flows it accepts, drawn in ink with the number
of its pixel. The pictures of one frame share one frame of the plane, so the learner can lay the
picture of an after page on that of its brief; only the picture of the weight has a closer frame,
because its three marks lie close together.

Space: one axis for each pixel. A column of A, a right-hand side b and a leftover are arrows there,
and the fits that a flow can give fill the plane of the two columns.

One colour for one role on every page: blue and orange are the two columns of A (the I_x and the
I_y of the three pixels); ink is a measurement (a line of a pixel, a right-hand side b); green is
what a fit gives (a flow, the fitted part of b); purple is a leftover; teal is the prior; gray is a
guide. A ring is where a path starts (weight 1, damping 0). Briefs draw the givens only: the window,
the lines of a frame, the columns, b and the prior. Flows, fitted parts and leftovers are drawn on
after pages.

The window of the overview is no variant's: its first column (3, 1, -2) has no whole length, and a
variant's first column has the length 3, 7 or 9.
"""
import math
from fractions import Fraction

from draw import Plane, Space, canvas, fit, grey, matrix, row

OVERVIEW_G, OVERVIEW_B = [[3, 1], [1, 2], [-2, 2]], [4, 3, 2]   # the window of the overview, and its b
BESIDE = 13                                              # the number of a line stands so many pixels beside it
BEND = 0.05                                              # a path is called bent when it leaves its chord by more than this part of the chord
TILTED = math.radians(15)                                # in space, the axes 1 and 2 are drawn at least this far from the vertical axis 3
LOOSE_DEN = 40                                           # a flow that is only shown is written exactly up to this denominator
# the words drawn inside figures and written into sentences, by page language (D-021)
WORDS = {
    "en": {"pixel": "pixel {}", "window": "the window", "flows": "the plane of flows",
           "counts": {2: "twice", 3: "three times", 4: "four times"}, "about": "about {}",
           "more": {1: "once more", 2: "twice more", 3: "three more times"},
           "normal": "the normal equations", "triangular": "the triangular system"},
    "vi": {"pixel": "điểm ảnh {}", "window": "cửa sổ", "flows": "mặt phẳng luồng",
           "counts": {2: "hai lần", 3: "ba lần", 4: "bốn lần"}, "about": "khoảng {}",
           "more": {1: "một lần nữa", 2: "hai lần nữa", 3: "ba lần nữa"},
           "normal": "hệ phương trình chuẩn", "triangular": "hệ tam giác"},
}


# ---- numbers, in fractions

def _dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _system(g, b, weights=(1, 1, 1), lam=0, prior=(0, 0)):
    """The two sides of (A^T W A + lam I) f = A^T W b + lam prior."""
    N = [[sum(w * r[i] * r[j] for w, r in zip(weights, g)) + (lam if i == j else 0) for j in range(2)] for i in range(2)]
    r = [sum(w * row_[i] * y for w, row_, y in zip(weights, g, b)) + lam * prior[i] for i in range(2)]
    return N, r


def _solve(N, r):
    det = N[0][0] * N[1][1] - N[0][1] * N[1][0]
    return [Fraction(N[1][1] * r[0] - N[0][1] * r[1], det), Fraction(N[0][0] * r[1] - N[1][0] * r[0], det)]


def _left(g, b, f):
    return [y - (r[0] * f[0] + r[1] * f[1]) for r, y in zip(g, b)]


def _window(p):
    """The window: its columns, the factors of A = Q R, and the normal of the plane of the columns."""
    g = p["g"]
    a1, a2 = [r[0] for r in g], [r[1] for r in g]
    d = math.isqrt(sum(x * x for x in a1))
    r12 = sum(x * y for x, y in zip(a1, a2)) // d
    r22 = math.isqrt(sum(y * y for y in a2) - r12 * r12)
    q1 = [Fraction(x, d) for x in a1]
    q2 = [(Fraction(y) - r12 * x) / r22 for x, y in zip(q1, a2)]
    cross = _cross(a1, a2)
    n = [x // r22 for x in cross]                        # the cross product is r22 times a normal of length d
    return {"g": g, "a1": a1, "a2": a2, "d": d, "r12": r12, "r22": r22, "q1": q1, "q2": q2, "cross": cross, "n": n}


def _frame(p, key):
    """One frame: its right-hand side, its least-squares flow, and what that flow leaves."""
    win = _window(p)
    g, b = win["g"], [-t for t in p[key]]
    N, r = _system(g, b)
    flow = _solve(N, r)
    e = _left(g, b, flow)
    c = [_dot(win["q1"], b), _dot(win["q2"], b)]
    return {"it": p[key], "b": b, "N": N, "r": r, "flow": flow, "e": e, "fit": [y - x for x, y in zip(e, b)], "c": c}


def _later(p):
    """Frame 4: its plain, its weighted and its damped flow."""
    f = _frame(p, "later")
    g, b = p["g"], f["b"]
    weights = [p["w"] if i == p["heavy"] else 1 for i in range(3)]
    Nw, rw = _system(g, b, weights)
    Nd, rd = _system(g, b, lam=p["lam"], prior=p["prior"])
    return {**f, "weights": weights, "Nw": Nw, "rw": rw, "Nd": Nd, "rd": rd,
            "weighted": _solve(Nw, rw), "damped": _solve(Nd, rd), "prior": p["prior"]}


def _limit(g, b, heavy):
    """Where the weighted flow goes as the weight grows without end: the point of the heavy line
    that the other two pixels like best."""
    gh, bh = g[heavy], b[heavy]
    qh = gh[0] * gh[0] + gh[1] * gh[1]
    start = [Fraction(bh * gh[0], qh), Fraction(bh * gh[1], qh)]
    d = [-gh[1], gh[0]]
    top = sum((b[i] - _dot(g[i], start)) * _dot(g[i], d) for i in range(3) if i != heavy)
    t = top / sum(_dot(g[i], d) ** 2 for i in range(3) if i != heavy)
    return [start[0] + t * d[0], start[1] + t * d[1]]


def _corners(g, b):
    """The three points where two of the three lines cross."""
    return [_solve([g[i], g[j]], [b[i], b[j]]) for i, j in ((0, 1), (0, 2), (1, 2))]


# ---- how a number is written: in a formula (LaTeX) and in a sentence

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
    return f"({_tex(v)})" if v < 0 else str(_tex(v))


def _pair(f) -> str:
    """A flow in a sentence: `\\left(\\tfrac{3}{2},\\ -1\\right)`."""
    return r"\left(" + r",\ ".join(str(_tex(x)) for x in f) + r"\right)"


def _loose(f, w) -> str:
    """A flow that is only shown, not asked, with its dollar signs: exact when its fractions are
    small, else `about $(0.34,\\ -0.94)$`."""
    if all(Fraction(x).denominator <= LOOSE_DEN for x in f):
        return f"${_pair(f)}$"
    return w["about"].format(r"$(" + r",\ ".join(f"{float(x):.2f}" for x in f) + ")$")


def _loose_number(v, w) -> str:
    """A number that is only shown, with its dollar signs: exact when its fraction is small, else `about $0.34$`."""
    if Fraction(v).denominator <= LOOSE_DEN:
        return f"${_tex(v)}$"
    return w["about"].format(f"${float(v):.2f}$")


def _products(u, v) -> str:
    """`2 \\cdot 3 + 3 \\cdot (-1)`: a sum of products."""
    return " + ".join(rf"{_bracket(x)} \cdot {_bracket(y)}" for x, y in zip(u, v))


def _squares(values) -> str:
    """`3^2 + (-2)^2 + \\left(\\tfrac{8}{3}\\right)^2`: a negative number or a fraction in brackets."""
    terms = []
    for x in values:
        x = Fraction(x)
        terms.append(f"{x}^2" if x.denominator == 1 and x >= 0 else rf"\left({_tex(x)}\right)^2")
    return " + ".join(terms)


def _equation(g, y, names=("u", "v")) -> str:
    """`2u - 3v = 5` from the gradient (2, -3) and the right-hand side 5."""
    out = ""
    for c, name in zip(g, names):
        if c == 0:
            continue
        size = "" if abs(c) == 1 else str(_tex(abs(c)))
        out += ((" - " if c < 0 else " + ") if out else ("-" if c < 0 else "")) + size + name
    return f"{out} = {_tex(y)}"


def _scaled(c, name: str) -> str:
    """`c name` in a formula: three halves of n, `-n`, `n`."""
    c = Fraction(c)
    if abs(c) == 1:
        return ("-" if c < 0 else "") + name
    return rf"{_tex(c)}\,{name}"


def _fl(q):
    return tuple(float(x) for x in q)


# ---- the window as three pixels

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


def _pixels(g, lang, heavy=None):
    """The window: three pixels in a row. Each is shaded the way its brightness grows, steeper for
    a longer gradient, with the arrow of its gradient on it and the two numbers under it."""
    w = WORDS[lang]
    cell, gap, top, bands = 100, 26, 30, 9
    longest = max(math.hypot(*r) for r in g)
    f = canvas(3 * cell + 2 * gap + 12, top + cell + 34)
    for k, (ix, iy) in enumerate(g):
        x0, y0 = 6 + k * (cell + gap), top
        cx, cy = x0 + cell / 2, y0 + cell / 2
        size = math.hypot(ix, iy)
        ux, uy = ix / size, iy / size
        square = [(x0, y0), (x0 + cell, y0), (x0 + cell, y0 + cell), (x0, y0 + cell)]
        reach = cell / 2 * (abs(ux) + abs(uy))                 # the corners lie this far along the gradient
        for j in range(bands):
            lo, hi = -reach + 2 * reach * j / bands, -reach + 2 * reach * (j + 1) / bands
            piece = _clipped(_clipped(square, ux, uy, ux * cx + uy * cy + hi), -ux, -uy, -(ux * cx + uy * cy + lo))
            if len(piece) >= 3:
                mid = (j + 0.5) / bands - 0.5                   # -0.5 at the dark end, 0.5 at the bright end
                f.polygon(piece, grey(0.62 + 0.72 * mid * size / longest), opacity=1, stroke=False)
        f.polygon(square, "ink" if k == heavy else "gray", opacity=0, width=2.6 if k == heavy else 1.2)
        length = max(20.0, 44 * size / longest)
        f.arrow((cx - ux * length / 2, cy - uy * length / 2), (cx + ux * length / 2, cy + uy * length / 2), "ink", width=2.4)
        f.note((cx, y0 - 13), w["pixel"].format(k + 1), "gray")
        f.label((cx, y0 + cell + 17), f"({ix}, {iy})", "ink")
    return f


# ---- the plane of flows

def _plane(points, lines=(), room=400, margin=0.5):
    """The plane of flows around the origin and the points, v down, with a grid, the axes u and v,
    and numbers. It is a little wider where one of the `lines` (a, b, c) would run through the name
    of an axis, by the same amount at every `room`."""
    x, y, _ = fit([(0, 0), *(_fl(q) for q in points)], room=room, margin=margin)

    def plane(more, room):
        (x0, x1), (y0, y1) = (x[0], x[1] + more[0]), (y[0], y[1] + more[1])
        return Plane((x0, x1), (y0, y1), y_down=True, scale=max(24, min(92, room / max(x1 - x0, y1 - y0))), pad=28)

    def names_free(more):
        f = plane(more, 400)
        pieces = [[f.px(q) for q in s] for l in lines if (s := f.visible_abc(l))]
        # the names are about 8 pixels wide; that of u ends, and that of v starts, at its place
        return all(_seg_distance((at[0] + aside, at[1]), *s) >= 10
                   for at, aside in zip(f._axis_names(), (-4, 4)) if at for s in pieces)

    sizes = [(a / 2, b / 2) for a in range(4) for b in range(4)]
    f = plane(next((m for m in sorted(sizes, key=sum) if names_free(m)), (0, 0)), room)
    f.grid(1)
    f.axes(names=("u", "v"))
    f.numbers(1)
    return f


def _seg_distance(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _lines(f, g, b, heavy=None, keep_off=(), light=False, clear=()):
    """The line of each pixel, in ink, and its number close beside it, where the other lines, the
    points of `keep_off` and the segments of `clear` are far: a number always stands nearest to its
    own line. The line of the heavy pixel is thick. Returns the pieces drawn, for `place(avoid=...)`."""
    segs = []
    for k, line in enumerate(_abc(g, b)):
        width = (3.6 if k == heavy else 1.8) * (0.7 if light else 1)
        f.line_abc(line, "gray" if light else "ink", width=width)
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
        f.label(seg[0], str(k + 1), "ink", offset=(x - x0, y - y0))
    return drawn


def _abc(g, b):
    """The lines of the pixels, each as (a, b, c) of a u + b v + c = 0."""
    return [(r[0], r[1], -y) for r, y in zip(g, b)]


def _frame_points(g, b, more=()):
    """What the pictures of one frame hold: the corners of the triangle of its lines and its marks."""
    return _corners(g, b) + list(more)


def _path(f, points, colour="green", width=1.6):
    pts = [_fl(q) for q in points]
    for a, b in zip(pts, pts[1:]):
        f.segment(a, b, colour, width=width)
    return list(zip(pts, pts[1:]))


def _steps(points, count=24):
    """A path as a few segments, for labels to keep clear of."""
    pts = points[::max(1, len(points) // count)] + points[-1:]
    return list(zip(pts, pts[1:]))


def _damped_path(p, k):
    """The flow of frame 4 as the damping runs from 0 without end, on steps that grow:
    lam t / (1 - t) is the variant's damping at t = 1/2. It ends at the prior."""
    return [_solve(*_system(p["g"], k["b"], lam=p["lam"] * Fraction(j, 160 - j), prior=k["prior"])) for j in range(160)] + [k["prior"]]


def _bend(points) -> float:
    """How far a path leaves the straight line from its start to its end, as a part of the length of that line."""
    pts = [_fl(q) for q in points]
    a, b = pts[0], pts[-1]
    return max(_seg_distance(q, a, b) for q in pts) / math.hypot(b[0] - a[0], b[1] - a[1])


def _feet(g, b, flow):
    """The foot of the flow on each line: the nearest point of the line."""
    out = []
    for r, y in zip(g, b):
        t = (y - _dot(r, flow)) / (r[0] * r[0] + r[1] * r[1])
        out.append([flow[0] + t * r[0], flow[1] + t * r[1]])
    return out


# ---- the overview

def overview(p, lang="en"):
    """An example window, and the lines of its three pixels in the plane of flows."""
    w = WORDS[lang]
    g, b = OVERVIEW_G, OVERVIEW_B
    left = _pixels(g, lang)
    right = _plane(_frame_points(g, b), _abc(g, b), room=300, margin=1)
    _lines(right, g, b)
    return row(left, right, gap=44, captions=[w["window"], w["flows"]])


# ---- checkpoint 1: the least-squares flow of frame 1

def first_frame(p, lang="en"):
    """The variant's window, and the three lines of frame 1 (givens)."""
    w = WORDS[lang]
    one = _frame(p, "first")
    left = _pixels(p["g"], lang)
    right = _plane(_frame_points(p["g"], one["b"], [one["flow"]]), _abc(p["g"], one["b"]), room=340)
    _lines(right, p["g"], one["b"])
    return row(left, right, gap=44, captions=[w["window"], w["flows"]])


def _fitted(p, key, room=400):
    """The lines of a frame, its least-squares flow as an arrow from the origin, and the distance
    from the flow to each line."""
    one = _frame(p, key)
    g, b, flow = p["g"], one["b"], one["flow"]
    f = _plane(_frame_points(g, b, [flow]), _abc(g, b), room=room)
    feet = _feet(g, b, flow)
    _lines(f, g, b, keep_off=[flow], light=True, clear=[((0, 0), flow)] + [(flow, foot) for foot in feet])
    for foot in feet:                                    # wider than the arrow, which may run along a bar
        f.segment(_fl(flow), _fl(foot), "purple", width=5.0)
    f.arrow((0, 0), _fl(flow), "green", width=1.4)
    f.point(_fl(flow), color="green", r=3.2)
    return f


def first_fit(p, lang="en"):
    """Checkpoint 1's after page: the flow among the three lines."""
    return _fitted(p, "first")


# ---- checkpoints 2 and 3: space, one axis for each pixel

def _unit(v):
    size = math.sqrt(sum(float(x) ** 2 for x in v))
    return tuple(float(x) / size for x in v)


def _piece_corners(u, v, points):
    """The corners of a piece of the plane of the orthonormal u, v around the origin, large enough
    for `points` of it."""
    us = [sum(a * b for a, b in zip(u, _fl(q))) for q in points] + [0.0]
    vs = [sum(a * b for a, b in zip(v, _fl(q))) for q in points] + [0.0]
    wide = 0.6 * max(max(us) - min(us), max(vs) - min(vs))    # a strip does not read as a plane

    def widened(low, high):
        low, high = low - 0.12 * (high - low) - 0.8, high + 0.12 * (high - low) + 0.8
        more = max(0.0, wide - (high - low)) / 2
        return low - more, high + more

    (lu, hu), (lv, hv) = widened(min(us), max(us)), widened(min(vs), max(vs))
    return [tuple(s * a + t * b for a, b in zip(u, v)) for s, t in ((hu, hv), (lu, hv), (lu, lv), (hu, lv))]


def _space(p, key, split: bool, room=440):
    """The two columns of A, a piece of their plane and the right-hand side of a frame; with
    `split`, the fitted part of b in the plane and the leftover, at a right angle to the plane."""
    win, one = _window(p), _frame(p, key)
    a1, a2, b, foot = _fl(win["a1"]), _fl(win["a2"]), _fl(one["b"]), _fl(one["fit"])
    u, v = _unit(win["q1"]), _unit(win["q2"])
    corners = _piece_corners(u, v, [a1, a2, foot])
    # one view for the brief and the after page of a frame: the arrows apart, the plane open, and
    # the leftover, which starts at the foot, not pointing at the reader
    def score(view):
        opens = view.opens[0]                       # 0: the plane from its edge; 1: from straight above
        if not 0.45 <= opens <= 0.85:
            return None
        for axis in ((1, 0, 0), (0, 1, 0)):
            across, up = view.page(axis)
            if math.atan2(abs(across), abs(up)) < TILTED:    # the axis would lie on axis 3
                return None
        return (min(min(view.seen), 0.7) / 0.7 + min(min(view.gaps), 0.4) / 0.4 + 1.5 * (1 - abs(opens - 0.6) / 0.25)
                + 0.5 * min(min(view.off_axes), 0.2) / 0.2)

    turn, tilt = Space.best_view([[a1, a2, b, foot], [_fl(one["e"])]], faces=[_fl(win["n"])], score=score,
                                 turns=range(-175, -4, 5), tilts=(12, 18, 24, 30, 36, 42))
    pts = [(0.0, 0.0, 0.0), a1, a2, b, foot, *corners]
    box = {k: (min(q[i] for q in pts) - 0.8, max(max(q[i] for q in pts) + 0.8, 2.0)) for i, k in enumerate("xyz")}
    probe = Space(**box, turn=turn, tilt=tilt, scale=1, pad=0)
    f = Space(**box, turn=turn, tilt=tilt, scale=min(40.0, room / max(probe.width, probe.height)), pad=26)
    size = max(hi - lo for lo, hi in box.values())
    f.floor(2 if size <= 16 else 5).axes(names=("1", "2", "3"))
    f.polygon(corners, "gray", opacity=0.12, stroke=False)
    for s, t in zip(corners, corners[1:] + corners[:1]):
        f.segment(s, t, "light", width=1)
    arrows = [((0, 0, 0), a1), ((0, 0, 0), a2), ((0, 0, 0), b)]
    names = [(a1, "a_1", "blue"), (a2, "a_2", "orange"), (b, "b", "ink")]
    f.vector(a1, "blue", width=2.2).vector(a2, "orange", width=2.2)
    if split:
        f.right_angle(foot, (0, 0, 0), b)
        f.vector(foot, "green", width=2.8)
        f.arrow(foot, b, "purple", width=2.6)
        mid = tuple((s + t) / 2 for s, t in zip(foot, b))
        arrows += [((0, 0, 0), foot), (foot, b)]
        names = [(b, "b", "ink"), (foot, "p", "green"), (mid, "e", "purple"), *names[:2]]
    else:
        for q in (a1, a2, b):                        # a dashed line from each tip to the floor shows its height
            if abs(q[2]) > 1e-9:
                f.drop(q, axes=False)
            f.point((q[0], q[1], 0), color="light", r=2.2)
    f.vector(b, "ink", width=2.4)
    for at, name, colour in names:
        f.label(at, name, colour, **f.place(at, name, arrows, axes=True))
    return f


def second_space(p, lang="en"):
    """Checkpoint 2's brief: the columns of A, their plane and the b of frame 2 (givens)."""
    return _space(p, "second", split=False)


def second_split(p, lang="en"):
    """Checkpoint 2's after page: b split into the part in the plane and the leftover."""
    return _space(p, "second", split=True)


# ---- checkpoint 3: frame 3 through Q and R

def third_frame(p, lang="en"):
    """Checkpoint 3's brief: the three lines of frame 3 (givens)."""
    one = _frame(p, "third")
    f = _plane(_frame_points(p["g"], one["b"], [one["flow"]]), _abc(p["g"], one["b"]))
    _lines(f, p["g"], one["b"])
    return f


def third_systems(p, lang="en"):
    """Checkpoint 3's after page: the normal equations of frame 3 beside the triangular system,
    whose 0 lets the solving start in the bottom row."""
    w = WORDS[lang]
    win, one = _window(p), _frame(p, "third")
    cell = (52, 40)
    left = matrix([[*one["N"][0], one["r"][0]], [*one["N"][1], one["r"][1]]], cell=cell, bar=2, heads=["u", "v", ""])
    right = matrix([[win["d"], win["r12"], one["c"][0]], [0, win["r22"], one["c"][1]]], cell=cell, bar=2, dim=[(1, 0)],
                   fills={(1, 0): "gray"}, heads=["u", "v", ""])
    return row(left, right, gap=56, captions=[w["normal"], w["triangular"]])


def third_split(p, lang="en"):
    """Checkpoint 3's after page: b, its fitted part and the leftover form a right triangle."""
    return _space(p, "third", split=True)


# ---- checkpoint 4: a weight, and damping towards the flow of the frame before

def _later_points(p):
    k = _later(p)
    return k, _frame_points(p["g"], k["b"], [k["flow"], k["weighted"], k["damped"], k["prior"], _limit(p["g"], k["b"], p["heavy"])])


def _prior_mark(f, prior, avoid):
    f.point(_fl(prior), color="teal", r=4.6)
    f.label(_fl(prior), "f_0", "teal", **f.place(_fl(prior), "f_0", avoid, dist=12))


def later_frame(p, lang="en"):
    """Checkpoint 4's brief: the three lines of the later frame, the line of the heavy pixel thick,
    and the prior as a point (givens)."""
    k, points = _later_points(p)
    f = _plane(points, _abc(p["g"], k["b"]))
    drawn = _lines(f, p["g"], k["b"], heavy=p["heavy"], keep_off=[k["prior"]])
    _prior_mark(f, k["prior"], drawn)
    return f


def later_weight(p, lang="en"):
    """Checkpoint 4's after page: the flow as the weight of the heavy pixel grows, from the ring
    (every weight 1) along the green path to the heavy line; the dot is the weight w."""
    k, points = _later_points(p)
    g, b, heavy = p["g"], k["b"], p["heavy"]

    def at(weight):
        return _solve(*_system(g, b, [weight if i == heavy else 1 for i in range(3)]))

    limit = _limit(g, b, heavy)
    # a frame of its own, without the prior: the three marks of this picture lie close together
    f = _plane(_frame_points(g, b, [k["flow"], k["weighted"], limit]), _abc(g, b))
    path = [at(Fraction(j, 8)) for j in range(8, 8 * 40 + 1)] + [at(60), at(120), at(400), limit]
    _lines(f, g, b, heavy=heavy, keep_off=[k["flow"], k["weighted"], limit], light=True, clear=_steps(path))
    _path(f, path)
    f.point(_fl(limit), color="gray", r=2.8, hollow=True)
    f.point(_fl(k["flow"]), color="green", r=4.2, hollow=True)
    f.point(_fl(k["weighted"]), color="green", r=4.6)
    return f


def later_damped(p, lang="en"):
    """Checkpoint 4's after page: the flow as the damping grows, from the ring (no damping) along
    the green path to the prior; the dot is the damping of the variant."""
    k, points = _later_points(p)
    g, b, prior = p["g"], k["b"], k["prior"]
    f = _plane(points, _abc(g, b))
    path = _damped_path(p, k)
    drawn = _lines(f, g, b, keep_off=[k["flow"], k["damped"], prior], light=True, clear=_steps(path))
    way = _path(f, path)
    f.point(_fl(k["flow"]), color="green", r=4.6, hollow=True)
    f.point(_fl(k["damped"]), color="green", r=5)
    _prior_mark(f, prior, drawn + way + [_fl(k["damped"]), _fl(k["flow"])])
    return f


# ---- the numbers of the pages

def show(p, lang="en"):
    """What the labels, the briefs and the after pages say in numbers: `win` for the window and `k1`
    to `k4`, one per checkpoint."""
    w = WORDS[lang]
    win = _window(p)
    g, a1, a2, d, r12, r22, n = win["g"], win["a1"], win["a2"], win["d"], win["r12"], win["r22"], win["n"]

    def frame(key):
        one = _frame(p, key)
        b = one["b"]
        return one, {
            "b": b, "it_list": ", ".join(str(t) for t in one["it"]),
            "pixels": [{"no": i + 1, "ix": g[i][0], "iy": g[i][1], "it": one["it"][i], "eq": _equation(g[i], b[i])} for i in range(3)],
        }

    one, k1 = frame("first")
    N0 = one["N"]
    k1.update({
        "N": one["N"], "r": one["r"], "flow": _texs(one["flow"]), "e": _texs(one["e"]),
        "sse": _tex(_dot(one["e"], one["e"])), "sse_work": _squares(one["e"]),
        "fit": _texs(one["fit"]), "check1": _products(a1, one["e"]), "check2": _products(a2, one["e"]),
    })

    two, k2 = frame("second")
    dd = d * d
    share = Fraction(_dot(n, two["b"]), dd)
    k2.update({
        "P_den": dd, "P_num": [[(dd if i == j else 0) - n[i] * n[j] for j in range(3)] for i in range(3)],
        "cross": win["cross"], "n": n, "r22": r22, "scaled": r22 != 1, "nn": dd, "n_outer": [[n[i] * n[j] for j in range(3)] for i in range(3)],
        "det": N0[0][0] * N0[1][1] - N0[0][1] * N0[1][0],
        "nb": _tex(_dot(n, two["b"])), "nb_work": _products(n, two["b"]), "share": _scaled(share, "n"),
        "share_work": rf"\frac{{{_tex(_dot(n, two['b']))}}}{{{dd}}}", "reduces": share.denominator != dd,
        "fit_pair": _pair(two["fit"]), "e": _texs(two["e"]),
        "first_share": _scaled(Fraction(_dot(n, one["b"]), dd), "n"),
    })

    three, k3 = frame("third")
    c, flow3, b3 = three["c"], three["flow"], three["b"]
    bb, cc = _dot(b3, b3), _dot(c, c)
    k3.update({
        "Q": [[_tex(win["q1"][i]), _tex(win["q2"][i])] for i in range(3)], "R": [[d, r12], [0, r22]],
        "c": _texs(c), "c1_work": _products(win["q1"], b3), "c2_work": _products(win["q2"], b3),
        "row2": f"{'' if r22 == 1 else r22}v = {_tex(c[1])}",
        "row1": rf"{d}u {'-' if r12 < 0 else '+'} {'' if abs(r12) == 1 else str(abs(r12)) + r' \cdot '}{_bracket(flow3[1])} = {_tex(c[0])}",
        "u": _tex(flow3[0]), "v": _tex(flow3[1]), "flow": _texs(flow3),
        "bb": _tex(bb), "bb_work": _squares(b3), "cc": _tex(cc), "cc_work": _squares(c), "left": _tex(bb - cc),
        "e_pair": _pair(three["e"]), "e_work": _squares(three["e"]),
    })

    later, k4 = frame("later")
    k = _later(p)
    heavy, weight, lam, prior = p["heavy"], p["w"], p["lam"], p["prior"]
    gh, bh = g[heavy], k["b"][heavy]
    more = weight - 1
    k4.update({
        "heavy_no": heavy + 1, "w": weight, "times": w["counts"][weight], "lam": lam, "prior_pair": _pair(prior),
        "N0": k["N"], "r0": k["r"], "plain": _loose(k["flow"], w),
        "Nw": k["Nw"], "rw": k["rw"], "flow_w": _texs(k["weighted"]),
        "more_words": w["more"][more], "heavy_g": gh, "heavy_b": bh,
        "extra": [[more * gh[i] * gh[j] for j in range(2)] for i in range(2)], "extra_r": [more * bh * gh[i] for i in range(2)],
        "more_g": ("" if more == 1 else rf"{more}\,") + r"g\,g^\top", "more_b": _scaled(bh, "g") if more == 1 else (rf"{more}\,g" if bh == 1 else rf"{more} \cdot {_bracket(bh)}\,g"),
        "left_plain": _loose_number(_left(g, k["b"], k["flow"])[heavy], w),
        "left_weighted": _tex(_left(g, k["b"], k["weighted"])[heavy]),
        "Nd": k["Nd"], "rd": k["rd"], "lam_prior": [lam * x for x in prior], "flow_d": _texs(k["damped"]),
        "bends": _bend(_damped_path(p, k)) > BEND,
        "root": rf"\sqrt{{{weight}}}" if math.isqrt(weight) ** 2 != weight else str(math.isqrt(weight)),
    })
    return {"win": {"A": g}, "k1": k1, "k2": k2, "k3": k3, "k4": k4}
