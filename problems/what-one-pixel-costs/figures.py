"""Figures of what-one-pixel-costs (D-020).

One colour for one role on every page: blue is the box, drawn once; orange the object's own box; green the part
that they share; purple the area that they cover together; red what is lost in a short time. On the graphs of
the after pages, the score is drawn in ink and its slopes in teal.

Briefs draw the givens only: the two boxes or the two centres, without a grid from which a length could be
counted off. The strips, the graphs and every slope are drawn on after pages.
"""
import math
from fractions import Fraction

from draw import Graph, Plane, canvas, row, tick_step

WORDS = {
    "en": {"apart now": "nothing shared", "score": "IoU", "points": "IoU in points", "size": "size $s$ of the object",
           "frames": "frames", "frame": "frame {}", "slide": "slide $x$, in pixels", "distance": "distance, in pixels",
           "apart": "IoU {}, distance {}", "box": "box", "object": "object", "at 0": "at frame 0",
           "right": "right", "left": "left", "down": "down", "up": "up", "low": "below", "high": "above"},
    "vi": {"apart now": "hết phần giao", "score": "IoU", "points": "IoU (điểm)", "size": "kích thước $s$ của vật",
           "frames": "khung hình", "frame": "khung hình {}", "slide": "quãng trượt $x$ (điểm ảnh)", "distance": "khoảng cách (điểm ảnh)",
           "apart": "IoU {}, cách {}", "box": "hộp", "object": "vật", "at 0": "ở khung hình 0",
           "right": "phải", "left": "trái", "down": "xuống dưới", "up": "lên trên", "low": "thấp hơn", "high": "cao hơn"},
}


# ---- the overview: one box, three frames of a video

BOX = (22, 44, 74, 70)                                                  # left, top, right, bottom in the picture
CARS = ((0, 48, 57, 1.0), (10, 66, 62, 1.15), (20, 96, 70, 1.35))       # frame, centre, size: it comes closer
PICTURE = (150, 100)


def _corners(left, top, right, bottom):
    return [(left, top), (right, top), (right, bottom), (left, bottom)]


def _iou(a, b) -> float:
    wide = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    high = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    area = lambda c: (c[2] - c[0]) * (c[3] - c[1])
    return wide * high / (area(a) + area(b) - wide * high)


def _car(f, x, y, s):
    """A car seen from the side, filling its own box; returns that box."""
    wide, high = (BOX[2] - BOX[0]) * s, (BOX[3] - BOX[1]) * s
    left, top = x - wide / 2, y - high / 2
    at = lambda i, j: (left + wide * i, top + high * j)
    f.polygon([at(0.18, 0.42), at(0.32, 0), at(0.68, 0), at(0.84, 0.42), at(1, 0.5), at(1, 0.82), at(0, 0.82), at(0, 0.46)],
              "#9ca3af", opacity=1, stroke=False)
    for pane in ([at(0.26, 0.4), at(0.36, 0.1), at(0.48, 0.1), at(0.48, 0.4)], [at(0.53, 0.4), at(0.53, 0.1), at(0.65, 0.1), at(0.75, 0.4)]):
        f.polygon(pane, "#f3f4f6", opacity=1, stroke=False)
    for i in (0.22, 0.78):
        r = 0.2 * high
        f.polygon(f.ellipse_points(at(i, 0.8), (r, 0), (0, r), 28), "#374151", opacity=1, stroke=False)
    return left, top, left + wide, top + high


def left_behind(p, lang="en"):
    W, H = PICTURE
    panels, captions = [], []
    for frame, x, y, s in CARS:
        f = canvas(W + 2, H + 2)
        f.polygon(_corners(1, 1, W, 58), "#eef2f7", opacity=1, stroke=False)
        f.polygon(_corners(1, 58, W, H), "#e2e4e8", opacity=1, stroke=False)
        own = _car(f, x, y, s)
        f.polygon(_corners(*own), "orange", opacity=0, width=1.6)
        f.polygon(_corners(*BOX), "blue", opacity=0, width=2.2)
        f.polygon(_corners(1, 1, W, H), "gray", opacity=0, width=1)
        f.note((8, 13), WORDS[lang]["frame"].format(frame), "ink", anchor="start")
        off = math.hypot(x - (BOX[0] + BOX[2]) / 2, y - (BOX[1] + BOX[3]) / 2)
        panels.append(f)
        captions.append(WORDS[lang]["apart"].format(f"{_iou(BOX, own):.2f}".rstrip("0").rstrip("."), f"{off:.0f}"))
    return row(*panels, captions=captions, gap=22)


