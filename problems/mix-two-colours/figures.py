"""Figures of mix-two-colours (D-020).

One colour for one role on the plane pages: blue is u, orange is v, green the point a combination
reaches (p, w), red a mistake (the swapped coefficients, a division), gray guides. The colour pages
(the overview, checkpoint 3) are about colour itself, so they are drawn in ink and the colours are the
data: a swatch shows a reading, and the bars under R, G and B carry the channels' own colours.
Briefs draw the givens only: what a field asks for is drawn on after pages.
"""
import math
from fractions import Fraction

from draw import Plane, Space, Widget, fit, row, tick_step

EXAMPLE_U, EXAMPLE_V = [2, 1], [1, -3]   # the worked examples of checkpoints 1 and 2 (variants.py keeps them out)
EXAMPLE_W = [9, 8]                       # 5u - v, the example of checkpoint 2 (no variant has a = 5)
CHANNELS = ("red", "green", "blue")
# the overview's lamps: a 0 entry, which no variant's lamp has
RED_LAMP, BLUE_LAMP = [5, 0, 1], [1, 0, 4]
# the alpha-matting strip: hair and wall
HAIR, WALL = [0.36, 0.22, 0.12], [0.62, 0.78, 0.9]
WORDS = {
    "en": {"red lamp": "red lamp", "blue lamp": "blue lamp", "both": "both lamps on",
           "lamp U": "lamp U, power 1", "lamp V": "lamp V, power 1", "want": "what you want on the wall",
           "U at": "lamp U at power {}", "V at": "lamp V at power {}", "wall": "the wall",
           "hair": "hair", "wall B": "wall", "red": "red", "green": "green", "blue": "blue"},
    "vi": {"red lamp": "đèn đỏ", "blue lamp": "đèn xanh lam", "both": "bật cả hai đèn",
           "lamp U": "đèn U, công suất 1", "lamp V": "đèn V, công suất 1", "want": "điều bạn muốn trên tường",
           "U at": "đèn U ở công suất {}", "V at": "đèn V ở công suất {}", "wall": "bức tường",
           "hair": "tóc", "wall B": "tường", "red": "đỏ", "green": "xanh lục", "blue": "xanh lam"},
}


# ---- helpers

def _num(x) -> str:
    x = float(x)
    s = str(int(x)) if x.is_integer() else f"{x:g}"
    return s.replace("-", "−")


def _pair(v):
    return "(" + ", ".join(_num(t) for t in v) + ")"


def _times(n, name):
    return ("" if n == 1 else "-" if n == -1 else _num(n)) + name


def _add(*vs, k=None):
    k = k or [1] * len(vs)
    return [sum(c * v[i] for c, v in zip(k, vs)) for i in range(len(vs[0]))]


def _rgb(values, full):
    """A colour for the screen: 0 is no light, `full` all the light a channel has."""
    return "rgb(" + ",".join(str(round(255 * min(1.0, max(0.0, v / full)))) for v in values) + ")"


def _frame(f, step=None):
    f.grid(step or 1).axes()
    f.numbers(step or tick_step(f.s))
    return f


# ---- colour panels: a swatch and three bars, drawn in pixels

TALL, BAR, GAP, PANEL, HIGH = 92.0, 30.0, 12.0, 226.0, 172.0
BASE = 30.0


