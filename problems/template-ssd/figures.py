"""Figure of template-ssd (D-020). The problem has no variants: the function gets p = None.

`two_places` tries a 2 x 3 template on a 5 x 7 image, with whole numbers from 0 to 5 that are easy to
square by hand. Blue is the template, orange a place where it fits badly, green the place where it
fits best. The greys are the brightness of the pixels.
"""
from draw import canvas, grey

IMAGE = [[1, 0, 2, 3, 3, 1, 0],
         [0, 1, 3, 2, 0, 1, 1],
         [2, 1, 0, 2, 5, 0, 2],
         [1, 3, 1, 4, 3, 5, 1],
         [0, 2, 4, 1, 0, 2, 0]]
TEMPLATE = [[1, 5, 1],
            [4, 3, 4]]
FULL = 5  # the brightest value, drawn white
BAD, BEST = (0, 0), (2, 3)  # two places of the template, (y, x) of its top left pixel
H, W, TH, TW = len(IMAGE), len(IMAGE[0]), len(TEMPLATE), len(TEMPLATE[0])

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"window": "window", "template": "template", "squares": "squared differences", "sum": "sum"},
    "vi": {"window": "cửa sổ", "template": "mẫu", "squares": "bình phương hiệu", "sum": "tổng"},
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


def _box(f, at, origin, cell, colour):
    """The outline of the template placed at (y, x) = `at` on an image drawn from the pixel `origin`;
    as four segments, which lie over the cells of `matrix` on every side (a polygon lies among them)."""
    x0, y0 = origin[0] + at[1] * cell, origin[1] + at[0] * cell
    x1, y1 = x0 + TW * cell, y0 + TH * cell
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for a, b in zip(corners, corners[1:] + corners[:1]):
        f.segment(a, b, colour, width=3)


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
