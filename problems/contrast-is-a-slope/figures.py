"""Figures of contrast-is-a-slope (D-020).

One colour for one role on every page: blue is the tone curve; orange a change in the photo (along x);
purple the change on the screen (along y); green the straight line that the derivative gives, and the
grey a field asked for, on after pages only; gray are guides (the dashed line on which a curve changes
nothing, frames). Greys are data: patches and the ramps along
the axes are filled with the grey they stand for, black to white.

Briefs draw the givens only: the entries of the table, the curve, the grey asked about and its step.
The slope, the tangent and the height b are drawn on after pages.
"""
import math
from fractions import Fraction

from draw import GRID, Plane, canvas, grey, row

OPEN = 0.9            # the curve of the overview; no variant has this size
PLANK, SKY = (0.10, 0.18), (0.86, 0.94)  # the greys of its photo: two for the door, two for the sky
IDENTITY = "#9ca3af"
WORDS = {
    "en": {"photo": "photo", "screen": "screen", "in the photo": "in the photo", "on the screen": "on the screen",
           "apart": "{} apart", "slope": "slope", "smaller": "smaller", "larger": "larger"},
    "vi": {"photo": "ảnh gốc", "screen": "màn hình", "in the photo": "trong ảnh gốc", "on the screen": "trên màn hình",
           "apart": "chênh nhau {}", "slope": "độ dốc", "smaller": "nhỏ dần", "larger": "lớn dần"},
}


# ---- arithmetic: f(x) = x + a x (1 - x), in fractions

def _f(a, x):
    return x + a * x * (1 - x)


def _exact(p):
    return {k: Fraction(str(p[k])) for k in ("a", "x0", "x1", "k")}


def _slope(a, x, h=0):
    return 1 + a * (1 - 2 * x - h)


def _dec(x) -> str:
    """A fraction that is a short decimal, as one: 1.234, -0.09, 2."""
    x = Fraction(x)
    s = f"{float(x):.6f}".rstrip("0").rstrip(".")
    assert Fraction(s) == x, x
    return s


def _tex(x) -> str:
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else rf"\frac{{{x.numerator}}}{{{x.denominator}}}"


# ---- shared pieces

def _shade(v: float) -> str:
    return grey(v, 1, dark=0)


def _ramp(f, along: str, full: float = 1, steps: int = 16, at: float = 0, thick: float = 9):
    """The greys from black to white along an axis, just outside the frame."""
    t = thick / f.s
    for i in range(steps):
        lo, hi, c = full * i / steps, full * (i + 1) / steps, _shade((i + 0.5) / steps)
        box = [(lo, at - t), (hi, at - t), (hi, at), (lo, at)] if along == "x" else [(-t, lo), (0, lo), (0, hi), (-t, hi)]
        f.polygon(box, c, opacity=1, stroke=False)
    ends = [(0, at - t), (full, at - t), (full, at), (0, at)] if along == "x" else [(-t, 0), (0, 0), (0, full), (-t, full)]
    f.polygon(ends, "gray", opacity=0, width=0.8)


def _graph(w, scale: float, full: float = 1, ticks=(0, 0.5, 1), low: float = 0, lines: bool = True,
           same: bool = True) -> Plane:
    """The square of a tone curve: greys of the photo along the bottom, greys of the screen up the side, the
    dashed line on which nothing changes. `low` is how far the frame goes below 0; `lines=False` leaves out
    the thin lines at the ticks, which would lie on top of filled bands, and `same=False` the dashed line."""
    f = Plane(x=(-44 / scale, full + 14 / scale), y=(low - 46 / scale, full + 22 / scale), scale=scale, pad=2)
    for t in ticks:
        if lines:
            f.segment((t, low), (t, full), GRID, width=1)
            f.segment((0, t), (full, t), GRID, width=1)
        f.note((t, low), f"{t:g}", offset=(0, 21))
        f.note((0, t), f"{t:g}", offset=(-14, 0), anchor="end")
    _ramp(f, "x", full, at=low)
    _ramp(f, "y", full)
    if same:
        f.segment((0, 0), (full, full), IDENTITY, width=1.2, dashed=True)
    f.note((full / 2, low), w["photo"], "ink", offset=(0, 36))
    f.note((0, full), w["screen"], "ink", offset=(-10, -14), anchor="start")
    return f