def _panel(values, full, title, white=None, unknown=None):
    """A reading as a swatch, at full brightness (its largest channel fills the screen's; with `white`,
    that value does), and three bars with their numbers on one scale, `full` the tallest. `unknown`: a
    channel whose reading is not given, drawn as no bar but the name t, and then no swatch either."""
    f = Plane(x=(0, PANEL), y=(0, HIGH), scale=1, pad=0)
    top = BASE + TALL + 22
    f.note((PANEL / 2, top + 10), title, "ink")
    square = [(8, BASE + 10), (68, BASE + 10), (68, BASE + 70), (8, BASE + 70)]
    if unknown is None:
        f.polygon(square, _rgb(values, white or max(max(values), 1)), opacity=1, stroke=False)
        f.polygon(square, "gray", opacity=0, width=1)
    else:
        f.polygon(square, "gray", opacity=0, width=1, dashed=True)
        f.label((38, BASE + 40), "?", "gray", upright=True)
    f.segment((84, BASE), (84 + 3 * BAR + 3 * GAP, BASE), "gray", width=1.2)
    for k, name in enumerate(CHANNELS):
        x0 = 90 + k * (BAR + GAP)
        if k == unknown:
            f.label((x0 + BAR / 2, BASE + 12), "t", "ink")
        else:
            h = values[k] / full * TALL
            f.polygon([(x0, BASE), (x0 + BAR, BASE), (x0 + BAR, BASE + h), (x0, BASE + h)], name, opacity=0.8,
                      stroke=False)
            f.label((x0 + BAR / 2, BASE + h + 11), _num(values[k]), "ink", upright=True)
        f.note((x0 + BAR / 2, 10), name[0].upper(), name)
    return f


def _strip(panels, signs=None, full=None):
    """Readings side by side on one scale, with a sign per gap ("+", "=") or none."""
    full = full or max(max(t for t in v if t is not None) for v, *_ in panels)
    drawn = [_panel(values, full, title, unknown=rest[0] if rest else None) for values, title, *rest in panels]
    return row(*drawn, between=signs, gap=34)


# ---- the overview

def two_lamps(p, lang="en"):
    """A red lamp and a blue lamp on a white wall: the wall reads the sum of their colours."""
    words = WORDS[lang]
    both = _add(RED_LAMP, BLUE_LAMP)
    return _strip([(RED_LAMP, words["red lamp"]), (BLUE_LAMP, words["blue lamp"]), (both, words["both"])], ["+", "="])


# ---- checkpoint 1: scale and add

def scale_and_add(p):
    """Left: u, 3u and -u on one line. Right: u, then v from its tip, and u + v."""
    u, v = EXAMPLE_U, EXAMPLE_V
    left = Plane(x=(-4, 7), y=(-3, 4), scale=24, pad=22)
    _frame(left, 1)
    left.vector([3 * t for t in u], "blue", width=1.6, dashed=True)
    left.vector(u, "blue", width=2.8)
    left.vector([-t for t in u], "blue", width=2.2)
    left.label(u, "u", "blue", offset=(4, 14))
    left.label([3 * t for t in u], "3u", "blue", offset=(-4, -14))
    left.label([-t for t in u], "-u", "blue", offset=(2, 15))

    s = _add(u, v)
    right = Plane(x=(-1, 5), y=(-3, 3), scale=24, pad=22)
    _frame(right, 1)
    right.vector(u, "blue", width=2.6)
    right.vector(v, "orange", start=u, width=2.6)
    right.vector(s, "green", width=2.4)
    right.label([u[0] / 2, u[1] / 2], "u", "blue", offset=(-2, -14))
    right.label([u[0] + v[0] / 2, u[1] + v[1] / 2], "v", "orange", offset=(14, 0))
    right.label(s, "u + v", "green", offset=(-12, 14), anchor="end")
    return row(left, right, gap=48)


def example_walk(p):
    """The worked example 3u - 2v as a walk: three steps along u, then two steps against v."""
    u, v = EXAMPLE_U, EXAMPLE_V
    corners = Plane().lattice(u, v, (0, 3), (-2, 0))
    x, y, s = fit(corners + [(0, 0)], room=270, high=24, clear=22)
    f = Plane(x, y, scale=s, pad=22)
    _frame(f, 1)
    f.lattice(u, v, (0, 3), (-2, 0))
    f.walk([(3, u, "blue", "3u"), (-2, v, "orange", "-2v")], width=2.0, end=("green", "(4, 9)"))
    return f


