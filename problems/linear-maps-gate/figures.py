"""Figures of linear-maps-gate (D-020).

The patch lies on a screen, so every plane here is drawn with `y_down=True`, except the squared paper
of checkpoint 2's after page, which is there to show the other direction of y. One colour for one
role: blue is e_1 and where a map sends it (the first column), orange e_2 and where it lands (the
second column); purple and teal are the two given points of checkpoint 1 and their images; green is
a corner that is carried along (Q and where it lands) and the point a shear names; the patch is gray
before a step and purple after it; ink, thick, is what a step of checkpoint 2 keeps in place (the
mirror line, the axis of a shear); gray marks guides (axes, the sense of a turn, an angle); red is
the wrong order.

A gate checks, so its briefs draw the givens only: the two points and their images (never the
columns of A or where Q lands), the screen and the step's words as a sign of direction (never where
e_1 or e_2 lands), the two given matrices' columns, the corners of the table. The after pages draw
what the answer means. No widget anywhere: the briefs belong to a gate, and the after pages only
look back.
"""
import math

from draw import Plane, fit, row, tick_step

FAINT = {"blue": "#a9c1f5", "orange": "#f6b896"}  # e_1 and e_2 where they were, under where they land
# a letter F inside the unit square, as it looks on paper (y up); `_letter` puts it on the screen
F_SHAPE = [[0.2, 0.1], [0.2, 0.9], [0.8, 0.9], [0.8, 0.7], [0.4, 0.7], [0.4, 0.58], [0.7, 0.58], [0.7, 0.4],
           [0.4, 0.4], [0.4, 0.1]]
# the overview's pipeline: a left-right flip, then a turn by 20 degrees, clockwise on the screen. No
# variant has either: A has at most one zero entry, turns are by 30, 60, 120 or 150 degrees, and
# mirror lines are at 15 to 75 degrees to the x axis.
FLIP = [[-1, 0], [0, 1]]

# words drawn inside the figures, by page language (D-021)
WORDS = {
    "en": {"patch": "the patch", "after_1": "after the first step", "after_2": "after the second step",
           "before": "before the step $A$", "after_A": "after the step $A$",
           "screen": "your screen, $y$ down", "paper": "squared paper, $y$ up",
           "A": "the step $A$", "B": "the step $B$", "after_B": "after the step $B$"},
    "vi": {"patch": "mảnh ảnh", "after_1": "sau bước thứ nhất", "after_2": "sau bước thứ hai",
           "before": "trước bước $A$", "after_A": "sau bước $A$",
           "screen": "màn hình của bạn, $y$ hướng xuống", "paper": "giấy kẻ ô, $y$ hướng lên",
           "A": "bước $A$", "B": "bước $B$", "after_B": "sau bước $B$"},
}
# the English words of a variant, as the Vietnamese pages say them (show(p, "vi"))
VI = {"clockwise": "theo chiều kim đồng hồ", "counter-clockwise": "ngược chiều kim đồng hồ",
      "lower left to the upper right": "dưới bên trái lên trên bên phải",
      "upper left to the lower right": "trên bên trái xuống dưới bên phải",
      "left": "trái", "right": "phải", "up": "lên trên", "down": "xuống dưới"}


# ---- arithmetic

def _apply(M, v):
    return [M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1]]


