"""Figures of kmeans-colors (D-020). The problem has no variants: every function gets p = None.

The plane of every figure is colour space with the blue channel left out: red to the right, green up.
All pixels of one figure have the same blue, so distances in the plane are the true distances between
the colours. The colours are the data, so nothing else is coloured: a pixel is a small square filled with its own
colour, a centre is a ring, and lines, arrows and names are in ink and grey.
"""
import math
import random

from draw import Plane, canvas, rgb, row

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"red": "red", "green": "green",
           "image": "the image", "space": "its pixels as points, 3 centres", "painted": "painted",
           "assign": "iteration {}: assign", "update": "iteration {}: update",
           "stays": "the rule: $c_2$ stays where it is",
           "black": "the mistake: $c_2$ jumps to black"},
    "vi": {"red": "đỏ", "green": "xanh lá",
           "image": "ảnh", "space": "các điểm ảnh thành điểm, 3 tâm", "painted": "ảnh đã tô",
           "assign": "lần lặp {}: gán", "update": "lần lặp {}: cập nhật",
           "stays": "đúng quy tắc: $c_2$ đứng yên",
           "black": "lỗi: $c_2$ nhảy về màu đen"},
}

# ---- `pixels_as_points`: a small picture, its letters are Y(ellow sky), R(ed barn), G(reen field)
SCENE = ["YYYYYY",
         "YRRYYY",
         "YRRYYY",
         "GRRGGG",
         "GGGGGG"]
PAINTS = {"Y": (226, 196), "R": (186, 52), "G": (66, 140)}  # red and green of each; blue is the same for all
BLUE = 40
SPREAD = 28          # how far a pixel's red and green may be from its paint
STARTS = [(0, 0), (1, 1), (4, 0)]  # the (row, column) of the pixels the three centres start on
SHOWN = (2, 4)       # the pixel that is followed from the image to the plane

# ---- `two_iterations`: the statement's example, blue is 0 everywhere
PIXELS = [(0, 0), (20, 40), (60, 120), (100, 200)]
CENTRES = [(0, 0), (20, 40)]

# ---- `empty_centre`: nobody joins c_2; the other two already sit at their means
CLOUD = [(30, 50), (150, 60), (120, 10), (200, 180), (235, 215), (240, 160)]
GROUPS = [(0, 1, 2), (3, 4, 5)]
LONELY = (40, 215)


def _assign(pixels, centres):
    """The label of every pixel; `min` keeps the first of equals, the smallest index."""
    return [min(range(len(centres)), key=lambda k: math.dist(x, centres[k]) ** 2) for x in pixels]


def _update(pixels, labels, centres):
    out = []
    for k, c in enumerate(centres):
        mine = [x for x, l in zip(pixels, labels) if l == k]
        out.append(tuple(sum(v) / len(mine) for v in zip(*mine)) if mine else c)
    return out


def _space(x, y, scale, words, step=100, title=None):
    """The red-green plane with a light grid, numbers every `step` and the names of the two channels."""
    f = Plane(x=x, y=y, scale=scale, pad=30, title=title)
    f.grid(step / 2)
    left, bottom = f.x0, f.y0
    for k in range(0, 256, step):
        if k <= f.x1:
            f.note((k, bottom), str(k), offset=(0, 11))
        if k <= f.y1:
            f.note((left, k), str(k), offset=(-5, 0), anchor="end")
    f.note((f.x1, bottom), words["red"], offset=(3, 11), anchor="start")
    f.note((left, f.y1), words["green"], offset=(-4, -11), anchor="start")
    return f


def _pixel(f, x, blue=0, half=4.5):
    """A pixel as a square of its own colour, on top of lines and rings."""
    X, Y = f.px(x)
    f._rect(X - half, Y - half, X + half, Y + half, rgb((*x, blue), 255), 1, "#ffffff", 1, layer=4)