def your_arrows(p):
    """The variant's u and v (entries between -4 and 4)."""
    u, v = p["u"], p["v"]
    f = Plane(x=(-5, 5), y=(-5, 5), scale=26, pad=22)
    _frame(f, 1)
    f.vector(u, "blue", width=2.6).vector(v, "orange", width=2.6)
    arrows = [((0, 0), u), ((0, 0), v)]
    f.label(u, "u", "blue", **f.place(u, "u", arrows))
    f.label(v, "v", "orange", **f.place(v, "v", arrows))
    return f


# ---- checkpoint 1, after: the walk to p

def your_walk(p):
    """The walk alpha u + beta v to p, on the cells of u and v it goes round; dashed, the other way round:
    beta v first, then alpha u."""
    u, v, al, be, pt = p["u"], p["v"], p["alpha"], p["beta"], p["combo"]
    i, j = (min(0, al), max(0, al)), (min(0, be), max(0, be))
    probe = Plane()
    corners = probe.lattice(u, v, i, j)
    x, y, s = fit(corners + [(0, 0)], room=360, high=28, low=7, clear=24)
    f = Plane(x, y, scale=s, pad=24)
    _frame(f)
    f.lattice(u, v, i, j)
    first = [be * t for t in v]
    f.arrow((0, 0), first, "orange", width=1.4, dashed=True)
    f.arrow(first, pt, "blue", width=1.4, dashed=True)
    f.walk([(al, u, "blue", _times(al, "u")), (be, v, "orange", _times(be, "v"))],
           width=1.8 if s >= 12 else 1.4, avoid=[((0, 0), first), (first, pt)], end=("green", "p"))
    return f


def swapped(p):
    """The right walk to p, and in red the walk with the coefficients swapped, to somewhere else."""
    u, v, al, be = p["u"], p["v"], p["alpha"], p["beta"]
    pt, wrong = p["combo"], p["combo_swapped"]
    mid_r, mid_w = [al * t for t in u], [be * t for t in u]
    x, y, s = fit([(0, 0), mid_r, pt, mid_w, wrong], room=330, high=26, low=6, clear=24)
    wider, taller = math.ceil(64 / s), math.ceil(18 / s)  # room around the points for their coordinates
    f = Plane((x[0] - wider, x[1] + wider), (y[0] - taller, y[1] + taller), scale=s, pad=24)
    _frame(f)
    f.arrow((0, 0), mid_r, "blue", width=2.2).arrow(mid_r, pt, "orange", width=2.2)
    f.arrow((0, 0), mid_w, "red", width=1.6, dashed=True).arrow(mid_w, wrong, "red", width=1.6, dashed=True)
    f.point(pt, color="green").point(wrong, color="red")
    paths = [((0, 0), mid_r), (mid_r, pt), ((0, 0), mid_w), (mid_w, wrong)]
    for at, name, colour in ((mid_r, _times(al, "u"), "blue"), (mid_w, _times(be, "u"), "red")):
        half = [t / 2 for t in at]
        f.label(half, name, colour, **f.place(half, name, paths, dist=11))
    f.label(pt, "p " + _pair(pt), "green", **f.place(pt, "p " + _pair(pt), paths, dist=10))
    f.label(wrong, _pair(wrong), "red", **f.place(wrong, _pair(wrong), paths, dist=10))
    return f


# ---- checkpoint 2: the coefficients

def example_grid(p):
    """The worked example on the slanted grid of u and v: w = (9, 8) sits on the crossing 5 steps along u
    and 1 step back along v."""
    u, v, w = EXAMPLE_U, EXAMPLE_V, EXAMPLE_W
    f = Plane(x=(-2, 12), y=(-3, 10), scale=22, pad=22)
    f.grid()
    f.sheet(u, v)
    f.axes()
    f.numbers(1)
    f.walk([(5, u, "blue", "5u"), (-1, v, "orange", "-v")], width=2.0, end=("green", "w"))
    return f


