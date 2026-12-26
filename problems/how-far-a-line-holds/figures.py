"""Figures of how-far-a-line-holds (D-020).

One colour for one role on every page: blue is the curve; orange the straight line and what it leads to;
purple the parabola; teal the slope of the curve; green what is missing between one of them and the curve, or a reach that a field asked
for, on after pages only; red the largest error allowed; gray are guides.

Briefs draw the givens only: the curve, the point where the sampler stands, the noise level where the step
ends. The tangent of the variant, its landing, the parabola and the reaches are drawn on after pages. The
brief on the reach shows what the word means, on a curve and with a step that belong to no variant.

The noise level runs to the right, as on any axis, so the sampler moves to the left.
"""
import math
from fractions import Fraction as F

from draw import Graph, row

WORDS = {
    "en": {"noise": "noise level $t$", "grey": "grey value", "slope": "slope", "curve": "curve", "line": "line",
           "steps": "two steps", "parabola": "parabola", "here": "sampler", "end": "end of the step", "reach": "reach",
           "limit": "limit", "size": "size of $u$", "error": "relative error", "formula": "formula",
           "three": "three parts", "eight": "eight parts", "allowed": "allowed", "gap": "gap", "falls": "the noise falls"},
    "vi": {"noise": "mức nhiễu $t$", "grey": "giá trị xám", "slope": "độ dốc", "curve": "đường cong", "line": "đường thẳng",
           "steps": "hai bước", "parabola": "parabol", "here": "bộ lấy mẫu", "end": "cuối bước", "reach": "tầm",
           "limit": "giới hạn", "size": "độ lớn của $u$", "error": "sai số tương đối", "formula": "công thức",
           "three": "3 số hạng", "eight": "8 số hạng", "allowed": "cho phép", "gap": "khoảng hở", "falls": "nhiễu giảm dần"},
}
OPEN = {"s": 40, "c": 1.5, "m": 60, "t0": 90, "t1": 30}   # the pixel of the overview; no variant has it


# ---- the pixel, in fractions

def _exact(p):
    """The numbers of the variant, and everything the pages say about its step."""
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c, limit = F(*p["c"]), F(*p["limit"])
    r0, r1 = math.isqrt(t0 * t0 + s * s), math.isqrt(t1 * t1 + s * s)
    assert r0 * r0 == t0 * t0 + s * s and r1 * r1 == t1 * t1 + s * s
    step = t0 - t1
    e = {"s": s, "t0": t0, "t1": t1, "m": m, "c": c, "limit": limit, "r0": r0, "r1": r1, "step": step}
    e["x0"], e["x1"] = m + c * r0, m + c * r1
    e["slope"], e["slope1"] = c * F(t0, r0), c * F(t1, r1)
    e["bend"], e["bend1"] = c * F(s * s, r0**3), c * F(s * s, r1**3)
    e["line"] = e["x0"] - e["slope"] * step
    e["miss"] = e["x1"] - e["line"]
    e["adds"] = e["bend"] / 2 * step**2
    e["miss2"] = e["miss"] - e["adds"]
    e["early"], e["late"] = (math.sqrt(2 * limit / abs(b)) for b in (e["bend"], e["bend1"]))
    return e


def _curve(e):
    return lambda t: float(e["m"]) + float(e["c"]) * math.hypot(t, e["s"])


def _nice(span: float, about: int) -> float:
    """A round step that cuts `span` into about this many pieces."""
    raw = span / about
    ten = 10 ** math.floor(math.log10(raw))
    return min((k * ten for k in (1, 2, 5, 10)), key=lambda k: abs(math.log(k / raw)))


def _levels(low: float, high: float, about: int = 5) -> list:
    """Round numbers from low to high."""
    step = _nice(high - low, about)
    return [k * step for k in range(math.ceil(low / step - 1e-9), math.floor(high / step + 1e-9) + 1)]


