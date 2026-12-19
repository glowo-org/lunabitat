"""Figures of convex-hull (D-020). The problem has no variants: every function gets p = None.

One colour for one role on every figure: grey squares are foreground pixels, green is the hull, or a
turn that goes its way (counter-clockwise on screen), red a turn the wrong way, purple the start.
Every drawing has y down, as the screen does.
"""
from math import atan2, degrees

from draw import Plane, row

# `rubber_band`: a compact shape and one with gaps
DISC = [[int((x - 4) ** 2 + (y - 4) ** 2 <= 17) for x in range(9)] for y in range(9)]
HAND = [[int(c == "#") for c in line] for line in (
    ".....#.....",
    ".#...#...#.",
    ".##..#..##.",
    "..#..#..#..",
    "..##.#.##..",
    "...#####...",
    "#..#####...",
    "########...",
    "..######...",
    "...####....")]

# the mask of the Example
MASK = [[0, 1, 1, 0, 0],
        [1, 1, 1, 1, 0],
        [0, 1, 1, 1, 1],
        [0, 0, 1, 0, 0]]

# `three_turns`: foreground pixels of the Example, all from its first vertex
TURNS = [("left", (0, 1), (2, 3), (4, 2)), ("straight", (0, 1), (1, 2), (2, 3)), ("right", (0, 1), (1, 1), (2, 3))]

# `one_pop`: the points kept so far, and the next one of the sweep
KEPT, NEXT = [(0, 0), (1, 3), (3, 3)], (5, 5)

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"disc": "disc", "hand": "hand", "solidity": "solidity", "start": "start",
           "left": "counter-clockwise", "straight": "straight on", "right": "clockwise",
           "before": "a clockwise turn", "after": "the last point popped",
           "new": "new", "popped": "popped"},
    "vi": {"disc": "đĩa", "hand": "bàn tay", "solidity": "độ đặc", "start": "đầu",
           "left": "ngược chiều kim đồng hồ", "straight": "đi thẳng", "right": "theo chiều kim đồng hồ",
           "before": "rẽ theo chiều kim đồng hồ", "after": "điểm cuối bị bỏ",
           "new": "mới", "popped": "bị bỏ"},
}


def _turn(a, b, c):
    """The number d of the page."""
    return (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])


def _hull(mask):
    """The vertices in the order of the Task, and the foreground pixels in the middle of an edge."""
    pts = sorted((x, y) for y, line in enumerate(mask) for x, v in enumerate(line) if v)

    def half(points):
        kept = []
        for q in points:
            while len(kept) > 1 and _turn(kept[-2], kept[-1], q) >= 0:
                kept.pop()
            kept.append(q)
        return kept[:-1]

    hull = half(pts) + half(pts[::-1])
    edges = list(zip(hull, hull[1:] + hull[:1]))
    return hull, [q for q in pts if q not in hull and any(_turn(a, b, q) == 0 for a, b in edges)]


def _inside(hull, mask):
    """How many pixels have their centre inside the hull or on it."""
    edges = list(zip(hull, hull[1:] + hull[:1]))
    return sum(all(_turn(a, b, (x, y)) <= 0 for a, b in edges) for y in range(len(mask)) for x in range(len(mask[0])))


def _pixels(mask, cell, pad):
    """The mask, its foreground in grey; the point (x, y) is the centre of that pixel."""
    h, w = len(mask), len(mask[0])
    f = Plane(x=(-0.5, w - 0.5), y=(-0.5, h - 0.5), y_down=True, scale=cell, pad=pad)
    f.image([[0.82 if v else 1 for v in line] for line in mask], at=(-0.5, -0.5), cell=cell, numbers=False)
    return f


def _bend(f, a, b, c, color, radius):
    """The turn at b: the walk a, b as it would go straight on (dashed), and an arc from there to c."""
    u, v = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
    start = degrees(atan2(u[1], u[0]))
    sweep = degrees(atan2(_turn(a, b, c), u[0] * v[0] + u[1] * v[1]))
    n = (u[0] ** 2 + u[1] ** 2) ** 0.5
    reach = radius * 1.35 / n
    f.segment(b, (b[0] + u[0] * reach, b[1] + u[1] * reach), "gray", width=1.4, dashed=True)
    f.turn_arrow(b, radius, start, start + sweep, color, width=2)


# ---- what the hull is

