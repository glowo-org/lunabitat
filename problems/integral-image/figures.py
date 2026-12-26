"""The figure of integral-image (D-020, D-022). The problem has no variants: the function gets p = None.

The Example, image and table side by side. Blue is what one entry adds up, green the entry; the extra
row and column of zeros are gray. The rows of the two line up, so the table sticks out by its extra row.
"""
from draw import canvas

IMAGE = [[1, 2], [3, 4]]  # the Example
ENTRY = (1, 2)            # the entry that is followed: one row and two columns, so y and x cannot be mixed up

CELL, TOP, LEFT, GAP = 48, 50, 34, 110  # a cell; the table's first row; the image's first column; image to table


def one_entry(p):
    """The image and its table, the pixels that S[1, 2] adds up, and the extra zeros."""
    h, w = len(IMAGE), len(IMAGE[0])
    table = [[sum(IMAGE[i][j] for i in range(y) for j in range(x)) for x in range(w + 1)] for y in range(h + 1)]
    y, x = ENTRY
    right = LEFT + w * CELL + GAP
    f = canvas(right + (w + 1) * CELL + 8, TOP + (h + 1) * CELL + 8)

    def grid(values, at, title, **kw):
        rows, cols = len(values), len(values[0])
        f.matrix(values, at=at, cell=CELL, brackets=False, **kw)
        for j in range(cols):
            f.note((at[0] + (j + 0.5) * CELL, at[1] - 11), str(j))
        for i in range(rows):
            f.note((at[0] - 11, at[1] + (i + 0.5) * CELL), str(i))
        f.label((at[0] + cols * CELL / 2, at[1] - 34), title, upright=title != "S")

    grid(IMAGE, (LEFT, TOP + CELL), "image", fills={(i, j): "blue" for i in range(y) for j in range(x)}, shade=0.22)
    zeros = [(i, j) for i in range(h + 1) for j in range(w + 1) if not (i and j)]
    grid(table, (right, TOP), "S", fills={**{c: "gray" for c in zeros}, ENTRY: "green"}, dim=zeros, strong=[ENTRY])
    f.arrow((LEFT + w * CELL + 14, TOP + 1.5 * CELL), (right - 30, TOP + 1.5 * CELL), "gray", width=1.6)
    return f
