"""Figures of response-curve-fit (D-020). The problem has no variants: every function gets p = None.

One colour for one role on both figures: orange is what is at risk (the small number that tells two
columns apart, the normal equations), red a number that rounding has destroyed, blue the fit through
Q and R, gray guides and zeros.

The numbers of `kept` were measured once, on the third sample test of gen.py (2000 samples of a camera
with a toe and a shoulder), fitted with every degree from 1 to 10 and compared with a fit in 80-bit
floats. They are written out here so that the figure is the same on every machine.
"""
from draw import canvas

WORDS = {
    "en": {"a": "$A$", "ata": "$A^\\top A$, as float64 stores it", "r": "$R$, as float64 stores it",
           "lost": "$1 + \\epsilon^2$ is stored as 1: the two columns look the same",
           "kept": "$√2\\,\\epsilon$: the difference is still there",
           "differ": "the columns differ only here",
           "degree": "degree", "error": "largest error of the fitted curve",
           "normal": "normal equations", "library": "$Q$ and $R$, from np.linalg.qr",
           "allowed": "the judge allows $10^{-7}$"},
    "vi": {"a": "$A$", "ata": "$A^\\top A$, lưu bằng float64", "r": "$R$, lưu bằng float64",
           "lost": "$1 + \\epsilon^2$ được lưu thành 1: hai cột giờ giống hệt nhau",
           "kept": "$√2\\,\\epsilon$: khác biệt vẫn còn",
           "differ": "hai cột chỉ khác nhau ở đây",
           "degree": "bậc", "error": "sai số lớn nhất của đường cong khớp được",
           "normal": "hệ phương trình chuẩn", "library": "$Q$ và $R$, từ np.linalg.qr",
           "allowed": "bộ chấm cho phép $10^{-7}$"},
}

# log10 of the largest error of the fitted curve at the queries, degree 1 to 10 (see the docstring)
KEPT = {
    "normal": [-15.07, -14.62, -14.18, -13.46, -11.24, -10.59, -8.16, -7.21, -5.35, -4.49],
    "library": [-15.02, -14.96, -14.86, -14.70, -14.14, -13.98, -12.95, -12.78, -11.58, -11.60],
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
    """The largest error of the fitted curve against the degree, on a log scale, for two ways of
    solving the same fit, with the line the judge draws at 1e-7."""
    words = _words(lang)
    left, top, dx, dy = 64, 34, 42, 20      # pixels per degree and per power of ten
    lo, hi = -16, -4
    width, height = 9 * dx, (hi - lo) * dy
    f = canvas(left + width + 200, top + height + 46)

    def at(degree, log):
        return left + (degree - 1) * dx, top + (hi - log) * dy

    for e in range(lo, hi + 1, 2):
        _guide(f, at(1, e), at(10, e))
    for e in range(lo, hi + 1, 4):
        f.label((left - 10, at(1, e)[1]), f"10^{{{e}}}", "gray", anchor="end")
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
    for name, colour in (("library", "blue"), ("normal", "orange")):
        pts = [at(d + 1, v) for d, v in enumerate(KEPT[name])]
        _curve(f, pts, colour, width=2)
        for q in pts:
            f.point(q, color=colour, r=2.4)
        f.note((pts[-1][0] + 12, pts[-1][1]), words[name], colour, anchor="start")
    return f
