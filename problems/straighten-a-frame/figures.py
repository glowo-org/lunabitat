"""Figures of straighten-a-frame (D-020).

One colour for one role on every page: blue is the first vector (a1, and q1 on its line); orange the
second (a2, q2); teal the third (a3, q3); purple is what Gram-Schmidt takes away from a vector (its
part along the q's found before); green is what is left of it (u2, u3); ink is a vector that only
gets read (b); gray marks guides (the circle of radius 1, right angles, the piece of the plane of a1
and a2, the cross product that Gram-Schmidt did not choose).

A vector of the variant is 5 to 17 units long and a q is 1 unit long, so one drawing cannot show
both: the after pages put the whole picture on the left and the unit vectors on the right, at their
own scale, seen from the same side.

Briefs draw the givens only: the vectors of the variant, and from checkpoint 3 on the frame that
checkpoint 2 has found. The parts, the rests, the q's of a checkpoint and the paper of q1 and q2
(on which the factor T can be read) are drawn on the after pages.

Fixed numbers, which no variant has: the example a1 = (2, 0), a2 = (3, 2) of checkpoint 1 (a
variant's a1 is never on an axis), and the two arrows of the overview (not whole numbers).
"""
import math
from fractions import Fraction

from draw import Plane, Space, Widget, canvas, fit, row, tick_step

LINE = "#a9c1f5"   # the line along a1: a light blue under the blue arrows
PATCH = "#6b7280"  # the piece of the plane of a1 and a2
EXAMPLE = {"a1": (2, 0), "a2": (3, 2)}
OVERVIEW = {"a1": (1.9, 0.5, 0.4), "a2": (0.9, 1.5, 0.9)}
WORDS = {
    "en": {
        "raw": "what the network gives: six numbers", "made": "the rotation made from them",
        "step1": "1. $a_1$ becomes $q_1$, of length 1", "step2": "2. $a_2$ loses its part along $q_1$",
        "step3": "3. what is left becomes $q_2$",
        "whole": "the whole picture", "units": "the unit vectors, larger",
        "first_a1": "$a_1$ first", "first_a2": "$a_2$ first",
    },
    "vi": {
        "raw": "mạng cho ra: sáu con số", "made": "phép quay tạo từ chúng",
        "step1": "1. $a_1$ thành $q_1$, dài 1", "step2": "2. $a_2$ bỏ đi phần dọc theo $q_1$",
        "step3": "3. phần còn lại thành $q_2$",
        "whole": "toàn cảnh", "units": "các vectơ đơn vị, phóng to",
        "first_a1": "$a_1$ trước", "first_a2": "$a_2$ trước",
    },
}


# ---- arithmetic, exact

def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def _cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def _mul(c, v):
    return [c * x for x in v]


def _add(u, v):
    return [a + b for a, b in zip(u, v)]


def _sub(u, v):
    return [a - b for a, b in zip(u, v)]


def _root(q):
    """The square root of a rational square, as a Fraction."""
    q = Fraction(q)
    return Fraction(math.isqrt(q.numerator), math.isqrt(q.denominator))


def _fl(v):
    return tuple(float(x) for x in v)


def _unit(v):
    n = math.sqrt(_dot(v, v))
    return tuple(float(x) / n for x in v)


def _two(a1, a2):
    """Gram-Schmidt on two vectors: the lengths and the dot product on the way, and the vectors."""
    t11 = _root(_dot(a1, a1))
    q1 = [Fraction(x) / t11 for x in a1]
    t12 = _dot(q1, a2)
    part = _mul(t12, q1)
    u2 = _sub(a2, part)
    t22 = _root(_dot(u2, u2))
    return {"a1": list(a1), "a2": list(a2), "t11": t11, "t12": t12, "t22": t22, "q1": q1, "part": part, "u2": u2,
            "q2": [x / t22 for x in u2]}


def _plane(p):
    g = _two(p["plane"]["a1"], p["plane"]["a2"])
    a1, a2 = g["a1"], g["a2"]
    g["turn"] = 1 if a1[0] * a2[1] - a1[1] * a2[0] > 0 else -1
    return g


def _space(p):
    s = p["space"]
    g = _two(s["a1"], s["a2"])
    q1, q2 = g["q1"], g["q2"]
    g["c"] = _cross(q1, q2)
    g["den"] = max(v.denominator for v in q1 + q2 + g["c"])
    x = s["x"]
    g["x"] = x
    g["b"] = _add(_mul(x[0], g["a1"]), _mul(x[1], g["a2"]))
    g["y"] = [g["t11"] * x[0] + g["t12"] * x[1], g["t22"] * x[1]]
    a3 = s["a3"]
    r13, r23 = _dot(q1, a3), _dot(q2, a3)
    part3 = _add(_mul(r13, q1), _mul(r23, q2))
    u3 = _sub(a3, part3)
    r33 = _root(_dot(u3, u3))
    g.update(a3=list(a3), r13=r13, r23=r23, r33=r33, part3=part3, u3=u3, q3=[v / r33 for v in u3])
    return g


