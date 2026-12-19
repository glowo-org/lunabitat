"""Figures of contrast-stretch (D-020). The problem has no variants: every function gets p = None.

One small image, IMAGE, runs through the page: `three_images` shows it and its two stretches, `two_lines`
its histogram with the two lines. Its values are multiples of 6, so that its percentile stretch comes out in
tenths. `percentile_of_a_list` has a list of its own, short enough to work by hand.

One colour for one role: purple is lo and hi, blue the line from grey level in to grey level out, red the
hot pixel, green what comes out for all the other pixels.
"""
import math
from collections import Counter

from draw import Chart, image, row

HOT = 252
IMAGE = [[96, 102, 96, 90, 102, 96],  # a pale T on a darker ground, 84 to 150, and one hot pixel
         [102, 138, 144, 150, 144, 102],
         [90, 96, 144, 138, 96, HOT],
         [102, 108, 150, 144, 102, 96],
         [96, 84, 138, 144, 108, 102]]
STEP = 6        # the distance between two grey levels of IMAGE
PERCENT = 5     # the p of its percentile stretch
RIGHT = 264     # where the axis of grey levels ends in `two_lines`
VALUES = [10, 20, 40, 50, 100]  # the sorted list of `percentile_of_a_list`
LIST_PERCENT = 10               # and the p read there

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"input": "input", "minmax": "min–max stretch", "percentile": "percentile stretch, $p = {p}$",
           "in": "grey level in", "out": "grey level out", "hot": "hot pixel",
           "percent": "percent of the way through the sorted list", "value": "value"},
    "vi": {"input": "ảnh vào", "minmax": "giãn min–max", "percentile": "giãn theo phân vị, $p = {p}$",
           "in": "mức xám vào", "out": "mức xám ra", "hot": "điểm ảnh nóng",
           "percent": "vị trí trong dãy đã sắp xếp (phần trăm)", "value": "giá trị"},
}


def _percentile(values, p):
    """np.percentile's default rule, written out."""
    s = sorted(values)
    at = p / 100 * (len(s) - 1)
    k = min(math.floor(at), len(s) - 2)
    return s[k] + (at - k) * (s[k + 1] - s[k])


def _ends(p):
    flat = [v for line in IMAGE for v in line]
    return _percentile(flat, p), _percentile(flat, 100 - p)


def _stretch(v, lo, hi):
    return min(1.0, max(0.0, (v - lo) / (hi - lo)))


def three_images(p, lang="en"):
    """IMAGE, its min-max stretch and its percentile stretch, as pixels with their values."""
    words = WORDS[lang]
    hot = {(i, j): "red" for i, line in enumerate(IMAGE) for j, v in enumerate(line) if v == HOT}
    stretched = [[[round(_stretch(v, *_ends(q)), 2) for v in line] for line in IMAGE] for q in (0, PERCENT)]
    return row(image(IMAGE, cell=40, full=255, colors=hot), *(image(s, cell=40, colors=hot) for s in stretched), gap=20,
               captions=[words["input"], words["minmax"], words["percentile"].format(p=PERCENT)])


def _line_chart(q, words):
    """The histogram of IMAGE (its height has no scale) under the line of the stretch with p = q."""
    lo, hi = _ends(q)
    usual = [v for line in IMAGE for v in line if v != HOT]
    top = max(usual)
    f = Chart((0, RIGHT), (0, 1.06), width=272, height=170, xticks=sorted({0, round(lo), top, HOT}), yticks=(0, 1),
              names=(words["in"], words["out"]))
    counts = Counter(v for line in IMAGE for v in line)
    levels = range(min(counts), HOT + 1, STEP)
    f.columns([0.07 * counts[v] for v in levels], start=levels[0] - STEP / 2, wide=STEP, opacity=0.4,
              colors={len(levels) - 1: "red"})
    f.mark(lo, "lo")
    f.mark(hi, "hi")
    f.curve([(0, 0), (lo, 0), (hi, 1), (RIGHT, 1)], "blue", width=2.6)
    f.note((HOT, 0.07), words["hot"], "red", offset=(-9, -5), anchor="end")
    # what comes out for all the pixels but the hot one, as a bar on the axis
    a, b = _stretch(min(usual), lo, hi), _stretch(top, lo, hi)
    f.segment((0, b), (top, b), "green", width=1.2, dashed=True)
    f.segment((0, a), (0, b), "green", width=6)
    if b < 1:
        f.note((0, b), f"{b:.2f}", "green", offset=(-8, 0), anchor="end")
    return f


def two_lines(p, lang="en"):
    """The line from grey level in to grey level out, min-max on the left and percentile on the right."""
    words = WORDS[lang]
    return row(_line_chart(0, words), _line_chart(PERCENT, words), gap=20,
               captions=[words["minmax"], words["percentile"].format(p=PERCENT)])


def percentile_of_a_list(p, lang="en"):
    """VALUES spread evenly from 0 % to 100 %, joined by straight pieces, and two percentiles read off."""
    words = WORDS[lang]
    places = [100 * k / (len(VALUES) - 1) for k in range(len(VALUES))]
    reads = (LIST_PERCENT, 100 - LIST_PERCENT)
    f = Chart((-4, 104), (0, 108), width=430, height=190, xticks=sorted([*places, *reads]),
              names=(words["percent"], words["value"]))
    f.curve(list(zip(places, VALUES)), "gray", width=1.6)
    for x, v in zip(places, VALUES):
        f.point((x, v), color="ink", r=4)
        f.note((x, v), str(v), "ink", offset=(-2, -14))
    for x in reads:
        v = _percentile(VALUES, x)
        f.segment((x, 0), (x, v), "purple", width=1.4, dashed=True)
        f.point((x, v), color="purple", r=4)
        f.note((x, v), f"{v:g}", "purple", offset=(9, 7), anchor="start")
    return f