# ---- checkpoint 1: the object changes size

def two_sizes(p, lang="en"):
    """The box and the object about the same centre, at the two given sizes, at one scale."""
    unit = min(132, 260 / p["g"])       # the width of the box in pixels
    panels = []
    for s in (p["s0"], p["g"]):
        m = max(1, s)
        f = canvas(unit * m + 8, 0.75 * unit * p["g"] + 8)
        x, y = f.width / 2, f.height / 2
        for size, color in ((1, "blue"), (s, "orange")):
            a, b = unit * size / 2, 0.375 * unit * size
            f.polygon(_corners(x - a, y - b, x + a, y + b), color, opacity=0.1, width=2)
        panels.append(f)
    return row(*panels, captions=[f"$s = {p['s0']:g}$", f"$s = {p['g']:g}$"], gap=56)


def both_sides_of_one(p, lang="en"):
    """The IoU over the size of the object, with the tangent at each of the three sizes."""
    s1 = _s1(p)
    end = max(2.4, float(s1) + 0.4, p["g"] + 0.4)
    iou = lambda s: s * s if s <= 1 else 1 / s**2
    f = Graph((0, end), (0, 1.08), (430, 230), names=(WORDS[lang]["size"], WORDS[lang]["score"]), xticks=[k / 2 for k in range(int(2 * end) + 1)],
              yticks=(0, 0.5, 1))
    f.curve(iou, 0, 1, "ink", width=2)
    f.curve(iou, 1, end, "ink", width=2)
    left, right = sorted([(p["g"], -2 / p["g"] ** 3, _short(-2 / p["g"] ** 3)), (float(s1), -p["k"][0] / p["k"][1], f"-{p['k'][0]}/{p['k'][1]}")])
    near = (right[0] - left[0]) * f.sx < 75     # then the second name goes under the curve, or it could be the first one's
    for (s, m, text), spot in (((p["s0"], 2 * p["s0"], _short(2 * p["s0"])), (-10, -10)), (left, (10, -12)), (right, (-10, 13) if near else (10, -12))):
        at = (s, iou(s))
        f.tangent(at, m, "teal", length=88, width=2)
        f.point(at, color="ink", r=3.6)
        f.label(at, text, "teal", offset=spot, anchor="start" if spot[0] > 0 else "end")
    return f


# ---- checkpoints 2 and 4: the slide

def _sides(p):
    """The shared part at t: its two sides."""
    return p["w"] - p["u"] * p["t"], p["h"] - p["v"] * p["t"]


def _slide(p, high=230):
    """A screen that holds the box, with its corner at (0, 0), and the object at t; both as corners."""
    dx = p["u"] * p["t"] * (1 if p["side"] == "right" else -1)
    dy = p["v"] * p["t"] * (1 if p["fall"] == "down" else -1)
    box, own = (0, 0, p["w"], p["h"]), (dx, dy, p["w"] + dx, p["h"] + dy)
    x, y = (min(0, dx), p["w"] + max(0, dx)), (min(0, dy), p["h"] + max(0, dy))
    return Plane(x=x, y=y, y_down=True, scale=min(330 / (x[1] - x[0]), high / (y[1] - y[0])), pad=26), box, own


def _measures(f, p):
    """The width and the height of the box, written at the two sides that the object has left."""
    top, left = p["fall"] == "down", p["side"] == "right"
    f.label((p["w"] / 2, 0 if top else p["h"]), str(p["w"]), "blue", offset=(0, -13 if top else 14))
    f.label((0 if left else p["w"], p["h"] / 2), str(p["h"]), "blue", offset=(-9 if left else 9, 0), anchor="end" if left else "start")


def _shared(box, own):
    return max(box[0], own[0]), max(box[1], own[1]), min(box[2], own[2]), min(box[3], own[3])


def your_slide(p, lang="en"):
    f, box, own = _slide(p)
    f.polygon(_corners(*box), "blue", opacity=0.08, width=2)
    f.polygon(_corners(*own), "orange", opacity=0.08, width=2)
    f.polygon(_corners(*_shared(box, own)), "green", opacity=0.3, stroke=False)
    middle = lambda c: ((c[0] + c[2]) / 2, (c[1] + c[3]) / 2)
    f.arrow(middle(box), middle(own), "gray", width=2)
    _measures(f, p)
    return f


