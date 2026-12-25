"""The figures of linear-to-cnn (D-020, D-022). The problem has no variants: every function gets p = None.

Both are toys with weights set by hand, not trained ones. Pixels are 1 (ink) or 0; a weight is drawn as the
result page draws it: bright raises the score, dark lowers it, mid-grey is zero. Every score is computed.

`template`: the weights of the class "cross" on 5 x 5 pixels, and what a cross and a plus score with them.
`tied_or_shared`: an arrowhead at two places. Three weights tied to three pixels find it at one of them; the
same three as a 3 x 3 kernel find it at both, and the maximum of the feature map is the same.
"""
from draw import canvas, grey

WORDS = {
    "en": {"weights": "weights of the class \u201ccross\u201d", "cross": "a cross", "plus": "a plus", "score": "score",
           "picture": "picture", "tied": "one weight per pixel", "kernel": "kernel", "map": "feature map", "max": "max"},
    "vi": {"weights": "trọng số của lớp \u201cdấu nhân\u201d", "cross": "dấu nhân", "plus": "dấu cộng", "score": "điểm",
           "picture": "ảnh", "tied": "mỗi điểm ảnh một trọng số", "kernel": "kernel", "map": "bản đồ đặc trưng", "max": "max"},
}

N = 5
CROSS = [[int(i == j or i + j == N - 1) for j in range(N)] for i in range(N)]
PLUS = [[int(i == N // 2 or j == N // 2) for j in range(N)] for i in range(N)]

SIDE = 8
HEAD = [[0, 1, 0], [1, 0, 1], [0, 0, 0]]  # an arrowhead, and the kernel that finds it
PLACES = [(1, 1), (4, 4)]  # its top left corner (row, column) in the two pictures


def _dot(a, b):
    return sum(u * v for r, s in zip(a, b) for u, v in zip(r, s))


def _signed(v):
    return f"+{v}" if v > 0 else str(v).replace("-", "−")


def template(p, lang="en"):
    """The weights, then the two pictures with the weight under each ink pixel written on it."""
    words, cell, top = WORDS[lang], 30, 28
    side = N * cell
    weights = [[c - q for c, q in zip(r, s)] for r, s in zip(CROSS, PLUS)]
    f = canvas(590, 214)
    f.matrix([[_signed(v) for v in r] for r in weights], at=(30, top), cell=cell, brackets=False, shade=1,
             fills={(i, j): grey(v + 1, 2, dark=140) for i, r in enumerate(weights) for j, v in enumerate(r)})
    f.note((30 + side / 2, 13), words["weights"], "ink")
    for x, name, picture, colour in ((230, "cross", CROSS, "green"), (410, "plus", PLUS, "red")):
        f.matrix([[_signed(w) if v else "" for v, w in zip(r, s)] for r, s in zip(picture, weights)],
                 at=(x, top), cell=cell, brackets=False, shade=1,
                 fills={(i, j): grey(v) for i, r in enumerate(picture) for j, v in enumerate(r)})
        f.note((x + side / 2, 13), words[name], "ink")
        f.note((x + side / 2, top + side + 18), f"{words['score']} {_signed(_dot(picture, weights))}", colour)
    return f


def _cells(f, values, at, cell, full):
    """A grid of greys with a thin frame, its top left corner at `at`."""
    (x, y), rows, cols = at, len(values), len(values[0])
    for i, r in enumerate(values):
        for j, v in enumerate(r):
            a, b = x + j * cell, y + i * cell
            f.polygon([(a, b), (a + cell, b), (a + cell, b + cell), (a, b + cell)], grey(v, full), opacity=1, stroke=False)
    _frame(f, at, cols * cell, rows * cell, "gray", 1)


def _frame(f, at, w, h, colour, width):
    x, y = at
    f.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], colour, opacity=0, width=width)


def _picture(place):
    r, c = place
    out = [[0] * SIDE for _ in range(SIDE)]
    for i in range(3):
        for j in range(3):
            out[r + i][c + j] = HEAD[i][j]
    return out


def _slide(picture):
    n = SIDE - 2
    return [[sum(HEAD[a][b] * picture[i + a][j + b] for a in range(3) for b in range(3)) for j in range(n)] for i in range(n)]


def tied_or_shared(p, lang="en"):
    """A row per picture: the picture, the tied weights and their score, the kernel, its map and the maximum."""
    words, cell, step = WORDS[lang], 14, 138
    side, small = SIDE * cell, (SIDE - 2) * cell
    x_pic, x_tied, x_ker, x_map = 10, 172, 372, 446
    f = canvas(600, 300)
    for x, w, name in ((x_pic, side, "picture"), (x_tied, side, "tied"), (x_ker, 3 * cell, "kernel"), (x_map, small, "map")):
        f.note((x + w / 2, 13), words[name], "ink")
    tied = _picture(PLACES[0])
    for k, place in enumerate(PLACES):
        y = 28 + k * step
        mid = y + side / 2
        picture = _picture(place)
        found = _slide(picture)
        peak = max(map(max, found))
        box = (place[1] * cell, place[0] * cell)
        _cells(f, picture, (x_pic, y), cell, 1)
        _cells(f, tied, (x_tied, y), cell, 1)
        _cells(f, HEAD, (x_ker, mid - 1.5 * cell), cell, 1)
        y_map = mid - small / 2
        _cells(f, found, (x_map, y_map), cell, peak)
        for x in (x_pic, x_tied):  # where the arrowhead is in this picture
            _frame(f, (x + box[0], y + box[1]), 3 * cell, 3 * cell, "orange", 2)
        at = [(i, j) for i, r in enumerate(found) for j, v in enumerate(r) if v == peak]
        for i, j in at:
            _frame(f, (x_map + j * cell, y_map + i * cell), cell, cell, "orange", 2)
        score = _dot(picture, tied)
        f.note((x_tied + side + 10, mid), f"{words['score']} {score}", "green" if score else "red", anchor="start")
        f.note((x_map + small + 10, mid), f"{words['max']} {peak}", "green", anchor="start")
    return f
