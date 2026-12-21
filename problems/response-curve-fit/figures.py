"""Figures of response-curve-fit (D-020). The problem has no variants: every function gets p = None.

One colour for one role on every figure: blue is a column of A that is easy to tell from the others
(and the fit through a library's QR), orange what is at risk (the columns that nearly coincide, the
small number that tells two columns apart, the normal equations), red a number that rounding has
destroyed, green and purple the two ways of writing Gram-Schmidt, gray guides and zeros.

The numbers of `kept` were measured once, on the third sample test of gen.py (2000 samples of a camera
with a toe and a shoulder), fitted with every degree from 1 to 10 and compared with a fit in 80-bit
floats. They are written out here so that the figure is the same on every machine.
"""
import math

import numpy as np

from draw import Plane, canvas

WORDS = {
    "en": {"x_axis": "pixel value $x$", "y_axis": "exposure $y$", "bundle": "$x^6$ to $x^{10}$",
           "a": "$A$", "ata": "$A^\\top A$, as float64 stores it", "r": "$R$, as float64 stores it",
           "lost": "$1 + \\epsilon^2$ is stored as 1: the two columns look the same",
           "kept": "$√2\\,\\epsilon$: the difference is still there",
           "differ": "the columns differ only here",
           "degree": "degree", "error": "largest error of the fitted curve",
           "normal": "normal equations", "classical": "Gram–Schmidt, every dot product with the column itself",
           "modified": "Gram–Schmidt, one direction off at a time", "library": "np.linalg.qr",
           "allowed": "the judge allows $10^{-7}$"},
    "vi": {"x_axis": "giá trị điểm ảnh $x$", "y_axis": "độ phơi sáng $y$", "bundle": "$x^6$ đến $x^{10}$",
           "a": "$A$", "ata": "$A^\\top A$, như float64 lưu nó", "r": "$R$, như float64 lưu nó",
           "lost": "$1 + \\epsilon^2$ được lưu thành 1: hai cột trông như nhau",
           "kept": "$√2\\,\\epsilon$: khác biệt vẫn còn đó",
           "differ": "hai cột chỉ khác nhau ở đây",
           "degree": "bậc", "error": "sai số lớn nhất của đường cong khớp",
           "normal": "hệ phương trình chuẩn", "classical": "Gram–Schmidt, mọi tích vô hướng lấy với chính cột đó",
           "modified": "Gram–Schmidt, bỏ từng hướng một", "library": "np.linalg.qr",
           "allowed": "bộ chấm cho phép $10^{-7}$"},
}

# log10 of the largest error of the fitted curve at the queries, degree 1 to 10 (see the docstring)
KEPT = {
    "normal": [-15.07, -14.62, -14.18, -13.46, -11.24, -10.59, -8.16, -7.21, -5.35, -4.49],
    "classical": [-15.22, -13.97, -13.43, -12.17, -10.70, -8.78, -6.95, -4.77, -2.66, -1.88],
    "library": [-15.02, -14.96, -14.86, -14.70, -14.14, -13.98, -12.95, -12.78, -11.58, -11.60],
    "modified": [-15.22, -14.90, -14.02, -13.67, -12.31, -11.48, -10.85, -10.41, -10.36, -9.36],
}


def _words(lang):
    return WORDS.get(lang, WORDS["en"])


def _curve(f, points, colour, width=1.8):
    """A line through the points, as one shape: there and back along itself, with nothing filled."""
    f.polygon(list(points) + list(points)[-2:0:-1], colour, opacity=0, width=width)


def _guide(f, a, b, colour="#e8eaee", width=1):
    """A line of the grid or the frame, in the layer of the curves: what is drawn later lies above it.
    `segment` would draw it over the curves and cut notches into them."""
    f.polygon([a, b], colour, opacity=0, width=width)


def _frame(f, words, y_name=None):
    """The unit square with a light grid, 0, 0.5 and 1 written on both sides, and the axes named."""
    for k in (0.25, 0.5, 0.75):
        _guide(f, (k, 0), (k, 1))
        _guide(f, (0, k), (1, k))
    for a, b in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))):
        _guide(f, a, b, "gray", width=1.2)
    for v in (0, 0.5, 1):
        f.note((v, 0), f"{v:g}", "gray", offset=(0, 14))
        f.note((0, v), f"{v:g}", "gray", offset=(-8, 0), anchor="end")
    f.note((0.75, 0), words["x_axis"], "gray", offset=(0, 14))
    if y_name:
        f.note((0, 1), y_name, "gray", offset=(8, -13), anchor="start")


# ---- the opening: samples of one camera and the curve through them

def samples(p, lang="en"):
    """Forty samples of a camera that squeezes its shadows and its highlights (made up for the figure:
    a fixed curve, the samples off it by a seeded noise of 0.02), and the polynomial of degree 9 fitted to them."""
    words = _words(lang)
    a, count = 0.02, 40
    rng = np.random.default_rng(60)
    x = (np.arange(count) + 0.5 + rng.uniform(-0.35, 0.35, count)) / count
    y = 0.5 + np.log((x + a) / (1 - x + a)) / (2 * math.log((1 + a) / a))
    y = y + rng.normal(0, 0.02, count)
    fit = np.polynomial.Chebyshev.fit(x, y, 9, domain=[0, 1])
    f = Plane(x=(0, 1), y=(-0.04, 1.04), scale=300, pad=34)
    _frame(f, words, words["y_axis"])
    lo, hi = float(x.min()), float(x.max())
    grid = [lo + (hi - lo) * t / 120 for t in range(121)]
    _curve(f, [(t, float(fit(t))) for t in grid], "green", width=2.2)
    for u, v in zip(x, y):
        f.point((float(u), float(v)), color="ink", r=2.6)
    return f


