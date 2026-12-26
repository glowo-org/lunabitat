"""Figures of derivatives-gate (D-020).

One colour for one role on every page: orange is the weight w, where it is now, and what goes straight with it (the part of the top,
the line); blue the loss, the score or the probability over w; purple what is set beside the orange (the change of the loss, the part
of the length, the parabola); green what a field asked for, on after pages only; red a slip; gray are guides and the frozen weights.

Briefs draw the givens only: the measurements, the last layer, the probability now and the one wanted, the two ranges, the curve near
the weight. No slope, no turn and no turning point is drawn before the page after. The network of the overview belongs to no variant.
"""
import math
from fractions import Fraction as F

from draw import Graph, canvas, row

MINUS = "\u2212"
WORDS = {
    "en": {"answer": "answer", "loss": "loss", "now": "now", "goal": "goal", "yes": "yes", "no": "no", "divided": "divided by", "length": "the length",
           "top only": "only the top", "length only": "only the length", "both": "the score", "z": "score $z$", "p": "probability $p$ of \u201cyes\u201d",
           "turn": "turn of $w$", "narrow": "narrow range", "wide": "wide range", "reach": "reach"},
    "vi": {"answer": "câu trả lời", "loss": "mất mát", "now": "bây giờ", "goal": "cần đạt", "yes": "có", "no": "không", "divided": "chia cho", "length": "độ dài",
           "top only": "chỉ tử số", "length only": "chỉ độ dài", "both": "điểm số", "z": "điểm số $z$", "p": "xác suất $p$ của \u201ccó\u201d",
           "turn": "lần vặn $w$", "narrow": "khoảng hẹp", "wide": "khoảng rộng", "reach": "tầm"},
}


# ---- the numbers of the variant, as fractions

def _f(x) -> F:
    """A number of the variant, as the short decimal that it is."""
    return F(str(x))


def _loss(p, w) -> F:
    w = F(w)
    return (p["N"] + p["C"] * w + p["B"] * w**2 + p["A"] * w**3) / F(p["D"])


def _turns(p) -> tuple[F, F]:
    """The valley and the hump, exactly."""
    A, B, C = p["A"], p["B"], p["C"]
    root = math.isqrt(B * B - 3 * A * C)
    assert root * root == B * B - 3 * A * C
    return F(-B + root, 3 * A), F(-B - root, 3 * A)


def _near(p) -> tuple[F, F, F]:
    """The loss, its slope and the slope of its slope where the weight is now."""
    w, A, B, C, D = _f(p["w0"]), p["A"], p["B"], p["C"], F(p["D"])
    return _loss(p, w), (C + 2 * B * w + 3 * A * w**2) / D, (2 * B + 6 * A * w) / D


def _levels(low, high, about=5) -> list:
    """Round numbers from low to high, for an axis."""
    raw = (high - low) / about
    ten = 10.0 ** math.floor(math.log10(raw))
    step = min((k * ten for k in (1, 2, 5, 10)), key=lambda k: abs(math.log(k / raw)))
    return [round(k * step, 6) for k in range(math.ceil(low / step - 1e-9), math.floor(high / step + 1e-9) + 1)]


def _names(f, ends, room):
    """What each curve is, at its right end: (height, colour, text), moved apart where the curves end close together."""
    ends = sorted(ends, key=lambda t: -t[0])
    ys = [f.px((f.x1, y))[1] for y, *_ in ends]
    for _ in range(12):
        for k in range(len(ys) - 1):
            if ys[k + 1] - ys[k] < 15:
                mid = (ys[k] + ys[k + 1]) / 2
                ys[k], ys[k + 1] = mid - 7.6, mid + 7.6
    for (y, color, name), at in zip(ends, ys):
        f.note((f.x1, y), name, color, offset=(8, at - f.px((f.x1, y))[1]), anchor="start")
    f.width += room


# ---- the overview

