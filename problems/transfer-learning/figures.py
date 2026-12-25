"""The figures of transfer-learning (D-020, D-022). The problem has no variants: every function gets p = None.

Blue is what somebody else trained (the backbone, and the chalk it knows), orange what your few pictures train (the
new last layer, the hollow runes).

`borrowed`: the network of the whole problem, its shapes from the overview.
`close_together`: 15 training pictures of the sample test of step 1, those of its classes 0, 1 and 2, on the two axes
along which they differ most (principal components), once by their pixels and once by the backbone's features. The
places were computed once from gen.py with the given backbone; nothing was trained for them.
`rates`: the measurements of the page after step 2, lowest and highest of the three tests.
"""
import math

from draw import canvas, grey, row

WORDS = {
    "en": {"picture": "a picture", "backbone": "the backbone, already trained", "features": "128 features",
           "old": "200 old runes", "cut": "cut off", "new": "your 20 runes", "layer": "a new last layer",
           "pixels": "by their pixels", "by_features": "by the backbone's features",
           "rate": "learning rate of the backbone", "frozen": "frozen", "hollow": "the new hollow runes",
           "chalk": "chalk runes, afterwards"},
    "vi": {"picture": "một ảnh", "backbone": "backbone, đã huấn luyện sẵn", "features": "128 đặc trưng",
           "old": "200 rune cũ", "cut": "đã cắt bỏ", "new": "20 rune của bạn", "layer": "lớp cuối mới",
           "pixels": "theo điểm ảnh", "by_features": "theo đặc trưng của backbone",
           "rate": "tốc độ học của backbone", "frozen": "đóng băng", "hollow": "rune mới, nét rỗng",
           "chalk": "rune phấn, đo lại sau đó"},
}
DARK, CHALK = "#33373d", grey(0.88)

# strokes between points of the 3 x 3 grid, (x, y) from -1 to 1, y down: classes 0, 1 and 2 of the sample test
RUNES = [
    [((-1, -1), (-1, 0)), ((-1, 0), (-1, 1)), ((0, 0), (1, 0)), ((0, 0), (-1, 1)), ((0, 0), (1, 1)), ((1, 0), (1, 1))],
    [((-1, -1), (0, 0)), ((0, -1), (-1, 0)), ((1, -1), (0, 0)), ((-1, 0), (0, 0)), ((0, 0), (-1, 1)), ((0, 0), (0, 1))],
    [((1, -1), (0, 0)), ((-1, 0), (0, 0)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 1))],
]


def _box(f, x, y, w, h, color, opacity=0.16, width=1.6, dashed=False):
    f.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color, opacity=opacity, width=width, dashed=dashed)


def _rune(f, rune, x, y, side, reach, frame="gray"):
    """A rune in chalk on a dark square with its top left corner at (x, y)."""
    _box(f, x, y, side, side, DARK, opacity=1, width=0)
    _box(f, x, y, side, side, frame, opacity=0, width=2)
    at = lambda q: (x + side / 2 + q[0] * reach, y + side / 2 + q[1] * reach)
    for a, b in rune:
        f.segment(at(a), at(b), CHALK, width=side / 18)


def borrowed(p, lang="en"):
    """A picture, the four blocks, the 128 features, and the two last layers: the old one cut off, the new one."""
    w = WORDS[lang]
    f = canvas(640, 190)
    mid = 98
    _rune(f, RUNES[0], 10, mid - 38, 76, 21)
    f.note((48, mid + 54), w["picture"], "ink")
    f.arrow((92, mid), (118, mid), "gray", width=1.6)
    x = 126
    for size, wide in ((104, 28), (78, 38), (54, 50), (34, 64)):  # maps shrink, channels grow
        _box(f, x, mid - size / 2, wide, size, "blue")
        x += wide + 10
    f.note(((126 + x - 10) / 2, 22), w["backbone"], "blue")
    f.arrow((x - 4, mid), (x + 20, mid), "gray", width=1.6)
    bar = x + 28
    _box(f, bar, mid - 46, 12, 92, "blue", opacity=0.45)
    f.note((bar + 6, mid + 62), w["features"], "blue")
    left, wide = bar + 72, 126
    for y, color, dashed, name, under in ((mid - 44, "gray", True, "old", "cut"), (mid + 44, "orange", False, "new", "layer")):
        f.arrow((bar + 18, mid + (y - mid) * 0.35), (left - 6, y), color, width=1.6, dashed=dashed)
        _box(f, left, y - 22, wide, 44, color, opacity=0.04 if dashed else 0.08, dashed=dashed)
        f.note((left + wide / 2, y - 8), w[name], color)
        f.note((left + wide / 2, y + 9), w[under], color)
    return f