# ---- the columns of A as curves

def powers(p, lang="en"):
    """1, x, ..., x^10 on [0, 1]. The low powers (blue) are easy to tell apart; from x^6 on (orange)
    the curves nearly lie on each other, and so do the columns of A that sample them."""
    words = _words(lang)
    f = Plane(x=(0, 1), y=(0, 1), scale=330, pad=34)
    _frame(f, words)
    steps = 80
    for k in range(10, -1, -1):
        pts = [(t / steps, (t / steps) ** k) for t in range(steps + 1)]
        _curve(f, pts, "orange" if k >= 6 else "blue", width=1.6 if k >= 6 else 2)
    # the first four are named, each left of its curve at a height where the next curve is far enough;
    # x^4 and x^5 stand too close for a name, the caption counts them
    f.label((0.12, 1), "1", "blue", offset=(0, -12))
    for k, height, offset in ((1, 0.44, (-14, -10)), (2, 0.33, (-15, -8)), (3, 0.19, (-12, -7))):
        f.label((height ** (1 / k), height), f"x^{k}" if k > 1 else "x", "blue", offset=offset)
    f.note((0.885, 0.045), words["bundle"], "orange", anchor="middle")
    f.segment((0.885, 0.07), (0.87, 0.30), "orange", width=1)
    return f


# ---- what squaring does: two columns that differ by epsilon

def squared(p, lang="en"):
    """A with the columns (1, eps, 0) and (1, 0, eps), eps = 1e-8. Top: A^T A as float64 stores it,
    four ones, the difference gone. Bottom: R as float64 stores it, with eps still in its corner."""
    words = _words(lang)
    cw, ch = 86, 32
    f = canvas(610, 250)
    # A, on the left, halfway down
    ax, ay = 34, 76
    f.note((ax + cw, ay - 16), words["a"], "ink")
    f.matrix([["1", "1"], ["\\epsilon", "0"], ["0", "\\epsilon"]], at=(ax, ay), cell=(cw, ch),
             fills={(1, 0): "orange", (2, 1): "orange", (1, 1): "gray", (2, 0): "gray"},
             colors={(1, 0): "orange", (2, 1): "orange"}, dim=[(1, 1), (2, 0)])
    f.note((ax + cw, ay + 3 * ch + 16), words["differ"], "orange")
    # two arrows to the right
    mx = ax + 2 * cw + 24
    top, bottom = 34, 164
    f.arrow((mx, ay + 1.5 * ch - 14), (mx + 58, top + ch), "gray", width=1.6)
    f.arrow((mx, ay + 1.5 * ch + 14), (mx + 58, bottom + ch), "gray", width=1.6)
    rx = mx + 76
    # A^T A as stored: every entry 1
    f.note((rx, top - 16), words["ata"], "ink", anchor="start")
    f.matrix([["1", "1"], ["1", "1"]], at=(rx, top), cell=(cw, ch),
             fills={(0, 0): "red", (1, 1): "red"}, colors={(0, 0): "red", (1, 1): "red"})
    f.note((rx, top + 2 * ch + 16), words["lost"], "red", anchor="start")
    # R as stored: epsilon survives in the corner
    f.note((rx, bottom - 16), words["r"], "ink", anchor="start")
    f.matrix([["1", "1"], ["0", "1.41 \\cdot 10^{-8}"]], at=(rx, bottom), cell=(cw, ch),
             fills={(1, 1): "orange", (1, 0): "gray"}, colors={(1, 1): "orange"}, dim=[(1, 0)], strong=[(1, 1)])
    f.note((rx, bottom + 2 * ch + 16), words["kept"], "orange", anchor="start")
    return f


# ---- how much of the answer each way keeps, degree by degree

def kept(p, lang="en"):
    """The largest error of the fitted curve against the degree, on a log scale, for four ways of
    solving the same fit, with the line the judge draws at 1e-7."""
    words = _words(lang)
    left, top, dx, dy = 64, 34, 36, 15      # pixels per degree and per power of ten
    lo, hi = -16, 0
    width, height = 9 * dx, (hi - lo) * dy
    f = canvas(left + width + 330, top + height + 46)

    def at(degree, log):
        return left + (degree - 1) * dx, top + (hi - log) * dy

    for e in range(lo, hi + 1, 2):
        _guide(f, at(1, e), at(10, e))
    for e in range(lo, hi + 1, 4):
        f.label((left - 10, at(1, e)[1]), "1" if e == 0 else f"10^{{{e}}}", "gray", anchor="end")
    for d in range(1, 11):
        f.segment(at(d, lo), (at(d, lo)[0], at(d, lo)[1] + 4), "gray", width=1)
        f.note((at(d, lo)[0], at(d, lo)[1] + 15), str(d), "gray")
    f.segment(at(1, lo), at(10, lo), "gray", width=1.2)
    f.segment(at(1, lo), at(1, hi), "gray", width=1.2)
    f.note((left + width / 2, top + height + 36), words["degree"], "gray")
    f.note((left - 34, top - 20), words["error"], "gray", anchor="start")
    # the judge's line
    f.segment(at(1, -7), at(10, -7), "ink", width=1.2, dashed=True)
    f.note((at(1, -7)[0] + 6, at(1, -7)[1] - 9), words["allowed"], "ink", anchor="start")
    for name, colour in (("library", "blue"), ("modified", "green"), ("normal", "orange"), ("classical", "purple")):
        pts = [at(d + 1, v) for d, v in enumerate(KEPT[name])]
        _curve(f, pts, colour, width=2)
        for q in pts:
            f.point(q, color=colour, r=2.4)
        f.note((pts[-1][0] + 12, pts[-1][1]), words[name], colour, anchor="start")
    return f
