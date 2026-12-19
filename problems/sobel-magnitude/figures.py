"""Figures of sobel-magnitude (D-020). The problem has no variants: every function gets p = None.

One colour for one role on every figure: blue is the kernel G_x and its sum g_x, orange is G_y and g_y,
green is the gradient they make together, purple is the 3 x 3 window around a pixel. The pixels of an
image are drawn in greys.
"""
from draw import bitmap, canvas, grey, row

GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
GY = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]

# the image of `kernel_on_window`: dark on the left, bright on the right, a little brighter downwards;
# at its centre pixel g_x = 24 and g_y = 10, so the magnitude is the whole number 26
IMAGE = [[1, 1, 2, 6, 8],
         [1, 1, 2, 7, 8],
         [1, 2, 4, 8, 9],
         [2, 3, 5, 9, 9],
         [2, 4, 6, 9, 9]]
# the image of `copied_border`: every border value differs from its neighbours, so a copy is easy to trace
SMALL = [[7, 3, 8, 5],
         [2, 6, 4, 9],
         [5, 1, 7, 3]]

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"image": "image", "products": "products", "sum": "sum"},
    "vi": {"image": "ảnh", "products": "các tích", "sum": "tổng"},
}


def _window_sum(window, kernel):
    """The nine products of a 3 x 3 window and a kernel, and their sum."""
    products = [[v * k for v, k in zip(vs, ks)] for vs, ks in zip(window, kernel)]
    return products, sum(map(sum, products))


# ---- one pixel: window, kernel, products, sum

def kernel_on_window(p, lang="en"):
    """The window around the centre pixel of IMAGE, multiplied cell by cell with each kernel."""
    words = WORDS[lang]
    window = [r[1:4] for r in IMAGE[1:4]]
    cell, small = 38, 34
    f = canvas(612, 284)
    top = (284 - 5 * cell) / 2 + 8
    f.note((8 + 2.5 * cell, top - 16), words["image"])
    f.matrix(IMAGE, at=(8, top), cell=cell, brackets=False, shade=1, outline=((1, 1), (3, 3)),
             fills={(i, j): grey(v, 9, dark=130) for i, r in enumerate(IMAGE) for j, v in enumerate(r)})
    size = 3 * small
    for kernel, name, total, colour, y in ((GX, "G_x", "g_x", "blue", 28), (GY, "G_y", "g_y", "orange", 172)):
        products, s = _window_sum(window, kernel)
        mid = y + size / 2
        zeros = [(i, j) for i in range(3) for j in range(3) if kernel[i][j] == 0]
        f.label((224, mid), "\\times", "gray")
        f.label((250 + size / 2, y - 15), name, colour)
        f.matrix(kernel, at=(250, y), cell=small, dim=zeros, brackets=False,
                 fills={(i, j): colour for i in range(3) for j in range(3) if kernel[i][j]})
        f.label((377, mid), "=", "gray")
        f.note((402 + size / 2, y - 15), words["products"])
        f.matrix(products, at=(402, y), cell=small, dim=zeros, brackets=False)
        f.note((520, mid - 11), words["sum"], anchor="start")
        f.label((520, mid + 8), f"{total} = {s}", colour, anchor="start")
    return f


# ---- which kernel answers to which edge

def _edge(bright):
    """5 x 5 pixels around (0, 0), bright where `bright(x, y)`, with the window of the centre pixel and
    the arrow (g_x, g_y) from it. Returns the drawing, g_x and g_y."""
    cell, near = 34, range(-2, 3)
    mask = [[int(bright(x, y)) for x in near] for y in near]
    window = [r[1:4] for r in mask[1:4]]
    gx, gy = _window_sum(window, GX)[1], _window_sum(window, GY)[1]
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


def which_kernel_answers(p):
    """A vertical edge, a horizontal edge and a slanted one, with g_x and g_y at the centre pixel."""
    panels = [_edge(lambda x, y: x >= 1), _edge(lambda x, y: y >= 1), _edge(lambda x, y: x + y >= 1)]
    return row(*[f for f, _, _ in panels], gap=36,
               captions=[f"$g_x = {gx}$, $g_y = {gy}$" for _, gx, gy in panels])


# ---- the border, copied outwards

def copied_border(p):
    """SMALL with a ring of copies around it, and the window of pixel (0, 0), which needs five of them."""
    h, w, cell = len(SMALL), len(SMALL[0]), 46

    def source(i, j):
        """The cell of the padded grid that the cell (i, j) copies: itself inside the image."""
        return min(max(i, 1), h), min(max(j, 1), w)

    def centre(i, j):
        return 8 + (j + 0.5) * cell, 8 + (i + 0.5) * cell

    cells = [(i, j) for i in range(h + 2) for j in range(w + 2)]
    ring = [c for c in cells if source(*c) != c]
    padded = [[SMALL[source(i, j)[0] - 1][source(i, j)[1] - 1] for j in range(w + 2)] for i in range(h + 2)]
    f = canvas((w + 2) * cell + 16, (h + 2) * cell + 16)
    f.matrix(padded, at=(8, 8), cell=cell, brackets=False, shade=1, dim=ring,
             fills={(i + 1, j + 1): grey(v, 9, dark=150) for i, r in enumerate(SMALL) for j, v in enumerate(r)})
    for c in ring:  # from the border pixel towards its copy
        (xa, ya), (xb, yb) = centre(*source(*c)), centre(*c)
        dx, dy = xb - xa, yb - ya
        f.arrow((xa + 0.3 * dx, ya + 0.3 * dy), (xa + 0.72 * dx, ya + 0.72 * dy), "gray", width=1.3)
    f.polygon([(8 + a * cell, 8 + b * cell) for a, b in ((1, 1), (w + 1, 1), (w + 1, h + 1), (1, h + 1))],
              "ink", opacity=0, width=1.8)
    f.polygon([(8 + a * cell, 8 + b * cell) for a, b in ((0, 0), (3, 0), (3, 3), (0, 3))],
              "purple", opacity=0, width=2.2, dashed=True)
    return f
