"""Figures of histogram-equalization (D-020). The problem has no variants: every function gets p = None.

One small image, IMAGE, runs through the page: a dark room with a lamp. `three_images` shows it after a straight
stretch and after equalization, `staircase` counts its pixels, `curve_and_result` turns the count into grey levels.
Its counts are chosen so that N - cdf_min = 17, which divides 255: every output is exact, nothing is rounded.

One colour for one role: grey is the input's pixels, blue the CDF (the curve from grey level in to grey level out),
purple cdf_min, green what comes out.
"""
from collections import Counter

from draw import Chart, image, row

IMAGE = [[60, 60, 80, 180, 180],
         [40, 60, 80, 100, 180],
         [40, 60, 60, 80, 100],
         [40, 60, 60, 80, 80]]
FLAT = [v for line in IMAGE for v in line]
COUNTS = sorted(Counter(FLAT).items())  # (grey level, how many pixels have it), darkest first
N = len(FLAT)
CDF = [(v, sum(c for u, c in COUNTS if u <= v)) for v, _ in COUNTS]  # at the levels the image has
CDF_MIN = CDF[0][1]
WIDE = 10  # how wide a column is drawn, in grey levels

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"input": "input", "straight": "straight stretch", "equalized": "histogram equalization",
           "level": "grey level", "in": "grey level in", "out": "grey level out", "pixels": "pixels",
           "curve": "the curve", "result": "histogram of the output"},
    "vi": {"input": "ảnh vào", "straight": "giãn theo đường thẳng", "equalized": "cân bằng histogram",
           "level": "mức xám", "in": "mức xám vào", "out": "mức xám ra", "pixels": "số điểm ảnh",
           "curve": "đường cong", "result": "histogram của ảnh ra"},
}


def _out(v):
    """The grey level that comes out for level v: the formula of the page, rounding halves up."""
    return int((dict(CDF)[v] - CDF_MIN) / (N - CDF_MIN) * 255 + 0.5)


def _straight(v):
    lo, hi = min(FLAT), max(FLAT)
    return int((v - lo) / (hi - lo) * 255 + 0.5)


def _stairs(height, start=0):
    """The corners of the staircase: flat between two levels, up at each level; `height` scales a count."""
    points, h = [] if start is None else [(0, start)], start
    for v, c in CDF:
        if h is not None:
            points.append((v, h))
        h = height(v, c)
        points.append((v, h))
    return [*points, (255, h)]


def _columns(f, counts, color, opacity):
    for v, c in counts:
        f.columns([c], start=v - WIDE / 2, wide=WIDE, color=color, opacity=opacity)


def three_images(p, lang="en"):
    """IMAGE, stretched by a straight line from its darkest to its brightest level, and equalized."""
    words = WORDS[lang]
    return row(*(image([[g(v) for v in line] for line in IMAGE], cell=40, full=255) for g in (int, _straight, _out)),
               gap=24, captions=[words["input"], words["straight"], words["equalized"]])


def staircase(p, lang="en"):
    """The histogram of IMAGE and, in the same unit, its CDF: each step is as high as the column under it."""
    words = WORDS[lang]
    f = Chart((0, 255), (0, N + 1), width=430, height=190, xticks=[0, *(v for v, _ in COUNTS), 255], yticks=(0, 5, 10, 15, N),
              names=(words["level"], words["pixels"]))
    _columns(f, COUNTS, "gray", 0.45)
    f.curve(_stairs(lambda v, c: c), "blue", width=2.4)
    before = 0
    for (v, c), (_, n) in zip(CDF, COUNTS):
        if before:
            f.note((v, (before + c) / 2), f"+{n}", "gray", offset=(12, 0), anchor="start")
        f.note((v, c), str(c), "purple" if c == CDF_MIN else "blue", offset=(-6, -8), anchor="end")
        before = c
    return f


def curve_and_result(p, lang="en"):
    """Left: the staircase with cdf_min taken away and its top at 255, beside the straight line. Right: the
    columns of the histogram where the curve sends them."""
    words = WORDS[lang]
    outs = [(_out(v), c) for v, c in COUNTS]
    size = dict(width=272, height=200)
    f = Chart((0, 255), (0, 262), xticks=[0, *(v for v, _ in COUNTS), 255], yticks=[u for u, _ in outs],
              names=(words["in"], words["out"]), **size)
    lo, hi = min(FLAT), max(FLAT)
    f.segment((lo, 0), (hi, 255), "gray", width=1.4, dashed=True)
    f.note(((lo + hi) / 2, 127.5), words["straight"], "gray", offset=(9, 10), anchor="start")
    f.curve(_stairs(lambda v, c: _out(v), None), "blue", width=2.4)
    for v, _ in COUNTS:
        f.segment((0, _out(v)), (v, _out(v)), "green", width=1, dashed=True)
        f.point((v, _out(v)), color="green", r=3.6)
    g = Chart((-6, 261), (0, 8), xticks=[u for u, _ in outs], yticks=(0, *sorted({c for _, c in COUNTS})),
              names=(words["out"], words["pixels"]), **size)
    _columns(g, outs, "green", 0.6)
    return row(f, g, gap=20, captions=[words["curve"], words["result"]])
