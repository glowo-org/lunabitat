"""Figures of mix-two-colours (D-020).

One colour for one role on the plane pages: blue is u, orange is v, green the point a combination
reaches (p, w), gray guides. The colour pages (the overview, checkpoint 3) are about colour itself, so
they are drawn in ink and the colours are the data: a swatch shows a reading, and the bars under R, G
and B carry the channels' own colours.
Briefs draw the givens only: what a field asks for is drawn on after pages.
"""
import math

from draw import Plane, Space, Widget, bar_scale, bars, fit, rgb, row, tick_step

EXAMPLE_U, EXAMPLE_V = [2, 1], [1, -3]   # the worked examples of checkpoints 1 and 2 (variants.py keeps them out)
EXAMPLE_W = [9, 8]                       # 5u - v, the example of checkpoint 2 (no variant has a = 5)
CHANNELS = ("red", "green", "blue")
# the overview's lamps: a 0 entry, which no variant's lamp has
RED_LAMP, BLUE_LAMP = [5, 0, 1], [1, 0, 4]
WORDS = {
    "en": {"red lamp": "red lamp", "blue lamp": "blue lamp", "both": "both lamps on",
           "lamp U": "lamp U, power 1", "lamp V": "lamp V, power 1", "want": "what you want on the wall",
           "red": "red", "green": "green", "blue": "blue"},
    "vi": {"red lamp": "đèn đỏ", "blue lamp": "đèn xanh dương", "both": "bật cả hai đèn",
           "lamp U": "đèn U, công suất 1", "lamp V": "đèn V, công suất 1", "want": "số đo bạn muốn trên tường",
           "red": "đỏ", "green": "xanh lá", "blue": "xanh dương"},
}


# ---- helpers

def _num(x) -> str:
    x = float(x)
    s = str(int(x)) if x.is_integer() else f"{x:g}"
    return s.replace("-", "−")


def _times(n, name):
    return ("" if n == 1 else "-" if n == -1 else _num(n)) + name


def _add(*vs, k=None):
    k = k or [1] * len(vs)
    return [sum(c * v[i] for c, v in zip(k, vs)) for i in range(len(vs[0]))]


def _frame(f, step=None):
    f.grid(step or 1).axes()
    f.numbers(step or tick_step(f.s))
    return f


def _strip(panels, signs=None):
    """Readings [(values, title)] side by side on one scale, each as a swatch at full brightness and
    three bars, with a sign per gap ("+", "=") or none."""
    scale = bar_scale(*(values for values, _ in panels))
    return row(*[bars(values, title, scale, swatch=True) for values, title in panels], between=signs, gap=34)


# ---- the overview

def two_lamps(p, lang="en"):
    """A red lamp and a blue lamp on a white wall: the wall reads the sum of their colours."""
    words = WORDS[lang]
    both = _add(RED_LAMP, BLUE_LAMP)
    return _strip([(RED_LAMP, words["red lamp"]), (BLUE_LAMP, words["blue lamp"]), (both, words["both"])], ["+", "="])


# ---- checkpoint 1: scale and add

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


def drag_the_arrows(p, lang="en"):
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
                                 "points": [{"at": [ca, cb], "label": name}], "names": ["u", "v"], "readout": []}, f, lang)


# ---- checkpoint 3: two lamps

def your_lamps(p, lang="en"):
    """The two lamps at power 1, and the two readings asked of the wall (the third, t, is not given)."""
    words = WORDS[lang]
    want = ["t", "t", "t"]
    for c, t in zip(p["known"], p["target"]):
        want[c] = t
    return _strip([(p["lu"], words["lamp U"]), (p["lv"], words["lamp V"]), (want, words["want"])])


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
    for n, name in enumerate([CHANNELS[i], CHANNELS[j], CHANNELS[k]]):
        end = [0.0, 0.0, 0.0]
        end[n] = hi[n]
        f.arrow((0, 0, 0), tuple(end), "gray", width=1.2)
        f.note(tuple(end), words[name], name, offset=(0, -12) if n == 2 else (0, 14))
    f.polygon(piece, "gray", opacity=0.08, width=0.8)
    f.polygon(wedge, "gray", opacity=0.2, width=1)
    foot, top = (wf[i], wf[j], 0.0), (wf[i], wf[j], hi[2])
    f.segment(foot, top, "gray", width=1.3, dashed=True)
    f.segment((0, 0, 0), foot, "light", width=1, dashed=True)
    f.point(foot, color="gray", r=3)
    f.arrow((0, 0, 0), at(lu), "ink", width=2.2).arrow((0, 0, 0), at(lv), "ink", width=2.2)
    _dot(f, at(lu), rgb(lu, max(lu)), 3.5)
    _dot(f, at(lv), rgb(lv, max(lv)), 3.5)
    _dot(f, at(wf), rgb(wf, max(wf)), 6.5)
    # u and v on the far side of each other's dot, w on the far side of both: no name stands between two dots
    page = {name: f.px(at(c)) for name, c in (("u", lu), ("v", lv), ("w", wf))}
    middle = [(page["u"][n] + page["v"][n]) / 2 for n in range(2)]
    for c, name, other, dist in ((lu, "u", page["v"], 16), (lv, "v", page["u"], 16),
                                 (wf, "w", (middle[0], page["w"][1]), 17)):
        dx, dy = page[name][0] - other[0], page[name][1] - other[1]
        size = math.hypot(dx, dy) or 1.0
        f.label(at(c), name, "ink", offset=(dist * dx / size, dist * dy / size - (6 if name == "w" else 0)))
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


def _dot(f, at, fill, r=6.5):
    f.point(at, color="ink", r=r + 1.2, hollow=True)
    f.point(at, color=fill, r=r)


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _walk_tex(a, b):
    """a u + b v as written: "2u - v"."""
    first = ("" if a == 1 else "-" if a == -1 else str(a)) + "u"
    second = ("" if abs(b) == 1 else str(abs(b))) + "v"
    return f"{first} {'+' if b > 0 else '-'} {second}"


def _equation(cu, cv, cw):
    """One entry of a u + b v = w as an equation in a and b: "{2a} - b = 9". The braces keep a minus in
    front of a tight when another formula stands before it."""
    first = ("" if cu == 1 else "-" if cu == -1 else str(cu)) + "a"
    return f"{{{first}}} {'+' if cv > 0 else '-'} {'' if abs(cv) == 1 else abs(cv)}b = {cw}"


def show(p, lang="en"):
    """Whether u and v are nearly parallel, the two equations of checkpoint 2, the point the
    widget carries, whether the two lamps are almost the same colour, and the names of checkpoint 3's
    channels in the page's language."""
    u, v, w = p["u"], p["v"], p["w"]
    det = u[0] * v[1] - u[1] * v[0]
    thin = 15 * det * det < (u[0] ** 2 + u[1] ** 2) * (v[0] ** 2 + v[1] ** 2)
    (ca, cb), name, _ = _carried(p)
    words = WORDS[lang]
    return {"thin": thin, "eq_x": _equation(u[0], v[0], w[0]), "eq_y": _equation(u[1], v[1], w[1]),
            "carried": name, "carried_walk": _walk_tex(ca, cb), "lamps_alike": _lamp_angle(p) < 10,
            # the channels of checkpoint 3 in the page's language (the English pages use ch_1, ch_2, ch_t)
            "c1": words[p["ch_1"]], "c2": words[p["ch_2"]], "ct": words[p["ch_t"]]}