def two_strips(p, lang="en"):
    """The shared part at t, enlarged, and the strips that go within the next frame: on the side of the box that
    the object has left. The corner lies in both, so it is darker."""
    a, b = _sides(p)
    u, v = p["u"], p["v"]
    scale = min(300 / a, 230 / b)
    left, top = p["side"] == "right", p["fall"] == "down"
    room = 92 / scale                                    # for the text beside the upright strip
    f = Plane(x=(-room if left else 0, a if left else a + room), y=(0, b), y_down=True, scale=scale, pad=28)
    f.polygon(_corners(0, 0, a, b), "green", opacity=0.22, width=1.6)
    side = (0, 0, u, b) if left else (a - u, 0, a, b)
    end = (0, 0, a, v) if top else (0, b - v, a, b)
    for strip in (side, end):
        f.polygon(_corners(*strip), "red", opacity=0.32, stroke=False)
    f.label((0 if left else a, b / 2), f"{u} \\cdot {b} = {u * b}", "red", offset=(-8 if left else 8, 0), anchor="end" if left else "start")
    f.label((a / 2, 0 if top else b), f"{v} \\cdot {a} = {v * a}", "red", offset=(0, -14 if top else 15))
    f.label((a / 2, b if top else 0), str(a), "green", offset=(0, 15 if top else -14))
    f.label((a if left else 0, b / 2), str(b), "green", offset=(9 if left else -9, 0), anchor="start" if left else "end")
    return f


def both_areas(p, lang="en"):
    """The same moment: the shared area, and an outline around all that the two boxes cover."""
    f, box, own = _slide(p)
    x, y = _outline(box, own, p)
    s = _shared(box, own)
    f.polygon(_corners(*s), "green", opacity=0.34, stroke=False)
    for c, color in ((box, "blue"), (own, "orange")):
        f.polygon(_corners(*c), color, opacity=0, width=1.2)
    f.polygon(list(zip(x, y)), "purple", opacity=0.12, width=3)
    f.label(((s[0] + s[2]) / 2, (s[1] + s[3]) / 2), "I", "ink")
    _measures(f, p)
    return f


def _outline(box, own, p):
    """The corners of the area covered together, in order round it."""
    (x0, y0, x1, y1), (X0, Y0, X1, Y1) = box, own
    if (p["side"] == "right") == (p["fall"] == "down"):
        if p["side"] == "left":
            (x0, y0, x1, y1), (X0, Y0, X1, Y1) = own, box
        return (x0, x1, x1, X1, X1, X0, X0, x0), (y0, y0, Y0, Y0, Y1, Y1, y1, y1)
    if p["side"] == "left":
        (x0, y0, x1, y1), (X0, Y0, X1, Y1) = own, box
    return (x0, X0, X0, X1, X1, x1, x1, x0), (y0, y0, Y0, Y0, Y1, Y1, y1, y1)


def iou_over_time(p, lang="en"):
    """The IoU in points over the slide: its tangent at t, and 0 from the frame on at which the two no longer touch."""
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    last = min(w / u, h / v)
    end = 1.3 * last

    def points(s):
        shared = max(0.0, w - u * s) * max(0.0, h - v * s)
        return 100 * shared / (2 * w * h - shared)

    a, b = _sides(p)
    m = -100 * 2 * w * h * (u * b + v * a) / (2 * w * h - a * b) ** 2
    step = next(s for s in (1, 2, 5, 10) if end / s <= 9)
    f = Graph((0, end), (0, 104), (430, 220), names=(WORDS[lang]["frames"], WORDS[lang]["points"]), xticks=range(0, int(end) + 1, step), yticks=(0, 25, 50, 75, 100))
    f.curve(points, 0, last, "ink", width=2)
    f.segment((last, 0), (end, 0), "ink", width=3)
    f.tangent((t, points(t)), m, "teal", length=124, width=2)
    f.point((t, points(t)), color="ink", r=4)
    f.label((t, points(t)), _short(m, 2), "teal", offset=(12, -12), anchor="start")
    f.note(((last + end) / 2, 0), WORDS[lang]["apart now"], "ink", offset=(-8, -13))
    return f


# ---- checkpoint 3: the distance between the centres

