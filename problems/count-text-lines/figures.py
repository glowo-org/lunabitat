"""Figures of count-text-lines (D-020). The problem has no variants: every function gets p = None.

The pages are drawn by `page` of gen.py, with seeds that no test uses. If `page` changes, the pictures
change with it: choose the seeds and the rows of `half_a_degree` again, and check the captions (nine
bumps, three lines, bump 6 two specks). One colour for one role on every figure:
blue is the ink of a row, red the same where that ink is only a speck, purple the row to look at.
"""
import importlib.util
import math
from pathlib import Path

import numpy as np

from draw import canvas

CUT = 0.5  # any cut well between the words and the paper draws these bars; the page says nothing of it
SHADES = 32  # grey levels kept in a picture: the noise looks the same and the SVG is half as long

PAGE = (6781, 300, 200)  # seed, H, W: six lines, no specks, almost level
SPECKS = (3837, 300, 200)  # a short last line among specks
WIDE = (8237, 300, 600)  # small lines close together, no specks, almost level (0.016 degrees)
TALLER = 2  # `half_a_degree` repeats every row, so that half a degree can be seen

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"page": "the page", "ink": "the ink of each row", "row": "this row: {n} dark pixels",
           "part": "the end of a page", "bumps": "every bump counted",
           "level": "level", "turned": "turned by half a degree"},
    "vi": {"page": "trang giấy", "ink": "lượng mực của mỗi hàng", "row": "hàng này: {n} điểm ảnh tối",
           "part": "phần cuối của một trang", "bumps": "đếm mọi chỗ nhô",
           "level": "thẳng", "turned": "xoay nửa độ"},
}


def _page(seed, h, w):
    spec = importlib.util.spec_from_file_location("count_text_lines_gen", Path(__file__).with_name("gen.py"))
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    return gen.page(np.random.default_rng(seed), h, w)[0]


def _turn(page, degrees):
    """The page turned a little more, as gen.py turns it."""
    h, w = page.shape
    y, x = np.mgrid[0:h, 0:w]
    source = np.round(y + (x - w / 2) * math.tan(math.radians(degrees))).astype(int)
    return page[np.clip(source, 0, h - 1), x]


def _ink(page):
    return [int(n) for n in (page < CUT).sum(axis=1)]


def _bumps(ink):
    """(first row, row after the last) of every run of rows with any ink at all."""
    edges = np.flatnonzero(np.diff([0, *(n > 0 for n in ink), 0]))
    return [(int(a), int(b)) for a, b in zip(edges[::2], edges[1::2])]


def _photo(f, page, at, cell=1):
    return f.photo(np.round(page * (SHADES - 1)) / (SHADES - 1), at=at, cell=cell)


def _bars(f, ink, x, y, cell, unit, rows=None, color="blue"):
    """A bar per row to the right of x, level with its row; neighbours of one length are one shape."""
    a, stop = rows or (0, len(ink))
    while a < stop:
        b = a
        while b < stop and ink[b] == ink[a]:
            b += 1
        if ink[a]:
            f.polygon([(x, y + a * cell), (x + ink[a] * unit, y + a * cell), (x + ink[a] * unit, y + b * cell), (x, y + b * cell)],
                      color, opacity=0.75, stroke=False)
        a = b


# ---- the page squeezed sideways

def page_and_profile(p, lang="en"):
    """A page and the ink of its rows, on one scale: a bar is as long as its row has dark pixels."""
    words = WORDS[lang]
    page = _page(*PAGE)
    h, w = page.shape
    ink = _ink(page)
    top, cell, gap = 28, 1.2, 46
    f = canvas(10 + w * cell + gap + 320, top + h * cell + 8)
    x0, y0, x1, y1 = _photo(f, page, (10, top), cell)
    x = x1 + gap
    f.note(((x0 + x1) / 2, 13), words["page"], "gray")
    f.note((x, 13), words["ink"], "blue", anchor="start")
    _bars(f, ink, x, top, cell, cell)
    f.segment((x, y0), (x, y1), "gray", width=1.2)
    a, b = _bumps(ink)[1]
    r = (a + b) // 2
    y = y0 + (r + 0.5) * cell
    f.segment((x0, y), (x + ink[r] * cell, y), "purple", width=1.6)
    f.note((x + ink[r] * cell + 8, y), words["row"].format(n=ink[r]), "purple", anchor="start")
    return f


# ---- specks, and a short line

def specks_and_short_line(p, lang="en"):
    """The end of a page, enlarged, with every run of inky rows numbered, specks in red."""
    words = WORDS[lang]
    page = _page(*SPECKS)[140:]
    h, w = page.shape
    ink = _ink(page)
    top, cell, gap = 28, 2, 40
    f = canvas(10 + w * cell + gap + 270, top + h * cell + 8)
    x0, y0, x1, y1 = _photo(f, page, (10, top), cell)
    x = x1 + gap
    f.note(((x0 + x1) / 2, 13), words["part"], "gray")
    f.note((x, 13), words["bumps"], "gray", anchor="start")
    f.segment((x, y0), (x, y1), "gray", width=1.2)
    last = {}  # the spot of the previous number; a number too close below it steps aside
    for k, (a, b) in enumerate(_bumps(ink), start=1):
        color = "blue" if b - a > 8 else "red"  # a line or a speck: true of this page, seen by eye
        _bars(f, ink, x, top, cell, cell, (a, b), color)
        at = (x + max(ink[a:b]) * cell + 14, y0 + (a + b) / 2 * cell)
        if last and at[1] - last["y"] < 17 and abs(at[0] - last["x"]) < 12:
            at = (at[0] + 16, at[1])
        last = {"x": at[0], "y": at[1]}
        f.label(at, str(k), color, upright=True)
    return f


# ---- half a degree

def half_a_degree(p, lang="en"):
    """Three lines of a wide page, level and turned: the white bands between the bumps shrink."""
    words = WORDS[lang]
    whole = _page(*WIDE)
    rows = slice(203, 257)
    top, gap, unit = 24, 24, 0.3
    h, w = TALLER * (rows.stop - rows.start), whole.shape[1]
    f = canvas(10 + w + gap + 180, 2 * (top + h) + 20)
    for k, (name, page) in enumerate((("level", whole), ("turned", _turn(whole, 0.484)))):
        page = page[rows]
        y = top + k * (top + h + 12)
        x0, y0, x1, y1 = _photo(f, np.repeat(page, TALLER, axis=0), (10, y))
        f.note((x0, y - 11), words[name], "gray", anchor="start")
        if k == 0:
            f.note((x1 + gap, y - 11), words["ink"], "blue", anchor="start")
        f.segment((x1 + gap, y0), (x1 + gap, y1), "gray", width=1.2)
        _bars(f, _ink(page), x1 + gap, y, TALLER, unit)
    return f
