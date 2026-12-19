"""Figures of count-text-lines (D-020). The problem has no variants: every function gets p = None.

The pages are made up and drawn without noise or uneven light, with every word in the same grey. Each
profile is counted from the page's own pixels (`_ink`), and page and profile share their rows.

One colour for one role on every figure: dark grey is ink on the page, blue the ink of each row, green
the count, orange a short last line, red a speck, gray the axis of a
profile and its marks; the dashed guides from the page to the profile are light gray.
"""
import math

from draw import canvas, row

INK, PAPER = "#4b5563", "#f3f4f6"

# A page: its width and height, the height of its lines, and per line its top row and its words (x from, x to).
PAGE_W, PAGE_H, LINE_H = 300, 178, 12
LINES = [(20, [(22, 70), (80, 102), (111, 163), (173, 215), (224, 270)]),
         (48, [(22, 52), (61, 118), (128, 150), (160, 204)]),
         (77, [(22, 78), (87, 110), (120, 168), (177, 230), (239, 281)]),
         (105, [(22, 44), (54, 104), (113, 140), (149, 206), (216, 250)]),
         (134, [(22, 58)])]
SPECKS = [(236, 66), (262, 160)]  # left column and top row of 2 x 2 dark pixels, both in empty rows

# A wide page with longer words, for the turn: only there does half a degree move a line by a few rows.
WIDE_W, WIDE_H, WIDE_LINE = 600, 62, 12
WIDE = [(12, [(20, 78), (90, 130), (141, 200), (211, 260), (272, 330), (341, 377), (388, 446), (457, 508), (519, 580)]),
        (38, [(20, 60), (71, 128), (140, 176), (187, 246), (258, 300), (311, 370), (382, 420), (431, 489), (501, 572)])]
TURN = math.radians(0.5)

# The words drawn inside the figures, by the page's language (D-021).
WORDS = {
    "en": {"page": "the page", "ink": "ink in each row", "speck": "a speck", "short": "the short line",
           "empty": "empty rows", "straight": "straight", "turned": "turned by half a degree"},
    "vi": {"page": "trang giấy", "ink": "lượng mực của từng hàng", "speck": "một đốm", "short": "dòng ngắn",
           "empty": "các hàng trống", "straight": "thẳng", "turned": "xoay nửa độ"},
}


def _ink(lines, line_h, width, height, specks=(), turn=0.0):
    """How many dark pixels each row of the page has. A turn this small moves every column of the page
    up or down by a whole number of rows, as in the tests."""
    dark = [[False] * width for _ in range(height)]
    for top, words in lines:
        for a, b in words:
            for x in range(a, b):
                shift = round((x - width / 2) * math.tan(turn))
                for y in range(top, top + line_h):
                    dark[y - shift][x] = True
    for x, y in specks:
        for dy in (0, 1):
            for dx in (0, 1):
                dark[y + dy][x + dx] = True
    return [sum(r) for r in dark]


def _box(f, x0, y0, x1, y1, color, opacity=1.0):
    f.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, opacity=opacity, stroke=False)


def _page(f, at, scale, width, rows, lines, line_h, specks=(), turn=0.0, short=None):
    """Rows `rows` = (first, last) of a page, its top left corner at `at`; the line of index `short` in orange."""
    (left, top), (r0, r1) = at, rows
    f.polygon([(left, top), (left + width * scale, top), (left + width * scale, top + (r1 - r0) * scale),
               (left, top + (r1 - r0) * scale)], PAPER, opacity=1, stroke=False)
    f.polygon([(left, top), (left + width * scale, top), (left + width * scale, top + (r1 - r0) * scale),
               (left, top + (r1 - r0) * scale)], "light", opacity=0, width=1)

    def at_page(x, y):
        return left + x * scale, top + (y - r0 - (x - width / 2) * math.tan(turn)) * scale

    for k, (y, words) in enumerate(lines):
        for a, b in words:
            f.polygon([at_page(a, y), at_page(b, y), at_page(b, y + line_h), at_page(a, y + line_h)],
                      "orange" if k == short else INK, opacity=1, stroke=False)
    for x, y in specks:
        _box(f, *at_page(x, y), *at_page(x + 2, y + 2), "red")


def _profile(f, at, scale, unit, ink, rows, color_of=lambda r: "blue"):
    """The ink of each row as a bar to the right of the line x = at[0], `unit` pixels long per dark
    pixel. Rows with ink that touch are one shape with steps, so that no seams show between them."""
    (left, top), (r0, r1) = at, rows
    r = r0
    while r < r1:
        end = r
        while end < r1 and ink[end] and color_of(end) == color_of(r):
            end += 1
        if end == r:  # an empty row
            r += 1
            continue
        steps = [(left + ink[k] * unit, top + (k - r0 + d) * scale) for k in range(r, end) for d in (0, 1)]
        f.polygon([(left, top + (r - r0) * scale), *steps, (left, top + (end - r0) * scale)], color_of(r),
                  opacity=1, stroke=False)
        r = end
    f.segment((left - 1, top), (left - 1, top + (r1 - r0) * scale), "gray", width=1.2)  # beside the bars: a speck's is tiny