def rubber_band(p, lang="en"):
    """A disc and a hand, the hull around their pixel centres, and the solidity of each."""
    words = WORDS[lang]
    panels, captions = [], []
    for name, mask in (("disc", DISC), ("hand", HAND)):
        f = _pixels(mask, 22, 6)
        hull, _ = _hull(mask)
        f.polygon(hull, "green", opacity=0.12, width=2.4)
        for y, line in enumerate(mask):
            for x, v in enumerate(line):
                if v:
                    f.point((x, y), color="green" if (x, y) in hull else "gray", r=2.8 if (x, y) in hull else 1)
        n, m = sum(map(sum, mask)), _inside(hull, mask)
        panels.append(f)
        captions.append(f"{words[name]}: {words['solidity']} {n} / {m} = {n / m:.2f}")
    return row(*panels, captions=captions, gap=56)


# ---- what to return, on the mask of the Example

def walk_round(p, lang="en"):
    words = WORDS[lang]
    f = _pixels(MASK, 52, 30)
    hull, middle = _hull(MASK)
    for x in range(len(MASK[0])):
        f.note((x, -0.5), str(x), offset=(0, -10))
    for y in range(len(MASK)):
        f.note((-0.5, y), str(y), offset=(-10, 0))
    f.polygon(hull, "green", opacity=0.1, width=2.2)
    for a, b in zip(hull, hull[1:] + hull[:1]):  # the heads past the middle, where a white dot may lie
        f.arrow(a, (a[0] + 0.78 * (b[0] - a[0]), a[1] + 0.78 * (b[1] - a[1])), "green")
    for y, line in enumerate(MASK):
        for x, v in enumerate(line):
            if v and (x, y) not in hull:
                f.point((x, y), color="ink", r=4, hollow=True) if (x, y) in middle else f.point((x, y), color="gray", r=1.6)
    for q in hull:
        f.point(q, color="green", r=4.5)
    f.point(hull[0], color="purple", r=6)
    f.note(hull[0], words["start"], "purple", offset=(-5, -17))
    return f


# ---- the sign of a turn

def three_turns(p, lang="en"):
    """Three walks a, b, c over pixels of the Example: the turn at b and the number d."""
    words = WORDS[lang]
    panels, captions = [], []
    for name, a, b, c in TURNS:
        d = _turn(a, b, c)
        color = "green" if d < 0 else "red" if d > 0 else "gray"
        f = Plane(x=(0, 4.6), y=(0, 4.1), y_down=True, scale=40, pad=20)
        f.grid()
        f.axes()
        f.arrow(a, b, "ink")
        f.arrow(b, c, "ink")
        if d:
            _bend(f, a, b, c, color, 0.6)
        for q, letter in ((a, "a"), (b, "b"), (c, "c")):
            f.point(q, r=3.2)
        f.label(a, "a", offset=(-11, 0))
        f.label(b, "b", offset=(0, -14) if d > 0 else (-12, 8))
        f.label(c, "c", offset=(12, 0))
        f.label((3.1, 0.6), f"d = {d}", color)  # on the grid's free corner, above every walk
        panels.append(f)
        captions.append(words[name])
    return row(*panels, captions=captions, gap=20)


# ---- one moment of the first sweep

def one_pop(p, lang="en"):
    """The last three points turn the wrong way: the middle one leaves."""
    words = WORDS[lang]
    frame = dict(x=(-0.5, 6.2), y=(-0.5, 5.5), y_down=True, scale=32, pad=14)
    a, b = KEPT[-2:]

    f = Plane(**frame)
    f.grid()
    for s, t in zip(KEPT, KEPT[1:]):
        f.arrow(s, t, "ink")
    f.arrow(b, NEXT, "ink", dashed=True)
    _bend(f, a, b, NEXT, "red", 1.1)

    g = Plane(**frame)
    g.grid()
    rest = KEPT[:-1]
    for s, t in zip(rest, rest[1:]):
        g.arrow(s, t, "ink")
    g.arrow(a, NEXT, "ink", dashed=True)
    _bend(g, rest[-2], a, NEXT, "green", 1.1)
    for h, kept in ((f, KEPT), (g, rest)):
        for q in kept:
            h.point(q)
        h.point(NEXT, hollow=True)
        h.note(NEXT, words["new"], "ink", offset=(9, 0), anchor="start")
    g.point(b, color="red", hollow=True)
    g.note(b, words["popped"], "red", offset=(0, -14))
    return row(f, g, captions=[words["before"], words["after"]], between="→", gap=44)
