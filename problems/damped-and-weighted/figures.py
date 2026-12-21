"""Figures of damped-and-weighted (D-020), and the numbers its pages show (`show`).

Every picture but two is the plane of flows: u to the right and v down, as in the image, so an arrow
from the origin points the way the window moves. A pixel is the line of the flows it accepts.

One colour for one role on every page: blue, orange and teal are pixels 1, 2 and 3; green is a
flow that a fit gives (and the line of all least-squares flows of an edge window); purple is the
prior; red a mistake; gray a guide, and the made-up pixels of damping. A ring is where a path starts
(weight 1, damping 0). Briefs draw the givens only: the lines of the window and the prior. Flows are
drawn on after pages.

The fixed examples are no variant's numbers (variants.py says why): the pixel with the gradient
(5, 2), the window with the gradients (1, 0), (0, 1), (1, 1), and the edge window with the gradients
(1, 1) and (2, 2).
"""
import math
from fractions import Fraction

from draw import Plane, canvas, fit, matrix, row, tick_step

COLOURS = ("blue", "orange", "teal")
ONE_PIXEL = (5, 2, 10)                                   # the pixel of the first page: 5u + 2v = 10
EXAMPLE_G, EXAMPLE_B = [[1, 0], [0, 1], [1, 1]], [2, 1, 5]   # the window of the examples of checkpoints 1 and 3
EXAMPLE_HEAVY, EXAMPLE_W, EXAMPLE_LAM = 2, 2, 1          # its pixel 3 counted twice; its damping
EXAMPLE_FRAME = ((0, 4.5), (0, 3.5), 76)                 # its flows lie within half a pixel of one another: drawn large
EDGE_G, EDGE_B = [[1, 1], [2, 2]], [2, 6]                # the edge window of the examples of checkpoints 2 and 4
EDGE_LAM, EDGE_PRIOR = 2, (5, -1)                        # its damping, and its prior in checkpoint 4
NEAR = 20                                                # a label is clear of a neighbouring mark from this many pixels on
LOOSE_DEN = 40                                           # a flow of a slip is written exactly up to this denominator
# the words drawn inside figures and written into sentences, by page language (D-021)
WORDS = {
    "en": {"made up": "made up", "pixel": "pixel {}", "frame 1": "frame 1", "frame 2": "frame 2", "window": "the window",
           "written": "the three equations", "twice": "pixel 3 written twice", "equations": "equations", "weights": "weights",
           "counts": ("once", "twice", "three times", "four times"), "and": "and", "about": "about {}"},
    "vi": {"made up": "giả", "pixel": "điểm ảnh {}", "frame 1": "khung hình 1", "frame 2": "khung hình 2", "window": "cửa sổ",
           "written": "ba phương trình", "twice": "hàng 3 viết hai lần", "equations": "phương trình", "weights": "trọng số",
           "counts": ("một lần", "hai lần", "ba lần", "bốn lần"), "and": "và", "about": "khoảng {}"},
}


# ---- numbers, in fractions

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


def _dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def _corner(p):
    """The corner window and its three flows."""
    c = p["corner"]
    g, b = c["g"], [-t for t in c["it"]]
    weights = [c["w"] if i == c["heavy"] else 1 for i in range(3)]
    N0, r0 = _system(g, b)
    Nw, rw = _system(g, b, weights)
    Nd, _ = _system(g, b, lam=c["lam"])
    return {"g": g, "b": b, "it": c["it"], "heavy": c["heavy"], "w": c["w"], "lam": c["lam"], "weights": weights,
            "N0": N0, "r0": r0, "Nw": Nw, "rw": rw, "Nd": Nd,
            "plain": _solve(N0, r0), "weighted": _solve(Nw, rw), "damped": _solve(Nd, r0)}


