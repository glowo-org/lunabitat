"""Figures of two-stretches-at-right-angles (D-020), and the numbers its pages show (`show`).

Three kinds of picture.

A window: three pixels in a row, each shaded the way its brightness grows, with the arrow of its
gradient on it (as in least-squares-gate). Pixel drawings are in pixels, y down.

The plane of gradients: x to the right and y down, as in the image, so that an arrow there points the
way the arrow on its pixel points. The directions q_1 and q_2 live in the same plane.

Space-time (checkpoint 3): the window as an upright square facing the reader, x to the right and y
down as on a screen, and time going away into the page. That is a right-handed frame (x, y, t), so a
cross product computed by the formula points where the right-hand rule says; `_space` holds the
check.

One colour for one role on every page: blue is q_1, the direction of the larger eigenvalue, and what
belongs to it (its shadow, its layer); orange is q_2; ink is a measurement (a gradient on its pixel)
or a vector the page picks (w); gray is a guide, and the gradients where they are only the
background; green is a result (M w, the third direction and the flow). Briefs draw the givens only:
no eigenvalue or eigenvector of the window before checkpoint 1 is passed, no layer, no third
direction, and the eigen-directions of the two windows of checkpoint 4 only on its after page.

The fixed examples (FLAT, EDGE, CORNER) are no variant's: a variant's gradients have entries of size
1 to 3, these have a 0, a half or a 4.
"""
import math
from fractions import Fraction

from draw import Plane, Space, canvas, fit, grey, row, tick_step

FLAT = [[0.5, 0], [0, 0.5], [0.5, 0.5]]      # eigenvalues 3/4 and 1/4
EDGE = [[4, 2], [2, 1], [4, 2]]              # eigenvalues 45 and 0
CORNER = [[4, 1], [-1, 4], [2, 2]]           # eigenvalues 25 and 17
OUTER = [Fraction(3, 5), Fraction(4, 5)]     # the unit vector of the worked outer product (no variant has (3, 4))

