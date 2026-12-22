"""Figure of bilinear-resize (D-020, D-022). The problem has no variants: the function gets p = None.

`four_weights` resizes a 3 x 4 image to 5 x 5 and follows one output pixel, OUT, back into the input.
Green is that pixel, the point it comes from, and the distances f_x and f_y. Each of the four input
pixels around the point has a colour of its own, and its weight is the area of that colour: the
rectangle on the opposite side of the point. The same colours as in warp-affine.
"""
import math

from draw import canvas

IN, SIZE = (3, 4), (5, 5)  # (H, W) of the input, (out_h, out_w)
OUT = (1, 3)               # [i, j] of the output pixel; no position is clipped here

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"input": "input", "output": "output"},
    "vi": {"input": "ảnh vào", "output": "ảnh ra"},
}


def _source(k, n_in, n_out):
    return (k + 0.5) * n_in / n_out - 0.5


def _grid(f, x, y, rows, cols, cell):
    """The borders of rows x cols pixels, the top left corner at (x, y)."""
    for k in range(cols + 1):
        f.segment((x + k * cell, y), (x + k * cell, y + rows * cell), "light", width=1.2)
    for k in range(rows + 1):
        f.segment((x, y + k * cell), (x + cols * cell, y + k * cell), "light", width=1.2)


def four_weights(p, lang="en"):
    """Left: the output with the pixel OUT. Right: the input, the point OUT comes from, and the square
    between the four centres around it, cut by the point into the four weights."""
    words = WORDS[lang]
    (H, W), (out_h, out_w), (i, j) = IN, SIZE, OUT
    y, x = _source(i, H, out_h), _source(j, W, out_w)
    y0, x0 = math.floor(y), math.floor(x)
    fy, fx = y - y0, x - x0
    cell, small = 104, 32
    left, top = 324, 48  # the input's corner
    f = canvas(left + W * cell + 6, top + H * cell + 6)

    def at(row, col):
        """The point at (row, col) of the input, pixel centres at whole numbers."""
        return left + (col + 0.5) * cell, top + (row + 0.5) * cell

    # the output, placed so that row i is level with the point
    ox, oy = 28, at(y, x)[1] - (i + 0.5) * small
    f.polygon([(ox + (j + a) * small, oy + (i + b) * small) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))],
              "green", opacity=0.3)
    _grid(f, ox, oy, out_h, out_w, small)
    for k in range(out_w):
        f.label((ox + (k + 0.5) * small, oy - 13), str(k), "green" if k == j else "gray")
    for k in range(out_h):
        f.label((ox - 13, oy + (k + 0.5) * small), str(k), "green" if k == i else "gray")
    f.note((ox + out_w * small / 2, oy + out_h * small + 18), f"{words['output']}, {out_h} × {out_w}", "ink")

    # the way back
    a, b = ox + out_w * small + 10, left - 58
    f.arrow((a, at(y, x)[1]), (b, at(y, x)[1]), "green")
    f.label(((a + b) / 2, at(y, x)[1]), f"y = {y:.1f}", "green", offset=(-2, -15))
    f.label(((a + b) / 2, at(y, x)[1]), f"x = {x:.1f}", "green", offset=(-2, 17))

    # the input and its pixel centres
    _grid(f, left, top, H, W, cell)
    f.note((left + W * cell / 2, 12), f"{words['input']}, {H} × {W}", "ink")
    for k in range(W):
        name = {x0: f"x_0 = {k}", x0 + 1: f"x_1 = {k}"}.get(k, str(k))
        f.label((at(0, k)[0], top - 13), name, "ink" if k in (x0, x0 + 1) else "gray")
    for k in range(H):
        name = {y0: f"y_0 = {k}", y0 + 1: f"y_1 = {k}"}.get(k, str(k))
        f.label((left - 8, at(k, 0)[1]), name, "ink" if k in (y0, y0 + 1) else "gray", anchor="end")
    for r in range(H):
        for c in range(W):
            if r not in (y0, y0 + 1) or c not in (x0, x0 + 1):
                f.point(at(r, c), color="gray", r=3)

    # the four pixels, each with the rectangle on the opposite side of the point
    for r, c, colour in ((0, 0, "blue"), (0, 1, "orange"), (1, 0, "teal"), (1, 1, "purple")):
        ra, rb = (y0, y) if r else (y, y0 + 1)
        ca, cb = (x0, x) if c else (x, x0 + 1)
        f.polygon([at(ra, ca), at(ra, cb), at(rb, cb), at(rb, ca)], colour, opacity=0.24, stroke=False)
        f.note(at((ra + rb) / 2, (ca + cb) / 2), f"{(rb - ra) * (cb - ca):.2f}", colour)
        f.point(at(y0 + r, x0 + c), color=colour, r=6)
    f.segment(at(y, x0), at(y, x0 + 1), "gray", width=1, dashed=True)
    f.segment(at(y0, x), at(y0 + 1, x), "gray", width=1, dashed=True)
    f.segment(at(y0, x0), at(y0, x), "green", width=2.6)
    f.segment(at(y0, x0), at(y, x0), "green", width=2.6)
    f.label(at(y0, x0 + fx / 2), f"f_x = {fx:.1f}", "green", offset=(6, -21))
    f.label(at(y0 + fy / 2, x0), f"f_y = {fy:.1f}", "green", offset=(-9, 2), anchor="end")
    f.point(at(y, x), color="green", r=5)
    return f
