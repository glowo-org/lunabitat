"""Figures of the-smallest-push (D-020).

One colour for one role on every page: blue is the first pixel, its grey a and its change; orange the second one, b;
purple the gradient; green what a field asked for, on after pages only; gray are guides. In the map of the slopes,
teal marks the pixels that raise the score when they get lighter, red those that lower it. The photos are data: every
pixel is drawn with its grey, and the two pixels have the greys a and b of the variant.

Briefs draw the givens only: the photo, the point (a, b), the first change, the circle on which all pushes of one length
end, and the slopes of all pixels, which the page gives. The slopes at (a, b), the line that keeps the score, the best
push and the changed photo are drawn on after pages.
"""
import math
from fractions import Fraction as F

import numpy as np

from draw import Graph, Plane, canvas, decimal, equals, round_ticks, rounded, row

N = 32                                  # the photos are N by N pixels
AT = {"a": (18, 5), "b": (7, 24)}       # row and column of the two pixels: on the rim of the sign
OPEN = {"limit": 0.02, "before": 8.0}   # the overview's example; the scores are computed from it
UP, DOWN, NONE = (13, 148, 136), (220, 38, 38), (243, 244, 246)  # raises the score, lowers it, does nothing
MINUS = "\u2212"
WORDS = {
    "en": {"score": "score", "says": ("“stop sign”", "“no stop sign”"), "score z": "score $z$", "slope": "slope", "pixels": "pixels",
           "lighter": "lighter", "darker": "darker", "gradient": "gradient", "push": "push",
           "yours": "your photo", "coin": "a coin decided", "slopes": "the slopes decided", "is": "score {}", "by": "score {}, by the slopes",
           "first": "first", "second": "second", "a with b": "$a$, while $b = {}$", "b with a": "$b$, while $a = {}$", "about": "about "},
    "vi": {"score": "điểm số", "says": ("“biển báo dừng”", "“không có biển báo dừng”"), "score z": "điểm số $z$", "slope": "độ dốc",
           "pixels": "số điểm ảnh", "lighter": "sáng hơn", "darker": "tối hơn", "gradient": "gradient", "push": "cú đẩy",
           "yours": "ảnh của bạn", "coin": "theo đồng xu", "slopes": "theo độ dốc", "is": "điểm số {}",
           "by": "điểm số {}, tính theo độ dốc", "first": "thứ nhất", "second": "thứ hai", "a with b": "$a$, khi $b = {}$",
           "b with a": "$b$, khi $a = {}$", "about": "khoảng "},
}


# ---- numbers

def _exact(v) -> F:
    return F(str(v))


def _numbers(p) -> dict:
    """The variant's numbers as fractions, and what follows from them."""
    n = {k: _exact(p[k]) for k in ("a", "b", "z0", "da", "L")}
    n.update(zip("pqrc", map(_exact, p["k"])))
    n["ga"] = 2 * n["p"] * n["a"] + n["q"] * n["b"]
    n["gb"] = n["q"] * n["a"] + 2 * n["r"] * n["b"]
    n["size"] = F(math.isqrt(int(n["ga"] ** 2 + n["gb"] ** 2)))
    n["way"] = -1 if n["z0"] > 0 else 1
    n["db"] = -n["ga"] * n["da"] / n["gb"]
    n["push"] = tuple(n["way"] * n["L"] * g / n["size"] for g in (n["ga"], n["gb"]))
    n["total"] = sum(abs(s) * k for s, k in p["groups"])
    n["e"] = abs(n["z0"]) / n["total"]
    assert n["size"] ** 2 == n["ga"] ** 2 + n["gb"] ** 2 and _score(n, n["a"], n["b"]) == n["z0"]
    return n


def _score(n, a, b):
    return n["p"] * a * a + n["q"] * a * b + n["r"] * b * b + n["c"]


# ---- the photo

LETTERS = {"S": ("0111", "1000", "1000", "0110", "0001", "0001", "1110"), "T": ("111", "010", "010", "010", "010", "010", "010"),
           "O": ("0110", "1001", "1001", "1001", "1001", "1001", "0110"), "P": ("1110", "1001", "1001", "1110", "1000", "1000", "1000")}