def _pixel(e, lang, size=(420, 210), ticks=True, below=0.12, hold=()):
    """The curve of the pixel from noise level 0 to a little above the start, with t1 and t0 on the axis.
    `below` is the room under the curve, as a share of its height; `hold` are grey values that must be in the frame."""
    x, end = _curve(e), e["t0"] * 1.12
    low, high = min(x(0), x(end), *hold), max(x(0), x(end), *hold)
    height = high - low
    f = Graph((0, end), (low - below * height, high + 0.12 * height), size, names=(WORDS[lang]["noise"], WORDS[lang]["grey"]),
              xticks=(0, e["t1"], e["t0"]) if ticks else (0, e["t0"]), yticks=_levels(low, high))
    f.curve(x, 0, end, "blue", width=2.2)
    return f


# ---- the overview

def straight_steps(p, lang="en"):
    """A pixel's curve, and a sampler that goes down it in two long steps, each along the slope where it stands."""
    f = _pixel(OPEN, lang, (470, 250), ticks=False, below=0.4)
    y = _curve(OPEN)(OPEN["t0"])
    for t, after in ((OPEN["t0"], OPEN["t1"]), (OPEN["t1"], 0)):
        slope = (y - OPEN["m"]) * t / (t * t + OPEN["s"] ** 2)      # the slope of the pixel's path through this point
        land = y - slope * (t - after)
        f.arrow((t, y), (after, land), "orange", width=2.2)
        f.point((t, y), color="orange", r=4.5)
        y = land
    f.note((34, _curve(OPEN)(34)), WORDS[lang]["curve"], "blue", offset=(-6, -12), anchor="end")
    f.note((52, 156), WORDS[lang]["steps"], "orange", offset=(12, 14), anchor="start")
    f.arrow((86, 100), (56, 100), "gray", width=1.4)
    f.note((71, 100), WORDS[lang]["falls"], "gray", offset=(0, -11))
    return f


# ---- one step

def your_curve(p, lang="en"):
    """The brief of 1: the curve, where the sampler stands, and the noise level where the step ends."""
    e = _exact(p)
    f, up = _pixel(e, lang), e["c"] > 0
    f.segment((e["t1"], f.y0), (e["t1"], f.y1), "gray", width=1.3, dashed=True)
    f.point((e["t0"], e["x0"]), color="orange", r=5)
    f.note((e["t0"], e["x0"]), WORDS[lang]["here"], "orange", offset=(-10, -8 if up else 10), anchor="end")
    room = e["t1"] * f.sx > 14 + 5.8 * len(WORDS[lang]["end"])       # left of the dashed line, before the axis
    f.note((e["t1"], f.y1 if up else f.y0), WORDS[lang]["end"], "gray", offset=(-7 if room else 7, 9 if up else -9),
           anchor="end" if room else "start")
    return f


def _landing(e, lang, parabola: bool, size):
    """The end of the step, enlarged: the last piece of the curve, of the line and, if asked, of the parabola,
    and to the left of them how far each of the two is from the curve."""
    x, t0, t1, wide = _curve(e), e["t0"], e["t1"], 0.12 * e["step"]
    line = lambda t: float(e["x0"] + e["slope"] * (F(t) - t0))
    bent = lambda t: line(t) + float(e["bend"]) / 2 * (t - t0) ** 2
    ways = [(line, "orange", e["miss"])] + ([(bent, "purple", e["miss2"])] if parabola else [])
    a, b, x1 = t1 - (0.95 if parabola else 0.6) * wide, t1 + wide, float(e["x1"])
    low, high = min(x1, x(b), line(t1), line(b)), max(x1, x(b), line(t1), line(b))
    room = 0.12 * (high - low)
    f = Graph((a, b), (low - room, high + room), size, names=(WORDS[lang]["noise"], WORDS[lang]["grey"]), xticks=(t1,),
              yticks=_levels(low - room, high + room))
    f.curve(x, t1, b, "blue", width=2.4)
    for i, (way, color, miss) in enumerate(ways):
        f.curve(way, t1, b, color, width=2.2)
        at = t1 - (0.52 if parabola and i == 0 else 0.16) * wide
        for y in (x1, way(t1)):
            f.segment((at, y), (t1, y), "gray", width=1, dashed=True)
        f.segment((at, way(t1)), (at, x1), "green", width=3)
        f.note((at, (way(t1) + x1) / 2), _num(abs(miss)), "green", offset=(-7, 0), anchor="end")
        f.point((t1, way(t1)), color=color, r=4)
    f.point((t1, x1), color="blue", r=4)
    return f


