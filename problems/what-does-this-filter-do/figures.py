"""The figures of what-does-this-filter-do (D-020). The problem has no variants: every function gets p = None.

No filter drawn here is one of the hidden ones (selfcheck.py of both steps).
Purple is the pixel that is sent (in brief 1 the window that is read), blue the weights, orange the weight at the
top left and what belongs to it, green a reply, red a sum that was cut.
"""
import demo
import numpy as np
from draw import canvas, matrix, row

# brief 1: one sum, small whole numbers
PICTURE = [[20, 10, 40, 30],
           [50, 30, 20, 10],
           [10, 60, 30, 20],
           [40, 20, 10, 50]]
WEIGHTS = [[3, -1, 1],
           [1, 2, -2],
           [-1, 1, -1]]
AT = (1, 1)

SHARPENER = [[0, -0.4, 0], [-0.4, 2.6, -0.4], [0, -0.4, 0]]  # brief 2
EDGES = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]  # after 2: G_x of Sobel Gradient Magnitude
GRAY, STEP = 50, 50  # after 2
NINE = [(i, j) for i in range(3) for j in range(3)]  # the cells of a 3 x 3 grid

WORDS = {
    "en": {"before": "before", "after": "after", "filter": "the filter", "picture": "picture", "weights": "weights",
           "products": "products", "reply": "reply", "sums": "sums",
           "bright": "bright pixel", "dark": "dark pixel"},
    "vi": {"before": "trước", "after": "sau", "filter": "bộ lọc", "picture": "ảnh", "weights": "trọng số",
           "products": "tích", "reply": "phản hồi", "sums": "tổng",
           "bright": "điểm ảnh sáng", "dark": "điểm ảnh tối"},
}


def filtered(picture, weights):
    """The nine products of every pixel, added up, with 0 outside."""
    picture = np.asarray(picture, dtype=float)
    (h, w), padded = picture.shape, np.pad(picture, 1)
    return sum(weights[i][j] * padded[i : i + h, j : j + w] for i in range(3) for j in range(3))


def cut(sums):
    return np.clip(np.rint(np.round(sums, 6)), 0, 255)


def _grids(grids, between, cell=38, gap=34):
    """Grids of numbers side by side, each with its name under it: (values, name, options of `matrix`)."""
    return row(*(matrix(values, cell=cell, brackets=False, **options) for values, _, options in grids),
               captions=[name for _, name, _ in grids], between=between, gap=gap)


def button(p, lang="en"):
    """A photo, the nine numbers that nobody shows, and the photo that the button returns."""
    words = WORDS[lang]
    photo = filtered(filtered(demo.gray(120, 160) * 255, np.full((3, 3), 1 / 9)), np.full((3, 3), 1 / 9))[2:-2, 2:-2]
    weights = np.full((3, 3), -0.25)
    weights[1, 1] = 3
    wide, high = 1.5 * photo.shape[1], 1.5 * photo.shape[0]
    panels = []
    for picture in (photo[1:-1, 1:-1], filtered(photo, weights)[1:-1, 1:-1]):
        f = canvas(wide, high)
        f.picture(cut(picture).astype(np.uint8), (0, 0), (wide, high))
        panels.append(f)
    hidden = matrix([["?"] * 3] * 3, cell=32, brackets=False, fills=dict.fromkeys(NINE, "blue"))
    return row(panels[0], hidden, panels[1], between="→", captions=[words["before"], words["filter"], words["after"]])


def one_sum(p, lang="en"):
    """One pixel of a reply: the window in the picture, the weights that lie on it, the nine products and their sum."""
    words, (y, x) = WORDS[lang], AT
    products = [[WEIGHTS[i][j] * PICTURE[y + i - 1][x + j - 1] for j in range(3)] for i in range(3)]
    reply = [[""] * 4 for _ in range(4)]
    reply[y][x] = int(filtered(PICTURE, WEIGHTS)[y, x])
    corner = {(0, 0): "orange"}
    return _grids([(PICTURE, words["picture"], {"outline": ((y - 1, x - 1), (y + 1, x + 1)), "fills": corner}),
                   (WEIGHTS, words["weights"], {"fills": dict.fromkeys(NINE, "blue") | corner}),
                   (products, words["products"], {"fills": corner}),
                   (reply, words["reply"], {"fills": {AT: "green"}, "strong": [AT]})], ["×", "=", "→"])


def pixel_and_reply(p, lang="en"):
    """One pixel of 1 on black, the weights as letters, and the reply: the letters turned by half a turn."""
    words = WORDS[lang]
    picture = np.zeros((5, 5), int)
    picture[2, 2] = 1
    letters = ["abc", "def", "ghi"]
    reply = [["0"] * 5 for _ in range(5)]
    for i in range(3):
        for j in range(3):
            only = np.zeros((3, 3))
            only[i, j] = 1
            (at,) = np.argwhere(filtered(picture, only))  # the one pixel of the reply where this weight shows
            reply[at[0]][at[1]] = letters[i][j]
    at_a = next((r, c) for r in range(5) for c in range(5) if reply[r][c] == "a")
    green = {(r, c): "green" for r in range(5) for c in range(5) if reply[r][c] != "0"}
    zeros = lambda grid: [(r, c) for r in range(5) for c in range(5) if str(grid[r][c]) == "0"]  # noqa: E731
    return _grids([(picture.tolist(), words["picture"], {"dim": zeros(picture), "strong": [(2, 2)], "fills": {(2, 2): "purple"}}),
                   ([list(r) for r in letters], words["weights"], {"fills": dict.fromkeys(NINE, "blue") | {(0, 0): "orange"}}),
                   (reply, words["reply"], {"dim": zeros(reply), "fills": green | {at_a: "orange"}})],
                  [None, "→"], cell=34, gap=44)


def cut_away(p, lang="en"):
    """One white pixel on black, sent to a sharpener: the sums, and what is left of them in the reply."""
    words = WORDS[lang]
    picture = np.zeros((3, 3))
    picture[1, 1] = 255
    sums = filtered(picture, SHARPENER)
    reply = cut(sums)
    lost = {at: "red" for at in NINE if sums[at] != reply[at]}
    return _grids([(picture, words["picture"], {"dim": [at for at in NINE if not picture[at]], "fills": {(1, 1): "purple"}}),
                   (SHARPENER, words["weights"], {"fills": dict.fromkeys(NINE, "blue")}),
                   (sums, words["sums"], {"dim": [at for at in NINE if at not in lost], "fills": lost}),
                   (reply, words["reply"], {"dim": [at for at in NINE if at not in lost], "fills": lost})],
                  [None, "→", "→"], cell=46)


def asked(step):
    """The middle of a large even gray with one pixel `step` away from it, and of the button's reply to it."""
    picture = np.full((7, 7), float(GRAY))
    picture[3, 3] += step
    return picture[2:5, 2:5], cut(filtered(picture, EDGES))[2:5, 2:5]


def two_pixels(p, lang="en"):
    """An edge filter, and what it returns for the bright pixel and for the dark one: each shows half of the weights."""
    words = WORDS[lang]
    grids = [(EDGES, words["weights"], {"fills": dict.fromkeys(NINE, "blue")})]
    for step, name in ((STEP, "bright"), (-STEP, "dark")):
        picture, reply = asked(step)
        shown = {at: "green" for at in NINE if reply[at] > 0}
        grids.append((picture, words[name], {"fills": {(1, 1): "purple"}, "strong": [(1, 1)]}))
        grids.append((reply, words["reply"], {"fills": shown, "dim": [at for at in NINE if at not in shown]}))
    return _grids(grids, [None, "→", None, "→"], cell=35, gap=26)
