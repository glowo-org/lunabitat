"""The figures of keypoint-heatmaps (D-020, D-022). The problem has no variants: every function gets p = None.

Blue is what a network has learnt or answers in a cell, green the answer read off a map, orange the cell a linear
layer knows nothing about. The pictures themselves are greys: a bright card on a darker desk.

`card`: a card with its corners in their order, and the pixels around the first one.
`half_a_picture`: the cells of the 12 x 12 map in which the training cards of the left half (test 1, 487 cards) have
their top-left corner, counted from gen.py, and a test card in each half.
`map_moves`: a toy heatmap set by hand, at two places; the means are computed from it.
"""
import math

from draw import canvas, grey

WORDS = {
    "en": {"left": "a card on the left", "right": "a card on the right", "error": "median error", "px": "pixels",
           "picture": "picture", "map": "heatmap $p$ of the top-left corner", "mean": "mean", "largest": "largest cell"},
    "vi": {"left": "thẻ ở bên trái", "right": "thẻ ở bên phải", "error": "sai số trung vị", "px": "điểm ảnh",
           "picture": "ảnh", "map": "heatmap $p$ của góc trên bên trái", "mean": "trung bình", "largest": "ô lớn nhất"},
}
DESK, CARD = grey(0.45), grey(0.97)


def _box(f, x, y, w, h, fill=None, stroke=None, width=1.0, opacity=1.0):
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if fill:
        f.polygon(corners, fill, opacity=opacity, stroke=False)
    if stroke:
        f.polygon(corners, stroke, opacity=0, width=width)


CORNERS = [(17.31, 40.85), (46.2, 34.6), (50.9, 59.3), (20.4, 63.7)]  # x, y in pixels, in the order of the page


def card(p, lang="en"):
    """The whole picture on the left, 96 pixels wide; on the right 5 x 5 pixels around corner 1."""
    f = canvas(560, 262)
    s, x0, y0 = 2.4, 34, 20
    at = lambda q: (x0 + (q[0] + 0.5) * s, y0 + (q[1] + 0.5) * s)  # pixel centres are at whole numbers
    side = 96 * s
    _box(f, x0, y0, side, side, DESK, "gray")
    f.polygon([at(q) for q in CORNERS], CARD, opacity=1, stroke=False)
    tl, tr, br, bl = CORNERS
    along = lambda a, b, u: tuple(m + u * (n - m) for m, n in zip(a, b))
    for v, u in ((0.25, 0.75), (0.5, 0.55), (0.75, 0.82)):  # lines of "text", parallel to the top side
        a, b = along(tl, bl, v), along(tr, br, v)
        f.segment(at(along(a, b, 0.15)), at(along(a, b, u)), "gray", width=2.5)
    for a, b, c in (((66, 14), (80, 24), CARD), ((9, 16), (24, 11), "ink"), ((70, 70), (74, 87), "ink"), ((36, 80), (52, 84), CARD)):
        f.segment(at(a), at(b), c, width=3)
    for k, (q, d) in enumerate(zip(CORNERS, ((-9, -9), (9, -9), (10, 9), (-9, 10)))):
        f.point(at(q), color="green", r=3.6)
        f.label(at(q), str(k + 1), "green", offset=d)
    f.arrow((x0, y0 - 8), (x0 + 44, y0 - 8), "gray", width=1.4)
    f.arrow((x0 - 8, y0), (x0 - 8, y0 + 44), "gray", width=1.4)
    f.label((x0 + 54, y0 - 9), "x", "gray")
    f.label((x0 - 9, y0 + 55), "y", "gray")

    cell, n, c0, r0, X, Y = 40, 5, 15, 39, 340, 34
    zoom = lambda q: (X + (q[0] - c0 + 0.5) * cell, Y + (q[1] - r0 + 0.5) * cell)
    a, b = (c0 - 0.5, r0 - 0.5), (c0 + n - 0.5, r0 + n - 0.5)
    _box(f, X, Y, n * cell, n * cell, DESK)
    # the part of the card inside the close-up: from the corner along its top side and its left side
    top = tl[1] + (b[0] - tl[0]) * (tr[1] - tl[1]) / (tr[0] - tl[0])
    left = tl[0] + (b[1] - tl[1]) * (bl[0] - tl[0]) / (bl[1] - tl[1])
    f.polygon([zoom(q) for q in (tl, (b[0], top), b, (left, b[1]))], CARD, opacity=1, stroke=False)
    for k in range(n + 1):
        f.segment((X + k * cell, Y), (X + k * cell, Y + n * cell), "gray", width=0.8)
        f.segment((X, Y + k * cell), (X + n * cell, Y + k * cell), "gray", width=0.8)
    for i in range(n):
        f.note((X - 8, Y + (i + 0.5) * cell), f"${r0 + i}$", anchor="end")
        f.note((X + (i + 0.5) * cell, Y - 11), f"${c0 + i}$")
        for j in range(n):
            f.point((X + (j + 0.5) * cell, Y + (i + 0.5) * cell), color="ink", r=1.8)
    f.point(zoom(tl), color="green", r=4.6)
    f.label(zoom(tl), "(17.31, 40.85)", "green", offset=(-3, 26), anchor="end")
    # where the close-up is taken from
    p0, p1 = at(a), at(b)
    _box(f, p0[0], p0[1], p1[0] - p0[0], p1[1] - p0[1], None, "ink", 1.2)
    return f