def what_counts(p):
    """The page with its lines numbered: one word alone is a line, a speck is not."""
    scale, left, top = 1.5, 34, 8
    f = canvas(left + PAGE_W * scale + 8, top + PAGE_H * scale + 8)
    _page(f, (left, top), scale, PAGE_W, (0, PAGE_H), LINES, LINE_H, SPECKS)
    for k, (y, _) in enumerate(LINES):
        f.label((left - 16, top + (y + LINE_H / 2) * scale), str(k + 1), "green")
    for x, y in SPECKS:  # _page has drawn the speck; this is the circle around it
        cx, cy = left + (x + 1) * scale, top + (y + 1) * scale
        for a, b in f.arc_segments((cx, cy), 8, 0, 360):
            f.segment(a, b, "red", width=1.6)
    return f


def page_and_profile(p, lang="en"):
    """The same page without its specks, and the ink of each of its rows, row beside row."""
    scale, unit, left, top, gap = 1.35, 0.95, 8, 26, 34
    right = left + PAGE_W * scale + gap
    ink = _ink(LINES, LINE_H, PAGE_W, PAGE_H)
    f = canvas(right + max(ink) * unit + 16, top + PAGE_H * scale + 8)
    _page(f, (left, top), scale, PAGE_W, (0, PAGE_H), LINES, LINE_H)
    _profile(f, (right, top), scale, unit, ink, (0, PAGE_H))
    for y, words in LINES:  # from the line to its bump
        for r in (y, y + LINE_H):
            f.segment((left + words[-1][1] * scale + 4, top + r * scale), (right, top + r * scale), "light", width=1, dashed=True)
    f.note((left, top), WORDS[lang]["page"], "gray", offset=(0, -13), anchor="start")
    f.note((right, top), WORDS[lang]["ink"], "gray", offset=(0, -13), anchor="start")
    return f


def speck_and_short_line(p, lang="en"):
    """The lower part of the page with its specks, the profile drawn longer: what they and the short last line add."""
    rows = (62, PAGE_H)  # from just under the second line
    scale, unit, left, top, gap = 1.45, 1.5, 8, 26, 30
    right = left + PAGE_W * scale + gap
    ink = _ink(LINES, LINE_H, PAGE_W, PAGE_H, SPECKS)
    short = LINES[-1][0]
    f = canvas(right + max(ink) * unit + 16, top + (rows[1] - rows[0]) * scale + 8)
    _page(f, (left, top), scale, PAGE_W, rows, LINES[2:], LINE_H, SPECKS, short=2)

    def color_of(r):
        if any(y <= r < y + 2 for _, y in SPECKS):
            return "red"
        return "orange" if short <= r < short + LINE_H else "blue"

    _profile(f, (right, top), scale, unit, ink, rows, color_of)
    for x, y in SPECKS:
        at = top + (y + 1 - rows[0]) * scale
        f.segment((left + (x + 2) * scale + 4, at), (right - 3, at), "light", width=1, dashed=True)
        f.note((right + 2 * unit, at), WORDS[lang]["speck"], "red", offset=(8, 0), anchor="start")
    at = top + (short + LINE_H / 2 - rows[0]) * scale
    f.note((right + ink[short] * unit, at), WORDS[lang]["short"], "orange", offset=(8, 0), anchor="start")
    f.note((left, top), WORDS[lang]["page"], "gray", offset=(0, -13), anchor="start")
    f.note((right, top), WORDS[lang]["ink"], "gray", offset=(0, -13), anchor="start")
    return f


def half_degree(p, lang="en"):
    """Two lines of a wide page, straight and turned by half a degree, at true proportions; under each
    its profile, with the rows drawn larger."""
    strip, zoom, unit, top = 0.65, 3.0, 0.5, 8
    drawings = []
    for turn in (0.0, TURN):
        ink = _ink(WIDE, WIDE_LINE, WIDE_W, WIDE_H, turn=turn)
        width = WIDE_W * strip
        f = canvas(width + 8, top + WIDE_H * strip + 24 + WIDE_H * zoom + 6)
        _page(f, (4, top), strip, WIDE_W, (0, WIDE_H), WIDE, WIDE_LINE, turn=turn)
        base, left = top + WIDE_H * strip + 24, 44
        _profile(f, (left, base), zoom, unit, ink, (0, WIDE_H))
        first = WIDE[0][0]
        lo = next(r for r in range(first + WIDE_LINE - 4, WIDE_H) if ink[r] == 0)  # the empty rows between the two lines
        hi = next(r for r in range(lo, WIDE_H) if ink[r])
        x = left + 14
        ends = (base + lo * zoom + 1.5, base + hi * zoom - 1.5)
        f.segment((x, ends[0]), (x, ends[1]), "gray", width=1.2)
        for y in ends:
            f.segment((x - 4, y), (x + 4, y), "gray", width=1.2)
        f.note((x, base + (lo + hi) / 2 * zoom), WORDS[lang]["empty"], "gray", offset=(10, 0), anchor="start")
        drawings.append(f)
    return row(*drawings, gap=14, captions=[WORDS[lang]["straight"], WORDS[lang]["turned"]])
