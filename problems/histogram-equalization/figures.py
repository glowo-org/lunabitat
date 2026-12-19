"""Figures of histogram-equalization (D-020). The problem has no variants: every function gets p = None.

One colour for one role on every figure: blue counts pixels of the input image (its histogram), purple
is the running total (the CDF), green is an output level and the output image's histogram. Pixels of a
picture are drawn in their own greys.

`night_scene` uses a small drawn scene; the three others follow one image of 20 pixels, IMAGE, whose
numbers are easy by hand: N - cdf_min = 15, so every pixel counted adds exactly 255 / 15 = 17.
"""
import math

from draw import canvas, matrix, rgb, row

IMAGE = [[30, 40, 40, 50, 60],
         [30, 40, 50, 70, 80],
         [30, 40, 50, 70, 60],
         [30, 30, 40, 40, 50]]

PALE_PURPLE = "#d3adf7"

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"before": "before", "after": "after", "image": "the image", "hist": "histogram: hist[$v$]",
           "cdf": "CDF: cdf[$v$]", "in": "level in", "out": "level out"},
    "vi": {"before": "trước", "after": "sau", "image": "ảnh", "hist": "biểu đồ tần suất: hist[$v$]",
           "cdf": "CDF: cdf[$v$]", "in": "mức vào", "out": "mức ra"},
}


def _counts(image):
    """{level: number of pixels}, from dark to bright."""
    flat = [v for line in image for v in line]
    return {v: flat.count(v) for v in sorted(set(flat))}


def _running(hist):
    """{level: cdf} on the levels the image uses."""
    total, out = 0, {}
    for v, c in hist.items():
        total += c
        out[v] = total
    return out


def _new_levels(hist):
    """{level in: level out}, by the rule of the statement."""
    cdf = _running(hist)
    low, n = min(cdf.values()), max(cdf.values())
    return {v: math.floor((c - low) / (n - low) * 255 + 0.5) for v, c in cdf.items()}


def _box(f, x0, y0, x1, y1, color, opacity=1.0):
    f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, opacity=opacity, stroke=False)


# ---- a dark picture, before and after

W, H = 32, 20  # the size of the scene