# ---- drawing helpers

def _names(f, items, avoid, dist=12, axes=None):
    """Labels [(at, text, colour)], each placed clear of `avoid` and of the labels before it."""
    for at, text, colour in items:
        f.label(at, text, colour, **f.place(at, text, avoid, dist=dist, axes=axes))


def _grid_plane(points, room=300, high=46, low=10, clear=26):
    """A plane that holds the points, with its grid, axes and numbers."""
    points = [tuple(q) for q in points]
    if max(q[0] for q in points) < 0.5 and max(q[1] for q in points) < 0.5:
        points.append((1, 1))  # the origin at the top right corner: room for the names of the axes
    x, y, s = fit(points, room=room, high=high, low=low, margin=1, clear=clear)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes()
    f.numbers(step)
    return f


def _long(f, direction):
    """The line through the origin along `direction` as one long segment, for `place(avoid=…)`."""
    reach = 2 * (f.x1 - f.x0 + f.y1 - f.y0) / math.sqrt(_dot(direction, direction))
    return (tuple(_mul(-reach, direction)), tuple(_mul(reach, direction)))


def _circle_panel(first, second, line=None, names=("q_1", "q_2"), size=92, rays=()):
    """The circle of radius 1 with two unit vectors on it (blue, orange) and the right angle between
    them; `line` is a direction whose line through the origin is drawn light blue; `rays`
    [(direction, colour, name)] are thin arrows that run out of the circle, for vectors too long to
    draw whole."""
    f = Plane((-1.45, 1.45), (-1.45, 1.45), scale=size, pad=14)
    f.axes()
    if line:
        f.line((0, 0), line, LINE, width=2)
    f.turn_arrow((0, 0), 1, 0, 360, color="gray", width=1.1, head=False)
    circle = Plane.arc_segments((0, 0), 1, 0, 360)
    f.note((1, 0), "1", offset=(9, 13)).note((0, 1), "1", offset=(-10, -9))
    avoid = [((0, 0), first), ((0, 0), second), (1.1, -0.14), (-0.1, 1.1)] + circle
    items = []
    for direction, colour, name in rays:
        tip = _mul(1.36, _unit(direction))
        f.arrow((0, 0), tip, colour, width=1.3)
        avoid.append(((0, 0), tuple(tip)))
        items.append((tuple(_mul(0.93, tip)), name, colour))
    f.right_angle((0, 0), first, second)
    f.vector(first, "blue", width=2.8).vector(second, "orange", width=2.8)
    named = [(tuple(first), names[0], "blue"), (tuple(second), names[1], "orange")] if names else []
    _names(f, named + items, avoid)
    return f


def _page(view, v):
    """Where a vector of space falls on the page when seen from `view` (as `Space` projects it)."""
    a, e = math.radians(view[0]), math.radians(view[1])
    x, y, z = _fl(v)
    return (math.cos(a) * x - math.sin(a) * y, math.cos(e) * z + math.sin(e) * (math.sin(a) * x + math.cos(a) * y))


