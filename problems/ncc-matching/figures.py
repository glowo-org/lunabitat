"""The figure of ncc-matching (D-020, D-022). The problem has no variants: the function gets p = None.

`shadow_or_dull` compares a 3 x 3 template (blue) with two windows: its darker copy with less contrast (green, the
right place) and a dull window with the template's own mean (orange, the wrong one). The scores come from
the formulas of the page; the one each measure picks has the colour of its window. The greys are the
brightness of the pixels.
"""
from math import sqrt

from draw import canvas, grey

TEMPLATE = [[0.8, 1.0, 0.8],
            [0.2, 0.8, 0.2],
            [0.2, 1.0, 0.4]]
GAIN, OFFSET = 0.5, -0.1
COPY = [[round(GAIN * v + OFFSET, 6) for v in line] for line in TEMPLATE]
DULL = [[0.6, 0.5, 0.6],
        [0.7, 0.6, 0.6],
        [0.6, 0.7, 0.5]]

# The words drawn inside the figure, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"template": "template $T$", "copy": "in the shade: $0.5 · T − 0.1$", "dull": "a dull window",
           "mean": "mean", "ssd": "SSD (smallest wins)", "zncc": "ZNCC (largest wins)"},
    "vi": {"template": "mẫu $T$", "copy": "trong bóng râm: $0.5 · T − 0.1$", "dull": "cửa sổ gần như đều màu",
           "mean": "trung bình", "ssd": "SSD (chọn nhỏ nhất)", "zncc": "ZNCC (chọn lớn nhất)"},
}


def _mean(a):
    return sum(map(sum, a)) / 9


def _dot(a, b):
    return sum(u * v for r, s in zip(a, b) for u, v in zip(r, s))


def _ssd(a, b):
    return sum((u - v) ** 2 for r, s in zip(a, b) for u, v in zip(r, s))


def _zncc(a, b):
    a, b = ([[v - _mean(m) for v in line] for line in m] for m in (a, b))
    return _dot(a, b) / sqrt(_dot(a, a) * _dot(b, b))


def _number(v, digits):
    return f"{v:.{digits}f}".replace("-", "−")


def shadow_or_dull(p, lang="en"):
    """The template and the two windows; under each its mean, under the windows SSD and ZNCC."""
    words, cell, top = WORDS[lang], 38, 26
    side = 3 * cell
    f = canvas(620, 236)
    lefts = {"template": 32, "copy": 254, "dull": 464}
    grids = {"template": (TEMPLATE, "blue"), "copy": (COPY, "green"), "dull": (DULL, "orange")}
    for name, (values, colour) in grids.items():
        x0, x1, y1 = lefts[name], lefts[name] + side, top + side
        fills = {(i, j): grey(v) for i, line in enumerate(values) for j, v in enumerate(line)}
        f.matrix([[f"{v:.1f}" for v in line] for line in values], at=(x0, top), cell=cell, brackets=False, shade=1, fills=fills)
        corners = [(x0, top), (x1, top), (x1, y1), (x0, y1)]
        for a, b in zip(corners, corners[1:] + corners[:1]):
            f.segment(a, b, colour, width=3)
        middle = (x0 + x1) / 2
        f.note((middle, 12), words[name], "ink")
        f.note((middle, y1 + 18), f"{words['mean']} {_mean(values):.1f}", "ink")
    for y, key, score, best, digits in ((188, "ssd", _ssd, min, 2), (216, "zncc", _zncc, max, 2)):
        scores = {name: score(grids[name][0], TEMPLATE) for name in ("copy", "dull")}
        winner = best(scores, key=scores.get)
        f.note((lefts["template"] + side / 2, y), words[key], "ink")
        for name, v in scores.items():
            f.label((lefts[name] + side / 2, y), _number(v, digits), grids[name][1] if name == winner else "gray", upright=True)
    return f
