"""The figure of component-boxes (D-020, D-022). The problem has no variants: the function gets p = None.

The corners of an inclusive box are pixels, so their names stand inside cells, not at the corners of the outline.
"""
from draw import canvas

LABELS = [[1, 1, 0], [0, 2, 2], [0, 0, 2]]  # the Example
INKS = {1: "blue", 2: "orange"}

CELL, TOP, LEFT = 80, 30, 34  # a cell; the first row; the first column


def boxes(p):
    """The Example's labels with the box of each, its two corner pixels named; columns and rows are numbered."""
    h, w = len(LABELS), len(LABELS[0])
    f = canvas(LEFT + w * CELL + LEFT, TOP + h * CELL + 8)  # as wide on the right, so the image is centred
    cells = [(i, j) for i in range(h) for j in range(w)]
    f.matrix(LABELS, at=(LEFT, TOP), cell=CELL, brackets=False, shade=0.2,
             fills={(i, j): INKS[LABELS[i][j]] for i, j in cells if LABELS[i][j]},
             dim=[(i, j) for i, j in cells if not LABELS[i][j]])
    for k, ink in INKS.items():
        ys, xs = [i for i, j in cells if LABELS[i][j] == k], [j for i, j in cells if LABELS[i][j] == k]
        x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
        left, top, right, bottom = LEFT + x0 * CELL + 3, TOP + y0 * CELL + 3, LEFT + (x1 + 1) * CELL - 3, TOP + (y1 + 1) * CELL - 3
        f.polygon([(left, top), (right, top), (right, bottom), (left, bottom)], ink, opacity=0, width=2.6)
        f.label((LEFT + (x0 + 0.5) * CELL, top + 13), "x_0, y_0", ink)
        f.label((LEFT + (x1 + 0.5) * CELL, bottom - 13), "x_1, y_1", ink)
    f.label((LEFT + w * CELL + 9, TOP - 11), "x", "gray")  # each axis named at its far end
    f.label((LEFT - 13, TOP + h * CELL - 4), "y", "gray")
    for j in range(w):
        f.note((LEFT + (j + 0.5) * CELL, TOP - 11), str(j))
    for i in range(h):
        f.note((LEFT - 13, TOP + (i + 0.5) * CELL), str(i))
    return f
