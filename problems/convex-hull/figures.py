"""Figures of convex-hull (D-020). The problem has no variants: every function gets p = None.

Image coordinates throughout: x is the column (to the right), y the row (down), and pixel (x, y) is the
square around its centre, from x - 0.5 to x + 0.5 and y - 0.5 to y + 0.5.

One colour for one role on every figure: gray squares are the foreground pixels, green is the hull and
its vertices, purple the vertex the list starts from; a hollow point lies on a hull edge and is no vertex.
In the figures about a turn, blue is the first step a -> b, orange the second step b -> c, and red a
point that is dropped. The hulls are written out by hand, in the order the problem asks for.
"""
import math

from draw import Plane, row

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"turns": ("left turn", "straight on", "right turn"),
           "step": ("a right turn at $b$", "$b$ is dropped")},
    "vi": {"turns": ("rẽ trái", "đi thẳng", "rẽ phải"),
           "step": ("rẽ phải tại $b$", "$b$ bị bỏ")},
}

PIXEL = "#d3d7dd"  # a foreground pixel: points and lines in every role colour show on it

# an open hand, 9 x 12 pixels
HAND = ["....#....",
        "..#.#.#..",
        "..#.#.#.#",
        "..#.#.#.#",
        "..#.#.#.#",
        "#.#######",
        "#.#######",
        "#########",
        ".########",
        "..######.",
        "...#####.",
        "...####.."]
HAND_HULL = [(0, 5), (0, 7), (3, 11), (6, 11), (7, 10), (8, 8), (8, 2), (4, 0), (2, 1)]

# a shape with two leftmost vertices, and pixels in the middle of two hull edges
WALK = ["...##..",
        "######.",
        "#######",
        "#####..",
        "####...",
        "..#...."]
WALK_HULL = [(0, 1), (0, 4), (2, 5), (6, 2), (4, 0), (3, 0)]
WALK_ON_EDGE = [(0, 2), (0, 3), (5, 1)]

# the mask of the statement's Example
EXAMPLE = [".##..",
           "####.",
           ".####",
           "..#.."]
EXAMPLE_HULL = [(0, 1), (2, 3), (4, 2), (2, 0), (1, 0)]
EXAMPLE_ON_EDGE = [(1, 2), (3, 1)]


def _pixels(shape):
    return [(x, y) for y, line in enumerate(shape) for x, c in enumerate(line) if c == "#"]


def _image(shape, scale, hull=(), numbers=True):
    """The pixels of `shape` under its hull, with the column numbers on top and the row numbers on the left."""
    w, h = len(shape[0]), len(shape)
    room = 26 / scale if numbers else 0  # for the numbers, on two sides only
    f = Plane(x=(-0.5 - room, w - 0.5), y=(-0.5 - room, h - 0.5), y_down=True, scale=scale, pad=4)
    f.matrix([[""] * w for _ in range(h)], at=(-0.5, -0.5), cell=scale, fills={(y, x): PIXEL for x, y in _pixels(shape)},
             shade=1, brackets=False, heads=[str(x) for x in range(w)] if numbers else None,
             names=[str(y) for y in range(h)] if numbers else None)
    if hull:
        f.polygon(hull, "green", opacity=0.13, stroke=False)
    return f


def _walk_round(f, hull, r=4.5):
    """The hull's edges as arrows in the order of the list, its vertices as points, the start in purple."""
    for a, b in zip(hull, hull[1:] + hull[:1]):
        n = math.dist(a, b) * f.s
        cut = 1 - (r + 2) / n  # the head ends at the rim of the next point
        f.arrow(a, (a[0] + (b[0] - a[0]) * cut, a[1] + (b[1] - a[1]) * cut), "green", width=2.2)
    for q in hull[1:]:
        f.point(q, color="green", r=r)
    f.point(hull[0], color="purple", r=r + 1.5)


def _outwards(hull, q, d):
    """A step of d pixels from the vertex q away from the middle of the hull."""
    cx, cy = sum(v[0] for v in hull) / len(hull), sum(v[1] for v in hull) / len(hull)
    n = math.dist(q, (cx, cy))
    return (q[0] - cx) / n * d, (q[1] - cy) / n * d


# ---- what the hull is

def rubber_band(p):
    """A hand of pixels with the hull around its pixel centres."""
    f = _image(HAND, 28, HAND_HULL, numbers=False)
    for q in _pixels(HAND):
        f.point(q, color="gray", r=1.3)
    for a, b in zip(HAND_HULL, HAND_HULL[1:] + HAND_HULL[:1]):
        f.segment(a, b, "green", width=2.6)
    return f


# ---- which points, and in which order

def walk(p):
    """The vertices numbered in the order of the list, with the pixels on an edge hollow."""
    f = _image(WALK, 46, WALK_HULL)
    _walk_round(f, WALK_HULL)
    for q in WALK_ON_EDGE:
        f.point(q, color="green", r=4.5, hollow=True)
    for k, q in enumerate(WALK_HULL):
        f.label(q, str(k + 1), "green" if k else "purple", offset=_outwards(WALK_HULL, q, 16), upright=True)
    return f


