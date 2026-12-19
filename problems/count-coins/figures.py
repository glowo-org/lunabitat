"""Figures of count-coins (D-020). The problem has no variants: every function gets p = None.

Both figures show one image, made by gen.py's `scene` from a seed no test uses. Red is the line across
it and the brightness along that line, and nothing else; in the masks a colour only tells one connected
component from the next. The thresholds of the masks are written nowhere, and the chart has no tick
between 0 and 1: the choice is the learner's. If `scene` in gen.py changes, choose SEED, ROW and the
places of the names again, and check the numbers in problem.md.
"""
import importlib.util
from pathlib import Path

import numpy as np
from draw import Chart, canvas, row

SEED, H, W = 29787, 128, 200
ROW = 105  # the line: it crosses two coins and a crumb
THRESHOLDS = [("low", 0.27), ("between", 0.5), ("high", 0.79)]
PIECES = ["#60a5fa", "#fb923c", "#4ade80", "#c084fc", "#facc15", "#2dd4bf", "#f9a8d4", "#a3a3a3"]

# The words drawn inside the figures, by the page's language (D-021).
WORDS = {
    "en": {"coin": "coin", "crumb": "crumb", "table": "table", "darker": "darker side", "brighter": "brighter side",
           "x": "column", "y": "brightness",
           "low": "threshold too low", "between": "in between", "high": "threshold too high",
           "components": "{} components"},
    "vi": {"coin": "đồng xu", "crumb": "vụn bánh", "table": "mặt bàn", "darker": "phía tối hơn", "brighter": "phía sáng hơn",
           "x": "cột", "y": "độ sáng",
           "low": "ngưỡng quá thấp", "between": "ở khoảng giữa", "high": "ngưỡng quá cao",
           "components": "{} thành phần liên thông"},
}


def _scene():
    """The image and its number of coins."""
    spec = importlib.util.spec_from_file_location("count_coins_gen", Path(__file__).with_name("gen.py"))
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    return gen.scene(np.random.default_rng(SEED), H, W)


def _components(mask):
    """The 4-connected components of a mask, each a list of pixels (i, j), the largest first."""
    left = {(int(i), int(j)) for i, j in zip(*np.nonzero(mask))}
    found = []
    while left:
        piece = [left.pop()]
        for i, j in piece:  # grows while it is read
            for q in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if q in left:
                    left.remove(q)
                    piece.append(q)
        found.append(piece)
    return sorted(found, key=lambda c: (-len(c), min(c)))


def scene_and_line(p, lang="en"):
    """The scene with its parts named, and under it, column below column, the brightness along one row."""
    words = WORDS[lang]
    img, _ = _scene()
    cell = 2.4
    chart = Chart((0, W), (0, 1), width=W * cell, height=130, xticks=(0, 50, 100, 150, 200), yticks=(0, 1),
                  names=(words["x"], words["y"]))
    line = img[ROW]
    chart.curve([(j + 0.5, float(v)) for j, v in enumerate(line)], "red", width=1.5)
    left, top = chart._margins[0], 24
    f = canvas(chart.width, top + H * cell + 8 + chart.height)
    x0, y0, x1, y1 = f.photo(img, at=(left, top), cell=cell)
    f.note((x0, 11), words["darker"], "gray", anchor="start")
    f.note((x1, 11), words["brighter"], "gray", anchor="end")
    y = y0 + (ROW + 0.5) * cell
    f.segment((x0, y), (x1, y), "red", width=1.5)
    f._add(2, f'<g transform="translate(0 {y1 + 8:.1f})">{chart.body()}</g>')

    # names over what the line crosses, in the picture and in the chart
    over = _components(img > 0.5)
    for name, at in (("coin", 35), ("crumb", 63), ("coin", 110), ("table", 165)):
        piece = next((c for c in over if (ROW, at) in c), [(ROW, at)])
        x = x0 + (sum(j for _, j in piece) / len(piece) + 0.5) * cell
        f.note((x, y - 15), words[name], "ink")  # just above the line
        level = max(line[max(0, at - 8):at + 8])
        f.note((x, y1 + 8 + chart.px((0, level))[1] - 12), words[name], "ink")
    return f


def three_masks(p, lang="en"):
    """The same scene after three thresholds, each connected component in a colour."""
    words = WORDS[lang]
    img, _ = _scene()
    drawings, captions = [], []
    for name, t in THRESHOLDS:
        pieces = _components(img > t)
        shown = np.zeros((H, W, 3))
        for k, piece in enumerate(pieces):
            c = PIECES[k % len(PIECES)]
            shown[tuple(zip(*piece))] = [int(c[a:a + 2], 16) / 255 for a in (1, 3, 5)]
        f = canvas(W * 1.2 + 4, H * 1.2 + 24)
        f.label((W * 0.6 + 2, 10), words[name], "ink", upright=True)
        f.photo(shown, at=(2, 22), cell=1.2)
        drawings.append(f)
        captions.append(words["components"].format(len(pieces)))
    return row(*drawings, captions=captions, gap=16)
