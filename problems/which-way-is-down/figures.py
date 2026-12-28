"""Figures of which-way-is-down (D-020).

One look for one role on every page: gray level lines with the loss written on them, a cross at the lowest point, ink
for the places where a run stands, blue for a step of training (the direction, the step, the walk, and the handles that
the learner moves), orange for what it is compared with (the straight way to the lowest point, the walk with a larger
rate).

Briefs and submit pages draw the level lines, the lowest point and the places, which are the givens. The directions, the
landings and the walks are drawn on the pages after their step only.
"""
import math
from fractions import Fraction as F

from draw import Handles, Plane, decimal, row, rounded

WORDS = {
    "en": {"lowest": "lowest point", "falls": " to ", "climbs": " to ", "and": " and ",
           "rounded": ", rounded to two digits after the point"},
    "vi": {"lowest": "điểm thấp nhất", "falls": " xuống ", "climbs": " lên ", "and": " rồi ",
           "rounded": ", làm tròn đến hai chữ số thập phân"},
}
WIDE, HIGH = 6.5, 4.0
SCALE = 42
LINE = "#8b93a1"
OPEN = {"centre": [1.5, -0.5], "tilt": 45, "flat": 0.5, "steep": 1.7, "gap": 5, "at": (-3.4, 1.0)}  # the overview's map: no variant leans by 45 degrees
ARROW = 52 / SCALE  # as long as the arrows of the form


def _exact(v) -> F:
    return F(str(v))


# ---- the map

def _matrix(p):
    t = math.radians(p["tilt"])
    c, s, a, b = math.cos(t), math.sin(t), p["flat"], p["steep"]
    return [[a * c * c + b * s * s, (a - b) * c * s], [(a - b) * c * s, a * s * s + b * c * c]]


def _slope(p, at):
    M, d = _matrix(p), [x - c for x, c in zip(at, p["centre"])]
    return [M[0][0] * d[0] + M[0][1] * d[1], M[1][0] * d[0] + M[1][1] * d[1]]


def _down(p, at):
    g = _slope(p, at)
    n = math.hypot(*g)
    return [-x / n for x in g], n


def _frame(x, y, scale):
    f = Plane(x, y, scale=scale, pad=26)
    f.grid()
    f.numbers()
    f.note((x[1], y[0]), "$w_1$", offset=(16, 11))
    f.note((x[0], y[1]), "$w_2$", offset=(-6, -14), anchor="end")
    return f


def _levels(f, M, centre, gap, clear):
    """The lines at every `gap` of the loss, each with its number where there is room; `clear` are points to keep the
    numbers from."""
    (l1, e1), (l2, e2) = f.form_axes(M)
    x0, x1, y0, y1 = f.x0, f.x1, f.y0, f.y1
    loss = lambda q: sum(M[i][j] * (q[i] - centre[i]) * (q[j] - centre[j]) for i in (0, 1) for j in (0, 1)) / 2
    top = max(loss(q) for q in ((x0, y0), (x0, y1), (x1, y0), (x1, y1)))
    taken, k = [f.px(c) for c in clear], 1
    while k * gap < top:
        f.level(M, 2 * k * gap, color=LINE, width=1.2, centre=centre)
        r1, r2 = math.sqrt(2 * k * gap / l1), math.sqrt(2 * k * gap / l2)
        best = None
        for i in range(180):
            t = 2 * math.pi * i / 180
            q = [c + r1 * math.cos(t) * u + r2 * math.sin(t) * v for c, u, v in zip(centre, e1, e2)]
            if not (x0 + 0.45 <= q[0] <= x1 - 0.45 and y0 + 0.3 <= q[1] <= y1 - 0.3):
                continue
            g = math.hypot(*(sum(M[a][b] * (q[b] - centre[b]) for b in (0, 1)) for a in (0, 1)))
            Q = f.px(q)
            room = min([math.dist(Q, o) for o in taken] + [90])
            score = min(room, 60) / 60 + 0.8 * min(gap / g * f.s, 40) / 40  # far from the rest, where the lines are far apart
            if room > 24 and (best is None or score > best[0]):
                best = (score, q, Q)
        if best:
            f.note(best[1], decimal(k * gap), "ink")
            taken.append(best[2])
        k += 1
    return f


