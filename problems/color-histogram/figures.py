"""The figure of color-histogram (D-020, D-022). The problem has no variants: the function gets p = None.

A tiny picture, the same pixels in other places, and the histograms of the three channels that both
share. A histogram is built of squares, one per pixel in the pixel's own colour, so the counting
shows. The subject is colour: the pixels are the data, and the rest is ink and gray.
"""
from draw import canvas, rgb

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"picture": "a picture", "moved": "its pixels, moved", "bin": "bin",
           "channels": ("channel 0 (red)", "channel 1 (green)", "channel 2 (blue)")},
    "vi": {"picture": "một bức ảnh", "moved": "đổi chỗ các điểm ảnh", "bin": "khoảng",
           "channels": ("kênh 0 (đỏ)", "kênh 1 (xanh lá)", "kênh 2 (xanh dương)")},
}

COLOURS = {"S": (150, 200, 245), "R": (225, 60, 50), "Y": (250, 210, 60), "G": (50, 160, 70)}  # sky, petal, centre, grass
PICTURE = ["SSRSS", "SRYRS", "SSRSS", "SSGSS", "GGGGG"]
MOVED = ["SGSSR", "GSSGS", "SRSSG", "SSYSR", "RGSSG"]
BINS = 4

TOP, FLOOR = 34, 184              # the band the pictures and the bars stand in
CELL, SQUARE, TALL = 25, 20, 9    # a pixel of a picture; the width and height of its square in a bar
LEFT, STEP, SLOT = 334, 124, 26   # the first histogram, from one to the next, a bin


def _picture(f, left, rows, title):
    f.note((left + len(rows[0]) * CELL / 2, 14), title, "ink")
    top = FLOOR - len(rows) * CELL
    for y, row in enumerate(rows):
        for x, name in enumerate(row):
            _box(f, left + x * CELL, top + y * CELL, CELL, CELL, COLOURS[name])


def _box(f, x, y, wide, tall, colour):
    corners = [(x, y), (x + wide, y), (x + wide, y + tall), (x, y + tall)]
    f.polygon(corners, rgb(colour, 255), opacity=1, stroke=False)
    f.polygon(corners, "white", opacity=0, width=1)


def same_counts(p, lang="en"):
    """Two pictures of the same 25 pixels and their common histograms, one per channel, with 4 bins."""
    assert sorted("".join(PICTURE)) == sorted("".join(MOVED))
    f, w = canvas(692, 208), WORDS[lang]
    _picture(f, 4, PICTURE, w["picture"])
    _picture(f, 154, MOVED, w["moved"])
    pixels = sorted("".join(PICTURE), key="SGRY".index)
    f.note((LEFT - 8, FLOOR + 12), w["bin"], anchor="end")
    for c, title in enumerate(w["channels"]):
        left = LEFT + c * STEP
        f.note((left + BINS * SLOT / 2, 14), title, "ink")
        for b in range(BINS):
            inside = [name for name in pixels if COLOURS[name][c] * BINS // 256 == b]
            x = left + b * SLOT
            for k, name in enumerate(inside):
                _box(f, x + (SLOT - SQUARE) / 2, FLOOR - (k + 1) * TALL, SQUARE, TALL, COLOURS[name])
            f.note((x + SLOT / 2, FLOOR - len(inside) * TALL - 8), str(len(inside)), "ink")
            f.note((x + SLOT / 2, FLOOR + 12), str(b))
        f.segment((left, FLOOR), (left + BINS * SLOT, FLOOR), "gray", width=1)
    return f
