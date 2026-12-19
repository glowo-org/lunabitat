"""Figures of laplacian-sharpness (D-020). The problem has no variants: every function gets p = None.

Pixels are cells filled with their own grey, lightened (`grey`) so that the number on them stays
readable. One colour for one role on every figure: blue the four neighbours the kernel adds, orange
the centre it takes away four times, green a positive response, purple a negative one.
"""
from draw import canvas, grey, row

CELL = 36
SHARP = [0.2, 0.2, 0.2, 0.2, 0.8, 0.8, 0.8, 0.8]  # one row across a vertical edge; every row is the same

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"brightness": "brightness", "response": "response", "sharp": "sharp", "blurred": "blurred",
           "flat": "flat", "slope": "an even slope", "jump": "beside a jump"},
    "vi": {"brightness": "độ sáng", "response": "đáp ứng", "sharp": "nét", "blurred": "mờ",
           "flat": "phẳng", "slope": "dốc đều", "jump": "sát bước nhảy"},
}


def _blur(line):
    """Each pixel becomes the mean of itself and its two neighbours; the two end pixels stay."""
    inner = [(a + b + c) / 3 for a, b, c in zip(line, line[1:], line[2:])]
    return [line[0], *inner, line[-1]]


def _response(before, centre, after):
    """The response at a pixel of an image whose rows are all the same: up and down equal the centre,
    so up + down + left + right - 4 centre is left + right - 2 centre."""
    return before + after - 2 * centre


def _fill(v):
    return grey(v, dark=160)  # light enough for the gray numbers of the corners too


def _signed(v):
    return "$0$" if abs(v) < 1e-9 else f"${'+' if v > 0 else '-'}{abs(v):.2g}$"


def _tone(v):
    return "gray" if abs(v) < 1e-9 else "green" if v > 0 else "purple"


def _ring(f, x, y, size, colour):
    """An outline just inside the cell whose top left corner is (x, y)."""
    f.polygon([(x + 2, y + 2), (x + size - 2, y + 2), (x + size - 2, y + size - 2), (x + 2, y + size - 2)],
              colour, opacity=0, width=2.2)


# ---- one edge, sharp and blurred, with its responses

def _edge(line, title, words=None):
    """One row of pixels and, under each pixel that has two neighbours, its response as a bar. `words`
    names the two rows on the left."""
    left, top, base, tall = 78 if words else 8, 8, 122, 90
    f = canvas(left + CELL * len(line) + 8, 216)
    f.matrix([[f"{v:.1f}" for v in line]], at=(left, top), cell=CELL, brackets=False, shade=1,
             fills={(0, j): _fill(v) for j, v in enumerate(line)})
    f.segment((left + CELL, base), (left + CELL * (len(line) - 1), base), "gray", width=1.2)
    for j in range(1, len(line) - 1):
        r = _response(*line[j - 1:j + 2])
        x, tip = left + (j + 0.5) * CELL, base - tall * r
        if abs(r) > 1e-9:
            f.polygon([(x - 10, base), (x + 10, base), (x + 10, tip), (x - 10, tip)], _tone(r), opacity=0.35, width=1.2)
        f.note((x, tip), _signed(r), _tone(r), offset=(0, 11 if r < -1e-9 else -10))
    f.note((left + CELL * len(line) / 2, 204), title, "ink")
    if words:
        f.note((left - 10, top + CELL / 2), words["brightness"], "ink", anchor="end")
        f.note((left - 10, base), words["response"], "ink", anchor="end")
    return f


def one_edge(p, lang="en"):
    words = WORDS[lang]
    return row(_edge(SHARP, words["sharp"], words), _edge(_blur(SHARP), words["blurred"]), gap=34)


# ---- the kernel at three places

def _place(values):
    """A 3 x 3 patch of pixels under the kernel: the four neighbours and the centre outlined."""
    cell, pad = 50, 8
    f = canvas(3 * cell + 2 * pad, 3 * cell + 2 * pad)
    f.matrix([[f"{v:.1f}" for v in line] for line in values], at=(pad, pad), cell=cell, brackets=False, shade=1,
             fills={(i, j): _fill(v) for i, line in enumerate(values) for j, v in enumerate(line)},
             colors={(i, j): "gray" for i in (0, 2) for j in (0, 2)})
    for i, j in ((0, 1), (2, 1), (1, 0), (1, 2)):
        _ring(f, pad + cell * j, pad + cell * i, cell, "blue")
    _ring(f, pad + cell, pad + cell, cell, "orange")
    return f


def three_places(p, lang="en"):
    places = [("flat", [0.5, 0.5, 0.5]), ("slope", [0.3, 0.5, 0.7]), ("jump", [0.2, 0.2, 0.8])]
    drawings, captions = [], []
    for name, line in places:
        r = _response(*line)
        drawings.append(_place([line] * 3))
        captions.append(f"{WORDS[lang][name]}: {_signed(r)}")
    return row(*drawings, gap=48, captions=captions)


# ---- the interior of the Example

def interior_of_example(p):
    checker = [[(i + j) % 2 for j in range(5)] for i in range(5)]
    a = canvas(5 * CELL + 16, 5 * CELL + 16)
    a.matrix(checker, at=(8, 8), cell=CELL, brackets=False, shade=1, outline=((1, 1), (3, 3), "ink"),
             fills={(i, j): _fill(v) for i, line in enumerate(checker) for j, v in enumerate(line)})
    r = [[checker[i - 1][j] + checker[i + 1][j] + checker[i][j - 1] + checker[i][j + 1] - 4 * checker[i][j]
          for j in range(1, 4)] for i in range(1, 4)]
    cells = {(i, j): _tone(v) for i, line in enumerate(r) for j, v in enumerate(line)}
    b = canvas(3 * CELL + 16, 3 * CELL + 16)
    b.matrix([[f"{v:+d}" for v in line] for line in r], at=(8, 8), cell=CELL, brackets=False, fills=cells,
             colors=cells, outline=((0, 0), (2, 2), "ink"))
    return row(a, b, gap=64, between="→")