def _photo(kind: str, a=None, b=None) -> np.ndarray:
    """The greys of a sign on a pole: a stop sign, or a round one with a bar."""
    rng = np.random.default_rng(7)
    y, x = np.mgrid[0:N, 0:N].astype(float)
    img = 0.80 - 0.004 * y                                     # the sky
    img[y > 25.5 + 1.2 * np.sin(x / 4)] = 0.58                  # bushes
    img[(np.abs(x - 15.5) < 1) & (y > 12)] = 0.42               # the pole
    dx, dy = np.abs(x - 15.5), np.abs(y - 12.5)
    far = np.maximum(np.maximum(dx, dy), (dx + dy) / math.sqrt(2)) if kind == "stop" else np.hypot(dx, dy)
    img[far < 12] = 0.90                                        # the white rim
    img[far < 10.8] = 0.30
    if kind == "stop":
        col = 7
        for letter in "STOP":
            for i, line in enumerate(LETTERS[letter]):
                for j, on in enumerate(line):
                    if on == "1":
                        img[9 + i, col + j] = 0.90
            col += len(LETTERS[letter][0]) + 1
    else:
        img[(dx < 7.6) & (dy < 2.1)] = 0.90
    img += rng.uniform(-0.03, 0.03, img.shape)
    if a is not None:
        img[AT["a"]], img[AT["b"]] = a, b
    return img


def _slopes(kind: str, groups, own=()) -> np.ndarray:
    """A slope for every pixel, as many of each as `groups` says: the steep ones at the edges of the sign, the others
    on and around it. `own` holds the slopes of the two pixels, which count among them."""
    img, rng = _photo(kind), np.random.default_rng(11)
    gy, gx = np.gradient(img)
    y, x = np.mgrid[0:N, 0:N]
    want = np.hypot(gx, gy) - 0.03 * np.maximum(0, np.hypot(x - 15.5, y - 12.5) - 11) + rng.uniform(0, 0.35, img.shape)
    out, left = np.zeros((N, N)), {s: k for s, k in groups}
    for name, s in zip("ab", own):
        out[AT[name]], left[s] = s, left[s] - 1
        want[AT[name]] = -9
    order = [divmod(int(i), N) for i in np.argsort(-want, axis=None, kind="stable")]
    for s, _ in sorted(groups, key=lambda g: -abs(g[0])):
        for _ in range(left[s]):
            out[order.pop(0)] = s
    return out


def _frame(f, side):
    f.polygon([(0, 0), (side, 0), (side, side), (0, side)], "gray", opacity=0, width=1)


def _picture(img, cell: float = 6) -> Plane:
    f = Plane(x=(0, N), y=(0, N), y_down=True, scale=cell, pad=2)
    f.picture(img, (0, 0), (N, N))
    _frame(f, N)
    return f


def _signed(v, digits: int = 1) -> str:
    return rounded(v, digits).replace("-", MINUS)


def same_sign(p, lang="en"):
    """The overview: a photo and the one made from it, with the scores of a network whose slopes add up to 450."""
    w, img = WORDS[lang], _photo("stop")
    s = _slopes("stop", [[3, 40], [-4, 20], [-1, 250]])
    pushed = img - OPEN["limit"] * np.sign(s)
    after = OPEN["before"] + float((s * (pushed - img)).sum())
    assert abs(after + 1) < 1e-9 and pushed.min() > 0 and pushed.max() < 1
    words = [w["score z"] + f" = {_signed(z, 0)}: {w['says'][z < 0]}" for z in (OPEN["before"], after)]
    return row(_picture(img, 7), _picture(pushed, 7), captions=words, gap=44)


def your_photo(p, lang="en"):
    """The photo with the two pixels framed, and the greys around each of them, larger."""
    n = _numbers(p)
    img = _photo(p["mode"], p["a"], p["b"])
    f = _picture(img, 8)
    parts = [f]
    for name, color in (("a", "blue"), ("b", "orange")):
        i, j = AT[name]
        f.window((j - 0.15, i - 0.15), (j + 1.15, i + 1.15), color, width=2.6)
        g = Plane(x=(0, 5), y=(0, 5.9), y_down=True, scale=26, pad=2)
        g.picture(img[i - 2:i + 3, j - 2:j + 3], (0, 0), (5, 5))
        _frame(g, 5)
        g.window((2, 2), (3, 3), color, width=3)
        g.label((2.5, 5.5), f"{name} = {decimal(n[name])}", color)
        parts.append(g)
    return row(*parts, gap=30)


