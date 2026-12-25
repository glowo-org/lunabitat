"""The figure of gaussian-kernel (D-020, D-022). The problem has no variants: the function gets p = None.

`two_widths` shows a 5 by 5 kernel for two sigmas, on one scale of grey and one of height. A cell is
lighter the larger its weight. The middle row is outlined in blue, and drawn below, column under
column, as bars with the bell they are read from. No words are drawn, so both languages share it.
"""
from math import exp

from draw import canvas, grey, row

SIZE, SIGMAS = 5, (1, 2)
CELL, LEFT, TOP, TALL = 50, 14, 34, 92  # a cell; the corner of the grid; the height of the largest weight


def _weight(dy, dx, sigma):
    return exp(-(dy * dy + dx * dx) / (2 * sigma * sigma))


def _kernel(sigma):
    r = SIZE // 2
    g = [[_weight(i - r, j - r, sigma) for j in range(SIZE)] for i in range(SIZE)]
    total = sum(map(sum, g))
    return [[v / total for v in line] for line in g]


def _panel(sigma, largest):
    """The kernel of one sigma, and its middle row as bars under the bell."""
    kernel, r, wide = _kernel(sigma), SIZE // 2, SIZE * CELL
    base = TOP + wide + 22 + TALL
    f = canvas(LEFT + wide + 14, base + 10)
    f.label((LEFT + wide / 2, 16), f"\\sigma = {sigma}")
    f.matrix([[f"{v:.3f}" for v in line] for line in kernel], at=(LEFT, TOP), cell=CELL, brackets=False, shade=1,
             fills={(i, j): grey(v, largest, dark=175) for i, line in enumerate(kernel) for j, v in enumerate(line)},
             outline=((r, 0), (r, SIZE - 1), "blue"))
    height = lambda dx: TALL * kernel[r][r] * _weight(0, dx, sigma) / largest
    for j in range(SIZE):
        x, top = LEFT + (j + 0.5) * CELL, base - height(j - r)
        f.polygon([(x - 13, base), (x + 13, base), (x + 13, top), (x - 13, top)], "gray", opacity=0.3, width=1)
    f.segment((LEFT, base), (LEFT + wide, base), "gray", width=1.2)
    bell = [(LEFT + wide * k / 60, base - height(SIZE * k / 60 - SIZE / 2)) for k in range(61)]
    for a, b in zip(bell, bell[1:]):
        f.segment(a, b, "blue", width=2)
    return f


def two_widths(p):
    largest = max(max(map(max, _kernel(s))) for s in SIGMAS)
    return row(*(_panel(s, largest) for s in SIGMAS), gap=36)