def _cross(f, at, name=None):
    X, Y = f.px(at)
    for a, b in (((X - 5, Y - 5), (X + 5, Y + 5)), ((X - 5, Y + 5), (X + 5, Y - 5))):
        f._line(a, b, "ink", 2.2, layer=4)
    if name:
        f.note(at, name, "ink", offset=(0, 16))


def _map(p, clear=(), lang="en", named=True):
    f = _frame((-WIDE, WIDE), (-HIGH, HIGH), SCALE)
    c = p["centre"]
    around = [(c[0] + dx, c[1] + dy) for dx in (-0.8, 0, 0.8) for dy in (0, -0.4)]
    _levels(f, _matrix(p), c, p["gap"], [*clear, *around])
    _cross(f, c, WORDS[lang]["lowest"] if named else None)
    return f


def _around(at, r=0.9):
    return [at] + [(at[0] + r * math.cos(t), at[1] + r * math.sin(t)) for t in (0, 1.05, 2.1, 3.14, 4.2, 5.25)]


def _dot(f, at, name, away=(0, -1), color="ink"):
    """A place with its name, on the side `away` (in pixels, y down)."""
    f.point(at, color=color, r=4.2)
    if name:
        f.label(at, name, color, offset=(14 * away[0], 14 * away[1]), upright=True)


def the_map(p, lang="en"):
    """The overview: a map, the lowest point, and the place where a run stands."""
    f = _map(OPEN, [OPEN["at"]], lang)
    _dot(f, OPEN["at"], "S")
    return f


def _behind(p, at):
    """The side of a place that its arrow leaves free, in pixels."""
    (x, y), _ = _down(p, at)
    return -x, y


def _beside(p, at):
    """Below, left or right of a place, whichever leaves the gap between the lines around it free; never above, where the
    form writes the name of the handle that waits there."""
    (x, y), _ = _down(p, at)
    return min(((0, 1), (1, 0), (-1, 0)), key=lambda s: abs(s[0] * x - s[1] * y))


def _along_the_line(p, at):
    """A side of a place at a right angle to its step, in pixels: the one nearer to the middle of the map's height."""
    (x, y), _ = _down(p, at)
    side = (y, x)  # the step (x, y) turned by a right angle, y down
    return side if side[1] * at[1] > 0 else (-y, -x)


# ---- step 1


def _places_map(p, lang, named=True):
    return _map(p, [q for at in p["places"] for q in _around(at)], lang, named)


def four_places(p, lang="en"):
    f = _places_map(p, lang)
    for k, at in enumerate(p["places"]):
        _dot(f, at, str(k + 1), (0, -1))
    return f


def turn_arrows(p, lang="en"):
    f = _places_map(p, lang)
    for at in p["places"]:
        f.point(at, color="ink", r=4.2)
    return Handles(f, "arrow", [{"at": at, "name": str(k + 1), "color": "blue"} for k, at in enumerate(p["places"])])


def steepest_ways(p, lang="en"):
    """The steepest ways down, at a right angle to the lines, and the straight ways to the lowest point, which would cross
    its name: the caption has it."""
    f = _places_map(p, lang, named=False)
    for k, at in enumerate(p["places"]):
        (x, y), _ = _down(p, at)
        tip = (at[0] + ARROW * x, at[1] + ARROW * y)
        f.segment(at, p["centre"], "orange", width=1.5, dashed=True)
        f.arrow(at, tip, "blue", width=2.8)
        f.right_angle(at, tip, (at[0] - y, at[1] + x), color="ink", size=13)
        _dot(f, at, str(k + 1), _behind(p, at))
    return f