# ---- checkpoint 1: one pixel at a time

def one_at_a_time(p, lang="en"):
    """The score while only a changes, and while only b does, each with its slope at the greys of the photo."""
    w, n = WORDS[lang], {k: v if isinstance(v, tuple) else float(v) for k, v in _numbers(p).items()}
    curves = (lambda t: _score(n, t, n["b"])), (lambda t: _score(n, n["a"], t))
    values = [c(i / 20) for c in curves for i in range(21)]
    low, high = min(values), max(values)
    room = 0.12 * (high - low)
    low, high, parts = low - room, high + room, []
    for c, name, other, at, g, color in ((curves[0], "a with b", n["b"], n["a"], n["ga"], "blue"),
                                         (curves[1], "b with a", n["a"], n["b"], n["gb"], "orange")):
        f = Graph((0, 1), (low, high), (250, 190), names=(w[name].format(f"{other:g}"), w["score z"]),
                  xticks=(0, 0.5, 1), yticks=round_ticks(low, high, 4))
        f.curve(c, 0, 1, color, width=2.2)
        f.tangent((at, n["z0"]), g, "green", length=110, width=2.2)
        f.point((at, n["z0"]), color="ink", r=4)
        parts.append(f)
    return row(*parts, gap=36)


# ---- checkpoints 2 and 3: the plane of the two greys, close up

def _close_up(points, room: float = 250, margin: float = 0.03) -> Plane:
    """The greys around the photo's point, a to the right and b upwards, wide enough for `points`: a square."""
    xs, ys = [float(q[0]) for q in points], [float(q[1]) for q in points]
    half = max(max(xs) - min(xs), max(ys) - min(ys)) / 2 + margin
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    f = Plane(x=(cx - half, cx + half), y=(cy - half, cy + half), scale=room / (2 * half), pad=30)
    x0, x1, y0, y1 = f.x0, f.x1, f.y0, f.y1
    f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "gray", opacity=0, width=1)
    step = 0.1 if half > 0.12 else 0.05
    for k in range(round(1 / step) + 1):  # only greys: from 0 to 1
        t = k * step
        if x0 <= t <= x1:
            f.note((t, y0), f"{t:g}", offset=(0, 12))
        if y0 <= t <= y1:
            f.note((x0, t), f"{t:g}", offset=(-7, 0), anchor="end")
    f.label((x1, y0), "a", "blue", offset=(14, 0))
    f.label((x0, y1), "b", "orange", offset=(0, -14))
    return f


def _step(n):
    a, b = float(n["a"]), float(n["b"])
    return (a, b), (a + float(n["da"]), b)


def one_has_moved(p, lang="en"):
    """The change of a, and the two ways that are open to b."""
    n = _numbers(p)
    start, moved = _step(n)
    reach = 0.09
    f = _close_up([start, moved, (moved[0], moved[1] + reach), (moved[0], moved[1] - reach)])
    f.segment((moved[0], f.y0), (moved[0], f.y1), "orange", width=1.6, dashed=True)
    f.arrow(start, moved, "blue", width=2.6)
    f.label(moved, f"+{decimal(n['da'])}", "blue", offset=(-6, -14), anchor="end", upright=True)
    f.label((moved[0], moved[1] + reach * 0.7), "?", "orange", offset=(10, 0), upright=True)
    f.label((moved[0], moved[1] - reach * 0.7), "?", "orange", offset=(10, 0), upright=True)
    f.point(start, color="ink", r=4.4)
    return f


def _same_score(n, start, reach):
    """Points of the level line through the photo, up to `reach` along the line that keeps the score by the slopes."""
    p, q, r, ga, gb, size = (float(n[k]) for k in ("p", "q", "r", "ga", "gb", "size"))
    (u, v), out = (ga / size, gb / size), []
    for i in range(-40, 41):
        x, y = -v * reach * i / 40, u * reach * i / 40
        # h along the gradient, with score(x + h u, y + h v) = score(0, 0): A h^2 + B h + C = 0, the root near 0
        A, B, C = p * u * u + q * u * v + r * v * v, size + 2 * p * x * u + q * (x * v + y * u) + 2 * r * y * v, p * x * x + q * x * y + r * y * y
        inner = B * B - 4 * A * C
        if inner >= 0 and B > 0:
            h = -2 * C / (B + math.sqrt(inner))
            out.append((start[0] + x + h * u, start[1] + y + h * v))
    assert all(abs(_score({k: float(n[k]) for k in "pqrc"}, *q) - float(n["z0"])) < 1e-9 for q in out)
    return out