# ---- the overview

def _photo(a: float) -> Plane:
    """A house with a door in the shade under a cloudy sky, its greys sent through the curve of size a."""
    f = Plane(x=(0, 10), y=(0, 11), scale=17, pad=2)
    fill = lambda shape, v: f.polygon(shape, _shade(_f(a, v)), opacity=1, stroke=False)
    box = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    fill(box(0, 0, 10, 11), SKY[0])
    for cx, cy, rx, ry in ((2.3, 9.0, 1.5, 0.55), (3.4, 9.4, 1.2, 0.7), (4.3, 9.0, 1.2, 0.5),
                           (7.0, 7.9, 1.3, 0.45), (7.9, 8.25, 1.0, 0.6), (8.7, 7.9, 1.0, 0.42)):
        fill(f.ellipse_points((cx, cy), (rx, 0), (0, ry), 40), SKY[1])
    fill(box(0, 0, 10, 6.4), 0.5)               # the wall
    fill(box(0, 6.4, 10, 6.9), 0.36)            # the edge of the roof
    for i in range(6):                          # six planks, in two greys by turns
        fill(box(2.6 + 0.8 * i, 0, 3.4 + 0.8 * i, 5.2), PLANK[i % 2])
    f.polygon(box(0, 0, 10, 11), "gray", opacity=0, width=1)
    return f


def _band(f, a, lo, hi):
    """Two greys of the photo, up to the curve (orange) and over to the screen (purple)."""
    curve = f.curve_points(lambda x: _f(a, x), lo, hi, 12)
    f.polygon([(lo, 0), *curve, (hi, 0)], "orange", opacity=0.35, stroke=False)
    f.polygon([(0, _f(a, lo)), *curve, (0, _f(a, hi))], "purple", opacity=0.35, stroke=False)


def door_and_sky(p, lang="en"):
    w = WORDS[lang]
    f = _graph(w, 170, lines=False, same=False)  # the first checkpoint explains the dashed line
    _band(f, OPEN, *PLANK)
    _band(f, OPEN, *SKY)
    f.curve(lambda x: _f(OPEN, x), 0, 1, "blue", width=2.2)
    return row(_photo(0), f, _photo(OPEN), captions=[w["in the photo"], "", w["on the screen"]], between="→", gap=34)


# ---- checkpoint 1: the table

def your_table(p, lang="en"):
    """The five entries as points; the middle one, whose slope is asked, is larger and in blue."""
    f = _graph(WORDS[lang], 1.08, 255, (0, 50, 100, 150, 200, 255))
    for i, (x, y) in enumerate(zip(p["v"], p["T"])):
        f.point((x, y), color="blue" if i == 2 else "ink", r=4.6 if i == 2 else 3.4)
    return f


