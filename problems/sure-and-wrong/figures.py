"""Figures of sure-and-wrong (D-020).

One colour for one role on every page: orange is a score z; blue the probability p and the sigmoid that
makes it; teal the squared error, purple the log-loss; green what a field asked for, on after pages only;
gray are guides. The photos are drawn in dull colours of their own, away from these.

Briefs draw the givens only: the sigmoid with a probability or a score marked, the losses over the
probability, the four photos with their labels and scores. Slopes, odds and the losses over the score are
drawn on after pages. The two photos of the checkpoint on one weight stand at the last layer of the network:
the features and the score, both given, and on the after page the slopes on the way back.
"""
import math
from fractions import Fraction as F

from draw import Graph, canvas, row

SKY, BARK, LEAF, FEATHER, BREAST, BEAK = "#e6ebf1", "#8a6f57", "#8fa085", "#4a5361", "#c7b9a8", "#c99a3f"
SURE = [("bird", 3.2), ("leaves", -2.1), ("hanging", -5.5)]  # the photos of the overview; scores no variant has


MINUS = "\u2212"
WORDS = {
    "en": {"score": "score $z$", "p": "probability $p$ of a bird", "slope": "slope of the sigmoid", "before": "before",
           "after": "after", "loss": "loss", "log": "log-loss", "square": "squared error", "bird": "bird", "none": "no bird",
           "photo": "photo {}", "first": "first photo", "second": "second photo", "and": " and ",
           "m": "$m$, how far the score is on the wrong side"},
    "vi": {"score": "điểm số $z$", "p": "xác suất $p$ có chim", "slope": "độ dốc của sigmoid", "before": "trước",
           "after": "sau", "loss": "mất mát", "log": "log-loss", "square": "sai số\nbình phương", "bird": "có chim", "none": "không có chim",
           "photo": "ảnh {}", "first": "ảnh thứ nhất", "second": "ảnh thứ hai", "and": " và ",
           "m": "$m$, điểm số nằm sâu bao nhiêu ở phía sai"},
}


# ---- arithmetic

def _sigmoid(z):
    return 1 / (1 + math.exp(-z))


def _odds(p):
    return p / (1 - p)


def _loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def _exact(p):
    """The variant's fractions, and what follows from them."""
    f = {k: F(*p[k]) for k in ("p0", "start", "goal", "s")}
    root = F(math.isqrt((1 - 4 * f["s"]).numerator), math.isqrt((1 - 4 * f["s"]).denominator))
    f["u"] = (1 - root) / 2  # the smaller probability with u (1 - u) = s
    assert f["u"] * (1 - f["u"]) == f["s"]
    f["q"] = F(1, p["sure"] + 1) if p["truth"] == "bird" else F(p["sure"], p["sure"] + 1)
    m = F(*p["mild"])                        # the second photo has the other label, and the network is right about it
    f["q4"] = 1 / (m + 1) if p["truth"] == "bird" else m / (m + 1)
    return f


# ---- the photos