def _edge(p):
    """The edge window: its direction n, the multiples k, and its flows."""
    e = p["edge"]
    g, b = e["g"], [-t for t in e["it"]]
    k = [math.gcd(abs(r[0]), abs(r[1])) for r in g]
    n = [g[0][0] // k[0], g[0][1] // k[0]]
    q, S, T = n[0] * n[0] + n[1] * n[1], sum(m * m for m in k), sum(m * y for m, y in zip(k, b))
    level = Fraction(T, S)
    N0, r0 = _system(g, b)
    prior = e["prior"]
    across = n[0] * prior[0] + n[1] * prior[1]
    return {"g": g, "b": b, "it": e["it"], "n": n, "k": k, "q": q, "S": S, "T": T, "level": level, "N0": N0, "r0": r0,
            "lam": e["lam"], "prior": prior, "lam_prior": e["lam_prior"],
            "normal": [level * x / q for x in n], "damped": _solve(*_system(g, b, lam=e["lam"])),
            "flow": _solve(*_system(g, b, lam=e["lam_prior"], prior=prior)),
            "foot": [prior[i] - (across - level) * n[i] / q for i in range(2)]}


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
    return f"({_tex(v)})" if v < 0 else str(_tex(v))


def _pair(f) -> str:
    """A flow in a sentence: `\\left(\\tfrac{3}{2},\\ -1\\right)`."""
    return r"\left(" + r",\ ".join(str(_tex(x)) for x in f) + r"\right)"


def _loose(f, w) -> str:
    """A flow that is only shown, not asked, with its dollar signs: exact when its fractions are
    small, else `about $(0.34,\\ -0.94)$`."""
    if all(Fraction(x).denominator <= LOOSE_DEN for x in f):
        return f"${_pair(f)}$"
    return w["about"].format(r"$(" + r",\ ".join(_decimal(x) for x in f) + ")$")


def _products(u, v, weights=None) -> str:
    """`2 \\cdot 3 + 3 \\cdot (-1) \\cdot 4`: a sum of products, a weight other than 1 written in front."""
    terms = []
    for i, (x, y) in enumerate(zip(u, v)):
        head = rf"{weights[i]} \cdot " if weights and weights[i] != 1 else ""
        terms.append(rf"{head}{_bracket(x)} \cdot {_bracket(y)}")
    return " + ".join(terms)


def _squares(values, weights=None) -> str:
    terms = []
    for i, x in enumerate(values):
        head = rf"{weights[i]} \cdot " if weights and weights[i] != 1 else ""
        x = Fraction(x)
        terms.append(head + (f"{x}^2" if x.denominator == 1 and x >= 0 else rf"\left({_tex(x)}\right)^2"))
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


def _decimal(v, places=2) -> str:
    """Rounded as on paper: a last 5 goes away from 0 (Python would write 19.125 as 19.12)."""
    size = math.floor(abs(Fraction(v)) * 10 ** places + Fraction(1, 2))
    return f"{'-' if v < 0 and size else ''}{size // 10 ** places}.{size % 10 ** places:0{places}d}"


def _length(f) -> str:
    return _decimal(math.hypot(float(f[0]), float(f[1])))


def _fl(f):
    return (float(f[0]), float(f[1]))


# ---- the plane of flows

def _flows(points, room=380, high=44, low=18, margin=1, clear=26):
    """The plane of flows around the points, v down, with a grid, the axes u and v, and numbers."""
    x, y, s = fit([(0, 0), *(_fl(q) for q in points)], room=room, high=high, low=low, margin=margin, clear=clear)
    f = Plane(x, y, y_down=True, scale=s, pad=26)
    step = tick_step(s)
    f.grid(step)
    f.axes(names=("u", "v"))
    f.numbers(step)
    return f


def _abc(g, y):
    """The line g.f = y as (a, b, c) with a u + b v + c = 0."""
    return (g[0], g[1], -y)


def _seg_distance(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _lines(f, g, b, widths=None, names=True, keep_off=(), light=False):
    """The line of each pixel in its colour, and its number where the line is far from the others.
    Returns the pieces drawn, for `place(avoid=...)`."""
    segs = []
    for k, (r, y) in enumerate(zip(g, b)):
        f.line_abc(_abc(r, y), COLOURS[k], width=(widths or [2.0] * len(g))[k] * (0.6 if light else 1))
        segs.append(f.visible_abc(_abc(r, y)))
    drawn = [s for s in segs if s]
    avoid = drawn + list(keep_off)
    if not names:
        return drawn
    axes = [((f.x0, 0), (f.x1, 0)), ((0, f.y0), (0, f.y1))]      # a number does not sit on an axis either
    for k, seg in enumerate(segs):
        if not seg:
            continue
        best = None
        for t in (0.1, 0.9, 0.25, 0.75, 0.5):
            at = tuple(seg[0][i] + t * (seg[1][i] - seg[0][i]) for i in range(2))
            px = f.px(at)
            far = min([_seg_distance(px, f.px(s[0]), f.px(s[1])) for j, s in enumerate(segs + axes) if s and j != k]
                      + [math.hypot(px[0] - f.px(q)[0], px[1] - f.px(q)[1]) for q in keep_off if not isinstance(q[0], (list, tuple))]
                      + [70.0])
            if best is None or far > best[0] + 4:
                best = (far, at)
        f.label(best[1], str(k + 1), COLOURS[k], **f.place(best[1], str(k + 1), avoid, dist=11))
    return avoid


def _shown(text: str) -> str:
    """A label as long as it is drawn, to measure it: `\\lambda` is one letter wide."""
    for name in ("\\lambda", "\\infty", "\\to"):
        text = text.replace(name, "x")
    return text.replace("_", "")


def _marks(f, marks, avoid, faint=(), dist=10, clear=()):
    """The labels of marked points that may lie within a few pixels of one another, each (point,
    text, colour), the most important first. `Plane.place` takes the first spot that is 10 px clear,
    which between two close points can be nearer to the neighbour than to the label's own point.
    Here a label is always nearer to its own point than to another marked point, and goes where
    it is clear of the other marked points (NEAR pixels are enough), then of what is drawn strongly
    (`avoid`: paths, arrows, the line of a heavy pixel; no such line runs through a label, or between
    it and its point, when there is another place) and of the axes, then of thin lines (`faint`: the lines of the pixels, which
    a label may cross when there is no free place), and of the labels before it and the frame.
    `clear` are marked points without a label (the red dot of a slip): no label covers them."""
    points = [f.px(m[0]) for m in marks]
    bare = [f.px(q) for q in clear]

    def dotted(things):
        dots = []
        for thing in things:
            if not thing:
                continue
            if not isinstance(thing[0], (list, tuple)):       # a point
                dots.append(f.px(thing))
                continue
            (x0, y0), (x1, y1) = f.px(thing[0]), f.px(thing[1])
            n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 4))
            dots += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n + 1)]
        return dots

    drawn = dotted(avoid)
    axes = dotted([((f.x0, 0), (f.x1, 0))] * (f.y0 <= 0 <= f.y1) + [((0, f.y0), (0, f.y1))] * (f.x0 <= 0 <= f.x1))
    thin = dotted(faint)
    for at, name in (((f.x1, 0), (-9, -12)), ((0, f.y1), (15, -6))):      # where `axes` writes u and v
        if f.x0 <= at[0] <= f.x1 and f.y0 <= at[1] <= f.y1:
            axes.append((f.px(at)[0] + name[0], f.px(at)[1] + name[1]))
    taken = []

    def gap(box, x, y):
        return math.hypot(max(x - box[2], box[0] - x, 0), max(y - box[3], box[1] - y, 0))

    def apart(box, other):
        return math.hypot(max(other[0] - box[2], box[0] - other[2], 0), max(other[1] - box[3], box[1] - other[3], 0))

    def behind(X, Y, cx, cy):
        """Whether a strong line runs between a point and the middle of its label."""
        n = max(1, int(math.hypot(cx - X, cy - Y) / 2))
        way = [(X + (cx - X) * k / n, Y + (cy - Y) * k / n) for k in range(n + 1) if math.hypot(cx - X, cy - Y) * k / n > 9]
        return any(math.hypot(x - a, y - b) < 2.5 for x, y in way for a, b in drawn)

    for (at, text, colour), (X, Y) in zip(marks, points):
        w, h = max(12.0, 7.4 * len(_shown(text))), 15.0
        best = None
        for d in (dist, dist + 6, dist + 12, dist + 18, dist + 26):
            for k in range(16):
                dx, dy = math.cos(k * math.pi / 8), math.sin(k * math.pi / 8)
                cx, cy = X + dx * (d + w / 2), Y + dy * (d + h / 2)
                box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
                if box[0] < f.pad + 2 or box[1] < 3 or box[2] > f.width - 3 or box[3] > f.height - f.pad - 2:
                    continue
                others = min([gap(box, *q) for q in points + bare if q != (X, Y)] + [NEAR])
                # taken for the label of another point: about as near to that one, unless it sits right
                # beside its own point and its middle is clearly nearer to that; or far from every point
                own = gap(box, X, Y)
                mistaken = own + 3 > NEAR or any(
                    gap(box, x, y) < own + 3 and (d > dist or math.hypot(cx - x, cy - y) < 1.2 * math.hypot(cx - X, cy - Y))
                    for x, y in points + bare if (x, y) != (X, Y))
                across = min([gap(box, *q) for q in drawn] + [8.0])
                lines = min([gap(box, *q) for q in axes] + [across])
                thins = min([gap(box, *q) for q in thin] + [6.0])
                labels = min([apart(box, t) for t in taken] + [8.0])
                score = (others + 3 * lines + thins + 4 * labels - 0.25 * (d - dist)
                         - (90 if mistaken else 0) - (200 if labels < 2 else 0)
                         - (40 if across < 1.5 else 0) - (40 if behind(X, Y, cx, cy) else 0))
                if best is None or score > best[0] + 1e-9:
                    best = (score, box, (cx - X, cy - Y))
        taken.append(best[1])
        f.label(at, text, colour, offset=best[2], anchor="middle")