def run_and_rise(p, lang="en"):
    """The two neighbours with the change between them, and the pair of spots, before and after."""
    w, v, T, s = WORDS[lang], p["v"], p["T"], p["s"]
    run, rise = v[3] - v[1], T[3] - T[1]
    k = 200 / max(run + s, rise + s)
    f = Plane(x=(v[1] - 74 / k, v[3] + 40 / k), y=(T[1] - 34 / k, T[3] + 26 / k), scale=k, pad=4)
    a, b, corner = (v[1], T[1]), (v[3], T[3]), (v[3], T[1])
    f.segment(a, b, "gray", width=1.4)
    f.arrow(a, corner, "orange", width=2.4)
    f.arrow(corner, (b[0], b[1] - 4 / k), "purple", width=2.4)  # its tip just under the point
    f.label(((v[1] + v[3]) / 2, T[1]), str(run), "orange", offset=(0, 16), upright=True)
    f.label((v[3], (T[1] + T[3]) / 2), str(rise), "purple", offset=(10, 0), anchor="start", upright=True)
    f.point(a, color="ink", r=3.4)
    f.point(b, color="ink", r=3.4)
    f.point((v[2], T[2]), color="blue", r=4.6)
    f.note(a, f"({v[1]}, {T[1]})", "ink", offset=(-9, 0), anchor="end")
    f.note(b, f"({v[3]}, {T[3]})", "ink", offset=(-8, -12), anchor="end")
    out = Fraction(rise, run) * p["d"]
    g = canvas(200, 230)
    for top, mid, gap, words, c in ((22, v[2], p["d"], w["in the photo"], "orange"), (136, T[2], out, w["on the screen"], "purple")):
        g.note((100, top - 10), words, "ink")
        for i, side in enumerate((-1, 1)):
            shade = _shade(float(mid + side * gap / 2) / 255)
            g.polygon([(30 + 70 * i, top), (100 + 70 * i, top), (100 + 70 * i, top + 58), (30 + 70 * i, top + 58)], shade, opacity=1, stroke=False)
        g.polygon([(30, top), (170, top), (170, top + 58), (30, top + 58)], "gray", opacity=0, width=1)
        g.note((100, top + 72), w["apart"].format(out if c == "purple" else gap), c)
    return row(f, g, gap=44)


# ---- checkpoint 2: the formula

def _window(f, x0, x1, y0, y1, color="gray"):
    f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, opacity=0, width=1.2)


def one_step(p, lang="en"):
    """The whole curve, and the square around x0 enlarged, with the step 0.1 and the change it makes."""
    a, x0, h = p["a"], p["x0"], 0.1
    curve = lambda x: _f(a, x)
    y0, y1 = curve(x0), curve(x0 + h)
    f = _graph(WORDS[lang], 210)
    f.curve(curve, 0, 1, "blue", width=2.2)
    side = 0.24
    cx = x0 + h / 2
    cy = min(max((y0 + y1) / 2, side / 2), 1.03 - side / 2)  # in the frame, with room above for a name
    box = (cx - side / 2, cx + side / 2, cy - side / 2, cy + side / 2)
    _window(f, *box)
    f.point((x0, y0), color="ink", r=3)
    g = Plane(x=box[:2], y=box[2:], scale=230 / side, pad=24)  # room under the window for the two names
    _window(g, *box)
    for x, y, name in ((x0, y0, "x_0"), (x0 + h, y0, "x_0 + h")):  # greys of the photo: named at the bottom edge
        g.segment((x, y), (x, box[2]), "gray", width=1.2, dashed=True)
        g.label((x, box[2]), name, "ink", offset=(0, 14))
    g.curve(curve, *box[:2], "blue", width=2.2)
    g.arrow((x0, y0), (x0 + h, y0), "orange", width=2.4)
    g.arrow((x0 + h, y0), (x0 + h, y1 - 4 / g.s), "purple", width=2.4)
    g.label((x0 + h / 2, y0), "h = 0.1", "orange", offset=(0, 15))
    g.point((x0, y0), color="ink")
    g.point((x0 + h, y1), color="ink")
    return row(f, g, between="→", gap=44)


def zooms(p, lang="en"):
    """The whole curve, then the place around the point ten and a hundred times larger, each with the line of
    slope f'(x0) (green) and the point one step away on the curve (gray): h = 0.1, then h = 0.01."""
    a, x0 = p["a"], p["x0"]
    curve, m, y0 = (lambda x: _f(a, x)), 1 + a * (1 - 2 * x0), _f(a, x0)
    scale = 170
    whole = _graph(WORDS[lang], scale)
    whole.curve(curve, 0, 1, "blue", width=2.2)
    panels = [whole]
    for h in (0.1, 0.01):
        ends = (0, h * m, curve(x0 + h) - y0)
        side = 1.25 * h
        mid = y0 + (min(ends) + max(ends)) / 2
        half = max(side, max(ends) - min(ends) + 0.25 * h) / 2
        box = (x0 - 0.12 * h, x0 + 1.13 * h, mid - half, mid + half)
        if h == 0.1:
            _window(whole, *box)
        f = Plane(x=box[:2], y=box[2:], scale=scale / h, pad=6)
        _window(f, *box)
        step = (x0 + h, curve(x0 + h))
        f.line((x0, y0), (x0 + h, y0 + m * h), "green", width=2)
        f.curve(curve, *box[:2], "blue", width=2)
        f.point((x0, y0), color="ink")
        f.point(step, color="gray", r=3)
        panels.append(f)
    whole.point((x0, y0), color="ink", r=3)
    return row(*panels, captions=["", "$h = 0.1$", "$h = 0.01$"], between="→", gap=36)


