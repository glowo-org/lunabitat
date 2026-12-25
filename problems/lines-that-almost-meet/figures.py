"""Figures of lines-that-almost-meet (D-020), and the numbers its pages show (`show`).

One colour for one role on every page. The four lines of a detector are blue, orange, teal and red
(l_1 to l_4), on every page that draws them. Green is the answer of the unit vector: the best line
(checkpoint 1), the best point (checkpoints 2 and 3), the direction that four nearly parallel lines
share. Purple is a leftover: the distance of an edge point from a line. Gray is what another method
gives (the line of vertical leftovers, the pixel of the shortcut), the crossings of two lines, the
centroid, and every guide. Edge points are ink.

Images are drawn with `y_down=True`. Briefs draw the givens only: the edge points and their centroid
(which the brief gives), the four lines. The best line, the best point, the shortcut's pixel and the
shared direction are drawn on after pages only.

The lines are drawn in one fixed frame, from -7 to 7 both ways: every variant's answer is at most 4
from the pixel (0, 0), every nearly parallel line passes within 3.3 of it, and no two nearly parallel
lines cross inside the frame (variants.py). The enlarged view of checkpoint 2 shows a square of 4 by
4 around the answer, which holds all six crossings; the one of checkpoint 3 a square of 2 by 2
around the two pixels it compares, which are 0.08 apart or more. Neither writes coordinates beside
its points: the lines leave no room that is free on every variant, so the captions hold the numbers.

The fixed examples are no variant's numbers. The lines of the overview (OVERVIEW) are drawn without
numbers, and variants.py holds no mirror image of them. The line of the distance example has the
normal (5, 12) / 13, and no variant's line has it (the whole normals of the variants have a^2 + b^2
of 2, 5, 10, 13, 17 or 25).
"""
import math
from fractions import Fraction

from draw import Plane, fit, row, tick_step

LINE_COLOURS = ("blue", "orange", "teal", "red")
NAMES = ("l_1", "l_2", "l_3", "l_4")
FRAME = 7                 # the lines are drawn from -FRAME to FRAME
ZOOM = 2                  # an enlarged view shows the answer and ZOOM around it
OVERVIEW = [[1, 5, -9], [1, 1, -3], [3, -5, 8], [3, -1, -4]]  # four lines that almost meet, for the overview
OVERVIEW_AT = (1.5, 2.0)  # the middle of its enlarged view
EXAMPLE_LINE = (5, 12, -78)  # the distance example of checkpoint 1: (5/13, 12/13, -6)
EXAMPLE_PIXELS = (((4, 7), 2), ((1, 5), -1))  # two pixels and their distances from it
# the words drawn inside figures, by page language (D-021)
WORDS = {
    "en": {"right angle": "distances at a right angle", "columns": "leftovers along the columns"},
    "vi": {"right angle": "khoảng cách vuông góc", "columns": "phần dư dọc theo cột"},
}


# ---- numbers, in fractions

def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _gram(rows):
    n = len(rows[0])
    return [[sum(r[i] * r[j] for r in rows) for j in range(n)] for i in range(n)]