def two_centres(p, lang="en"):
    """The centre of the box, and the path of the object's centre, from frame 0 to the moment t."""
    x, y = p["speed"] * p["time"], p["y"]
    way = 1 if p["side"] == "right" else -1
    low = 1 if p["drawn"] == "low" else -1
    scale = min(300 / x, 170 / y, 11)
    room = {"en": 38, "vi": 62}[lang] / scale     # beside the two ends of the way, for their names
    f = Plane(x=(min(0, way * x) - room, max(0, way * x) + room), y=(min(0, low * y), max(0, low * y)), y_down=True, scale=scale, pad=30)
    box, start, now = (0, low * y), (0, 0), (way * x, 0)
    f.right_angle(start, box, now)
    f.segment(box, start, "gray", width=1.6, dashed=True)
    f.arrow(start, now, "orange", width=2)
    f.segment(box, now, "ink", width=2)
    f.point(start, color="orange", hollow=True)
    f.point(now, color="orange", r=5)
    f.point(box, color="blue", r=5)
    f.label((0, low * y / 2), str(y), "ink", offset=(-way * 10, 0), anchor="end" if way > 0 else "start")
    f.label((way * x / 2, 0), "x", "orange", offset=(0, -13 * low))
    away = math.hypot(x, y)
    f.label((way * x / 2, low * y / 2), "d", "ink", offset=(way * 13 * y / away, low * 13 * x / away))
    f.note(box, WORDS[lang]["box"], "blue", offset=(0, low * 17))
    f.note(now, WORDS[lang]["object"], "orange", offset=(way * 11, 0), anchor="start" if way > 0 else "end")
    f.note(start, WORDS[lang]["at 0"], "orange", offset=(-way * 10, 0), anchor="end" if way > 0 else "start")
    return f


def distance_curve(p, lang="en"):
    """The distance over the slide, one scale on both axes: flat at first, then nearly as steep as the dashed line."""
    x, y, x1 = p["speed"] * p["time"], p["y"], float(_x1(p))
    end = max(1.3 * max(x, x1), 0.9 * y)
    high = 1.06 * math.hypot(end, y)
    scale = min(400 / end, 250 / high)
    ticks = lambda to: range(0, int(to) + 1, tick_step(scale))
    f = Graph((0, end), (0, high), (scale * end, scale * high), names=(WORDS[lang]["slide"], WORDS[lang]["distance"]), xticks=ticks(end), yticks=ticks(high))
    d = lambda s: math.hypot(s, y)
    f.segment((0, 0), (end, end), "#9ca3af", width=1.2, dashed=True)
    f.curve(d, 0, end, "ink", width=2)
    pieces = f.curve_segments(d) + [((0, 0), (end, end))]
    k = Fraction(*p["share"])
    spots = [(x, Fraction(x, math.isqrt(x * x + y * y))), (x1, k)]
    for s, m in spots:
        pieces.append(f.tangent_segment((s, d(s)), float(m), 80))
        f.tangent((s, d(s)), float(m), "teal", length=80, width=2)
    for s, m in spots:
        at, text = (s, d(s)), str(m)
        f.point(at, color="ink", r=3.6)
        f.label(at, text, "teal", **f.place(at, text, avoid=pieces, dist=14, axes=False))
    return f


# ---- checkpoint 5: a slide to one side, of another box. Letters only: the picture is the same on every variant

W, H, X = 210, 108, 46      # the box and the slide, in pixels of the drawing


def _beside(above):
    """The box, and the object X further to the right; `above` is the room over them."""
    f = canvas(W + X + 60, H + above + 44)
    left, top = 30, above
    box, own = (left, top, left + W, top + H), (left + X, top, left + X + W, top + H)
    f.polygon(_corners(*box), "blue", opacity=0.08, width=2)
    f.polygon(_corners(*own), "orange", opacity=0.08, width=2)
    return f, box, own


def _span(f, a, b, y, text, color, below=True):
    """A length: a line with a stop at each end, and its name."""
    f.segment((a, y), (b, y), color, width=1.6)
    for x in (a, b):
        f.segment((x, y - 4), (x, y + 4), color, width=1.6)
    f.label(((a + b) / 2, y), text, color, offset=(0, 14 if below else -12))


def another_box(p, lang="en"):
    f, box, own = _beside(34)
    _span(f, box[0], box[2], box[3] + 14, "w", "blue")
    _span(f, box[0], own[0], box[1] - 12, "x", "orange", below=False)
    return f