def your_target(p):
    """The variant's u, v and w: the givens of the task."""
    u, v, w = p["u"], p["v"], p["w"]
    x, y, s = fit([(0, 0), u, v, w], room=300, high=26, low=12, clear=26)
    f = Plane(x, y, scale=s, pad=24)
    _frame(f)
    f.vector(u, "blue", width=2.6).vector(v, "orange", width=2.6)
    f.point(w, color="green", r=4.2)
    avoid = [((0, 0), u), ((0, 0), v), w]
    f.label(u, "u", "blue", **f.place(u, "u", avoid))
    f.label(v, "v", "orange", **f.place(v, "v", avoid))
    f.label(w, "w", "green", **f.place(w, "w", avoid))
    return f


# ---- checkpoint 2, after

def your_address(p):
    """The walk a u + b v to w on the slanted grid of u and v."""
    u, v, w, a, b = p["u"], p["v"], p["w"], p["a"], p["b"]
    x, y, s = fit([(0, 0), [a * t for t in u], w, u, v], room=330, high=26, low=8, clear=24)
    f = Plane(x, y, scale=s, pad=24)
    f.grid(tick_step(s))
    f.sheet(u, v)
    f.axes()
    f.numbers(tick_step(s))
    f.walk([(a, u, "blue", _times(a, "u")), (b, v, "orange", _times(b, "v"))],
           width=1.8 if s >= 12 else 1.4, end=("green", "w"))
    return f


def _carried(p):
    """The point the widget carries along, as (coefficients, label): w when it fits in a view sized for u
    and v, otherwise q, a short walk with the signs of w's coefficients. And the reach of the view."""
    u, v, a, b = p["u"], p["v"], p["a"], p["b"]
    sign = lambda n: 1 if n > 0 else -1
    reach = max(6, max(abs(t) for t in u + v) + 2)
    for c, name in (((a, b), "w"), ((2 * sign(a), sign(b)), "q"), ((sign(a), 2 * sign(b)), "q"),
                    ((sign(a), sign(b)), "q")):
        q = [c[0] * s + c[1] * t for s, t in zip(u, v)]
        if max(abs(t) for t in q) <= reach - 1:
            return c, name, reach
    q = [sign(a) * s + sign(b) * t for s, t in zip(u, v)]
    return (sign(a), sign(b)), "q", max(abs(t) for t in q) + 1


def drag_the_arrows(p):
    """u and v to drag, with their slanted grid; a point (w, or q when w is too far out) keeps its
    address on it. The view is sized for u and v, so that their tips are far enough apart to hold."""
    u, v = p["u"], p["v"]
    (ca, cb), name, reach = _carried(p)
    q = [ca * s + cb * t for s, t in zip(u, v)]
    f = Plane(x=(-reach, reach), y=(-reach, reach), scale=170 / reach, pad=2)
    f.grid()
    f.sheet(u, v, opacity=0.28)
    f.axes()
    f.vector(u, "blue", width=2.6).vector(v, "orange", width=2.6)
    f.point(q, name, "green")
    arrows = [((0, 0), u), ((0, 0), v), q]
    f.label(u, "u", "blue", **f.place(u, "u", arrows))
    f.label(v, "v", "orange", **f.place(v, "v", arrows))
    return Widget("linear-map", {"matrix": [[u[0], v[0]], [u[1], v[1]]], "range": reach, "snap": 1, "flip": False,
                                 "points": [{"at": [ca, cb], "label": name}], "names": ["u", "v"], "readout": []}, f)


