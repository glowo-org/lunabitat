"""Figure of contrast-stretch (D-020). The problem has no variants: the function gets p = None.

`hot_pixel` shows one small photo, `_scene`: 14 x 10 grey levels between 91 and 129 on the usual scale
from 0 (black) to 255 (white), with one hot pixel at 255. Its stretch uses the percentiles PERCENT
and 100 - PERCENT. The pixels are drawn in their own greys; red frames the hot pixel.
"""
from draw import canvas, rgb, row

HOT = (2, 11)  # row and column of the hot pixel, in the sky
PERCENT = 2    # p of the stretch of the photo


# The words drawn inside the figures, by the page's language (D-021); the stretches keep their English names.
WORDS = {
    "en": {"photo": "the photo"},
    "vi": {"photo": "ảnh gốc"},
}


def _scene():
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
    """The photo with a drawn black, b drawn white, and what is outside clipped, in a thin frame."""
    f = canvas(len(rows[0]) * cell + 8, len(rows) * cell + 8)
    for i, line in enumerate(rows):
        for j, v in enumerate(line):
            x, y = 4 + j * cell, 4 + i * cell
            fill = rgb([v - a] * 3, b - a)
            # a hair larger than the cell, so that no seam shows between two pixels
            f.polygon([(x, y), (x + cell + 0.4, y), (x + cell + 0.4, y + cell + 0.4), (x, y + cell + 0.4)], fill,
                      opacity=1, stroke=False)
    x, y = 4 + len(rows[0]) * cell, 4 + len(rows) * cell
    f.polygon([(4, 4), (x, 4), (x, y), (4, y)], "gray", opacity=0, width=1)  # or a white sky melts into the page
    x, y = 4 + HOT[1] * cell, 4 + HOT[0] * cell
    f.polygon([(x - 2, y - 2), (x + cell + 2, y - 2), (x + cell + 2, y + cell + 2), (x - 2, y + cell + 2)], "red",
              opacity=0, width=2)
    return f


def hot_pixel(p, lang="en"):
    words = WORDS[lang]
    rows = _scene()
    low, high, lo, hi = _ends(rows)
    return row(_photo(rows, 0, 255), _photo(rows, low, high), _photo(rows, lo, hi), gap=24,
               captions=[words["photo"], "min–max stretch", "percentile stretch"])