def narrower_and_wider(p, lang="en"):
    f, box, own = _beside(34)
    f.polygon(_corners(own[0], box[1], box[2], box[3]), "green", opacity=0.3, stroke=False)
    _span(f, own[0], box[2], box[1] - 12, "w - x", "green", below=False)
    _span(f, box[0], own[2], box[3] + 14, "w + x", "purple")
    return f


# ---- numbers and formulas the pages need that the variant does not hold

def _s1(p) -> Fraction:
    """The size with 2 / s^3 = k, a cube root that is a fraction."""
    q = 2 / Fraction(*p["k"])
    root = Fraction(round(q.numerator ** (1 / 3)), round(q.denominator ** (1 / 3)))
    assert root**3 == q, q
    return root


def _x1(p) -> Fraction:
    k = Fraction(*p["share"])
    leg = Fraction(math.isqrt(k.denominator**2 - k.numerator**2), k.denominator)
    assert leg**2 == 1 - k**2, k
    return p["y"] * k / leg


def _short(v, places: int = 4) -> str:
    """A number to four decimal places at most, as the form wants it."""
    return f"{float(v):.{places}f}".rstrip("0").rstrip(".")


def _is(v) -> str:
    """The same with its sign of equality: "= -1.024", or "\\approx 0.7289" where it had to be rounded."""
    s = _short(v)
    return ("= " if Fraction(s) == Fraction(v) else r"\approx ") + s


def _tex(v) -> str:
    v = Fraction(v)
    size = str(abs(v.numerator)) if v.denominator == 1 else rf"\frac{{{abs(v.numerator)}}}{{{v.denominator}}}"
    return ("-" if v < 0 else "") + size


def _value(v) -> str:
    """A fraction, and its decimal after it where the fraction is not whole."""
    v = Fraction(v)
    return _tex(v) if v.denominator == 1 else f"{_tex(v)} {_is(v)}"


def show(p, lang="en"):
    s0, g = Fraction(str(p["s0"])), Fraction(str(p["g"]))
    k, s1 = Fraction(*p["k"]), _s1(p)
    nudge = Fraction(1, 1000)       # for the check of the rule for -2
    fall = 1 / g**2 - 1 / (g + nudge) ** 2
    a, b = _sides(p)
    u, v, whole = p["u"], p["v"], p["w"] * p["h"]
    loss, shared = u * b + v * a, a * b
    both = 2 * whole - shared
    top, bottom = Fraction(100 * loss, both), Fraction(100 * loss * shared, both**2)
    x, y = p["speed"] * p["time"], p["y"]
    d = math.isqrt(x * x + y * y)
    share, x1 = Fraction(*p["share"]), _x1(p)
    leg = math.isqrt(share.denominator**2 - share.numerator**2)
    c, last = Fraction(*p["c"]), min(Fraction(p["w"], u), Fraction(p["h"], v))
    return {"show": {
        # 1
        "k": _tex(k), "shrunk": _short(2 * s0), "grown": _is(-2 / g**3), "cube": _tex(2 / k), "s1": _tex(s1), "g_next": _short(g + nudge),
        "grown_short": _short(-2 / g**3), "fall": f"{float(fall):.6f}", "check": f"-{float(fall / nudge):.3f}",
        # 2 and 4
        "a": a, "b": b, "ut": u * p["t"], "vt": v * p["t"], "side_loss": u * b, "end_loss": v * a, "loss": loss, "slopes": u * v,
        "whole": whole, "shared": shared, "both": both, "top": _is(-top), "bottom": _is(-bottom),
        "sum": _short(top + bottom, 2), "exact_sum": Fraction(_short(top + bottom, 2)) == top + bottom,
        "last": _short(last, 1), "exact_last": Fraction(_short(last, 1)) == last,
        # 3
        "x": x, "d": d, "yy": y * y, "slope": _value(Fraction(x, d)), "rate": _value(Fraction(p["speed"] * x, d)), "inner": 2 * x, "outer": _is(Fraction(1, 2 * d)),
        "share": _tex(share), "p2": share.numerator**2, "q2": share.denominator**2, "r2": leg**2, "leg_ratio": _tex(Fraction(share.numerator, leg)),
        "x1": _value(x1), "off": WORDS[lang][p["drawn"]], "sideways": WORDS[lang][p["side"]], "updown": WORDS[lang][p["fall"]],
        # 5
        "c": _tex(c), "w1": _tex(200 / c), "half": _short(100 / c),
    }}
