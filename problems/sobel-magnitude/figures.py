"""The figure of sobel-magnitude (D-020, D-022). The problem has no variants: the function gets p = None.

Blue is g_x, the sum of the kernel G_x, orange is g_y, green is the gradient they make together, purple is
the 3 x 3 window around the centre pixel. Black pixels are 0, white pixels are 1.
"""
import math

from draw import bitmap, row

GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
GY = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"magnitude": "magnitude"},
    "vi": {"magnitude": "độ lớn"},
}


def _answer(window, kernel):
    """The sum of the nine products of a 3 x 3 window and a kernel."""
    return sum(v * k for vs, ks in zip(window, kernel) for v, k in zip(vs, ks))


def _edge(bright):
    """5 x 5 pixels around (0, 0), bright where `bright(x, y)`, with the window of the centre pixel and
    the arrow (g_x, g_y) from it. Returns the drawing, g_x and g_y."""
    cell, near = 40, range(-2, 3)  # wide enough for the caption under it to stay on one line
    mask = [[int(bright(x, y)) for x in near] for y in near]
    window = [r[1:4] for r in mask[1:4]]
    gx, gy = _answer(window, GX), _answer(window, GY)
    f = bitmap(mask, cell=cell, outline=((1, 1), (3, 3)))
    step = 0.45  # cells per unit of gradient

    def spot(x, y):
        """The drawing's point for the pixel position (x, y), the centre pixel being (0, 0)."""
        return 4 + (x + 2.5) * cell, 4 + (y + 2.5) * cell

    def halo(a, b, colour):
        """An arrow with a white edge, so that it shows on dark pixels as well as on bright ones."""
        f.arrow(a, b, "#ffffff", width=6)
        f.arrow(a, b, colour, width=2.8)

    start, tip = spot(0, 0), spot(gx * step, gy * step)
    across, down = spot(gx * step, 0), spot(0, gy * step)
    if gx:
        halo(start, across, "blue")
    if gy:
        halo(start, down, "orange")
    if gx and gy:
        f.segment(across, tip, "gray", width=1.2, dashed=True)
        f.segment(down, tip, "gray", width=1.2, dashed=True)
        halo(start, tip, "green")
    f.point(start, color="purple", r=3.4)
    return f, gx, gy


def which_kernel_answers(p, lang="en"):
    """A vertical edge, a horizontal edge and a slanted one: g_x, g_y and the magnitude at the centre pixel."""
    panels = [_edge(lambda x, y: x >= 1), _edge(lambda x, y: y >= 1), _edge(lambda x, y: x + y >= 1)]
    word = WORDS[lang]["magnitude"]
    return row(*[f for f, _, _ in panels], gap=28,
               captions=[f"$g_x = {gx}$, $g_y = {gy}$, {word} {math.hypot(gx, gy):.2g}" for _, gx, gy in panels])