SEEN = [5, 5, 5, 6, 6, 5, 6, 5, 5]  # cells from the left in rows 0 to 8 ...
SEEN_LAST = [1, 3]  # ... and two in row 9


def half_a_picture(p, lang="en"):
    """The last feature map twice, with the cells the training covered and a test card's corner."""
    w, cell, top = WORDS[lang], 17, 26
    side = 12 * cell
    f = canvas(2 * side + 90, top + side + 30)
    shape = [(20.5, 34.2), (45.8, 30.1), (48.4, 52.9), (22.7, 55.6)]
    for x0, shift, name, error, color in ((8, 0, "left", "2.8", "blue"), (side + 82, 40, "right", "25", "orange")):
        seen = [(i, j) for i, k in enumerate(SEEN) for j in range(k)] + [(9, j) for j in SEEN_LAST]
        for i, j in seen:
            _box(f, x0 + j * cell, top + i * cell, cell, cell, "blue", opacity=0.22)
        for k in range(13):
            f.segment((x0 + k * cell, top), (x0 + k * cell, top + side), "light", width=0.8)
            f.segment((x0, top + k * cell), (x0 + side, top + k * cell), "light", width=0.8)
        _box(f, x0, top, side, side, None, "gray")
        pts = [(x + shift, y) for x, y in shape]
        f.polygon([(x0 + (x + 0.5) * cell / 8, top + (y + 0.5) * cell / 8) for x, y in pts], "ink", opacity=0.05, width=1.5)
        i, j = (math.floor((v + 0.5) / 8) for v in (pts[0][1], pts[0][0]))
        _box(f, x0 + j * cell, top + i * cell, cell, cell, color, color, 2.2, 0.45)
        f.note((x0 + side / 2, 12), w[name], "ink")
        f.note((x0 + side / 2, top + side + 17), f"{w['error']} {error} {w['px']}", color)
    return f


SHARE = {1: 2, 2: 1}  # column: thirds of the weight, in the row of the corner


def map_moves(p, lang="en"):
    """A row per place of the card: the picture, the heatmap of its top-left corner, and the two ways to read it."""
    w, cell, rows, cols, top, step = WORDS[lang], 30, 4, 8, 28, 142
    x_pic, x_map = 8, 8 + cols * cell + 30
    f = canvas(x_map + cols * cell + 130, top + step + rows * cell + 8)
    f.note((x_pic + cols * cell / 2, 12), w["picture"], "ink")
    f.note((x_map + cols * cell / 2, 12), w["map"], "ink")
    for k, shift in enumerate((0, 3)):
        y0 = top + k * step
        at = lambda x0, x, y: (x0 + (x + 0.5) * cell, y0 + (y + 0.5) * cell)
        share = {j + shift: v for j, v in SHARE.items()}
        mean = sum(j * v for j, v in share.items()) / 3
        _box(f, x_pic, y0, cols * cell, rows * cell, DESK)
        quad = [(1 + 1 / 3, 1), (3.9, 0.7), (4.1, 2.6), (1.5, 2.9)]
        f.polygon([at(x_pic, x + shift, y) for x, y in quad], CARD, opacity=1, stroke=False)
        for j, v in share.items():
            _box(f, x_map + j * cell, y0 + cell, cell, cell, "blue", opacity=0.6 * v / 3)
        for x0 in (x_pic, x_map):
            for c in range(cols + 1):
                f.segment((x0 + c * cell, y0), (x0 + c * cell, y0 + rows * cell), "light", width=0.8)
            for r in range(rows + 1):
                f.segment((x0, y0 + r * cell), (x0 + cols * cell, y0 + r * cell), "light", width=0.8)
            _box(f, x0, y0, cols * cell, rows * cell, None, "gray")
        f.point(at(x_pic, quad[0][0] + shift, 1), color="ink", r=3.6)
        f.point(at(x_map, mean, 1), color="green", r=4.2)
        for j, v in share.items():
            f.note(at(x_map, j, 0), f"${v}/3$", "blue", offset=(0, 4))
        for j in range(cols):
            f.note(at(x_map, j, rows - 1), f"${j}$", offset=(0, 4))
        x = x_map + cols * cell + 12
        f.note((x, y0 + 1.5 * cell - 9), w["mean"] + r" $\hat{x} = " + f"{mean:.2f}$", "green", anchor="start")
        f.note((x, y0 + 1.5 * cell + 11), f"{w['largest']} ${max(share, key=share.get)}$", "gray", anchor="start")
    return f