def level_line(p, lang="en"):
    """Both changes, the line of all changes that keep the score by the slopes (green), and the greys at which the
    score is the same in truth (gray, wide)."""
    n = _numbers(p)
    start, moved = _step(n)
    end = (moved[0], moved[1] + float(n["db"]))
    back = tuple(2 * s - e for s, e in zip(start, end))
    f = _close_up([end, back], room=290, margin=0.035)
    f.curve(_same_score(n, start, 0.8 * (f.x1 - f.x0)), color="light", width=6)  # wide: it shows on both sides of the green line
    f.line(start, end, "green", width=2)
    f.arrow(start, moved, "blue", width=2.4)
    f.arrow(moved, end, "orange", width=2.4)
    f.point(start, color="ink", r=4.4)
    f.point(end, color="green", r=4.4)
    f.label(((start[0] + moved[0]) / 2, start[1]), decimal(n["da"]), "blue", upright=True,
            offset=(0, 15 if n["db"] > 0 else -15))
    f.label((moved[0], (moved[1] + end[1]) / 2), decimal(n["db"]).replace("-", MINUS), "orange", offset=(8, 0),
            anchor="start", upright=True)
    return f


def _circle(n):
    """The frame of all pushes of the length L, and the circle on which they end."""
    a, b, L = float(n["a"]), float(n["b"]), float(n["L"])
    f = _close_up([(a - L, b - L), (a + L, b + L)], room=300, margin=0.55 * L)
    f.segment((a - L, b), (a + L, b), "light", width=1.4)
    f.segment((a, b - L), (a, b + L), "light", width=1.4)
    f.ellipse((a, b), (L, 0), (0, L), "gray", opacity=0, width=1.6)
    return f, (a, b), L


def one_length(p, lang="en"):
    """Every push of the length L ends on the circle; at its four ends only one pixel changes."""
    w, n = WORDS[lang], _numbers(p)
    f, (a, b), L = _circle(n)
    for sx, sy, name, color, offset in ((1, 0, "lighter", "blue", (0, 0)), (-1, 0, "darker", "blue", (0, 0)),
                                        (0, 1, "lighter", "orange", (0, -13)), (0, -1, "darker", "orange", (0, 13))):
        at = (a + sx * L, b + sy * L)
        f.point(at, color="gray", r=3)
        letter = "$a$ " if sx else "$b$ "
        if sx:  # inside the circle, where there is room
            f.note(at, letter + w[name], color, offset=(-7 * sx, -11), anchor="end" if sx > 0 else "start")
        else:
            f.note(at, letter + w[name], color, offset=offset)
    f.point((a, b), color="ink", r=4.4)
    return f


def best_push(p, lang="en"):
    """The best push (green), the gradient (purple, only its direction), and the line that keeps the score (dashed)."""
    w, n = WORDS[lang], _numbers(p)
    f, at, L = _circle(n)
    u = (float(n["ga"] / n["size"]), float(n["gb"] / n["size"]))
    spot = lambda d, r: (at[0] + r * L * d[0], at[1] + r * L * d[1])
    along, grow = (-u[1], u[0]), 1.36  # the gradient is drawn a little longer than the push
    f.line(at, spot(along, 1), "gray", width=1.6, dashed=True)
    tip = spot((n["way"] * u[0], n["way"] * u[1]), 1)
    f.arrow(at, spot(u, grow), "purple", width=2.2)
    f.arrow(at, tip, "green", width=3.4)
    f.right_angle(at, spot(u, 1), spot(along, 1), size=11)
    f.point(at, color="ink", r=4.4)
    steep = (1 if u[0] > 0 else -1, 0) if abs(u[0]) > abs(u[1]) else (0, 1 if u[1] > 0 else -1)
    alone = spot((n["way"] * steep[0], n["way"] * steep[1]), 1)
    f.point(alone, color="ink", r=4, hollow=True)
    guides = [(spot((-1, 0), 1), spot((1, 0), 1)), (spot((0, -1), 1), spot((0, 1), 1))]
    taken = [(at, spot(u, grow)), (at, tip), f.visible(at, spot(along, 1)), *f.ellipse_segments(at, (L, 0), (0, L)), alone, *guides]
    side = math.copysign(1, u[0]) if abs(u[0]) > 0.7 else 0  # towards the middle, so that the name stays in the frame
    f.note(spot(u, grow), w["gradient"], "purple", offset=(-12 * side, -math.copysign(14, u[1])))
    middle = spot((n["way"] * u[0], n["way"] * u[1]), 0.6)
    f.note(middle, w["push"], "green", **f.place(middle, w["push"], avoid=taken, axes=False))
    return f