# ---- step 2

NAMES = "ABC"


def _starts_map(p, lang):
    clear = [q for at in p["starts"] for q in _around(at, 0.7)]
    for at, d in zip(p["starts"], p["across"]):
        (x, y), _ = _down(p, at)
        clear += [(at[0] + s * d / 2 * x, at[1] + s * d / 2 * y) for s in (-1, 1)]
    return _map(p, clear, lang)


def three_starts(p, lang="en"):
    f = _starts_map(p, lang)
    for name, at in zip(NAMES, p["starts"]):
        _dot(f, at, name, _beside(p, at))
    return f


def place_landings(p, lang="en"):
    f = _starts_map(p, lang)
    for name, at in zip(NAMES, p["starts"]):
        _dot(f, at, name, _beside(p, at))
    return Handles(f, "point", [{"at": at, "from": at, "name": n + "′", "color": "blue"} for n, at in zip(NAMES, p["starts"])], measure=True)


def three_steps(p, lang="en"):
    f = _starts_map(p, lang)
    for name, at, d in zip(NAMES, p["starts"], p["across"]):
        (x, y), slope = _down(p, at)
        step = slope * p["rate"]
        ends = [(at[0] + s * d / 2 * x, at[1] + s * d / 2 * y) for s in (-1, 1)]
        f.arrow(at, (at[0] + step * x, at[1] + step * y), "blue", width=2.6)
        f._line(f.px(ends[0]), f.px(ends[1]), "ink", 8, layer=2, opacity=0.35)
        _dot(f, at, name, _along_the_line(p, at))
    return f


# ---- step 3

def _walk(p, rate, n):
    v, out = p["valley"], [tuple(p["valley"]["start"])]
    for _ in range(n):
        out.append(tuple(w - rate * 2 * k * w for w, k in zip(out[-1], v["k"])))
    return out


def _gap(p, flat, steep):
    """A round step of the loss between two lines, so that about seven of them cross the steep side; on the large map
    never so wide that the innermost line leaves the frame and the valley shows no end."""
    k = p["valley"]["k"]
    top = max(k) * steep ** 2 / 7
    ten = 10.0 ** math.floor(math.log10(top))
    fits = [n * ten for n in (0.5, 1, 2, 5, 10) if steep > flat or n * ten <= min(k) * flat ** 2 + 1e-9]
    return min(fits, key=lambda s: abs(math.log(s / top)))


def _valley_map(p, clear, flat=5, steep=3.5, scale=44):
    k = p["valley"]["k"]
    x, y = ((-flat, flat), (-steep, steep)) if k[0] < k[1] else ((-steep, steep), (-flat, flat))
    f = _frame(x, y, scale)
    _levels(f, [[2 * k[0], 0], [0, 2 * k[1]]], (0, 0), _gap(p, flat, steep), clear)
    _cross(f, (0, 0))
    return f


def _start(f, p):
    """The start of the walk, its name on the far side from the valley: the steps never go there."""
    (x, y), k = p["valley"]["start"], p["valley"]["k"]
    _dot(f, (x, y), "S", (0, -1 if y > 0 else 1) if k[0] < k[1] else (1 if x > 0 else -1, 0))
    return f


def your_valley(p, lang="en"):
    return _start(_valley_map(p, _around(p["valley"]["start"])), p)


def place_walk(p, lang="en"):
    s = p["valley"]["start"]
    f = _start(_valley_map(p, _around(s)), p)
    return Handles(f, "point", [{"name": str(k + 1), "color": "blue", "from": s if k == 0 else k - 1} for k in range(3)],
                   read=True, beside=True)