def no_division(p):
    """The multiples of u lie on one line. Dividing the x entries finds the multiple of u right above or
    below w, dividing the y entries the one level with w: neither is w. When the three points would lie
    closer than about 40 pixels in a frame that holds the origin, the frame holds only them and a stretch
    of the line."""
    u, w = p["u"], p["w"]
    kx, ky = Fraction(w[0], u[0]), Fraction(w[1], u[1])
    px_, py_ = [float(kx * t) for t in u], [float(ky * t) for t in u]
    trio = [w, px_, py_]
    x, y, s = fit([(0, 0), u] + trio, room=300, high=26, low=7, clear=44)
    near = min(math.dist(a, b) for a, b in ((w, px_), (w, py_), (px_, py_))) * s
    if near < 40:
        x, y, s = fit(trio, room=260, high=60, low=7, clear=50)
    f = Plane(x, y, scale=s, pad=24)
    _frame(f)
    f.line((0, 0), u, "blue", width=1.2, dashed=True)
    f.vector(u, "blue", width=2.6)
    f.segment(w, px_, "gray", width=1.2, dashed=True).segment(w, py_, "gray", width=1.2, dashed=True)
    f.point(w, color="green", r=4.2)
    f.point(px_, color="red", r=4).point(py_, color="red", r=4)
    big = 4 * max(abs(t) for t in (x[0], x[1], y[0], y[1]))
    avoid = [((0, 0), u), (w, px_), (w, py_), w, px_, py_, ((-big * u[0], -big * u[1]), (big * u[0], big * u[1]))]
    labels = [(w, "w", "green"), (px_, _frac(kx) + "u", "red"), (py_, _frac(ky) + "u", "red")]
    if near >= 40:
        labels.insert(0, (u, "u", "blue"))
    for at, name, colour in labels:
        f.label(at, name, colour, **f.place(at, name, avoid, dist=10))
    return f


def _frac(k: Fraction) -> str:
    if k.denominator == 1:
        return str(k.numerator)  # also 1 and 0: "1u" is the tip of u, "0u" the origin
    return f"({k.numerator}/{k.denominator})"


# ---- checkpoint 3: two lamps

def your_lamps(p, lang="en"):
    """The two lamps at power 1, and the two readings asked of the wall (the third, t, is not given)."""
    words = WORDS[lang]
    want = [None, None, None]
    for c, t in zip(p["known"], p["target"]):
        want[c] = t
    full = max(p["lu"] + p["lv"] + p["target"])
    return _strip([(p["lu"], words["lamp U"]), (p["lv"], words["lamp V"]), (want, words["want"], p["k"])], full=full)


def the_mix(p, lang="en"):
    """Lamp U at power a, lamp V at power b, and the wall: the bars add up channel by channel."""
    words = WORDS[lang]
    au, bv = [p["la"] * t for t in p["lu"]], [p["lb"] * t for t in p["lv"]]
    return _strip([(au, words["U at"].format(_num(p["la"]))), (bv, words["V at"].format(_num(p["lb"]))),
                   (p["w_full"], words["wall"])], ["+", "="])


def _unit(v):
    size = math.sqrt(sum(t * t for t in v))
    return [t / size for t in v]


def _lamp_angle(p):
    lu, lv = p["lu"], p["lv"]
    c = sum(s * t for s, t in zip(lu, lv)) / math.sqrt(sum(s * s for s in lu) * sum(t * t for t in lv))
    return math.degrees(math.acos(min(1.0, c)))