def one_weight(p, lang="en"):
    """A small network: every weight a thin gray line, w a thick orange one."""
    f = canvas(560, 236)
    columns = [(60, 4), (180, 5), (300, 4), (430, 1)]
    spots = [[(x, 118 + (k - (n - 1) / 2) * 44) for k in range(n)] for x, n in columns]
    chosen = (spots[2][0], spots[3][0])
    for left, right in zip(spots, spots[1:]):
        for a in left:
            for b in right:
                if (a, b) != chosen:
                    f.segment(a, b, "light", width=1.1)
    f.segment(*chosen, "orange", width=4.5)
    for column in spots:
        for q in column:
            f.point(q, color="gray", r=7)
    f.label(((chosen[0][0] + chosen[1][0]) / 2, (chosen[0][1] + chosen[1][1]) / 2), "w", "orange", offset=(6, -13), anchor="start")
    f.arrow((444, 118), (480, 118), "gray", width=1.6)
    f.note((487, 118), WORDS[lang]["answer"], "ink", anchor="start")
    return f


# ---- checkpoint 1: three measurements

def _dots(p, lang, size=(300, 200)):
    """The three measurements, with room for a turn beside them."""
    w0, s = p["w0"], p["s"]
    ys = p["measured"]
    room = 0.16 * (max(ys) - min(ys))
    f = Graph((w0 - 1.45 * s, w0 + 1.45 * s), (min(ys) - 1.4 * room, max(ys) + room), size, names=("$w$", WORDS[lang]["loss"]),
              xticks=[(w, _say(w)) for w in _places(p)], yticks=_levels(min(ys) - room, max(ys) + room))
    return f


def _places(p) -> list[F]:
    w0, s = _f(p["w0"]), _f(p["s"])
    return [w0 - s, w0, w0 + s]


def three_measurements(p, lang="en"):
    f = _dots(p, lang, (380, 200))
    for k, (w, y) in enumerate(zip(_places(p), p["measured"])):
        f.point((w, y), color="orange" if k == 1 else "ink", r=5 if k == 1 else 4)
    return f


def slope_and_turn(p, lang="en"):
    """Left: from neighbour to neighbour. Right: the line of this slope through the middle, and the turn with its fall."""
    e = _batch(p)
    (a, w0, c), (left, mid, right) = _places(p), map(_f, p["measured"])
    f = _dots(p, lang, (270, 210))
    up = 1 if right > left else -1
    f.segment((a, left), (c, right), "gray", width=1.4)
    f.arrow((a, left), (c, left), "orange", width=2.2)
    f.arrow((c, left), (c, right), "purple", width=2.2)
    f.note(((a + c) / 2, left), _say(e["run"]), "orange", offset=(0, 13 * up))
    f.note((c, (left + right) / 2), _say(e["rise"]), "purple", offset=(6, 0), anchor="start")
    for k, (w, y) in enumerate(zip((a, w0, c), (left, mid, right))):
        f.point((w, y), color="orange" if k == 1 else "ink", r=4.5 if k == 1 else 4)
    g = _dots(p, lang, (270, 210))
    line = lambda w: float(mid + e["slope"] * (F(w) - w0))
    g.curve(line, g.x0, g.x1, "blue", width=1.8)
    for w, y in ((a, left), (c, right)):
        g.point((w, y), color="light", r=3.6)
    end = (w0 + e["dw"], mid - _f(p["fall"]))
    g.arrow((w0, mid), (end[0], mid), "green", width=2.4)
    g.arrow((end[0], mid), end, "purple", width=2)
    g.note(((w0 + end[0]) / 2, mid), _say(e["dw"]), "green", offset=(0, -12))
    side = 1 if e["dw"] > 0 else -1
    g.note((end[0], (mid + end[1]) / 2), _say(-_f(p["fall"])), "purple", offset=(7 * side, 0), anchor="start" if side > 0 else "end")
    g.point((w0, mid), color="orange", r=4.5)
    return row(f, g, gap=34)


# ---- checkpoint 2: a score divided by a length