def one_step(p, lang="en"):
    """The after page of 1: the step along the tangent, and its end enlarged, with the miss."""
    e = _exact(p)
    f = _pixel(e, lang, (330, 230), hold=[float(e["line"])])
    f.arrow((e["t0"], e["x0"]), (e["t1"], e["line"]), "orange", width=2.2)
    f.point((e["t0"], e["x0"]), color="orange", r=4.5)
    return row(f, _landing(e, lang, False, (220, 230)), gap=30)


# ---- the parabola

def slope_everywhere(p, lang="en"):
    """The brief of 2: the curve and, beside it, its slope at every noise level, which is a curve again."""
    e = _exact(p)
    f, end = _pixel(e, lang, (300, 190)), e["t0"] * 1.12
    slope = lambda t: float(e["c"]) * t / math.hypot(t, e["s"])
    at, far = float(e["slope"]), slope(end) * 1.12
    g = Graph((0, end), (0, far) if at > 0 else (far, 0), (300, 190), names=(WORDS[lang]["noise"], WORDS[lang]["slope"]),
              xticks=(0, e["t1"], e["t0"]), yticks=(0, at))
    g.curve(slope, 0, end, "teal", width=2.2)
    f.point((e["t0"], e["x0"]), color="orange", r=4.5)
    g.point((e["t0"], at), color="orange", r=4.5)
    return row(f, g, gap=30)


def two_misses(p, lang="en"):
    """The after page of 2: the end of the step, enlarged, with what is missing after the line and after the parabola."""
    return _landing(_exact(p), lang, True, (430, 270))


# ---- the reach

def what_reach_means(p, lang="en"):
    """The brief of 3: the line and the parabola from one point, and the step at which they are the limit
    apart. The curve is nobody's: the axes have no numbers."""
    up = p["c"][0] > 0
    sign, h = 1 if up else -1, 7.2
    line = lambda t: sign * 0.55 * t
    bent = lambda t: line(t) + sign * 0.026 * (t - 10) ** 2
    f = Graph((0, 11), (-0.4, 7) if up else (-7.6, 0), (430, 220), names=(WORDS[lang]["noise"], WORDS[lang]["grey"]))
    at, base = 10 - h, f.y0
    level = base + 0.5
    for t in (at, 10):
        f.segment((t, base), (t, line(t)), "gray", width=1.1, dashed=True)
    f.segment((10, line(10)), (0, line(0)), "orange", width=2.2)
    f.curve(bent, 0, 10, "purple", width=2.2)
    f.segment((at, line(at)), (at, bent(at)), "red", width=3)
    f.note((at, (line(at) + bent(at)) / 2), WORDS[lang]["limit"], "red", offset=(-9, 7 * sign), anchor="end")
    f.arrow((10, level), (at, level), "ink", width=1.8)
    f.note((10 - h / 2, level), WORDS[lang]["reach"], "ink", offset=(0, -10))
    f.point((10, line(10)), color="orange", r=5)
    f.note((5.6, line(5.6)), WORDS[lang]["line"], "orange", offset=(6, 14 * sign), anchor="start")
    f.note((5.6, bent(5.6)), WORDS[lang]["parabola"], "purple", offset=(-4, -14 * sign), anchor="end")
    return f


def _walk(e) -> list:
    """The noise levels at which the sampler stands when every step is as long as its reach."""
    t, out = float(e["t0"]), [float(e["t0"])]
    while t > 0:
        t -= math.sqrt(2 * e["limit"] / abs(e["c"]) * math.hypot(t, e["s"]) ** 3) / e["s"]
        out.append(max(t, 0.0))
    return out


def shrinking_steps(p, lang="en"):
    """The after page of 3: the whole way down, each step as long as the reach where it starts. The last one is
    cut at noise level 0, so it has no number."""
    e = _exact(p)
    f, x, stops = _pixel(e, lang, (470, 250), ticks=False, below=0.34), _curve(e), _walk(e)
    y = f.y0 + 0.07 * (f.y1 - f.y0)
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        f.segment((a, f.y0), (a, x(a)), "light", width=1.1)
        f.point((a, x(a)), color="orange", r=3.6)
        f.arrow((a, y), (b, y), "green", width=1.8)
        if i < len(stops) - 2 and (a - b) * f.sx > 24:
            f.note(((a + b) / 2, y), f"{a - b:.1f}", "green", offset=(0, -11))
    return f


