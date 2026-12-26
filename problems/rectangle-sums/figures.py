"""The figure of rectangle-sums (D-020, D-022). The problem has no variants: the function gets p = None.

It shows the gap the learner has to close: what a query asks for (green) and what the table gives in one
lookup (green and blue). Which other entries take the blue away, and with which signs, is the lesson, so
neither is drawn. The Example's image is too small for a rectangle that touches no edge.
"""
from draw import canvas

IMAGE = [[2, 1, 0, 3, 1], [1, 4, 2, 1, 0], [3, 0, 5, 2, 2], [1, 2, 1, 0, 3]]
QUERY = (1, 1, 3, 4)  # y0, x0, y1, x1: pixels left over above, on the left, below and on the right

CELL, TOP, LEFT = 44, 30, 34  # a cell; the first row; the first column


def one_lookup(p):
    """The pixels of a query in green, the others that S[y1, x1] also adds up in blue."""
    y0, x0, y1, x1 = QUERY
    h, w = len(IMAGE), len(IMAGE[0])
    f = canvas(LEFT + w * CELL + LEFT, TOP + h * CELL + 8)  # as wide on the right, so the image is centred
    asked = [(i, j) for i in range(y0, y1) for j in range(x0, x1)]
    fills = {(i, j): "green" if (i, j) in asked else "blue" for i in range(y1) for j in range(x1)}
    f.matrix(IMAGE, at=(LEFT, TOP), cell=CELL, brackets=False, shade=0.24, fills=fills,
             dim=[(i, j) for i in range(h) for j in range(w) if (i, j) not in fills],
             outline=((y0, x0), (y1 - 1, x1 - 1), "green"))
    for j in range(w):
        f.note((LEFT + (j + 0.5) * CELL, TOP - 11), str(j))
    for i in range(h):
        f.note((LEFT - 11, TOP + (i + 0.5) * CELL), str(i))
    return f
