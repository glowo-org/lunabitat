"""Figures of contrast-stretch (D-020). The problem has no variants: every function gets p = None.

`hot_pixel`, `ranges` and `stretch_line` all show one small photo, SCENE: 14 x 10 grey levels between
91 and 129 on the usual scale from 0 (black) to 255 (white), with one hot pixel at 255. Its stretch
uses the percentiles PERCENT and 100 - PERCENT. `between_positions` has five numbers of its own.

One colour for one role: blue is lo, orange is hi, green the percentile stretch, red the hot pixel,
gray the min-max stretch and the guides. The pixels of the photo are drawn in their own greys.
"""
from draw import canvas, rgb, row

HOT = (2, 11)  # row and column of the hot pixel, in the sky
PERCENT = 2    # p of the stretch of the photo


# The words drawn inside the figures, by the page's language (D-021); lo, hi, min and max stay as they are.
WORDS = {
    "en": {"photo": "the photo", "minmax": "min–max stretch", "percentile": "percentile stretch", "hot": "hot pixel",
           "without": "without the hot pixel", "with": "with the hot pixel", "in": "grey level in", "out": "value out",
           "position": "position in sorted order", "value": "value"},
    "vi": {"photo": "ảnh chụp", "minmax": "kéo giãn min–max", "percentile": "kéo giãn theo phân vị", "hot": "pixel nóng",
           "without": "không có pixel nóng", "with": "có pixel nóng", "in": "mức xám vào", "out": "giá trị ra",
           "position": "vị trí sau khi sắp xếp", "value": "giá trị"},
}


def _scene(hot=True):
    """A house under a pale sky, in dull light: rows of grey levels."""
    picture = ["ssssssssssssss",
               "ssssssssssssss",
               "ssssrrrrssssss",
               "sssrrrrrrsssss",
               "ssrrrrrrrrssss",
               "ssswwwwwwsssss",
               "ssswlwwdwsssss",
               "ssswwwwdwsssss",
               "gggggggdgggggg",
               "gggggggggggggg"]
    level = {"s": 124, "r": 96, "w": 114, "l": 127, "d": 91, "g": 104}
    # a sky a little darker towards the ground, and two or three levels of noise everywhere
    rows = [[level[c] - (i if c == "s" else 0) + (3 * i + 5 * j + i * j) % 3 for j, c in enumerate(line)]
            for i, line in enumerate(picture)]
    if hot:
        rows[HOT[0]][HOT[1]] = 255
    return rows


def _percentile(values, p):
    """The value at position (N - 1) p / 100 of the sorted values, read between two of them if need be."""
    v = sorted(values)
    at = (len(v) - 1) * p / 100
    k = min(int(at), len(v) - 2)
    return v[k] + (at - k) * (v[k + 1] - v[k])


def _flat(rows):
    return [v for line in rows for v in line]


def _ends(rows):
    """min, max, lo and hi of the photo."""
    v = _flat(rows)
    return min(v), max(v), _percentile(v, PERCENT), _percentile(v, 100 - PERCENT)


# ---- the photo, and what the two stretches make of it

def _photo(rows, a, b, cell=16):
    """The photo with a drawn black, b drawn white, and what is outside clipped."""
    f = canvas(len(rows[0]) * cell + 8, len(rows) * cell + 8)
    for i, line in enumerate(rows):
        for j, v in enumerate(line):
            x, y = 4 + j * cell, 4 + i * cell
            fill = rgb([v - a] * 3, b - a)
            # a hair larger than the cell, so that no seam shows between two pixels
            f.polygon([(x, y), (x + cell + 0.4, y), (x + cell + 0.4, y + cell + 0.4), (x, y + cell + 0.4)], fill,
                      opacity=1, stroke=False)
    x, y = 4 + HOT[1] * cell, 4 + HOT[0] * cell
    f.polygon([(x - 2, y - 2), (x + cell + 2, y - 2), (x + cell + 2, y + cell + 2), (x - 2, y + cell + 2)], "red",
              opacity=0, width=2)
    return f


def hot_pixel(p, lang="en"):
    words = WORDS[lang]
    rows = _scene()
    low, high, lo, hi = _ends(rows)
    return row(_photo(rows, 0, 255), _photo(rows, low, high), _photo(rows, lo, hi), gap=24,
               captions=[words["photo"], words["minmax"], words["percentile"]])


# ---- the histogram, with the two ranges over it

LEFT, PER_LEVEL = 24, 2.5  # pixels: where grey level 0 stands, and the width of one level
BIN = 3                    # grey levels in one bar of the histogram


def _x(v):
    return LEFT + v * PER_LEVEL