# ---- the gap in code

def the_gap(p, lang="en"):
    """The brief of 4: e^u, its line 1 + u, and the gap between them at one u."""
    f = Graph((-2, 1.5), (-1, 4.5), (400, 230), names=("$u$", ""), xticks=(-2, -1, 0, 1), yticks=(0, 1, 2, 3, 4))
    f.curve(math.exp, -2, 1.5, "blue", width=2.2)
    f.segment((-2, -1), (1.5, 2.5), "orange", width=2.2)
    for u in (1.2, -1.4):
        f.segment((u, 1 + u), (u, math.exp(u)), "green", width=3)
    f.note((-1.4, (math.exp(-1.4) - 0.4) / 2), WORDS[lang]["gap"], "green", offset=(-7, 2), anchor="end")
    f.label((0.62, math.exp(0.62)), "e^u", "blue", offset=(-10, -10), anchor="end")
    f.note((0.45, 1.45), "$1 + u$", "orange", offset=(12, 12), anchor="start")
    return f


def _gap(u: float) -> float:
    """e^u - 1 - u to full precision, for u of size below 1."""
    total = 0.0
    for k in range(24, 1, -1):
        total = total * u + 1 / math.factorial(k)
    return total * u * u


def _formula_errors() -> list:
    """The largest relative error of the plain formula near sizes of u spread over the axis, as (log10 u, log10 error)."""
    import random
    rng, out = random.Random(4), []
    for i in range(46):
        at = -6 + 6 * i / 45
        worst = 0.0
        for _ in range(200):
            u = 10 ** (at + rng.uniform(-0.06, 0.06)) * rng.choice((-1, 1))
            worst = max(worst, abs(math.exp(u) - 1 - u - _gap(u)) / _gap(u))
        out.append((at, math.log10(worst)))
    return out


def _parts_error(u: float, parts: int) -> float:
    """The relative error of so many parts, u^2/2 the first, at size u: what is left out, on the worse side of 0."""
    worst = 0.0
    for x in (u, -u):
        left = 0.0
        for k in range(40, parts + 1, -1):
            left = left * x + 1 / math.factorial(k)
        worst = max(worst, abs(left * x ** (parts + 2)) / _gap(x))
    return worst


def where_to_change(p, lang="en"):
    """The after page of 4: how wrong the formula and the parts are, by the size of u, in powers of ten."""
    ten = lambda n: f"$10^{{{n}}}$".replace("-", "\u2212") if n else "1"
    f = Graph((-6, 0), (-16, 0), (470, 260), names=(WORDS[lang]["size"], WORDS[lang]["error"]),
              xticks=[(n, ten(n)) for n in range(-6, 1)], yticks=[(n, ten(n)) for n in (-15, -10, -5, 0)])
    f.segment((-6, -10), (0, -10), "red", width=1.6, dashed=True)
    f.curve(_formula_errors(), color="orange", width=2.2)
    for parts in (3, 8):
        f.curve(lambda x, n=parts: max(-16.0, math.log10(_parts_error(10**x, n))), _where(parts, -16), 0, "purple", width=2.2)
    f.note((-4.9, -5.4), WORDS[lang]["formula"], "orange", offset=(8, -8), anchor="start")
    f.note((_where(3, -13), -13), WORDS[lang]["three"], "purple", offset=(-14, 0), anchor="end")
    f.note((_where(8, -13), -13), WORDS[lang]["eight"], "purple", offset=(8, 0), anchor="start")
    f.note((-6, -10), WORDS[lang]["allowed"], "red", offset=(6, 11), anchor="start")
    return f


def _where(parts: int, error: float) -> float:
    """log10 of the size of u at which so many parts are wrong by 10^error."""
    lo, hi = -7.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if _parts_error(10**mid, parts) < 10.0**error else (lo, mid)
    return lo


# ---- numbers and formulas the pages need that the variant does not hold