def _scene():
    """A house under the moon at night: every level lies between 18 and 76."""
    image = [[0] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            v = 34 + 2 * (y // 4) + (x // 2 * 7 + y // 2 * 5) % 3    # the sky, a little lighter lower down
            if (x - 26) ** 2 + (y - 4) ** 2 <= 7:
                v = 76                                                # the moon
            if y >= 14 - round(2.2 * math.sin(x / 5)):
                v = 27 + y % 2                          # a hill
            if y >= 16:
                v = 30 + y % 4                          # the grass
            if 5 <= x <= 14 and 9 <= y <= 16:
                v = 52 + (y % 2)                                      # the wall
            if 4 <= y <= 8 and abs(x - 9.5) <= (y - 3) * 1.3:
                v = 20 + (y % 2)                                      # the roof
            if x in (7, 8) and y in (11, 12):
                v = 40                                                # a window
            if x in (11, 12) and 12 <= y <= 16:
                v = 22                                                # the door
            if x in (20, 21) and 11 <= y <= 16:
                v = 24                                                # a tree: the trunk, then the leaves
            if (x - 20.5) ** 2 + (y - 8.5) ** 2 <= 10:
                v = 18 + y % 2
            image[y][x] = v
    return image


def _picture_and_histogram(image, color, most):
    """A picture with its histogram under it, over all the levels from 0 to 255, one pixel of the
    drawing per level; `most` is the count the tallest bar stands for."""
    cell, left, top, tall = 8, 16, 4, 84
    f = canvas(256 + 2 * left, top + H * cell + 20 + tall + 34)
    for y, line in enumerate(image):  # runs of one grey, each a little larger so that no seam shows
        x = 0
        while x < W:
            end = x
            while end < W and line[end] == line[x]:
                end += 1
            _box(f, left + x * cell, top + y * cell, left + end * cell + (0.6 if end < W else 0),
                 top + (y + 1) * cell + (0.6 if y < H - 1 else 0), rgb([line[x]] * 3, 255))
            x = end
    base = top + H * cell + 20 + tall
    for v, c in _counts(image).items():
        _box(f, left + v, base - c / most * tall, left + v + 1.6, base, color)
    f.segment((left, base), (left + 256, base), "gray", width=1.2)
    for v in (0, 64, 128, 192, 255):
        f.segment((left + v, base), (left + v, base + 4), "gray", width=1)
        f.note((left + v, base), str(v), offset=(0, 14))
    return f


def night_scene(p, lang="en"):
    """The scene and its histogram, then the same after equalization."""
    words = WORDS[lang]
    before = _scene()
    new = _new_levels(_counts(before))
    after = [[new[v] for v in line] for line in before]
    most = max(_counts(before).values())
    return row(_picture_and_histogram(before, "blue", most), _picture_and_histogram(after, "green", most),
               between="→", gap=40, captions=[words["before"], words["after"]])


# ---- the small image: counting, then adding up

STEP, UNIT = 34, 8.2  # pixels between two levels of IMAGE (10 apart), and per counted pixel


def _x(v, left):
    return left + (v - 20) / 10 * STEP


def _levels_axis(f, left, base, right=90):
    f.segment((_x(20, left), base), (_x(right, left), base), "gray", width=1.2)
    for v in _counts(IMAGE):
        f.note((_x(v, left), base), str(v), offset=(0, 13))
    f.label((_x(right, left), base), "v", "gray", offset=(9, 0))


def _staircase(f, x, y, start, end, color="purple", width=2.0):
    """The CDF of IMAGE from level `start` to `end`: flat, and one step up at each level the image
    uses. `x` and `y` give the place in pixels of a level and of a count. Returns {level: cdf}."""
    cdf, at, height = _running(_counts(IMAGE)), start, 0
    for v, c in cdf.items():
        f.segment((x(at), y(height)), (x(v), y(height)), color, width=width)
        f.segment((x(v), y(height)), (x(v), y(c)), color, width=width)
        at, height = v, c
    f.segment((x(at), y(height)), (x(end), y(height)), color, width=width)
    return cdf


def count_and_add(p, lang="en"):
    """IMAGE as numbers, its histogram, and its CDF as a staircase, on one vertical scale."""
    words = WORDS[lang]
    n, hist = 20, _counts(IMAGE)
    tall = n * UNIT
    base, high = 18 + tall, 18 + tall + 26
    bars = canvas(_x(90, 12) + 22, high)
    for v, c in hist.items():
        _box(bars, _x(v, 12) - 9, base - c * UNIT, _x(v, 12) + 9, base, "blue", 0.75)
        bars.note((_x(v, 12), base - c * UNIT), str(c), "blue", offset=(0, -10))
    _levels_axis(bars, 12, base)
    stairs = canvas(_x(90, 12) + 22, high)
    for v, c in _staircase(stairs, lambda v: _x(v, 12), lambda c: base - c * UNIT, 20, 90).items():
        stairs.point((_x(v, 12), base - c * UNIT), color="purple", r=3)
        stairs.note((_x(v, 12), base - c * UNIT), str(c), "purple", offset=(-6, -9), anchor="end")
    _levels_axis(stairs, 12, base)
    return row(matrix(IMAGE, cell=30, brackets=False), bars, stairs, gap=20,
               captions=[words["image"], words["hist"], words["cdf"]])


# ---- the staircase as the map from level in to level out

def levels_in_and_out(p, lang="en"):
    """The same staircase, read on a second scale: 0 at its first step, 255 at its top. One level is
    followed from the input up to the stairs and across to the output."""
    words = WORDS[lang]
    unit, left, step = 12, 92, 46
    n, show = 20, 40
    hist = _counts(IMAGE)
    new = _new_levels(hist)
    x = lambda v: left + (v - 20) / 10 * step
    base = 20 + n * unit
    y = lambda c: base - c * unit
    end = x(90)
    f = canvas(end + 92, base + 46)
    cdf = _staircase(f, x, y, 20, 90, PALE_PURPLE, width=5)  # wide and pale: the arrows run on it and leave it visible
    # the two scales: the running total on the left, the new level on the right
    f.segment((x(20), y(0)), (x(20), y(n)), "gray", width=1.2)
    f.segment((x(20), base), (end, base), "gray", width=1.2)
    f.segment((end, y(min(cdf.values()))), (end, y(n)), "green", width=1.6)
    f.note((x(20), y(0)), "0", "purple", offset=(-9, 0), anchor="end")
    for v, c in cdf.items():
        f.segment((x(20) - 4, y(c)), (x(20), y(c)), "gray", width=1)
        f.note((x(20), y(c)), str(c), "purple", offset=(-9, 0), anchor="end")
        f.segment((end, y(c)), (end + 4, y(c)), "green", width=1)
        f.note((end, y(c)), str(new[v]), "green", offset=(9, 0), anchor="start")
        if v != show and x(v) + step < end:  # from where the stairs leave this height
            f.segment((x(v) + step, y(c)), (end, y(c)), "light", width=1, dashed=True)
        f.point((x(v), y(c)), color="purple", r=3)
        f.note((x(v), base), str(v), "blue", offset=(0, 13))
    f.arrow((x(show), base), (x(show), y(cdf[show]) + 4), "blue", width=1.6)
    f.arrow((x(show) + 4, y(cdf[show])), (end, y(cdf[show])), "green", width=1.6)
    f.label((x(20), y(min(cdf.values()))), "cdf$_{min}$", "purple", offset=(-28, 0), anchor="end", upright=True)
    f.label((x(20), y(n)), "N", "purple", offset=(-28, 0), anchor="end")
    f.note(((x(20) + end) / 2, base), words["in"], "blue", offset=(0, 32))
    f.note((end, (y(5) + y(n)) / 2), words["out"], "green", offset=(36, 0), anchor="start")
    return f


# ---- where each bar goes

def bars_move(p):
    """The histogram of IMAGE and that of its output on two lines from 0 to 255 at one scale, and a
    line from each level to its new place."""
    hist = _counts(IMAGE)
    new = _new_levels(hist)
    left, scale, unit, half = 24, 2.2, 8, 7
    x = lambda v: left + v * scale
    top, low = 66, 256
    f = canvas(x(255) + 24, low + 26)
    for base, levels, color in ((top, {v: v for v in hist}, "blue"), (low, new, "green")):
        f.segment((x(0) - half, base), (x(255) + half, base), "gray", width=1.2)
        for v, c in hist.items():
            _box(f, x(levels[v]) - half, base - c * unit, x(levels[v]) + half, base, color, 0.75)
            f.note((x(levels[v]), base), str(levels[v]), color, offset=(0, 13))
        for end in (0, 255):
            if end not in levels.values():
                f.note((x(end), base), str(end), offset=(0, 13))
    for v, c in hist.items():
        f.arrow((x(v), top + 23), (x(new[v]), low - c * unit - 4), "gray", width=1.2)
    return f
