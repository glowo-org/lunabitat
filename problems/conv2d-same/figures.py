"""The figure of conv2d-same (D-020, D-022). The problem has no variants: the function gets p = None.

One output pixel at the left border: purple is the window under the kernel, blue the kernel, green the
output pixel; gray are the positions outside the image, which count as 0. No weight is 0, so every 0
among the products comes from outside, and a flipped kernel would give another sum.
"""
from draw import canvas

IMAGE = [[3, 1, 4, 2],
         [2, 5, 1, 3],
         [1, 4, 2, 0],
         [0, 2, 3, 1]]
KERNEL = [[1, 2, 1],
          [3, 1, -1],
          [2, -1, 1]]
AT = (1, 0)  # the output pixel that is followed: at the border, and y differs from x

CELL, GAP, TOP = 34, 32, 30  # a cell; between two grids; the image's first row

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"image": "image", "kernel": "kernel", "products": "products", "output": "output", "sum": "sum"},
    "vi": {"image": "ảnh", "kernel": "kernel", "products": "các tích", "output": "ảnh ra", "sum": "tổng"},
}


def _pixel(y, x):
    """The image's value, 0 outside."""
    return IMAGE[y][x] if 0 <= y < len(IMAGE) and 0 <= x < len(IMAGE[0]) else 0


def _products(y, x):
    """The nine products for the output pixel (y, x), kernel not flipped."""
    return [[KERNEL[i][j] * _pixel(y + i - 1, x + j - 1) for j in range(3)] for i in range(3)]


def one_pixel(p, lang="en"):
    """The window at the border, times the kernel, the nine products, and their sum in the output."""
    words, size, near = WORDS[lang], len(IMAGE), range(3)
    out = [[sum(map(sum, _products(y, x))) for x in range(size)] for y in range(size)]
    y, x = AT
    left = 6 + CELL                          # the image; the column outside it stands before
    kernel = left + size * CELL + GAP
    products = kernel + 3 * CELL + GAP
    output = products + 3 * CELL + GAP + 18  # room for the word over the arrow
    upper, mid = TOP + (y - 1) * CELL, TOP + (y + 0.5) * CELL
    f = canvas(output + size * CELL + 6, TOP + size * CELL + 6)
    outside = [(i, 0) for i in near]

    f.matrix([[0]] * 3, at=(left - CELL, upper), cell=CELL, brackets=False, fills=dict.fromkeys(outside, "gray"),
             dim=outside)
    f.matrix(IMAGE, at=(left, TOP), cell=CELL, brackets=False, outline=((y - 1, x - 1), (y + 1, x + 1)))
    f.matrix(KERNEL, at=(kernel, upper), cell=CELL, brackets=False, fills={(i, j): "blue" for i in near for j in near})
    f.matrix(_products(y, x), at=(products, upper), cell=CELL, brackets=False, fills=dict.fromkeys(outside, "gray"),
             dim=outside)
    f.matrix(out, at=(output, TOP), cell=CELL, brackets=False, fills={AT: "green"}, strong=[AT],
             dim=[(i, j) for i in range(size) for j in range(size) if (i, j) != AT])

    f.label((kernel - GAP / 2, mid), "\\times", "gray")
    f.label((products - GAP / 2, mid), "=", "gray")
    f.arrow((products + 3 * CELL + 7, mid), (output - 7, mid), "gray", width=1.6)
    f.note(((products + 3 * CELL + output) / 2, mid - 13), words["sum"])
    for at, cols, word in ((left, size, "image"), (kernel, 3, "kernel"), (products, 3, "products"), (output, size, "output")):
        f.note((at + cols * CELL / 2, TOP - 15), words[word], "ink")
    return f
