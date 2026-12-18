"""Figures of best-fit-by-hand (D-020), and the numbers its pages show (`show`).

One colour for one role on every page: blue is the column a fit scales (a, the x column), orange the
measured vector b and the column of ones, green is the fit (g a, the fitted line, a fitted value),
purple a leftover, red a mistake, gray a guide. Measured points are ink. Briefs draw the givens
only: a fit and its leftovers are drawn on after pages.

The fixed examples are no variant's numbers: the patch of the example has two pixels (a variant's
has four), the line of the example three points (a variant's has four).
"""
import math
from fractions import Fraction

from draw import Plane, Widget, canvas, fit, matrix, row, tick_step

EXAMPLE_A, EXAMPLE_B = (2, 1), (5, 5)             # the two-pixel patch of checkpoint 1: g = 3, no variant's gain
EXAMPLE_POINTS = [(0, 1), (1, 1), (2, 4)]          # the three points of checkpoints 2 and 3: y = 3/2 x + 1/2
SCATTER = [(1, 6), (2, 5), (4, 5), (5, 3), (7, 3)]  # the overview's edge points
SCATTER_PAIRS = ((0, 4), (1, 3), (0, 2))           # the pairs of them a gray line passes through
# the words drawn inside figures and written into sentences, by page language (D-021)
WORDS = {
    "en": {"photo": "photo {}", "pixel 1": "pixel 1", "pixel 2": "pixel 2", "counts": ("four", "five"),
           "rest": ("At the fourth sample its leftover is {}.", "At the other two samples its leftovers are {}."), "sums": "sums", "ratios": "ratios",
           "gain": "gain", "squares": "sum of squares", "leftover": "the leftover",
           "distance": "distance to the line", "about": "about {}", "or about": "{}, about {}", "and": "and"},
    "vi": {"photo": "ảnh {}", "pixel 1": "điểm ảnh 1", "pixel 2": "điểm ảnh 2", "counts": ("bốn", "năm"),
           "rest": ("Ở mẫu thứ tư, phần dư của mặt phẳng này là {}.", "Ở hai mẫu còn lại, phần dư của mặt phẳng này lần lượt là {}."),
           "sums": "tổng", "ratios": "tỉ số", "gain": "độ lợi", "squares": "tổng bình phương",
           "leftover": "phần dư", "distance": "khoảng cách", "about": "khoảng {}",
           "or about": "{}, khoảng {}", "and": "và"},
}


# ---- numbers, in fractions

def _dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def _gain(p):
    a, b = p["a"], p["b"]
    g = _dot(a, b) / _dot(a, a)
    return {"a": a, "b": b, "g": g, "left": [y - g * x for x, y in zip(a, b)],
            "ratio": Fraction(sum(b), sum(a)), "mean": sum(Fraction(y, x) for x, y in zip(a, b)) / len(a),
            "back": _dot(a, b) / _dot(b, b)}


def _squares(a, b, g):
    """The sum of squared leftovers of the gain g."""
    return sum((y - g * x) ** 2 for x, y in zip(a, b))


def _line(xs, ys):
    """The least-squares line through points: slope, intercept, leftovers and the sums behind them."""
    n, sx, sy = len(xs), sum(xs), sum(ys)
    sxx, sxy = _dot(xs, xs), _dot(xs, ys)
    det = n * sxx - sx * sx
    m, q = (n * sxy - sx * sy) / det, (sxx * sy - sx * sxy) / det
    left = [y - (m * x + q) for x, y in zip(xs, ys)]
    return {"m": m, "q": q, "left": left, "sse": _dot(left, left), "N": [[sxx, sx], [sx, n]], "r": [sxy, sy]}


def _plane(pix, dis):
    """The least-squares plane d = u x + v y + h through samples, by way of the centroid."""
    n = len(pix)
    cx, cy, cd = Fraction(sum(x for x, _ in pix), n), Fraction(sum(y for _, y in pix), n), Fraction(sum(dis), n)
    sxx = sum((x - cx) ** 2 for x, _ in pix)
    syy = sum((y - cy) ** 2 for _, y in pix)
    sxy = sum((x - cx) * (y - cy) for x, y in pix)
    sxd = sum((x - cx) * (d - cd) for (x, _), d in zip(pix, dis))
    syd = sum((y - cy) * (d - cd) for (_, y), d in zip(pix, dis))
    det = sxx * syy - sxy * sxy
    u, v = (syy * sxd - sxy * syd) / det, (sxx * syd - sxy * sxd) / det
    h = cd - u * cx - v * cy
    left = [d - (u * x + v * y + h) for (x, y), d in zip(pix, dis)]
    return {"u": u, "v": v, "h": h, "left": left, "centroid": (cx, cy, cd),
            "sums": {"sxx": sxx, "sxy": sxy, "syy": syy, "sxd": sxd, "syd": syd}}