def _num(x) -> str:
    """A fraction that is a short decimal, as one: 1.234, -0.09, 2."""
    x = F(x)
    s = f"{float(x):.6f}".rstrip("0").rstrip(".")
    assert F(s) == x, x
    return s


def _dec(v) -> str:
    """Four decimal places, as the form wants them."""
    return f"{float(v):.4f}"


def _five(x) -> str:
    """The size of x with five digits that count: with them, the formula of the page gives the reach beside it."""
    return f"{abs(float(x)):.5g}"


def _tex(x) -> str:
    x = F(x)
    sign, x = "-" if x < 0 else "", abs(x)
    return sign + (str(x.numerator) if x.denominator == 1 else rf"\frac{{{x.numerator}}}{{{x.denominator}}}")


def _par(s: str) -> str:
    """A negative number in brackets, for a place inside a formula."""
    return f"({s})" if s.startswith("-") else s


def _factor(c) -> str:
    """The factor c in front of something: nothing for 1, a minus for -1, else a small fraction."""
    size = abs(c)
    return ("-" if c < 0 else "") + ("" if size == 1 else rf"\tfrac{{{size.numerator}}}{{{size.denominator}}}")


def _after(c, r: int) -> str:
    """c times r, as it stands behind another number: "+ 60", "- 3/2 · 45"."""
    front = _factor(abs(c))
    return ("+ " if c > 0 else "- ") + (rf"{front} \cdot {r}" if front else f"{r}")


def _wrap(x) -> str:
    """A fraction inside a product, with tall brackets when it is negative."""
    return rf"\left({_tex(x)}\right)" if x < 0 else _tex(x)


def show(p, lang="en"):
    e = _exact(p)
    s, t0, t1, c, limit, step = (e[k] for k in ("s", "t0", "t1", "c", "limit", "step"))
    size, front = abs(c), _factor(c)
    dot = front + r" \cdot " if size != 1 else front       # c times a number: "3/2 · 40", "-40", "40"
    early, late = e["early"], e["late"]
    over = abs(e["adds"]) / limit                          # how many times too much the parabola's part is
    short = step / over                                    # the slip of 3: the step shortened as many times
    really = float(size) * (math.hypot(t0 - early, s) - e["r0"] + t0 / e["r0"] * early)
    assert float(limit) < really < 1.5 * float(limit) and abs((step / early) ** 2 - float(over)) < 1e-9
    assert abs(e["miss2"]) < abs(e["miss"]) / 2 and 2 * abs(e["adds"]) > abs(e["miss"])
    return {"show": {
        "curve": f"{e['m']} {'+' if c > 0 else '-'} {_factor(size)}\\sqrt{{t^2 + {s}^2}}",
        "darker": c > 0, "step": step, "r0": e["r0"], "r1": e["r1"], "front": front, "dot": dot,
        "signed_r0": _after(c, e["r0"]), "signed_r1": _after(c, e["r1"]), "bend_par": _wrap(e["bend"]),
        "x0": _num(e["x0"]), "x1": _num(e["x1"]), "slope": _num(e["slope"]), "slope_par": _par(_num(e["slope"])),
        "line": _num(e["line"]), "miss": _num(e["miss"]), "miss_size": _num(abs(e["miss"])),
        "up": _num(e["line"] + 2 * e["slope"] * step),                       # where the slip of 1 lands
        "bend": _tex(e["bend"]), "adds": _num(e["adds"]), "adds_par": _par(_num(e["adds"])), "adds_size": _num(abs(e["adds"])),
        "miss2": _num(e["miss2"]), "miss2_size": _num(abs(e["miss2"])), "twice": _num(2 * abs(e["adds"])),
        "limit": _num(limit), "one": limit == 1, "two_limits": _num(2 * limit), "size": "" if size == 1 else rf"{_tex(size)} \cdot ",
        "bend_size": _tex(abs(e["bend"])), "bend1_size": _five(e["bend1"]), "bend0_size": _five(e["bend"]),
        "early": _dec(early), "late": _dec(late), "early_short": f"{early:.1f}", "ratio": f"{step / early:.2f}",
        "over": _num(over), "short": _dec(short), "short_part": f"{float(limit / over):.2f}", "really": f"{really:.2f}",
    }}