# ---- the sign of a turn

def _turn(c, start, end):
    """The steps a -> b -> c on a screen; the gray arc goes from the direction of the first step to the second's."""
    a, b = (0, 1), (3, 2)
    f = Plane(x=(-0.5, 6.5), y=(-0.5, 4.5), y_down=True, scale=27, pad=6)
    f.grid()
    along = (b[0] + 3, b[1] + 1)
    f.segment(b, along, "gray", width=1.3, dashed=True)
    f.arrow(a, b, "blue", width=2.6)
    f.arrow(b, c, "orange", width=2.6)
    if start != end:
        f.turn_arrow(b, 1.25, start, end, "gray")
    for q in (a, b, c):
        f.point(q, r=3.2)
    f.label(a, "a", offset=(-2, -14))
    f.label(b, "b", offset=(-5, 15) if c[1] < 3 else (-3, -15))
    f.label(c, "c", offset=(12, -8))
    return f


def turns(p, lang="en"):
    """The same first step, then a left turn, no turn and a right turn, with the value of the formula."""
    first = math.degrees(math.atan2(1, 3))
    cs = [(5, 0), (6, 3), (4, 4)]
    panels = [_turn((5, 0), first, -45), _turn((6, 3), 0, 0), _turn((4, 4), first, math.degrees(math.atan2(2, 1)))]
    names = WORDS[lang]["turns"]
    values = [3 * (c[1] - 2) - 1 * (c[0] - 3) for c in cs]
    return row(*panels, gap=18, captions=[f"{n}: $d = {v}$" for n, v in zip(names, values)])


# ---- no polygon

def no_polygon(p):
    """One pixel; a slanted line of pixels; a vertical one. Only the ends of a line are returned."""
    cases = [(["...", ".#.", "..."], [(1, 1)], []),
             (["....#", "..#..", "#...."], [(0, 2), (4, 0)], [(2, 1)]),
             ([".#.", ".#.", ".#."], [(1, 0), (1, 2)], [(1, 1)])]
    panels = []
    for shape, ends, between in cases:
        f = _image(shape, 34)
        if len(ends) > 1:
            f.segment(*ends, "green", width=2.2)
        for q in ends[1:]:
            f.point(q, color="green", r=4.5)
        for q in between:
            f.point(q, color="green", r=4.5, hollow=True)
        f.point(ends[0], color="purple", r=6)
        panels.append(f)
    lists = ["[[1, 1]]", "[[0, 2], [4, 0]]", "[[1, 0], [1, 2]]"]
    return row(*panels, gap=30, captions=lists)


# ---- the Example

def example(p):
    """The Example's mask with its hull: the vertices carry their coordinates."""
    f = _image(EXAMPLE, 62, EXAMPLE_HULL)
    _walk_round(f, EXAMPLE_HULL)
    for q in EXAMPLE_ON_EDGE:
        f.point(q, color="green", r=4.5, hollow=True)
    offsets = {(0, 1): (-6, 20), (2, 3): (0, 18), (4, 2): (2, 19), (2, 0): (12, -16), (1, 0): (-12, -16)}
    for q in EXAMPLE_HULL:
        f.label(q, f"({q[0]}, {q[1]})", "purple" if q == EXAMPLE_HULL[0] else "green", offset=offsets[q], upright=True)
    return f


# ---- one step of the sweep

def one_step(p, lang="en"):
    """The bottom sweep meets a new point c: the turn at b is a right turn, so b goes."""
    s, a, b, c = (0, 0), (1, 3), (4, 3), (6, 5)
    others = [(2, 1), (3, 0), (3, 2)]  # swept before and dropped

    def base():
        f = Plane(x=(-0.5, 6.5), y=(-0.6, 5.6), y_down=True, scale=34, pad=8)
        f.grid()
        for q in others:
            f.point(q, color="gray", r=3)
        return f

    before, after = base(), base()
    before.segment(s, a, "green", width=2.4)
    before.arrow(a, b, "blue", width=2.6)
    before.arrow(b, c, "orange", width=2.6)
    before.segment(b, (6, 3), "gray", width=1.3, dashed=True)
    before.turn_arrow(b, 1.2, 0, 45, "gray")
    after.segment(s, a, "green", width=2.4)
    after.segment(a, c, "green", width=2.4)
    for f in (before, after):
        f.point(s, color="purple", r=6)
        for q in (a, c):
            f.point(q, color="green", r=4.5)
        f.point(b, color="red", r=4.5)
        f.label(a, "a", offset=(-12, 8))
        f.label(b, "b", "red", offset=(0, -15))
        f.label(c, "c", offset=(0, 16))
    return row(before, after, between="→", gap=52, captions=WORDS[lang]["step"])