def _path(f, points, colour="green", width=1.6):
    pts = [_fl(q) for q in points]
    for a, b in zip(pts, pts[1:]):
        f.segment(a, b, colour, width=width)


# ---- the overview

def aperture(p, lang="en"):
    """An edge behind a small window, in two frames, and three motions that give the same view."""
    w = WORDS[lang]
    f = Plane(x=(-1, 9), y=(-1, 7), y_down=True, scale=36, pad=10)
    box = [(1, 0), (7, 0), (7, 6), (1, 6)]
    d = (2 / math.sqrt(13), -3 / math.sqrt(13))          # along the edge
    n = (3 / math.sqrt(13), 2 / math.sqrt(13))           # across it
    step = 1.3
    a0 = (2.2, 6.0)                                      # where the first edge leaves the window at the bottom

    def cut(base):
        """The piece of the edge through `base` inside the window."""
        ts = sorted([(1 - base[0]) / d[0], (7 - base[0]) / d[0], (0 - base[1]) / d[1], (6 - base[1]) / d[1]])
        return [(base[0] + t * d[0], base[1] + t * d[1]) for t in ts[1:3]]

    first = cut(a0)
    second = cut((a0[0] + step * n[0], a0[1] + step * n[1]))
    # the dark side of the edge in frame 1, inside the window
    f.polygon([first[0], first[1], (7, 0), (7, 6)], "gray", opacity=0.16, stroke=False)
    f.polygon(box, "ink", opacity=0, width=2)
    f.segment(first[0], first[1], "ink", width=2.6)
    f.segment(second[0], second[1], "ink", width=2.0, dashed=True)
    start = (a0[0] + 3.3 * d[0], a0[1] + 3.3 * d[1])
    across = (start[0] + step * n[0], start[1] + step * n[1])
    for slide, colour in ((1.7, "gray"), (-1.9, "gray"), (0, "green")):
        f.arrow(start, (across[0] + slide * d[0], across[1] + slide * d[1]), colour, width=2.4 if colour == "green" else 1.8)
    f.point(start, r=3.4)
    f.note((1, 0), w["window"], offset=(4, -9), anchor="start")
    f.note(first[1], w["frame 1"], "ink", offset=(-8, -9), anchor="end")
    f.note(second[1], w["frame 2"], "ink", offset=(10, 14), anchor="start")
    return f