def one_score(p, lang="en"):
    """Two features, two weights, and the score at the end; the length is written, not its value."""
    words = WORDS[lang]
    f = canvas(520, 170)
    one, two, score = (150, 48), (150, 122), (330, 85)
    f.segment(one, score, "orange", width=4.5)
    f.segment(two, score, "gray", width=1.8)
    for q, name, v in ((one, "x_1", p["x1"]), (two, "x_2", p["x2"])):
        f.point(q, color="gray", r=7)
        f.label(q, f"{name} = {_say(v)}", "ink", offset=(-15, 0), anchor="end")
    f.label((240, 66), f"w = {_say(p['w0'])}", "orange", offset=(0, -17))
    f.label((240, 104), f"m = {_say(p['m'])}", "gray", offset=(0, 18))
    f.point(score, color="blue", r=9)
    f.arrow((344, 85), (384, 85), "gray", width=1.6)
    f.note((392, 77), words["divided"], "ink", anchor="start")
    f.note((392, 94), words["length"], "ink", anchor="start")
    f.arrow((452, 85), (486, 85), "gray", width=1.6)
    f.label((500, 85), "z", "blue")
    return f


def two_parts(p, lang="en"):
    """The score over w, and the two scores in which only one thing changes; all three meet at the weight of now."""
    e, w0 = _score(p), p["w0"]
    m, x1, x2, r, top = p["m"], p["x1"], p["x2"], float(e["length"]), float(e["top"])
    wide = 0.5 * r
    ways = [(lambda w: (x1 * w + x2 * m) / r, "orange", "top only", e["one"]), (lambda w: top / math.hypot(w, m), "purple", "length only", e["two"]),
            (lambda w: (x1 * w + x2 * m) / math.hypot(w, m), "blue", "both", e["whole"])]
    a, b = w0 - wide, w0 + wide
    ys = [way(w) for way, *_ in ways for w in (a, w0, b)]
    room = 0.12 * (max(ys) - min(ys))
    f = Graph((a, b), (min(ys) - room, max(ys) + room), (400, 250), names=("$w$", WORDS[lang]["z"]), xticks=[(w0, _say(w0))],
              yticks=_levels(min(ys) - room, max(ys) + room))
    f.segment((w0, f.y0), (w0, f.y1), "gray", width=1.1, dashed=True)
    ends = []
    for way, color, name, slope in ways:
        f.curve(way, a, b, color, width=2.6 if color == "blue" else 2)
        ends.append((way(b), color, WORDS[lang][name]))
    f.point((w0, top / r), color="ink", r=4.4)
    _names(f, ends, 80)
    return f


# ---- checkpoint 3: one example

def now_and_goal(p, lang="en"):
    """The probability of "yes" as a share of a bar, now and where it should be."""
    words, left, wide, high = WORDS[lang], 62, 360, 30
    f = canvas(left + wide + 14, 92)
    for y, name, q in ((6, "now", F(*p["now"])), (52, "goal", F(*p["goal"]))):
        cut = left + wide * float(q)
        f.note((left - 10, y + high / 2), words[name], "ink", anchor="end")
        f.polygon([(left, y), (cut, y), (cut, y + high), (left, y + high)], "blue", opacity=0.3, stroke=False)
        f.polygon([(cut, y), (left + wide, y), (left + wide, y + high), (cut, y + high)], "gray", opacity=0.12, stroke=False)
        f.polygon([(left, y), (left + wide, y), (left + wide, y + high), (left, y + high)], "gray", opacity=0, width=1)
        f.segment((cut, y), (cut, y + high), "ink", width=1.4)
        f.note(((left + cut) / 2, y + high / 2), f"{words['yes']} {q}" if cut - left > 60 else f"{q}" if cut - left > 26 else "", "ink")
        f.note(((cut + left + wide) / 2, y + high / 2), f"{words['no']} {1 - q}" if left + wide - cut > 60 else f"{1 - q}" if left + wide - cut > 26 else "", "gray")
    return f


