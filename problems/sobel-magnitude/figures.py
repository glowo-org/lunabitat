"""Figures of sobel-magnitude (D-020). The problem has no variants: every function gets p = None.

Images are lists of rows, row 0 at the top, as in the problem. One look for one role on every figure:
greys are brightness; what a kernel holds or answers is orange when positive, blue when negative,
white at 0; a purple box is where the kernel lies, or the pixel it answers for.
"""
import math

from draw import Plane, image, row

GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
GY = [list(line) for line in zip(*GX)]

# A slanted edge, dark at the top left. At its middle pixel the two answers are 16 and 12, the length 20.
SLANT = [[1, 1, 1, 1, 2],
         [1, 1, 1, 2, 5],
         [1, 1, 3, 6, 8],
         [1, 2, 4, 7, 9],
         [2, 5, 7, 8, 9]]
MIDDLE = (2, 2)

# A bright square on black: one side of each kind, and room for a window on two of them.
SQUARE = [[1 if 2 <= y <= 5 and 2 <= x <= 5 else 0 for x in range(8)] for y in range(8)]
ON_LEFT, ON_TOP = (3, 1), (1, 4)  # the pixels (row, column) the two windows are centred on

SMALL = [[7, 2, 5], [1, 8, 3], [4, 6, 9]]  # all different, so that every copy shows where it comes from

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"over": "the kernel over one pixel", "kernel": "the kernel $G_x$",
           "products": "products, sum {n}",
           "image": "image", "gx": "$g_x$: right minus left", "gy": "$g_y$: below minus above",
           "triangle": "one pixel: $g_x$, $g_y$ and their length",
           "magnitude": "the length at every pixel of the square image",
           "padded": "the image with its padding"},
    "vi": {"over": "chỗ đặt kernel", "kernel": "kernel $G_x$",
           "products": "các tích, tổng {n}",
           "image": "ảnh", "gx": "$g_x$: phải trừ trái", "gy": "$g_y$: dưới trừ trên",
           "triangle": "một điểm ảnh: $g_x$, $g_y$ và độ dài",
           "magnitude": "độ dài tại mọi điểm ảnh của ảnh hình vuông",
           "padded": "ảnh cùng phần đệm"},
}


def _pad(img):
    """One ring around the image, each cell a copy of the nearest border pixel."""
    h, w = len(img), len(img[0])
    return [[img[min(max(y, 0), h - 1)][min(max(x, 0), w - 1)] for x in range(-1, w + 1)] for y in range(-1, h + 1)]


def _products(img, kernel, y, x):
    """The nine products of the kernel laid over pixel (y, x)."""
    p = _pad(img)
    return [[kernel[i][j] * p[y + i][x + j] for j in range(3)] for i in range(3)]


def _answer(img, kernel):
    return [[sum(map(sum, _products(img, kernel, y, x))) for x in range(len(img[0]))] for y in range(len(img))]


def _window(y, x, r=1):
    return (y - r, x - r), (y + r, x + r)


def one_pixel(p, lang="en"):
    """G_x at the middle pixel of SLANT: the window, the kernel, the nine products and their sum."""
    words = WORDS[lang]
    products = _products(SLANT, GX, *MIDDLE)
    largest = max(abs(v) for line in products for v in line)
    return row(image(SLANT, cell=36, full=9, windows=[_window(*MIDDLE)]),
               image(GX, cell=46, signed=True, full=2),
               image(products, cell=46, signed=True, full=largest),
               between=["", "→"], gap=40,
               captions=[words["over"], words["kernel"], words["products"].format(n=sum(map(sum, products)))])


def two_kernels(p, lang="en"):
    """A bright square and what each kernel answers on it. Two windows, on a vertical side and on a
    horizontal one, and in each answer the two pixels they belong to."""
    words = WORDS[lang]
    pixels = [_window(*ON_LEFT, r=0), _window(*ON_TOP, r=0)]
    return row(image(SQUARE, cell=27, windows=[_window(*ON_LEFT), _window(*ON_TOP)]),
               image(_answer(SQUARE, GX), cell=27, signed=True, full=4, windows=pixels),
               image(_answer(SQUARE, GY), cell=27, signed=True, full=4, windows=pixels),
               gap=22, captions=[words["image"], words["gx"], words["gy"]])


def one_length(p, lang="en"):
    """Left: the two answers at the middle pixel of SLANT as the legs of a right triangle. Right: the
    length at every pixel of SQUARE, as an image."""
    words = WORDS[lang]
    gx, gy = (_answer(SLANT, k)[MIDDLE[0]][MIDDLE[1]] for k in (GX, GY))
    length = math.hypot(gx, gy)
    f = Plane(x=(-1, gx + 6), y=(-3, gy + 1), y_down=True, scale=13, pad=6)
    f.arrow((0, 0), (gx, 0), "ink")
    f.arrow((gx, 0), (gx, gy), "ink")
    f.arrow((0, 0), (gx, gy), "green", width=2.8)
    f.right_angle((gx, 0), (0, 0), (gx, gy))
    f.label((gx / 2, 0), f"g_x = {gx}", offset=(0, -15))
    f.label((gx, gy / 2), f"g_y = {gy}", offset=(10, 0), anchor="start")
    f.label((gx / 2, gy / 2), f"{length:g}", "green", offset=(-10, 13), anchor="end")
    size = [[math.hypot(a, b) for a, b in zip(*lines)] for lines in zip(_answer(SQUARE, GX), _answer(SQUARE, GY))]
    return row(f, image(size, cell=25, full=max(map(max, size)), numbers=False), gap=56,
               captions=[words["triangle"], words["magnitude"]])


def replicate(p, lang="en"):
    """A 3 x 3 image, and the ring of copies around it, with the kernel's place for the corner pixel."""
    words = WORDS[lang]
    return row(image(SMALL, cell=38, full=9, windows=[_window(0, 0, r=0)]),
               image(_pad(SMALL), cell=38, full=9, pad=1, windows=[((0, 0), (2, 2))]),
               between="→", gap=56, captions=[words["image"], words["padded"]])