def two_rates(p, lang="en"):
    v, parts = p["valley"], []
    for rate, color in ((v["rate"], "blue"), (v["larger"], "orange")):
        path = _walk(p, rate, 4)
        f = _valley_map(p, path, steep=5.5, scale=27)
        for a, b in zip(path, path[1:]):
            f.arrow(a, b, color, width=2)
        for at in path[1:]:
            f.point(at, color=color, r=3.4)
        parts.append(_start(f, p))
    return row(*parts, captions=[f"$η = {decimal(r)}$" for r in (v["rate"], v["larger"])], gap=26)


# ---- numbers and formulas the pages need that the variant does not hold

def _times(k, what) -> str:
    """k what, without a 1 in front."""
    return what if k == 1 else ("-" + what if k == -1 else rf"{decimal(k)}\,{what}")


def _point(q) -> str:
    """A place, to two digits after the point."""
    return "(" + ",\\ ".join(_two(x) for x in q) + ")"


def _two(x) -> str:
    return decimal(x) if (x * 100).denominator == 1 else rounded(x, 2)


def _losses(p, rate, n) -> list:
    """The loss at the start and after each of n steps, with one digit after the point."""
    return [rounded(sum(k * w * w for k, w in zip(p["valley"]["k"], at)), 1).removesuffix(".0") for at in _walk(p, rate, n)]


def _exact_walk(p, n) -> list:
    v = p["valley"]
    k, rate = [_exact(x) for x in v["k"]], _exact(v["rate"])
    out = [[_exact(x) for x in v["start"]]]
    for _ in range(n):
        out.append([(1 - 2 * rate * a) * w for a, w in zip(k, out[-1])])
    return out


def show(p, lang="en"):
    v = p["valley"]
    gap, rate, across = F(p["gap"]), _exact(p["rate"]), [_exact(d) for d in p["across"]]
    slopes = [gap / d for d in across]
    steps = [rate * s for s in slopes]
    for at, s in zip(p["starts"], slopes):
        assert abs(_down(p, at)[1] - s) < 1e-3
    apart = []
    for at in p["places"]:
        (x, y), _ = _down(p, at)
        to = [c - a for c, a in zip(p["centre"], at)]
        apart.append(math.degrees(math.acos((x * to[0] + y * to[1]) / math.hypot(*to))))
    worst = apart.index(max(apart))
    k, eta = [_exact(x) for x in v["k"]], _exact(v["rate"])
    flat = 0 if k[0] < k[1] else 1
    names = ("w_1", "w_2")
    keep = [1 - 2 * eta * a for a in k]
    walk = _exact_walk(p, 3)
    words = WORDS[lang]
    list_of = lambda numbers, way: numbers[0] + words[way] + ", ".join(numbers[1:-1]) + words["and"] + numbers[-1]
    return {"show": {
        "worst": worst + 1, "apart": round(apart[worst]), "rate": decimal(rate),
        "table": r" \\ ".join(rf"\text{{{n}}} & {decimal(d)} & {decimal(s)} & {decimal(e)}" for n, d, s, e in zip(NAMES, across, slopes, steps)),
        "steepest": NAMES[steps.index(max(steps))], "flattest": NAMES[steps.index(min(steps))],
        "loss": f"{_times(k[0], 'w_1^2')} + {_times(k[1], 'w_2^2')}", "start": _point(walk[0]), "valley_rate": decimal(eta),
        "slopes": [_times(2 * a, n) for a, n in zip(k, names)],
        "turns": [rf"{n} - {decimal(eta)} \cdot {_times(2 * a, n)} = {_times(q, n)}" for a, n, q in zip(k, names, keep)],
        "flat": names[flat], "steep": names[1 - flat],
        "walk": r" \to ".join(_point(q) for q in walk),
        "walk_rounded": "" if all((x * 100).denominator == 1 for q in walk for x in q) else words["rounded"],
        "falls": list_of(_losses(p, v["rate"], 4), "falls"), "larger": decimal(v["larger"]), "climbs": list_of(_losses(p, v["larger"], 4), "climbs"),
    }}