def _photo(f, x, y, kind, w=132, h=96, mirror=False):
    """A photo with its top left corner at (x, y) of a canvas: a branch with a bird on it, with a bird that
    hangs from it, or with leaves only."""
    k = w / 132
    turn = -1 if mirror else 1
    at = lambda px, py: (x + w / 2 + turn * k * (px - 66), y + k * py)
    shape = lambda pts, c: f.polygon([at(*q) for q in pts], c, opacity=1, stroke=False)
    oval = lambda c, u, v, col: shape(f.ellipse_points(c, u, v, 36), col)
    f.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], SKY, opacity=1, stroke=False)
    hang = kind == "hanging"
    level = 30 if hang else 72                          # the branch
    shape([(0, level + 3), (132, level - 3), (132, level + 3), (0, level + 10)], BARK)
    leaf = lambda cx, cy, a: oval((cx, cy), (11 * math.cos(a), 11 * math.sin(a)), (-4.5 * math.sin(a), 4.5 * math.cos(a)), LEAF)
    if kind == "leaves":
        for cx, cy, a in ((30, 61, -0.9), (42, 85, 0.8), (64, 58, -1.2), (78, 82, 1.0), (98, 59, -0.7), (110, 80, 0.6)):
            leaf(cx, cy, a)
    else:
        flip = lambda pts: [(px, 102 - py) if hang else (px, py) for px, py in pts]  # 72, the feet, goes to 30
        part = lambda pts, c: shape(flip(pts), c)
        part([(60, 60), (62.5, 60), (62.5, 73), (60, 73)], BEAK)      # legs
        part([(69, 60), (71.5, 60), (71.5, 73), (69, 73)], BEAK)
        part([(50, 50), (20, 62), (23, 68), (56, 59)], FEATHER)                      # tail
        part(f.ellipse_points((65, 48), (20, -7), (5, 13), 40), FEATHER)             # body
        part(f.ellipse_points((74, 50), (10, -5), (3, 8), 30), BREAST)
        part(f.ellipse_points((86, 32), (9.5, 0), (0, 9), 30), FEATHER)              # head
        part([(94, 28), (106, 32), (94, 35.5)], BEAK)
        part(f.ellipse_points((88.5, 30), (1.7, 0), (0, 1.7), 12), "#ffffff")
        for cx, a in ((16, 0.9), (116, 0.7)):
            leaf(cx, level + 11, a)
    f.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], "gray", opacity=0, width=1)


def three_photos(p, lang="en"):
    """The overview: three photos, their scores, and the probabilities as bars from 0 to 1."""
    w, gap = 150, 46
    f = canvas(3 * w + 2 * gap + 4, 184)
    for i, (kind, z) in enumerate(SURE):
        x, q = 2 + i * (w + gap), _sigmoid(z)
        _photo(f, x, 2, kind, w=w, h=109)
        f.label((x + w / 2, 128), f"z = {z:g}", "orange")
        f.polygon([(x, 144), (x + w * q, 144), (x + w * q, 156), (x, 156)], "blue", opacity=0.75, stroke=False)
        f.polygon([(x, 144), (x + w, 144), (x + w, 156), (x, 156)], "gray", opacity=0, width=1)
        f.label((x + w / 2, 172), f"p = {q:.2f}" if q > 0.01 else f"p = {q:.3f}", "blue")
    return f


# ---- the sigmoid

def _curve(lang, size=(430, 180), x=(-6, 6)):
    f = Graph(x, (0, 1), size, names=(WORDS[lang]["score"], WORDS[lang]["p"]), xticks=(-6, 0, 6),
              yticks=(0, (0.5, "1/2"), 1))
    f.curve(_sigmoid, *x, "blue", width=2.2)
    return f


def your_probability(p, lang="en"):
    """The sigmoid and the level of the first photo's probability; its score is what a field asks for."""
    f, q = _curve(lang), F(*p["p0"])
    f.segment((-6, q), (6, q), "blue", width=1.3, dashed=True)
    left = q > F(1, 2)  # the name stands at the end that is far from the curve, clear of the lines at 1/2 and 1
    below = q > F(4, 5) or F(2, 5) <= q < F(1, 2)
    f.label((-6 if left else 6, q), f"{q.numerator}/{q.denominator}", "blue", offset=(6 if left else -6, 11 if below else -11),
            anchor="start" if left else "end")
    return f