# ---- checkpoint 1: weights

def one_line(p, lang="en"):
    """One pixel: the line 5u + 2v = 10 of the flows it accepts, three of them as arrows."""
    a, b, c = ONE_PIXEL
    f = Plane(x=(-1, 4), y=(-1, 6), y_down=True, scale=40, pad=26)
    f.grid().axes(names=("u", "v"))
    f.numbers(1)
    f.line_abc((a, b, -c), "blue", width=2.2)
    for tip in ((2, 0), (1, 2.5), (0, 5)):
        f.arrow((0, 0), tip, "green", width=2.0)
    f.label((1.6, 1), f"{a}u + {b}v = {c}", "blue", offset=(12, 4), anchor="start")
    return f


def _weighted_lines(g, b, heavy, extra=(), names=True, light=False, frame=None):
    """The plane with the three lines of a window, the line of the heavy pixel drawn thick. `frame`
    (x, y, scale) is a frame of its own, for an example whose flows lie close together."""
    corners = [_solve([g[i], g[j]], [b[i], b[j]]) for i, j in ((0, 1), (0, 2), (1, 2))]
    if frame:
        f = Plane(frame[0], frame[1], y_down=True, scale=frame[2], pad=26)
        f.grid().axes(names=("u", "v"))
        f.numbers(1)
    else:
        f = _flows(corners + list(extra))
    widths = [3.8 if i == heavy else 1.9 for i in range(3)]
    avoid = _lines(f, g, b, widths, names=names, keep_off=[_fl(q) for q in extra] + [(0, 0)], light=light)
    return f, avoid


def corner_heavy(p, lang="en"):
    """Checkpoint 1's brief: the three lines of the corner window; the pixel at the centre is thick."""
    c = _corner(p)
    f, _ = _weighted_lines(c["g"], c["b"], c["heavy"], extra=_corner_extra(c))
    return f


def _corner_extra(c):
    """What the after pages draw in the plane of the corner window: every picture of the window
    has the same frame, so the learner can lay one on the other."""
    plain = c["plain"]
    return [plain, c["weighted"], c["damped"], [x / (1 + c["lam"]) for x in plain], _limit(c["g"], c["b"], c["heavy"])]


def corner_lines(p, lang="en"):
    """Checkpoint 3's brief: the same three lines, every pixel counting once."""
    c = _corner(p)
    f, _ = _weighted_lines(c["g"], c["b"], None, extra=_corner_extra(c))
    return f