def _centre(f, c, old=False):
    """A centre as a ring; a dashed grey one is where it was before."""
    X, Y = f.px(c)
    if old:
        f._add(3, f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="9" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="3 3"/>')
    else:
        f._add(3, f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="9" fill="#ffffff" stroke="#1f2328" stroke-width="2.2"/>')


def _links(f, pixels, labels, centres):
    for x, l in zip(pixels, labels):
        if math.dist(x, centres[l]) > 1e-9:
            f.segment(x, centres[l], "gray", width=1.3)


def _halfway(f, a, b):
    """The dashed border between two centres: the points equally far from both."""
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    f.line(mid, (mid[0] - (b[1] - a[1]), mid[1] + (b[0] - a[0])), "gray", width=1.2, dashed=True)


def _at(c):
    return "(" + ", ".join(f"{v:g}" for v in c) + ")"


# ---- an image, its pixels in colour space, and the image painted with three colours

def pixels_as_points(p, lang="en"):
    words, rng = WORDS[lang], random.Random(4)
    scene = [[tuple(v + rng.randint(-SPREAD, SPREAD) for v in PAINTS[ch]) for ch in line] for line in SCENE]
    flat = [x for line in scene for x in line]
    centres = [scene[i][j] for i, j in STARTS]
    for _ in range(10):
        labels = _assign(flat, centres)
        centres = _update(flat, labels, centres)
    cell, (m, n) = 30, (len(scene), len(scene[0]))

    def picture(colours):
        f = canvas(n * cell + 8, m * cell + 8)
        f.image([[(*x, BLUE) for x in line] for line in colours], at=(4, 4), cell=cell, full=255)
        return f

    before = picture(scene)
    i, j = SHOWN
    before._rect(4 + j * cell, 4 + i * cell, 4 + (j + 1) * cell, 4 + (i + 1) * cell, "ink", 0, "ink", 2.6, layer=3)
    before.label((4 + (j + 0.5) * cell, 4 + (i + 0.5) * cell), "x_i")
    f = _space((0, 255), (0, 255), 0.92, words)
    for x in flat:
        _pixel(f, x, BLUE, half=3.8)
    for c in centres:  # over the pixels, which lie close around it: a ring with its own colour inside
        X, Y = f.px(c)
        f._add(4, f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="8" fill="{rgb((*c, BLUE), 255)}" stroke="#ffffff" stroke-width="6"/>')
        f._add(4, f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="8" fill="none" stroke="#1f2328" stroke-width="2.2"/>')
    X, Y = f.px(scene[i][j])
    f._rect(X - 6, Y - 6, X + 6, Y + 6, "ink", 0, "ink", 2, layer=4)
    f.label(scene[i][j], "x_i", **f.place(scene[i][j], "x_i", avoid=flat + centres))
    after = picture([[centres[labels[r * n + c]] for c in range(n)] for r in range(m)])
    return row(before, f, after, between="→", captions=[words["image"], words["space"], words["painted"]], gap=34)


# ---- the two steps on the example, two iterations

def two_iterations(p, lang="en"):
    words, centres, panels, captions = WORDS[lang], CENTRES, [], []

    def panel():
        f = _space((-45, 125), (-45, 215), 0.86, words)
        for x in PIXELS:
            _pixel(f, x)
        return f

    def names(f, at, numbers):
        for k, c in enumerate(at):
            f.label(c, f"c_{k}", offset=(14, 5), anchor="start")
            if numbers:
                f.note(c, _at(c), "ink", offset=(14, 25), anchor="start")

    for step in (1, 2):
        labels = _assign(PIXELS, centres)
        f = panel()
        _halfway(f, *centres)
        _links(f, PIXELS, labels, centres)
        for c in centres:
            _centre(f, c)
        names(f, centres, False)
        for i, x in enumerate(PIXELS):
            f.label(x, f"x_{i}", "gray", offset=(-12, -10), anchor="end")
        panels.append(f)
        captions.append(words["assign"].format(step))

        moved = _update(PIXELS, labels, centres)
        f = panel()
        _links(f, PIXELS, labels, moved)
        for a, b in zip(centres, moved):
            if math.dist(a, b) > 1e-9:
                _centre(f, a, old=True)
                # beside the line of the pixels, or the arrow would hide the links
                (ax, ay), (bx, by) = f.px(a), f.px(b)
                d = math.hypot(bx - ax, by - ay)
                ox, oy = (by - ay) / d * 13, -(bx - ax) / d * 13
                f._arrow((ax + ox, ay + oy), (bx + ox, by + oy), "ink", 1.8)
            _centre(f, b)
        names(f, moved, True)
        panels.append(f)
        captions.append(words["update"].format(step))
        centres = moved
    return row(*panels, captions=captions, gap=-6)  # the right margins are empty


# ---- a centre that no pixel joined

def empty_centre(p, lang="en"):
    words, panels = WORDS[lang], []
    means = [tuple(sum(CLOUD[i][d] for i in g) / len(g) for d in (0, 1)) for g in GROUPS]
    for c2 in (LONELY, (0, 0)):
        centres = means + [c2]
        labels = _assign(CLOUD, centres)
        f = _space((-20, 260), (-20, 250), 0.9, words)
        _links(f, CLOUD, labels, centres)
        for x in CLOUD:
            _pixel(f, x)
        if c2 != LONELY:
            _centre(f, LONELY, old=True)
            (ax, ay), (bx, by) = f.px(LONELY), f.px(c2)
            t = 11 / math.hypot(bx - ax, by - ay)  # from ring to ring, so that both ends show
            f._arrow((ax + t * (bx - ax), ay + t * (by - ay)), (bx - t * (bx - ax), by - t * (by - ay)), "gray", 1.6, dashed=True)
        for k, c in enumerate(centres):
            _centre(f, c)
            f.label(c, f"c_{k}", offset=[(-14, 21), (23, 0), (23, 0)][k])  # clear of every link and of the axis numbers
        panels.append(f)
    return row(*panels, captions=[words["stays"], words["black"]], gap=40)