def odds(p, lang="en"):
    """The first photo's odds as cells: chances against a bird (gray), chances for one (blue); then with k0
    times as many for a bird."""
    q, k = F(*p["p0"]), p["k0"]
    a, rest = q.numerator, q.denominator - q.numerator
    cell = min(18.0, 520 / (a * k + rest + 0.4 * k))
    left, gap = 74, 0.4 * cell
    f = canvas(left + (a * k + rest) * cell + (k + 1) * gap + 8, 2 * cell + 78)
    for y, times, name in ((24, 1, "before"), (cell + 74, k, "after")):
        box = lambda x, c: f.polygon([(x, y), (x + cell - 2, y), (x + cell - 2, y + cell - 2), (x, y + cell - 2)], c,
                                     opacity=0.28 if c == "gray" else 0.7, stroke=False)
        f.note((left - 14, y + cell / 2 - 1), WORDS[lang][name], "ink", anchor="end")
        for i in range(rest):
            box(left + i * cell, "gray")
        start = left + rest * cell + gap
        for g in range(times):
            for i in range(a):
                box(start + g * (a * cell + gap) + i * cell, "blue")
        end = start + times * (a * cell + gap) - gap
        f.note((left + rest * cell / 2, y - 12), f"{rest}", "gray")
        f.note(((start + end) / 2, y - 12), f"{a}" if times == 1 else f"{k} · {a} = {k * a}", "blue")
    return f


def your_score(p, lang="en"):
    """The sigmoid with the score ln k marked."""
    f, z = _curve(lang), math.log(p["k"])
    f.segment((z, 0), (z, _sigmoid(z)), "orange", width=1.3, dashed=True)
    f.point((z, 0), color="orange", r=4)
    f.point((z, _sigmoid(z)), color="ink", r=4)
    f.note((z, 0), f"ln {p['k']}", "orange", offset=(0, 13))
    return f


def slope_of_the_sigmoid(p, lang="en"):
    """The sigmoid and, beside it, its slope over the same scores: the two scores of slope s (green) and
    the score ln k (orange)."""
    e, z = _exact(p), math.log(p["k"])
    far = -math.log(_odds(e["u"]))
    slope = lambda t: _sigmoid(t) * (1 - _sigmoid(t))
    f = _curve(lang, (280, 170))
    g = Graph((-6, 6), (0, 0.3), (280, 170), names=(WORDS[lang]["score"], WORDS[lang]["slope"]), xticks=(-6, 0, 6),
              yticks=(0, (0.25, "1/4")))
    g.curve(slope, -6, 6, "blue", width=2.2)
    g.segment((-far, slope(far)), (far, slope(far)), "green", width=1.3, dashed=True)
    for h, curve in ((f, _sigmoid), (g, slope)):
        for t in (-far, far):
            h.segment((t, 0), (t, curve(t)), "green", width=1.3, dashed=True)
            h.point((t, curve(t)), color="green", r=4)
        h.point((z, curve(z)), color="orange", r=4)
    return row(f, g, gap=36)


# ---- the two losses

def _lines(f, at, text, color, offset, anchor):
    """A note that may have two lines."""
    for i, line in enumerate(text.split("\n")):
        f.note(at, line, color, offset=(offset[0], offset[1] + 13 * i), anchor=anchor)


def two_losses(p, lang="en"):
    """Both losses over the probability, for the photo's label."""
    bird = p["truth"] == "bird"
    f = Graph((0, 1), (0, 4), (400, 200), names=(WORDS[lang]["p"], WORDS[lang]["loss"]), xticks=(0, (0.5, "1/2"), 1),
              yticks=(0, 1, 2, 3, 4))
    off = (lambda q: 1 - q) if bird else (lambda q: q)  # how far p is from the right answer
    ends = (0.0184, 1) if bird else (0, 0.9816)
    f.curve(lambda q: off(q) ** 2, 0, 1, "teal", width=2.2)
    f.curve(lambda q: max(0.0, -math.log(1 - off(q))), *ends, "purple", width=2.2)
    side, anchor = (0.2, "start") if bird else (0.8, "end")
    f.note((side, -math.log(0.2)), WORDS[lang]["log"], "purple", offset=(10 if bird else -10, -8), anchor=anchor)
    f.note((side, 0.64), WORDS[lang]["square"].replace("\n", " "), "teal", offset=(-6 if bird else 6, 18), anchor="middle")
    return f