def _view_marks(view, groups, normal):
    """How good a view is: how open the plane with that normal looks (0 from its edge, 1 from above),
    the smallest part of its length that an arrow is drawn with, the smallest angle on the page
    between two arrows of one group (the arrows that one drawing shows together), and the smallest
    angle on the page between an arrow and the line of an axis (an arrow drawn over an axis, or the
    axis's name on it), in radians."""
    a, e = math.radians(view[0]), math.radians(view[1])
    sight = (-math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))
    axes = [math.atan2(*reversed(_page(view, v))) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    seen, gap, off = 1.0, math.pi, math.pi
    for group in groups:
        shown = [_page(view, v) for v in group]
        seen = min([seen] + [math.hypot(*q) / math.sqrt(_dot(_fl(v), _fl(v))) for q, v in zip(shown, group)])
        for i in range(len(shown)):
            for k in range(i + 1, len(shown)):
                d = abs(math.atan2(shown[i][1], shown[i][0]) - math.atan2(shown[k][1], shown[k][0])) % (2 * math.pi)
                gap = min(gap, d, 2 * math.pi - d)
            for t in axes:
                d = abs(math.atan2(shown[i][1], shown[i][0]) - t) % math.pi
                off = min(off, d, math.pi - d)
    return abs(_dot(_unit(normal), sight)), seen, gap, off


def _view(groups, normal):
    """The side from which a scene with a plane is seen. `groups` are the arrows that each drawing
    shows together, `normal` the normal of the plane. `Space.best_view` keeps arrows apart, off the
    axes and not end-on, but it only asks that a plane is not seen from its edge: a plane that lies
    nearly flat is then drawn as a sliver, and it counts every pair of arrows, also two that no
    drawing shows together. So every view of the textbook range that shows the plane open is scored
    here, and the one that balances the four marks of `_view_marks` wins. Never from straight in
    front of the x axis, which would be drawn on the z axis."""
    groups = [[_fl(v) for v in group] for group in groups]
    vs = list(dict.fromkeys(v for group in groups for v in group))
    turns = [t for t in range(-160, -64, 5) if abs(t + 90) > 12]
    best = None
    for tilt in range(12, 49, 3):
        for turn in turns:
            view = (turn, tilt)
            opened, seen, gap, off = _view_marks(view, groups, normal)
            if opened < 0.35:  # the plane seen too nearly from its edge
                continue
            score = min(opened, 0.6) + min(seen, 0.6) + min(gap, 0.5) + 4 * min(off, 0.15)
            if best is None or score > best[0] + 1e-9:
                best = (score, view)
    return best[1] if best else Space.best_view(vs, turns=turns, faces=[_fl(normal)])


def _scene(points, view, room=340, cap=48.0, margin=0.6, least=1.4, step=None, also=()):
    """Space around the origin and the points, seen from `view`, with its floor and axes. The frame is
    cut to what is drawn: the points, the axes, the floor, and the points of `also` (a patch)."""
    pts = [(0.0, 0.0, 0.0)] + [_fl(q) for q in points]
    box = {k: (min(q[i] for q in pts) - margin, max(max(q[i] for q in pts) + margin, least)) for i, k in enumerate("xyz")}
    (x0, x1), (y0, y1), (z0, z1) = box["x"], box["y"], box["z"]
    shown = pts + [_fl(q) for q in also] + [(x0, 0, 0), (x1, 0, 0), (0, y0, 0), (0, y1, 0), (0, 0, z0), (0, 0, z1),
                                           (x0, y0, 0), (x0, y1, 0), (x1, y0, 0), (x1, y1, 0)]
    turn, tilt = view
    probe = Space(**box, turn=turn, tilt=tilt, scale=1, pad=0, fit=shown)
    f = Space(**box, turn=turn, tilt=tilt, scale=min(cap, room / max(probe.width, probe.height)), pad=30, fit=shown)
    size = max(b - a for a, b in box.values())
    f.floor(step or (1 if size <= 14 else 2)).axes()
    return f


def _drop(f, q):
    """A dashed guide from a point straight up or down to the floor, and a dot where it meets it."""
    q = _fl(q)
    if abs(q[2]) > 1e-9:
        f.drop(q, axes=False)
    f.point((q[0], q[1], 0), color="light", r=2.2)


def _corners(q1, q2, ends, room=1.2):
    """The corners of a piece of the plane of q1 and q2: the rectangle along q1 and q2 that holds the
    origin and the points `ends`, given by their two coordinates in that frame, with `room` around."""
    q1, q2 = _fl(q1), _fl(q2)
    ends = [(0.0, 0.0)] + [_fl(e) for e in ends]
    lo1, hi1 = min(e[0] for e in ends) - room, max(e[0] for e in ends) + room
    lo2, hi2 = min(e[1] for e in ends) - room, max(e[1] for e in ends) + room
    return [tuple(s * a + t * b for a, b in zip(q1, q2)) for s, t in ((hi1, hi2), (lo1, hi2), (lo1, lo2), (hi1, lo2))]


def _patch(f, corners):
    """That piece, drawn."""
    f.polygon(corners, PATCH, opacity=0.10, stroke=False)
    for a, b in zip(corners, corners[1:] + corners[:1]):
        f.segment(a, b, "light", width=1)
    return corners


def _triad(g, view, third=None, ghost=None, patch=False, room=300):
    """The unit vectors q1 and q2 in space at their own scale, with a third one (vector, name,
    colour) and a dashed `ghost` (vector, name) when given, seen from `view`."""
    q1, q2 = _fl(g["q1"]), _fl(g["q2"])
    pts = [q1, q2] + ([_fl(third[0])] if third else []) + ([_fl(ghost[0])] if ghost else [])
    corners = _corners(q1, q2, [(1, 1)], room=0.25)
    f = _scene(pts, view, room=room, cap=120.0, margin=0.3, least=0.6, step=1, also=corners if patch else ())
    if patch:
        _patch(f, corners)
    avoid = [((0, 0, 0), q) for q in pts]
    items = [(q1, "q_1", "blue"), (q2, "q_2", "orange")]
    if ghost:
        f.vector(_fl(ghost[0]), "gray", width=1.8, dashed=True)
        items.append((_fl(ghost[0]), ghost[1], "gray"))
    f.vector(q1, "blue", width=2.8).vector(q2, "orange", width=2.8)
    if third:
        f.vector(_fl(third[0]), third[2], width=2.8)
        items.append((_fl(third[0]), third[1], third[2]))
    _names(f, items, avoid, axes=True)
    return f


# ---- the overview: six numbers, one rotation (numbers of its own)

def six_numbers(p, lang="en"):
    """Two arrows as a network gives them, and the frame Gram-Schmidt and a cross product make of them."""
    w = WORDS[lang]
    a1, a2 = OVERVIEW["a1"], OVERVIEW["a2"]
    q1 = _unit(a1)
    q2 = _unit(_sub(a2, _mul(_dot(q1, a2), q1)))
    q3 = tuple(_cross(q1, q2))
    view = Space.best_view([a1, a2, q2, q3])
    box = dict(x=(-0.3, 2.2), y=(-0.3, 1.8), z=(-0.2, 1.4))

    def scene():
        f = Space(**box, turn=view[0], tilt=view[1], scale=100, pad=22)
        f.floor(1).axes()
        return f

    left = scene()
    left.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    arrows = [((0, 0, 0), a1), ((0, 0, 0), a2)]
    _names(left, [(a1, "a_1", "blue"), (a2, "a_2", "orange")], arrows, axes=True)
    right = scene()
    right.vector(a1, LINE, width=1.6).vector(a2, "#f6c3a4", width=1.6)
    right.vector(q1, "blue", width=2.8).vector(q2, "orange", width=2.8).vector(q3, "teal", width=2.8)
    arrows += [((0, 0, 0), q) for q in (q1, q2, q3)]
    _names(right, [(q1, "q_1", "blue"), (q2, "q_2", "orange"), (q3, "q_3", "teal")], arrows, axes=True)
    return row(left, right, gap=36, between="→", captions=[w["raw"], w["made"]])


# ---- checkpoint 1: in the plane

def three_moves(p, lang="en"):
    """The example of the brief, a1 = (2, 0) and a2 = (3, 2), one panel for each move."""
    w = WORDS[lang]
    a1, a2 = EXAMPLE["a1"], EXAMPLE["a2"]
    q1, foot, q2 = (1, 0), (3, 0), (0, 1)

    def panel():
        f = Plane(x=(-0.6, 3.6), y=(-0.6, 2.6), scale=52, pad=18)
        f.grid().axes()
        f.numbers()
        return f

    one = panel()
    one.vector(a1, LINE, width=5).vector(a2, "orange", width=2.2)
    one.vector(q1, "blue", width=2.8)
    one.label((2, 0), "a_1", "blue", offset=(4, -14)).label((1, 0), "q_1", "blue", offset=(-6, 16))
    one.label(a2, "a_2", "orange", offset=(12, -4))
    two = panel()
    two.segment((0, 0), foot, "purple", width=7)
    two.right_angle(foot, a2, (0, 0))
    two.vector(q1, "blue", width=2.8).vector(a2, "orange", width=2.2)
    two.arrow(foot, a2, "green", width=2.4)
    two.label((1, 0), "q_1", "blue", offset=(-6, 16)).label(a2, "a_2", "orange", offset=(12, -4))
    two.label((3, 1), "u_2", "green", offset=(14, 2))
    three = panel()
    three.vector((0, 2), "#9bd6ae", width=5)
    three.right_angle((0, 0), q1, q2)
    three.vector(q1, "blue", width=2.8).vector(q2, "orange", width=2.8)
    three.label((1, 0), "q_1", "blue", offset=(-6, 16)).label((0, 2), "u_2", "green", offset=(14, 2))
    three.label((0, 1), "q_2", "orange", offset=(14, 2))
    return row(one, two, three, gap=22, captions=[w["step1"], w["step2"], w["step3"]])


def your_plane(p, lang="en"):
    """The variant's a1 and a2 (givens)."""
    a1, a2 = p["plane"]["a1"], p["plane"]["a2"]
    f = _grid_plane([(0, 0), a1, a2])
    f.vector(a1, "blue", width=2.4).vector(a2, "orange", width=2.4)
    _names(f, [(tuple(a1), "a_1", "blue"), (tuple(a2), "a_2", "orange")], [((0, 0), tuple(a1)), ((0, 0), tuple(a2))])
    return f


def plane_steps(p, lang="en"):
    """Left: a2 split into its part along q1 (purple) and the rest u2 (green), at a right angle.
    Right: q1 and q2 on the circle of radius 1."""
    w = WORDS[lang]
    g = _plane(p)
    a1, a2, foot = _fl(g["a1"]), _fl(g["a2"]), _fl(g["part"])
    # the split is what this picture shows: the frame holds the origin, a2 and the foot, and a long a1
    # runs on past its edge (drawn up to the edge, without a head)
    near = 1.5 * max(math.hypot(*a2), math.hypot(*foot)) + 1
    shown = a1 if float(g["t11"]) <= near else _mul(near / float(g["t11"]), a1)
    f = _grid_plane([(0, 0), shown, a2, foot])
    f.line((0, 0), a1, LINE, width=2)
    f.segment((0, 0), foot, "purple", width=7)
    f.right_angle(foot, a2, (0, 0))
    if shown is a1:
        f.vector(a1, "blue", width=2.2)
        end = a1
    else:
        ends = f.visible((0, 0), a1)
        end = max(ends, key=lambda e: _dot(e, a1))
        f.segment((0, 0), end, "blue", width=2.2)
        end = tuple(_mul(0.9, end))
    f.vector(a2, "orange", width=2.4)
    f.arrow(foot, a2, "green", width=2.4)
    avoid = [_long(f, a1), ((0, 0), a2), (foot, a2)]
    mid = tuple((s + t) / 2 for s, t in zip(foot, a2))
    _names(f, [(tuple(end), "a_1", "blue"), (a2, "a_2", "orange"), (mid, "u_2", "green")], avoid)
    return row(f, _circle_panel(_fl(g["q1"]), _fl(g["q2"]), line=a1), gap=34, captions=[w["whole"], w["units"]])


def _along(p):
    """The widget's first arrow: a1 cut to its shortest whole step (a1 / gcd), which keeps q1 and the
    part of a2 along it; and the point one such step from a2, along the line parallel to a1."""
    a1, a2 = p["plane"]["a1"], p["plane"]["a2"]
    k = math.gcd(*a1)
    step = [x // k for x in a1]
    target = min((_add(a2, step), _sub(a2, step)), key=lambda t: max(map(abs, t)))
    return step, target


def drag_plane(p, lang="en"):
    """a1 cut short (`_along`) and a2 to drag, with the part of a2 along a1: the variant's own. A long
    a1 would make the part along it too small to see."""
    a1, target = _along(p)
    a2 = p["plane"]["a2"]
    reach = max(abs(t) for t in a1 + a2 + target) + 2
    fallback = Plane(x=(-reach, reach), y=(-reach, reach), scale=300 / (2 * reach), pad=14)
    fallback.grid(tick_step(300 / (2 * reach))).axes()
    shadow = _mul(_dot(a1, a2) / _dot(a1, a1), a1)
    fallback.segment(a2, shadow, "gray", width=1.2, dashed=True)
    fallback.vector(shadow, "purple", width=4.5)
    fallback.vector(a1, "blue", width=2.6).vector(a2, "orange", width=2.6)
    return Widget("vectors", {"a": a1, "b": a2, "range": reach, "snap": 1, "show": ["projection"],
                              "names": ["a₁", "a₂"]}, fallback)


def other_order(p, lang="en"):
    """The same two vectors with a1 first, and with a2 first: two different frames."""
    w = WORDS[lang]
    g = _plane(p)
    a1, a2 = g["a1"], g["a2"]
    h = _two_float(a2, a1)
    rays = [(a1, "blue", "a_1"), (a2, "orange", "a_2")]
    left = _circle_panel(_fl(g["q1"]), _fl(g["q2"]), names=("q_1", "q_2"), rays=rays, size=84)
    right = _circle_panel(h[1], h[0], names=None, rays=rays, size=84)
    return row(left, right, gap=34, captions=[w["first_a1"], w["first_a2"]])


def _two_float(first, second):
    """Gram-Schmidt on two vectors in floats: the unit vector along `first`, and the bent `second`."""
    f1 = _unit(first)
    rest = _sub(_fl(second), _mul(_dot(f1, second), f1))
    return f1, _unit(rest)


# ---- checkpoint 2: two vectors, one rotation

def _six_view(g):
    return _view([[g["a1"], g["a2"]], [g["a1"], g["u2"], g["c"]]], g["c"])


def your_six(p, lang="en"):
    """The variant's a1 and a2 in space (givens)."""
    g = _space(p)
    a1, a2 = _fl(g["a1"]), _fl(g["a2"])
    f = _scene([a1, a2], _six_view(g), room=360)
    for q in (a1, a2):
        _drop(f, q)
    f.vector(a1, "blue", width=2.4).vector(a2, "orange", width=2.4)
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange")], [((0, 0, 0), a1), ((0, 0, 0), a2)], axes=True)
    return f


def frame_made(p, lang="en"):
    """Left: a2 split along q1, in space. Right: the three columns of the rotation."""
    w = WORDS[lang]
    g = _space(p)
    view = _six_view(g)
    a1, a2, foot = _fl(g["a1"]), _fl(g["a2"]), _fl(g["part"])
    f = _scene([a1, a2, foot], view, room=330)
    f.line((0, 0, 0), a1, LINE, width=2)
    f.segment((0, 0, 0), foot, "purple", width=7)
    f.vector(a1, "blue", width=2.2).vector(a2, "orange", width=2.4)
    f.arrow(foot, a2, "green", width=2.4)
    mid = tuple((s + t) / 2 for s, t in zip(foot, a2))
    reach = _mul(3, a1)
    avoid = [(tuple(_mul(-1, reach)), tuple(reach)), ((0, 0, 0), a2), (foot, a2)]
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange"), (mid, "u_2", "green")], avoid, axes=True)
    right = _triad(g, view, third=(g["c"], "q_1 \\times q_2", "teal"))
    return row(f, right, gap=34, captions=[w["whole"], w["units"]])


# ---- checkpoint 3: what the method remembers

def _cells(g, T, lang="en"):
    """A = Q T as three matrices of cells; T as given (numbers, or question marks)."""
    A = [[g["a1"][i], g["a2"][i]] for i in range(3)]
    Q = [[g["q1"][i], g["q2"][i]] for i in range(3)]
    cw, ch = 50, 46
    f = canvas(2 * cw + 2 * cw + 2 * cw + 200, 3 * ch + 44)
    top = 30
    x = 54
    heads_a = [("a_1", "blue"), ("a_2", "orange")]
    heads_q = [("q_1", "blue"), ("q_2", "orange")]
    f.matrix(A, at=(x, top), cell=(cw, ch), heads=heads_a, cols={0: "blue", 1: "orange"}, shade=0.10, label="A =")
    x += 2 * cw + 34
    f.label((x - 17, top + 1.5 * ch), "=", "ink")
    f.matrix(Q, at=(x, top), cell=(cw, ch), heads=heads_q, cols={0: "blue", 1: "orange"}, shade=0.10)
    x += 2 * cw + 28
    f.matrix(T, at=(x, top + 0.5 * ch), cell=(cw, ch), outline=((0, 0), (1, 1)), label=None)
    f.label((x + cw, top + 0.5 * ch - 14), "T", "purple")
    return f


def factor_cells(p, lang="en"):
    """A and the two columns found in checkpoint 2; T is the field: four question marks."""
    return _cells(_space(p), [["?", "?"], ["?", "?"]], lang)


def factor_found(p, lang="en"):
    g = _space(p)
    return _cells(g, [[g["t11"], g["t12"]], [0, g["t22"]]], lang)


def your_b(p, lang="en"):
    """a1, a2 and b in space, and a piece of the plane that holds all three (givens)."""
    g = _space(p)
    a1, a2, b = _fl(g["a1"]), _fl(g["a2"]), _fl(g["b"])
    view = _view([[g["a1"], g["a2"], g["b"]]], g["c"])
    corners = _corners(g["q1"], g["q2"], [(g["t11"], 0), (g["t12"], g["t22"]), g["y"]])
    f = _scene([a1, a2, b], view, room=360, also=corners)
    _patch(f, corners)
    f.vector(a1, "blue", width=2.2).vector(a2, "orange", width=2.2).vector(b, "ink", width=2.6)
    arrows = [((0, 0, 0), a1), ((0, 0, 0), a2), ((0, 0, 0), b)]
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange"), (b, "b", "ink")], arrows, axes=True)
    return f


def frame_paper(p, lang="en"):
    """The plane of a1 and a2 laid on the page, ruled along q1 and q2: a1, a2 and b end where the
    columns of T and the coordinates y say."""
    g = _space(p)
    A1, A2, B = (float(g["t11"]), 0.0), (float(g["t12"]), float(g["t22"])), _fl(g["y"])
    # one unit more on the right: the name of the q1 axis stands clear of a1's tip and of the right angle
    right = (max(A1[0], A2[0], B[0], 0) + 1, 0.0)
    x, y, s = fit([(0, 0), A1, A2, B, right], room=380, high=44, low=9, margin=1, clear=26)
    f = Plane(x, y, scale=s, pad=24)
    step = tick_step(s)
    f.grid(step).axes(names=("q_1", "q_2"))
    f.numbers(step)
    f.segment(A2, (A2[0], 0), "gray", width=1.2, dashed=True)
    f.right_angle((A2[0], 0), A2, (0, 0) if abs(A2[0]) > 1e-9 else A1)
    f.vector(A1, "blue", width=2.4).vector(A2, "orange", width=2.4).vector(B, "ink", width=2.6)
    avoid = [((0, 0), A1), ((0, 0), A2), ((0, 0), B), (A2, (A2[0], 0))]
    _names(f, [(A1, "a_1", "blue"), (A2, "a_2", "orange"), (B, "b", "ink")], avoid)
    return f


# ---- checkpoint 4: a third vector

def _third_view(g):
    return _view([[g["a1"], g["a2"], g["a3"]], [g["a3"], g["part3"]], [g["a1"], g["u2"], g["c"]]], g["c"])


def your_third(p, lang="en"):
    """a1, a2, a piece of their plane, and the third vector a3 (givens)."""
    g = _space(p)
    a1, a2, a3 = _fl(g["a1"]), _fl(g["a2"]), _fl(g["a3"])
    corners = _corners(g["q1"], g["q2"], [(g["t11"], 0), (g["t12"], g["t22"])])
    f = _scene([a1, a2, a3], _third_view(g), room=360, also=corners)
    _patch(f, corners)
    f.vector(a1, "blue", width=2.2).vector(a2, "orange", width=2.2).vector(a3, "teal", width=2.6)
    arrows = [((0, 0, 0), a1), ((0, 0, 0), a2), ((0, 0, 0), a3)]
    _names(f, [(a1, "a_1", "blue"), (a2, "a_2", "orange"), (a3, "a_3", "teal")], arrows, axes=True)
    return f


def third_steps(p, lang="en"):
    """Left: a3 split into its part in the plane of q1 and q2 (purple) and the rest u3 (green).
    Right: q1, q2, Gram-Schmidt's q3, and the cross product q1 x q2 on the other side (dashed)."""
    w = WORDS[lang]
    g = _space(p)
    view = _third_view(g)
    a3, foot = _fl(g["a3"]), _fl(g["part3"])
    corners = _corners(g["q1"], g["q2"], [(g["r13"], g["r23"])])
    f = _scene([a3, foot], view, room=330, also=corners)
    _patch(f, corners)
    f.vector(foot, "purple", width=5)
    f.vector(a3, "teal", width=2.6)
    f.arrow(foot, a3, "green", width=2.4)
    mid = tuple((s + t) / 2 for s, t in zip(foot, a3))
    avoid = [((0, 0, 0), a3), ((0, 0, 0), foot), (foot, a3)]
    _names(f, [(a3, "a_3", "teal"), (mid, "u_3", "green")], avoid, axes=True)
    right = _triad(g, view, third=(g["q3"], "q_3", "teal"), ghost=(g["c"], "q_1 \\times q_2"), patch=True)
    return row(f, right, gap=34, captions=[w["whole"], w["units"]])


# ---- numbers the pages need that the variant does not hold (judge.py page_values)

def _tex(x) -> str:
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ("-" if x < 0 else "") + rf"\tfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def _texs(v):
    return [_tex(x) for x in v]


def _pair(v) -> str:
    return "(" + ", ".join(_tex(x) for x in v) + ")"


def _br(x) -> str:
    """A number that follows a sign or a dot: a negative one in brackets."""
    return f"({_tex(x)})" if Fraction(x) < 0 else _tex(x)


def _squares(v) -> str:
    """The squares of the entries, added: a negative entry or a fraction in brackets."""
    return " + ".join(f"({_tex(x)})^2" if Fraction(x) < 0 or Fraction(x).denominator > 1 else f"{_tex(x)}^2" for x in v)


def _products(u, v) -> str:
    return " + ".join(f"{_br(a)} \\cdot {_br(b)}" for a, b in zip(u, v))


def _less(c, name: str) -> str:
    """" - c name" with the sign worked in: "- 3\\,q_1" or "+ 2\\,q_1"."""
    c = Fraction(c)
    size = "" if abs(c) == 1 else _tex(abs(c)) + r"\,"
    return ("- " if c > 0 else "+ ") + size + name


def _plus(c, name: str, lead: bool = False) -> str:
    c = Fraction(c)
    size = "" if abs(c) == 1 else _tex(abs(c)) + r"\,"
    sign = ("-" if c < 0 else "") if lead else ("- " if c < 0 else "+ ")
    return sign + size + name


def show(p, lang="en"):
    g, s = _plane(p), _space(p)
    a1, a2 = g["a1"], g["a2"]
    d = _dot(a1, a2)
    k1 = {
        "t11": _tex(g["t11"]), "t12": _tex(g["t12"]), "t22": _tex(g["t22"]),
        "q1": _texs(g["q1"]), "part": _texs(g["part"]), "u2": _texs(g["u2"]), "q2": _texs(g["q2"]),
        "sq1": _squares(a1), "n1": _dot(a1, a1), "a1a2": d, "dots": _products(g["q1"], a2),
        "sq2": _squares(g["u2"]), "n2": _tex(_dot(g["u2"], g["u2"])),
        "less": _less(g["t12"], "q_1"), "part_name": _plus(g["t12"], "q_1", lead=True),
        "check": _products(g["q1"], g["q2"]),
        "left": g["turn"] > 0,
        "too_much": _pair(_mul(d, a1)), "bad_rest": _pair(_sub(a2, _mul(d, a1))),
        "turned": _pair([-g["q1"][1], g["q1"][0]]),
        "shorter": math.gcd(*a1) > 1, "along": _pair(_along(p)[0]), "target": _pair(_along(p)[1]),
    }
    b1, b2 = s["a1"], s["a2"]
    k2 = {
        "den": s["den"], "t11": _tex(s["t11"]), "t12": _tex(s["t12"]), "t22": _tex(s["t22"]),
        "q1": _texs(s["q1"]), "part": _texs(s["part"]), "u2": _texs(s["u2"]), "q2": _texs(s["q2"]),
        "q3": _texs(s["c"]), "sq1": _squares(b1), "n1": _dot(b1, b1), "dots": _products(s["q1"], b2),
        "sq2": _squares(s["u2"]), "n2": _tex(_dot(s["u2"], s["u2"])), "less": _less(s["t12"], "q_1"),
        "R": [[_tex(col[i]) for col in (s["q1"], s["q2"], s["c"])] for i in range(3)],
        "Q": [[_tex(col[i]) for col in (s["q1"], s["q2"])] for i in range(3)],
        "A": [[b1[i], b2[i]] for i in range(3)],
        "cross_first": (f"{_br(s['q1'][1])} \\cdot {_br(s['q2'][2])} - {_br(s['q1'][2])} \\cdot {_br(s['q2'][1])}"),
    }
    x, y = s["x"], s["y"]
    T = [[s["t11"], s["t12"]], [Fraction(0), s["t22"]]]
    k3 = {
        "T": [[_tex(v) for v in r] for r in T], "x": x, "b": s["b"], "y": _texs(y),
        "recipe": _plus(x[0], "a_1", lead=True) + " " + _plus(x[1], "a_2"),
        "a2_recipe": _plus(s["t12"], "q_1", lead=True) + " " + _plus(s["t22"], "q_2"),
        "y_work": [f"{_tex(s['t11'])} \\cdot {_br(x[0])} + {_br(s['t12'])} \\cdot {_br(x[1])}",
                   f"{_tex(s['t22'])} \\cdot {_br(x[1])}"],
        "dots_b": [_products(s["q1"], s["b"]), _products(s["q2"], s["b"])],
        "transposed": [[_tex(T[j][i]) for j in range(2)] for i in range(2)],
    }
    a3 = s["a3"]
    k4 = {
        "r13": _tex(s["r13"]), "r23": _tex(s["r23"]), "r33": _tex(s["r33"]),
        "dots1": _products(s["q1"], a3), "dots2": _products(s["q2"], a3),
        "part": _texs(s["part3"]), "u3": _texs(s["u3"]), "q3": _texs(s["q3"]), "cross": _texs(s["c"]),
        "less": _less(s["r13"], "q_1") + " " + _less(s["r23"], "q_2"),
        "sq3": _squares(s["u3"]), "n3": _tex(_dot(s["u3"], s["u3"])),
        "signed": _tex(_dot(s["c"], a3)),
        "Q": [[_tex(col[i]) for col in (s["q1"], s["q2"], s["q3"])] for i in range(3)],
        "T": [[_tex(v) for v in r] for r in ([s["t11"], s["t12"], s["r13"]], [0, s["t22"], s["r23"]], [0, 0, s["r33"]])],
        "A": [[b1[i], b2[i], a3[i]] for i in range(3)],
        "det": _tex(-s["t11"] * s["t22"] * s["r33"]), "det_T": _tex(s["t11"] * s["t22"] * s["r33"]),
        "det_work": f"{_tex(s['t11'])} \\cdot {_tex(s['t22'])} \\cdot {_tex(s['r33'])}",
        "flipped": _pair([-v for v in a3]),
    }
    return {"k1": k1, "k2": k2, "k3": k3, "k4": k4}