def twice_cells(p, lang="en"):
    """The example window as a system, and the same with the row of pixel 3 written twice."""
    w = WORDS[lang]
    rows = [[*r, y] for r, y in zip(EXAMPLE_G, EXAMPLE_B)]
    cell = (44, 38)
    left = matrix(rows, cell=cell, bar=2, rows={2: "teal"}, heads=["I_x", "I_y", "b"])
    right = matrix(rows + [rows[2]], cell=cell, bar=2, rows={2: "teal", 3: "teal"}, heads=["I_x", "I_y", "b"])
    return row(left, right, gap=56, between="→", captions=[w["written"], w["twice"]])


def _pull(g, b, heavy, w, frame_extra, lang, frame=None):
    """The flow as the weight of one pixel grows: from the ring (every weight 1) along the green
    path towards the heavy line; the dot is the weight w."""
    def at(weight):
        return _solve(*_system(g, b, [weight if i == heavy else 1 for i in range(3)]))

    plain, weighted, limit = at(1), at(w), _limit(g, b, heavy)
    f, _ = _weighted_lines(g, b, heavy, extra=frame_extra, names=False, light=True, frame=frame)
    pieces = [f.visible_abc(_abc(r, y)) for r, y in zip(g, b)]       # the thick line is kept clear of labels, the thin ones may be crossed
    path = [at(Fraction(k, 8)) for k in range(8, 8 * 40 + 1)] + [at(60), at(120), at(400), limit]
    _path(f, path)
    f.point(_fl(limit), color="gray", r=3.2, hollow=True)
    f.point(_fl(plain), color="green", r=4.6, hollow=True)
    f.point(_fl(weighted), color="green", r=5)
    way = [(_fl(a), _fl(b_)) for a, b_ in zip(path[::8], path[8::8])]
    _marks(f, [(_fl(weighted), f"w = {w}", "green"), (_fl(plain), "w = 1", "green"), (_fl(limit), "w \\to \\infty", "gray")],
           way + [pieces[heavy]], faint=[s for i, s in enumerate(pieces) if i != heavy])
    return f


def weight_example(p, lang="en"):
    """The example of checkpoint 1: pixel 3 counted once (ring) and twice (dot)."""
    return _pull(EXAMPLE_G, EXAMPLE_B, EXAMPLE_HEAVY, EXAMPLE_W, [(0, 0)], lang, frame=EXAMPLE_FRAME)


def corner_pull(p, lang="en"):
    """Checkpoint 1's after page: the learner's flow, and where it goes as the weight grows."""
    c = _corner(p)
    return _pull(c["g"], c["b"], c["heavy"], c["w"], _corner_extra(c), lang)


# ---- checkpoint 2: a window on an edge

def _edge_plane(e, extra=()):
    """The plane of flows around the three parallel lines of the edge window."""
    n, q = e["n"], e["q"]
    feet = [[Fraction(y, m) * x / q for x in n] for y, m in zip(e["b"], e["k"])]
    base = [e["normal"], e["prior"], e["flow"], e["foot"]]   # the same frame on every page of the window
    return _flows(feet + base + list(extra), margin=1, high=40), feet


def edge_lines(p, lang="en"):
    """Checkpoint 2's brief: the three parallel lines of the edge window."""
    e = _edge(p)
    f, _ = _edge_plane(e)
    _lines(f, e["g"], e["b"], names=False)
    return f


def made_up_cells(p, lang="en"):
    """Damping as two more rows: the example edge window with the made-up pixels under it, and the
    weight of every row."""
    w = WORDS[lang]
    rows = [[*r, y] for r, y in zip(EDGE_G, EDGE_B)] + [[1, 0, 0], [0, 1, 0]]
    cw, ch = 44, 38
    names = [w["pixel"].format(1), w["pixel"].format(2), w["made up"], w["made up"]]
    room = 6.6 * max(len(name) for name in names) + 20          # the names are words: notes, upright, 12 px
    left = canvas(room + 3 * cw + 10, 30 + 4 * ch + 8)
    left.matrix(rows, at=(room, 30), cell=(cw, ch), bar=2, rows={2: "gray", 3: "gray"}, heads=["I_x", "I_y", "b"])
    for i, name in enumerate(names):
        left.note((room - 12, 30 + (i + 0.5) * ch), name, anchor="end")
    right = matrix([[1], [1], ["\\lambda"], ["\\lambda"]], cell=(cw, ch), rows={2: "gray", 3: "gray"}, heads=["w"], brackets=False)
    return row(left, right, gap=30, captions=[w["equations"], w["weights"]])


def _edge_example():
    g, b = EDGE_G, EDGE_B
    level, q, n = Fraction(14, 5), 2, (1, 1)
    normal = [level * x / q for x in n]
    return g, b, n, level, normal


