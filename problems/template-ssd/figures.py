"""Figures of template-ssd (D-020). The problem has no variants: every function gets p = None.

One small example runs through the page: a 5 x 7 image and a 2 x 3 template, with whole numbers from
0 to 5 that are easy to square by hand. One colour for one role on every figure: blue is the template,
and in `where_it_fits` also the pixels where its top left pixel may stand; orange is a place where it
fits badly, green the place where it fits best, red a place that is not allowed.
The greys are the brightness of the pixels.
"""
from draw import canvas, grey, matrix, row

IMAGE = [[1, 0, 2, 4, 3, 1, 0],
         [0, 1, 3, 2, 0, 1, 1],
         [2, 1, 0, 1, 5, 0, 2],
         [1, 3, 1, 4, 3, 5, 1],
         [0, 2, 4, 1, 0, 2, 0]]
TEMPLATE = [[1, 5, 1],
            [4, 3, 4]]
FULL = 5  # the brightest value, drawn white
BAD, BEST = (0, 1), (2, 3)  # two places of the template, (y, x) of its top left pixel
H, W, TH, TW = len(IMAGE), len(IMAGE[0]), len(TEMPLATE), len(TEMPLATE[0])

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"window": "window", "template": "template", "squares": "squared differences", "sum": "sum",
           "corners": "top-left pixels that fit", "scores": "one score for each of them"},
    "vi": {"window": "cửa sổ", "template": "mẫu", "squares": "bình phương hiệu", "sum": "tổng",
           "corners": "chỗ đặt được pixel trên cùng bên trái", "scores": "mỗi chỗ một điểm số"},
}


def _window(at):
    y, x = at
    return [IMAGE[y + i][x:x + TW] for i in range(TH)]


def _ssd(at):
    return sum((a - b) ** 2 for r, t in zip(_window(at), TEMPLATE) for a, b in zip(r, t))


def _pixels(f, values, at, cell, **kw):
    """Numbers on greys: a piece of an image, its top left corner at the pixel `at`."""
    fills = {(i, j): grey(v, FULL) for i, line in enumerate(values) for j, v in enumerate(line)}
    return f.matrix(values, at=at, cell=cell, brackets=False, shade=1, fills=fills, **kw)


def _box(f, at, origin, cell, colour, dashed=False, inset=0.0):
    """The outline of the template placed at (y, x) = `at` on an image drawn from the pixel `origin`;
    as four segments, which lie over the cells of `matrix` on every side (a polygon lies among them)."""
    x0, y0 = origin[0] + at[1] * cell + inset, origin[1] + at[0] * cell + inset
    x1, y1 = x0 + TW * cell - 2 * inset, y0 + TH * cell - 2 * inset
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for a, b in zip(corners, corners[1:] + corners[:1]):
        f.segment(a, b, colour, width=3, dashed=dashed)


def two_places(p, lang="en"):
    """The image with the template's window at BAD and at BEST; beside it, for each, the window, the
    template, the squared differences and their sum."""
    words = WORDS[lang]
    f = canvas(752, 214)
    cell, origin = 34, (30, 32)
    _pixels(f, IMAGE, origin, cell, heads=[str(k) for k in range(W)], names=[str(k) for k in range(H)])
    _box(f, BAD, origin, cell, "orange")
    _box(f, BEST, origin, cell, "green")
    c, wide = 30, 30 * TW
    x1, x2, x3 = 310, 310 + wide + 30, 310 + 2 * wide + 72  # window, template, squares
    for x, name in ((x1, "window"), (x2, "template"), (x3, "squares")):
        f.note((x + wide / 2, 14), words[name], "ink")
    for at, colour, y in ((BAD, "orange", 32), (BEST, "green", 128)):
        window, mid = _window(at), y + c
        _pixels(f, window, (x1, y), c)
        _pixels(f, TEMPLATE, (x2, y), c)
        for x, edge in ((x1, colour), (x2, "blue")):
            _box(f, (0, 0), (x, y), c, edge)
        f.label((x1 + wide + 15, mid), "-", "gray")
        f.label((x2 + wide + 21, mid), "\\to", "gray")
        f.matrix([[(a - b) ** 2 for a, b in zip(r, t)] for r, t in zip(window, TEMPLATE)], at=(x3, y), cell=c)
        f.label((x3 + wide + 16, mid), f"{words['sum']} {_ssd(at)}", colour, anchor="start", upright=True)
    return f


def where_it_fits(p, lang="en"):
    """Left: the pixels of the image where the template's top left pixel may stand (blue), the last
    of these places, and one step further, where the template sticks out (red). Right: the scores, one
    for each blue pixel, the two of `two_places` in their colours."""
    words = WORDS[lang]
    oh, ow = H - TH + 1, W - TW + 1
    cell, origin = 34, (30, 32)
    left = canvas(origin[0] + (W + 1) * cell + 12, 214)
    left.matrix([[""] * W for _ in range(H)], at=origin, cell=cell, brackets=False, shade=0.2,
                fills={(y, x): "blue" for y in range(oh) for x in range(ow)},
                heads=[str(k) for k in range(W)], names=[str(k) for k in range(H)])
    x0, y0 = origin
    left.polygon([(x0, y0), (x0 + W * cell, y0), (x0 + W * cell, y0 + H * cell), (x0, y0 + H * cell)], "gray", opacity=0, width=1.6)
    _box(left, (oh - 1, ow - 1), origin, cell, "blue", inset=1.5)
    _box(left, (0, ow), origin, cell, "red", dashed=True, inset=1.5)
    for at, colour in (((oh - 1, ow - 1), "blue"), ((0, ow), "red")):  # the pixel that names each place
        left.point((x0 + (at[1] + 0.5) * cell, y0 + (at[0] + 0.5) * cell), color=colour, r=4)
    right = matrix([[_ssd((y, x)) for x in range(ow)] for y in range(oh)], cell=34,
                   heads=[str(k) for k in range(ow)], names=[str(k) for k in range(oh)],
                   fills={BAD: "orange", BEST: "green"}, strong=[BAD, BEST])
    return row(left, right, gap=56, captions=[words["corners"], words["scores"]])


def three_sums(p, lang="en"):
    """The score at BEST from the three sums of the expanded square: three grids, and under each its sum."""
    window = _window(BEST)
    pairs = [[(a, b) for a, b in zip(r, t)] for r, t in zip(window, TEMPLATE)]
    parts = [([[a * a for a, _ in r] for r in pairs], "I^2", "green"),
             ([[a * b for a, b in r] for r in pairs], "I \\cdot T", "ink"),
             ([[b * b for _, b in r] for r in pairs], "T^2", "blue")]
    c, gap, x, below = 34, 64, 48, 122
    f = canvas(2 * x + 3 * TW * c + 2 * gap, 138)
    for (values, name, colour), sign in zip(parts, ("- 2 \\times", "+", None)):
        mid = x + TW * c / 2
        f.label((mid, 14), name, colour)
        f.matrix(values, at=(x, 32), cell=c)
        f.label((mid, below), str(sum(map(sum, values))), colour)
        x += TW * c + gap
        if sign:
            f.label((x - gap / 2, below), sign, "ink")
    f.label((x - gap + 4, below), f"= {_ssd(BEST)}", "green", anchor="start")
    return f
