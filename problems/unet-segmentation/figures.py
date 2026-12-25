"""The figures of unet-segmentation (D-020, D-022). The problem has no variants: every function gets p = None.

All four are sketches set by hand, not the output of a network. Colours are data here: a mask has the colours of the
result page (visual.py), a feature map is grey (white is a strong response). The skips are purple.

`scene_and_mask`: a disc and a square with the same grey inside, two small windows of them, and the mask.
`one_cell`: the point of a star in two places of an 8 x 8 patch; three max pools, computed, give the same number.
`u_net`: the reference of checkpoint 2, a row for each size of map.
`two_maps`: 24 x 24 pixels as the last block of the decoder gets them, cells of 8 x 8 with a name and pixels without
one, and the mask.
"""
import math

from draw import canvas, grey

WORDS = {
    "en": {"scene": "scene", "windows": "windows", "mask": "mask", "disc": "disc", "square": "square", "star": "star",
           "patch": "8×8 pixels", "pools": "3 pools", "cell": "1 cell", "encoder": "encoder", "decoder": "decoder",
           "bottleneck": "bottleneck", "skip": "skip", "scores": "class scores", "pool": "pool", "up": "upsample",
           "what": "from the bottleneck: what", "where": "across the skip: where"},
    "vi": {"scene": "cảnh", "windows": "cửa sổ", "mask": "mặt nạ", "disc": "hình tròn", "square": "hình vuông", "star": "ngôi sao",
           "patch": "8×8 điểm ảnh", "pools": "gộp 3 lần", "cell": "1 ô", "encoder": "encoder", "decoder": "decoder",
           "bottleneck": "nút cổ chai", "skip": "kết nối tắt", "scores": "điểm số các lớp", "pool": "gộp", "up": "tăng kích thước",
           "what": "từ nút cổ chai: cái gì", "where": "qua kết nối tắt: ở đâu"},
}
DISC, SQUARE, STAR, WIRE = "rgb(70,120,240)", "rgb(150,220,60)", "rgb(235,70,215)", "rgb(60,230,220)"  # visual.py


def _box(f, x, y, w, h, fill=None, stroke=None, width=1.0):
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if fill:
        f.polygon(corners, fill, opacity=1, stroke=False)
    if stroke:
        f.polygon(corners, stroke, opacity=0, width=width)


