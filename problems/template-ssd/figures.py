"""Figures of template-ssd (D-020). The problem has no variants: every function gets p = None.

One small image, IMAGE, and one template, TEMPLATE, run through the page; every score and sum is computed
from them. One colour for one role: purple is the place at the top left, worked out by hand, green the place
where the template fits exactly, red a place where it does not lie whole on the image.
"""
from draw import canvas

IMAGE = [[1, 2, 0, 1, 3],
         [0, 1, 5, 1, 2],
         [2, 0, 2, 4, 1],
         [3, 1, 0, 2, 0]]
TEMPLATE = [[5, 1], [2, 4]]  # no symmetry: a flipped template gives other numbers
H, W, h, w = len(IMAGE), len(IMAGE[0]), len(TEMPLATE), len(TEMPLATE[0])
FULL = 5                     # the grey level drawn white
WORKED = (0, 0)              # the purple place
MATCH = (1, 2)               # the green one
WRAPPED = (0, W - 1)         # the place past the right edge in `wrap_around`

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"image": "image $I$", "template": "template $T$", "scores": "scores",
           "squares": "sum of $I^2$", "products": "sum of $I \\cdot T$", "constant": "sum of $T^2$",
           "wrapped": "a window that wraps", "fft": "what the FFT gives"},
    "vi": {"image": "ảnh $I$", "template": "ảnh mẫu $T$", "scores": "điểm số",
           "squares": "tổng của $I^2$", "products": "tổng của $I \\cdot T$", "constant": "tổng của $T^2$",
           "wrapped": "một cửa sổ bị cuộn vòng", "fft": "kết quả của FFT"},
}


def _sum(term, y, x):
    """term(image pixel, template pixel) summed over the window at (y, x), which wraps around the image."""
    return sum(term(IMAGE[(y + i) % H][(x + j) % W], TEMPLATE[i][j]) for i in range(h) for j in range(w))


def _map(term, rows=H - h + 1, cols=W - w + 1):
    return [[_sum(term, y, x) for x in range(cols)] for y in range(rows)]


def _ssd():
    return _map(lambda a, b: (a - b) ** 2)


def _window(place, colour):
    (y, x) = place
    return (y, x), (y + h - 1, x + w - 1), colour


def _scores(f, at, cell):
    """The map of scores, dark where the template fits well, with the two places outlined."""
    ssd = _ssd()
    return f.image(ssd, at=at, cell=cell, full=max(map(max, ssd)),
                   windows=[(WORKED, WORKED, "purple"), (MATCH, MATCH, "green")])


# ---- the template over the image, one score per place

def slide(p, lang="en"):
    """IMAGE with the template's two places, TEMPLATE, and all the scores; the purple one written out."""
    words = WORDS[lang]
    cell, gap, top = 42, 54, 28
    tall = H * cell
    x1 = 10 + W * cell + gap
    x2 = x1 + w * cell + gap
    f = canvas(x2 + (W - w + 1) * cell + 10, top + tall + 34)
    f.note((10 + W * cell / 2, 13), words["image"])
    f.image(IMAGE, at=(10, top), cell=cell, full=FULL, windows=[_window(WORKED, "purple"), _window(MATCH, "green")])
    y = top + (tall - h * cell) / 2
    f.note((x1 + w * cell / 2, y - 15), words["template"])
    f.image(TEMPLATE, at=(x1, y), cell=cell, full=FULL)
    y = top + (tall - (H - h + 1) * cell) / 2
    f.note((x2 + (W - w + 1) * cell / 2, y - 15), words["scores"])
    _scores(f, (x2, y), cell)
    a, b = WORKED
    squares = " + ".join(f"({IMAGE[a + i][b + j]} − {TEMPLATE[i][j]})²" for i in range(h) for j in range(w))
    f.label((f.width / 2 - f.pad, top + tall + 20), f"{squares} = {_ssd()[a][b]}", "purple", upright=True)
    return f


# ---- the expanded square

def three_sums(p, lang="en"):
    """The three sums at every place, with the signs that make them the scores."""
    words = WORDS[lang]
    cell, gap, top = 38, 50, 28
    wide, tall = (W - w + 1) * cell, (H - h + 1) * cell
    f = canvas(10 + 4 * wide + 3 * gap + 10, top + tall + 8)
    fills = {WORKED: "purple", MATCH: "green"}
    maps = [("squares", _map(lambda a, b: a * a)), ("products", _map(lambda a, b: a * b)), ("constant", _map(lambda a, b: b * b))]
    for k, (name, values) in enumerate(maps):
        x = 10 + k * (wide + gap)
        f.note((x + wide / 2, 13), words[name])
        f.matrix(values, at=(x, top), cell=cell, fills=fills, brackets=False)
        f.label((x + wide + gap / 2, top + tall / 2), ("− 2 ×", "+", "=")[k], "ink", upright=True)
    x = 10 + 3 * (wide + gap)
    f.note((x + wide / 2, 13), words["scores"])
    _scores(f, (x, top), cell)
    return f


# ---- what the FFT does at the edges

def wrap_around(p, lang="en"):
    """A window past the right edge, in two pieces, and the cross-correlation at all H x W places as the
    product of the spectra gives it: in the last row and column the window wraps."""
    words = WORDS[lang]
    cell, gap, top = 38, 76, 28
    f = canvas(10 + 2 * W * cell + gap + 10, top + H * cell + 8)
    f.note((10 + W * cell / 2, 13), words["wrapped"])
    y, x = WRAPPED
    f.image(IMAGE, at=(10, top), cell=cell, full=FULL,
            windows=[((y, x), (y + h - 1, x), "red"), ((y, 0), (y + h - 1, (x + w - 1) % W), "red")])
    left = 10 + W * cell + gap
    f.note((left + W * cell / 2, 13), words["fft"])
    fills = {(i, j): "red" for i in range(H) for j in range(W) if i + h > H or j + w > W}
    f.matrix(_map(lambda a, b: a * b, H, W), at=(left, top), cell=cell, fills=fills | {WORKED: "purple", MATCH: "green"},
             strong=[WRAPPED], brackets=False)
    return f
