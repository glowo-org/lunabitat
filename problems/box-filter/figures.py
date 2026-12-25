"""The figure of box-filter (D-020, D-022). The problem has no variants: the function gets p = None.

Two windows of the same r on one image: blue is whole, orange is cut at the corner, with its missing part
dashed. Beside each, the pixels it keeps and their mean. How the sums are found is the lesson, so the
figure only gives them.
"""
from draw import canvas

IMAGE = [[2, 1, 3, 2, 4, 5, 7],
         [3, 4, 6, 1, 2, 8, 4],
         [1, 5, 3, 7, 3, 2, 6],
         [2, 2, 7, 1, 5, 1, 3],
         [4, 1, 2, 6, 3, 5, 2]]
R = 1
MIDDLE, CORNER = (2, 2), (0, 6)  # the pixels (y, x) in the middle of the two windows

CELL, SIDE, GAP = 38, 168, 16  # a cell; the room for words on each side; from the words to what they name

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {"en": {"pixels": "pixels", "mean": "mean"}, "vi": {"pixels": "điểm ảnh", "mean": "trung bình"}}


def _window(y, x):
    """The pixels of the window around (y, x) that are inside the image."""
    return [(i, j) for i in range(y - R, y + R + 1) for j in range(x - R, x + R + 1)
            if 0 <= i < len(IMAGE) and 0 <= j < len(IMAGE[0])]


def two_windows(p, lang="en"):
    """A window inside the image and one cut at its corner, each with its number of pixels and its mean."""
    words, h, w = WORDS[lang], len(IMAGE), len(IMAGE[0])
    left, top = SIDE, 6 + R * CELL  # the image; the row outside it stands above
    f = canvas(left + (w + R) * CELL + SIDE, top + h * CELL + 6)
    windows = {"blue": MIDDLE, "orange": CORNER}
    fills = {c: color for color, at in windows.items() for c in _window(*at)}

    y, x = CORNER
    x0, x1 = left + (x - R) * CELL + 2, left + (x + R + 1) * CELL - 2
    y0, y1 = top + (y - R) * CELL + 2, top + (y + R + 1) * CELL - 2
    f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "orange", opacity=0, width=1.4, dashed=True)
    f.matrix(IMAGE, at=(left, top), cell=CELL, brackets=False, fills=fills, strong=[MIDDLE, CORNER],
             dim=[(i, j) for i in range(h) for j in range(w) if (i, j) not in fills])

    for (color, (y, x)), at, anchor in zip(windows.items(), (left - GAP, left + (w + R) * CELL + GAP), ("end", "start")):
        kept = [IMAGE[i][j] for i, j in _window(y, x)]
        mid = top + (y + 0.5) * CELL
        mean = sum(kept) / len(kept)
        f.label((at, mid - 11), f"{len(kept)} {words['pixels']}", color, anchor=anchor, upright=True)
        f.label((at, mid + 11), f"{words['mean']} {sum(kept)}/{len(kept)} = {mean:g}", color, anchor=anchor, upright=True)
    return f