# ---- checkpoint 4: the whole photo

def _shade(s, groups):
    """The colour of a slope: teal where a lighter pixel raises the score, red where it lowers it, stronger when steeper."""
    if s == 0:
        return NONE
    rank = sorted({abs(g) for g, _ in groups}).index(abs(s))
    k = (0.38, 0.68, 1.0)[rank]
    return tuple(round(255 + k * (c - 255)) for c in (UP if s > 0 else DOWN))


def _own(p):
    n = _numbers(p)
    return int(n["ga"]), int(n["gb"])


def slope_map(p, lang="en"):
    """The slope of every pixel as a colour, and the table: how many pixels have which slope."""
    w, groups = WORDS[lang], [tuple(g) for g in p["groups"]]
    s = _slopes(p["mode"], groups, _own(p))
    img = np.array([[_shade(v, groups) for v in line] for line in s], dtype=np.uint8)
    assert all((s == g).sum() == k for g, k in groups)
    f = _picture(img, 7)
    for name, color in (("a", "blue"), ("b", "orange")):
        i, j = AT[name]
        f.window((j - 0.15, i - 0.15), (j + 1.15, i + 1.15), color, width=2.4)
    rows = [*groups, (0, N * N - sum(k for _, k in groups))]
    g = canvas(214, 228)
    g.note((86, 26), w["slope"], "ink", anchor="end")
    g.note((172, 26), w["pixels"], "ink", anchor="end")
    g.segment((20, 42), (180, 42), "gray", width=1)
    for i, (v, k) in enumerate(rows):
        y = 64 + 36 * i
        g.polygon([(22, y - 9), (40, y - 9), (40, y + 9), (22, y + 9)], "rgb({},{},{})".format(*_shade(v, groups)), opacity=1, stroke=False)
        g.polygon([(22, y - 9), (40, y - 9), (40, y + 9), (22, y + 9)], "gray", opacity=0, width=0.8)
        g.label((86, y), str(v).replace("-", MINUS), "ink", anchor="end", upright=True)
        g.label((172, y), str(k), "ink", anchor="end", upright=True)
    return row(f, g, gap=30)


def _coin(p):
    """The slopes, and one photo for which a coin decided the direction of every pixel: its signs. The page says how
    little the score moves in 19 of 20 such photos (selfcheck.py), and this is one of the 19."""
    s, rng = _slopes(p["mode"], [tuple(g) for g in p["groups"]], _own(p)), np.random.default_rng(40 * p["k"][0] + p["k"][1] + 2000)
    while True:
        signs = rng.choice((-1, 1), s.shape)
        if abs(float(_numbers(p)["e"]) * float((s * signs).sum())) < _coin_limit(p):
            return s, signs


def three_photos(p, lang="en"):
    """The photo, the photo with random changes of the size e, and the one changed as the slopes say."""
    w, n = WORDS[lang], _numbers(p)
    img, (s, coin), e = _photo(p["mode"], p["a"], p["b"]), _coin(p), float(n["e"])
    chance = float(n["z0"]) + e * float((s * coin).sum())
    best = img + n["way"] * e * np.sign(s)
    assert abs(float(n["z0"]) + float((s * (best - img)).sum())) < 1e-6 and best.min() > 0 and best.max() < 1
    words = [w["yours"] + ": " + w["is"].format(_signed(n["z0"], 0)), w["coin"] + ": " + w["is"].format(_signed(chance)),
             w["slopes"] + ": " + w["is"].format("0")]
    return row(_picture(img), _picture(img + e * coin), _picture(best), captions=words, gap=26)


# ---- numbers and formulas the pages need that the variant does not hold