def _through_three(pix, dis):
    """The plane that passes through three samples exactly (Cramer's rule)."""
    M = [[Fraction(x), Fraction(y), Fraction(1)] for x, y in pix]

    def det(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

    return [det([[dis[i] if j == k else M[i][j] for j in range(3)] for i in range(3)]) / det(M) for k in range(3)]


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


def _products(u, v) -> str:
    return " + ".join(rf"{_bracket(x)} \cdot {_bracket(y)}" for x, y in zip(u, v))


def _terms(values) -> str:
    return " + ".join(_bracket(x) for x in values)


def _squared(values) -> str:
    return " + ".join(f"({_tex(x)})^2" if Fraction(x).denominator != 1 or x < 0 else f"{x}^2" for x in values)


def _ratio(n, d) -> str:
    """`\\frac{99}{55} = \\tfrac{9}{5}`: a quotient as it is first written, then reduced when that changes it."""
    v = Fraction(n, d)
    if d == 1:
        return str(n)
    return ("-" if n < 0 else "") + rf"\frac{{{abs(n)}}}{{{d}}}" + ("" if v.denominator == d else f" = {_tex(v)}")


def _decimal_too(v, w) -> str:
    """A number for a sentence, with its decimal when it is not whole: `$2$`, `$\\tfrac{6}{5} = 1.2$`,
    and `$\\tfrac{10}{3}$, about $3.33$` when the decimal does not end."""
    v = Fraction(v)
    d = v.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if v.denominator == 1:
        return f"${_tex(v)}$"
    if d == 1:
        return f"${_tex(v)} = {float(v):g}$"
    return w["or about"].format(f"${_tex(v)}$", f"${float(v):.2f}$")


def _approx(v, than) -> str:
    """A decimal for a number that only has to be compared with `than`: enough places to tell them apart."""
    places = next(k for k in range(2, 9) if 10.0 ** -k < abs(float(v) - float(than)) / 2)
    return f"{float(v):.{places}f}"


def _formula(coefficients, names) -> str:
    """`\\tfrac{4}{5}x - 2` from (4/5, -2) and ("x", "")."""
    out = ""
    for c, name in zip(coefficients, names):
        if c == 0:
            continue
        size = _tex(abs(c))
        term = name if (size == 1 and name) else f"{size}{name}"
        out += (" - " if c < 0 else " + ") + term if out else ("-" if c < 0 else "") + term
    return out or "0"


def _inline(values, w) -> str:
    """Numbers in a sentence: `$2$, $\\tfrac{4}{3}$ and $3$`."""
    shown = [f"${_tex(v)}$" for v in values]
    return shown[0] if len(shown) == 1 else ", ".join(shown[:-1]) + f" {w['and']} " + shown[-1]


def _num(v, sign=False) -> str:
    """A fraction inside a figure: 3/5, −3/5, and +3/5 when the sign is asked for."""
    v = Fraction(v)
    body = str(abs(v.numerator)) + (f"/{v.denominator}" if v.denominator != 1 else "")
    return ("−" if v < 0 else "+" if sign else "") + body


def _pair(q) -> str:
    return "(" + ", ".join(_num(t) for t in q) + ")"


# ---- the overview

def nobody_on_it(p, lang="en"):
    """Five edge points and three lines, each through two of them."""
    f = Plane(x=(0, 8), y=(1, 7), y_down=True, scale=38, pad=14)
    f.grid()
    for i, j in SCATTER_PAIRS:
        f.line(SCATTER[i], SCATTER[j], "gray", width=1.3)
    for q in SCATTER:
        f.point(q, r=4.5)
    return f


# ---- checkpoint 1: one unknown

def _grey(v, full) -> str:
    """A brightness as a gray light enough for the number written on it; `full` is the brightest."""
    level = round(185 + 65 * v / full)
    return f"rgb({level},{level},{level})"


def two_patches(p, lang="en"):
    """The patch in photo 1 and in photo 2: 2x2 cells, each with its brightness and its number."""
    w, cell, gap, left, top = WORDS[lang], 62, 70, 12, 30
    full = max(v for patch in (p["first"], p["second"]) for r in patch for v in r)
    f = canvas(2 * left + 4 * cell + gap, top + 2 * cell + 10)
    for k, patch in enumerate((p["first"], p["second"])):
        x0 = left + k * (2 * cell + gap)
        f.note((x0 + cell, 14), w["photo"].format(k + 1), "ink")
        for i in range(2):
            for j in range(2):
                x, y = x0 + j * cell, top + i * cell
                box = [(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)]
                f.polygon(box, _grey(patch[i][j], full), opacity=1, stroke=False)
                f.polygon(box, "gray", opacity=0, width=1)
                f.label((x + cell / 2, y + cell / 2 + 3), str(patch[i][j]), "ink", upright=True)
                f.note((x + 10, y + 12), str(2 * i + j + 1), "ink")
    return f


def _pairs_plane(p, room=300):
    """The plane of the pairs (a_i, b_i), from the origin, and the pairs with the pixels at each."""
    a, b = p["a"], p["b"]
    x, y, s = fit([(0, 0)] + list(zip(a, b)), room=room, high=30, low=12, clear=22)
    f = Plane((min(x[0], -1), x[1]), (min(y[0], -1), y[1]), scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes(names=("a", "b"))
    f.numbers(step)
    at = {}
    for k, q in enumerate(zip(a, b)):
        at.setdefault(q, []).append(str(k + 1))
    return f, at


def pairs(p, lang="en"):
    """Each pixel as the point (a_i, b_i). No line: the gain is asked for."""
    f, at = _pairs_plane(p)
    for q in at:
        f.point(q, r=4.2)
    for q, names in at.items():
        text = ", ".join(names)
        f.label(q, text, "ink", **f.place(q, text, list(at), dist=12))
    return f


def shortest_leftover(p, lang="en"):
    """The two-pixel example: the multiples g a on a line, b off it, and three leftovers."""
    w = WORDS[lang]
    a, b = EXAMPLE_A, EXAMPLE_B
    f = Plane(x=(-1, 10), y=(-1, 6), scale=38, pad=22)
    f.grid().axes(names=("", ""))
    f.note((10, 0), w["pixel 1"], offset=(-4, 14), anchor="end")
    f.note((0, 6), w["pixel 2"], offset=(8, 8), anchor="start")
    f.line((0, 0), a, "gray", width=1.2)
    best = 3
    for g in (2, 4, best):
        foot = (g * a[0], g * a[1])
        if g == best:
            f.arrow(foot, b, "purple", width=2.6)
            f.right_angle(foot, b, (0, 0), "purple")
        else:
            f.arrow(foot, b, "gray", width=1.6, dashed=True)
        f.point(foot, color="green" if g == best else "gray", r=4)
        f.label(foot, f"g = {g}", "green" if g == best else "gray", offset=(8, 17), anchor="start")
    f.vector(a, "blue", width=2.8)
    f.label(a, "a", "blue", offset=(-10, -14))
    f.vector(b, "orange", width=2.4)
    f.label(b, "b", "orange", offset=(-6, -15))
    return f


def gain_line(p, lang="en"):
    """The pairs again, the line b = g a through the origin and the leftovers along b."""
    f, at = _pairs_plane(p)
    t = _gain(p)
    g = t["g"]
    f.line((0, 0), (1, g), "green", width=2)
    for q in at:
        f.segment((q[0], g * q[0]), q, "purple", width=2.6)
    for q in at:
        f.point(q, r=4.2)
    lines = [((0, 0), (f.x1, float(g) * f.x1))] + [((q[0], float(g * q[0])), q) for q in at]
    for q, names in at.items():
        text = ", ".join(names)
        f.label(q, text, "ink", **f.place(q, text, list(at) + lines, dist=12))
    return f


def drag_the_patch(p, lang="en"):
    """The two-pixel example to hold: drag b (or a) and watch the shadow g a and the leftover."""
    a, b = list(EXAMPLE_A), list(EXAMPLE_B)
    reach = 7
    shadow = [float(_dot(a, b) / _dot(a, a)) * t for t in a]
    fallback = Plane(x=(-reach, reach), y=(-reach, reach), scale=22, pad=14)
    fallback.grid().axes()
    fallback.segment(b, shadow, "gray", width=1.2, dashed=True)
    fallback.vector(shadow, "purple", width=4.5)
    fallback.vector(a, "blue", width=2.6).vector(b, "orange", width=2.6)
    return Widget("vectors", {"a": a, "b": b, "range": reach, "snap": 0.5, "show": ["projection"],
                              "names": ["a", "b"]}, fallback)


def sum_of_squares(p, lang="en"):
    """The sum of squared leftovers against the gain: a parabola, lowest at g; the two other gains on it."""
    w = WORDS[lang]
    t = _gain(p)
    a, b, g = t["a"], t["b"], t["g"]
    marks = [(t["ratio"], w["sums"]), (t["mean"], w["ratios"])]
    reach = max(abs(float(v - g)) for v, _ in marks)
    half = max(1.7 * reach, 0.12)
    low, top = float(_squares(a, b, g)), float(_squares(a, b, g + Fraction(half)))
    base = low - 0.45 * (top - low)          # the axis of the gains is drawn below the lowest point, not at 0
    W, H, left, right, up, down = 400, 250, 56, 20, 34, 46
    f = canvas(W, H)

    def at(gain, s):
        return (left + (float(gain) - float(g) + half) / (2 * half) * (W - left - right),
                H - down - (s - base) / (top - base) * (H - up - down))

    f.segment((left, H - down), (W - right, H - down), "gray", width=1.2)
    f.segment((left, H - down), (left, up - 8), "gray", width=1.2)
    f.note((W - right, H - down), w["gain"], offset=(0, 30), anchor="end")
    f.note((left, up - 8), w["squares"], offset=(-30, -12), anchor="start")
    curve = [at(float(g) - half + 2 * half * k / 80, float(_squares(a, b, float(g) - half + 2 * half * k / 80)))
             for k in range(81)]
    for u, v in zip(curve, curve[1:]):
        f.segment(u, v, "ink", width=1.8)
    bottom = at(g, low)
    f.segment(bottom, (bottom[0], H - down), "green", width=1.4, dashed=True)
    f.segment(bottom, (left, bottom[1]), "green", width=1.4, dashed=True)
    f.note((bottom[0], H - down), _num(g), "green", offset=(0, 13))
    f.note((left, bottom[1]), _num(Fraction(low).limit_denominator(1000)), "green", offset=(-7, 0), anchor="end")
    spots = [at(v, float(_squares(a, b, v))) for v, _ in marks]
    for spot in spots:
        f.point(spot, color="red", r=4, hollow=True)
    f.point(bottom, color="green", r=4.5)
    for spot, (v, name) in zip(spots, marks):
        guides = [(bottom, (bottom[0], H - down)), (bottom, (left, bottom[1]))]
        f.label(spot, name, "red", upright=True,
                **f.place(spot, name, [bottom] + spots + list(zip(curve, curve[1:])) + guides, dist=12))
    return f


# ---- checkpoints 2 and 3: a line through four edge points

def _image(points, extra=(), room=300, clear=26, high=34):
    """A piece of the image around points, y down, with grid and numbers."""
    x, y, s = fit(list(points) + list(extra), room=room, high=high, low=18, clear=clear)
    f = Plane((max(x[0], 0), x[1]), (max(y[0], 0), y[1]), y_down=True, scale=s, pad=24)  # an image starts at 0
    f.grid()
    f.numbers(tick_step(s))
    return f


def edge_points(p, lang="en"):
    """The four edge points with their coordinates. No line: the checkpoints ask for it."""
    pts = [tuple(q) for q in p["pts"]]
    f = _image(pts, room=280, clear=40)
    for q in pts:
        f.point(q, r=4.5)
    for q in pts:
        f.label(q, _pair(q), "ink", **f.place(q, _pair(q), pts, dist=12))
    return f


def _system(points, cell=42):
    """A and b of a line through points: the x column blue, the column of ones orange."""
    A = [[x, 1] for x, _ in points]
    left = matrix(A, cell=cell, cols={0: "blue", 1: "orange"}, heads=[("m", "blue"), ("q", "orange")], label="A =")
    right = matrix([[y] for _, y in points], cell=cell, label="b =")
    return left, right


def example_system(p, lang="en"):
    """The example of checkpoint 2: A with its two columns, and b."""
    return row(*_system(EXAMPLE_POINTS), gap=30)


def normal_cells(p, lang="en"):
    """The variant's A and A^T A: each cell of A^T A is the dot product of two columns of A."""
    t = _line(p["xs"], p["ys"])
    left, _ = _system(p["pts"])
    right = matrix(t["N"], cell=(58, 42), fills={(0, 0): "blue", (0, 1): "purple", (1, 0): "purple", (1, 1): "orange"},
                   label="A^\\top A =")
    return row(left, right, gap=40)


def two_distances(p, lang="en"):
    """One point and a line: the leftover along the column, and the shorter distance at a right angle."""
    w = WORDS[lang]
    m, q, point = 0.5, 1.0, (4.0, 5.5)
    f = Plane(x=(0, 8), y=(0, 7), y_down=True, scale=40, pad=16)
    f.grid()
    f.line((0, q), (1, q + m), "green", width=2)
    on = (point[0], m * point[0] + q)
    t = ((point[0] - 0) * 1 + (point[1] - q) * m) / (1 + m * m)
    foot = (t, q + m * t)
    f.segment(on, point, "purple", width=2.8)
    f.segment(foot, point, "gray", width=1.6, dashed=True)
    f.right_angle(foot, point, (0, q), "gray")
    f.point(point, r=4.5)
    f.note(((on[0] + point[0]) / 2, (on[1] + point[1]) / 2), w["leftover"], "purple", offset=(-9, 0), anchor="end")
    f.note((foot[0] * 0.25 + point[0] * 0.75, foot[1] * 0.25 + point[1] * 0.75), w["distance"], "gray", offset=(10, 8), anchor="start")
    return f


def fitted_line(p, lang="en"):
    """The points, their least-squares line, the leftovers along the columns and the centroid."""
    xs, ys = p["xs"], p["ys"]
    t = _line(xs, ys)
    m, q = t["m"], t["q"]
    pts = list(zip(xs, ys))
    on = [(x, float(m * x + q)) for x in xs]
    f = _image(pts + on, room=340, clear=30, high=48)
    ends = f.visible((0, float(q)), (1, float(q + m)))
    f.line(*ends, "green", width=2)
    centroid = (sum(xs) / 4, sum(ys) / 4)
    drawn = [ends] + list(zip(on, pts)) + pts + [centroid]
    for a, b in zip(on, pts):
        f.segment(a, b, "purple", width=2.8)
    f.point(centroid, color="gray", r=4.5, hollow=True)
    for q2 in pts:
        f.point(q2, r=4.5)
    for (a, b), e in zip(zip(on, pts), t["left"]):
        mid, text = (a[0], (a[1] + b[1]) / 2), _num(e, sign=True)
        f.label(mid, text, "purple", upright=True, **f.place(mid, text, drawn, dist=12))
    return f


# ---- checkpoint 4: a plane through four or five samples

def disparity_samples(p, lang="en"):
    """The samples in the image, each with its disparity, and the pixel Q. Nothing of the plane."""
    pix, Q = [tuple(q) for q in p["pix"]], tuple(p["Q"])
    f = _image(pix, extra=[Q], room=300, clear=30)
    for q in pix:
        f.point(q, r=4.5)
    f.point(Q, color="ink", r=4.5, hollow=True)
    for q, d in zip(pix, p["dis"]):
        f.label(q, str(d), "ink", **f.place(q, str(d), pix + [Q], dist=12))
    f.label(Q, "Q", "ink", **f.place(Q, "Q", pix + [Q], dist=12))
    return f


def _level_step(span: float) -> int:
    """A step between lines of equal disparity that leaves at most about seven of them."""
    return next(s for s in (1, 2, 5, 10, 20, 50) if span / s <= 7)


def plane_fit(p, lang="en"):
    """The fitted plane as lines of equal disparity, the leftover of each sample, the centroid, and Q
    with the disparity the plane gives it."""
    pix, Q = [tuple(q) for q in p["pix"]], tuple(p["Q"])
    t = _plane(pix, p["dis"])
    u, v, h = (float(t[k]) for k in "uvh")
    f = _image(pix, extra=[Q], room=340, clear=34, high=40)
    corners = [u * x + v * y + h for x in (f.x0, f.x1) for y in (f.y0, f.y1)]
    step = _level_step(max(corners) - min(corners))
    drawn, numbers = [], []
    for level in range(math.ceil(min(corners) / step) * step, math.floor(max(corners)) + 1, step):
        ends = f.visible_abc((u, v, h - level))
        if not ends or math.dist(*ends) * f.s < 40:
            continue
        f.segment(*ends, "gray", width=1.1)
        drawn.append(ends)
        # its number sits on the line, a little in from the end that is further right (or lower)
        a, b = sorted(ends, key=lambda e: (e[0], e[1]))
        k = 16 / (math.dist(a, b) * f.s)
        at = (b[0] + (a[0] - b[0]) * k, b[1] + (a[1] - b[1]) * k)
        f.note(at, str(level), "gray")
        numbers.append(((at[0] - 9 / f.s, at[1]), (at[0] + 9 / f.s, at[1])))  # the width of the number
    cx, cy, _ = t["centroid"]
    centroid = (float(cx), float(cy))
    f.point(centroid, color="gray", r=9, hollow=True)  # a ring: the centroid may be one of the samples
    for q in pix:
        f.point(q, r=4.5)
    f.point(Q, color="green", r=4.5)
    # not the gray lines: a label keeps to its sample, a line may pass under it; but not over a line's number
    things = pix + [Q, centroid] + numbers
    for q, e in zip(pix, t["left"]):
        text = _num(e, sign=True)
        f.label(q, text, "purple", upright=True, **f.place(q, text, things, dist=12))
    at_q = _num(t["u"] * Q[0] + t["v"] * Q[1] + t["h"])
    f.label(Q, at_q, "green", upright=True, **f.place(Q, at_q, things + drawn, dist=12))
    return f


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _show_gain(p, w):
    t = _gain(p)
    a, b, g, left = t["a"], t["b"], t["g"], t["left"]
    return {
        "ab": int(_dot(a, b)), "aa": int(_dot(a, a)), "ab_work": _products(a, b), "aa_work": _squared(a),
        "g": _tex(g), "g_work": _ratio(int(_dot(a, b)), int(_dot(a, a))),
        "ga": _texs([g * x for x in a]), "left": _texs(left), "check": _products(a, left),
        "asks": _inline([Fraction(y, x) for x, y in zip(a, b)], w),
        "ratio_work": _ratio(sum(b), sum(a)),
        # the mean of the ratios: exact while its denominator is small, else a decimal that differs from g
        "mean": f"${_tex(t['mean'])}$" if t["mean"].denominator <= 20 else w["about"].format(f"${_approx(t['mean'], g)}$"),
        "back_work": _ratio(int(_dot(a, b)), int(_dot(b, b))), "inverse": _tex(1 / g),
        "sse": _decimal_too(_squares(a, b, g), w), "sse_ratio": _approx(_squares(a, b, t["ratio"]), _squares(a, b, g)),
        "sse_mean": _approx(_squares(a, b, t["mean"]), _squares(a, b, g)),
        "b_sum": _terms(b), "mean_b": _tex(Fraction(sum(b), len(b))),
    }


def _show_line(p, w):
    xs, ys = p["xs"], p["ys"]
    t = _line(xs, ys)
    m, q, left, (N, r) = t["m"], t["q"], t["left"], (t["N"], t["r"])
    sx, sy, n = sum(xs), sum(ys), len(xs)
    two_m = Fraction(ys[-1] - ys[0], xs[-1] - xs[0])
    two_q = ys[0] - two_m * xs[0]
    slopes = [Fraction(ys[i + 1] - ys[i], xs[i + 1] - xs[i]) for i in range(n - 1)]
    return {
        "eqs": [_formula([x, 1], ("m", "q")) + f" &= {y}" for x, y in zip(xs, ys)],
        "A": [[x, 1] for x in xs], "N": _texs(N), "r": _texs(r),
        "system": [_formula(N[0], ("m", "q")) + f" &= {_tex(r[0])}", _formula(N[1], ("m", "q")) + f" &= {_tex(r[1])}"],
        "sxx": int(N[0][0]), "sx": sx, "sxy": int(r[0]), "sy": sy,
        "sxx_work": _squared(xs), "sx_work": _terms(xs), "sxy_work": _products(xs, ys), "sy_work": _terms(ys),
        "swapped": _texs([[n, sx], [sx, N[0][0]]]), "sx_squared": sx * sx, "sx_sy": sx * sy,
        "m": _tex(m), "q": _tex(q), "formula": _formula([m, q], ("x", "")),
        "rows": [{"x": x, "y": y, "fit": _tex(m * x + q), "left": _tex(e)} for x, y, e in zip(xs, ys, left)],
        "sse": _tex(t["sse"]), "sse_work": _squared(left), "left_sum": _terms(left), "left_x": _products(xs, left),
        "centroid": [_tex(Fraction(sx, n)), _tex(Fraction(sy, n))],
        "two_formula": _formula([two_m, two_q], ("x", "")),
        "two_sse": _tex(sum((y - (two_m * x + two_q)) ** 2 for x, y in zip(xs, ys))),
        "slopes": _inline(slopes, w), "slope_mean": _tex(sum(slopes) / len(slopes)),
        "even": len({xs[i + 1] - xs[i] for i in range(n - 1)}) == 1,
        "square_distances": _tex(t["sse"] / (1 + m * m)), "one_plus": _tex(1 + m * m),
    }


def _show_plane(p, w):
    pix, dis, Q = p["pix"], p["dis"], p["Q"]
    n = len(pix)
    t = _plane(pix, dis)
    u, v, h, left = t["u"], t["v"], t["h"], t["left"]
    cx, cy, cd = t["centroid"]
    s = t["sums"]
    A = [[x, y, 1] for x, y in pix]
    N = [[sum(r[i] * r[j] for r in A) for j in range(3)] for i in range(3)]
    r = [sum(row_[i] * d for row_, d in zip(A, dis)) for i in range(3)]
    three = _through_three(pix[:3], dis[:3])
    misses = [d - (three[0] * x + three[1] * y + three[2]) for (x, y), d in zip(pix[3:], dis[3:])]
    names = ("u", "v", "h")
    return {
        "A": A, "N": N, "r": r, "third": _formula(N[2], names) + f" = {r[2]}",
        "u": _tex(u), "v": _tex(v), "h": _tex(h), "plane": _texs([u, v, h]),
        "formula": _formula([u, v, h], ("x", "y", "")),
        "at_q": _tex(u * Q[0] + v * Q[1] + h),
        "at_q_work": rf"{_bracket(u)} \cdot {Q[0]} + {_bracket(v)} \cdot {Q[1]} + {_bracket(h)}",
        "rows": [{"x": x, "y": y, "d": d, "fit": _tex(u * x + v * y + h), "left": _tex(e),
                  "dx": _tex(x - cx), "dy": _tex(y - cy), "dd": _tex(d - cd)} for (x, y), d, e in zip(pix, dis, left)],
        "sse": _tex(_dot(left, left)), "left_sum": _terms(left),
        "cx": _tex(cx), "cy": _tex(cy), "cd": _tex(cd), "centroid_eq": _formula([cx, cy, 1], names) + f" = {_tex(cd)}",
        "sxx": _tex(s["sxx"]), "sxy": _tex(s["sxy"]), "syy": _tex(s["syy"]), "sxd": _tex(s["sxd"]), "syd": _tex(s["syd"]),
        "centred": [_formula([s["sxx"], s["sxy"]], ("u", "v")) + f" &= {_tex(s['sxd'])}",
                    _formula([s["sxy"], s["syy"]], ("u", "v")) + f" &= {_tex(s['syd'])}"],
        "u_alone_work": _ratio(int(s["sxd"]), int(s["sxx"])),
        "u_work": _ratio(int(s["sxd"]), int(s["sxx"])), "v_work": _ratio(int(s["syd"]), int(s["syy"])),
        "h_negative": h < 0,
        "h_work": rf"{_tex(cd)} - {_bracket(u)} \cdot {_tex(cx)} - {_bracket(v)} \cdot {_tex(cy)}",
        "three_formula": _formula(three, ("x", "y", "")),
        "three_at_q": _tex(three[0] * Q[0] + three[1] * Q[1] + three[2]),
        "rest": w["rest"][n - 4].format(_inline(misses, w)),
    }


def show(p, lang="en"):
    """What the pages show of the answers (fractions as LaTeX), and the words that depend on the variant."""
    w = WORDS[lang]
    return {"gain": _show_gain(p, w), "line": _show_line(p, w), "plane": _show_plane(p, w),
            "count_word": w["counts"][p["count"] - 4]}