def along_the_turn(p, lang="en"):
    """The probability over the turn of w: your turn arrives at the goal, the turn of the slip does not."""
    e, words = _example(p), WORDS[lang]
    x, dw, slip = p["x"], e["turn"], float(e["slip"])
    z = math.log(e["before"])
    way = lambda t: 1 / (1 + math.exp(-z - x * t))
    far = 0.35 * abs(dw)
    a, b = min(0, dw) - far, max(0, dw) + far
    f = Graph((a, b), (0, 1), (430, 220), names=(words["turn"], words["p"]), xticks=[(0, "0"), (dw, _say(e["dw"]))],
              yticks=[(q, str(q)) for q in (e["now"], e["goal"])] + [(v, str(v)) for v in (0, 1) if min(abs(v - e["now"]), abs(v - e["goal"])) > 0.08],
              lines=False)
    f.segment((a, e["goal"]), (b, e["goal"]), "gray", width=1.2, dashed=True)
    f.segment((a, e["now"]), (b, e["now"]), "gray", width=1.2, dashed=True)
    f.curve(way, a, b, "blue", width=2.4)
    f.segment((dw, 0), (dw, e["goal"]), "green", width=1.4, dashed=True)
    f.segment((slip, 0), (slip, way(slip)), "red", width=1.4, dashed=True)
    f.point((0, e["now"]), color="orange", r=5)
    f.point((dw, e["goal"]), color="green", r=5)
    f.point((slip, way(slip)), color="red", r=4)
    return f


# ---- checkpoints 4 and 5: the loss on all the data

def two_ranges(p, lang="en"):
    """The two ranges as bars over the values of w, and the weight of now."""
    lo, hi = p["wide"]
    left, step = 104, min(62.0, 400 / (hi - lo + 1))
    at = lambda w: left + (w - lo + 0.5) * step
    f = canvas(at(hi) + step / 2 + 10, 128)
    for y, key in ((26, "narrow"), (60, "wide")):
        a, b = p[key]
        f.note((left - 8, y + 11), WORDS[lang][key], "ink", anchor="end")
        f.polygon([(at(a), y), (at(b), y), (at(b), y + 22), (at(a), y + 22)], "gray", opacity=0.3, width=1)
    f.segment((left, 98), (at(hi) + step / 2, 98), "gray", width=1.2)
    for w in range(lo, hi + 1):
        f.segment((at(w), 94), (at(w), 102), "gray", width=1.2)
        f.note((at(w), 114), _say(w), "ink")
    f.segment((at(p["w0"]), 18), (at(p["w0"]), 102), "orange", width=2.6)
    f.note((at(p["w0"]), 9), f"$w$ = {_say(p['w0'])}", "orange")
    return f


def whole_curve(p, lang="en"):
    """The loss over the wide range: both turning points, the ends of both ranges, and the lowest loss of each."""
    v, h = _turns(p)
    lo, hi = p["wide"]
    ends = sorted({*p["narrow"], *p["wide"]})
    best = min(p["wide"], key=lambda w: _loss(p, w))
    top = max(float(_loss(p, w)) for w in (h, lo, hi))
    f = Graph((lo - 0.25, hi + 0.25), (0, 1.1 * top), (440, 240), names=("$w$", WORDS[lang]["loss"]),
              xticks=[(w, _say(w)) for w in range(lo, hi + 1)], yticks=_levels(0, 1.1 * top, 4), lines=False)
    f.segment((lo - 0.25, _loss(p, v)), (hi + 0.25, _loss(p, v)), "gray", width=1.1, dashed=True)
    for w in ends:
        f.segment((w, 0), (w, _loss(p, w)), "gray", width=1.2, dashed=True)
    f.curve(lambda w: float(_loss(p, w)), lo, hi, "blue", width=2.4)
    for w in (v, h):
        f.tangent((w, _loss(p, w)), 0, "green", length=52, width=2)
    for w in ends:
        f.point((w, _loss(p, w)), color="green" if w == best else "ink", r=5.4 if w == best else 3.6)
    f.point((v, _loss(p, v)), color="green", r=5.4)
    f.point((h, _loss(p, h)), color="green", hollow=True, r=4)
    f.point((p["w0"], _loss(p, _f(p["w0"]))), color="orange", r=4.6)
    return f


