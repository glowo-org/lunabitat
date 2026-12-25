"""The figure of conv-backward (D-020, D-022). The problem has no variants: the function gets p = None.

The numbers are those of the first Example: s = 1, p = 0, one image, one channel, one filter.
"""
from draw import canvas

X = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
W = [[1, 2], [0, -1]]
DY = [[1, 2], [3, 4]]
PIXEL = (1, 1)  # the 5, which lies in all four windows


def _signed(v):
    return str(v).replace("-", "−")


def _box(f, x, y, w, h, color, **look):
    f.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color, **look)


def shares(p):
    """The image once per window (purple), the weight of every pixel in it; under each, what the window
    sends back to the middle pixel (orange), and at the end the sum of the four."""
    cell, gap, edge, top = 44, 30, 4, 26
    side = 3 * cell
    f = canvas(2 * edge + 4 * side + 3 * gap + 44, top + side + 58)
    products, sums = top + side + 20, top + side + 44
    total = 0
    for n, (i, j) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
        left = edge + n * (side + gap)
        middle = left + side / 2
        f.note((middle, top - 14), f"dy[0, 0, {i}, {j}] = {DY[i][j]}", "orange")
        for r in range(3):
            for c in range(3):
                x, y = left + c * cell, top + r * cell
                _box(f, x, y, cell, cell, "light", opacity=0, width=1)
                if (r, c) == PIXEL:
                    _box(f, x, y, cell, cell, "blue", opacity=0.2, stroke=False)
                u, v = r - i, c - j
                if 0 <= u < 2 and 0 <= v < 2:
                    f.label((x + cell / 2, y + 15), str(X[r][c]), upright=True)
                    f.note((x + cell / 2, y + 32), f"× {_signed(W[u][v])}", "ink")
                else:
                    f.label((x + cell / 2, y + cell / 2), str(X[r][c]), "#9ca3af", upright=True)
        _box(f, left + j * cell, top + i * cell, 2 * cell, 2 * cell, "purple", opacity=0, width=2.4)
        weight = W[PIXEL[0] - i][PIXEL[1] - j]
        share = DY[i][j] * weight
        total += share
        f.note((middle, products), f"{DY[i][j]} · {f'({_signed(weight)})' if weight < 0 else weight}", "ink")
        f.label((middle, sums), _signed(share), "orange", upright=True)
        if n:
            f.label((left - gap / 2, sums), "+", upright=True)
    f.label((edge + 4 * side + 3 * gap + 8, sums), f"= {total}", anchor="start", upright=True)
    return f