# ---- checkpoint 3: the tangent

def your_point(p, lang="en"):
    a, x1 = p["a"], p["x1"]
    f = _graph(WORDS[lang], 240)
    f.curve(lambda x: _f(a, x), 0, 1, "blue", width=2.2)
    f.segment((x1, 0), (x1, _f(a, x1)), "gray", width=1.2, dashed=True)
    f.point((x1, _f(a, x1)), color="ink", r=4)
    f.label((x1, 0), "x_1", "ink", offset=(0, 21))  # under the ramp, in line with the numbers
    return f


def best_line(p, lang="en"):
    a, x1 = p["a"], p["x1"]
    m = 1 + a * (1 - 2 * x1)
    y1 = _f(a, x1)
    b = y1 - m * x1
    low = b - 0.1 if b < 0 else 0.0
    f = _graph(WORDS[lang], min(240, 330 / (1 - low)), low=low)
    f.curve(lambda x: _f(a, x), 0, 1, "blue", width=2.2)
    end = min(1.0, (1 - b) / m)
    f.segment((0, b), (end, b + m * end), "green", width=2.2)
    f.point((x1, y1), color="ink", r=4)
    f.point((0, b), color="green", r=4)
    at = b  # its name stands left of the ramp, a line above or below the number of a tick that is too near
    for t in (0, 0.5, 1):
        if abs(b - t) * f.s < 15:
            at = t + math.copysign(15 / f.s, b - t)
    f.label((0, at), "b", "green", offset=(-14, 0), anchor="end")
    return f


# ---- checkpoint 4: the slope at every grey

def your_curve(p, lang="en"):
    """The curve alone."""
    f = _graph(WORDS[lang], 240, same=False)
    f.curve(lambda x: _f(p["a"], x), 0, 1, "blue", width=2.2)
    return f


def slope_everywhere(p, lang="en"):
    """The slope over the greys of the photo, with the asked one; under it, the same difference at five
    greys, in the photo and after the curve, each pair standing at its grey."""
    w, a, k = WORDS[lang], p["a"], p["k"]
    xk = (1 - (k - 1) / a) / 2
    W, H, left, top = 340, 110, 92, 22          # a unit of slope is H/2 pixels, a unit of grey W
    f = canvas(left + W + 40, 300)
    X, Y = lambda x: left + W * x, lambda s: top + H - H / 2 * s
    for s in (0, 1, 2):
        f.segment((X(0), Y(s)), (X(1), Y(s)), GRID, width=1)
        f.note((X(0), Y(s)), str(s), offset=(-8, 0), anchor="end")
    f.segment((X(0), Y(1)), (X(1), Y(1)), IDENTITY, width=1.2, dashed=True)
    f.note((X(0), Y(2)), w["slope"], "ink", offset=(-26, 0), anchor="end")
    f.segment((X(0), Y(1 + a)), (X(1), Y(1 - a)), "blue", width=2.2)
    f.segment((X(0), Y(k)), (X(xk), Y(k)), "green", width=1.4, dashed=True)
    f.segment((X(xk), Y(k)), (X(xk), Y(0)), "green", width=1.4, dashed=True)
    f.point((X(xk), Y(k)), color="green", r=4)
    for x in (0, 0.5, 1):
        if abs(x - xk) > 0.07:  # room for the name of the asked grey
            f.note((X(x), Y(0)), f"{x:g}", offset=(0, 12))
    f.label((X(xk), Y(0)), "x", "green", offset=(0, 12))
    d = 0.08
    for y, words, curve in ((168, w["photo"], lambda x: x), (232, w["screen"], lambda x: _f(a, x))):
        f.note((X(0), y + 24), words, "ink", offset=(-8, 0), anchor="end")
        for x in (0.1, 0.3, 0.5, 0.7, 0.9):
            for lo, hi, g in ((-28, 0, x - d / 2), (0, 28, x + d / 2)):
                f.polygon([(X(x) + lo, y), (X(x) + hi, y), (X(x) + hi, y + 48), (X(x) + lo, y + 48)], _shade(curve(g)), opacity=1, stroke=False)
            f.polygon([(X(x) - 28, y), (X(x) + 28, y), (X(x) + 28, y + 48), (X(x) - 28, y + 48)], "gray", opacity=0, width=0.8)
    return f