def over_the_score(p, lang="en"):
    """Both losses over the score, with the photo's score, and how hard each pulls it: arrows as long as
    the slopes."""
    bird, z = p["truth"] == "bird", math.log(p["sure"]) * (-1 if p["truth"] == "bird" else 1)
    sign = 1 if bird else -1                      # the way the pull goes
    q = _sigmoid(z)
    wrong = 1 - q if bird else q
    f = Graph((-6, 6), (0, 5), (460, 250), names=(WORDS[lang]["score"], WORDS[lang]["loss"]), xticks=(-6, 0, 6), yticks=range(6))
    log = lambda t: _loss(-t if bird else t)
    square = lambda t: (1 - _sigmoid(t) if bird else _sigmoid(t)) ** 2
    f.curve(log, -6, 6, "purple", width=2.2)
    f.curve(square, -6, 6, "teal", width=2.2)
    f.segment((z, 0), (z, log(z)), "orange", width=1.3, dashed=True)
    f.point((z, 0), color="orange", r=4)
    f.note((z, 0), f"{'−' if bird else ''}ln {p['sure']}", "orange", offset=(0, 13))
    unit = 5.0                                    # a slope of 1 is this long
    for curve, pull, color in ((log, wrong, "purple"), (square, _square_pull(p), "teal")):
        at, tip = (z, curve(z)), (z + sign * unit * pull, curve(z))
        if color == "purple":
            f.arrow(at, tip, color, width=2.6)
            f.note(tip, f"{pull:.2f}", color, offset=(8 * sign, 0), anchor="start" if bird else "end")
        else:  # a short arrow close to its curve, or none: the number stands over it
            if _square_arrow(p):
                f.arrow(at, tip, color, width=2.6)
            f.note(at, f"{pull:.2f}", color, offset=(6 * sign, -11), anchor="start" if bird else "end")
        f.point(at, color=color, r=3.6)
    f.note((-0.6 * sign, log(-0.6 * sign)), WORDS[lang]["log"], "purple", offset=(9 * sign, -8), anchor="start" if bird else "end")
    _lines(f, (-5.9 * sign, square(-5.9 * sign)), WORDS[lang]["square"], "teal", (0, 14), "start" if bird else "end")
    return f


def _square_pull(p) -> float:
    """How hard the squared error pulls the score: the size of its slope."""
    n = p["sure"]
    return 2 * n * n / (n + 1) ** 3


def _square_arrow(p) -> bool:
    """Whether the squared error's arrow is long enough to be seen beside its point."""
    return _square_pull(p) > 0.095


# ---- one weight: the last layer, for two photos

def _layer(p, lang, back=False):
    """For each photo: its features on the left, its score on the right, and between them the weights, of which w
    is the thick one. `back`: the slopes on the way from the loss to w."""
    e, bird, panels, words = _exact(p), p["truth"] == "bird", [], WORDS[lang]
    n, m = p["sure"], F(*p["mild"])
    ln = f"{m.numerator}/{m.denominator}" if m.denominator > 1 else f"{m}"
    both = ((bird, f"ln {n}", p["x"], e["q"] - bird), (not bird, f"ln {ln}" if m.denominator == 1 else f"ln({ln})", p["x2"], e["q4"] - (not bird)))
    for i, (own, log, x, pull) in enumerate(both):
        f = canvas(304, 172)
        _photo(f, 2, 58, "bird" if own else "leaves", w=88, h=64, mirror=i == 1)
        f.note((46, 45), words["second" if i else "first"], "ink")
        f.note((46, 135), words["bird" if own else "none"], "ink")
        spots, score = [(128, 40), (128, 75), (128, 110), (128, 145)], (248, 92)
        for spot in spots[1:]:
            f.segment(spot, score, "gray", width=1.1)
        f.segment(spots[0], score, "ink", width=4)
        for spot in spots:
            f.point(spot, color="ink" if spot == spots[0] else "gray", r=6)
        f.point(score, color="orange", r=9)
        f.note((128, 20), f"$x$ = {x:g}".replace("-", "\u2212"), "ink")
        f.note((248, 117), f"$z$ = {'' if own == (i == 1) else MINUS}{log}", "orange")
        if back:
            a, b = (236, 74), (152, 38)
            f.arrow(a, b, "green", width=2.2)
            f.note((262, 71), _plain(pull), "purple")
            f.note((198, 42), _plain(pull * F(str(x))), "green", anchor="start")
        else:
            f.note((192, 54), "$w$", "ink")
        panels.append(f)
    return row(*panels, gap=30)