def edge_example(p, lang="en"):
    """The example of checkpoint 2: two parallel lines, the line of all least-squares flows between
    them, the shortest of those flows, and the damped flow on it."""
    g, b, n, level, normal = _edge_example()
    damped = _solve(*_system(g, b, weights=(1, 1), lam=EDGE_LAM))
    f = Plane(x=(-0.5, 3), y=(-0.5, 3), y_down=True, scale=80, pad=26)
    f.grid().axes(names=("u", "v"))
    f.numbers(1)
    for k, (r, y) in enumerate(zip(g, b)):
        f.line_abc(_abc(r, y), COLOURS[k], width=1.6)
    f.line_abc((n[0], n[1], -level), "green", width=2.0, dashed=True)
    f.arrow((0, 0), _fl(normal), "green", width=2.6)
    f.right_angle(_fl(normal), (0, 0), (float(normal[0]) + 1, float(normal[1]) - 1), "green")
    f.point(_fl(damped), color="green", r=4.6)
    # fixed numbers, so fixed places: between the blue line and the dashed one, and past the orange one
    f.label(_fl(damped), f"\\lambda = {EDGE_LAM}", "green", offset=(23, -23))
    f.label(_fl(normal), "\\lambda = 0", "green", offset=(31, 21))
    return f


def edge_damped(p, lang="en"):
    """Checkpoint 2's after page: the line of all least-squares flows, the normal flow as an arrow,
    and the damped flow on that arrow."""
    e = _edge(p)
    f, _ = _edge_plane(e)
    n, normal, damped = e["n"], _fl(e["normal"]), _fl(e["damped"])
    avoid = _lines(f, e["g"], e["b"], names=False, light=True)
    line = (n[0], n[1], -e["level"])
    f.line_abc(line, "green", width=2.0, dashed=True)
    f.arrow((0, 0), normal, "green", width=2.6)
    f.right_angle(normal, (0, 0), (normal[0] - n[1], normal[1] + n[0]), "green")
    close = math.dist(f.px(damped), f.px(normal)) < 20           # a smaller dot leaves the arrowhead free
    f.point(damped, color="green", r=4 if close else 5)
    _marks(f, [(damped, f"\\lambda = {e['lam']}", "green"), (normal, "\\lambda = 0", "green")],
           [f.visible_abc(line), ((0, 0), normal)], faint=avoid)
    return f


# ---- checkpoint 3: a healthy window, damped

def _damped_path(g, b, lam, frame_extra, lang):
    """The damped flow as lam grows: from the ring (lam = 0, the plain flow) along the green path to
    the origin; the dot is the learner's lam. The red dot is the plain flow divided by 1 + lam, on the
    straight way to the origin."""
    def at(m):
        return _solve(*_system(g, b, lam=m))

    plain, damped = at(0), at(lam)
    shrunk = [x / (1 + lam) for x in plain]
    f, avoid = _weighted_lines(g, b, None, extra=frame_extra, names=False, light=True)
    f.segment(_fl(plain), (0, 0), "gray", width=1.2, dashed=True)
    path = [at(Fraction(k, 8)) for k in range(0, 8 * 30 + 1)] + [at(m) for m in (40, 60, 100, 200, 500, 2000)] + [[0, 0]]
    _path(f, path)
    f.point(_fl(shrunk), color="red", r=4)
    f.point(_fl(plain), color="green", r=4.6, hollow=True)
    f.point(_fl(damped), color="green", r=5)
    way = [(_fl(a), _fl(c)) for a, c in zip(path[::8], path[8::8])] + [(_fl(plain), (0, 0))]
    _marks(f, [(_fl(damped), f"\\lambda = {lam}", "green"), (_fl(plain), "\\lambda = 0", "green")], way, faint=avoid, clear=[_fl(shrunk)])
    return f


def corner_damped(p, lang="en"):
    """Checkpoint 3's after page: the path of the damped flow of the corner window."""
    c = _corner(p)
    return _damped_path(c["g"], c["b"], c["lam"], _corner_extra(c), lang)


# ---- checkpoint 4: a prior

def edge_prior(p, lang="en"):
    """Checkpoint 4's brief: the three lines of the edge window and the prior, a point."""
    e = _edge(p)
    f, _ = _edge_plane(e)
    avoid = _lines(f, e["g"], e["b"], names=False)
    prior = tuple(e["prior"])
    f.point(prior, color="purple", r=5)
    _marks(f, [(prior, "f_0", "purple")], avoid)
    return f