# ---- numbers and formulas the pages need that the variant does not hold

def _times(c, what: str, first: bool = False) -> str:
    """The term c · what of a sum, with its sign (a first term shows only a minus): "- 0.5\\,h", "x"."""
    size = "" if abs(c) == 1 else _dec(abs(c)) + r"\,"
    sign = ("" if c > 0 else "-") if first else ("+ " if c > 0 else "- ")
    return sign + size + what


def _sum(*terms) -> str:
    """c1 what1 + c2 what2 + …, without the terms whose number is 0."""
    terms = [t for t in terms if t[0] != 0]
    return " ".join(_times(c, what, first=i == 0) for i, (c, what) in enumerate(terms))


def _curve_tex(a) -> str:
    size = "" if abs(a) == 1 else _dec(abs(a)) + r"\,"
    return f"x {'+' if a > 0 else '-'} {size}x(1 - x)"


def show(p, lang="en"):
    e, v, T = _exact(p), p["v"], p["T"]
    a, x0, x1, k = e["a"], e["x0"], e["x1"], e["k"]
    run, rise = v[3] - v[1], T[3] - T[1]
    slope = Fraction(rise, run)
    steps = [y - x for x, y in zip(T, T[1:])]
    m1 = _slope(a, x1)
    xk = (1 - (k - 1) / a) / 2
    twice = abs(2 * a)
    fall = f"{'-' if a > 0 else '+'} {'' if twice == 1 else _dec(twice) + chr(92) + ','}x"
    whole = rf"{_dec(twice)}\,x" if a == -1 else f"{_dec(1 + a)} {fall}"
    ends = 10**6 % xk.denominator == 0  # else rounded, to as many places as the form wants
    return {"show": {
        "f_tex": _curve_tex(a), "run": run, "rise": rise, "slope_tex": _tex(slope), "pulls": slope > 1,
        "out": _tex(slope * p["d"]), "din": _tex(p["D"] / slope), "gain": f"{T[2] / v[2]:.2f}",
        "steps": ", ".join(map(str, steps)), "trend": WORDS[lang]["smaller" if a > 0 else "larger"],
        "f0": _dec(_f(a, x0)), "m": _dec(_slope(a, x0)), "q1": _dec(_slope(a, x0, Fraction(1, 10))),
        "q2": _dec(_slope(a, x0, Fraction(1, 100))),
        "at_step": f"({_dec(x0)} + h) {'+' if a > 0 else '-'} {'' if abs(a) == 1 else _dec(abs(a)) + chr(92) + ','}({_dec(x0)} + h)({_dec(1 - x0)} - h)",
        "minus_a": f"{'-' if a > 0 else '+'} {'' if abs(a) == 1 else _dec(abs(a)) + chr(92) + ','}",
        "m1": _dec(m1), "f1": _dec(_f(a, x1)), "b": _dec(_f(a, x1) - m1 * x1), "whole": whole,
        "xk_tex": _tex(xk) + (f" = {_dec(xk)}" if ends else rf" \approx {float(xk):.4f}"),
        "rest": _dec(1 - x0), "product": f"{_dec(x0 * (1 - x0))} {_times(1 - 2 * x0, 'h')} - h^2",
        "climb": _dec(m1 * x1), "poly": _sum((1 + a, "x"), (-a, "x^2")),
        "change": _sum((1 + a, "h"), (-2 * a, "xh"), (-a, "h^2")),
    }}
