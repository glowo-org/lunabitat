"""The figure of harris-response (D-020, D-022). The problem has no variants: the function gets p = None.

White pixels are 1, gray ones 0. Purple is the 3 x 3 window whose gradients are summed; an arrow is the
gradient of its pixel, a dot a gradient of 0. Every number comes from the formulas of the page.
"""
from draw import canvas

GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
K = 0.05

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"flat": "flat", "edge": "edge", "corner": "corner"},
    "vi": {"flat": "vùng phẳng", "edge": "cạnh", "corner": "góc"},
}


def _gradient(bright, x, y):
    """(I_x, I_y) at the pixel (x, y): the Sobel kernel GX and its transpose."""
    near = [(i, j) for i in range(3) for j in range(3)]
    return (sum(GX[i][j] * bright(x + j - 1, y + i - 1) for i, j in near),
            sum(GX[j][i] * bright(x + j - 1, y + i - 1) for i, j in near))


def _number(v):
    return f"{v:.1f}".removesuffix(".0")


def _window(f, left, bright, word):
    """5 x 5 pixels around (0, 0) with the window of the centre pixel and its nine gradients; under
    them the three sums, and R as determinant minus penalty."""
    cell, top, step = 40, 4, 8  # step: pixels of the drawing per unit of gradient
    near = range(-2, 3)

    def spot(x, y):
        """The drawing's point for the pixel position (x, y), the centre pixel being (0, 0)."""
        return left + (x + 2.5) * cell, top + (y + 2.5) * cell

    def square(x0, y0, x1, y1, **look):
        f.polygon([spot(x0 - 0.5, y0 - 0.5), spot(x1 + 0.5, y0 - 0.5), spot(x1 + 0.5, y1 + 0.5), spot(x0 - 0.5, y1 + 0.5)], **look)

    for y in near:
        for x in near:
            square(x, y, x, y, color="#ffffff" if bright(x, y) else "#b6bcc6", opacity=1, stroke=False)
            square(x, y, x, y, color="gray", opacity=0, width=0.5)
    square(-1, -1, 1, 1, color="purple", opacity=0.08, width=2.4)

    sxx = syy = sxy = 0
    for y in (-1, 0, 1):
        for x in (-1, 0, 1):
            gx, gy = _gradient(bright, x, y)
            sxx, syy, sxy = sxx + gx * gx, syy + gy * gy, sxy + gx * gy
            cx, cy = spot(x, y)
            if gx or gy:
                f.arrow((cx - gx * step / 2, cy - gy * step / 2), (cx + gx * step / 2, cy + gy * step / 2), "ink", width=2)
            else:
                f.point((cx, cy), color="ink", r=2)

    determinant, penalty = sxx * syy - sxy**2, K * (sxx + syy) ** 2
    middle, under = spot(0, 0)[0], top + 5 * cell
    f.label((middle, under + 18), word, upright=True)
    f.label((middle, under + 44), f"S_{{xx}} = {sxx},\\; S_{{yy}} = {syy},\\; S_{{xy}} = {sxy}")
    response = determinant - penalty
    f.label((middle, under + 70), f"R = {_number(determinant)} − {_number(penalty)} = {_number(response).replace('-', '−')}",
            "green" if response > 0 else "ink")


def flat_edge_corner(p, lang="en"):
    """A flat window, a slanted edge and the corner of the Example: gradients, sums and R."""
    f, w = canvas(692, 284), WORDS[lang]
    _window(f, 6, lambda x, y: 1, w["flat"])
    _window(f, 246, lambda x, y: int(x + y >= 0), w["edge"])
    _window(f, 486, lambda x, y: int(x >= 0 and y >= 0), w["corner"])
    return f