def last_layer(p, lang="en"):
    return _layer(p, lang)


def way_back(p, lang="en"):
    return _layer(p, lang, back=True)


# ---- the four photos of the last checkpoint

def four_photos(p, lang="en"):
    w, gap = 132, 22
    f = canvas(4 * w + 3 * gap + 4, 172)
    for i, photo in enumerate(p["photos"]):
        x = 2 + i * (w + gap)
        _photo(f, x, 24, "bird" if photo["bird"] else "leaves", w=w, mirror=i % 2 == 1)
        f.note((x + w / 2, 11), WORDS[lang]["photo"].format("ABCD"[i]), "ink")
        f.note((x + w / 2, 135), WORDS[lang]["bird" if photo["bird"] else "none"], "ink")
        f.label((x + w / 2, 157), f"z = {photo['z']:g}", "orange")
    return f


def line_and_gap(p, lang="en"):
    """The log-loss over m, the distance on the wrong side, with the bent line it follows; the two ordinary
    photos, and what lies between the line and the loss at each."""
    f = Graph((-5, 5), (0, 5.5), (440, 230), names=(WORDS[lang]["m"], WORDS[lang]["log"]),
              xticks=(-5, 0, 5), yticks=(0, 1, 2, 3, 4, 5))
    f.segment((-5, 0), (0, 0), "gray", width=1.6, dashed=True)
    f.segment((0, 0), (5, 5), "gray", width=1.6, dashed=True)
    f.curve(_loss, -5, 5, "purple", width=2.2)
    for name, photo in zip("ABCD", p["photos"]):
        m = -photo["z"] if photo["bird"] else photo["z"]
        if abs(m) > 5:
            continue
        f.segment((m, max(m, 0)), (m, _loss(m)), "green", width=3)
        f.point((m, _loss(m)), color="green", r=3.6)
        f.note((m, _loss(m)), name, "green", offset=(-9, -9), anchor="end")
    return f


# ---- numbers and formulas the pages need that the variant does not hold

def _tex(x) -> str:
    x = F(x)
    sign = "-" if x < 0 else ""
    x = abs(x)
    return sign + (str(x.numerator) if x.denominator == 1 else rf"\frac{{{x.numerator}}}{{{x.denominator}}}")


def _plain(x) -> str:
    """A fraction in words of a figure."""
    x = F(x)
    return (MINUS if x < 0 else "") + (f"{abs(x.numerator)}" if x.denominator == 1 else f"{abs(x.numerator)}/{x.denominator}")


def _ln(x) -> str:
    """ln of a fraction, in LaTeX."""
    x = F(x)
    return rf"\ln {x.numerator}" if x.denominator == 1 else rf"\ln\frac{{{x.numerator}}}{{{x.denominator}}}"


def _dec(v) -> str:
    """Four decimal places, as the form wants them."""
    return f"{float(v):.4f}"


def _value(x) -> str:
    """A fraction followed by its decimal, exact where it is short."""
    x = F(x)
    if x.denominator == 1:
        return _tex(x)
    short = f"{float(x):.6f}".rstrip("0")
    return f"{_tex(x)} = {short}" if F(short) == x else rf"{_tex(x)} \approx {_dec(x)}"


def _careless(z, bird):
    """What the program on the last brief prints for a photo."""
    import numpy as np
    with np.errstate(all="ignore"):
        q = 1 / (1 + np.exp(-np.float64(z)))
        return float(-np.log(q) if bird else -np.log(1 - q))


