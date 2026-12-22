"""The figure of count-text-lines (D-020, D-022). The problem has no variants: the function gets p = None.

The page is made up and drawn without noise, uneven light or a turn, with every word in the same grey.
Its profile is counted from the page's own pixels (`_ink`), and page and profile share their rows.

Dark grey is ink on the page, words and specks alike, and blue the ink of each row; the dashed guides
from the page to the profile are light gray.
"""
from draw import canvas

INK, PAPER = "#4b5563", "#f3f4f6"

# The page: its width and height, the height of its lines, and per line its top row and its words (x from, x to).
PAGE_W, PAGE_H, LINE_H = 300, 178, 12
LINES = [(20, [(22, 70), (80, 102), (111, 163), (173, 215), (224, 270)]),
         (48, [(22, 52), (61, 118), (128, 150), (160, 204)]),
         (77, [(22, 78), (87, 110), (120, 168), (177, 230), (239, 281)]),
         (105, [(22, 44), (54, 104), (113, 140), (149, 206), (216, 250)]),
         (134, [(22, 58)])]
SPECKS = [(236, 66), (262, 160)]  # left column and top row, both between lines
SPECK = 4                         # its side; 2 in the tests, but then its bar would hardly show

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"page": "the page", "ink": "ink in each row"},
    "vi": {"page": "trang giấy", "ink": "lượng mực của từng hàng"},
}


def _boxes():
    """Everything dark on the page, as (x from, y from, x to, y to)."""
    words = [(a, y, b, y + LINE_H) for y, line in LINES for a, b in line]
    return words + [(x, y, x + SPECK, y + SPECK) for x, y in SPECKS]


def _ink():
    """How many dark pixels each row of the page has (no two boxes overlap)."""
    return [sum(x1 - x0 for x0, y0, x1, y1 in _boxes() if y0 <= r < y1) for r in range(PAGE_H)]


def page_and_profile(p, lang="en"):
    """The page, and beside it the ink of each of its rows as a bar, row beside row."""
    scale, unit, left, top, gap = 1.35, 0.95, 8, 26, 34
    right, bottom = left + PAGE_W * scale + gap, top + PAGE_H * scale
    ink = _ink()
    f = canvas(right + max(ink) * unit + 16, bottom + 8)

    paper = [(left, top), (left + PAGE_W * scale, top), (left + PAGE_W * scale, bottom), (left, bottom)]
    f.polygon(paper, PAPER, opacity=1, stroke=False)
    f.polygon(paper, "light", opacity=0, width=1)
    for x0, y0, x1, y1 in _boxes():
        (x0, x1), (y0, y1) = (left + x0 * scale, left + x1 * scale), (top + y0 * scale, top + y1 * scale)
        f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], INK, opacity=1, stroke=False)

    # the bars of neighbouring rows are one shape, so that no seams show between them
    outline = [(right + n * unit, top + (r + d) * scale) for r, n in enumerate(ink) for d in (0, 1)]
    f.polygon([(right, top), *outline, (right, bottom)], "blue", opacity=1, stroke=False)
    f.segment((right - 1, top), (right - 1, bottom), "gray", width=1.2)  # beside the bars: a speck's is tiny

    guides = [(words[-1][1], r) for y, words in LINES for r in (y, y + LINE_H)]  # from a line to its bump
    guides += [(x + SPECK, y + SPECK / 2) for x, y in SPECKS]                    # from a speck to its own
    for x, r in guides:
        f.segment((left + x * scale + 4, top + r * scale), (right - 3, top + r * scale), "light", width=1, dashed=True)
    f.note((left, top), WORDS[lang]["page"], "gray", offset=(0, -13), anchor="start")
    f.note((right, top), WORDS[lang]["ink"], "gray", offset=(0, -13), anchor="start")
    return f