def _times(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def _dir(deg, r=1.0):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def _rot(deg):
    c, s = _dir(deg)
    return [[c, -s], [s, c]]


def _B(p):
    """B in floats, from its exact entries [x, y, d] = (x + y sqrt(3)) / d."""
    return [[(x + y * math.sqrt(3)) / d for x, y, d in r] for r in p["B_parts"]]


def _paper(M):
    """The matrix of the same map in coordinates whose y points the other way: F M F, F = diag(1, -1)."""
    return [[M[0][0], -M[0][1]], [-M[1][0], M[1][1]]]


def _pair(v):
    return "(" + ", ".join(str(t) for t in v).replace("-", "−") + ")"


# ---- planes

def _widen(lo_hi, other, share=0.7):
    """A whole-number range grown on both sides to at least `share` of the other range, so that a
    thin frame leaves room for labels beside its arrows."""
    lo, hi = lo_hi
    need = math.ceil(share * (other[1] - other[0])) - (hi - lo)
    return (lo - need // 2 - need % 2, hi + need // 2) if need > 0 else lo_hi


def _frame(points, room, high=26, low=8, clear=26, numbers=True):
    """A screen (y down) that holds the origin and the points, with its grid and axes; never much
    narrower than it is tall, nor the other way round."""
    x, y, s = fit([(0, 0)] + [tuple(q) for q in points], room=room, high=high, low=low, clear=clear)
    x, y = _widen(x, y), _widen(y, x)
    f = Plane(x, y, y_down=True, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes()
    if numbers:
        f.numbers(step)
    return f


def _unit(reach=1.6, scale=74, y_down=True, circle=True):
    """The plane around the unit circle."""
    f = Plane(x=(-reach, reach), y=(-reach, reach), y_down=y_down, scale=scale, pad=20)
    f.grid(0.5 if scale >= 45 else 1).axes()
    if circle:
        f.turn_arrow((0, 0), 1, 0, 360, "light", width=1.2, head=False)
    return f


def _axes(f):
    """The two axes as segments, for `place(avoid=...)`: a label never sits on an axis."""
    return [seg for seg in (f.visible((0, 0), (1, 0)), f.visible((0, 0), (0, 1))) if seg]


def _arrows(f, arrows, avoid=(), dist=12):
    """Arrows from the origin [(v, colour, name)], each name placed clear of the arrows and of `avoid`."""
    lines = [((0, 0), v) for v, _, _ in arrows] + list(avoid) + _axes(f)
    for v, colour, _ in arrows:
        f.vector(v, colour, width=2.6)
    for v, colour, name in arrows:
        if name:
            f.label(v, name, colour, **f.place(v, name, lines, dist=dist))


def _edges(shape):
    return [(a, b) for a, b in zip(shape, shape[1:] + shape[:1])]


# ---- the overview

def _letter(scale=1.2):
    """The F inside the patch [-1, 1]^2, as it reads on a screen: its bar at the top (small y)."""
    return [(scale * x - scale / 2, scale / 2 - scale * y) for x, y in F_SHAPE]


def pipeline(p, lang="en"):
    """A patch through a two-step pipeline: a flip, then a small turn. The origin stays at the centre."""
    patch = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    w = WORDS.get(lang, WORDS["en"])
    panels = []
    for M in (None, FLIP, _times(_rot(20), FLIP)):
        f = Plane(x=(-1.7, 1.7), y=(-1.7, 1.7), y_down=True, scale=52, pad=12)
        f.grid(0.5).axes()
        moved = (lambda q: _apply(M, q)) if M else (lambda q: q)
        f.polygon([moved(q) for q in patch], "gray", opacity=0.12, width=1.2)
        f.polygon([moved(q) for q in _letter()], "purple", opacity=0.25)
        panels.append(f)
    return row(*panels, between="→", gap=40, captions=[w["patch"], w["after_1"], w["after_2"]])


# ---- checkpoint 1: a map from two points

def given_points(p, lang="en"):
    """The two given points, and where the step sends them. Neither the columns of A nor where Q lands:
    the fields ask for them."""
    u1, u2, w1, w2 = p["u1"], p["u2"], p["w1"], p["w2"]
    left = _frame([u1, u2], room=200, high=44, low=12, clear=34)
    _arrows(left, [(u1, "purple", _pair(u1)), (u2, "teal", _pair(u2))])
    right = _frame([w1, w2], room=260, high=30, low=10, clear=40)
    _arrows(right, [(w1, "purple", _pair(w1)), (w2, "teal", _pair(w2))])
    w = WORDS.get(lang, WORDS["en"])
    return row(left, right, between="→", gap=44, captions=[w["before"], w["after_A"]])


def columns_of_A(p, lang="en"):
    """The unit square with e_1 and e_2, and the parallelogram A makes of it, with A's columns as sides."""
    a1, a2 = p["show"]["a1"], p["show"]["a2"]
    far = (a1[0] + a2[0], a1[1] + a2[1])
    left = _unit(reach=1.6, scale=56, circle=False)
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "blue", opacity=0.14, stroke=False)
    _arrows(left, [((1, 0), "blue", "e_1"), ((0, 1), "orange", "e_2")])
    right = _frame([a1, a2, far], room=230, high=34, low=12, clear=30)
    right.polygon([(0, 0), a1, far, a2], "blue", opacity=0.14, stroke=False)
    right.segment(a1, far, "light", width=1.2).segment(a2, far, "light", width=1.2)
    _arrows(right, [(a1, "blue", "Ae_1"), (a2, "orange", "Ae_2")], [(a1, far), (a2, far)])
    return row(left, right, between="→", gap=44)


def patch_moves(p, lang="en"):
    """The patch before (dashed) and after the first step, and its corner Q, which lands on AQ."""
    A, Q = p["A"], p["corner"]
    table = [tuple(c) for c in p["table"]]
    moved = [tuple(_apply(A, c)) for c in table]
    AQ = moved[0]
    f = _frame(table + moved, room=320, high=26, low=1.5, clear=26)
    f.polygon(table, "gray", opacity=0.08, width=1.2, dashed=True)
    f.polygon(moved, "purple", opacity=0.16, width=1.6)
    f.point(Q, color="green", r=4.5, hollow=True)
    f.point(AQ, color="green", r=4.5)
    avoid = _edges(table) + _edges(moved) + _axes(f)
    # each name keeps off the line between the two points, so close points get their names apart
    between = (Q, AQ)
    f.label(AQ, "AQ", "green", **f.place(AQ, "AQ", avoid + [between, Q]))
    f.label(Q, "Q", "green", **f.place(Q, "Q", avoid + [between, AQ]))
    return f


# ---- checkpoint 2: a step told in words

def _seen_quarter(sense):
    """A sense arc in the top right quarter of a screen, as the eye sees it: from -75 to -15 degrees
    (from x towards y, y down) goes clockwise."""
    return (-75, -15) if sense == "clockwise" else (-15, -75)


def the_step(p, lang="en"):
    """The screen and the words of the step, as a sign of direction: the sense of the turn (not how
    far), the mirror line at its angle, or the point a shear names and the way it slides. Never where
    e_1 or e_2 lands."""
    kind = p["kind"]
    if kind == "turn":
        f = _unit(reach=1.6, scale=74)
        a0, a1 = _seen_quarter(p["sense"])
        f.turn_arrow((0, 0), 1.3, a0, a1, "gray", width=2)
        return f
    if kind == "mirror":
        f = _unit(reach=1.6, scale=80)
        s = p["show"]["s"]
        f.line((0, 0), _dir(s), "ink", width=2.4)
        text = f"{p['deg']}°"
        if p["deg"] < 25:   # a thin wedge: the arc alone, its label just past the line, outside the wedge
            f.angle((0, 0), (1, 0), _dir(s), "gray", radius=0.6 * f.s)
            f.label(_dir(s + math.copysign(19, s), 0.85), text, "gray")
        else:
            f.angle((0, 0), (1, 0), _dir(s), "gray", label=text, radius=0.55 * f.s)
        return f
    start, end = tuple(p["show"]["start"]), tuple(p["show"]["end"])
    room_beyond = (0, 2) if p["axis"] == "x" else (-2, 0)    # the plane on the other side of the axis too
    f = _frame([start, end, room_beyond], room=230, high=34, low=12, clear=30, numbers=False)
    axis_end = (1, 0) if p["axis"] == "x" else (0, 1)
    f.line((0, 0), axis_end, "ink", width=2.6)
    f.segment((0, 0), start, "gray", width=1.4, dashed=True)
    f.arrow(start, end, "green", width=2.4)
    f.point(start, color="green", r=4.5)
    mid_d = (start[0] / 2, start[1] / 2)
    mid_s = ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
    avoid = [((0, 0), start), (start, end)]
    dist, slide = str(p["dist"]), str(p["slide"])
    f.label(mid_d, dist, "gray", **f.place(mid_d, dist, avoid, dist=10))
    f.label(mid_s, slide, "green", **f.place(mid_s, slide, avoid, dist=10))
    return f


def _landed_panel(M, kind, p, y_down):
    """e_1 and e_2 (faint) and where M sends them, in one frame: B on the screen, B' on paper."""
    c1, c2 = _apply(M, (1, 0)), _apply(M, (0, 1))
    if kind == "shear":
        reach = max(1.9, max(abs(v) for v in c1 + c2) + 0.9)
        f = _unit(reach=reach, scale=min(64, 125 / reach), y_down=y_down, circle=False)
    else:
        f = _unit(reach=1.9, scale=64, y_down=y_down)
    avoid = []
    if kind == "mirror":
        s = p["show"]["s"] if y_down else -p["show"]["s"]
        f.line((0, 0), _dir(s), "ink", width=2)
        avoid.append(f.visible((0, 0), _dir(s)))
    elif kind == "turn":
        t = p["show"]["t"] if y_down else -p["show"]["t"]
        f.turn_arrow((0, 0), 0.5, 0, t, "gray", width=1.6)
        avoid += Plane.arc_segments((0, 0), 0.5, 0, t)
    f.vector((1, 0), FAINT["blue"], width=4).vector((0, 1), FAINT["orange"], width=4)
    names = ["Be_1", "Be_2"] if y_down else ["B'e_1", "B'e_2"]
    _arrows(f, [(c1, "blue", names[0]), (c2, "orange", names[1])], avoid)
    return f


def landed(p, lang="en"):
    """Where B sends e_1 and e_2 on the screen; and where B', the same words on squared paper with y up,
    sends them there: the step looks the same, the numbers differ."""
    B = _B(p)
    w = WORDS.get(lang, WORDS["en"])
    return row(_landed_panel(B, p["kind"], p, True), _landed_panel(_paper(B), p["kind"], p, False), gap=48,
               captions=[w["screen"], w["paper"]])


# ---- checkpoint 3: both steps as one

def _columns_panel(M, room=200):
    c1, c2 = _apply(M, (1, 0)), _apply(M, (0, 1))
    f = _frame([c1, c2, (1, 1), (-1, -1)], room=room, high=60, low=14, clear=20)
    f.vector(c1, "blue", width=2.6).vector(c2, "orange", width=2.6)
    return f


def two_steps(p, lang="en"):
    """The two given steps, each by its columns: where it sends e_1 and e_2. No order between them: the
    page tells it, and reading it is the question."""
    w = WORDS.get(lang, WORDS["en"])
    return row(_columns_panel(p["A"]), _columns_panel(_B(p)), gap=48, captions=[w["A"], w["B"]])


def both_steps(p, lang="en"):
    """The patch and Q through A, then through B; on the last panel, red and dashed, the other order."""
    A, B = p["A"], _B(p)
    table = [tuple(c) for c in p["table"]]
    after_A = [tuple(_apply(A, c)) for c in table]
    after_M = [tuple(_apply(B, c)) for c in after_A]
    other = [tuple(_apply(A, _apply(B, c))) for c in table]
    w = WORDS.get(lang, WORDS["en"])
    panels = []
    for shape, name, extra in ((table, "Q", []), (after_A, "AQ", []), (after_M, "MQ", other)):
        f = _frame(shape + extra, room=210, high=24, low=1.5, clear=30)
        f.polygon(shape, "gray" if name == "Q" else "purple", opacity=0.14, width=1.4)
        if extra:
            f.polygon(extra, "red", opacity=0, width=1.6, dashed=True)
        f.point(shape[0], color="green", r=4.5)
        f.label(shape[0], name, "green", **f.place(shape[0], name, _edges(shape) + _edges(extra) + _axes(f)))
        panels.append(f)
    return row(*panels, between="→", gap=40, captions=[w["patch"], w["after_A"], w["after_B"]])


# ---- checkpoint 4: a table of points

def _numbered(f, shape, colour, avoid=()):
    """The corners of a shape, each numbered (from 1), the numbers clear of everything in `avoid`."""
    for c in shape:
        f.point(c, color=colour, r=4)
    for k, c in enumerate(shape):
        f.label(c, str(k + 1), colour, **f.place(c, str(k + 1), list(avoid) + list(shape), dist=10))


def the_table(p, lang="en"):
    """The corners of the patch, each numbered by its row in P."""
    table = [tuple(c) for c in p["table"]]
    f = _frame(table, room=240, high=30, low=12, clear=24)
    f.polygon(table, "gray", opacity=0.1, width=1.4)
    _numbered(f, table, "ink", _edges(table) + _axes(f))
    return f


def rows_move(p, lang="en"):
    """The patch before (dashed) and after P @ W, its corners numbered by their row; red and dashed, the patch
    after the other order (first A, then B), what A^T B^T would give."""
    A, B = p["A"], _B(p)
    table = [tuple(c) for c in p["table"]]
    moved = [tuple(_apply(A, _apply(B, c))) for c in table]
    wrong = [tuple(_apply(B, _apply(A, c))) for c in table]
    f = _frame(table + moved + wrong, room=320, high=26, low=1.5, clear=26)
    f.polygon(table, "gray", opacity=0.08, width=1.2, dashed=True)
    f.polygon(wrong, "red", opacity=0, width=1.6, dashed=True)
    f.polygon(moved, "purple", opacity=0.16, width=1.6)
    _numbered(f, moved, "purple", _edges(table) + _edges(moved) + _edges(wrong) + _axes(f))
    return f


# ---- words the Vietnamese pages need (judge.py page_values)

def show(p, lang="en"):
    """Nothing for the English pages, which say the variant's words as they are; the Vietnamese
    pages take the sense of a turn, the run of a mirror line and the side of a shear from here."""
    if lang != "vi" or not p:
        return {}
    return {"words": {key: VI.get(p[key], p[key]) for key in ("sense", "runs", "toward")}}