def edge_prior_path(p, lang="en"):
    """Checkpoint 4's after page: the flow between the prior and the least-squares line, on the
    perpendicular from the prior to that line."""
    e = _edge(p)
    f, _ = _edge_plane(e)
    n, prior, foot, flow = e["n"], _fl(e["prior"]), _fl(e["foot"]), _fl(e["flow"])
    avoid = _lines(f, e["g"], e["b"], names=False, light=True)
    line = (n[0], n[1], -e["level"])
    f.line_abc(line, "green", width=2.0, dashed=True)
    f.segment(prior, foot, "gray", width=1.4)
    f.right_angle(foot, prior, (foot[0] - n[1], foot[1] + n[0]), "gray")
    f.point(foot, color="green", r=4.6, hollow=True)
    f.point(prior, color="purple", r=5)
    f.point(flow, color="green", r=5)
    _marks(f, [(flow, f"\\lambda = {e['lam_prior']}", "green"), (prior, "f_0", "purple"), (foot, "\\lambda = 0", "green")],
           [f.visible_abc(line), (prior, foot)], faint=avoid)
    return f


# ---- the numbers the pages show

def _pixels(g, it):
    """One entry per pixel for a list on a page: its number, its three numbers and its equation."""
    return [{"no": i + 1, "ix": r[0], "iy": r[1], "it": t, "eq": _equation(r, -t)} for i, (r, t) in enumerate(zip(g, it))]


def _show_weights(p, w):
    c = _corner(p)
    g, b, h, weight = c["g"], c["b"], c["heavy"], c["w"]
    weights, plain, weighted = c["weights"], c["plain"], c["weighted"]
    gh = g[h]
    left_plain, left_weighted = _left(g, b, plain), _left(g, b, weighted)
    squared = _solve(*_system(g, b, [x * x for x in weights]))
    one_side = _solve(c["Nw"], c["r0"])
    ax = [r[0] for r in g]
    return {
        "heavy_no": h + 1, "w": weight, "times": w["counts"][weight - 1], "A": g, "b": b, "pixels": _pixels(g, c["it"]),
        "N": c["Nw"], "r": c["rw"], "flow": _texs(weighted), "flow_pair": _pair(weighted),
        "N0": c["N0"], "r0": c["r0"], "plain_pair": _pair(plain),
        "n11_work": _products(ax, ax, weights),
        "extra": [[(weight - 1) * gh[i] * gh[j] for j in range(2)] for i in range(2)],
        "extra_r": [(weight - 1) * b[h] * gh[i] for i in range(2)], "more": weight - 1,
        "more_g": (rf"{weight - 1}\,g\,g^\top" if weight > 2 else r"g\,g^\top"),
        "more_b": (rf"{weight - 1} \cdot {_bracket(b[h])}\,g" if weight > 2 else rf"{_bracket(b[h])}\,g"),
        "heavy_g": gh, "heavy_b": b[h],
        "left_weighted": [_tex(x) for x in left_weighted],
        "heavy_left_plain": _tex(left_plain[h]), "heavy_left_weighted": _tex(left_weighted[h]),
        "wsum_weighted": _tex(sum(x * e * e for x, e in zip(weights, left_weighted))),
        "wsum_weighted_work": _squares(left_weighted, weights),
        "root": {2: r"\sqrt{2}", 3: r"\sqrt{3}", 4: "2"}[weight], "square": weight * weight,
        "squared_flow": _loose(squared, w), "one_side_flow": _loose(one_side, w),
        "limit_pair": _pair(_limit(g, b, h)),
    }


def _show_edge(p, w):
    e = _edge(p)
    g, b, n, k, q, S, T, level, lam = e["g"], e["b"], e["n"], e["k"], e["q"], e["S"], e["T"], e["level"], e["lam"]
    normal, damped = e["normal"], e["damped"]
    total = S * q + lam
    offsets = [Fraction(y, m) for y, m in zip(b, k)]
    Nd, _ = _system(g, b, lam=lam)
    return {
        "A": g, "b": b, "pixels": _pixels(g, e["it"]), "n": n, "n_pair": f"({n[0]},\\ {n[1]})",
        "multiples": [{"no": i + 1, "kn": "n" if m == 1 else f"{m}\\,n", "g": f"({g[i][0]},\\ {g[i][1]})", "offset": _tex(offsets[i]),
                       "weight": m * m, "eq": _equation(n, offsets[i])} for i, m in enumerate(k)],
        "q": q, "q_work": _squares(n), "S": S, "S_work": _squares(k), "T": T, "T_work": _products(k, b),
        "level": _tex(level), "N": e["N0"], "r": e["r0"], "outer": [[n[i] * n[j] for j in range(2)] for i in range(2)],
        "line": _equation(n, level), "normal": _texs(normal), "share": _tex(level / q),
        "normal_length": _length(normal), "damped_length": _length(damped),
        "lam": lam, "size": S * q, "Nd": Nd, "damped": _texs(damped),
        "kept": _tex(Fraction(S * q, total)), "lost": _tex(Fraction(lam, total)),
        "shrunk_flow": _loose([x / (1 + lam) for x in normal], w), "one_plus": 1 + lam,
        "squared_flow": _loose(_solve(*_system(g, b, lam=lam * lam)), w), "lam_squared": lam * lam,
        "mean": _tex(sum(offsets) / 3),
    }


