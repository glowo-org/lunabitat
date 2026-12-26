"""The figure of gaussian-blur (D-020, D-022). The problem has no variants: the function gets p = None.

`two_passes` follows the spike of the Example: the image, the result of the pass along the rows, and that of
the pass along the columns. Blue is the row the first pass fills; orange is one of the columns the second pass
fills, from one value of that row. A cell is shaded by its value. The numbers come from the rule of the page,
its reflected borders included.
"""
from math import ceil, exp

from draw import canvas

N, SIGMA, SPIKE = 5, 0.5, 2  # the Example: a 5 by 5 image of zeros, with a 1 at (SPIKE, SPIKE)
FOLLOWED = 1                 # the column outlined after the second pass

CELL, NARROW, HIGH = 54, 26, 40   # the width of a cell, in the image too; their height
LEFT, TOP, GAP = 6, 30, 44        # the first grid's corner; the room for an arrow

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {"en": {"image": "image", "rows": "after the pass along rows", "columns": "after the pass along columns"},
         "vi": {"image": "ảnh", "rows": "sau lượt theo hàng", "columns": "sau lượt theo cột"}}


def _pass(line):
    """One 1D pass over a list of N values, borders reflected without repeating the edge."""
    r = ceil(3 * SIGMA)
    k = [exp(-(i - r) ** 2 / (2 * SIGMA**2)) for i in range(2 * r + 1)]
    mirror = lambda i: abs(i) if i < N else 2 * (N - 1) - i
    return [sum(k[i] / sum(k) * line[mirror(x + i - r)] for i in range(2 * r + 1)) for x in range(N)]


def two_passes(p, lang="en"):
    """The spike, spread along its row, then every value of the row spread along its column."""
    words = WORDS[lang]
    image = [[int((y, x) == (SPIKE, SPIKE)) for x in range(N)] for y in range(N)]
    rows = [_pass(line) for line in image]
    columns = [list(line) for line in zip(*(_pass(column) for column in zip(*rows)))]

    first = LEFT + N * NARROW + GAP
    second = first + N * CELL + GAP
    mid = TOP + (SPIKE + 0.5) * HIGH
    f = canvas(second + N * CELL + 6, TOP + N * HIGH + 6)
    for values, left, wide, word, outline in (
            (image, LEFT, NARROW, "image", None),
            (rows, first, CELL, "rows", ((SPIKE, 0), (SPIKE, N - 1), "blue")),
            (columns, second, CELL, "columns", ((0, FOLLOWED), (N - 1, FOLLOWED), "orange"))):
        cells = [(y, x) for y in range(N) for x in range(N)]
        for y, x in cells:
            if values[y][x]:  # the square root keeps the small values visible
                x0, y0 = left + x * wide, TOP + y * HIGH
                f.polygon([(x0, y0), (x0 + wide, y0), (x0 + wide, y0 + HIGH), (x0, y0 + HIGH)], "gray",
                          opacity=round(0.6 * values[y][x] ** 0.5, 3), stroke=False)
        f.matrix([[f"{v:.4f}" if v % 1 else str(int(v)) for v in line] for line in values], at=(left, TOP),
                 cell=(wide, HIGH), brackets=False, outline=outline, dim=[(y, x) for y, x in cells if not values[y][x]])
        f.note((left + N * wide / 2, TOP - 15), words[word], "ink")
    for left in (first, second):
        f.arrow((left - GAP + 9, mid), (left - 9, mid), "gray", width=1.6)
    return f