def show(p, lang="en"):
    e, bird = _exact(p), p["truth"] == "bird"
    p0, k0, k, n, x = e["p0"], p["k0"], p["k"], p["sure"], F(str(p["x"]))
    a, rest = p0.numerator, p0.denominator - p0.numerator
    grow = _odds(e["goal"]) / _odds(e["start"])
    q, y = e["q"], 1 if bird else 0
    sq, lg = 2 * (q - y) * q * (1 - q), q - y
    q4, y4, x2 = e["q4"], 1 - y, F(str(p["x2"]))
    lg4 = q4 - y4
    s_n, s_a = e["u"].denominator, e["u"].numerator            # s = a (n - a) / n^2, in lowest terms
    assert e["s"] == F(s_a * (s_n - s_a), s_n**2) and e["s"].denominator == s_n**2
    photos = []
    for name, photo in zip("ABCD", p["photos"]):
        m = -photo["z"] if photo["bird"] else photo["z"]
        value, big = _loss(m), abs(m) > 10
        rule = rf"{m:g} + \ln(1 + e^{{-{m:g}}})" if m > 0 else rf"\ln(1 + e^{{{m:g}}})"
        photos.append({"name": name, "m": f"{m:g}", "rule": rule,
                       "value": f"{value:.0f}" if big else _dec(value)})
    broken = [q_["name"] for q_, photo in zip(photos, p["photos"]) if math.isinf(_careless(photo["z"], photo["bird"]))]
    assert len(broken) == (1 if p["mode"] == "one" else 2)
    large = max(abs(photo["z"]) for photo in p["photos"])
    lost = next(q_ for q_, photo in zip(photos, p["photos"]) if abs(photo["z"]) == large)
    return {"show": {
        # 1
        "p0": _tex(p0), "start": _tex(e["start"]), "goal": _tex(e["goal"]), "a": a, "rest": rest, "ka": k0 * a,
        "z": _ln(_odds(p0)), "z_dec": _dec(math.log(_odds(p0))),
        "p2_sum": rf"\frac{{{k0 * a}}}{{{k0 * a} + {rest}}}", "p2": _tex(F(k0 * a, k0 * a + rest)),
        "start_odds": _tex(_odds(e["start"])), "goal_odds": _tex(_odds(e["goal"])), "times": _tex(grow),
        "grow": _ln(grow), "grow_dec": _dec(math.log(grow)), "kp": _tex(k0 * p0), "above": k0 * p0 > 1,
        "one": k0 * p0 == 1,
        # 2
        "s": _tex(e["s"]), "s_n": s_n, "s_den": s_n**2, "s_num": e["s"].numerator, "s_a": s_a, "s_b": s_n - s_a,
        "pk": _tex(F(k, k + 1)), "qk": _tex(F(1, k + 1)), "slope": _value(F(k, (k + 1) ** 2)),
        "u": _tex(e["u"]), "v": _tex(1 - e["u"]), "zu": _ln(_odds(e["u"])), "zv": _ln(1 / _odds(e["u"])),
        "z_far": _dec(-math.log(_odds(e["u"]))),
        # 3
        "bird": bird, "z3": f"{'-' if bird else ''}\\ln {n}", "q": _tex(q), "sq": _value(sq), "lg": _value(lg),
        "factor": f"{float(lg / sq):.0f}", "arrow": _square_arrow(p),
        # 4
        "z4": ("-" if bird else "") + _ln(F(*p["mild"])), "q4": _tex(q4), "y": y, "y4": y4, "lg_tex": _tex(lg), "lg4_tex": _tex(lg4),
        "x": f"{p['x']:g}", "x2": f"{p['x2']:g}", "x_tex": f"{p['x']:g}" if x > 0 else f"({p['x']:g})",
        "x2_tex": f"{p['x2']:g}" if x2 > 0 else f"({p['x2']:g})", "lw": _value(lg * x), "lw2": _value(lg4 * x2),
        "w_up": lg * x < 0, "w2_up": lg4 * x2 < 0, "same_way": (lg * x < 0) == (lg4 * x2 < 0),
        # 5
        "photos": photos, "broken": WORDS[lang]["and"].join(broken), "two": len(broken) == 2, "large": large, "lost": lost,
    }}