def _window(p, lang, more=(), size=(430, 220), ticks=True):
    """The loss around the step, from a little before it to a little behind it."""
    w0, w1 = p["w0"], float(_f(p["w0"]) + _f(p["step"]))
    e = abs(p["step"])
    a, b = min(w0, w1) - 0.35 * e, max(w0, w1) + 0.35 * e
    ys = [float(_loss(p, a + (b - a) * k / 20)) for k in range(21)] + [float(y) for y in more]
    room = 0.1 * (max(ys) - min(ys))
    f = Graph((a, b), (min(ys) - 1.6 * room, max(ys) + room), size, names=("$w$", WORDS[lang]["loss"]),
              xticks=[(w0, _say(p["w0"])), (w1, _say(_f(p["w0"]) + _f(p["step"])))], yticks=_levels(min(ys) - 1.6 * room, max(ys) + room))
    f.curve(lambda w: float(_loss(p, w)), a, b, "blue", width=2.4)
    return f, w1


def your_step(p, lang="en"):
    """The brief of 5: the curve near the weight, where the step starts, and the w where it ends."""
    f, w1 = _window(p, lang)
    f.segment((w1, f.y0), (w1, f.y1), "gray", width=1.3, dashed=True)
    y = float(_loss(p, _f(p["w0"])))
    f.point((p["w0"], y), color="orange", r=5)
    level = f.y0 + 0.07 * (f.y1 - f.y0)
    f.arrow((p["w0"], level), (w1, level), "orange", width=2)
    return f


def line_and_parabola(p, lang="en"):
    """The after page of 5. Left: the curve, the line and the parabola from the weight of now, and the reach. Right: the end of
    the step, enlarged, with what each of the three says there."""
    L, g, c = map(float, _near(p))
    w0, w1, e = p["w0"], float(_f(p["w0"]) + _f(p["step"])), p["step"]
    line = lambda w: L + g * (w - w0)
    bent = lambda w: line(w) + c / 2 * (w - w0) ** 2
    true = lambda w: float(_loss(p, w))
    ways = ((line, "orange", 2.0), (true, "blue", 2.4), (bent, "purple", 1.8))
    f, _ = _window(p, lang, more=(line(w1 + 0.35 * e),), size=(330, 250))
    f.segment((w1, f.y0), (w1, f.y1), "gray", width=1.2, dashed=True)
    for way, color, width in ways:
        f.curve(way, f.x0, f.x1, color, width=width)
    f.point((w0, L), color="orange", r=5)
    side, reach, level = 1 if e > 0 else -1, math.sqrt(2 * p["limit"] / c), f.y0 + 0.06 * (f.y1 - f.y0)
    f.arrow((w0, level), (max(f.x0, min(f.x1, w0 + side * reach)), level), "green", width=2.2)
    f.note((w0, level), WORDS[lang]["reach"], "green", offset=(-7 * side, 0), anchor="end" if side > 0 else "start")
    a, b = w1 - 0.07 * abs(e), w1 + 0.07 * abs(e)
    ys = [way(w) for way, *_ in ways for w in (a, w1, b)]
    room = 0.1 * (max(ys) - min(ys))
    h = Graph((a, b), (min(ys) - room, max(ys) + room), (170, 250), names=("$w$", WORDS[lang]["loss"]), xticks=[(w1, _say(_f(w0) + _f(e)))], yticks=())
    h.segment((w1, h.y0), (w1, h.y1), "gray", width=1.2, dashed=True)
    for way, color, width in ways:
        h.curve(way, a, b, color, width=width)
        h.point((w1, way(w1)), color=color, r=4)
    _names(h, [(way(b), color, f"{way(w1):.5f}".rstrip("0")) for way, color, _ in ways], 48)
    return row(f, h, gap=26)


# ---- numbers and formulas the pages need that the variant does not hold

