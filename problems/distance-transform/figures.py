"""The figure of distance-transform (D-020, D-022). The problem has no variants: the function gets p = None.

One row of the drawing is one row of the image, through all three panels. Orange is the way between
rows, y - y', and blue the way along a row, G; green is the smallest sum. Every number is worked out
from the mask.
"""
from draw import canvas

MASK = [[1, 1, 1, 0],  # the Example
        [1, 1, 1, 1],
        [0, 1, 1, 1]]
Y, X = 1, 1  # the pixel whose rows compete


def _nearest(row, x):
    """The column of the background pixel of `row` nearest to column x, None if the row has none."""
    return min((c for c, v in enumerate(row) if not v), key=lambda c: abs(c - x), default=None)


def rows_compete(p):
    """The mask with the way from (Y, X) to the nearest background pixel of each row, G, and the sum of each row."""
    cell, top, left, gap = 46, 30, 26, 48
    h, w = len(MASK), len(MASK[0])
    wide = w * cell
    second = left + wide + gap  # the left edge of G
    third = second + wide + gap  # and of the sums
    f = canvas(third + 156, top + h * cell + 34)

    def middle(y, x, start=left):
        return start + (x + 0.5) * cell, top + (y + 0.5) * cell

    def square(y, x, start=left, inset=0, **look):
        a, b = start + x * cell + inset, top + y * cell + inset
        c, d = a + cell - 2 * inset, b + cell - 2 * inset
        f.polygon([(a, b), (c, b), (c, d), (a, d)], **look)

    columns = [str(x) for x in range(w)]
    background = {(y, x): "ink" for y in range(h) for x in range(w) if not MASK[y][x]}
    f.matrix([[""] * w for _ in MASK], at=(left, top), cell=cell, brackets=False, heads=columns,
             names=[str(y) for y in range(h)], fills=background, shade=0.42)
    square(Y, X, inset=2, color="purple", opacity=0, width=2.4)

    near = [[_nearest(row, x) for x in range(w)] for row in MASK]
    g = [["\\infty" if c is None else abs(c - x) for x, c in enumerate(r)] for r in near]
    f.matrix(g, at=(second, top), cell=cell, brackets=False, heads=columns, cols={X: "blue"},
             colors={(y, X): "blue" for y in range(h)})

    sums = [None if near[y][X] is None else (Y - y) ** 2 + g[y][X] ** 2 for y in range(h)]
    best = min(s for s in sums if s is not None)
    for y in range(h):
        if near[y][X] is not None:  # the way: first to the row, then along it
            f.arrow(middle(Y, X), middle(y, X), "orange", width=2.4)
            f.arrow(middle(y, X), middle(y, near[y][X]), "blue", width=2.4)
        line = middle(y, 0)[1]
        total = "\\infty" if sums[y] is None else str(sums[y])
        if sums[y] == best:
            f.polygon([(third, line - 17), (third + 142, line - 17), (third + 142, line + 17), (third, line + 17)],
                      "green", opacity=0.14, width=1.6)
        for x, text, color in ((24, f"{abs(Y - y)}^2", "orange"), (48, "+", "ink"),
                               (74, "\\infty" if sums[y] is None else f"{g[y][X]}^2", "blue"), (98, "=", "ink"),
                               (122, total, "green" if sums[y] == best else "ink")):
            f.label((third + x, line), text, color)
    f.point(middle(Y, X), color="purple", r=4)

    under = top + h * cell + 20
    f.label((left + wide / 2, under), "mask", upright=True)
    f.label((second + wide / 2, under), "G[y', x]")
    f.label((third + 71, under), f"({Y} - y')^2 + G[y', {X}]^2")
    return f
