"""The figure of find-red-dot (D-020, D-022). The problem has no variants: the function gets p = None.

A small made scene and two masks of it, each worked out from the pixels by one rule alone: "bright" is a
high red channel, "red" a red channel well above the other two. The subject is colour, so the pixels are
the data; the masks are white where the rule catches a pixel, and everything else is ink.
"""
import math

from draw import canvas, rgb, row

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"scene": "an example scene", "bright": "bright alone", "red": "red alone",
           "dot": "dot", "highlight": "highlight", "patch": "dull patch"},
    "vi": {"scene": "một cảnh ví dụ", "bright": "chỉ xét độ sáng", "red": "chỉ xét màu đỏ",
           "dot": "chấm laser", "highlight": "đốm trắng", "patch": "mảng đỏ sẫm"},
}

W, H, CELL, SIDE = 36, 27, 6, 2  # the image, a pixel on the screen, the room for the frame
DISCS = {  # centre (x, y), radius, colour; the patch is much larger than the dot
    "highlight": ((9, 6), 3.3, (0.96, 0.96, 0.96)),
    "patch": ((25, 10), 7.2, (0.52, 0.15, 0.15)),
    "dot": ((10, 18), 2.3, (0.98, 0.12, 0.12)),
}
RULES = {"bright": lambda r, g, b: r > 0.8, "red": lambda r, g, b: r - max(g, b) > 0.3}


def _pixel(x, y):
    """The colour at a pixel: the disc that covers it, else the wall, in a few smooth steps."""
    for (cx, cy), radius, colour in DISCS.values():
        if (x - cx) ** 2 + (y - cy) ** 2 <= radius**2:
            return colour
    waves = math.sin(x / 9 + 1) * math.cos(y / 8), math.sin(x / 12 + 4) * math.cos(y / 11 + 1), math.cos(x / 11 + y / 12)
    return tuple(0.52 + 0.03 * round(3.5 * v) for v in waves)


def _panel(fill, words=None):
    """The image, `fill(colour)` the colour each pixel is drawn in (None: left black), the discs named by `words`."""
    f = canvas(W * CELL + 2 * SIDE, H * CELL + 2 * SIDE)

    def box(x0, y0, x1, y1, colour, **look):
        a, b, c, d = (SIDE + v * CELL for v in (x0, y0, x1, y1))
        f.polygon([(a, b), (c, b), (c, d), (a, d)], colour, **look)

    box(0, 0, W, H, "ink", opacity=1, stroke=False)
    for y in range(H):
        fills = [fill(_pixel(x, y)) for x in range(W)]
        x = 0
        while x < W:  # pixels of one colour side by side are one box
            end = x + 1
            while end < W and fills[end] == fills[x]:
                end += 1
            if fills[x]:
                box(x, y, end, y + 1, fills[x], opacity=1, width=0.6)  # the thin edge closes the seams
            x = end
    box(0, 0, W, H, "gray", opacity=0, width=1)
    for name, ((cx, cy), radius, _) in DISCS.items() if words else ():
        f.note((SIDE + (cx + 0.5) * CELL, SIDE + (cy + 0.5 + radius) * CELL + 11), words[name], "ink")
    return f


def one_rule_each(p, lang="en"):
    """The scene, the pixels that "bright" alone catches, and those that "red" alone catches."""
    words = WORDS[lang]

    def mask(rule):
        caught = [name for name, (_, _, colour) in DISCS.items() if rule(*colour)]
        assert len(caught) == 2 and "dot" in caught  # the dot, and one thing that is not
        return _panel(lambda c: "#ffffff" if rule(*c) else None)

    return row(_panel(rgb, words), *(mask(RULES[r]) for r in ("bright", "red")),
               captions=[words["scene"], words["bright"], words["red"]], gap=22)
