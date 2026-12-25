"""The figure of canny-edges (D-020, D-022). The problem has no variants: the function gets p = None.

Blue is a pixel with M >= high, orange one with low <= M < high, a red cross a weak pixel that hysteresis
drops. Every number comes from the steps of the page, on the image of its Example.
"""
import math

from draw import canvas, row

IMAGE = [[200 if x >= 4 else 10 if y >= 2 else 0 for x in range(7)] + [210, 210] for y in range(5)]
LOW, HIGH = 30, 150
GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
H, W = len(IMAGE), len(IMAGE[0])
PIXELS = [(y, x) for y in range(H) for x in range(W)]  # in raster order

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"m": "1. $M$, rounded", "thin": "2. after thinning", "keep": "3. after hysteresis"},
    "vi": {"m": "1. $M$, đã làm tròn", "thin": "2. sau khi làm mảnh", "keep": "3. sau hysteresis"},
}


def _gradient(y, x):
    """(g_x, g_y) at a pixel: the Sobel kernel GX and its transpose, replicate padding."""
    near = [(i, j, IMAGE[min(max(y + i - 1, 0), H - 1)][min(max(x + j - 1, 0), W - 1)]) for i in range(3) for j in range(3)]
    return sum(GX[i][j] * v for i, j, v in near), sum(GX[j][i] * v for i, j, v in near)


def _steps():
    """{pixel: M^2} of every pixel, the pixels that survive thinning, and those of the edge map."""
    grad = {at: _gradient(*at) for at in PIXELS}
    m2 = {at: gx * gx + gy * gy for at, (gx, gy) in grad.items()}
    thin = set()
    for (y, x), (gx, gy) in grad.items():
        sector = round(math.degrees(math.atan2(gy, gx)) % 180 / 45) % 4
        dy, dx = [(0, 1), (1, 1), (1, 0), (1, -1)][sector]  # the second neighbour; the first is opposite
        if m2[y, x] > m2.get((y - dy, x - dx), 0) and m2[y, x] >= m2.get((y + dy, x + dx), 0):
            thin.add((y, x))
    thin = {at for at in thin if m2[at] >= LOW**2}
    edge = {at for at in thin if m2[at] >= HIGH**2}
    todo = list(edge)
    while todo:
        y, x = todo.pop()
        new = {(y + i, x + j) for i in (-1, 0, 1) for j in (-1, 0, 1)} & thin - edge
        edge |= new
        todo += new
    return m2, thin, edge


def _panel(m2, shown, crossed=()):
    """The image's pixels, those of `shown` with their M and the colour of their threshold."""
    cell, side = 24, 2
    f = canvas(W * cell + 2 * side, H * cell + 2 * side)
    colour = {at: "blue" if m2[at] >= HIGH**2 else "orange" for at in shown if m2[at] >= LOW**2}
    f.matrix([[""] * W for _ in range(H)], at=(side, side), cell=cell, brackets=False, shade=0.3, fills=colour)
    f.polygon([(side, side), (side + W * cell, side), (side + W * cell, side + H * cell), (side, side + H * cell)],
              "gray", opacity=0, width=1)
    for y, x in shown:
        middle = side + (x + 0.5) * cell, side + (y + 0.5) * cell
        f.note(middle, f"{math.sqrt(m2[y, x]):.0f}", "ink" if (y, x) in colour else "gray")
    for y, x in crossed:
        cx, cy, r = side + (x + 0.5) * cell, side + (y + 0.5) * cell, 6
        f.segment((cx - r, cy - r), (cx + r, cy + r), "red", width=2)
        f.segment((cx - r, cy + r), (cx + r, cy - r), "red", width=2)
    return f


def three_steps(p, lang="en"):
    """The Example's magnitudes, what thinning leaves of them, and what hysteresis keeps."""
    w = WORDS[lang]
    m2, thin, edge = _steps()
    return row(_panel(m2, PIXELS), _panel(m2, sorted(thin)), _panel(m2, sorted(edge), sorted(thin - edge)),
               captions=[w["m"], w["thin"], w["keep"]], between="→", gap=30)