def scene_and_mask(p, lang="en"):
    """The scene, a window in the disc and one in the square, and the mask."""
    w, side, top = WORDS[lang], 208, 26
    f = canvas(2 * side + 156, top + side + 6)
    turn = lambda c, r, a: (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
    c_disc, c_square, c_star = (56, 60), (145, 78), (88, 153)
    disc = [turn(c_disc, 36, 2 * math.pi * k / 60) for k in range(60)]
    square = [turn(c_square, 45, math.radians(62 + 90 * k)) for k in range(4)]
    star = [turn(c_star, 40 if k % 2 == 0 else 20, math.radians(-80 + 36 * k)) for k in range(10)]
    x_mask, x_win, small, big = side + 150, side + 48, 14, 54
    for x0, back, fills in ((6, grey(0.4), (grey(0.9), grey(0.9), grey(0.05))), (x_mask, "rgb(0,0,0)", (DISC, SQUARE, STAR))):
        _box(f, x0, top, side, side, back)
        for shape, fill in zip((disc, square, star), fills):
            f.polygon([(x0 + x, top + y) for x, y in shape], fill, opacity=1, stroke=False)
    for (x, y), y_win in ((c_disc, top + 33), (c_square, top + 121)):
        _box(f, 6 + x - small / 2, top + y - small / 2, small, small, None, "orange", 2)
        _box(f, x_win, y_win, big, big, grey(0.9), "orange", 2)
        f.segment((6 + x + small / 2, top + y), (x_win, y_win + big / 2), "orange", width=1.2)
    for x, name in ((6 + side / 2, "scene"), (x_win + big / 2, "windows"), (x_mask + side / 2, "mask")):
        f.note((x, 12), w[name], "ink")
    for (x, y), name in ((c_disc, "disc"), (c_square, "square"), (c_star, "star")):
        f.note((x_mask + x, top + y), w[name], "ink")
    return f


def _pool(m):
    return [[max(m[i][j], m[i][j + 1], m[i + 1][j], m[i + 1][j + 1]) for j in range(0, len(m), 2)] for i in range(0, len(m), 2)]


def one_cell(p, lang="en"):
    """Twice: the patch, an arrow, and the one cell that is left of it, as large as the patch it stands for."""
    w, cell, top = WORDS[lang], 14, 26
    side = 8 * cell
    f = canvas(600, top + side + 6)
    for x0, (r, c) in ((6, (1, 2)), (318, (4, 5))):  # the row and column of the point
        patch = [[int(i >= r and abs(j - c) == (i - r + 1) // 2) for j in range(8)] for i in range(8)]
        left = _pool(_pool(_pool(patch)))
        for i in range(8):
            for j in range(8):
                _box(f, x0 + j * cell, top + i * cell, cell, cell, grey(patch[i][j]))
        x1 = x0 + side + 52
        _box(f, x1, top, side, side, grey(left[0][0]))
        for x in (x0, x1):
            _box(f, x, top, side, side, None, "gray")
        f.label((x1 + side / 2, top + side / 2), str(left[0][0]), "ink", upright=True)
        f.arrow((x0 + side + 7, top + side / 2), (x1 - 7, top + side / 2), "gray", width=1.6)
        f.note((x0 + side + 26, top + side / 2 - 13), w["pools"], "gray")
        f.note((x0 + side / 2, 12), w["patch"], "ink")
        f.note((x1 + side / 2, 12), w["cell"], "ink")
    return f


def u_net(p, lang="en"):
    """The maps as squares, the encoder down the left, the decoder up the right, a skip across at each size."""
    w = WORDS[lang]
    f = canvas(630, 280)
    rows = [(64, 58, 56, 92), (32, 40, 130, 150), (16, 28, 190, 200)]  # size, side drawn, y, x of the encoder's map
    mirror = lambda x: 570 - x
    bottom, y_b, s_b = 285, 243, 20
    f.note((92, 12), w["encoder"], "ink")
    f.note((mirror(92), 12), w["decoder"], "ink")
    for k, (n, s, y, x) in enumerate(rows):
        for q in (x, mirror(x)):
            _box(f, q - s / 2, y - s / 2, s, s, grey(0.85), "ink", 1.3)
        f.note((x - s / 2 - 8, y), f"{n}×{n}", "gray", anchor="end")
        f.arrow((x + s / 2 + 5, y), (mirror(x) - s / 2 - 5, y), "purple", width=2.4)
        f.note((285, y - 11), w["skip"], "purple")
        if k < 2:
            _, s2, y2, x2 = rows[k + 1]
            f.arrow((x + 14, y + s / 2 + 3), (x2 - 4, y2 - s2 / 2 - 3), "gray", width=1.6)
            f.arrow((mirror(x2 - 4), y2 - s2 / 2 - 3), (mirror(x + 14), y + s / 2 + 3), "gray", width=1.6)
    _, s, y, x = rows[2]
    _box(f, bottom - s_b / 2, y_b - s_b / 2, s_b, s_b, grey(0.85), "ink", 1.3)
    f.arrow((x + 6, y + s / 2 + 3), (bottom - s_b / 2 - 5, y_b), "gray", width=1.6)
    f.arrow((bottom + s_b / 2 + 5, y_b), (mirror(x + 6), y + s / 2 + 3), "gray", width=1.6)
    f.note((bottom, y_b + 24), f"{w['bottleneck']}, 8×8", "gray")
    f.note((104, 98), w["pool"], "gray", anchor="end")
    f.note((mirror(104), 98), w["up"], "gray", anchor="start")
    f.arrow((mirror(92) + 34, 56), (mirror(92) + 60, 56), "gray", width=1.6)
    f.note((mirror(92) + 64, 56), w["scores"], "gray", anchor="start")
    return f


SIZE, CELL = 24, 8  # pixels of the piece of a scene, and of one cell of the bottleneck


def _piece():
    """The mask of the piece: 0 background, 1 wire, 2 star."""
    m = [[0] * SIZE for _ in range(SIZE)]
    for j in range(16):  # a wire one pixel wide, from the left edge to the top
        m[max(0, 13 - round(0.85 * j))][j] = 1
    for i in range(SIZE):
        for j in range(SIZE):
            u, v = i - 9, j - 17  # the point of a star, opening downwards
            if u >= 0 and -0.42 * u <= v <= 0.3 * u:
                m[i][j] = 2
    return m


def two_maps(p, lang="en"):
    """What the coarse map says of each cell, what the fine one says of each pixel, and the mask."""
    w, px, top, gap = WORDS[lang], 7, 26, 38
    side, m = SIZE * px, _piece()
    f = canvas(3 * side + 2 * gap + 12, top + side + 6)
    colours = {1: WIRE, 2: STAR}
    x = [6 + k * (side + gap) for k in range(3)]
    for x0, name in zip(x, ("what", "where", "mask")):
        _box(f, x0, top, side, side, grey(0) if name == "where" else "rgb(0,0,0)")
        f.note((x0 + side / 2, 12), w[name], "ink")
    for a in range(0, SIZE, CELL):
        for b in range(0, SIZE, CELL):
            inside = {m[i][j] for i in range(a, a + CELL) for j in range(b, b + CELL)} - {0}
            assert len(inside) <= 1, "a cell of the sketch holds two things"
            if inside:
                _box(f, x[0] + b * px, top + a * px, CELL * px, CELL * px, colours[inside.pop()])
    for i in range(SIZE):
        for j in range(SIZE):
            if m[i][j]:
                _box(f, x[2] + j * px, top + i * px, px, px, colours[m[i][j]])
                near = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]
                if any(0 <= a < SIZE and 0 <= b < SIZE and m[a][b] != m[i][j] for a, b in near):
                    _box(f, x[1] + j * px, top + i * px, px, px, grey(1))
    for k in range(1, SIZE // CELL):
        f.segment((x[0] + k * CELL * px, top), (x[0] + k * CELL * px, top + side), "gray", width=0.8)
        f.segment((x[0], top + k * CELL * px), (x[0] + side, top + k * CELL * px), "gray", width=0.8)
    for sign, x0 in (("+", x[1]), ("→", x[2])):
        f.label((x0 - gap / 2, top + side / 2), sign, "gray", upright=True)
    return f