def _show_damped(p, w):
    c = _corner(p)
    g, b, lam, plain, damped = c["g"], c["b"], c["lam"], c["plain"], c["damped"]
    left_plain, left_damped = _left(g, b, plain), _left(g, b, damped)
    sse_plain, sse_damped = _dot(left_plain, left_plain), _dot(left_damped, left_damped)
    shrunk = [x / (1 + lam) for x in plain]
    left_shrunk = _left(g, b, shrunk)
    penalty = lam * _dot(damped, damped)
    # a pixel whose I_t is off by one: how far each flow moves (the pixel that moves the plain flow most)
    N0, Nd = c["N0"], c["Nd"]
    moves = [(_solve(N0, r), _solve(Nd, r)) for r in g]
    j = max(range(3), key=lambda i: (_dot(moves[i][0], moves[i][0]), -i))
    return {
        "lam": lam, "pixels": _pixels(g, c["it"]), "N0": N0, "r0": c["r0"], "Nd": Nd,
        "plain": _texs(plain), "plain_pair": _pair(plain), "damped": _texs(damped), "damped_pair": _pair(damped),
        "left_plain": _texs(left_plain), "left_damped": _texs(left_damped),
        "sse_plain": _tex(sse_plain), "sse_damped": _tex(sse_damped),
        "sse_plain_work": _squares(left_plain), "sse_damped_work": _squares(left_damped),
        "sse_plain_about": _decimal(sse_plain), "sse_damped_about": _decimal(sse_damped),
        "sse_damped_whole": sse_damped.denominator == 1, "sse_plain_whole": sse_plain.denominator == 1,
        "shrunk_flow": _loose(shrunk, w), "shrunk_sse_about": _decimal(_dot(left_shrunk, left_shrunk)),
        "penalty": _tex(penalty), "with_penalty": _tex(sse_damped + penalty),
        "plain_total": _tex(sse_plain + lam * _dot(plain, plain)),
        "noisy_no": j + 1, "move_plain": _pair(moves[j][0]), "move_damped": _pair(moves[j][1]),
        "move_plain_length": _length(moves[j][0]), "move_damped_length": _length(moves[j][1]),
        "diagonal": f"{N0[0][0]}$ {w['and']} ${N0[1][1]}",
    }


def _show_prior(p, w):
    e = _edge(p)
    g, b, n, q, S, level = e["g"], e["b"], e["n"], e["q"], e["S"], e["level"]
    lam, prior, flow, foot = e["lam_prior"], e["prior"], e["flow"], e["foot"]
    total = S * q + lam
    Np, rp = _system(g, b, lam=lam, prior=prior)
    t = [-n[1], n[0]]                                   # along the edge
    across_prior, across_flow = _dot(n, prior), _dot(n, flow)
    return {
        "lam": lam, "prior_pair": f"({prior[0]},\\ {prior[1]})", "pixels": _pixels(g, e["it"]),
        "N": e["N0"], "r": e["r0"], "Np": Np, "rp": rp, "lam_prior": [lam * x for x in prior], "flow": _texs(flow),
        "n_pair": f"({n[0]},\\ {n[1]})", "t_pair": f"({t[0]},\\ {t[1]})", "level": _tex(level), "size": S * q,
        "across_prior": _tex(across_prior), "across_flow": _tex(across_flow),
        "across_work": rf"\frac{{{S * q} \cdot {_bracket(level)} + {lam} \cdot {_bracket(across_prior)}}}{{{S * q} + {lam}}}",
        "along_prior": _tex(_dot(t, prior)), "along_flow": _tex(_dot(t, flow)),
        "along_prior_work": _products(t, prior), "along_flow_work": _products(t, flow),
        "foot_pair": _pair(foot), "lost": _tex(Fraction(lam, total)),
        "dropped_flow": _loose(_solve(*_system(g, b, lam=lam)), w),
        "once_flow": _loose(_solve(Np, [e["r0"][0] + prior[0], e["r0"][1] + prior[1]]), w),
    }


def show(p, lang="en"):
    w = WORDS[lang]
    return {"k1": _show_weights(p, w), "k2": _show_edge(p, w), "k3": _show_damped(p, w), "k4": _show_prior(p, w)}