def colour_plane(p, lang="en"):
    """Colour space with the given channels on the floor and the third one upwards: the lamps' readings u
    and v, a broad piece of the plane they span (lighter), the wedge between them up to 1.4 times your
    powers (darker), and w on it. The dashed line holds every colour with your two given readings; the
    plane crosses it at w only."""
    words = WORDS[lang]
    i, j = p["known"]
    k = p["k"]
    lu, lv, wf = p["lu"], p["lv"], p["w_full"]

    def at(c):  # a colour as a point: the given channels on the floor, the third one up
        return (float(c[i]), float(c[j]), float(c[k]))

    A, B = p["la"] * 1.4, p["lb"] * 1.4
    wedge = [at([0, 0, 0]), at([A * t for t in lu]), at([A * s + B * t for s, t in zip(lu, lv)]), at([B * t for t in lv])]
    # the broad piece: along u, and across it in the plane, wide enough to read as a sheet
    e1 = _unit(at(lu))
    vv = at(lv)
    e2 = _unit([vv[n] - sum(a * b for a, b in zip(vv, e1)) * e1[n] for n in range(3)])
    coords = [(sum(a * b for a, b in zip(c, e1)), sum(a * b for a, b in zip(c, e2))) for c in wedge]
    s_hi = max(c[0] for c in coords) * 1.05
    r_hi = max(max(c[1] for c in coords) * 1.1, 0.4 * s_hi)
    piece = [tuple(s * e1[n] + r * e2[n] for n in range(3)) for s, r in ((0, 0), (s_hi, 0), (s_hi, r_hi), (0, r_hi))]
    hi = [max(c[n] for c in wedge + piece) * 1.1 + 1 for n in range(3)]
    lo = [min(0.0, min(c[n] for c in piece)) for n in range(3)]
    view = _open_view(wedge, (wf[i], wf[j]))
    box = dict(x=(lo[0], hi[0]), y=(lo[1], hi[1]), z=(lo[2], hi[2]), **view)
    probe = Space(**box, scale=1, pad=0)
    f = Space(**box, scale=300 / max(probe.width, probe.height), pad=34)
    axes = []
    for n, name in enumerate([CHANNELS[i], CHANNELS[j], CHANNELS[k]]):
        end = [0.0, 0.0, 0.0]
        end[n] = hi[n]
        f.arrow((0, 0, 0), tuple(end), "gray", width=1.2)
        axes.append(((0, 0, 0), tuple(end)))
        f.note(tuple(end), words[name], name, offset=(0, -12) if n == 2 else (0, 14))
    f.polygon(piece, "gray", opacity=0.08, width=0.8)
    f.polygon(wedge, "gray", opacity=0.2, width=1)
    foot, top = (wf[i], wf[j], 0.0), (wf[i], wf[j], hi[2])
    f.segment(foot, top, "gray", width=1.3, dashed=True)
    f.segment((0, 0, 0), foot, "light", width=1, dashed=True)
    f.point(foot, color="gray", r=3)
    f.arrow((0, 0, 0), at(lu), "ink", width=2.2).arrow((0, 0, 0), at(lv), "ink", width=2.2)
    _dot(f, at(lu), _rgb(lu, max(lu)), 4.5)
    _dot(f, at(lv), _rgb(lv, max(lv)), 4.5)
    _dot(f, at(wf), _rgb(wf, max(wf)), 6.5)
    avoid = axes + [((0, 0, 0), at(lu)), ((0, 0, 0), at(lv)), (foot, top), ((0, 0, 0), foot)] + \
        [(wedge[n], wedge[(n + 1) % 4]) for n in range(4)] + [(piece[n], piece[(n + 1) % 4]) for n in range(4)]
    for c, name in ((wf, "w"), (lu, "u"), (lv, "v")):
        f.label(at(c), name, "ink", **f.place(at(c), name, avoid, dist=12))
    return f