COLORS = ["green", "purple", "ink"]
BY_PIXELS = [
    [(-0.59, -0.68), (0.22, -0.43), (0.38, -0.03), (-0.79, 0.11), (-1.0, 0.49)],
    [(-0.62, -0.23), (0.1, -0.37), (0.79, 0.16), (0.19, 0.51), (0.29, -0.04)],
    [(0.59, -0.28), (-0.27, 0.11), (-0.47, 0.22), (0.69, 0.14), (0.49, 0.33)],
]
BY_FEATURES = [
    [(-0.54, 0.47), (-0.74, 0.54), (-0.54, 0.19), (-0.42, 0.13), (-0.59, 0.28)],
    [(0.66, 0.07), (0.51, -0.02), (0.6, 0.02), (1.0, 0.63), (0.55, 0.08)],
    [(-0.05, -0.44), (-0.11, -0.45), (-0.3, -0.46), (0.2, -0.47), (-0.23, -0.56)],
]


def close_together(p, lang="en"):
    """Three runes, five drawings of each: mixed up by their pixels, in three groups by their features."""
    w = WORDS[lang]
    key = canvas(64, 196)
    for k, rune in enumerate(RUNES):
        _rune(key, rune, 6, 4 + 66 * k, 52, 14, COLORS[k])
    panels = []
    for groups in (BY_PIXELS, BY_FEATURES):
        f = canvas(236, 196)
        _box(f, 2, 2, 232, 192, "gray", opacity=0.05, width=1)
        for group, color in zip(groups, COLORS):
            for x, y in group:
                f.point((118 + 100 * x, 98 - 100 * y), color=color, r=5)
        panels.append(f)
    return row(key, *panels, captions=["", w["pixels"], w["by_features"]], gap=24)


RATES = [None, 0.0001, 0.001, 0.01, 0.03, 0.1]
HOLLOW = [(81, 84), (83, 87), (89, 91), (92, 94), (88, 93), (79, 86)]
AFTERWARDS = [(98, 98), (98, 98), (97, 97), (90, 90), (61, 71), (52, 56)]


def rates(p, lang="en"):
    """Accuracy on the hollow runes, and on the chalk runes afterwards, against the backbone's learning rate."""
    w = WORDS[lang]
    left, top, unit = 60, 14, 4.4
    xs = [left + 34 if r is None else left + 130 + 110 * (math.log10(r) + 4) for r in RATES]
    up = lambda v: top + (100 - v) * unit
    right, bottom = xs[-1] + 26, up(50)
    f = canvas(right + 14, bottom + 48)
    for v in range(50, 101, 10):
        f.segment((left, up(v)), (right, up(v)), "light", width=1)
        f.note((left - 8, up(v)), f"{v}%", anchor="end")
    for x, r in zip(xs, RATES):
        f.note((x, bottom + 14), w["frozen"] if r is None else f"{r:g}" if r > 0.0001 else "0.0001")
    f.note(((xs[1] + xs[-1]) / 2, bottom + 36), w["rate"], "ink")
    for values, color in ((AFTERWARDS, "blue"), (HOLLOW, "orange")):
        middle = [(x, up((a + b) / 2)) for x, (a, b) in zip(xs, values)]
        for k, (a, b) in enumerate(zip(middle, middle[1:])):
            f.segment(a, b, color, width=1.4, dashed=k == 0)
        for x, (a, b) in zip(xs, values):  # lowest to highest of the three tests
            f.segment((x, up(a)), (x, up(b)), color, width=8)
    f.note((xs[1] + 14, up(82)), w["hollow"], "orange", anchor="start")
    f.note((xs[4] - 14, up(66)), w["chalk"], "blue", anchor="end")
    return f