def _primitive(v):
    """The whole vector along v with no common factor, its last entry that is not zero positive."""
    g = math.gcd(*v)
    w = [x // g for x in v]
    return [-x for x in w] if next(x for x in reversed(w) if x) < 0 else w


def _edge(pts):
    """The best line through edge points: centroid, D, D^T D, its eigenvalues, the whole normal n and
    the whole direction t of the line."""
    count = len(pts)
    C = (sum(x for x, _ in pts) // count, sum(y for _, y in pts) // count)
    D = [[x - C[0], y - C[1]] for x, y in pts]
    S = _gram(D)
    (sxx, sxy), (_, syy) = S
    root = math.isqrt((sxx - syy) ** 2 + 4 * sxy * sxy)
    big, small = (sxx + syy + root) // 2, (sxx + syy - root) // 2
    n = _primitive([sxy, small - sxx])
    t = [-n[1], n[0]]
    q = _dot(n, n)
    m = Fraction(sxy, sxx)                       # the line of vertical leftovers, y = m x + k
    k = C[1] - m * C[0]
    vertical = syy - Fraction(sxy * sxy, sxx)    # its squared leftovers along the columns
    return {"C": C, "D": D, "S": S, "big": big, "small": small, "n": n, "t": t, "q": q, "m": m, "k": k,
            "vertical": vertical, "vertical_square": vertical / (1 + m * m)}


def _smallest(rows):
    """Four lines as rows: A^T A, its smallest eigenvalue (a whole number in every variant), the whole
    eigenvector w for it, and the pixel of ordinary least squares with the last entry fixed to 1."""
    G = _gram(rows)
    trace = G[0][0] + G[1][1] + G[2][2]
    minors = G[0][0] * G[1][1] - G[0][1] ** 2 + G[0][0] * G[2][2] - G[0][2] ** 2 + G[1][1] * G[2][2] - G[1][2] ** 2
    det = _dot(G[0], _cross(G[1], G[2]))
    lam = next(v for v in range(0, trace + 1) if v ** 3 - trace * v * v + minors * v - det == 0)  # the smallest whole root
    shifted = [[G[i][j] - (lam if i == j else 0) for j in range(3)] for i in range(3)]
    w = _primitive(next(c for c in (_cross(shifted[0], shifted[1]), _cross(shifted[0], shifted[2])) if any(c)))
    d = G[0][0] * G[1][1] - G[0][1] ** 2
    fixed = [Fraction(-(G[0][2] * G[1][1] - G[1][2] * G[0][1]), d), Fraction(-(G[0][0] * G[1][2] - G[0][1] * G[0][2]), d)]
    return {"G": G, "lam": lam, "shifted": shifted, "w": w, "N": _dot(w, w), "fixed": fixed}


# ---- how a number is written: in a formula (LaTeX) and inside a figure (plain)

def _tex(v):
    """A fraction for a formula: an integer as an int, else LaTeX."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _whole_root(n: int):
    r = math.isqrt(n)
    return r if r * r == n else None


def _root(n: int) -> str:
    """sqrt(n) for a formula: a whole number when it is one."""
    r = _whole_root(n)
    return str(r) if r is not None else rf"\sqrt{{{n}}}"


def _over_root(n: int, entries) -> str:
    """Whole entries over sqrt(n), in a sentence: `\\tfrac{1}{\\sqrt{5}}(2,\\ 1,\\ -31)`, and plain
    fractions when the root is a whole number."""
    r = _whole_root(n)
    if r is not None:
        return r"\left(" + r",\ ".join(str(_tex(Fraction(x, r))) for x in entries) + r"\right)"
    return rf"\tfrac{{1}}{{\sqrt{{{n}}}}}\,(" + r",\ ".join(str(x) for x in entries) + ")"


def _over_root_number(n: int, k: int) -> str:
    """k / sqrt(n) for a formula: a fraction when the root is whole, a multiple of the root when n divides k."""
    r = _whole_root(n)
    if r is not None:
        return str(_tex(Fraction(k, r)))
    sign = "-" if k < 0 else ""
    if k % n == 0:
        return sign + ("" if abs(k) == n else str(abs(k) // n)) + rf"\sqrt{{{n}}}"
    return sign + rf"\tfrac{{{abs(k)}}}{{\sqrt{{{n}}}}}"


def _column_over_root(n: int, entries) -> str:
    """The same as a column."""
    r = _whole_root(n)
    if r is not None:
        return r"\begin{bmatrix} " + r" \\[0.35em] ".join(str(_tex(Fraction(x, r))) for x in entries) + r" \end{bmatrix}"
    return rf"\frac{{1}}{{\sqrt{{{n}}}}} \begin{{bmatrix}} " + r" \\ ".join(str(x) for x in entries) + r" \end{bmatrix}"


def _pair_tex(v) -> str:
    return r"\left(" + r",\ ".join(str(_tex(x)) for x in v) + r"\right)"


def _formula(coefficients, names) -> str:
    """`2x - 3y + 3` from (2, -3, 3) and ("x", "y", "")."""
    out = ""
    for c, name in zip(coefficients, names):
        if c == 0:
            continue
        size = _tex(abs(c))
        term = name if (size == 1 and name) else f"{size}{name}"
        out += (" - " if c < 0 else " + ") + term if out else ("-" if c < 0 else "") + term
    return out or "0"


def _line_formula(m, k) -> str:
    """`y = \\tfrac{2}{3}x + 16`, and in decimals when a fraction would be heavy to read."""
    if max(Fraction(m).denominator, Fraction(k).denominator) <= 9:
        return "y = " + _formula([m, k], ("x", ""))
    return rf"y \approx {float(m):.2f}x {'-' if k < 0 else '+'} {abs(float(k)):.2f}"


def _poly(trace: int, det: int) -> str:
    return rf"\lambda^2 - {trace}\lambda + {det}"


def _decimal(v, places=2) -> str:
    return f"{float(v):.{places}f}"


def _apart_decimal(v, than) -> str:
    """A decimal for a number that only has to be compared with `than`: enough places to tell them apart."""
    places = next(k for k in range(1, 9) if 10.0 ** -k < abs(float(v) - float(than)) / 2)
    return f"{float(v):.{max(places, 2)}f}"


def _num(v) -> str:
    """A fraction inside a figure: 3/5, −3/5."""
    v = Fraction(v)
    body = str(abs(v.numerator)) + (f"/{v.denominator}" if v.denominator != 1 else "")
    return ("−" if v < 0 else "") + body


def _pair(q) -> str:
    return "(" + ", ".join(_num(t) for t in q) + ")"


# ---- lines in an image

def _seg_distance(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _draw_lines(f, lines, names=NAMES, width=2.2, clear=()):
    """Lines (a, b, c) in their colours. Each name stands beside its own line, at the place along it
    and on the side where the other lines, the frame and the names before it leave most room: four
    nearly parallel lines leave no room for `place`, which looks around one point only. `clear` holds
    points that a name must not stand beside. Returns the
    drawn pieces, for `place`."""
    segs = []
    for k, l in enumerate(lines):
        f.line_abc(l, LINE_COLOURS[k], width=width)
        segs.append(f.visible_abc(l))
    left, top = f.px((f.x0, f.y0))
    right, bottom = f.px((f.x1, f.y1))
    taken = []
    for k, l in enumerate(lines):
        if not names or not segs[k]:
            continue
        a, b = f.px(segs[k][0]), f.px(segs[k][1])
        length = math.dist(a, b) or 1.0
        normal = ((b[1] - a[1]) / length, -(b[0] - a[0]) / length)
        best = None
        for step in range(2, 49):
            t = step / 50
            for side in (1, -1):
                x, y = a[0] + t * (b[0] - a[0]) + side * 12 * normal[0], a[1] + t * (b[1] - a[1]) + side * 12 * normal[1]
                room = min([_seg_distance((x, y), f.px(s[0]), f.px(s[1])) for j, s in enumerate(segs) if s and j != k]
                           + [x - left - 4, right - x - 4, y - top - 4, bottom - y - 4]
                           + [math.dist((x, y), q) - 10 for q in taken] + [math.dist((x, y), f.px(q)) - 24 for q in clear] + [26.0])
                if best is None or room > best[0] + 0.5:
                    best = (room, (x, y), t)
        _, (x, y), t = best
        at = (segs[k][0][0] + t * (segs[k][1][0] - segs[k][0][0]), segs[k][0][1] + t * (segs[k][1][1] - segs[k][0][1]))
        on = f.px(at)
        f.label(at, names[k], LINE_COLOURS[k], offset=(x - on[0], y - on[1]), anchor="middle")
        taken.append((x, y))
    return [s for s in segs if s]


def _road(lines, names=NAMES, scale=21.0, numbers=True, clear=()):
    """The image from -FRAME to FRAME, y down, with the lines; no name stands beside a point of `clear`."""
    f = Plane(x=(-FRAME, FRAME), y=(-FRAME, FRAME), y_down=True, scale=scale, pad=24)
    step = tick_step(scale)
    f.grid(step)
    if numbers:
        f.numbers(step)
    return f, _draw_lines(f, lines, names, clear=clear)


def _zoom_frame(at, half=ZOOM, room=312.0, numbers=True):
    """A square of 2 `half` by 2 `half` around `at`, its middle moved to the nearest half of `half`."""
    cx, cy = (round(float(v) / (half / 2)) * (half / 2) for v in at)
    f = Plane(x=(cx - half, cx + half), y=(cy - half, cy + half), y_down=True, scale=room / (2 * half), pad=24)
    f.grid(half / 4)
    if numbers:
        f.numbers(1)
    return f


def _crossings(lines):
    out = []
    for i in range(len(lines)):
        for j in range(i):
            X, Y, W = _cross(lines[i], lines[j])
            if W:
                out.append((X / W, Y / W))
    return out


def _inside(f, q, margin=0.0):
    return f.x0 + margin <= q[0] <= f.x1 - margin and f.y0 + margin <= q[1] <= f.y1 - margin


def _zoom(lines, at, room=312.0, numbers=True):
    """The enlarged view: the lines without names, and the points where two of them cross (hollow, gray)."""
    f = _zoom_frame(at, room=room, numbers=numbers)
    avoid = _draw_lines(f, lines, names=None, width=2.0)
    dots = [c for c in _crossings(lines) if _inside(f, c)]
    for c in dots:
        f.point(c, color="gray", r=3.4, hollow=True)
    return f, avoid + dots


# ---- the overview

def almost_meet(p, lang="en"):
    """Four lines of a detector: as a camera sees them, and the place where they seem to meet, enlarged."""
    f, _ = _road(OVERVIEW, names=None, scale=17.0, numbers=False)
    cx, cy = OVERVIEW_AT
    f.polygon([(cx - ZOOM, cy - ZOOM), (cx + ZOOM, cy - ZOOM), (cx + ZOOM, cy + ZOOM), (cx - ZOOM, cy + ZOOM)], "gray", opacity=0.0, width=1.4)
    g, _ = _zoom(OVERVIEW, OVERVIEW_AT, room=240.0, numbers=False)
    return row(f, g, between="→", gap=44)


# ---- checkpoint 1: a line through four edge points

def signed_distance(p, lang="en"):
    """The distance example: a line with its unit normal, and a pixel on each side with its distance."""
    a, b, c = EXAMPLE_LINE
    r = math.hypot(a, b)
    n = (a / r, b / r)
    f = Plane(x=(0, 10), y=(1, 9), y_down=True, scale=34, pad=22)
    f.grid()
    f.numbers(1)
    f.line_abc(EXAMPLE_LINE, "ink", width=2)
    start = (6, 4)
    f.arrow(start, (start[0] + n[0], start[1] + n[1]), "gray", width=2.2)
    f.label((start[0] + n[0], start[1] + n[1]), "n", "gray", offset=(12, 4))
    for q, dist in EXAMPLE_PIXELS:
        foot = (q[0] - dist * n[0], q[1] - dist * n[1])
        f.segment(foot, q, "purple", width=2.6)
        f.right_angle(foot, q, start, "purple", size=7)
        f.point(q, r=4.5)
        mid = ((q[0] + foot[0]) / 2, (q[1] + foot[1]) / 2)
        f.label(mid, ("+" if dist > 0 else "−") + str(abs(dist)), "purple", offset=(-13, 4), anchor="end", upright=True)
        f.label(q, _pair(q), "ink", offset=(10, 14 if dist > 0 else -10), anchor="start")
    return f


def _image(points, room=300, clear=30, high=34):
    """A piece of the image around points, y down, with grid and numbers."""
    x, y, s = fit(list(points), room=room, high=high, low=10, clear=clear)
    f = Plane((max(x[0], 0), x[1]), (max(y[0], 0), y[1]), y_down=True, scale=s, pad=24)  # an image has no pixel before 0
    step = tick_step(s)
    f.grid(step)
    f.numbers(step)
    return f


def edge_points(p, lang="en"):
    """The four edge points with their coordinates, and their centroid (the brief gives it). No line."""
    pts = [tuple(q) for q in p["pts"]]
    C = _edge(pts)["C"]
    f = _image(pts, room=380, clear=44)
    f.point(C, color="gray", r=4.5, hollow=True)
    for q in pts:
        f.point(q, r=4.5)
    for q in pts:
        X, Y = f.px(q)
        close = any(0 < f.px(o)[0] - X < 50 and abs(f.px(o)[1] - Y) < 8 for o in pts)
        if close and X - f.px((f.x0, q[1]))[0] < 40:  # no room on its left or right: written under it, from its left edge
            f.label(q, _pair(q), "ink", offset=(-8, 20), anchor="start")
        else:
            f.label(q, _pair(q), "ink", **f.place(q, _pair(q), pts + [C], dist=12))
    f.label(C, "\\bar{P}", "gray", **f.place(C, "P", pts + [C], dist=12))
    return f


def two_leftovers(p, lang="en"):
    """The best line with the distances at a right angle, next to the line of vertical leftovers."""
    w = WORDS.get(lang, WORDS["en"])
    pts = [tuple(q) for q in p["pts"]]
    e = _edge(pts)
    C, n, t, q = e["C"], e["n"], e["t"], e["q"]
    m, k = float(e["m"]), float(e["k"])
    feet = [(x - _dot((x - C[0], y - C[1]), n) * n[0] / q, y - _dot((x - C[0], y - C[1]), n) * n[1] / q) for x, y in pts]
    below = [(x, m * x + k) for x, _ in pts]
    frame = pts + feet + below
    panels = []
    for kind in ("right angle", "columns"):
        f = _image(frame, room=320, clear=16, high=30)
        if kind == "right angle":
            f.line(C, (C[0] + t[0], C[1] + t[1]), "green", width=2.2)
            for a, b in zip(feet, pts):
                f.segment(a, b, "purple", width=2.8)
                if math.dist(f.px(a), f.px(b)) >= 14:
                    side = 5 if _dot((C[0] - a[0], C[1] - a[1]), t) >= 0 else -5  # towards the middle of the line
                    f.right_angle(a, b, (a[0] + side * t[0], a[1] + side * t[1]), "purple", size=6)
        else:
            f.line((0, k), (1, k + m), "gray", width=2.2)
            for a, b in zip(below, pts):
                f.segment(a, b, "purple", width=2.8)
        for b in pts:
            f.point(b, r=4.2)
        panels.append(f)
    return row(*panels, captions=[w["right angle"], w["columns"]], gap=30)


# ---- checkpoint 2: four lines that almost meet

def four_lines(p, lang="en"):
    """The four lines of A in the image. Nothing of the answer."""
    return _road(p["A"])[0]


def best_point(p, lang="en"):
    """After: the place where the lines almost meet, enlarged, with the six crossings and the answer."""
    a = _smallest(p["A"])
    vp = (Fraction(a["w"][0], a["w"][2]), Fraction(a["w"][1], a["w"][2]))
    f, _ = _zoom(p["A"], vp)
    f.point(vp, color="green", r=5.5)
    return f


# ---- checkpoint 3: the shortcut

def far_lines(p, lang="en"):
    """The four nearly parallel lines of B. Nothing of the answer."""
    return _road(p["B"])[0]


def two_answers(p, lang="en"):
    """After: the answer enlarged once more (a square of 2 by 2), with the pixel of the unit vector
    (green) and the pixel of the shortcut (gray, hollow). The caption has their numbers."""
    a = _smallest(p["A"])
    vp = (Fraction(a["w"][0], a["w"][2]), Fraction(a["w"][1], a["w"][2]))
    fixed = tuple(a["fixed"])
    f = _zoom_frame(((vp[0] + fixed[0]) / 2, (vp[1] + fixed[1]) / 2), half=1)
    _draw_lines(f, p["A"], names=None, width=2.0)
    f.point(fixed, color="gray", r=5.5, hollow=True)
    f.point(vp, color="green", r=5.5)
    return f


def far_point(p, lang="en"):
    """After: the lines of B, the direction that the unit vector gives (green, a head at each end)
    and the pixel that the shortcut returns (gray, hollow). The caption has their numbers."""
    b = _smallest(p["B"])
    d = b["w"][:2]
    size = math.hypot(*d)
    u = (d[0] / size, d[1] / size)
    fixed = tuple(float(v) for v in b["fixed"])
    f, avoid = _road(p["B"], clear=[fixed])
    # the arrow: 3 units long, beside the lines, where it is furthest from them and from the pixel
    normal = (-u[1], u[0])
    best = None
    for side in (5.2, -5.2, 4.6, -4.6):
        for along in (0.0, -1.5, 1.5):
            start = (side * normal[0] + (along - 1.5) * u[0], side * normal[1] + (along - 1.5) * u[1])
            tip = (start[0] + 3 * u[0], start[1] + 3 * u[1])
            if not (_inside(f, start, 0.6) and _inside(f, tip, 0.6)):
                continue
            mid = f.px(((start[0] + tip[0]) / 2, (start[1] + tip[1]) / 2))
            room = min(_seg_distance(mid, f.px(s[0]), f.px(s[1])) for s in avoid)
            if best is None or room > best[0] + 2:
                best = (room, start, tip)
    _, start, tip = best
    mid = ((start[0] + tip[0]) / 2, (start[1] + tip[1]) / 2)
    f.arrow(mid, tip, "green", width=2.8)    # a direction has no sign: a head at each end
    f.arrow(mid, start, "green", width=2.8)
    f.point(fixed, color="gray", r=5.5, hollow=True)
    return f


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """What the pages show besides the givens. `e_` belongs to the edge points (checkpoint 1), `a_` to
    the four lines of A (checkpoints 2 and 3), `b_` to the nearly parallel lines of B (checkpoint 3)."""
    pts = p["pts"]
    e = _edge(pts)
    C, n, t, q, S = e["C"], e["n"], e["t"], e["q"], e["S"]
    offset = -_dot(n, C)
    out = {
        "e_C": list(C), "e_D": e["D"], "e_S": S, "e_big": e["big"], "e_small": e["small"],
        "e_poly": _poly(S[0][0] + S[1][1], S[0][0] * S[1][1] - S[0][1] ** 2),
        "e_n_tex": _over_root(q, n), "e_t_tex": _over_root(q, t if t[0] > 0 else [-t[0], -t[1]]),
        "e_c_tex": _over_root_number(q, offset), "e_line_tex": _over_root(q, [*n, offset]),
        "e_reg": _line_formula(e["m"], e["k"]),
        "e_reg_square": _apart_decimal(e["vertical_square"], e["small"]),
    }

    A = p["A"]
    a = _smallest(A)
    G, lam, v, N = a["G"], a["lam"], a["w"], a["N"]
    vp = [Fraction(v[0], v[2]), Fraction(v[1], v[2])]
    fixed = a["fixed"]
    out.update({
        "a_eqs": [_formula(r, ("x", "y", "")) + " = 0" for r in A],
        "a_G": G, "a_lam": lam, "a_shift": a["shifted"], "a_w": v, "a_size": _root(N),
        "a_unit_tex": _column_over_root(N, v), "a_vp_tex": _pair_tex(vp), "a_least": _root(lam),
        "a_misses_tex": _column_over_root(N, [_dot(r, v) for r in A]),
        "a_first_two": "(" + ", ".join(_decimal(x / math.sqrt(N)) for x in v[:2]) + ")",
        "a_vp_decimal": "(" + ", ".join(_decimal(x) for x in vp) + ")",
        "a_longer": _decimal(math.sqrt(N) / v[2]),
        "a_M": [G[0][:2], G[1][:2]], "a_m": [-G[0][2], -G[1][2]], "a_fixed_tex": _pair_tex(fixed),
        "a_shift_by": _decimal(math.dist([float(x) for x in vp], [float(x) for x in fixed])),
    })

    B = p["B"]
    b = _smallest(B)
    d = b["w"][:2]
    out.update({
        "b_eqs": [_formula(r, ("x", "y", "")) + " = 0" for r in B],
        "b_H": b["G"], "b_lam": b["lam"], "b_lam_I": "I" if b["lam"] == 1 else f"{b['lam']}I", "b_shift": b["shifted"],
        "b_unit_tex": _column_over_root(_dot(d, d), b["w"]), "b_d": "(" + ", ".join(str(x) for x in d) + ")",
        "b_fixed": "(" + ", ".join(_decimal(x) for x in b["fixed"]) + ")",
    })
    return out