WORDS = {
    "en": {"pixel": "pixel {}", "flat": "flat", "edge": "an edge", "corner": "a corner",
           "window_a": "window $A$", "window_b": "window $B$",
           "split": "$w$ and its two shadows", "stretched": "each shadow stretched, and their sum $Mw$",
           "flat_l": "flat: $\\lambda$ = {}, {}", "yours": "${}$, {}: $\\lambda$ = {}, {}",
           "frame0": "this frame", "frame1": "the next frame", "and": "and",
           "your_corner": "a corner"},
    "vi": {"pixel": "điểm ảnh {}", "flat": "phẳng", "edge": "một cạnh", "corner": "một góc (corner)",
           "window_a": "cửa sổ $A$", "window_b": "cửa sổ $B$",
           "split": "$w$ và hai cái bóng của nó", "stretched": "mỗi cái bóng được kéo giãn, và tổng $Mw$",
           "flat_l": "phẳng: $\\lambda$ = {}, {}", "yours": "${}$, {}: $\\lambda$ = {}, {}",
           "frame0": "khung hình này", "frame1": "khung hình tiếp theo", "and": "và",
           "your_corner": "một góc"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- numbers

def _tensor(g):
    return [[sum(r[i] * r[j] for r in g) for j in range(2)] for i in range(2)]


def _eig(M):
    """Eigenvalues of a symmetric 2x2, larger first, and a unit eigenvector of each (floats)."""
    (a, b), (_, c) = M
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    out = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = (b, lam - a) if abs(b) > 1e-12 else ((1, 0) if abs(lam - a) < abs(lam - c) else (0, 1))
        size = math.hypot(x, y)
        out.append((lam, (x / size, y / size)))
    return out


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _frac(v) -> str:
    """A number as LaTeX: whole, or a fraction with its sign in front."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{'-' if v < 0 else ''}\\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _decimal(v) -> str:
    """A number with a denominator of 20 at most, as a decimal."""
    return f"{float(v):.2f}".rstrip("0").rstrip(".")


def _unit_tex(v) -> str:
    """The unit vector along the whole vector v, as a column with the root outside."""
    n = v[0] * v[0] + v[1] * v[1]
    return f"\\tfrac{{1}}{{\\sqrt{{{n}}}}}\\begin{{bmatrix}} {v[0]} \\\\ {v[1]} \\end{{bmatrix}}"


def _typed(v, lang="en") -> str:
    """How a learner types that unit vector."""
    n = v[0] * v[0] + v[1] * v[1]
    return f" {_w(lang)['and']} ".join(f"`{x}/sqrt({n})`" for x in v)


def _third_tex(u) -> str:
    return f"\\tfrac{{1}}{{3}}\\begin{{bmatrix}} {u[0]} \\\\ {u[1]} \\\\ {u[2]} \\end{{bmatrix}}"


# ---- a window as three pixels

def _clipped(poly, a, b, c):
    """The part of a convex polygon where a x + b y <= c (pixels)."""
    out = []
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        s0, s1 = a * x0 + b * y0 - c, a * x1 + b * y1 - c
        if s0 <= 0:
            out.append((x0, y0))
        if (s0 < 0 < s1) or (s1 < 0 < s0):
            t = s0 / (s0 - s1)
            out.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
    return out


def _g(v) -> str:
    return f"{v:g}".replace("-", "−")


def _strip(f, g, at, cell, gap, longest, lang, bands=9):
    """Three pixels in a row on the canvas `f`, the first with its top left corner at `at`. Each is
    shaded the way its brightness grows, steeper for a longer gradient, with the arrow of its
    gradient on it, its number over it and the gradient's two numbers under it."""
    w = _w(lang)
    for k, (ix, iy) in enumerate(g):
        x0, y0 = at[0] + k * (cell + gap), at[1]
        cx, cy = x0 + cell / 2, y0 + cell / 2
        square = [(x0, y0), (x0 + cell, y0), (x0 + cell, y0 + cell), (x0, y0 + cell)]
        size = math.hypot(ix, iy)
        if size < 1e-9:
            f.polygon(square, grey(0.62), opacity=1, stroke=False)
        else:
            ux, uy = ix / size, iy / size
            reach = cell / 2 * (abs(ux) + abs(uy))             # the corners lie this far along the gradient
            for j in range(bands):
                lo, hi = -reach + 2 * reach * j / bands, -reach + 2 * reach * (j + 1) / bands
                piece = _clipped(_clipped(square, ux, uy, ux * cx + uy * cy + hi), -ux, -uy, -(ux * cx + uy * cy + lo))
                if len(piece) >= 3:
                    mid = (j + 0.5) / bands - 0.5               # -0.5 at the dark end, 0.5 at the bright end
                    f.polygon(piece, grey(0.62 + 0.72 * mid * size / longest), opacity=1, stroke=False)
            length = max(0.2 * cell, 0.44 * cell * size / longest)
            f.arrow((cx - ux * length / 2, cy - uy * length / 2), (cx + ux * length / 2, cy + uy * length / 2), "ink",
                    width=2.4 if cell >= 80 else 2.0)
        f.polygon(square, "gray", opacity=0, width=1.2)
        f.note((cx, y0 - 13), w["pixel"].format(k + 1) if cell >= 80 else str(k + 1), "gray")
        f.label((cx, y0 + cell + 17), f"({_g(ix)}, {_g(iy)})", "ink")


def _longest(*windows):
    return max(math.hypot(*r) for g in windows for r in g)


def _window(g, lang, cell=100, gap=26, longest=None):
    """A window on a drawing of its own."""
    f = canvas(3 * cell + 2 * gap + 12, 30 + cell + 34)
    _strip(f, g, (6, 30), cell, gap, longest or _longest(g), lang)
    return f


# ---- the plane of gradients

def _plane(points, room=300, high=44, margin=1, clear=20):
    x, y, s = fit([(0, 0), *points], room=room, high=high, low=2, margin=margin, clear=clear)
    f = Plane(x, y, y_down=True, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes(names=("x", "y"))
    f.numbers(step)
    return f


def _square(reach, room=300):
    """The plane of gradients from -reach to reach both ways, y down."""
    f = Plane((-reach, reach), (-reach, reach), y_down=True, scale=room / (2 * reach), pad=24)
    f.grid(1).axes(names=("x", "y"))
    f.numbers(1)
    return f


def _gradients(f, g):
    """The gradients of a window as thin gray arrows from the origin; returns them for `place`."""
    for r in g:
        f.vector(r, "gray", width=1.5)
    return [((0, 0), tuple(r)) for r in g]


def _units(p):
    """q_1 and q_2 as the pages write them (floats)."""
    return [tuple(x / math.hypot(*v) for x in v) for v in (p["v1"], p["v2"])]


def _directions(p, with_gradients: bool):
    q1, q2 = _units(p)
    if with_gradients:
        f = _square(max(abs(x) for r in p["G"] for x in r) + 0.5)
        avoid = [((0, 0), tuple(r)) for r in p["G"]]
    else:
        f = Plane((-1.5, 1.5), (-1.5, 1.5), y_down=True, scale=88, pad=24)
        f.grid(0.5).axes(names=("x", "y"))
        f.numbers(1)
        circle = [(math.cos(2 * math.pi * k / 96), math.sin(2 * math.pi * k / 96)) for k in range(96)]
        f.polygon(circle, "gray", opacity=0, width=1.1, dashed=True)
        avoid = list(zip(circle[::4], circle[4::4] + circle[:1]))
    for q, colour in ((q1, "blue"), (q2, "orange")):
        f.line((0, 0), q, colour, width=1.0)
    f.right_angle((0, 0), q1, q2, size=11 if not with_gradients else 8)
    f.vector(q1, "blue", width=3.2).vector(q2, "orange", width=3.2)
    if with_gradients:
        _gradients(f, p["G"])       # thin, over the thick arrows: one that lies along q_1 or q_2 still shows
    lines = avoid + [((-3 * q[0], -3 * q[1]), (3 * q[0], 3 * q[1])) for q in (q1, q2)]
    for q, colour, name in ((q1, "blue", "q_1"), (q2, "orange", "q_2")):
        f.label(q, name, colour, **f.place(q, name, lines))
    return f


# ---- the overview

def _with_tensor(g, lang, longest, cell=62, gap=8):
    """A small window with its structure tensor under it."""
    wide = 3 * cell + 2 * gap
    f = canvas(wide + 16, 30 + cell + 34 + 78)
    _strip(f, g, (8, 30), cell, gap, longest, lang)
    f.matrix(_tensor(g), at=(8 + wide / 2 - 30, 30 + cell + 42), cell=(46, 28), label="M =")
    return f


def three_windows(p, lang="en"):
    """A flat window, an edge and a corner, each with its structure tensor (fixed examples)."""
    w = _w(lang)
    longest = _longest(FLAT, EDGE, CORNER)
    return row(*(_with_tensor(g, lang, longest) for g in (FLAT, EDGE, CORNER)),
               captions=[w["flat"], w["edge"], w["corner"]], gap=30)


# ---- checkpoint 1: the two directions of a window

def your_window(p, lang="en"):
    """The variant's window (the givens)."""
    return _window(p["G"], lang)


def two_directions(p, lang="en"):
    """After: the gradients from one point, and the unit eigenvectors q_1 and q_2 at a right angle."""
    return _directions(p, True)


# ---- checkpoint 2: two layers

def your_directions(p, lang="en"):
    """The givens of checkpoint 2: q_1 and q_2 on the unit circle."""
    return _directions(p, False)


def _sample(p):
    """The vector w of the after page: a whole step or two along each whole eigenvector, so that its
    shadows are whole multiples of those two vectors."""
    v1, v2 = p["v1"], p["v2"]
    (a, b), (_, c) = p["M"]
    for s, t in ((1, 1), (1, -1), (2, 1), (1, 2), (2, -1)):      # the first that keeps w and M w off both axes
        a1, a2 = [s * v1[0], s * v1[1]], [t * v2[0], t * v2[1]]
        x = [a1[0] + a2[0], a1[1] + a2[1]]
        if all(x) and a * x[0] + b * x[1] and b * x[0] + c * x[1]:
            break
    return x, a1, a2


def split_and_stretch(p, lang="en"):
    """Left: w and its shadows on q_1 and q_2. Right: the shadows stretched by lam1 and lam2, and their sum M w."""
    w = _w(lang)
    x, v1, v2 = _sample(p)
    s1, s2 = [p["lam1"] * t for t in v1], [p["lam2"] * t for t in v2]
    Mx = [s1[0] + s2[0], s1[1] + s2[1]]
    panels = []
    for a, b, total, name, colour, room in ((v1, v2, x, "w", "ink", 230), (s1, s2, Mx, "Mw", "green", 290)):
        f = _plane([a, b, total], room=room, high=40, clear=22)
        for q, c in ((a, "blue"), (b, "orange")):
            f.line((0, 0), q, c, width=1.0)
            f.segment(q, total, "gray", width=1.2, dashed=True)
        f.right_angle(a, (0, 0), total, size=7).right_angle(b, (0, 0), total, size=7)
        f.vector(a, "blue", width=3.0).vector(b, "orange", width=3.0)
        f.vector(total, colour, width=2.4)
        avoid = [((0, 0), tuple(a)), ((0, 0), tuple(b)), ((0, 0), tuple(total)), (tuple(a), tuple(total)), (tuple(b), tuple(total))]
        f.label(total, name, colour, **f.place(total, name, avoid))
        panels.append(f)
    return row(*panels, captions=[w["split"], w["stretched"]], gap=40, between="→")


# ---- checkpoint 3: space-time

FRAME = 1.25      # half the side of the window drawn in a frame


def _st(q):
    """A point (x, y, t) of space-time as a point of the drawing: x stays, t goes into the page (the
    drawing's second axis) and y goes down (against its third axis). The map is a rotation
    (determinant +1), so the picture is as right-handed as (x, y, t) is."""
    return (float(q[0]), float(q[2]), -float(q[1]))


def _view(p):
    """A side to see the scene from, with the window facing the reader and time running away to the
    upper right or the upper left. Of those sides, the one that keeps the arrows of the page apart, at a good part of
    their length, and as far off the three axes as they can be."""
    q1, q2 = ([x / 3 for x in u] for u in (p["u1"], p["u2"]))
    flow = [p["u3"][0] / p["u3"][2], p["u3"][1] / p["u3"][2], 1]
    arrows = [_st(q1), _st(q2), _st(flow)]
    # at the point (u, v, 1) two lines of the after page meet: the line of q_3 and the flow in its frame
    meet = [_st([-t for t in flow]), _st([-flow[0], -flow[1], 0])]

    def score(view):
        if min(view.seen[:3]) < 0.4:
            return None
        return min(min(view.gaps), 1.5 * min(view.off_axes[:3]), 0.9) + 0.1 * min(view.seen)

    return Space.best_view([arrows, meet], turns=[*range(-45, -14, 3), *range(15, 46, 3)], tilts=(12, 16, 20, 24, 28, 32), score=score)


def _space(p, after: bool, lang):
    w = _w(lang)
    turn, tilt = _view(p)
    q1, q2 = ([x / 3 for x in u] for u in (p["u1"], p["u2"]))
    flow = [p["u3"][0] / p["u3"][2], p["u3"][1] / p["u3"][2], 1.0]
    corners = [(-FRAME, -FRAME), (FRAME, -FRAME), (FRAME, FRAME), (-FRAME, FRAME)]
    frames = [[_st((x, y, t)) for x, y in corners] for t in (0, 1)]
    ends = {"x": _st((1.95, 0, 0)), "y": _st((0, 1.75, 0)), "t": _st((0, 0, 2.1))}
    shown = [q for fr in frames for q in fr] + list(ends.values()) + [_st(q1), _st(q2), _st(flow)]
    f = Space((-2, 2), (-2, 2.4), (-2, 2), turn=turn, tilt=tilt, scale=88, pad=30, fit=shown)
    # the side: x to the right, y down the page, t away (higher on the page)
    o = f.project((0, 0, 0))
    ex, ey, et = (f.project(ends[k]) for k in "xyt")
    assert ex[0] - o[0] > 0.8 and ey[1] - o[1] < -0.8 and et[1] > o[1]
    # ... and right-handed: seen from this side, the turn from x to y (clockwise on a screen, y down)
    # has x cross y = t going away from the reader, as the right-hand rule says
    assert _cross((1, 0, 0), (0, 1, 0)) == [0, 0, 1]
    assert (ex[0] - o[0]) * (ey[1] - o[1]) - (ex[1] - o[1]) * (ey[0] - o[0]) < 0   # clockwise on the page (page y is up)
    for k, fr in enumerate(frames):
        f.polygon(fr, "gray", opacity=0.07 if k == 0 else 0.03, width=1.1, dashed=(k == 1))
    for name, e in ends.items():
        f.arrow((0, 0, 0), e, "gray", width=1.2)
        E, O = f.px(e), f.px((0, 0, 0))
        L = math.hypot(E[0] - O[0], E[1] - O[1]) or 1
        f.label(e, name, "gray", offset=((E[0] - O[0]) / L * 12, (E[1] - O[1]) / L * 12))
    avoid = [((0, 0, 0), e) for e in ends.values()] + [(a, b) for fr in frames for a, b in zip(fr, fr[1:] + fr[:1])]
    avoid += [(tuple(1.04 * t for t in e), tuple(1.14 * t for t in e)) for e in ends.values()]   # the names of the axes
    arrows = [(_st(q1), "blue", "q_1"), (_st(q2), "orange", "q_2")]
    if after:
        tip, centre = _st(flow), _st((0, 0, 1))
        f.segment((0, 0, 0), tip, "green", width=1.2)
        far = _st([1.6 * t for t in flow])
        f.segment(tip, far, "green", width=1.2, dashed=True)
        f.arrow(centre, tip, "green", width=3.0)
        f.point(tip, color="green", r=3.2)
        avoid += [((0, 0, 0), far), (centre, tip)]
    for tip, colour, name in arrows[:2]:
        # where the arrow ends: back to this frame along t, and from there across to the axes x and y
        foot = (tip[0], 0.0, tip[2])
        for a, b in ((tip, foot), (foot, (tip[0], 0.0, 0.0)), (foot, (0.0, 0.0, tip[2]))) if not after else ():
            f.segment(a, b, colour, width=1.0, dashed=True)
            avoid.append((a, b))
        f.vector(tip, colour, width=2.4 if after else 3.0)
    avoid += [((0, 0, 0), a[0]) for a in arrows[:2]]
    for tip, colour, name in arrows:
        f.label(tip, name, colour, **f.place(tip, name, avoid))
    # under this frame, from its lower left corner, clear of the edge when that falls to the right
    low, far_low = f.px(frames[0][3]), f.px(frames[0][2])
    fall = max(0.0, (far_low[1] - low[1]) / abs(far_low[0] - low[0]))
    f.note(frames[0][3], w["frame0"], offset=(2, 13 + fall * 6.2 * len(w["frame0"])), anchor="start")
    left, right = f.px(frames[1][0]), f.px(frames[1][1])
    # over the next frame, clear of its sloping edge: at its higher corner, and on the after page at
    # the corner away from the flow (the brief must not say which side that is)
    at_left = flow[0] > 0 if after else left[1] < right[1]
    corner, other = (left, right) if at_left else (right, left)
    slope = max(0.0, (corner[1] - other[1]) / abs(right[0] - left[0]))       # how fast the edge rises under the words
    lift = 11 + slope * 6.2 * len(w["frame1"])
    f.note(frames[1][0 if at_left else 1], w["frame1"], offset=(2 if at_left else -2, -lift), anchor="start" if at_left else "end")
    return f


def two_of_three(p, lang="en"):
    """The two given eigenvectors of T in space-time (the givens)."""
    return _space(p, False, lang)


def third_direction(p, lang="en"):
    """After: the line of q_3, where it crosses the next frame, and the flow there."""
    return _space(p, True, lang)


# ---- checkpoint 4: what a detector reads

def two_windows(p, lang="en"):
    """Windows A and B (the givens)."""
    w = _w(lang)
    longest = _longest(p["GA"], p["GB"])
    return row(_window(p["GA"], lang, cell=88, gap=14, longest=longest),
               _window(p["GB"], lang, cell=88, gap=14, longest=longest),
               captions=[w["window_a"], w["window_b"]], gap=44)


def _cross_panel(g, lang, longest, unit, cell=58, gap=8, half=84):
    """A small window, and under it its two eigen-directions as arrows sqrt(lambda) long, `unit` pixels
    to a unit: the two gradients at a right angle that have the same structure tensor."""
    wide = max(3 * cell + 2 * gap + 4, 2 * half)
    f = canvas(wide + 16, 30 + cell + 34 + 2 * half + 6)
    _strip(f, g, (8 + (wide - 3 * cell - 2 * gap) / 2, 30), cell, gap, longest, lang)
    cx, cy = 8 + wide / 2, 30 + cell + 34 + half + 2
    (l1, q1), (l2, q2) = _eig(_tensor(g))
    f.segment((cx - half, cy), (cx + half, cy), "light", width=1.0)
    f.segment((cx, cy - half), (cx, cy + half), "light", width=1.0)
    for lam, q, colour in ((l1, q1, "blue"), (l2, q2, "orange")):
        size = math.sqrt(max(lam, 0.0)) * unit
        if size < 1.5:
            continue
        if q[0] < 0 or (abs(q[0]) < 1e-9 and q[1] < 0):
            q = (-q[0], -q[1])
        f.arrow((cx, cy), (cx + q[0] * size, cy + q[1] * size), colour, width=3.0)
    f.point((cx, cy), color="ink", r=2.2)
    return f


def flat_edge_corner(p, lang="en"):
    """After: a flat window (fixed), the variant's edge and the variant's corner, each with its two
    eigen-directions drawn sqrt(lambda) long on one scale."""
    w = _w(lang)
    edge_first = p["first"] == "edge"
    edge, corner = (p["GA"], p["GB"]) if edge_first else (p["GB"], p["GA"])
    edge_name, corner_name = ("A", "B") if edge_first else ("B", "A")
    edge_l, corner_l = (p["lamsA"], p["lamsB"]) if edge_first else (p["lamsB"], p["lamsA"])
    longest = _longest(FLAT, edge, corner)
    unit = 78 / math.sqrt(max(edge_l[0], corner_l[0]))
    return row(_cross_panel(FLAT, lang, longest, unit), _cross_panel(edge, lang, longest, unit),
               _cross_panel(corner, lang, longest, unit),
               captions=[w["flat_l"].format("0.75", "0.25"),
                         w["yours"].format(edge_name, w["edge"], *edge_l),
                         w["yours"].format(corner_name, w["your_corner"], *corner_l)], gap=30)


# ---- numbers the pages need that the variant does not hold

def show(p, lang="en"):
    """What the pages write beside the variant's own numbers: the unit eigenvectors and the layers of
    checkpoints 1 and 2 in LaTeX, the cross product and the flow of checkpoint 3, and the traces,
    determinants and Harris responses of checkpoint 4."""
    (a, b), (_, c) = p["M"]
    v1, v2, l1, l2 = p["v1"], p["v2"], p["lam1"], p["lam2"]
    n = v1[0] * v1[0] + v1[1] * v1[1]
    layers = [[[Fraction(lam * v[i] * v[j], n) for j in range(2)] for i in range(2)] for lam, v in ((l1, v1), (l2, v2))]
    x = _sample(p)[0]
    Mx = [a * x[0] + b * x[1], b * x[0] + c * x[1]]
    u1, u2, u3, T = p["u1"], p["u2"], p["u3"], p["T"]
    cr = _cross(u1, u2)
    k = cr[2] // u3[2]
    flow = [Fraction(u3[0], u3[2]), Fraction(u3[1], u3[2])]
    Tu3 = [sum(T[i][j] * u3[j] for j in range(3)) for i in range(3)]
    out = {
        "n": n,
        "q1_tex": _unit_tex(v1), "q2_tex": _unit_tex(v2), "q1_typed": _typed(v1, lang),
        "turned": [-v1[1], v1[0]],
        "L1_tex": [[_frac(t) for t in r] for r in layers[0]], "L2_tex": [[_frac(t) for t in r] for r in layers[1]],
        "slip1": [[l1 * v1[i] * v1[j] for j in range(2)] for i in range(2)],
        "w": x, "Mw": Mx,
        "q1v_tex": _third_tex(u1), "q2v_tex": _third_tex(u2),
        "cross": cr, "cross_k": k, "Tu3": Tu3, "trace_T": T[0][0] + T[1][1] + T[2][2],
        "flow_tex": [_frac(t) for t in flow],
        "uv1_tex": "\\begin{bmatrix} " + " \\\\[0.35em] ".join([_frac(flow[0]), _frac(flow[1]), "1"]) + " \\end{bmatrix}",
        "third_scale": _frac(Fraction(1, u3[2])),
    }
    for name in ("A", "B"):
        (d, e), (_, g) = p["M" + name]
        lams = p["lams" + name]
        R = (d * g - e * e) - Fraction((d + g) ** 2, 20)
        out.update({f"tr{name}": d + g, f"det{name}": d * g - e * e, f"R{name}": _decimal(R)})
    edge = "A" if p["first"] == "edge" else "B"
    corner = "B" if edge == "A" else "A"
    out.update({"edge_name": edge, "corner_name": corner,
                "edge_lams": p["lams" + edge], "corner_lams": p["lams" + corner]})
    return out