def _sum(*terms) -> str:
    """c1 what1 + c2 what2 + …, each number in front of its letters, without a 1."""
    out = ""
    for c, what in terms:
        size = decimal(abs(c)) if not what or abs(c) != 1 else ""
        sign = ("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")
        out += sign + size + what
    return out


def _put(*terms) -> str:
    """The same with numbers in the place of the letters: 12 \\cdot 0.3 + 2 \\cdot 0.2."""
    return _sum(*((c, rf" \cdot {decimal(v)}") if abs(c) != 1 else (c * v, "") for c, v in terms))


def _coin_limit(p) -> float:
    """How little the score moves when a coin decides for every pixel: twice the typical change (its root mean square)."""
    return 2 * float(_numbers(p)["e"]) * math.sqrt(sum(s * s * k for s, k in p["groups"]))


def _steps(v, about: str) -> str:
    return decimal(v) if (10 * v).denominator == 1 else about + rounded(v, 1).removesuffix(".0")


def show(p, lang="en"):
    n, w = _numbers(p), WORDS[lang]
    a, b, ga, gb, size, z = n["a"], n["b"], n["ga"], n["gb"], n["size"], abs(n["z0"])
    steep = max(abs(ga), abs(gb))
    part = lambda g: rf"\frac{{{decimal(n['way'] * g)}}}{{{decimal(size)}}}"
    need, large = z / size, z / size * steep / size  # the push that two pixels alone would need, and its larger change
    about = (100 * large).denominator > 1
    signed = sum(s * k for s, k in p["groups"])
    return {"show": {
        "f": _sum((n["p"], "a^2"), (n["q"], "ab"), (n["r"], "b^2"), (n["c"], "")), "z0": decimal(n["z0"]), "a": decimal(a), "b": decimal(b),
        "ga": decimal(ga), "gb": decimal(gb), "stop": p["mode"] == "stop",
        "ga_f": _sum((2 * n["p"], "a"), (n["q"], "b")), "gb_f": _sum((n["q"], "a"), (2 * n["r"], "b")),
        "ga_n": _put((2 * n["p"], a), (n["q"], b)), "gb_n": _put((n["q"], a), (2 * n["r"], b)),
        "mixed": _sum((n["q"], "ab")), "mixed_a": _sum((n["q"], "b")), "alone_b": _sum((n["r"], "b^2")), "c": decimal(n["c"]),
        "ga_black": decimal(2 * n["p"] * a), "a_up": ga > 0, "b_up": gb > 0,
        "a_times": decimal(abs(ga)), "b_times": decimal(abs(gb)),
        "a_steeper": abs(ga) > abs(gb), "steeper": w["first"] if abs(ga) > abs(gb) else w["second"],
        "da": decimal(n["da"]), "effect": decimal(ga * n["da"]), "undo": decimal(-ga * n["da"]), "db": decimal(n["db"]),
        "both": _sum((ga, r"\,\Delta a"), (gb, r"\,\Delta b")),
        "L": decimal(n["L"]), "size": decimal(size), "squares": f"{decimal(ga * ga)} + {decimal(gb * gb)}",
        "push_f": tuple(f"{decimal(n['L'])} \\cdot {part(g)}" for g in (ga, gb)), "push": tuple(equals(d) for d in n["push"]),
        "moves": decimal(n["L"] * size), "alone": decimal(n["L"] * steep), "steep": decimal(steep),
        "z": decimal(z), "need": equals(need, 2), "large": rounded(large, 2) if about else decimal(large), "about": about,
        "grey": decimal(a if abs(ga) > abs(gb) else b), "darker": n["way"] * (ga if abs(ga) > abs(gb) else gb) < 0,
        "rows": [(decimal(s), k) for s, k in p["groups"]], "zero": N * N - sum(k for _, k in p["groups"]),
        "pulls": " + ".join(rf"{k} \cdot {abs(s)}" for s, k in p["groups"]), "total": n["total"],
        "e": rf"\frac{{{decimal(z)}}}{{{n['total']}}} {equals(n['e'], 5)}", "steps": _steps(255 * n["e"], w["about"]),
        "signed": str(signed), "count": sum(k for _, k in p["groups"]), "coin": rounded(math.ceil(10 * _coin_limit(p)) / 10, 1),
    }}