def _batch(p) -> dict:
    left, mid, right = map(_f, p["measured"])
    s = _f(p["s"])
    slope = (right - left) / (2 * s)
    return {"run": 2 * s, "rise": right - left, "slope": slope, "dw": -_f(p["fall"]) / slope, "left": (mid - left) / s, "right": (right - mid) / s}


def _score(p) -> dict:
    w, m = _f(p["w0"]), _f(p["m"])
    square = w * w + m * m
    r = F(math.isqrt(square.numerator), math.isqrt(square.denominator))
    assert r * r == square
    top = p["x1"] * w + p["x2"] * m
    one, two = p["x1"] / r, -top * w / r**3
    return {"length": r, "top": top, "one": one, "two": two, "whole": one + two, "slip": -top / (2 * r**3)}


def _example(p) -> dict:
    now, goal, x, target = F(*p["now"]), F(*p["goal"]), _f(p["x"]), 1 if p["answer"] == "yes" else 0
    before, after = now / (1 - now), goal / (1 - goal)
    turn = math.log(after / before) / float(x)
    return {"now": now, "goal": goal, "target": target, "before": before, "after": after, "times": after / before, "pull": now - target,
            "dL": (now - target) * x, "turn": turn, "dw": f"{turn:.4f}", "slip": (goal - now) / x}


def _say(x) -> str:
    """A number for a drawing: a short decimal, or a text, with a real minus sign."""
    return (x if isinstance(x, str) else _dec(x if isinstance(x, F) else _f(x))).replace("-", MINUS)


def _dec(x, places=6) -> str:
    """A fraction that is a short decimal, as one: 1.234, -0.09, 2."""
    x = F(x)
    s = f"{float(x):.{places}f}".rstrip("0").rstrip(".")
    assert F(s) == x, x
    return s


def _round(x) -> tuple[str, bool]:
    """A number as the form wants it, and whether that is exact: up to six decimal places when they are all of it, else four."""
    x = F(x)
    if (x * 10**5).denominator == 1:
        return _dec(x), True
    return f"{float(x):.4f}", False


def _is(x) -> str:
    """"= 0.25" or "\\approx 0.3333"."""
    s, exact = _round(x)
    return f"{'=' if exact else chr(92) + 'approx'} {s}"


def _root(x) -> str:
    """The square root of a fraction, like `_is`: "= 0.25" when it is a fraction itself."""
    up, down = math.isqrt(x.numerator), math.isqrt(x.denominator)
    return _is(F(up, down)) if up * up == x.numerator and down * down == x.denominator else rf"\approx {math.sqrt(x):.4f}"


def _tex(x) -> str:
    x = F(x)
    sign, x = "-" if x < 0 else "", abs(x)
    return sign + (str(x.numerator) if x.denominator == 1 else rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}")


def _par(s: str) -> str:
    """A negative number in brackets, for a place inside a formula."""
    return f"({s})" if s.startswith("-") else s


def _sum(terms) -> str:
    """A sum of (coefficient, letters), without the terms that are 0: 65 - 20w + 19w^2."""
    out = ""
    for k, letters in terms:
        if k:
            size = f"{abs(k)}" if abs(k) != 1 or not letters else ""
            out += (" - " if k < 0 else " + ") + size + letters if out else ("-" if k < 0 else "") + size + letters
    return out