def _histogram(f, rows, base, tall=64, hot_label=None):
    """The bars of the photo's histogram on the line y = base; the hot pixel's own bar in red,
    with the name `hot_label` over it if given."""
    counts = {}
    for v in _flat(rows):
        counts[v // BIN] = counts.get(v // BIN, 0) + 1
    most = max(counts.values())
    for k, n in counts.items():
        a, b = _x(k * BIN - 0.5) + 0.5, _x((k + 1) * BIN - 0.5) - 0.5
        hot = k * BIN > 200
        if hot:
            a, b = _x(255) - 3.5, _x(255) + 3.5  # on its level, 255
        h = max(n / most * tall, 5)
        f.polygon([(a, base), (b, base), (b, base - h), (a, base - h)], "red" if hot else "#9ca3af", opacity=1, stroke=False)
        if hot and hot_label:
            f.note(((a + b) / 2, base - h), hot_label, "red", offset=(4, -11), anchor="end")


def _levels(f, base):
    """The axis of grey levels, with its numbers."""
    f.segment((_x(0), base), (_x(255), base), "gray", width=1.2)
    for v in (0, 50, 100, 150, 200, 255):
        f.segment((_x(v), base), (_x(v), base + 4), "gray", width=1.2)
        f.note((_x(v), base), str(v), offset=(0, 14))


def _range(f, a, b, y, left, right, colours, ink):
    """A bar from a to b with an end mark and a name at each end."""
    f.segment((_x(a), y), (_x(b), y), ink, width=2)
    for v, name, colour, side in ((a, left, colours[0], -1), (b, right, colours[1], 1)):
        f.segment((_x(v), y - 5), (_x(v), y + 5), colour, width=2.4)
        f.note((_x(v), y), name, colour, offset=(7 * side, 0), anchor="end" if side < 0 else "start")


def ranges(p, lang="en"):
    words = WORDS[lang]
    f = canvas(_x(255) + 44, 318)
    for top, hot, title in ((0, False, words["without"]), (162, True, words["with"])):
        rows = _scene(hot)
        low, high, lo, hi = _ends(rows)
        base = top + 128
        f.note((_x(0), top + 12), title, "ink", anchor="start")
        _range(f, low, high, top + 22, "min", "max", ("gray", "gray"), "gray")
        _range(f, lo, hi, top + 44, "lo", "hi", ("blue", "orange"), "green")
        _histogram(f, rows, base, hot_label=words["hot"])
        _levels(f, base)
    return f


# ---- the two stretches as graphs: grey level in, value out

def stretch_line(p, lang="en"):
    words = WORDS[lang]
    rows = _scene()
    low, high, lo, hi = _ends(rows)
    base, tall = 190, 150
    f = canvas(_x(255) + 44, 246)
    y = lambda out: base - out * tall
    _histogram(f, rows, base, tall=44)
    _levels(f, base)
    f.note((_x(127.5), base), words["in"], "ink", offset=(0, 38))
    for out in (0, 1):
        f.note((_x(0), y(out)), str(out), offset=(-8, 0), anchor="end")
    f.note((_x(0), y(1)), words["out"], "ink", offset=(0, -22), anchor="start")
    f.segment((_x(0), y(0)), (_x(0), y(1)), "gray", width=1.2)
    f.segment((_x(0), y(1)), (_x(255), y(1)), "light", width=1)
    f.segment((_x(low), y(0)), (_x(high), y(1)), "gray", width=1.8, dashed=True)
    f.segment((_x(low), base), (_x(low), base + 8), "gray", width=1.8)  # where it starts: lo's dot hides it
    f.note((_x(low), base), "min", offset=(4, 14), anchor="end")
    f.note((_x(195), y((195 - low) / (high - low))), words["minmax"], offset=(8, 12), anchor="start")
    for a, b in (((0, 0), (lo, 0)), ((lo, 0), (hi, 1)), ((hi, 1), (255, 1))):
        f.segment((_x(a[0]), y(a[1])), (_x(b[0]), y(b[1])), "green", width=2.8)
    f.note((_x(hi), y(1)), words["percentile"], "green", offset=(30, -13), anchor="start")
    f.segment((_x(hi), y(0)), (_x(hi), y(1)), "orange", width=1.2, dashed=True)
    f.point((_x(lo), y(0)), color="blue", r=4.2)
    f.point((_x(hi), y(1)), color="orange", r=4.2)
    f.note((_x(lo), y(0)), "lo", "blue", offset=(-10, -14), anchor="end")
    f.note((_x(hi), y(1)), "hi", "orange", offset=(0, -14))
    return f


# ---- a percentile between two sorted values

FIVE = [2, 4, 7, 8, 12]  # sorted
TENTH = 10               # its percentiles: positions 0.4 and 3.6


def between_positions(p, lang="en"):
    words = WORDS[lang]
    n = len(FIVE)
    left, base, step, unit = 64, 190, 88, 13
    f = canvas(left + (n - 1) * step + 60, 246)
    at = lambda k, v: (left + 20 + k * step, base - v * unit)
    f.segment((left - 10, base), (at(n - 1, 0)[0] + 24, base), "gray", width=1.2)
    f.segment((left - 10, base), (left - 10, base - 13 * unit), "gray", width=1.2)
    for k in range(n):
        f.segment(at(k, 0), (at(k, 0)[0], base + 4), "gray", width=1.2)
        f.note(at(k, 0), str(k), offset=(0, 14))
    f.note(at((n - 1) / 2, 0), words["position"], "ink", offset=(0, 38))
    f.note((left - 10, base - 13 * unit), words["value"], "ink", offset=(0, -12))
    for k in range(n - 1):
        f.segment(at(k, FIVE[k]), at(k + 1, FIVE[k + 1]), "light", width=1.6)
    for k, v in enumerate(FIVE):
        f.point(at(k, v), color="gray", r=4)
        f.note(at(k, v), str(v), "ink", offset=(8, 13), anchor="start")
    for q, colour in ((TENTH, "blue"), (100 - TENTH, "orange")):
        pos, value = (n - 1) * q / 100, _percentile(FIVE, q)
        spot = at(pos, value)
        f.segment(at(pos, 0), spot, colour, width=1.4, dashed=True)
        f.segment(spot, (left - 10, spot[1]), colour, width=1.4, dashed=True)
        f.point(spot, color=colour, r=4.2)
        f.note((left - 10, spot[1]), f"{value:g}", colour, offset=(-7, 0), anchor="end")
        f.note(at(pos, 0), f"{pos:g}", colour, offset=(0, 14))
    return f
