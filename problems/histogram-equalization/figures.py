"""Figure of histogram-equalization (D-020, D-022). The problem has no variants: the function gets p = None.

`night_scene` shows a small drawn scene, `_scene`, before and after equalization, its pixels in their own
greys. Under each picture is its histogram, blue (before) or green (after), and under that, on the same
levels, its CDF in purple.
"""
import math

from draw import canvas, rgb, row

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"before": "before", "after": "after"},
    "vi": {"before": "trước", "after": "sau"},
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
    """A picture with its histogram and its CDF under it, over all the levels from 0 to 255, one pixel of
    the drawing per level; `most` is the count the tallest bar stands for."""
    cell, left, top, tall, rise = 8, 16, 4, 64, 64  # tall and rise: the heights of the histogram and of the CDF
    f = canvas(256 + 2 * left, top + H * cell + 16 + tall + 14 + rise + 34)
    for y, line in enumerate(image):  # runs of one grey, each a little larger so that no seam shows
        x = 0
        while x < W:
            end = x
            while end < W and line[end] == line[x]:
                end += 1
            _box(f, left + x * cell, top + y * cell, left + end * cell + (0.6 if end < W else 0),
                 top + (y + 1) * cell + (0.6 if y < H - 1 else 0), rgb([line[x]] * 3, 255))
            x = end
    base = top + H * cell + 16 + tall
    hist = _counts(image)
    for v, c in hist.items():
        _box(f, left + v, base - c / most * tall, left + v + 1.6, base, color, 0.75)
    f.segment((left, base), (left + 256, base), "gray", width=1.2)
    base += 14 + rise
    f.segment((left, base), (left + 256, base), "gray", width=1.2)
    at, height = 0, base  # the CDF: flat, and one step up at each level the image uses
    for v, total in [*_running(hist).items(), (255, W * H)]:
        y = base - total / (W * H) * rise
        f.segment((left + at, height), (left + v, height), "purple", width=1.8)
        f.segment((left + v, height), (left + v, y), "purple", width=1.8)
        at, height = v, y
    for v in (0, 64, 128, 192, 255):
        f.segment((left + v, base), (left + v, base + 4), "gray", width=1)
        f.note((left + v, base), str(v), offset=(0, 14))
    return f


def night_scene(p, lang="en"):
    """The scene with its histogram and its CDF, then the same after equalization."""
    words = WORDS[lang]
    before = _scene()
    new = _new_levels(_counts(before))
    after = [[new[v] for v in line] for line in before]
    most = max(_counts(before).values())
    return row(_picture_and_histogram(before, "blue", most), _picture_and_histogram(after, "green", most),
               between="→", gap=40, captions=[words["before"], words["after"]])