def show(p, lang="en"):
    """The numbers of each checkpoint's pages, under its number."""
    if p is None:
        return {}
    N, A, B, C, D = (p[k] for k in ("N", "A", "B", "C", "D"))
    b, u, x, (v, h) = _batch(p), _score(p), _example(p), _turns(p)
    L, g, c = _near(p)
    w0, e, limit = _f(p["w0"]), _f(p["step"]), _f(p["limit"])
    line, par, true = L + g * e, L + g * e + c * e**2 / 2, _loss(p, w0 + e)
    slip, reach = line + c * e**2, math.sqrt(2 * limit / c)
    low, best = _loss(p, v), min(p["wide"], key=lambda w: _loss(p, w))
    # what the pages say on every variant
    assert b["left"] < b["slope"] < b["right"] and b["slope"] * b["dw"] < 0 and abs(b["dw"]) < _f(p["s"])
    assert (x["dL"] < 0) == (x["turn"] > 0) and abs(x["slip"]) < abs(x["turn"])
    assert min(_loss(p, w) for w in p["narrow"]) > low > _loss(p, best) > 0
    assert (w0 - h) * (v - h) > 0 > (best - h) * (v - h) and best not in p["narrow"]      # the hump is between the weight and that end
    assert (v - w0) * e > 0 and c > 0 and line < true < L and slip > true and 3 * abs(par - true) <= true - line and abs(e) > reach
    side, root = 1 if A > 0 else -1, 2 * math.isqrt(B * B - 3 * A * C)     # of the quadratic, with a number above 0 in front of w^2
    assert {F(-2 * B * side + r, 6 * abs(A)) for r in (root, -root)} == {v, h}
    curve = rf"\frac{{{_sum([(N, ''), (C, 'w'), (B, 'w^2'), (A, 'w^3')])}}}{{{D}}}"
    ws, table = [_dec(w) for w in _places(p)], lambda w: _round(_loss(p, w))[0]
    return {
        "one": {
            "ws": ws, "first": _par(ws[0]), "losses": [_dec(_f(y)) for y in p["measured"]], "run": _dec(b["run"]), "rise": _dec(b["rise"]),
            "slope": _dec(b["slope"]), "dw": _dec(b["dw"]), "climbs": b["slope"] > 0},
        "two": {
            "sum": " + ".join(rf"{_par(_dec(_f(f)))} \cdot {_par(_dec(_f(w)))}" for f, w in ((p["x1"], p["w0"]), (p["x2"], p["m"]))),
            "top": _dec(u["top"]), "top_par": _par(_dec(u["top"])), "w_par": _par(_dec(w0)), "length": _dec(u["length"]),
            "one": _dec(u["one"]), "two": _dec(u["two"]), "whole": _dec(u["whole"]), "slip": _is(u["slip"]),
            "kind": "same" if u["one"] * u["two"] > 0 else "part" if abs(u["two"]) < abs(u["one"]) else "more"},
        "three": {
            "p": _tex(x["now"]), "q": _tex(x["goal"]), "loss": r"-\ln p" if x["target"] else r"-\ln(1 - p)", "target": x["target"], "more": x["times"] > 1, "up": x["turn"] > 0,
            "x": _par(_dec(_f(p["x"]))), "pull": _tex(x["pull"]), "dL": _is(x["dL"]), "before": _tex(x["before"]), "after": _tex(x["after"]),
            "times": _tex(x["times"]), "dw": x["dw"], "slip": _is(x["slip"])},
        "four": {
            "L": curve, "slope": rf"\frac{{{_sum([(C, ''), (2 * B, 'w'), (3 * A, 'w^2')])}}}{{{D}}}", "valley": _tex(v), "hump": _tex(h),
            "formula": rf"\frac{{{-2 * B * side} \pm {root}}}{{{6 * abs(A)}}}", "roots": [_tex(w) for w in sorted((v, h))],
            "valley_right": v > h, "narrow": [table(w) for w in p["narrow"]],
            "wide": [table(w) for w in p["wide"]], "low_end": best == p["wide"][0], "in_valley": _dec(low), "lowest": _dec(_loss(p, best))},
        "five": {
            "L": curve, "step": _par(_dec(e)), "w1": _dec(w0 + e), "value": _dec(L), "slope": _dec(g), "bend": _dec(c),
            "bend_at": rf"\frac{{{_sum([(2 * B, ''), (6 * A, 'w')])}}}{{{D}}}", "slope_term": ("+ " if g > 0 else "- ") + _dec(abs(g)), "line": _dec(line), "par": _dec(par), "true": _dec(true), "miss": _dec(abs(par - true)), "slip": _dec(slip), "reach": _root(2 * limit / c)}}
