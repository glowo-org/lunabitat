"""Figure of laplacian-sharpness (D-020). The problem has no variants: the function gets p = None.

`one_edge` shows one row of pixels across an edge, sharp and blurred, and the Laplacian's response
under each pixel. Pixels are cells filled with their own grey, lightened (`grey`) so that the number
on them stays readable; green is a positive response, purple a negative one.
"""
from draw import canvas, grey, row

CELL = 36
SHARP = [0.2, 0.2, 0.2, 0.2, 0.8, 0.8, 0.8, 0.8]  # one row across a vertical edge; every row is the same

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"brightness": "brightness", "response": "response", "sharp": "sharp: variance",
           "blurred": "blurred: variance"},
    "vi": {"brightness": "độ sáng", "response": "đáp ứng", "sharp": "nét: phương sai",
           "blurred": "mờ: phương sai"},
}


def _blur(line):
    """Each pixel becomes the mean of itself and its two neighbours; the two end pixels stay."""
    inner = [(a + b + c) / 3 for a, b, c in zip(line, line[1:], line[2:])]
    return [line[0], *inner, line[-1]]


def _response(before, centre, after):
    """The response at a pixel of an image whose rows are all the same: up and down equal the centre,
    so up + down + left + right - 4 centre is left + right - 2 centre."""
    return before + after - 2 * centre


def _variance(line):
    """The variance of the responses; every row of the image gives the same ones."""
    r = [_response(*three) for three in zip(line, line[1:], line[2:])]
    mean = sum(r) / len(r)
    return sum((v - mean) ** 2 for v in r) / len(r)


def _signed(v):
    return "$0$" if abs(v) < 1e-9 else f"${'+' if v > 0 else '-'}{abs(v):.2g}$"


def _tone(v):
    return "gray" if abs(v) < 1e-9 else "green" if v > 0 else "purple"


# ---- one edge, sharp and blurred, with its responses

def _edge(line, title, words=None):
    """One row of pixels and, under each pixel that has two neighbours, its response as a bar. `words`
    names the two rows on the left."""
    left, top, base, tall = 78 if words else 8, 8, 122, 90
    f = canvas(left + CELL * len(line) + 8, 216)
    f.matrix([[f"{v:.1f}" for v in line]], at=(left, top), cell=CELL, brackets=False, shade=1,
             fills={(0, j): grey(v, dark=160) for j, v in enumerate(line)})
    f.segment((left + CELL, base), (left + CELL * (len(line) - 1), base), "gray", width=1.2)
    for j in range(1, len(line) - 1):
        r = _response(*line[j - 1:j + 2])
        x, tip = left + (j + 0.5) * CELL, base - tall * r
        if abs(r) > 1e-9:
            f.polygon([(x - 10, base), (x + 10, base), (x + 10, tip), (x - 10, tip)], _tone(r), opacity=0.35, width=1.2)
        f.note((x, tip), _signed(r), _tone(r), offset=(0, 11 if r < -1e-9 else -10))
    f.note((left + CELL * len(line) / 2, 204), f"{title} ${_variance(line):.2g}$", "ink")
    if words:
        f.note((left - 10, top + CELL / 2), words["brightness"], "ink", anchor="end")
        f.note((left - 10, base), words["response"], "ink", anchor="end")
    return f


def one_edge(p, lang="en"):
    words = WORDS[lang]
    return row(_edge(SHARP, words["sharp"], words), _edge(_blur(SHARP), words["blurred"]), gap=34)