def _open_view(wedge, foot):
    """The turn and tilt, among those that keep the axes readable (the floor seen from above, the first
    axis coming towards you on the left), that show the plane most open (looking most nearly across it),
    keep the arrows u and v apart on the page, and keep the dashed line through w clear of the upward
    axis."""
    a, b = wedge[1], wedge[3]
    n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    size = math.sqrt(sum(t * t for t in n))
    best = None
    for turn in range(-150, -99, 5):
        for tilt in range(12, 45, 4):
            t, e = math.radians(turn), math.radians(tilt)
            d = (math.sin(t) * math.cos(e), math.cos(t) * math.cos(e), -math.sin(e))

            def page(q):  # as Space._project
                return (math.cos(t) * q[0] - math.sin(t) * q[1],
                        math.cos(e) * q[2] + math.sin(e) * (math.sin(t) * q[0] + math.cos(t) * q[1]))

            pa, pb = page(a), page(b)
            apart = math.hypot(pa[0] - pb[0], pa[1] - pb[1]) / max(math.hypot(*pa), math.hypot(*pb), 1e-9)
            aside = abs(math.cos(t) * foot[0] - math.sin(t) * foot[1]) / math.hypot(*foot)
            score = abs(sum(x * y for x, y in zip(n, d))) / size + min(aside, 0.45) + min(apart, 0.4) \
                - 0.002 * abs(turn + 125) - 0.003 * abs(tilt - 24)
            if best is None or score > best[0]:
                best = (score, turn, tilt)
    return {"turn": best[1], "tilt": best[2]}


def _dot(f, at, rgb, r=6.5):
    f.point(at, color="ink", r=r + 1.2, hollow=True)
    f.point(at, color=rgb, r=r)


def matting(p, lang="en"):
    """The blends of a hair colour F and a wall colour B, for alpha from 0 to 1: a strip of swatches."""
    words = WORDS[lang]
    f = Plane(x=(0, 470), y=(0, 92), scale=1, pad=0)
    steps = 9
    for n in range(steps):
        al = n / (steps - 1)
        c = [al * h + (1 - al) * b for h, b in zip(HAIR, WALL)]
        x0 = 20 + n * 48
        f.polygon([(x0, 30), (x0 + 44, 30), (x0 + 44, 74), (x0, 74)], _rgb(c, 1), opacity=1, stroke=False)
        if n % 2 == 0:
            f.note((x0 + 22, 14), f"{al:g}")
    f.label((14, 52), "B", "ink", anchor="end")
    f.label((456, 52), "F", "ink", anchor="start")
    f.note((42, 86), words["wall B"], "ink")
    f.note((426, 86), words["hair"], "ink")
    return f


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _tex_div(a, b):
    """a / b as a page writes it: the division, and its value when that reads differently, with the sign
    in front ($\\frac{16}{-3} = -\\frac{16}{3}$). A division by 1 is just the number."""
    k = Fraction(a, b)
    raw = str(a) if b == 1 else f"\\frac{{{a}}}{{{b}}}"
    size = abs(k.numerator)
    value = ("-" if k < 0 else "") + (str(size) if k.denominator == 1 else f"\\frac{{{size}}}{{{k.denominator}}}")
    return raw if raw == value else f"{raw} = {value}"


def _walk_tex(a, b):
    """a u + b v as written: "2u - v"."""
    first = ("" if a == 1 else "-" if a == -1 else str(a)) + "u"
    second = ("" if abs(b) == 1 else str(abs(b))) + "v"
    return f"{first} {'+' if b > 0 else '-'} {second}"


def show(p, lang="en"):
    """Whether u and v are nearly parallel, the two divisions of checkpoint 2's after page, the point the
    widget carries, whether the two lamps are almost the same colour, and the names of checkpoint 3's
    channels in the page's language."""
    u, v, w = p["u"], p["v"], p["w"]
    det = u[0] * v[1] - u[1] * v[0]
    thin = 15 * det * det < (u[0] ** 2 + u[1] ** 2) * (v[0] ** 2 + v[1] ** 2)
    (ca, cb), name, _ = _carried(p)
    words = WORDS[lang]
    return {"thin": thin, "div_x": _tex_div(w[0], u[0]), "div_y": _tex_div(w[1], u[1]),
            "carried": name, "carried_walk": _walk_tex(ca, cb), "lamps_alike": _lamp_angle(p) < 10,
            # the channels of checkpoint 3 in the page's language (the English pages use ch_1, ch_2, ch_t)
            "c1": words[p["ch_1"]], "c2": words[p["ch_2"]], "ct": words[p["ch_t"]]}
